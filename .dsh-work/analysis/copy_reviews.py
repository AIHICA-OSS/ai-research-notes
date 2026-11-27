# -*- coding: utf-8 -*-
"""Copy the three direction review files into the vault (论文PDF/) with frontmatter."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\BTPA\Documents\Obsidian Vault\inline review")
SRC = ROOT / ".dsh-work" / "analysis"
DST = ROOT / "论文PDF"

ITEMS = [
    ("semantic-routing-review.md", "价值分级_语义路由.md", "论文价值分级明细 · 语义路由（LLM Routing）"),
    ("tsf-review.md", "价值分级_时序预测.md", "论文价值分级明细 · 时序预测（TSFM）"),
    ("ad-review.md", "价值分级_异常检测.md", "论文价值分级明细 · 异常检测（AD）"),
]

for src_name, dst_name, title in ITEMS:
    body = (SRC / src_name).read_text(encoding="utf-8")
    fm = f"""---
title: {title}
category: 资料库
kind: 论文分级明细
created: 2026-11-26
tags:
  - AI研究
  - 论文
---

"""
    (DST / dst_name).write_text(fm + body, encoding="utf-8")
    print("wrote", dst_name, len(body), "chars")
