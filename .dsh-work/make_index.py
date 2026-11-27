# -*- coding: utf-8 -*-
"""Generate 论文PDF/00_论文清单.md + manifest.csv from plan.json (single source of truth)."""
import csv, json, pathlib, collections
from datetime import datetime

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORK = ROOT / ".dsh-work"
plan = json.loads((WORK / "plan.json").read_text(encoding="utf-8"))

DIR_ORDER = ["语义路由", "时序预测", "异常检测", "通用"]
DIR_TITLE = {"语义路由": "语义路由（LLM Routing）", "时序预测": "时序预测（TSFM）",
             "异常检测": "异常检测（AD）", "通用": "跨方向"}

# 同一论文的 ResearchGate 重复入口，合并进 INFO 行，不再单列
ALT_KEYS = {"RG:timer-s1", "RG:forecasting-at-scale"}
# 只在 OpenReview / ACM 页面可读、没有可抓 PDF 的论文
EXTRA_UNAVAILABLE = [
    dict(direction="语义路由", title="ARES（OpenReview PDF，多轮路由 / KV Cache 亲和）",
         year="2025", url="https://openreview.net/pdf?id=VbY7iyZuyN",
         note="OpenReview 403，需浏览器手动下载"),
    dict(direction="时序预测",
         title="Reversible Instance Normalization for Accurate Time-Series Forecasting against Distribution Shift (RevIN)",
         year="2022", url="https://openreview.net/forum?id=cGDAkQo1C0p",
         note="OpenReview 403，需浏览器手动下载"),
    dict(direction="异常检测",
         title="Deep Autoencoding Gaussian Mixture Model for Unsupervised Anomaly Detection (DAGMM)",
         year="2018", url="https://openreview.net/forum?id=BJJLHbb0-",
         note="OpenReview 403，需浏览器手动下载"),
    dict(direction="异常检测",
         title="Robust Anomaly Detection for Multivariate Time Series through Stochastic Recurrent Neural Network (OmniAnomaly)",
         year="2019",
         url="https://www.kdd.org/kdd2019/accepted-papers/view/robust-anomaly-detection-for-multivariate-time-series-through-stochastic-re",
         note="KDD 2019，ACM DL 付费墙"),
]

plan = [p for p in plan if p.get("key") not in ALT_KEYS]
for e in EXTRA_UNAVAILABLE:
    plan.append(dict(e, status="unavailable", authors=[], venue="", filename=""))

downloaded = [p for p in plan if p["status"] == "downloaded"]
unavailable = [p for p in plan if p["status"] == "unavailable"]
failed = [p for p in plan if p["status"] not in ("downloaded", "unavailable")]


def authors_short(names, n=2):
    if not names:
        return "—"
    names = [x.replace("\n", " ").strip() for x in names]
    s = ", ".join(names[:n])
    if len(names) > n:
        s += " 等"
    return s


def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")


import re as _re

VENUE_OK = _re.compile(r"(ICLR|NeurIPS|ICML|AAAI|CVPR|ECCV|ICCV|ACL|EMNLP|NAACL|KDD|VLDB|ICDM|BMVC|ICPR|TMLR|JMLR|Findings|Interfaces|AAAI|SIGMOD|CCS|Technical Report)", _re.I)
VENUE_NOISE = _re.compile(r"(\d+\s+pages|figures|\btables\b|code is available|to be appear|work funded|project page|under review|preprint|submitted)", _re.I)


def venue_display(v, kind=""):
    if kind == "report":
        return v or "Technical Report"
    v = (v or "").strip()
    if not v or VENUE_NOISE.search(v) or not VENUE_OK.search(v):
        return "arXiv preprint"
    return v[:60]


