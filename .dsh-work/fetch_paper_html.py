# -*- coding: utf-8 -*-
"""Download arXiv HTML versions and flatten to text for results extraction."""
import re, html, ssl, urllib.request, pathlib, time

ROOT = pathlib.Path(r"C:\Users\BTPA\Documents\Obsidian Vault\inline review")
OUT = ROOT / ".dsh-work" / "pdfs_text"
OUT.mkdir(parents=True, exist_ok=True)

ctx = ssl.create_default_context(cafile=str(ROOT / ".dsh-work" / "ca_full.pem"))
ctx.verify_flags |= ssl.VERIFY_X509_PARTIAL_CHAIN

TARGETS = {
    "vllm_sr": "2603.04444",
    "chronos2": "2510.15821",
    "catch": "2410.12261",
}

for name, aid in TARGETS.items():
    got = False
    for url in (f"https://arxiv.org/html/{aid}", f"https://ar5iv.labs.arxiv.org/html/{aid}"):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=90, context=ctx) as r:
                raw = r.read().decode("utf-8", "replace")
            text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
            text = re.sub(r"<[^>]+>", "\n", text)
            text = html.unescape(text)
            text = re.sub(r"[ \t]+", " ", text)
            text = re.sub(r"\n\s*\n+", "\n\n", text)
            p = OUT / f"{name}.txt"
            p.write_text(text, encoding="utf-8")
            print(name, "OK", url, "chars", len(text))
            got = True
            break
        except Exception as e:
            print(name, "FAIL", url, repr(e)[:120])
    if not got:
        print(name, "ALL FAILED")
    time.sleep(1)
