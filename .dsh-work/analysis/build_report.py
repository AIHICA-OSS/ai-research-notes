# -*- coding: utf-8 -*-
"""Build the final cross-direction paper valuation report into 论文PDF/00_论文价值分级.md."""
import json, pathlib

ROOT = pathlib.Path(r"C:\Users\BTPA\Documents\Obsidian Vault\inline review")
OUT = ROOT / ".dsh-work" / "analysis"
papers = json.loads((OUT / "all-results.json").read_text(encoding="utf-8"))
DIRS = ["语义路由", "时序预测", "异常检测"]


def star(s):
    return "★" * s + "☆" * (5 - s)


def cite(c):
    return "未获取" if c is None else str(c)


def clean(t):
    return str(t).replace("|", "/")


def row(p, with_use=True):
    cells = [star(p["stars"]), clean(p["title"]), str(p["year"]), cite(p["citations"]),
             clean(p["verdict"])]
    if with_use:
        cells.append(p["use"])
    return "| " + " | ".join(cells) + " |"


def top_rows(d, n=5):
    ps = sorted([p for p in papers if p["direction"] == d],
                key=lambda x: (-x["stars"], -(x["citations"] or 0)))
    return "\n".join(row(p) for p in ps[:n])


low = [p for p in papers if p["stars"] >= 4 and (p["citations"] is None or p["citations"] < 50)]
low.sort(key=lambda p: (DIRS.index(p["direction"]), -p["stars"], p["citations"] or 0))
low_rows = "\n".join(
    f'| {p["direction"]} | {clean(p["title"])} | {p["year"]} | {cite(p["citations"])} | {star(p["stars"])} | {clean(p["verdict"])} |'
    for p in low)

n5 = sum(1 for p in papers if p["stars"] == 5)
n4 = sum(1 for p in papers if p["stars"] == 4)
n3 = sum(1 for p in papers if p["stars"] == 3)
n2 = sum(1 for p in papers if p["stars"] == 2)

