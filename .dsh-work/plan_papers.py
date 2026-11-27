# -*- coding: utf-8 -*-
"""Build the paper download plan: one entry per unique paper referenced by the 6 notes."""
import json, pathlib, re, collections

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORK = ROOT / ".dsh-work"

DIR_BY_DOC = {"01": "语义路由", "02": "语义路由", "03": "时序预测", "04": "时序预测",
              "05": "异常检测", "06": "异常检测"}
INVALID = re.compile(r'[\\/:*?"<>|\r\n\t]')


def slug(s, limit=90):
    s = INVALID.sub("_", s)
    s = re.sub(r"\s+", " ", s).strip(" ._-")
    s = s.replace("__", "_")
    if len(s) > limit:
        s = s[:limit].rsplit(" ", 1)[0].strip(" ._-")
    return s


def short_title(title):
    head = title.split(":")[0].strip()
    if 0 < len(head) <= 46:
        return head
    return title


def clean_venue(meta):
    c = (meta.get("comment") or "").strip()
    c = re.sub(r"\s+", " ", c)
    c = re.sub(r"^(Accepted (at|to|by)\s+|Accepted\s+)", "", c, flags=re.I)
    if len(c) > 60:
        c = c[:60].rsplit(" ", 1)[0]
    if not c:
        c = (meta.get("journal") or "").strip() or "arXiv preprint"
    return c


ids = json.loads((WORK / "arxiv_ids.json").read_text(encoding="utf-8"))
meta = json.loads((WORK / "arxiv_meta.json").read_text(encoding="utf-8"))

plan = []
seen = set()
for row in ids:
    aid = row["id"]
    m = meta[aid]
    dirs = row["dirs"]
    direction = dirs[0] if len(dirs) == 1 else "通用"
    year = m["published"][:4]
    st = short_title(m["title"])
    fname = f"{year}_{slug(st)}__arXiv-{aid}.pdf"
    plan.append({
        "key": "arXiv:" + aid,
        "direction": direction,
        "kind": "arxiv",
        "source_id": "arXiv-" + aid,
        "arxiv": aid,
        "title": m["title"],
        "authors": m["authors"],
        "year": year,
        "venue": clean_venue(m),
        "category": m["category"],
        "url": f"https://arxiv.org/abs/{aid}",
        "pdf_url": f"https://arxiv.org/pdf/{aid}",
        "docs": row["docs"],
        "labels": row["labels"],
        "filename": f"论文PDF/{direction}/{fname}",
        "status": "pending",
    })
    seen.add(aid)

# extra papers: cited in the notes via project page / ResearchGate / OpenReview, arXiv version exists
extras = [
    ("2505.12594", "异常检测", "06", "AD-AGENT（正文以项目主页形式提及，此为 arXiv 论文版）"),
    ("2603.04791", "时序预测", "04", "Timer-S1（正文链接为 ResearchGate 付费墙，此为 arXiv 版）"),
]
for aid, direction, doc, note in extras:
    if aid in seen:
        continue
    m = meta.get(aid)
    if m is None:
        import ssl, urllib.request
        import xml.etree.ElementTree as ET
        ctx = ssl.create_default_context(cafile=str(WORK / "ca_full.pem"))
        ctx.verify_flags |= ssl.VERIFY_X509_PARTIAL_CHAIN
        url = f"https://export.arxiv.org/api/query?id_list={aid}"
        r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "x"}), timeout=60, context=ctx)
        root = ET.fromstring(r.read())
        ns = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
        e = root.find("a:entry", ns)
        m = {
            "id": aid, "title": " ".join(e.find("a:title", ns).text.split()),
            "authors": [a.find("a:name", ns).text for a in e.findall("a:author", ns)],
            "published": e.find("a:published", ns).text[:10],
            "comment": (e.find("arxiv:comment", ns).text if e.find("arxiv:comment", ns) is not None else ""),
            "journal": (e.find("arxiv:journal_ref", ns).text if e.find("arxiv:journal_ref", ns) is not None else ""),
            "category": e.find("arxiv:primary_category", ns).get("term"),
        }
        meta[aid] = m
    year = m["published"][:4]
    st = short_title(m["title"])
    plan.append({
        "key": "arXiv:" + aid, "direction": direction, "kind": "arxiv",
        "source_id": "arXiv-" + aid, "arxiv": aid, "title": m["title"],
        "authors": m["authors"], "year": year, "venue": clean_venue(m),
        "category": m["category"], "url": f"https://arxiv.org/abs/{aid}",
        "pdf_url": f"https://arxiv.org/pdf/{aid}", "docs": [doc],
        "labels": [], "filename": f"论文PDF/{direction}/{year}_{slug(st)}__arXiv-{aid}.pdf",
        "status": "pending", "note": note,
    })

