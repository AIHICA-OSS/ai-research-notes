# -*- coding: utf-8 -*-
"""Final pass: remove remaining third-person pronouns in the three pieces."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\BTPA\Documents\Obsidian Vault\inline review\技术穿透")

EDITS = {
    "语义路由篇.md": [
        ("网关的模块边界与可观测闭环是它们给不了的", "网关的模块边界与可观测闭环是单篇算法给不了的"),
    ],
    "时序预测篇.md": [
        ("Aurora 把它推进到多模态", "Aurora 把这条路线推进到多模态"),
        ("读它是为判断后续模型的「新」到底新在哪", "读这篇是为判断后续模型的「新」到底新在哪"),
        ("120M 的容量上限决定它不适合超大规模多目标（数千变量）场景",
         "120M 的容量上限不够支撑超大规模多目标（数千变量）场景"),
        ("时序基础模型及其推理管线", "时序基础模型以及配套推理管线"),
    ],
    "异常检测篇.md": [
        ("**为什么先读它**：它是「用可解释判据替代纯误差」的代表，读懂它才知道 CATCH/DADA 在改进什么。",
         "**为什么先读**：这篇是「用可解释判据替代纯误差」的代表，读懂才知道 CATCH/DADA 在改进什么。"),
        ("限制其对异常区域的表达能力", "限制对异常区域的表达能力"),
    ],
}

for fn, subs in EDITS.items():
    p = ROOT / fn
    t = p.read_text(encoding="utf-8")
    for old, new in subs:
        if old not in t:
            print("MISS:", fn, old[:40])
        t = t.replace(old, new)
    p.write_text(t, encoding="utf-8")
    print("updated:", fn)