head = f"""---
title: 论文价值分级 · 技术穿刺版
category: 资料库
kind: 论文分级
created: 2026-11-26
paper_total: {len(papers)}
tags:
  - AI研究
  - 论文
---

# 论文价值分级 · 技术穿刺版

> 覆盖 `论文PDF/` 全部 **{len(papers)} 篇**已下载论文，由 3 个方向分析 agent 独立分级后统一汇总（2026-11-26）。
> 评分口径：五维加权 1–5 星 —— 影响力 / 前沿性 / 创新代表性 / 工程可用性 / 与笔记契合；引用数为 OpenAlex 快照（arXiv DOI 优先、标题回退，11 篇未获取）。2025–2026 新论文引用低属正常，不直接降级。
> 逐篇理由与明细：[语义路由](.dsh-work/analysis/semantic-routing-review.md) · [时序预测](.dsh-work/analysis/tsf-review.md) · [异常检测](.dsh-work/analysis/ad-review.md)（机器可读：`all-results.json`）。

## 结论摘要

- **{len(papers)} 篇 = {n5} 必读（5★）+ {n4} 重要（4★）+ {n3} 参考（3★）+ {n2} 背景（2★）**。
- 三方向各 5 篇 5★，建议技术穿刺按「每方向 2 篇主干 + 1 篇前沿」起手。
- **{len(low)} 篇低引用高潜力**：2025–2026 新论文引用尚未积累（vLLM SR、VisualAD、R2-Router 等），价值被引用数掩盖，单列见第四节。
- 跨方向共同趋势：**基础模型化 → 生成式/概率化输出 → 评测务实化 → Agent 化**（详见第五节）。

## 一、语义路由（LLM Routing）Top 5

| 星级 | 论文 | 年份 | 引用 | 价值判断 | 建议 |
| :--- | :--- | ---: | ---: | :--- | :--- |
{top_rows("语义路由")}

## 二、时序预测（TSFM）Top 5

| 星级 | 论文 | 年份 | 引用 | 价值判断 | 建议 |
| :--- | :--- | ---: | ---: | :--- | :--- |
{top_rows("时序预测")}

## 三、异常检测（AD）Top 5

| 星级 | 论文 | 年份 | 引用 | 价值判断 | 建议 |
| :--- | :--- | ---: | ---: | :--- | :--- |
{top_rows("异常检测")}

## 四、低引用高潜力（{len(low)} 篇）

| 方向 | 论文 | 年份 | 引用 | 星级 | 被低估原因 |
| :--- | :--- | ---: | ---: | :--- | :--- |
{low_rows}

## 五、跨方向观察

1. **基础模型化**：时序预测（TimesFM / Chronos-2 / Moirai 2.0 / Toto 2.0）、异常检测（VisualAD / DADA / 表格基础模型）都在把「单任务模型」变成「通用基础模型」；路由侧 EmbedLLM / GraphRouter 也把模型池当成可泛化对象而非固定目标。
2. **生成式/概率化输出成主流**：Sundial 的 TimeFlow Loss 用连续流匹配取代离散量化，Chronos-2 输出极端分位数，Toto 用 Student-t/分位数混合，Aurora 用原型引导流匹配——点预测正在退场，概率分布成为默认交付物。
3. **评测务实化**：LLMRouterBench（39 万实例重测，复杂路由打不过简单基线）、RouterArena（固定层级对照）、TSB-AD / TAB / fev-bench / GIFT-Eval-CTX（真实数据与协变量），都在纠治「自建小基准刷分」。这是技术穿刺最值得先读的一类证据。
4. **Agent 化**：Router-R1（RL 多轮思考-路由-聚合）、EvoRoute（Agent 轨迹自路由）、AD-AGENT（端到端异常检测 agent）把「一次决策」拉长为「多步轨迹决策」，与 2026 趋势一致。

## 六、下一步技术穿刺建议

- **语义路由**：主干 `RouteLLM`（预测式路由事实标准）→ 前沿 `vLLM Semantic Router`（工业系统级，13 类信号 + HaluGate）→ 交叉验证 `R2-Router`（模型 × 预算二维）与 `LLMRouterBench`（评测底座）。注意路线一「向量嵌入语义路由」无对应学术论文（semantic-router 为开源库），穿刺时以 OSS 文档补位。
- **时序预测**：主干 `PatchTST`（patching + 通道独立是 2024–2026 所有 TSFM 的架构底座）→ `TimesFM 1.0`（TSFM 范式文本）→ 生成式 `Sundial` / `Chronos-2` → scaling `Toto 2.0`。先 2 主干 + 1 前沿，再决定是否展开。
- **异常检测**：主干 `PatchCore`（工业视觉精度与工程双范式）→ `AnomalyCLIP`（零样本 AD 枢纽）→ `Dinomaly`（单模型多类统一）→ `VisualAD`（2026 纯视觉新范式）。

## 七、口径与缺口

- 引用未获取 11 篇：N-HiTS、Chronos-2（2025/2026 两版）、Moirai 2.0、TIME、Toto 2.0、Aurora、fev-bench、TempoPFN、MVTec AD、TU Delft 报告——已按定性维度评分，未因缺失降级。
- 语义路由「路线一 向量嵌入语义路由」在论文集中无对应学术论文（semantic-router 属开源库），已由分析员注明。
- 时序预测两篇笔记没有 `#### 重点论文` 段，以 `04` 的 13 篇里程碑对比表 + 26 个关键词节点作为强价值信号。
- 引用快照日期：2026-11-27（OpenAlex）；分级明细可复跑：`.dsh-work/analysis/merge.py`、三份 `*-result.json`。

返回：[[00_论文清单]] · [[00_研究笔记总览]]
"""

(ROOT / "论文PDF" / "00_论文价值分级.md").write_text(head, encoding="utf-8")
print("wrote 00_论文价值分级.md,", len(head), "chars; 5star", n5, "4star", n4, "3star", n3, "2star", n2, "lowcite", len(low))
