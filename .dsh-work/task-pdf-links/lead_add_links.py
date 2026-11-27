# -*- coding: utf-8 -*-
"""Lead 补链：Timer-S1（Sundial/Timer-XL/TimeXer 正文明确提及）与 PyOD 2019（表格路线正文提及）。"""
import csv
import os
import re

VAULT = os.getcwd()
rows = list(csv.DictReader(open(os.path.join(VAULT, "论文PDF", "manifest.csv"), encoding="utf-8-sig")))
by_title = {r["title"]: r for r in rows}

additions = {
    "图谱/时序预测/关键词/Sundial.md": "Timer-S1: A Billion-Scale Time Series Foundation Model with Serial Scaling",
    "图谱/时序预测/关键词/Timer-XL.md": "Timer-S1: A Billion-Scale Time Series Foundation Model with Serial Scaling",
    "图谱/时序预测/关键词/TimeXer.md": "Timer-S1: A Billion-Scale Time Series Foundation Model with Serial Scaling",
    "图谱/异常检测/关键词/表格与通用异常检测.md": "PyOD: A Python Toolbox for Scalable Outlier Detection",
}

for rel, title in additions.items():
    row = by_title.get(title)
    if not row:
        raise SystemExit("manifest title not found: " + title)
    target = row["local_file"].replace("\\", "/")
    short = re.split(r"[:：]", title)[0].strip()
    if len(short) > 60:
        short = short[:60].rstrip()
    display = "%s · %s" % (row["year"], short)
    new_line = "- [[%s|%s]]" % (target, display)
    path = os.path.join(VAULT, rel.replace("/", os.sep))
    text = open(path, encoding="utf-8").read()
    m = re.search(r"(## 本地论文 PDF\n\n)((?:- \[\[[^\n]+\]\]\n?)+)(\s*)$", text)
    if not m:
        raise SystemExit("section not found: " + rel)
    bullets = [ln.strip() for ln in m.group(2).splitlines() if ln.strip()]
    if any(target in b for b in bullets):
        print("already linked:", rel, target)
        continue
    bullets.append(new_line)

    def sort_key(line):
        mm = re.match(r"- \[\[[^\]|]+\|(\d{4}) · (.+?)\]\]$", line)
        return (mm.group(1), mm.group(2)) if mm else ("9999", line)

    bullets.sort(key=sort_key)
    new_section = "## 本地论文 PDF\n\n" + "\n".join(bullets) + "\n"
    text = text[: m.start()] + new_section + text[m.end():]
    # 保证末尾只有一个换行
    text = text.rstrip("\n") + "\n"
    open(path, "w", encoding="utf-8", newline="\n").write(text)
    print("added:", rel, "->", target)
