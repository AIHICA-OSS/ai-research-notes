# -*- coding: utf-8 -*-
"""Full vault push to GitHub via Git Data API, rate-limit aware and resumable.

- Uploads every file in the working tree except .DS_Store.
- Reuses remote blob shas for unchanged content (nothing re-uploaded).
- Dedupes identical content: one blob per unique sha.
- Checkpoint file lets a restart continue where it stopped.
- Adaptive pacing + global pause on GitHub 403 "content creation" blocks.

Usage:
    python push_all_v2.py --dry-run
    python push_all_v2.py --limit 5      # small test run
    python push_all_v2.py                # blobs + tree + commit
    python push_all_v2.py --no-commit     # only fill blobs
"""
import os, sys, json, base64, ssl, time, subprocess, pathlib, hashlib, threading
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = pathlib.Path(r"C:\Users\BTPA\Documents\Obsidian Vault\inline review")
WORK = ROOT / ".dsh-work"
OWNER, REPO, BRANCH = "AIHICA-OSS", "ai-research-notes", "main"
GH = r"C:\Program Files\GitHub CLI\gh.exe"
CA = WORK / "ca_full.pem"
API = "https://api.github.com"
CHECKPOINT = WORK / "push_checkpoint.json"
MANIFEST = WORK / "push_manifest.json"
LOG = WORK / "push_all.log"

TOKEN = subprocess.run([GH, "auth", "token"], capture_output=True, text=True).stdout.strip()
CTX = ssl.create_default_context(cafile=str(CA))
CTX.verify_flags |= ssl.VERIFY_X509_PARTIAL_CHAIN

_lock = threading.Lock()
_state = {"interval": 1.2, "next_at": 0.0, "pause_until": 0.0,
          "blocks": 0, "last_block": 0.0}


def log(msg):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    with _lock:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    try:
        print(line, flush=True)
    except Exception:
        pass


def pace():
    with _lock:
        now = time.time()
        nxt = max(now, _state["next_at"])
        _state["next_at"] = nxt + _state["interval"]
        interval = _state["interval"]
    if nxt > now:
        time.sleep(nxt - now)


def wait_pause():
    while True:
        with _lock:
            left = _state["pause_until"] - time.time()
        if left <= 0:
            return
        time.sleep(min(left, 5))


def on_success():
    with _lock:
        _state["interval"] = max(1.0, _state["interval"] * 0.97)
        if _state["blocks"] and time.time() - _state["last_block"] > 300:
            _state["blocks"] = 0


def on_block(seconds, reason):
    with _lock:
        _state["blocks"] += 1
        _state["last_block"] = time.time()
        _state["interval"] = min(_state["interval"] * 1.5, 6.0)
        _state["pause_until"] = max(_state["pause_until"], time.time() + seconds)
        info = f"block#{_state['blocks']} pause {seconds:.0f}s, interval {_state['interval']:.1f}s"
    log(f"RATE-LIMIT ({reason}): {info}")


def send(method, url, data, timeout=300):
    wait_pause()
    pace()
    r = urllib.request.Request(
        url, data=data, method=method,
        headers={"Authorization": "Bearer " + TOKEN, "User-Agent": "dsh-upload",
                 "Accept": "application/vnd.github+json",
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=timeout, context=CTX) as resp:
        return json.loads(resp.read())


def handle_block(e):
    ra = e.headers.get("Retry-After") if e.headers else None
    try:
        delay = float(ra) if ra else 0.0
    except ValueError:
        delay = 0.0
    with _lock:
        n = _state["blocks"]
    base = min(60 * (2 ** min(n, 5)), 300)
    on_block(max(delay, base), f"HTTP {e.code}")


def api(method, path, body=None, retries=10, timeout=300):
    url = API + path
    data = json.dumps(body).encode() if body is not None else None
    for i in range(retries + 1):
        try:
            res = send(method, url, data, timeout)
            on_success()
            return res
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:300]
            if e.code in (401, 404, 422):
                raise RuntimeError(f"{method} {url} -> {e.code}: {detail}")
            if e.code in (403, 429):
                handle_block(e)
                continue
            if i == retries:
                raise RuntimeError(f"{method} {url} -> {e.code}: {detail}")
            log(f"{method} {e.code}: {detail[:100]}")
            time.sleep(min(60, 5 * (i + 1)))
        except Exception as e:
            if i == retries:
                raise
            log(f"retry {i+1} {type(e).__name__}: {str(e)[:120]}")
            time.sleep(min(60, 5 * (i + 1)))


