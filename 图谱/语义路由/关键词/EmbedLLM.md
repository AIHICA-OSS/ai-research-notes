---
aliases:
  - "EmbedLLM（ICLR 2025 Spotlight）"
type: "论文"
category: "语义路由"
year: 2025
venue: "ICLR 2025 Spotlight"
docs:
  - "[[01_语义路由_技术概括介绍]]"
  - "[[02_语义路由_前沿论文与技术]]"
tags:
  - 图谱节点
  - 语义路由
---

# EmbedLLM

> **论文** · 语义路由 ｜ 所属文档：[[01_语义路由_技术概括介绍|语义路由 · 技术概览]] · [[02_语义路由_前沿论文与技术|语义路由 · 前沿论文]]

## 注释

用编码器-解码器重构为数百个 LLM 学习统一、低维的模型嵌入，使路由与未知题目正确率、基准得分预测退化为轻量线性映射，且嵌入会自动编码代码等隐含专长维度。


## 文档中的定位

- **机构 / 主要作者**：UC Berkeley（Richard Zhuang 等）
- **发表会议与年份**：ICLR 2025 Spotlight
- **核心技术范式**：编码器-解码器重构学习统一模型嵌入
- **新模型零样本接入**：中（少量评测即可投影）
- **推理预算/多模态支持**：否
- **代表性实验结论**：线性层即胜既有路由，自动捕获代码等隐含专长
- **原始链接**：arXiv:2410.02223 · GitHub

## 文档摘录

- **英文原标题**：*EmbedLLM: Learning Compact Representations of Large Language Models*
- **核心架构与创新**：通过编码器-解码器重构框架为数百个 LLM 学习统一、低维的**紧凑向量表征（Model Embeddings）**，使下游路由、未知题目正确率预测与基准成绩推断仅需一层线性映射即可完成。
- **关键结论**：在路由准确率与低延迟上均优于既有基线，且无监督探针证实模型嵌入自动编码了代码专长等模型能力维度（[arXiv:2410.02223](https://arxiv.org/abs/2410.02223)）。

## 原文与代码

- [arXiv:2410.02223](https://arxiv.org/abs/2410.02223)
- [GitHub](https://github.com/richardzhuang0412/EmbedLLM)

## 本地论文 PDF

- [[论文PDF/语义路由/2024_EmbedLLM__arXiv-2410.02223.pdf|2024 · EmbedLLM]]
