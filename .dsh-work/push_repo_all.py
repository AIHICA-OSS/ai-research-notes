# -*- coding: utf-8 -*-
"""Full vault push to GitHub via Git Data API (no git binary).

Includes EVERYTHING in the working tree (PDFs, .dsh agent files, .obsidian),
except .DS_Store. Unchanged files reuse the remote blob sha, so re-runs only
upload what actually changed.

Usage:
    python push_repo_all.py --dry-run
    python push_repo_all.py --message "commit message"
"""
import os, sys, json, base64, ssl, time, subprocess, pathlib, hashlib
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = pathlib.Path(r"C:\Users\BTPA\Documents\Obsidian Vault\inline review")
OWNER, REPO, BRANCH = "AIHICA-OSS", "ai-research-notes", "main"
GH = r"C:\Program Files\GitHub CLI\gh.exe"
CA = ROOT / ".dsh-work" / "ca_full.pem"
API = "https://api.github.com"
DEFAULT_MSG = "sync vault: 全量上传（含 101 篇论文 PDF 与 agent 文件） (2026-11-27)"

TOKEN = subprocess.run([GH, "auth", "token"], capture_output=True, text=True).stdout.strip()
CTX = ssl.create_default_context(cafile=str(CA))
CTX.verify_flags |= ssl.VERIFY_X509_PARTIAL_CHAIN


def req(method, path, body=None, retries=4, timeout=300):
    url = API + path
    data = json.dumps(body).encode() if body is not None else None
    return _send(method, url, data, retries, timeout)


def _send(method, url, data, retries, timeout):
    for i in range(retries + 1):
        try:
            r = urllib.request.Request(
                url, data=data, method=method,
                headers={"Authorization": "Bearer " + TOKEN, "User-Agent": "dsh-upload",
                         "Accept": "application/vnd.github+json",
                         "Content-Type": "application/json"})
            with urllib.request.urlopen(r, timeout=timeout, context=CTX) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:400]
            if e.code in (401, 403, 404, 422) and i >= 1:
                raise RuntimeError(f"{method} {url} -> {e.code}: {detail}")
            if i == retries:
                raise RuntimeError(f"{method} {url} -> {e.code}: {detail}")
            print(f"  retry {i+1} after HTTP {e.code}: {detail[:120]}", flush=True)
            time.sleep(3 * (i + 1))
        except Exception as e:
            if i == retries:
                raise
            print(f"  retry {i+1} after {type(e).__name__}: {e}", flush=True)
            time.sleep(3 * (i + 1))


def keep(rel):
    r = rel.replace("\\", "/")
    if r == ".DS_Store" or r.endswith("/.DS_Store"):
        return False
    return True


def collect():
    items = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        for fn in filenames:
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, ROOT)
            if keep(rel):
                items.append((rel.replace("\\", "/"), full))
    items.sort()
    return items


