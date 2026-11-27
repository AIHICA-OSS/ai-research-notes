---
aliases:
  - "Moirai 1.0 → MoE → 2.0"
  - "Salesforce Moirai 系列（1.0 → Moirai-MoE → Moirai 2.0）"
type: "模型"
category: "时序预测"
year: 2025
venue: "ICML 2024 Oral（1.0）· 2024.10（MoE）· 2025.11（2.0）"
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 时序预测
---

# Moirai

> **模型** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

Salesforce 系列：1.0 以 Any-variate Attention 支持任意变量数，MoE 版用稀疏专家做频率专业化，2.0 回归 Decoder-only + 单 Patch 分位数预测，参数量缩小 30 倍反而更强。


## 文档中的定位

- **机构 / 主要作者**：Salesforce AI Research（Gerald Woo, Xu Liu 等）
- **发表会议与年份**：ICML 2024 Oral（1.0）· 2024.10（MoE）· 2025.11（2.0）
- **骨干架构与参数规模**：1.0: 掩码编码器；MoE: 稀疏专家；2.0: 轻量 Decoder-only + 单 Patch
- **预训练语料规模**：1.0: LOTSA；2.0: 3,600 万条序列
- **多变量 / 协变量支持**：支持多变量与协变量
- **概率输出机制**：2.0 采用多 Token 分位数预测（Pinball Loss）
- **原始链接**：1.0 · MoE · 2.0 · GitHub

## 文档摘录

- **代际跃迁**：[Moirai 1.0 (ICML 2024 Oral)](https://arxiv.org/abs/2402.02592) 提出 Any-variate Attention 与多尺度 Patch 投影；[Moirai-MoE (2024.10)](https://arxiv.org/abs/2410.10469) 用单一投影层 + 内部稀疏 MoE 实现 Token 级自动频率专业化；[Moirai 2.0 (2025.11)](https://arxiv.org/abs/2511.11698) 践行“少即是多”，放弃掩码编码器与参数混合分布，改为 **Decoder-only + 单 Patch + 多 Token 分位数预测**，参数量比 1.0-Large **缩小 30 倍、推理快 2 倍**且全面反超前代大模型。

## 原文与代码

- [1.0](https://arxiv.org/abs/2402.02592)
- [MoE](https://arxiv.org/abs/2410.10469)
- [2.0](https://arxiv.org/abs/2511.11698)
- [GitHub](https://github.com/SalesforceAIResearch/uni2ts)

## 本地论文 PDF

- [[论文PDF/时序预测/2024_Moirai-MoE__arXiv-2410.10469.pdf|2024 · Moirai-MoE]]
- [[论文PDF/时序预测/2024_Unified Training of Universal Time Series Forecasting Transformers__arXiv-2402.02592.pdf|2024 · Unified Training of Universal Time Series Forecasting]]
- [[论文PDF/时序预测/2025_Moirai 2.0__arXiv-2511.11698.pdf|2025 · Moirai 2.0]]
