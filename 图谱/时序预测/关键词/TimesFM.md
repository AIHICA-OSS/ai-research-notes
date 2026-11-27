---
aliases:
  - "TimesFM 1.0 → 3.0"
  - "Google TimesFM 系列（1.0 → 2.0 → 2.5 → TimesFM-3）"
type: "模型"
category: "时序预测"
year: 2026
venue: "ICML 2024（1.0）· 2026.08（3.0）"
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 时序预测
---

# TimesFM

> **模型** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

Google 的 Decoder-only Patch 系列：1.0 奠定范式，3.0 以 2D 交替注意力与连续 Patch 掩码实现原生多变量、协变量的单次非自回归分位数预测，预训练语料超 1 万亿点。


## 文档中的定位

- **机构 / 主要作者**：Google Research（Abhimanyu Das, Rajat Sen 等）
- **发表会议与年份**：ICML 2024（1.0）· 2026.08（3.0）
- **骨干架构与参数规模**：Decoder-only Patch；1.0 (200M) → 2.0 (500M) → 2.5 (200M) → 3.0 (330M，2D 交替注意力)
- **预训练语料规模**：1.0: 1000 亿点；3.0: >1 万亿点（真实+合成）
- **多变量 / 协变量支持**：3.0 原生多目标 + 过去/未来协变量
- **概率输出机制**：单次非自回归输出 9 个分位点（10%–90%）
- **原始链接**：1.0 论文 · 3.0 博客 · GitHub

## 文档摘录

- **代际跃迁**：[TimesFM 1.0 (ICML 2024)](https://arxiv.org/abs/2310.10688) 奠定 Decoder-only Patch 预测范式（200M，1000 亿点）；[TimesFM 2.0](https://huggingface.co/google/timesfm-2.0-500m-pytorch) 扩容至 500M 参数与 2048 上下文；[TimesFM 2.5](https://huggingface.co/google/timesfm-2.5-200m-pytorch) 精简回 200M 并优化归一化。2026 年 8 月发布的 [TimesFM-3](https://research.google/blog/timesfm-3-a-zero-shot-foundation-model-for-multivariate-forecasting/)（330M，超 1 万亿真实与合成点）通过三大创新完成范式升级：
1. **2D 交替注意力**：水平方向执行因果时间注意力、垂直方向执行跨变量全注意力；
2. **连续 Patch 掩码单次非自回归解码（Con…

## 原文与代码

- [1.0 论文](https://arxiv.org/abs/2310.10688)
- [3.0 博客](https://research.google/blog/timesfm-3-a-zero-shot-foundation-model-for-multivariate-forecasting/)
- [GitHub](https://github.com/google-research/timesfm)
- [TimesFM 2.0](https://huggingface.co/google/timesfm-2.0-500m-pytorch)
- [TimesFM 2.5](https://huggingface.co/google/timesfm-2.5-200m-pytorch)
- [GIFT-Eval](https://arxiv.org/html/2410.10393v2)

## 相关术语

- [[Patch 分块]]：Decoder-only Patch 预测范式的基本建模单元。
- [[连续 Patch 掩码]]：TimesFM-3 单次非自回归解码的关键机制。
- [[非平稳归一化（RevIN）]]：2.5 代际优化归一化，抑制分布漂移。

## 本地论文 PDF

- [[论文PDF/时序预测/2023_A decoder-only foundation model for time-series forecasting__arXiv-2310.10688.pdf|2023 · A decoder-only foundation model for time-series forecasting]]
- [[论文PDF/时序预测/2024_GIFT-Eval__arXiv-2410.10393.pdf|2024 · GIFT-Eval]]
