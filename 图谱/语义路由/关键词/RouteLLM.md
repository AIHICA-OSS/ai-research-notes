---
aliases:
  - "RouteLLM（ICLR 2025）"
  - "LMSYS RouteLLM"
type: "论文"
category: "语义路由"
year: 2025
venue: "ICLR 2025"
docs:
  - "[[01_语义路由_技术概括介绍]]"
  - "[[02_语义路由_前沿论文与技术]]"
tags:
  - 图谱节点
  - 语义路由
---

# RouteLLM

> **论文** · 语义路由 ｜ 所属文档：[[01_语义路由_技术概括介绍|语义路由 · 技术概览]] · [[02_语义路由_前沿论文与技术|语义路由 · 前沿论文]]

## 注释

用 Chatbot Arena 人类偏好数据训练强-弱路由器，横向对比相似度加权、矩阵分解、BERT 与因果 LLM 四类方案，并提出 CPT、PGR 等标准化成本-质量评测指标。


## 文档中的定位

- **机构 / 主要作者**：UC Berkeley / LMSYS / Anyscale（Isaac Ong 等）
- **发表会议与年份**：ICLR 2025
- **核心技术范式**：人类偏好数据矩阵分解 / 分类器
- **新模型零样本接入**：支持（强-弱模型对迁移）
- **推理预算/多模态支持**：否
- **代表性实验结论**：降本超 2x（MT-Bench 95% 质量下最高 3.66x）
- **原始链接**：arXiv:2406.18665 · GitHub
- **类型**：开源框架（Apache 2.0）
- **核心技术机制与定位（截至 2026 年 11 月）**：源自 UC Berkeley / LMSYS 与 Anyscale，内置矩阵分解、相似度加权、BERT 与因果 LLM 四类强-弱路由器及阈值校准工具
- **官方链接**：GitHub · 博客

## 文档摘录

- **英文原标题**：*RouteLLM: Learning to Route LLMs with Preference Data*
- **核心架构与创新**：系统利用 Chatbot Arena 人类偏好数据与合成增强数据训练强-弱路由器，横向对比相似度加权排序、矩阵分解（MF）、BERT 分类器与因果 LLM 分类器四类方案，并提出 CPT、PGR、APGR 标准化评测指标。
- **关键结论**：在 MT-Bench、MMLU、GSM8K 上实现超 **2 倍** 成本节省（MT-Bench 达到 95% GPT-4 性能时降本 **3.66 倍**），且可迁移至训练未见过的强-弱模型对（[arXiv:2406.18665](https://arxiv.org/abs/2406.18665)）。

## 原文与代码

- [arXiv:2406.18665](https://arxiv.org/abs/2406.18665)
- [GitHub](https://github.com/lm-sys/routellm)
- [博客](https://www.lmsys.org/blog/2024-07-01-routellm/)

## 相关术语

- [[成本-质量帕累托前沿]]：用 CPT/PGR 指标刻画强-弱路由器在质量-成本曲线上的收益。
- [[偏好矩阵分解]]：RouteLLM 的核心建模范式之一。
- [[CPT 指标]]：由 RouteLLM 提出、衡量强模型调用占比的质量-成本指标。

## 本地论文 PDF

- [[论文PDF/语义路由/2024_RouteLLM__arXiv-2406.18665.pdf|2024 · RouteLLM]]
