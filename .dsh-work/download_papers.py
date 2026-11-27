# -*- coding: utf-8 -*-
"""Download every planned paper PDF into 论文PDF/<方向>/ and record status in plan.json."""
import hashlib, json, os, pathlib, ssl, sys, time, urllib.request, urllib.error

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORK = ROOT / ".dsh-work"
PLAN = WORK / "plan.json"
LOG = WORK / "download_log.txt"

ctx = ssl.create_default_context(cafile=str(WORK / "ca_full.pem"))
ctx.verify_flags |= ssl.VERIFY_X509_PARTIAL_CHAIN
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36 ObsidianVaultPaperArchiver/1.0")
HEADERS = {"User-Agent": UA, "Accept": "application/pdf,*/*;q=0.8"}


def log(msg):
    print(msg, flush=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(msg + "\n")


def valid_pdf(path: pathlib.Path):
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


def fetch(url, dest: pathlib.Path):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=120, context=ctx) as r:
        ctype = r.headers.get("Content-Type", "")
        if "pdf" not in ctype.lower() and "octet-stream" not in ctype.lower():
            snippet = r.read(200)
            raise ValueError(f"unexpected content-type {ctype!r} ({snippet[:60]!r})")
        tmp = dest.with_suffix(dest.suffix + ".part")
        total = 0
        with tmp.open("wb") as f:
            while True:
                chunk = r.read(1 << 16)
                if not chunk:
                    break
                f.write(chunk)
                total += len(chunk)
        tmp.replace(dest)
        return total


def main():
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    only = sys.argv[1:] if len(sys.argv) > 1 else None
    ok = skipped = failed = 0
    for i, p in enumerate(plan, 1):
        if p["status"] == "unavailable":
            continue
        if only and p["direction"] not in only:
            continue
        dest = ROOT / p["filename"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            good, size, why = valid_pdf(dest)
            if good:
                p.update(status="downloaded", bytes=size, sha256=sha256(dest), error="")
                skipped += 1
                log(f"[{i:3}/{len(plan)}] SKIP  {p['filename']} ({size/1e6:.1f} MB, 已存在)")
                continue
            dest.unlink()

        last_err = ""
        for attempt in range(1, 4):
            try:
                total = fetch(p["pdf_url"], dest)
                good, size, why = valid_pdf(dest)
                if not good:
                    raise ValueError(f"invalid pdf: {why} ({size} bytes)")
                p.update(status="downloaded", bytes=size, sha256=sha256(dest), error="")
                ok += 1
                log(f"[{i:3}/{len(plan)}] OK    {p['filename']} ({size/1e6:.1f} MB)")
                break
            except urllib.error.HTTPError as e:
                last_err = f"HTTP {e.code}"
                if e.code in (403, 429, 503):
                    wait = 15 * attempt
                else:
                    wait = 3 * attempt
                log(f"[{i:3}/{len(plan)}] WARN  {last_err} (attempt {attempt}) {p.get('arxiv', p['key'])}")
                time.sleep(wait)
            except Exception as e:  # noqa: BLE001
                last_err = f"{type(e).__name__}: {e}"
                log(f"[{i:3}/{len(plan)}] WARN  {last_err[:120]} (attempt {attempt}) {p.get('arxiv', p['key'])}")
                time.sleep(4 * attempt)
        else:
            p.update(status="failed", error=last_err)
            failed += 1
            log(f"[{i:3}/{len(plan)}] FAIL  {p['filename']} :: {last_err[:120]}")
            if dest.exists() and not valid_pdf(dest)[0]:
                dest.unlink()

        PLAN.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
        time.sleep(2.2 if p["kind"] == "arxiv" else 1.0)

    PLAN.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    done = [p for p in plan if p["status"] == "downloaded"]
    total_bytes = sum(p.get("bytes", 0) for p in done)
    log(f"\nDONE: ok={ok} skipped={skipped} failed={failed} available={len(done)}/{sum(1 for p in plan if p['status']!='unavailable')} "
        f"total={total_bytes/1e9:.2f} GB")


if __name__ == "__main__":
    main()
