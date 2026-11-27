---
aliases:
  - "路线五：Agent 步骤级路由、去中心化自路由与知识源路由"
type: "技术路线"
category: "语义路由"
docs:
  - "[[01_语义路由_技术概括介绍]]"
  - "[[02_语义路由_前沿论文与技术]]"
related:
  - "[[DiSRouter]]"
  - "[[EvoRoute]]"
tags:
  - 图谱节点
  - 语义路由
---

# Agent 与去中心化路由

> **技术路线** · 语义路由 ｜ 所属文档：[[01_语义路由_技术概括介绍|语义路由 · 技术概览]] · [[02_语义路由_前沿论文与技术|语义路由 · 前沿论文]]

## 注释

把路由从单跳选模推向 Agent 场景：按长程轨迹的子步骤动态选择骨干模型，并由各个 LLM 通过自我认知判断能力边界、以分布式转交替代中心化小路由器，另覆盖 RAG 子查询的知识源路由。


## 文档摘录

- **Agent 轨迹步骤级路由**：长程 Agent 任务包含规划、代码编写、信息抽取、格式整理等差异巨大的子步骤，[EvoRoute (2026)](https://arxiv.org/abs/2601.02695) 基于历史执行经验为每一步动态选择最匹配的骨干模型。
- **去中心化自路由**：[DiSRouter (ICLR 2026)](https://arxiv.org/abs/2510.19208) 取消中心化小型外部路由器，通过两阶段自我认知训练（Self-Awareness Training）让每个 LLM 自主评估自身知识边界——能胜任则直接作答，超出能力则将请求转交网络中其他节点。
- **异构知识源路由**：在复杂 RAG 系统中，将子查询动态路由至向量数据库、SQL 引擎、知识图谱或外部工具 API（如 [DeepSieve (Findings of EACL 2026)](https://aclanthology.org/2026.findings-eacl.160.pdf)）。

## 原文与代码

- [EvoRoute (2026)](https://arxiv.org/abs/2601.02695)
- [DiSRouter (ICLR 2026)](https://arxiv.org/abs/2510.19208)
- [DeepSieve (Findings of EACL 2026)](https://aclanthology.org/2026.findings-eacl.160.pdf)

## 相关条目

- [[DiSRouter]]
- [[EvoRoute]]

## 本地论文 PDF

- [[论文PDF/语义路由/2025_DiSRouter__arXiv-2510.19208.pdf|2025 · DiSRouter]]
- [[论文PDF/语义路由/2026_DeepSieve__EACL-2026.pdf|2026 · DeepSieve]]
- [[论文PDF/语义路由/2026_EvoRoute__arXiv-2601.02695.pdf|2026 · EvoRoute]]
