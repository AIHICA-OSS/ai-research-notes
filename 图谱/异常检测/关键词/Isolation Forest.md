---
aliases:
  - "孤立森林"
  - "iForest"
type: 模型
category: 异常检测
year: 2008
venue: "ICDM 2008"
docs:
  - "[[05_异常检测_技术概括介绍]]"
related:
  - "[[异常分数]]"
  - "[[表格与通用异常检测]]"
  - "[[污染率]]"
tags:
  - 图谱节点
  - 异常检测
---

# Isolation Forest

> **模型** · 异常检测 ｜ 所属文档：[[05_异常检测_技术概括介绍|异常检测 · 技术概览]]

## 注释

基于随机隔离的树集成异常检测模型：递归随机选取特征与切分点构建孤立树（iTree），异常因「稀少且特征值偏离」更容易被早切分孤立，平均路径长度 $E(h(x))$ 越短、异常分数越高。复杂度 $O(n)$，对高维表格数据扩展性极佳，是无监督异常检测最常用的基线之一。

## 文档中的定位

- **所属模态**：表格 / 通用数据
- **机构 / 主要作者**：Fei Tony Liu、Kai Ming Ting、Zhi-Hua Zhou
- **发表会议与年份**：ICDM 2008
- **学习设定**：无监督（可含污染）
- **核心机制**：随机隔离树集成 + 路径长度打分
- **复杂度**：$O(n)$ 线性
- **原始链接**：Semantic Scholar（ICDM 2008）

## 文档摘录

利用异常「稀少且特征值偏离」的几何特性，递归随机选取特征与切分点构建孤立树（iTree）。样本 $x$ 在森林中的平均路径长度 $E(h(x))$ 越短越容易被孤立，其归一化[[异常分数]]为

$$s(x, n) = 2^{-E(h(x))/c(n)}$$

其中 $c(n)$ 为二叉搜索树平均路径长度。具备 $O(n)$ 线性复杂度，对高维数据扩展性极佳。

## 原文与代码

- [Isolation Forest (ICDM 2008) · Semantic Scholar](https://www.semanticscholar.org/paper/Isolation-Based-Anomaly-Detection-Liu-Ting/dcd9f5d61bc9a70c40be84a8d78fbee822ffcd9e)

## 相关术语

- [[异常分数]]：路径长度归一化后得到的连续偏离度。
- [[污染率]]：无监督设定下混入异常比例会拉偏正常边界。
- [[表格与通用异常检测]]：Isolation Forest 所属的表格/通用路线。


## 本地论文 PDF

- [[论文PDF/异常检测/2024_Anomaly Detection Based on Isolation Mechanisms_ A Survey__arXiv-2403.10802.pdf|2024 · Isolation Mechanisms Survey]]