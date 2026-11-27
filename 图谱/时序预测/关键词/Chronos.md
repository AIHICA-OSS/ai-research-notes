---
aliases:
  - "Chronos → Chronos-2"
  - "Amazon Chronos 系列（Chronos → Chronos-Bolt → Chronos-2）"
type: "模型"
category: "时序预测"
year: 2026
venue: "TMLR 2024（1.0）· 2025.10 / 2026.10（2.0）"
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 时序预测
---

# Chronos

> **模型** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

Amazon 时序模型系列：初代把数值缩放量化后复用 T5 语言模型，Chronos-2 重构为 120M Encoder-only + Group Attention，支持超长上下文与含 0.01/0.99 极端分位点的概率预测。


## 文档中的定位

- **机构 / 主要作者**：Amazon Science / AWS（Abdul Fatir Ansari 等）
- **发表会议与年份**：TMLR 2024（1.0）· 2025.10 / 2026.10（2.0）
- **骨干架构与参数规模**：1.0: T5 离散量化；Chronos-2: 120M Encoder-only + Group Attention
- **预训练语料规模**：大规模真实 + KernelSynth / VAR / RNN 合成数据
- **多变量 / 协变量支持**：Chronos-2 原生多变量 + 过去/未来协变量
- **概率输出机制**：非参数分位数（含 0.01/0.99 极端分位点）
- **原始链接**：1.0 · Chronos-2 · 2026 扩展版 · GitHub

## 文档摘录

- **代际跃迁**：初代 [Chronos (TMLR 2024)](https://arxiv.org/abs/2403.07815) 通过数值缩放量化复用 T5 语言模型；Chronos-Bolt 转向 Patch 编码与直接多步分位数预测提速；[Chronos-2 (arXiv:2510.15821)](https://arxiv.org/abs/2510.15821)（[2026 扩展版](https://arxiv.org/html/2610.41956v1)）重构为 **120M Encoder-only + Group Attention（分组注意力）**，上下文最高支持 8,192 历史步与 1,024 预测步，输出含 0.01/0.99 极端分位数的分布，并结合 KernelSynth、VAR 因果图与随机 RNN 合成多变量动力学数据。
- **基准表现**：在 **fev-bench（100 项任务）** 上较 Chronos-Bolt 胜率超 90%，MASE/SQL 胜率领先最强统计集成 41.6/46.9 个百分点、领先 TiRex 9.0/7.2 个百分点，A10G GPU 上每 100 条序…

## 原文与代码

- [1.0](https://arxiv.org/abs/2403.07815)
- [Chronos-2](https://arxiv.org/abs/2510.15821)
- [2026 扩展版](https://arxiv.org/html/2610.41956v1)
- [GitHub](https://github.com/amazon-science/chronos-forecasting)

## 相关术语

- [[分位数损失]]：Chronos-2 非参数分位数输出的训练目标。
- [[概率预测]]：从离散量化到连续分位数输出的概率建模路线。
- [[跨频率泛化]]：在 GIFT-Eval 多频率零样本评测中的核心能力。

## 本地论文 PDF

- [[论文PDF/时序预测/2024_Chronos__arXiv-2403.07815.pdf|2024 · Chronos]]
- [[论文PDF/时序预测/2025_Chronos-2__arXiv-2510.15821.pdf|2025 · Chronos-2]]
- [[论文PDF/时序预测/2026_Chronos-2__arXiv-2610.41956.pdf|2026 · Chronos-2]]