def keep(rel):
    return not (rel == ".DS_Store" or rel.endswith("/.DS_Store"))


def collect():
    items = []
    for dirpath, _, filenames in os.walk(ROOT):
        for fn in filenames:
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, ROOT).replace("\\", "/")
            if keep(rel):
                items.append((rel, full))
    items.sort()
    return items


def blob_sha(full):
    h = hashlib.sha1()
    h.update(b"blob %d\0" % os.path.getsize(full))
    with open(full, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_checkpoint():
    if CHECKPOINT.exists():
        try:
            return json.loads(CHECKPOINT.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_checkpoint(cp):
    tmp = CHECKPOINT.with_suffix(".tmp")
    tmp.write_text(json.dumps(cp, ensure_ascii=False), encoding="utf-8")
    tmp.replace(CHECKPOINT)


def upload_blob(item):
    sha_val, sample = item
    data = open(sample, "rb").read()
    body = b'{"content":"' + base64.b64encode(data) + b'","encoding":"base64"}'
    url = API + f"/repos/{OWNER}/{REPO}/git/blobs"
    tmo = 120 if len(data) <= (4 << 20) else 900
    for i in range(12):
        try:
            out = send("POST", url, body, tmo)
            on_success()
            return sha_val, out["sha"], len(data)
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:200]
            if e.code in (401, 404, 422):
                raise RuntimeError(f"blob {sample} -> {e.code}: {detail}")
            if e.code in (403, 429):
                handle_block(e)
                continue
            log(f"blob {e.code}: {detail[:100]}")
            time.sleep(min(60, 5 * (i + 1)))
    raise RuntimeError(f"blob failed after retries: {sample}")


def mb(n):
    return f"{n/1048576:.1f}MB"


def main():
    dry = "--dry-run" in sys.argv
    do_commit = "--no-commit" not in sys.argv
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None

    items = collect()
    total = sum(os.path.getsize(f) for _, f in items)
    log(f"local files: {len(items)} / {mb(total)}")

    remote = {}
    tree = api("GET", f"/repos/{OWNER}/{REPO}/git/trees/{BRANCH}?recursive=1")
    if tree.get("truncated"):
        raise SystemExit("remote tree truncated")
    for e in tree["tree"]:
        if e["type"] == "blob":
            remote[e["path"]] = e["sha"]
    log(f"remote blobs: {len(remote)}")

    cp = load_checkpoint()
    shas, wanted = {}, []
    for rel, full in items:
        sha = blob_sha(full)
        shas[rel] = sha
        if remote.get(rel) != sha:
            wanted.append((rel, full, sha, os.path.getsize(full)))

    log(f"unchanged, reuse remote: {len(items)-len(wanted)}")
    log(f"need upload: {len(wanted)} files / {mb(sum(w[3] for w in wanted))}")

    unique = {}
    for rel, full, sha, size in wanted:
        if sha not in cp and sha not in unique:
            unique[sha] = full
    need = [(s, f) for s, f in unique.items()]
    log(f"unique new blobs: {len(need)} (dedupe saved {len(wanted)-len(need)} uploads)")

    if dry:
        log("dry run: no writes")
        return
    if limit:
        need = need[:limit]
        log(f"--limit {limit}: uploading {len(need)} blobs only")

    small = [(s, f) for s, f in need if os.path.getsize(f) <= (4 << 20)]
    large = [(s, f) for s, f in need if os.path.getsize(f) > (4 << 20)]
    large.sort(key=lambda x: -os.path.getsize(x[1]))
    log(f"queues: small {len(small)}, large {len(large)} / "
        f"{mb(sum(os.path.getsize(f) for _, f in large))}")

    done = 0
    t0 = time.time()
    failures = []

    def run(queue, workers):
        nonlocal done
        if not queue:
            return
        with ThreadPoolExecutor(max_workers=workers) as pool:
            futs = {pool.submit(upload_blob, it): it for it in queue}
            for fut in as_completed(futs):
                try:
                    sha_val, new_sha, n = fut.result()
                except Exception as e:
                    failures.append((futs[fut][1], str(e)))
                    log(f"FAIL {futs[fut][1]}: {e}")
                    continue
                with _lock:
                    cp[sha_val] = new_sha
                    done += 1
                    d = done
                el = max(time.time() - t0, 1)
                log(f"blob {d}/{len(need)} {mb(n)} rate={d/el*60:.0f}/min")
                if d % 10 == 0:
                    save_checkpoint(cp)
        save_checkpoint(cp)

    run(small, 3)
    run(large, 3)
    log(f"blobs created this run: {done} (failures {len(failures)})")

    if failures and "--allow-missing" not in sys.argv:
        for f in failures[:10]:
            log(f"  FAIL {f}")
        log("stop before commit; rerun to retry")
        return
    if not do_commit or limit:
        log("stopping before tree/commit")
        return

    entries, skipped = [], []
    for p in sorted(shas):
        sha = shas[p]
        if remote.get(p) == sha:
            entries.append({"path": p, "mode": "100644", "type": "blob", "sha": sha})
        elif sha in cp:
            entries.append({"path": p, "mode": "100644", "type": "blob", "sha": cp[sha]})
        else:
            skipped.append(p)
    if skipped:
        log(f"skipping {len(skipped)} file(s) with no blob: {skipped[:5]}")
    new_tree = api("POST", f"/repos/{OWNER}/{REPO}/git/trees", {"tree": entries})
    log(f"tree {new_tree['sha']} entries {len(entries)}")

    parent = api("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/{BRANCH}")["object"]["sha"]
    msg = ("sync vault: 全量上传（含 101 篇论文 PDF、.dsh agent 文件、.obsidian 配置） (2026-11-27)")
    if "--message" in sys.argv:
        msg = sys.argv[sys.argv.index("--message") + 1]
    commit = api("POST", f"/repos/{OWNER}/{REPO}/git/commits",
                 {"message": msg, "tree": new_tree["sha"], "parents": [parent]})
    log(f"commit {commit['sha']} parent {parent}")
    api("PATCH", f"/repos/{OWNER}/{REPO}/git/refs/heads/{BRANCH}",
        {"sha": commit["sha"], "force": True})
    log("ref updated")

    check = api("GET", f"/repos/{OWNER}/{REPO}/git/trees/{BRANCH}?recursive=1")
    got = {e["path"]: e["sha"] for e in check["tree"] if e["type"] == "blob"}
    miss = sorted(set(shas) - set(got))
    bad = sorted(p for p in shas if p in got and got[p] != shas[p])
    extra = sorted(set(got) - set(shas))
    log(f"verify: remote {len(got)} blobs | missing {len(miss)} | "
        f"mismatch {len(bad)} | extra {len(extra)}")
    for p in miss[:10]:
        log(f"  missing {p}")
    for p in bad[:10]:
        log(f"  mismatch {p}")
    MANIFEST.write_text(json.dumps({"commit": commit["sha"], "tree": new_tree["sha"],
                                    "blobs": len(got), "bytes": total,
                                    "files": shas}, ensure_ascii=False, indent=1),
                        encoding="utf-8")
    log(f"total {time.time()-t0:.0f}s")
    log("done")


if __name__ == "__main__":
    main()
