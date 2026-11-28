---
aliases:
  - "Timer & Timer-XL"
  - "清华 THUML 体系：Timer-XL、Sundial 与 TimeXer"
type: "模型"
category: "时序预测"
year: 2025
venue: "ICML 2024 / ICLR 2025"
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 时序预测
---

# Timer-XL

> **模型** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

THUML 的长上下文 Decoder-only 模型：用 2D TimeAttention 把 Next-Token Prediction 从一维点级推广到多变量时空序列，原生支持多变量与协变量。


## 文档中的定位

- **机构 / 主要作者**：清华大学 THUML（Yong Liu, Mingsheng Long 等）
- **发表会议与年份**：ICML 2024 / ICLR 2025
- **骨干架构与参数规模**：长上下文 Decoder-only + 2D TimeAttention
- **预训练语料规模**：大规模跨领域长上下文语料
- **多变量 / 协变量支持**：原生多变量与协变量
- **概率输出机制**：自回归点/多步预测
- **原始链接**：Timer · Timer-XL · GitHub

## 文档摘录

- **[Timer-XL (ICLR 2025)](https://arxiv.org/abs/2410.04803)**：以 2D **TimeAttention** 将 Next-Token Prediction 从一维推广至多变量时空序列。
- **[Sundial (ICML 2025 Oral)](https://arxiv.org/abs/2502.00816)**：在万亿点 TimeBench 预训练，以 **TimeFlow Loss**（连续空间流匹配）替代离散量化，实现毫秒级多峰概率轨迹采样；该团队 2026 年 3 月进一步发布了十亿级串行扩展技术报告 [Timer-S1](https://www.researchgate.net/publication/401600997_Timer-S1_A_Billion-Scale_Time_Series_Foundation_Model_with_Serial_Scaling)。
- **[TimeXer (NeurIPS 2024)](https://arxiv.org/abs/2402.19072)**：面向外生变量预测，通过内生 Patch 自注意力、…

## 原文与代码

- [Timer](https://arxiv.org/abs/2402.02368)
- [Timer-XL](https://arxiv.org/abs/2410.04803)
- [GitHub](https://github.com/thuml/Timer-XL)
- [Sundial (ICML 2025 Oral)](https://arxiv.org/abs/2502.00816)
- [Timer-S1](https://www.researchgate.net/publication/401600997_Timer-S1_A_Billion-Scale_Time_Series_Foundation_Model_with_Serial_Scaling)
- [TimeXer (NeurIPS 2024)](https://arxiv.org/abs/2402.19072)

## 相关条目

- [[TimeXer]]：同为清华 THUML 时序模型
- [[TimesFM]]：同为 TSFM 代际对照

## 相关术语

- [[倒置注意力]]：Timer-XL 的 2D TimeAttention 与变量级注意力相关
- [[外生协变量]]：长上下文多变量与协变量建模

## 本地论文 PDF

- [[论文PDF/时序预测/2024_TimeXer__arXiv-2402.19072.pdf|2024 · TimeXer]]
- [[论文PDF/时序预测/2024_Timer__arXiv-2402.02368.pdf|2024 · Timer]]
- [[论文PDF/时序预测/2024_Timer-XL__arXiv-2410.04803.pdf|2024 · Timer-XL]]
- [[论文PDF/时序预测/2025_Sundial__arXiv-2502.00816.pdf|2025 · Sundial]]
- [[论文PDF/时序预测/2026_Timer-S1__arXiv-2603.04791.pdf|2026 · Timer-S1]]
