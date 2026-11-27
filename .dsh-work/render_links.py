# -*- coding: utf-8 -*-
"""Render the complete paper-link list (deduped) + alt/duplicate links."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORK = ROOT / ".dsh-work"
plan = json.loads((WORK / "plan.json").read_text(encoding="utf-8"))

DIR_ORDER = ["语义路由", "时序预测", "异常检测", "通用"]
DIR_TITLE = {"语义路由": "语义路由（LLM Routing）", "时序预测": "时序预测（TSFM）",
             "异常检测": "异常检测（AD）", "通用": "跨方向"}

# ResearchGate duplicates moved to the alternate-links section
ALT_KEYS = {"RG:timer-s1", "RG:forecasting-at-scale"}

# papers only reachable via OpenReview / ACM (blocked to scripts)
EXTRA = [
    dict(direction="语义路由", year="2025?", title="ARES（OpenReview PDF，多轮路由 / KV Cache 亲和）",
         url="https://openreview.net/pdf?id=VbY7iyZuyN", status="unavailable",
         note="OpenReview 403，需浏览器手动下载"),
    dict(direction="时序预测", year="2022",
         title="Reversible Instance Normalization for Accurate Time-Series Forecasting against Distribution Shift (RevIN)",
         url="https://openreview.net/forum?id=cGDAkQo1C0p", status="unavailable",
         note="OpenReview 403，需浏览器手动下载"),
    dict(direction="异常检测", year="2018",
         title="Deep Autoencoding Gaussian Mixture Model for Unsupervised Anomaly Detection (DAGMM)",
         url="https://openreview.net/forum?id=BJJLHbb0-", status="unavailable",
         note="OpenReview 403，需浏览器手动下载"),
    dict(direction="异常检测", year="2019",
         title="Robust Anomaly Detection for Multivariate Time Series through Stochastic Recurrent Neural Network (OmniAnomaly)",
         url="https://www.kdd.org/kdd2019/accepted-papers/view/robust-anomaly-detection-for-multivariate-time-series-through-stochastic-re",
         status="unavailable", note="KDD 2019，ACM DL 付费墙"),
]

items = [p for p in plan if p["key"] not in ALT_KEYS] + EXTRA

out = ["# 正文论文链接总表", "",
       "共 %d 条（含 4 条仅 OpenReview/ACM 可读的论文）。⚠️ = 未能自动获取。" % len(items), ""]
n = 0
for d in DIR_ORDER:
    group = [p for p in items if p["direction"] == d]
    if not group:
        continue
    group.sort(key=lambda p: (p.get("year", ""), p.get("title", "").lower()))
    out.append("## %s（%d 条）" % (DIR_TITLE[d], len(group)))
    out.append("")
    for p in group:
        n += 1
        flag = "  ⚠️未获取" if p["status"] == "unavailable" else ""
        out.append("%d. %s — %s%s — %s" % (n, p["title"].strip(), p.get("year", ""), flag, p.get("url", "")))
    out.append("")

(WORK / "all_papers.md").write_text("\n".join(out), encoding="utf-8")

ALT = [
    ("FrugalGPT — OpenReview 版（TMLR 2024）", "https://openreview.net/forum?id=cSimKw5p6R"),
    ("Hybrid LLM — OpenReview 版（ICLR 2024）", "https://openreview.net/forum?id=02f3mUtqnM"),
    ("R2-Router — OpenReview PDF（ICML 2026）", "https://openreview.net/pdf?id=S3m1tSp8F4"),
    ("TimeXer — OpenReview 版（NeurIPS 2024）", "https://openreview.net/forum?id=INAeUQ04lT"),
    ("OmniRouter — KDD camera-ready PDF", "https://kdd.org/exploration_files/p107_Omnirouter_camera_ready.pdf"),
    ("Kim et al. 时序异常检测评测批判 — AAAI 2022（= arXiv:2109.05257）", "https://ojs.aaai.org/index.php/AAAI/article/view/20680"),
    ("CrossAD — NeurIPS 2025 poster（= arXiv:2510.12489）", "https://neurips.cc/virtual/2025/poster/116814"),
    ("MVTec AD — CVPR 2019 论文页（PDF 见主表）", "https://openaccess.thecvf.com/content/CVPR_2019/html/Bergmann_MVTec_AD_--_A_Comprehensive_Real-World_Dataset_for_Unsupervised_Anomaly_CVPR_2019_paper.html"),
    ("Dinomaly — CVPR 2025 页面（当前 404，论文用 arXiv）", "https://openaccess.thecvf.com/content/CVPR2025/html/Guo_Dinomaly_The_Less_Is_More_Philosophy_in_Multi-Class_Unsupervised_Anomaly_CVPR_2025_paper.html"),
    ("VisualAD — CVPR 2026 页面（当前 404，论文用 arXiv）", "https://openaccess.thecvf.com/content/CVPR2026/html/Hou_VisualAD_Language-Free_Zero-Shot_Anomaly_Detection_via_Vision_Transformer_CVPR_2026_paper.html"),
    ("Timer-S1 — ResearchGate 版（付费墙，已用 arXiv 版）", "https://www.researchgate.net/publication/401600997"),
    ("Forecasting at Scale — ResearchGate 版（付费墙，主表用 INFORMS 链接）", "https://www.researchgate.net/publication/344989540_Forecasting_at_scale"),
]
lines = ["# 重复 / 备用链接（同一论文的其他入口）", ""]
for t, u in ALT:
    lines.append("- %s — %s" % (t, u))
(WORK / "all_alt_links.md").write_text("\n".join(lines), encoding="utf-8")

print("papers:", len(items), "| per dir:", {d: sum(1 for p in items if p['direction'] == d) for d in DIR_ORDER})
