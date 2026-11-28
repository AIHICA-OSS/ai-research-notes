---
aliases:
  - "垂直高维、非 Transformer、上下文先验与多模态新范式"
type: "模型"
category: "时序预测"
year: 2026
venue: "arXiv 2025.01（2026 更新）"
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 时序预测
---

# TabPFN-TS

> **模型** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

把表格基础模型 TabPFN-v2 的纯合成先验迁移到时序：经轻量特征工程转为表格回归，单次前向输出概率分布，因训练数据全为合成表格而从源头杜绝真实序列泄露。


## 文档中的定位

- **机构 / 主要作者**：弗莱堡大学 / PriorLabs（Shi Bin Hoo, Frank Hutter 等）
- **发表会议与年份**：arXiv 2025.01（2026 更新）
- **骨干架构与参数规模**：表格基础模型 TabPFN-v2 + 轻量时间特征工程
- **预训练语料规模**：纯合成表格先验（零真实时序泄露）
- **多变量 / 协变量支持**：天然支持协变量与缺失值
- **概率输出机制**：单次前向输出离散黎曼概率分布
- **原始链接**：arXiv:2501.02945 · GitHub

## 文档摘录

- **[Toto 1.0 (NeurIPS 2025)](https://arxiv.org/abs/2505.14766) → [Toto 2.0 (2026)](https://arxiv.org/html/2605.20119v2)**：面向高维云可观测性指标，1.0 在 BOOM 上较 Moirai-Base 降 13.1% MASE 与 12.4% CRPS；2.0 通过 u-μP 扩展至 4M–2.5B 参数族，并融入 57.5% 基于 [TempoPFN](https://arxiv.org/html/2510.25502v1) 的合成先验。
- **[TiRex (NeurIPS 2025)](https://arxiv.org/abs/2505.23719)**：仅 **35M 参数**的纯 **xLSTM（sLSTM 块）** 架构配连续 Patch 掩码，在 GIFT-Eval 取得 **0.411 CRPS**。
- **[TabPFN-TS (2025–2026)](https://arxiv.org/abs/2501.02945)**：复用纯合成数据预训练的表格基础模型 **TabPFN-v2*…

## 原文与代码

- [arXiv:2501.02945](https://arxiv.org/abs/2501.02945)
- [GitHub](https://github.com/PriorLabs/tabpfn-time-series)
- [Toto 1.0 (NeurIPS 2025)](https://arxiv.org/abs/2505.14766)
- [Toto 2.0 (2026)](https://arxiv.org/html/2605.20119v2)
- [TempoPFN](https://arxiv.org/html/2510.25502v1)
- [TiRex (NeurIPS 2025)](https://arxiv.org/abs/2505.23719)

## 相关条目

- [[Toto]]：Toto 2.0 的 TempoPFN 合成先验与本页同源
- [[TiRex]]：同为 2025 年 TSFM 代表
- [[时序基础模型（TSFM）]]：TabPFN-TS 属于 TSFM 的合成先验路线

## 相关术语

- [[概率预测]]：单次前向输出离散黎曼概率分布
- [[外生协变量]]：天然支持协变量与缺失值

## 本地论文 PDF

- [[论文PDF/时序预测/2025_From Tables to Time__arXiv-2501.02945.pdf|2025 · From Tables to Time]]
- [[论文PDF/时序预测/2025_TempoPFN__arXiv-2510.25502.pdf|2025 · TempoPFN]]
- [[论文PDF/时序预测/2025_This Time is Different__arXiv-2505.14766.pdf|2025 · This Time is Different]]
- [[论文PDF/时序预测/2025_TiRex__arXiv-2505.23719.pdf|2025 · TiRex]]
- [[论文PDF/时序预测/2026_Toto 2.0__arXiv-2605.20119.pdf|2026 · Toto 2.0]]
