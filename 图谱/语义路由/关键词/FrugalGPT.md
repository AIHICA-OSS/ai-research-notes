---
aliases:
  - "FrugalGPT（TMLR 2024）"
type: "论文"
category: "语义路由"
year: 2023
venue: "TMLR 2024（arXiv 2023）"
docs:
  - "[[01_语义路由_技术概括介绍]]"
  - "[[02_语义路由_前沿论文与技术]]"
tags:
  - 图谱节点
  - 语义路由
---

# FrugalGPT

> **论文** · 语义路由 ｜ 所属文档：[[01_语义路由_技术概括介绍|语义路由 · 技术概览]] · [[02_语义路由_前沿论文与技术|语义路由 · 前沿论文]]

## 注释

提出提示词适配、语义缓存与 LLM 级联三段式降本框架：离线搜索最优模型排序与打分阈值，在线从廉价模型逐级生成并由轻量打分器验收，同性能最高降本 98%。


## 文档中的定位

- **机构 / 主要作者**：Stanford（Lingjiao Chen, Matei Zaharia, James Zou）
- **发表会议与年份**：TMLR 2024（arXiv 2023）
- **核心技术范式**：提示适配 + 缓存 + LLM 级联
- **新模型零样本接入**：支持（按单价接入链条）
- **推理预算/多模态支持**：否
- **代表性实验结论**：同 GPT-4 性能最高降本 98%；同成本准确率 +4%
- **原始链接**：arXiv:2305.05176 · OpenReview

## 文档摘录

- **英文原标题**：*FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance*
- **核心架构与创新**：提出降低 LLM 推理费用的三大范式——提示词适配（减少冗余上下文）、LLM 近似（语义缓存与小模型微调）及 **LLM 级联（LLM Cascade）**。离线阶段在验证集上搜索最优模型排序与打分阈值；在线阶段从廉价模型起逐级生成并经轻量打分器验收，不达标才升级。
- **关键结论与局限**：在保持与 GPT-4 同等性能的前提下最高降低 **98%** 成本，同等预算下准确率提升 **4%**；局限在于级联升级会引入显著尾延迟，且高度依赖打分器自身的可靠性（[arXiv:2305.05176](https://arxiv.org/abs/2305.05176)）。

## 原文与代码

- [arXiv:2305.05176](https://arxiv.org/abs/2305.05176)
- [OpenReview](https://openreview.net/forum?id=cSimKw5p6R)

## 相关术语

- [[级联升级]]：FrugalGPT 的核心机制——低成本模型不达标才逐级升级。
- [[语义缓存]]：论文把语义缓存与提示适配、LLM 级联并列为降本范式。

## 本地论文 PDF

- [[论文PDF/语义路由/2023_FrugalGPT__arXiv-2305.05176.pdf|2023 · FrugalGPT]]
