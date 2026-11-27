# -*- coding: utf-8 -*-
"""Merge three direction result.json files, verify coverage, print stats."""
import json, pathlib
from collections import Counter

OUT = pathlib.Path(__file__).resolve().parent
DIRS = [("语义路由", "semantic-routing"), ("时序预测", "tsf"), ("异常检测", "ad")]

papers = []
for d, f in DIRS:
    rows = json.loads((OUT / f"{f}-result.json").read_text(encoding="utf-8"))
    for r in rows:
        r["direction"] = d
        papers.append(r)

src = json.loads((OUT / "papers_enriched.json").read_text(encoding="utf-8"))["papers"]
src_titles = {p["title"] for p in src}
res_titles = {p["title"] for p in papers}
print("src", len(src), "results", len(papers))
print("missing", src_titles - res_titles)
print("extra", res_titles - src_titles)

print("\nstars by direction:")
for d, _ in DIRS:
    c = Counter(p["stars"] for p in papers if p["direction"] == d)
    print(d, dict(sorted(c.items(), reverse=True)), "total", sum(c.values()))
print("stars overall:", dict(sorted(Counter(p["stars"] for p in papers).items(), reverse=True)))

print("\nTop5 per direction:")
for d, _ in DIRS:
    print("==", d)
    rows = sorted([x for x in papers if x["direction"] == d],
                  key=lambda x: (-x["stars"], -(x["citations"] or 0)))
    for p in rows[:5]:
        print(f'  {p["stars"]}* cites={p["citations"]} | {p["title"][:70]}')

print("\nlow-cite high-value (stars>=4 and cites<50 or null):")
for p in papers:
    c = p["citations"]
    if p["stars"] >= 4 and (c is None or c < 50):
        print(f'  {p["direction"]} | {p["stars"]}* cites={c} | {p["title"][:70]}')

# use counts
print("\nuse counts:", dict(Counter(p["use"] for p in papers)))

(OUT / "all-results.json").write_text(json.dumps(papers, ensure_ascii=False, indent=1), encoding="utf-8")
print("\nwrote all-results.json", len(papers))
