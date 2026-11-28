---
aliases:
  - "Toto 1.0 → Toto 2.0"
  - "垂直高维、非 Transformer、上下文先验与多模态新范式"
type: "模型"
category: "时序预测"
year: 2026
venue: "NeurIPS 2025 / arXiv 2026.05"
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 时序预测
---

# Toto

> **模型** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

Datadog 面向云可观测性高维指标：1.0 用比例因子化时空注意力与 Student-t 混合输出，2.0 经 u-μP 统一缩放成 4M–2.5B 参数族并混入合成先验，主打长尾与突发尖峰场景。


## 文档中的定位

- **机构 / 主要作者**：Datadog（Ben Cohen 等）
- **发表会议与年份**：NeurIPS 2025 / arXiv 2026.05
- **骨干架构与参数规模**：1.0: 151M 比例因子化时空注意力；2.0: u-μP 缩放 4M–2.5B
- **预训练语料规模**：1.0: >2 万亿点；2.0 含 57.5% TempoPFN 合成先验
- **多变量 / 协变量支持**：高维多变量可观测性指标
- **概率输出机制**：1.0: Student-t 混合；2.0: 分位数输出
- **原始链接**：1.0 · 2.0 · GitHub

## 文档摘录

- **[Toto 1.0 (NeurIPS 2025)](https://arxiv.org/abs/2505.14766) → [Toto 2.0 (2026)](https://arxiv.org/html/2605.20119v2)**：面向高维云可观测性指标，1.0 在 BOOM 上较 Moirai-Base 降 13.1% MASE 与 12.4% CRPS；2.0 通过 u-μP 扩展至 4M–2.5B 参数族，并融入 57.5% 基于 [TempoPFN](https://arxiv.org/html/2510.25502v1) 的合成先验。
- **[TiRex (NeurIPS 2025)](https://arxiv.org/abs/2505.23719)**：仅 **35M 参数**的纯 **xLSTM（sLSTM 块）** 架构配连续 Patch 掩码，在 GIFT-Eval 取得 **0.411 CRPS**。
- **[TabPFN-TS (2025–2026)](https://arxiv.org/abs/2501.02945)**：复用纯合成数据预训练的表格基础模型 **TabPFN-v2*…

## 原文与代码

- [1.0](https://arxiv.org/abs/2505.14766)
- [2.0](https://arxiv.org/html/2605.20119v2)
- [GitHub](https://github.com/datadog/toto)
- [TempoPFN](https://arxiv.org/html/2510.25502v1)
- [TiRex (NeurIPS 2025)](https://arxiv.org/abs/2505.23719)
- [TabPFN-TS (2025–2026)](https://arxiv.org/abs/2501.02945)

## 相关条目

- [[BOOM]]：Toto 的主评测基准，云可观测性指标
- [[TabPFN-TS]]：Toto 2.0 的 TempoPFN 合成先验来源
- [[TiRex]]：同为 2025 年 TSFM 代表

## 相关术语

- [[CRPS]]：Toto 在 BOOM 上报告的指标
- [[MASE]]：Toto 在 BOOM 上报告的指标

## 本地论文 PDF

- [[论文PDF/时序预测/2025_From Tables to Time__arXiv-2501.02945.pdf|2025 · From Tables to Time]]
- [[论文PDF/时序预测/2025_TempoPFN__arXiv-2510.25502.pdf|2025 · TempoPFN]]
- [[论文PDF/时序预测/2025_This Time is Different__arXiv-2505.14766.pdf|2025 · This Time is Different]]
- [[论文PDF/时序预测/2025_TiRex__arXiv-2505.23719.pdf|2025 · TiRex]]
- [[论文PDF/时序预测/2026_Toto 2.0__arXiv-2605.20119.pdf|2026 · Toto 2.0]]
