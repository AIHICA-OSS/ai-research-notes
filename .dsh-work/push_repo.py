# -*- coding: utf-8 -*-
"""Full vault push to GitHub via Git Data API (no git binary)."""
import os, sys, json, base64, ssl, time, subprocess, pathlib
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = pathlib.Path(r"C:\Users\BTPA\Documents\Obsidian Vault\inline review")
OWNER, REPO, BRANCH = "AIHICA-OSS", "ai-research-notes", "main"
GH = r"C:\Program Files\GitHub CLI\gh.exe"
CA = ROOT / ".dsh-work" / "ca_full.pem"
API = "https://api.github.com"

TOKEN = subprocess.run([GH, "auth", "token"], capture_output=True, text=True).stdout.strip()
CTX = ssl.create_default_context(cafile=str(CA))
CTX.verify_flags |= ssl.VERIFY_X509_PARTIAL_CHAIN


def req(method, path, body=None, retries=3):
    url = API + path
    data = json.dumps(body).encode() if body is not None else None
    for i in range(retries + 1):
        try:
            r = urllib.request.Request(
                url, data=data, method=method,
                headers={"Authorization": "Bearer " + TOKEN, "User-Agent": "dsh-upload",
                         "Accept": "application/vnd.github+json",
                         "Content-Type": "application/json"})
            with urllib.request.urlopen(r, timeout=120, context=CTX) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:300]
            if i == retries:
                raise RuntimeError(f"{method} {path} -> {e.code}: {detail}")
            time.sleep(2 * (i + 1))
        except Exception:
            if i == retries:
                raise
            time.sleep(2 * (i + 1))


def keep(rel):
    r = rel.replace("\\", "/")
    if r.startswith(".dsh/snapshots/"):
        return False
    if r.startswith(".dsh-work/"):
        return False
    if r == ".obsidian/workspace.json":
        return False
    if r == ".DS_Store" or r.endswith("/.DS_Store"):
        return False
    if r.startswith("论文PDF/") and r.lower().endswith(".pdf"):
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


def upload_blob(item):
    rel, full = item
    with open(full, "rb") as f:
        content = base64.b64encode(f.read()).decode("ascii")
    r = req("POST", f"/repos/{OWNER}/{REPO}/git/blobs", {"content": content, "encoding": "base64"})
    return rel, r["sha"]


def main():
    items = collect()
    print(f"files to upload: {len(items)}", flush=True)
    results = {}
    done = 0
    with ThreadPoolExecutor(max_workers=8) as pool:
        futs = {pool.submit(upload_blob, it): it for it in items}
        for fut in as_completed(futs):
            rel, sha = fut.result()
            results[rel] = sha
            done += 1
            if done % 25 == 0 or done == len(items):
                print(f"blobs {done}/{len(items)}", flush=True)

    entries = [{"path": p, "mode": "100644", "type": "blob", "sha": results[p]} for p in sorted(results)]
    tree = req("POST", f"/repos/{OWNER}/{REPO}/git/trees", {"tree": entries})
    print("tree:", tree["sha"], "entries:", len(entries), flush=True)

    parent = req("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/{BRANCH}")["object"]["sha"]
    print("parent:", parent, flush=True)
    commit = req("POST", f"/repos/{OWNER}/{REPO}/git/commits", {
        "message": "sync vault: 技术穿透三篇 + 论文价值分级 + 项目记忆迁移 (2026-11-27)",
        "tree": tree["sha"], "parents": [parent]})
    print("commit:", commit["sha"], flush=True)
    upd = req("PATCH", f"/repos/{OWNER}/{REPO}/git/refs/heads/{BRANCH}",
              {"sha": commit["sha"], "force": True})
    print("ref updated ->", upd["object"]["sha"], flush=True)

    remote = req("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/{BRANCH}")["object"]["sha"]
    rt = req("GET", f"/repos/{OWNER}/{REPO}/git/trees/{remote}?recursive=1")
    print("remote tree files:", len([x for x in rt["tree"] if x["type"] == "blob"]), flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
