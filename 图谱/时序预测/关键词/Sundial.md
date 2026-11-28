---
aliases:
  - "清华 THUML 体系：Timer-XL、Sundial 与 TimeXer"
type: "模型"
category: "时序预测"
year: 2025
venue: "ICML 2025 Oral（Top 1%）"
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 时序预测
---

# Sundial

> **模型** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

THUML 的生成式模型：在万亿点 TimeBench 上预训练，以 TimeFlow Loss 用连续空间流匹配替代离散量化，可毫秒级采样多峰概率轨迹，获 ICML 2025 Oral。


## 文档中的定位

- **机构 / 主要作者**：清华大学 THUML（Yong Liu 等）
- **发表会议与年份**：ICML 2025 Oral（Top 1%）
- **骨干架构与参数规模**：生成式 Transformer + TimeFlow Loss
- **预训练语料规模**：TimeBench（1 万亿时间点）
- **多变量 / 协变量支持**：单变量为主（毫秒级采样）
- **概率输出机制**：连续空间流匹配生成式概率分布
- **原始链接**：arXiv:2502.00816 · GitHub

## 文档摘录

- **[Timer-XL (ICLR 2025)](https://arxiv.org/abs/2410.04803)**：以 2D **TimeAttention** 将 Next-Token Prediction 从一维推广至多变量时空序列。
- **[Sundial (ICML 2025 Oral)](https://arxiv.org/abs/2502.00816)**：在万亿点 TimeBench 预训练，以 **TimeFlow Loss**（连续空间流匹配）替代离散量化，实现毫秒级多峰概率轨迹采样；该团队 2026 年 3 月进一步发布了十亿级串行扩展技术报告 [Timer-S1](https://www.researchgate.net/publication/401600997_Timer-S1_A_Billion-Scale_Time_Series_Foundation_Model_with_Serial_Scaling)。
- **[TimeXer (NeurIPS 2024)](https://arxiv.org/abs/2402.19072)**：面向外生变量预测，通过内生 Patch 自注意力、…

## 原文与代码

- [arXiv:2502.00816](https://arxiv.org/abs/2502.00816)
- [GitHub](https://github.com/thuml/Sundial)
- [Timer-XL (ICLR 2025)](https://arxiv.org/abs/2410.04803)
- [Timer-S1](https://www.researchgate.net/publication/401600997_Timer-S1_A_Billion-Scale_Time_Series_Foundation_Model_with_Serial_Scaling)
- [TimeXer (NeurIPS 2024)](https://arxiv.org/abs/2402.19072)

## 相关条目

- [[TimesFM]]：同为 TSFM 代际代表
- [[Chronos]]：同为 TSFM 代际代表

## 相关术语

- [[流匹配]]：TimeFlow Loss 以连续空间流匹配替代离散量化。
- [[概率预测]]：毫秒级多峰概率轨迹采样的目标。

## 本地论文 PDF

- [[论文PDF/时序预测/2024_TimeXer__arXiv-2402.19072.pdf|2024 · TimeXer]]
- [[论文PDF/时序预测/2024_Timer-XL__arXiv-2410.04803.pdf|2024 · Timer-XL]]
- [[论文PDF/时序预测/2025_Sundial__arXiv-2502.00816.pdf|2025 · Sundial]]
- [[论文PDF/时序预测/2026_Timer-S1__arXiv-2603.04791.pdf|2026 · Timer-S1]]
