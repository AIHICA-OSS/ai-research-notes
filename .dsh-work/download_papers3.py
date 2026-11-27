# -*- coding: utf-8 -*-
"""20-way parallel, resumable downloader.

- skips PDFs that already exist and pass integrity check
- 2 attempts per paper, then marks it failed and moves on (skip)
"""
import hashlib, json, pathlib, queue, ssl, threading, time, urllib.request, urllib.error

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORK = ROOT / ".dsh-work"
PLAN = WORK / "plan.json"
LOG = WORK / "download_log4.txt"
WORKERS = 20

ctx = ssl.create_default_context(cafile=str(WORK / "ca_full.pem"))
ctx.verify_flags |= ssl.VERIFY_X509_PARTIAL_CHAIN
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
HEADERS = {"User-Agent": UA, "Accept": "application/pdf,*/*;q=0.8"}

lock = threading.Lock()
pause = threading.Event()
pause.set()
state = {"ok": 0, "skip": 0, "fail": 0, "bytes": 0, "done": 0, "total": 0}


def log(msg):
    with lock:
        print(msg, flush=True)
        with LOG.open("a", encoding="utf-8") as f:
            f.write(msg + "\n")


def valid_pdf(path):
    try:
        size = path.stat().st_size
        if size < 6000:
            return False
        with path.open("rb") as f:
            head = f.read(5)
            f.seek(max(0, size - 2048))
            tail = f.read()
        return head == b"%PDF-" and b"%%EOF" in tail
    except OSError:
        return False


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


def worker(q, plan):
    while True:
        pause.wait()
        try:
            i = q.get_nowait()
        except queue.Empty:
            return
        p = plan[i]
        dest = ROOT / p["filename"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        err = ""
        for attempt in (1, 2):
            try:
                fetch(p["pdf_url"], dest)
                if not valid_pdf(dest):
                    raise ValueError("invalid pdf")
                size = dest.stat().st_size
                p.update(status="downloaded", bytes=size, sha256=sha256(dest), error="")
                with lock:
                    state["ok"] += 1
                    state["bytes"] += size
                    state["done"] += 1
                    n = state["done"]
                log(f"[{n:3}/{state['total']}] OK    {p['filename']} ({size/1e6:.1f} MB)")
                break
            except urllib.error.HTTPError as e:
                err = f"HTTP {e.code}"
                if e.code in (403, 429, 503):
                    time.sleep(10 * attempt)
                else:
                    break
            except Exception as e:  # noqa: BLE001
                err = f"{type(e).__name__}: {e}"
                time.sleep(2 * attempt)
        else:
            pass
        if p["status"] != "downloaded":
            p.update(status="failed", error=err)
            with lock:
                state["fail"] += 1
                state["done"] += 1
                n = state["done"]
            log(f"[{n:3}/{state['total']}] SKIP  {p['filename']} :: {err[:70]}")
            if dest.exists() and not valid_pdf(dest):
                dest.unlink()
        with lock:
            if state["done"] % 5 == 0:
                PLAN.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")


def main():
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    pending = []
    for i, p in enumerate(plan):
        if p["status"] == "unavailable":
            continue
        dest = ROOT / p["filename"]
        if dest.exists() and valid_pdf(dest):
            p.update(status="downloaded", bytes=dest.stat().st_size, sha256=sha256(dest), error="")
            state["skip"] += 1
            continue
        pending.append(i)
    state["total"] = len(pending) + state["skip"]
    log(f"start: existing={state['skip']} pending={len(pending)} workers={WORKERS}")
    q = queue.Queue()
    for i in pending:
        q.put(i)
    threads = []
    for _ in range(min(WORKERS, max(1, len(pending)))):
        t = threading.Thread(target=worker, args=(q, plan), daemon=True)
        t.start()
        threads.append(t)
        time.sleep(0.15)
    for t in threads:
        t.join()
    PLAN.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    avail = [p for p in plan if p["status"] == "downloaded"]
    log(f"\nDONE ok={state['ok']} skip={state['skip']} fail={state['fail']} "
        f"files={len(avail)} size={sum(p.get('bytes',0) for p in avail)/1e9:.2f} GB")


if __name__ == "__main__":
    main()