def blob_sha_stream(full):
    """git blob sha1 computed without loading the file into memory."""
    h = hashlib.sha1()
    size = os.path.getsize(full)
    h.update(b"blob %d\0" % size)
    with open(full, "rb") as f:
        while True:
            chunk = f.read(1 << 20)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def blob_sha_bytes(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def upload_small(item):
    rel, full = item
    with open(full, "rb") as f:
        data = f.read()
    body = json.dumps({"content": base64.b64encode(data).decode("ascii"),
                       "encoding": "base64"}).encode()
    r = _send("POST", API + f"/repos/{OWNER}/{REPO}/git/blobs", body, 4, 300)
    return rel, r["sha"], len(data)


def upload_large(item):
    rel, full = item
    with open(full, "rb") as f:
        data = f.read()
    body = b'{"content":"' + base64.b64encode(data) + b'","encoding":"base64"}'
    r = _send("POST", API + f"/repos/{OWNER}/{REPO}/git/blobs", body, 4, 1800)
    return rel, r["sha"], len(data)


def mb(n):
    return f"{n/1048576:.1f}MB"


def main():
    dry = "--dry-run" in sys.argv
    msg = DEFAULT_MSG
    if "--message" in sys.argv:
        msg = sys.argv[sys.argv.index("--message") + 1]

    items = collect()
    print(f"local files kept: {len(items)}", flush=True)
    total_bytes = sum(os.path.getsize(f) for _, f in items)
    print(f"total size: {mb(total_bytes)}", flush=True)

    remote_tree = req("GET", f"/repos/{OWNER}/{REPO}/git/trees/{BRANCH}?recursive=1")
    if remote_tree.get("truncated"):
        raise SystemExit("remote tree truncated; refusing to build snapshot tree")
    remote = {e["path"]: e["sha"] for e in remote_tree["tree"] if e["type"] == "blob"}
    print(f"remote blobs: {len(remote)}", flush=True)

    shas, todo, reused = {}, [], []
    for rel, full in items:
        size = os.path.getsize(full)
        if size <= (4 << 20):
            with open(full, "rb") as f:
                sha = blob_sha_bytes(f.read())
        else:
            sha = blob_sha_stream(full)
        shas[rel] = sha
        if remote.get(rel) == sha:
            reused.append(rel)
        else:
            todo.append((rel, full, size))

    todo.sort(key=lambda x: -x[2])
    up_bytes = sum(s for _, _, s in todo)
    new_paths = [r for r, _, _ in todo if r not in remote]
    changed = [r for r, _, _ in todo if r in remote]
    removed = sorted(set(remote) - set(shas))
    print(f"reuse unchanged: {len(reused)}", flush=True)
    print(f"upload: {len(todo)} files / {mb(up_bytes)} "
          f"(new {len(new_paths)}, changed {len(changed)})", flush=True)
    print(f"would remove from remote: {len(removed)}", flush=True)
    if dry:
        for r in new_paths[:5] + changed[:5]:
            print("  -", r)
        for r in removed[:10]:
            print("  - removed:", r)
        print("dry run: no API writes", flush=True)
        return

    large = [(r, f, s) for r, f, s in todo if s > (4 << 20)]
    small = [(r, f, s) for r, f, s in todo if s <= (4 << 20)]
    print(f"large queue: {len(large)} files / {mb(sum(s for _,_,s in large))}", flush=True)
    print(f"small queue: {len(small)} files", flush=True)

    done = 0
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=8) as pool:
        futs = {pool.submit(upload_small, (r, f)): r for r, f, _ in small}
        for fut in as_completed(futs):
            rel, sha, n = fut.result()
            shas[rel] = sha
            done += 1
            if done % 50 == 0 or done == len(small):
                print(f"  small {done}/{len(small)}  ({time.time()-t0:.0f}s)", flush=True)

    up_done = 0
    with ThreadPoolExecutor(max_workers=3) as pool:
        futs = {pool.submit(upload_large, (r, f)): (r, s) for r, f, s in large}
        for fut in as_completed(futs):
            rel, sha, n = fut.result()
            shas[rel] = sha
            up_done += 1
            print(f"  large {up_done}/{len(large)}  {rel}  {mb(n)}  "
                  f"({time.time()-t0:.0f}s)", flush=True)

    entries = [{"path": p, "mode": "100644", "type": "blob", "sha": shas[p]}
               for p in sorted(shas)]
    tree = req("POST", f"/repos/{OWNER}/{REPO}/git/trees", {"tree": entries})
    print(f"tree: {tree['sha']}  entries: {len(entries)}", flush=True)

    parent = req("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/{BRANCH}")["object"]["sha"]
    commit = req("POST", f"/repos/{OWNER}/{REPO}/git/commits",
                 {"message": msg, "tree": tree["sha"], "parents": [parent]})
    print(f"commit: {commit['sha']}  (parent {parent})", flush=True)
    req("PATCH", f"/repos/{OWNER}/{REPO}/git/refs/heads/{BRANCH}",
        {"sha": commit["sha"], "force": True})
    print("ref updated", flush=True)

    check = req("GET", f"/repos/{OWNER}/{REPO}/git/trees/{BRANCH}?recursive=1")
    got = {e["path"]: e["sha"] for e in check["tree"] if e["type"] == "blob"}
    missing = sorted(set(shas) - set(got))
    mismatch = sorted(p for p in shas if p in got and got[p] != shas[p])
    extra = sorted(set(got) - set(shas))
    print(f"verify: remote {len(got)} blobs | missing {len(missing)} | "
          f"mismatch {len(mismatch)} | extra {len(extra)}", flush=True)
    if missing or mismatch or extra:
        print("MISSING:", missing[:10], flush=True)
        print("MISMATCH:", mismatch[:10], flush=True)
        print("EXTRA:", extra[:10], flush=True)

    manifest = ROOT / ".dsh-work" / "push_manifest.json"
    manifest.write_text(json.dumps({"commit": commit["sha"], "tree": tree["sha"],
                                    "count": len(shas), "bytes": total_bytes,
                                    "files": shas}, ensure_ascii=False, indent=1),
                        encoding="utf-8")
    print(f"manifest: {manifest}", flush=True)
    print(f"total {time.time()-t0:.0f}s", flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
