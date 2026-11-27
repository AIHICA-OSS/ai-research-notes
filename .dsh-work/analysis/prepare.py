# -*- coding: utf-8 -*-
"""Prepare enriched paper data (metadata + abstract + OpenAlex citations) for multi-agent valuation."""
import json, pathlib, ssl, urllib.request, urllib.parse, time, re, difflib

ROOT = pathlib.Path(__file__).resolve().parents[2]
WORK = ROOT / ".dsh-work"
OUT = WORK / "analysis"
OUT.mkdir(parents=True, exist_ok=True)

plan = json.loads((WORK / "plan.json").read_text(encoding="utf-8"))
meta = json.loads((WORK / "arxiv_meta.json").read_text(encoding="utf-8"))

ctx = ssl.create_default_context(cafile=str(WORK / "ca_full.pem"))
ctx.verify_flags |= ssl.VERIFY_X509_PARTIAL_CHAIN
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"

def oalex(url, retries=2):
    last = None
    for i in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=45, context=ctx) as r:
                return json.loads(r.read())
        except Exception as e:
            last = e
            if i == retries:
                raise
            time.sleep(1.5)

papers = []
skipped = []
for p in plan:
    if p.get("status") != "downloaded":
        skipped.append(p.get("title"))
        continue
    aid = (p.get("arxiv") or "").lower()
    m = meta.get(aid) if aid else None
    papers.append({
        "key": p.get("key"), "direction": p.get("direction"), "year": p.get("year"),
        "title": p.get("title"), "authors": p.get("authors") or [],
        "venue": p.get("venue"), "arxiv_id": aid, "url": p.get("url"),
        "local_file": p.get("filename"), "docs": p.get("docs") or [],
        "labels": p.get("labels") or [],
        "abstract": (m or {}).get("summary", ""),
        "published": (m or {}).get("published", ""),
        "citations": None, "cites_src": "", "matched_title": "",
    })
print(f"downloaded papers: {len(papers)}; skipped(not downloaded): {len(skipped)}")

arxiv_map = {}
for p in papers:
    if p["arxiv_id"]:
        arxiv_map["10.48550/arxiv." + p["arxiv_id"]] = p

dois = list(arxiv_map)
B = 40
for i in range(0, len(dois), B):
    batch = dois[i:i + B]
    f = "|".join("doi:" + d for d in batch)
    url = "https://api.openalex.org/works?filter=" + urllib.parse.quote(f, safe=":|.") + \
          "&per-page=200&select=doi,cited_by_count,title,publication_year"
    try:
        d = oalex(url)
        for w in d.get("results", []):
            wd = (w.get("doi") or "").lower()
            wd = wd[len("https://doi.org/"):] if wd.startswith("https://doi.org/") else wd
            p = arxiv_map.get(wd)
            if p is not None:
                c = w.get("cited_by_count")
                if c is not None and (p["citations"] is None or c > p["citations"]):
                    p["citations"] = c
                    p["cites_src"] = "openalex-arxiv-doi"
                    p["matched_title"] = w.get("title")
    except Exception as e:
        print("batch fail", i, repr(e)[:150])
    print(f"batch {i // B + 1}: processed {min(i + B, len(dois))}/{len(dois)}")
    time.sleep(0.8)

def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()

missing = [p for p in papers if p["citations"] is None]
print(f"missing after doi batch: {len(missing)}")
for idx, p in enumerate(missing):
    t = p["title"]
    try:
        q = urllib.parse.quote(norm(t)[:180])
        url = ("https://api.openalex.org/works?filter=title.search:" + q +
               "&per-page=5&select=doi,cited_by_count,title,publication_year")
        d = oalex(url)
        best, bestscore = None, 0.0
        for w in d.get("results", []):
            score = difflib.SequenceMatcher(None, norm(w.get("title")), norm(t)).ratio()
            if score > bestscore and score >= 0.72:
                bestscore, best = score, w
        if best is not None:
            p["citations"] = best.get("cited_by_count")
            p["cites_src"] = "openalex-title"
            p["matched_title"] = best.get("title")
            p["match_score"] = round(bestscore, 2)
    except Exception as e:
        print("title fail", t[:50], repr(e)[:120])
    if (idx + 1) % 10 == 0:
        print(f"title fallback {idx + 1}/{len(missing)}")
    time.sleep(0.5)

# summary stats
from collections import Counter, defaultdict
by_dir = defaultdict(list)
for p in papers:
    by_dir[p["direction"]].append(p)
for d, ps in by_dir.items():
    got = [p["citations"] for p in ps if p["citations"] is not None]
    print(f"{d}: {len(ps)} papers, citations found {len(got)}, median {sorted(got)[len(got)//2] if got else 'NA'}")

(OUT / "papers_enriched.json").write_text(json.dumps({
    "generated": time.strftime("%Y-%m-%dT%H:%M:%S"),
    "note": "citations from OpenAlex (arXiv DOI first, title search fallback). null = not found.",
    "papers": papers,
    "skipped_not_downloaded": skipped,
}, ensure_ascii=False, indent=1), encoding="utf-8")

name_map = {"语义路由": "semantic-routing", "时序预测": "tsf", "异常检测": "ad"}
for d, ps in by_dir.items():
    fn = OUT / (name_map.get(d, d) + "-papers.json")
    fn.write_text(json.dumps(ps, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", fn.name, len(ps))
print("done")
