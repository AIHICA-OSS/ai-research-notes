---
aliases:
  - "第四代：Transformer 时代（从点级注意力到 Patch 与变量级反转）"
type: "技术路线"
category: "时序预测"
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
related:
  - "[[TimeXer]]"
  - "[[TIME]]"
tags:
  - 图谱节点
  - 时序预测
---

# Transformer 时序模型

> **技术路线** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

第四代技术路线：从 Informer 稀疏注意力、Autoformer 分解自相关，到 PatchTST 确立子序列分块与通道独立范式，再由 iTransformer 变量级倒置与 TimeXer 外生变量桥接继续扩展。


## 文档摘录

- **早期稀疏注意力与分解**：[Informer (AAAI 2021)](https://arxiv.org/abs/2012.07436) 提出 $O(L \log L)$ ProbSparse 注意力与一次生成式解码；[Autoformer (NeurIPS 2021)](https://arxiv.org/html/2106.13008v5) 将移动平均趋势-季节分解嵌入网络内部，以基于 FFT 的自相关机制替代点积注意力。
- **[PatchTST (ICLR 2023)](https://arxiv.org/abs/2211.14730)（确立现代标准范式）**：提出两大关键原则——① **子序列分块（Patching）**：将相邻 $P$ 个时间步聚合为一个 Patch Token，既保留局部语义又将序列长度压缩至 $L/P$、注意力复杂度下降 $P^2$ 倍；② **通道独立（Channel-Independence, CI）**：多变量序列各通道共享同一套 Transformer 权重独立预测，大幅抑制跨通道噪声过拟合。
- **[iTransformer (ICLR 2024 Spotlight)](https://arxiv.org/html/2310.06625v4) 与 [TimeXer (NeurIPS 2024)](https://arxiv.org/abs/2402.19072)**：iTransformer 倒置维度——把**整条变量序列**编码为单个 Token，用自注意力显式捕捉跨变量相关性、用前馈网络提取时间表征；TimeXer 则在内生变量 Patch 自注意力与外生变量交叉注意力间引入“全局内生 Token”桥接，专门攻克含外生变量预测。

## 原文与代码

- [Informer (AAAI 2021)](https://arxiv.org/abs/2012.07436)
- [Autoformer (NeurIPS 2021)](https://arxiv.org/html/2106.13008v5)
- [PatchTST (ICLR 2023)](https://arxiv.org/abs/2211.14730)
- [iTransformer (ICLR 2024 Spotlight)](https://arxiv.org/html/2310.06625v4)
- [TimeXer (NeurIPS 2024)](https://arxiv.org/abs/2402.19072)

## 相关条目

- [[TimeXer]]
- [[TIME]]

## 相关术语

- [[Patch 分块]]：PatchTST 确立的子序列分块范式。
- [[倒置注意力]]：iTransformer 以变量维注意力取代时间维注意力。
- [[通道独立]]：PatchTST 另一核心原则，与通道相关构成折中。

## 本地论文 PDF

- [[论文PDF/时序预测/2020_Informer__arXiv-2012.07436.pdf|2020 · Informer]]
- [[论文PDF/时序预测/2021_Autoformer__arXiv-2106.13008.pdf|2021 · Autoformer]]
- [[论文PDF/时序预测/2022_A Time Series is Worth 64 Words__arXiv-2211.14730.pdf|2022 · A Time Series is Worth 64 Words]]
- [[论文PDF/时序预测/2023_iTransformer__arXiv-2310.06625.pdf|2023 · iTransformer]]
- [[论文PDF/时序预测/2024_TimeXer__arXiv-2402.19072.pdf|2024 · TimeXer]]
