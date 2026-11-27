# -*- coding: utf-8 -*-
"""Extract all external links from the 6 research notes and classify paper sources."""
import re, json, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOCS = [
    "01_语义路由_技术概括介绍.md",
    "02_语义路由_前沿论文与技术.md",
    "03_时序预测_技术概括介绍.md",
    "04_时序预测_前沿论文与技术.md",
    "05_异常检测_技术概括介绍.md",
    "06_异常检测_前沿论文与技术.md",
]

link_re = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
url_re = re.compile(r"https?://[^\s)\]>\"']+")

records = []
for doc in DOCS:
    text = (ROOT / doc).read_text(encoding="utf-8")
    for m in link_re.finditer(text):
        label, url = m.group(1), m.group(2)
        records.append({"doc": doc, "label": label, "url": url})
    # also bare URLs not in markdown link syntax
    linked = {r["url"] for r in records if r["doc"] == doc}
    for m in url_re.finditer(text):
        u = m.group(0).rstrip(".,;")
        if u not in linked:
            records.append({"doc": doc, "label": "", "url": u})

# classify
def classify(url):
    u = url.lower()
    if "arxiv.org/abs/" in u:
        m = re.search(r"arxiv\.org/abs/([0-9]{4}\.[0-9]{4,5})(v\d+)?", u)
        return ("arxiv", m.group(1) if m else None)
    if "arxiv.org/pdf/" in u:
        m = re.search(r"arxiv\.org/pdf/([0-9]{4}\.[0-9]{4,5})(v\d+)?", u)
        return ("arxiv", m.group(1) if m else None)
    if "arxiv.org/html/" in u:
        m = re.search(r"arxiv\.org/html/([0-9]{4}\.[0-9]{4,5})(v\d+)?", u)
        return ("arxiv", m.group(1) if m else None)
    if "openreview.net" in u:
        return ("openreview", None)
    if "aclanthology.org" in u:
        return ("acl", None)
    if "openaccess.thecvf.com" in u:
        return ("cvf", None)
    if "jmlr.org" in u:
        return ("jmlr", None)
    if "ojs.aaai.org" in u:
        return ("aaai", None)
    if "kdd.org" in u:
        return ("kdd", None)
    if "pubsonline.informs.org" in u:
        return ("informs", None)
    if "research.google" in u:
        return ("blog", None)
    return ("other", None)

for r in records:
    kind, aid = classify(r["url"])
    r["kind"], r["arxiv"] = kind, aid

out = pathlib.Path(__file__).parent
(out / "links_raw.json").write_text(json.dumps(records, ensure_ascii=False, indent=1), encoding="utf-8")

by_kind = collections.Counter(r["kind"] for r in records)
print("total links:", len(records))
print("by kind:", dict(by_kind))
arxiv = sorted({r["arxiv"] for r in records if r["arxiv"]})
print("unique arxiv ids:", len(arxiv))
print("unique urls:", len({r["url"] for r in records}))
print("unique non-arxiv urls:", len({r["url"] for r in records if not r["arxiv"]}))
for r in records:
    if not r["arxiv"]:
        print(f"  [{r['kind']}] {r['doc'][:2]} {r['url']}")
