---
aliases:
  - "R2-Router（ICML 2026）"
type: "论文"
category: "语义路由"
year: 2026
venue: "ICML 2026"
docs:
  - "[[01_语义路由_技术概括介绍]]"
  - "[[02_语义路由_前沿论文与技术]]"
tags:
  - 图谱节点
  - 语义路由
---

# R2-Router

> **论文** · 语义路由 ｜ 所属文档：[[01_语义路由_技术概括介绍|语义路由 · 技术概览]] · [[02_语义路由_前沿论文与技术|语义路由 · 前沿论文]]

## 注释

把每模型单点（质量, 成本）抽象扩展为质量-输出长度预算曲线，联合优化（模型, Token 预算）二元组，证明“强模型 + 受限预算”常优于弱模型，同质量降本 4–5 倍。


## 文档中的定位

- **机构 / 主要作者**：UCF 等（Jiaqi Xue, Qian Lou 等）
- **发表会议与年份**：ICML 2026
- **核心技术范式**：预测“模型 × 输出长度预算”质量-成本曲线
- **新模型零样本接入**：中（可与 UniRouter 结合）
- **推理预算/多模态支持**：原生推理 Token 预算
- **代表性实验结论**：同质量降本 4–5x，录用时登顶 RouterArena 榜首
- **原始链接**：arXiv:2602.02823 · OpenReview

## 文档摘录

- **英文原标题**：*R2-Router: A New Paradigm for LLM Routing with Reasoning*
- **核心架构与创新**：突破传统“每模型单点（质量，成本）”抽象，将**输出/思考长度预算**引入决策空间，为每个模型预测完整**质量-成本曲线**并联合优化 `(模型, Token 预算)` 对，同步构建 **R2-Bench** 数据集。
- **关键结论**：证明“强模型 + 受限输出预算”在同等成本下常优于弱模型；同质量下较现有路由器降本 **4–5 倍**，录用时位居 [RouterArena](https://arxiv.org/html/2510.00202v1) 榜首；与动态池路由器结合后同质量成本可降 80%（[arXiv:2602.02823](https://arxiv.org/abs/2602.02823)）。

## 原文与代码

- [arXiv:2602.02823](https://arxiv.org/abs/2602.02823)
- [OpenReview](https://openreview.net/pdf?id=S3m1tSp8F4)
- [RouterArena](https://arxiv.org/html/2510.00202v1)

## 相关术语

- [[Token 预算曲线]]：R2-Router 把每模型单点抽象扩展为输出预算曲线，并联合优化模型与预算。

## 本地论文 PDF

- [[论文PDF/语义路由/2025_RouterArena__arXiv-2510.00202.pdf|2025 · RouterArena]]
- [[论文PDF/语义路由/2026_R2-Router__arXiv-2602.02823.pdf|2026 · R2-Router]]
