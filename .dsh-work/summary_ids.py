# -*- coding: utf-8 -*-
"""Summarize arXiv ids found in the 6 docs: labels, docs, counts."""
import json, pathlib, collections, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
recs = json.loads((ROOT / ".dsh-work" / "links_raw.json").read_text(encoding="utf-8"))
by = collections.defaultdict(lambda: {"labels": [], "docs": collections.Counter(), "urls": set()})
for r in recs:
    if not r["arxiv"]:
        continue
    d = by[r["arxiv"]]
    if r["label"]:
        d["labels"].append(r["label"])
    d["docs"][r["doc"][:2]] += 1
    d["urls"].add(r["url"])

DIR = {"01": "语义路由", "02": "语义路由", "03": "时序预测", "04": "时序预测", "05": "异常检测", "06": "异常检测"}
rows = []
for aid in sorted(by):
    d = by[aid]
    docs = sorted(d["docs"])
    dirs = sorted({DIR[x] for x in docs})
    labels = [l for l in d["labels"] if l]
    rows.append({"id": aid, "dirs": dirs, "docs": docs, "n": sum(d["docs"].values()),
                 "label": labels[0] if labels else "", "labels": labels[:4]})
print("ids:", len(rows))
for r in rows:
    print(f"{r['id']}  {','.join(r['dirs']):6} n={r['n']:<2} {r['label'][:40]:42} | {r['labels']}")
(pathlib.Path(__file__).parent / "arxiv_ids.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
