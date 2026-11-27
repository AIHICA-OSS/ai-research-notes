---
aliases:
  - "第六代：时序基础模型（TSFMs）的四大预训练范式"
type: "技术路线"
category: "时序预测"
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
related:
  - "[[Chronos]]"
  - "[[Moirai]]"
  - "[[Aurora]]"
tags:
  - 图谱节点
  - 时序预测
---

# 时序基础模型（TSFM）

> **技术路线** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

第六代路线综述：在百亿至万亿级真实与合成时间点上预训练实现跨域零样本，归纳出离散量化复用语言模型、连续 Patch 分位数单次解码、连续流匹配、合成先验上下文学习四条预训练范式。


## 文档摘录

2024–2026 年，时序基础模型通过在百亿至万亿级真实与合成时间点上预训练，实现跨领域零样本推理，演化出四条核心建模路线：
1. **离散量化 + 语言模型复用**：将连续数值缩放分桶为离散词表，直接以交叉熵训练 T5 等语言模型（如初代 [Chronos](https://arxiv.org/abs/2403.07815)），缺点是量化带来精度损失且自回归采样偏慢。
2. **连续 Patch 回归 / 非参数分位数单次解码**：直接对连续 Patch 编码，结合连续 Patch 掩码（CPM）与 Pinball Loss 一次前向输出多步分位点（如 [TimesFM-3](https://research.google/blog/timesfm-3-a-zero-shot-foundation-model-for-multivariate-forecasting/) · [Chronos-2](https://arxiv.org/abs/2510.15821) · [Moirai 2.0](https://arxiv.org/abs/2511.11698)），已成为 2026 年工业界最主流路线。
3. **连续空间流匹配（Flow Matching）生成式建模**：直接在连续值域学习下一 Patch 条件分布的速度场，无需离散量化且支持毫秒级多峰概率采样（如 [Sundial](https://arxiv.org/abs/2502.00816) · [Aurora](https://arxiv.org/abs/2509.22295)）。
4. **合成先验 + 上下文学习（ICL / PFN）**：在纯合成动力学或高斯过程先验上预训练表格/时序先验拟合网络，推理时以单次前向完成上下文概…

## 原文与代码

- [Chronos](https://arxiv.org/abs/2403.07815)
- [TimesFM-3](https://research.google/blog/timesfm-3-a-zero-shot-foundation-model-for-multivariate-forecasting/)
- [Chronos-2](https://arxiv.org/abs/2510.15821)
- [Moirai 2.0](https://arxiv.org/abs/2511.11698)
- [Sundial](https://arxiv.org/abs/2502.00816)
- [Aurora](https://arxiv.org/abs/2509.22295)

## 相关条目

- [[Chronos]]
- [[Moirai]]
- [[Aurora]]

## 相关术语

- [[零样本时序预测]]：TSFM 范式的核心目标与价值。
- [[连续 Patch 掩码]]：连续 Patch 回归路线的关键解码机制。
- [[跨频率泛化]]：预训练语料设计需覆盖的泛化维度。

## 本地论文 PDF

- [[论文PDF/时序预测/2024_Chronos__arXiv-2403.07815.pdf|2024 · Chronos]]
- [[论文PDF/时序预测/2025_Aurora__arXiv-2509.22295.pdf|2025 · Aurora]]
- [[论文PDF/时序预测/2025_Chronos-2__arXiv-2510.15821.pdf|2025 · Chronos-2]]
- [[论文PDF/时序预测/2025_Moirai 2.0__arXiv-2511.11698.pdf|2025 · Moirai 2.0]]
- [[论文PDF/时序预测/2025_Sundial__arXiv-2502.00816.pdf|2025 · Sundial]]
