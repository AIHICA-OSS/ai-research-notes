---
aliases:
  - "垂直高维、非 Transformer、上下文先验与多模态新范式"
type: "模型"
category: "时序预测"
year: 2026
venue: "ICLR 2026"
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 时序预测
---

# Aurora

> **模型** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

多模态生成式时序基础模型：以模态引导自注意力融合文本上下文与数值序列，再用原型引导的连续流匹配生成概率分布，把文本情境纳入零样本预测。


## 文档中的定位

- **机构 / 主要作者**：DecisionIntelligence（Xingjian Wu 等）
- **发表会议与年份**：ICLR 2026
- **骨干架构与参数规模**：多模态生成式 TSFM：模态引导自注意力 + 原型引导流匹配
- **预训练语料规模**：多模态文本+数值时序语料
- **多变量 / 协变量支持**：文本上下文 + 数值时序融合
- **概率输出机制**：原型引导连续流匹配生成分布
- **原始链接**：arXiv:2509.22295 · GitHub

## 文档摘录

- **[Toto 1.0 (NeurIPS 2025)](https://arxiv.org/abs/2505.14766) → [Toto 2.0 (2026)](https://arxiv.org/html/2605.20119v2)**：面向高维云可观测性指标，1.0 在 BOOM 上较 Moirai-Base 降 13.1% MASE 与 12.4% CRPS；2.0 通过 u-μP 扩展至 4M–2.5B 参数族，并融入 57.5% 基于 [TempoPFN](https://arxiv.org/html/2510.25502v1) 的合成先验。
- **[TiRex (NeurIPS 2025)](https://arxiv.org/abs/2505.23719)**：仅 **35M 参数**的纯 **xLSTM（sLSTM 块）** 架构配连续 Patch 掩码，在 GIFT-Eval 取得 **0.411 CRPS**。
- **[TabPFN-TS (2025–2026)](https://arxiv.org/abs/2501.02945)**：复用纯合成数据预训练的表格基础模型 **TabPFN-v2*…

## 原文与代码

- [arXiv:2509.22295](https://arxiv.org/abs/2509.22295)
- [GitHub](https://github.com/decisionintelligence/Aurora)
- [Toto 1.0 (NeurIPS 2025)](https://arxiv.org/abs/2505.14766)
- [Toto 2.0 (2026)](https://arxiv.org/html/2605.20119v2)
- [TempoPFN](https://arxiv.org/html/2510.25502v1)
- [TiRex (NeurIPS 2025)](https://arxiv.org/abs/2505.23719)

## 相关条目

- [[GIFT-Eval-CTX]]：多模态情境预测的评测基准
- [[TimesFM]]：同为 TSFM 的代际对照

## 相关术语

- [[Multimodal（多模态）]]：文本上下文与数值时序融合
- [[流匹配]]：原型引导流匹配的生成式预测

## 本地论文 PDF

- [[论文PDF/时序预测/2025_Aurora__arXiv-2509.22295.pdf|2025 · Aurora]]
- [[论文PDF/时序预测/2025_From Tables to Time__arXiv-2501.02945.pdf|2025 · From Tables to Time]]
- [[论文PDF/时序预测/2025_TempoPFN__arXiv-2510.25502.pdf|2025 · TempoPFN]]
- [[论文PDF/时序预测/2025_This Time is Different__arXiv-2505.14766.pdf|2025 · This Time is Different]]
- [[论文PDF/时序预测/2025_TiRex__arXiv-2505.23719.pdf|2025 · TiRex]]
- [[论文PDF/时序预测/2026_Toto 2.0__arXiv-2605.20119.pdf|2026 · Toto 2.0]]