lines = []
lines.append("---")
lines.append("title: 论文 PDF 库 · 全量清单")
lines.append("category: 资料库")
lines.append("kind: 论文清单")
lines.append("created: %s" % datetime.now().strftime("%Y-%m-%d"))
lines.append("paper_total: %d" % len(plan))
lines.append("paper_downloaded: %d" % len(downloaded))
lines.append("tags:")
lines.append("  - AI研究")
lines.append("  - 论文")
lines.append("---")
lines.append("")
lines.append("# 论文 PDF 库 · 全量清单")
lines.append("")
lines.append("> 本目录收录 6 篇研究笔记正文中出现的全部论文/技术报告：去重后 **%d 条引用**，"
             "成功下载 **%d 篇 PDF**（%.2f GB）%s。"
             % (len(plan), len(downloaded), sum(p.get("bytes", 0) for p in downloaded) / 1e9,
                "，另有 **%d 条**因付费墙或反爬限制未能自动获取（见文末）" % len(unavailable) if unavailable else ""))
lines.append(">")
lines.append("> 文件命名规则：`年份_短标题__来源编号.pdf`；按方向分目录存放，PDF 均可点击直接打开。")
lines.append("> 生成脚本与原始清单（JSON/CSV）见 `.dsh-work/plan.json`、`论文PDF/manifest.csv`。")
lines.append("")

for d in DIR_ORDER:
    items = [p for p in downloaded if p["direction"] == d]
    if not items:
        continue
    items.sort(key=lambda p: (p.get("year", ""), p.get("title", "").lower()))
    lines.append("## %s（%d 篇）" % (DIR_TITLE.get(d, d), len(items)))
    lines.append("")
    lines.append("| # | 论文 | 年份 | 会议 / 期刊 | 作者 | 本地 PDF | 原文链接 |")
    lines.append("|---|---|---|---|---|---|---|")
    for i, p in enumerate(items, 1):
        rel = p["filename"]
        link = "[[%s|PDF]]" % rel
        url = p.get("url", "")
        src = url.replace("|", "%%7C") if url else ""
        lines.append("| %d | %s | %s | %s | %s | %s | %s |" % (
            i, esc(p["title"]), p.get("year", ""), esc(venue_display(p.get("venue", ""), p.get("kind", ""))),
            esc(authors_short(p.get("authors"))), link, src))
    lines.append("")

if unavailable:
    lines.append("## 未自动获取（%d 条）" % len(unavailable))
    lines.append("")
    lines.append("| # | 论文 | 年份 | 原因 | 原始链接 |")
    lines.append("|---|---|---|---|---|")
    for i, p in enumerate(unavailable, 1):
        lines.append("| %d | %s | %s | %s | %s |" % (
            i, esc(p["title"]), p.get("year", ""), esc(p.get("note", "")), p.get("url", "")))
    lines.append("")

if failed:
    lines.append("## 下载失败待重试（%d 条）" % len(failed))
    lines.append("")
    for p in failed:
        lines.append("- %s — `%s`" % (p["title"], p.get("error", "")))
    lines.append("")

lines.append("---")
lines.append("")
lines.append("返回：[[00_研究笔记总览]] · [[图谱/00_图谱索引|图谱索引]]")
lines.append("")

out_md = ROOT / "论文PDF" / "00_论文清单.md"
out_md.parent.mkdir(parents=True, exist_ok=True)
out_md.write_text("\n".join(lines), encoding="utf-8")

with (ROOT / "论文PDF" / "manifest.csv").open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["direction", "year", "title", "authors", "venue", "source", "arxiv_id",
                "local_file", "original_url", "status", "bytes", "sha256", "note"])
    for p in sorted(plan, key=lambda x: (DIR_ORDER.index(x["direction"]), x.get("year", ""), x["title"])):
        w.writerow([p["direction"], p.get("year", ""), p["title"],
                    "; ".join(p.get("authors", [])[:6]), p.get("venue", ""),
                    p.get("source_id", ""), p.get("arxiv", ""), p.get("filename", ""),
                    p.get("url", ""), p["status"], p.get("bytes", ""), p.get("sha256", ""),
                    p.get("note", "")])

print("wrote", out_md)
print("downloaded:", len(downloaded), "unavailable:", len(unavailable), "failed:", len(failed))
by = collections.Counter(p["direction"] for p in downloaded)
print("by direction:", dict(by))