# non-arXiv papers cited in the notes (direct PDFs)
nonarxiv = [
    dict(key="ACL:2026.findings-emnlp.2072", direction="语义路由", kind="acl",
         source_id="EMNLP-2026", title="A Systematic Survey of Large Language Model Routing",
         authors=[], year="2026", venue="Findings of EMNLP 2026",
         url="https://aclanthology.org/2026.findings-emnlp.2072.pdf",
         pdf_url="https://aclanthology.org/2026.findings-emnlp.2072.pdf", docs=["01", "02"],
         filename="论文PDF/语义路由/2026_A Systematic Survey of LLM Routing__EMNLP-2026.pdf"),
    dict(key="ACL:2026.findings-eacl.160", direction="语义路由", kind="acl",
         source_id="EACL-2026", title="DeepSieve: Information Sieving via LLM-as-a-Knowledge-Router",
         authors=[], year="2026", venue="Findings of EACL 2026",
         url="https://aclanthology.org/2026.findings-eacl.160.pdf",
         pdf_url="https://aclanthology.org/2026.findings-eacl.160.pdf", docs=["01"],
         filename="论文PDF/语义路由/2026_DeepSieve__EACL-2026.pdf"),
    dict(key="PMLR:ruff18a", direction="异常检测", kind="pmlr",
         source_id="ICML-2018", title="Deep One-Class Classification",
         authors=["Lukas Ruff", "Nico Görnitz", "Lucas Deecke"], year="2018",
         venue="ICML 2018 (PMLR 80)", url="https://proceedings.mlr.press/v80/ruff18a.html",
         pdf_url="https://proceedings.mlr.press/v80/ruff18a/ruff18a.pdf", docs=["05"],
         filename="论文PDF/异常检测/2018_Deep One-Class Classification__ICML-2018.pdf"),
    dict(key="JMLR:19-011", direction="异常检测", kind="jmlr",
         source_id="JMLR-2019", title="PyOD: A Python Toolbox for Scalable Outlier Detection",
         authors=["Yue Zhao", "Zain Nasrullah", "Zheng Li"], year="2019",
         venue="JMLR 20(96), 2019", url="https://www.jmlr.org/papers/volume20/19-011/19-011.pdf",
         pdf_url="https://www.jmlr.org/papers/volume20/19-011/19-011.pdf", docs=["05"],
         filename="论文PDF/异常检测/2019_PyOD A Python Toolbox__JMLR-2019.pdf"),
    dict(key="CCS:deeplog", direction="异常检测", kind="conference",
         source_id="CCS-2017", title="DeepLog: Anomaly Detection and Diagnosis from System Logs through Deep Learning",
         authors=["Min Du", "Feifei Li", "Guineng Zheng"], year="2017",
         venue="ACM CCS 2017", url="https://users.cs.utah.edu/~lifeifei/papers/deeplog.pdf",
         pdf_url="https://users.cs.utah.edu/~lifeifei/papers/deeplog.pdf", docs=["05"],
         filename="论文PDF/异常检测/2017_DeepLog__CCS-2017.pdf"),
    dict(key="CVPR:mvtec", direction="异常检测", kind="cvf",
         source_id="CVPR-2019", title="MVTec AD -- A Comprehensive Real-World Dataset for Unsupervised Anomaly Detection",
         authors=["Paul Bergmann", "Michael Fauser", "David Sattlegger"], year="2019",
         venue="CVPR 2019", url="https://openaccess.thecvf.com/content_CVPR_2019/html/Bergmann_MVTec_AD_--_A_Comprehensive_Real-World_Dataset_for_Unsupervised_Anomaly_CVPR_2019_paper.html",
         pdf_url="https://openaccess.thecvf.com/content_CVPR_2019/papers/Bergmann_MVTec_AD_--_A_Comprehensive_Real-World_Dataset_for_Unsupervised_Anomaly_CVPR_2019_paper.pdf",
         docs=["05"],
         filename="论文PDF/异常检测/2019_MVTec AD__CVPR-2019.pdf"),
    dict(key="TU Delft:telemetry-2026", direction="异常检测", kind="report",
         source_id="TU-Delft-2026", title="Multi-modal Telemetry Fault Coverage (TU Delft technical report, 2026)",
         authors=[], year="2026", venue="TU Delft repository, 2026",
         url="https://repository.tudelft.nl/file/File_368e65a3-682c-489a-9040-d1dbd32018bb",
         pdf_url="https://repository.tudelft.nl/file/File_368e65a3-682c-489a-9040-d1dbd32018bb",
         docs=["05"],
         filename="论文PDF/异常检测/2026_多模态遥测故障覆盖研究__TU-Delft-2026.pdf"),
]
for e in nonarxiv:
    e.setdefault("labels", [])
    e["status"] = "pending"
    plan.append(e)

