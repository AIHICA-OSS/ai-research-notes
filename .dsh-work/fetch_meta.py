# -*- coding: utf-8 -*-
"""Fetch arXiv metadata for all ids referenced in the 6 notes."""
import json, ssl, pathlib, time, urllib.request, xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORK = ROOT / ".dsh-work"
ctx = ssl.create_default_context(cafile=str(WORK / "ca_full.pem"))
ctx.verify_flags |= ssl.VERIFY_X509_PARTIAL_CHAIN
UA = {"User-Agent": "research-notes-downloader/1.0 (+local archiving)"}

ids = [r["id"] for r in json.loads((WORK / "arxiv_ids.json").read_text(encoding="utf-8"))]
print("ids:", len(ids))

NS = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
meta = {}
for i in range(0, len(ids), 15):
    batch = ids[i:i + 15]
    url = "https://export.arxiv.org/api/query?id_list=" + ",".join(batch) + "&max_results=50"
    for attempt in range(3):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60, context=ctx)
            xml = r.read()
            break
        except Exception as e:  # noqa: BLE001
            print("retry", i, attempt, e)
            time.sleep(5)
    else:
        continue
    root = ET.fromstring(xml)
    for entry in root.findall("a:entry", NS):
        eid = entry.find("a:id", NS).text.strip()
        m = __import__("re").search(r"abs/([^v]+)v?(\d+)?$", eid)
        aid = m.group(1) if m else eid
        title = " ".join(entry.find("a:title", NS).text.split())
        summary = " ".join(entry.find("a:summary", NS).text.split())
        authors = [a.find("a:name", NS).text.strip() for a in entry.findall("a:author", NS)]
        published = entry.find("a:published", NS).text[:10]
        updated = entry.find("a:updated", NS).text[:10]
        pc = entry.find("arxiv:primary_category", NS)
        comment_el = entry.find("arxiv:comment", NS)
        journal_el = entry.find("arxiv:journal_ref", NS)
        doi_el = entry.find("arxiv:doi", NS)
        meta[aid] = {
            "id": aid, "title": title, "summary": summary[:600], "authors": authors,
            "published": published, "updated": updated,
            "category": pc.get("term") if pc is not None else "",
            "comment": " ".join(comment_el.text.split()) if comment_el is not None else "",
            "journal": " ".join(journal_el.text.split()) if journal_el is not None else "",
            "doi": doi_el.text.strip() if doi_el is not None else "",
        }
        print(f"{aid} | {published} | {title[:70]}")
    time.sleep(3.2)

missing = [i for i in ids if i not in meta]
print("\nfetched:", len(meta), "missing:", len(missing), missing)
(WORK / "arxiv_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
