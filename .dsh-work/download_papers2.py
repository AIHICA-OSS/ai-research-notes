# -*- coding: utf-8 -*-
"""Parallel, resumable download of every paper PDF into 论文PDF/<方向>/.

arXiv: https://arxiv.org/abs/<id>  ->  https://arxiv.org/pdf/<id>
"""
import hashlib, json, pathlib, queue, ssl, sys, threading, time, urllib.request, urllib.error

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORK = ROOT / ".dsh-work"
PLAN = WORK / "plan.json"
LOG = WORK / "download_log3.txt"
WORKERS = 1

ctx = ssl.create_default_context(cafile=str(WORK / "ca_full.pem"))
ctx.verify_flags |= ssl.VERIFY_X509_PARTIAL_CHAIN
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
HEADERS = {"User-Agent": UA, "Accept": "application/pdf,*/*;q=0.8"}
lock = threading.Lock()
state = {"ok": 0, "skip": 0, "fail": 0, "bytes": 0, "done": 0}


def log(msg):
    with lock:
        print(msg, flush=True)
        with LOG.open("a", encoding="utf-8") as f:
            f.write(msg + "\n")


def valid_pdf(path):
    try:
        size = path.stat().st_size
        if size < 6000:
            return False, size, "too small"
        with path.open("rb") as f:
            head = f.read(5)
            f.seek(max(0, size - 2048))
            tail = f.read()
        if head != b"%PDF-":
            return False, size, "bad magic"
        if b"%%EOF" not in tail:
            return False, size, "no EOF"
        return True, size, "ok"
    except OSError as e:
        return False, 0, str(e)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(url, dest):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=180, context=ctx) as r:
        ctype = (r.headers.get("Content-Type") or "").lower()
        if "pdf" not in ctype and "octet-stream" not in ctype:
            raise ValueError(f"content-type {ctype!r}")
        tmp = dest.with_suffix(dest.suffix + ".part")
        with tmp.open("wb") as f:
            while True:
                chunk = r.read(1 << 16)
                if not chunk:
                    break
                f.write(chunk)
        tmp.replace(dest)


def worker(q, plan, idx):
    while True:
        try:
            i = q.get_nowait()
        except queue.Empty:
            return
        p = plan[i]
        dest = ROOT / p["filename"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists() and valid_pdf(dest)[0]:
            p.update(status="downloaded", bytes=dest.stat().st_size, sha256=sha256(dest), error="")
            with lock:
                state["skip"] += 1
            log(f"[{state['done']+1:3}/101] SKIP  {p['filename']}")
            q.task_done()
            continue

        err = ""
        for attempt in range(1, 2):
            try:
                fetch(p["pdf_url"], dest)
                good, size, why = valid_pdf(dest)
                if not good:
                    raise ValueError(f"invalid pdf: {why}")
                p.update(status="downloaded", bytes=size, sha256=sha256(dest), error="")
                with lock:
                    state["ok"] += 1
                    state["bytes"] += size
                log(f"[{state['done']+1:3}/101] OK    {p['filename']} ({size/1e6:.1f} MB)")
                break
            except urllib.error.HTTPError as e:
                err = f"HTTP {e.code}"
                log(f"      WARN HTTP {e.code} try{attempt} {p.get('arxiv')}")
                time.sleep(20 * attempt if e.code in (403, 429, 503) else 4 * attempt)
            except Exception as e:  # noqa: BLE001
                err = f"{type(e).__name__}: {e}"
                log(f"      WARN {err[:90]} try{attempt} {p.get('arxiv')}")
                time.sleep(5 * attempt)
        else:
            p.update(status="failed", error=err)
            with lock:
                state["fail"] += 1
            log(f"      FAIL  {p['filename']} :: {err[:80]}")
            if dest.exists() and not valid_pdf(dest)[0]:
                dest.unlink()

        with lock:
            state["done"] += 1
        q.task_done()
        if p["kind"] == "arxiv":
            time.sleep(1.6)


def main():
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    todo = [i for i, p in enumerate(plan) if p["status"] != "unavailable"]
    print("todo:", len(todo), "workers:", WORKERS, flush=True)
    q = queue.Queue()
    for i in todo:
        q.put(i)
    threads = [threading.Thread(target=worker, args=(q, plan, k), daemon=True) for k in range(WORKERS)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    PLAN.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    avail = [p for p in plan if p["status"] == "downloaded"]
    log(f"\nDONE ok={state['ok']} skip={state['skip']} fail={state['fail']} "
        f"files={len(avail)} size={sum(p.get('bytes',0) for p in avail)/1e9:.2f} GB")


if __name__ == "__main__":
    main()
