# -*- coding: utf-8 -*-
"""Probe non-arXiv candidate paper links: status, content-type, final URL."""
import json, ssl, pathlib, urllib.request, urllib.error, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
ctx = ssl.create_default_context(cafile=str(ROOT / ".dsh-work" / "ca_bundle.pem"))
ctx.verify_flags |= ssl.VERIFY_X509_PARTIAL_CHAIN
UA = {"User-Agent": "Mozilla/5.0 (compatible; research-notes-downloader/1.0)"}

records = json.loads((ROOT / ".dsh-work" / "links_raw.json").read_text(encoding="utf-8"))
urls = []
for r in records:
    if r["arxiv"]:
        continue
    u = r["url"]
    host = u.split("/")[2].lower()
    if any(h in host for h in ("github.com", "huggingface.co", "docs.", "openrouter.ai",
                               "vllm-sr.ai", "vllm.ai", "cloud.google.com", "research.google",
                               "salesforce.com", "lmsys.org", "aurelio.ai", "withmartian.com",
                               "notdiamond.ai")) and "arxiv" not in host:
        continue
    if u not in urls:
        urls.append(u)

print("probing", len(urls), "urls")
out = []
for u in urls:
    item = {"url": u}
    try:
        req = urllib.request.Request(u, headers=UA)
        resp = urllib.request.urlopen(req, timeout=25, context=ctx)
        body = resp.read(1024)
        item.update(status=resp.status, ctype=resp.headers.get("Content-Type"),
                    final=resp.geturl(), magic=body[:5].decode("latin-1"))
        item["len_hdr"] = resp.headers.get("Content-Length")
    except urllib.error.HTTPError as e:
        item.update(status=e.code, error=str(e)[:120])
    except Exception as e:  # noqa: BLE001
        item.update(status=None, error=str(e)[:160])
    out.append(item)
    print(f"{item.get('status')} {str(item.get('ctype'))[:30]:30} {u[:100]}")
    if item.get("magic"):
        print("      magic:", item["magic"], "->", item.get("final", "")[:110])

(Root := ROOT / ".dsh-work" / "probe_nonarxiv.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
