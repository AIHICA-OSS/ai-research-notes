---
aliases:
  - "Anomaly Transformer（ICLR 2022）"
  - "关联差异"
type: 论文
category: 异常检测
year: 2022
venue: "ICLR 2022"
docs:
  - "[[05_异常检测_技术概括介绍]]"
related:
  - "[[时序异常检测]]"
  - "[[自注意力机制]]"
  - "[[点异常]]"
tags:
  - 图谱节点
  - 异常检测
---

# Anomaly Transformer

> **论文** · 异常检测 ｜ 所属文档：[[05_异常检测_技术概括介绍|异常检测 · 技术概览]]

## 注释

面向时序异常检测的 Transformer 架构，提出 Association Discrepancy（关联差异）理论：正常点能与全局周期建立远距离关联，异常点的注意力被迫集中在相邻时间步；再用 Series-Association 与先验高斯核 Prior-Association 的 KL 差异，配合 Minimax 双阶段策略放大正常/异常的可分性。

## 文档中的定位

- **所属模态**：时序
- **机构 / 主要作者**：清华大学 THUML（Jiehui Xu、Haixu Wu、Jianmin Wang、Mingsheng Long）
- **发表会议与年份**：ICLR 2022
- **学习设定**：无监督时序异常检测
- **核心技术创新**：Association Discrepancy + Minimax 双阶段训练
- **原始链接**：arXiv:2110.02642

## 文档摘录

提出 **Association Discrepancy（关联差异）** 理论——正常点能与全局周期建立远距离关联（Series-Association 分布广），而异常点罕见，注意力被迫集中在相邻时间步（与局部高斯核 Prior-Association 高度接近，KL 散度小）；通过 Minimax 双阶段策略拉大正常与异常的关联差异。

## 原文与代码

- [arXiv:2110.02642](https://arxiv.org/abs/2110.02642)

## 相关术语

- [[时序异常检测]]：Anomaly Transformer 所属的 TSAD 路线。
- [[自注意力机制]]：关联差异建立在注意力分布之上。
- [[点异常]]：该模型主要面向时序点异常检测。

## 本地论文 PDF

- [[论文PDF/异常检测/2021_Anomaly Transformer__arXiv-2110.02642.pdf|2021 · Anomaly Transformer]]
