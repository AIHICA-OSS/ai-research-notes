---
aliases:
  - "垂直高维、非 Transformer、上下文先验与多模态新范式"
type: "模型"
category: "时序预测"
year: 2025
venue: "NeurIPS 2025"
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 时序预测
---

# TiRex

> **模型** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

NXAI 的非 Transformer 路线：仅 35M 参数的纯 xLSTM（sLSTM 块）配连续 Patch 掩码完成单次非自回归解码，在 GIFT-Eval 取得 0.411 CRPS 的强零样本成绩。


## 文档中的定位

- **机构 / 主要作者**：NXAI（Andreas Auer 等）
- **发表会议与年份**：NeurIPS 2025
- **骨干架构与参数规模**：纯 xLSTM（sLSTM 块） 非 Transformer（仅 35M）+ CPM
- **预训练语料规模**：跨领域真实 + 尖峰增强合成数据
- **多变量 / 协变量支持**：单变量（长程状态追踪极强）
- **概率输出机制**：非参数分位数输出
- **原始链接**：arXiv:2505.23719 · GitHub

## 文档摘录

- **[Toto 1.0 (NeurIPS 2025)](https://arxiv.org/abs/2505.14766) → [Toto 2.0 (2026)](https://arxiv.org/html/2605.20119v2)**：面向高维云可观测性指标，1.0 在 BOOM 上较 Moirai-Base 降 13.1% MASE 与 12.4% CRPS；2.0 通过 u-μP 扩展至 4M–2.5B 参数族，并融入 57.5% 基于 [TempoPFN](https://arxiv.org/html/2510.25502v1) 的合成先验。
- **[TiRex (NeurIPS 2025)](https://arxiv.org/abs/2505.23719)**：仅 **35M 参数**的纯 **xLSTM（sLSTM 块）** 架构配连续 Patch 掩码，在 GIFT-Eval 取得 **0.411 CRPS**。
- **[TabPFN-TS (2025–2026)](https://arxiv.org/abs/2501.02945)**：复用纯合成数据预训练的表格基础模型 **TabPFN-v2*…

## 原文与代码

- [arXiv:2505.23719](https://arxiv.org/abs/2505.23719)
- [GitHub](https://github.com/NX-AI/tirex)
- [Toto 1.0 (NeurIPS 2025)](https://arxiv.org/abs/2505.14766)
- [Toto 2.0 (2026)](https://arxiv.org/html/2605.20119v2)
- [TempoPFN](https://arxiv.org/html/2510.25502v1)
- [TabPFN-TS (2025–2026)](https://arxiv.org/abs/2501.02945)

## 相关术语

- [[xLSTM]]：纯 sLSTM 骨干，仅 35M 参数实现强零样本预测。
- [[连续 Patch 掩码]]：CPM 与 xLSTM 组合完成单次非自回归解码。
- [[分位数损失]]：非参数分位数输出的训练目标。

## 本地论文 PDF

- [[论文PDF/时序预测/2025_From Tables to Time__arXiv-2501.02945.pdf|2025 · From Tables to Time]]
- [[论文PDF/时序预测/2025_TempoPFN__arXiv-2510.25502.pdf|2025 · TempoPFN]]
- [[论文PDF/时序预测/2025_This Time is Different__arXiv-2505.14766.pdf|2025 · This Time is Different]]
- [[论文PDF/时序预测/2025_TiRex__arXiv-2505.23719.pdf|2025 · TiRex]]
- [[论文PDF/时序预测/2026_Toto 2.0__arXiv-2605.20119.pdf|2026 · Toto 2.0]]
