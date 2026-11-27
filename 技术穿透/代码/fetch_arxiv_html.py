# -*- coding: utf-8 -*-
"""Download an arXiv paper's HTML version and flatten it to plain text.

Usage:
    python fetch_arxiv_html.py 2510.15821 [out_dir] [--cafile path/to/ca.pem]

Only the Python standard library is required. If the machine has a TLS
interception proxy (some corporate networks do), pass --cafile pointing to
a PEM bundle that the proxy trusts, e.g. the full Windows root store export.

Output: <out_dir>/<arxiv-id>.txt  (default out_dir = ./paper-text)
"""
from __future__ import annotations

import argparse
import html
import pathlib
import re
import ssl
import urllib.request


def fetch(aid: str, out_dir: pathlib.Path, cafile: str | None = None) -> pathlib.Path:
    ctx = ssl.create_default_context(cafile=cafile) if cafile else ssl.create_default_context()
    last_err = None
    for url in (f"https://arxiv.org/html/{aid}",
                f"https://ar5iv.labs.arxiv.org/html/{aid}"):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=90, context=ctx) as resp:
                raw = resp.read().decode("utf-8", "replace")
            text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
            text = re.sub(r"<[^>]+>", "\n", text)
            text = html.unescape(text)
            text = re.sub(r"[ \t]+", " ", text)
            text = re.sub(r"\n\s*\n+", "\n\n", text)
            out_dir.mkdir(parents=True, exist_ok=True)
            out = out_dir / f"{aid.replace('/', '_')}.txt"
            out.write_text(text, encoding="utf-8")
            print(f"OK  {url}  ->  {out}  ({len(text)} chars)")
            return out
        except Exception as exc:  # noqa: BLE001 - report and try next mirror
            last_err = exc
            print(f"FAIL {url}: {exc!r}")
    raise SystemExit(f"all mirrors failed for {aid}: {last_err!r}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("arxiv_id")
    ap.add_argument("out_dir", nargs="?", default="paper-text")
    ap.add_argument("--cafile", default=None)
    args = ap.parse_args()
    fetch(args.arxiv_id, pathlib.Path(args.out_dir), args.cafile)