# unavailable (paywall / blocked) — keep for the manifest so the list is complete
unavailable = [
    dict(key="INFORMS:m5", direction="时序预测", kind="paywall",
         title="Forecasting at Scale (M5 competition, INFORMS Interfaces)",
         year="2024", venue="INFORMS Interfaces 2024",
         url="https://pubsonline.informs.org/doi/10.1287/inte.2024.0126",
         docs=["03"], status="unavailable", note="出版商 403/付费墙，脚本无法合法下载"),
    dict(key="OpenReview:R6kJtWsTGy", direction="异常检测", kind="blocked",
         title="TSB-AD: Towards a Comprehensive Benchmark for Time-Series Anomaly Detection (ICLR 2025)",
         year="2025", venue="ICLR 2025 (OpenReview)",
         url="https://openreview.net/forum?id=R6kJtWsTGy", docs=["05", "06"],
         status="unavailable", note="OpenReview 对脚本请求返回 403，需浏览器手动下载"),
    dict(key="ICDM:isolationforest", direction="异常检测", kind="landing",
         title="Isolation Forest (ICDM 2008)",
         year="2008", venue="ICDM 2008",
         url="https://www.semanticscholar.org/paper/Isolation-Based-Anomaly-Detection-Liu-Ting/dcd9f5d61bc9a70c40be84a8d78fbee822ffcd9e",
         docs=["05"], status="unavailable", note="仅检索页链接，未找到可直连的开放 PDF"),
    dict(key="CSUR:chandola2009", direction="异常检测", kind="landing",
         title="Anomaly Detection: A Survey (ACM Computing Surveys, 2009)",
         year="2009", venue="ACM Computing Surveys 41(3)",
         url="https://scispace.com/papers/anomaly-detection-a-survey-1x33g9m0a3",
         docs=["05"], status="unavailable", note="仅检索页链接，未找到可直连的开放 PDF"),
    dict(key="RG:timer-s1", direction="时序预测", kind="paywall",
         title="Timer-S1: A Billion-Scale Time Series Foundation Model with Serial Scaling (ResearchGate)",
         year="2026", venue="ResearchGate", url="https://www.researchgate.net/publication/401600997",
         docs=["04"], status="unavailable",
         note="ResearchGate 403/付费墙；已改用 arXiv:2603.04791 版本下载"),
    dict(key="RG:forecasting-at-scale", direction="时序预测", kind="paywall",
         title="Forecasting at Scale (ResearchGate copy)",
         year="2018", venue="ResearchGate",
         url="https://www.researchgate.net/publication/344989540_Forecasting_at_scale",
         docs=["03"], status="unavailable", note="ResearchGate 403/付费墙，未获取"),
]
plan.extend(unavailable)

# sanity: unique filenames
names = collections.Counter(p.get("filename") for p in plan if p.get("filename"))
dups = [n for n, c in names.items() if c > 1]
assert not dups, dups

counts = collections.Counter(p["direction"] for p in plan)
print("papers:", len(plan), "| downloaded-plan:", sum(1 for p in plan if p["status"] == "pending"))
print("by direction:", dict(counts))
print("filename max len:", max(len(p["filename"]) for p in plan if p.get("filename")))
for p in plan:
    print(f"  {p['direction']:4} {p.get('year','')} {p['title'][:64]:66} -> {p.get('filename','(unavailable)')}")

(WORK / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
