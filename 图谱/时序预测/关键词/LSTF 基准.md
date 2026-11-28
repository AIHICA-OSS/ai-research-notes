---
aliases:
  - "传统 LSTF（ETT / Weather / ECL / Traffic）"
type: "基准"
category: "时序预测"
year: 2021
venue: "2021 起"
docs:
  - "[[03_时序预测_技术概括介绍]]"
tags:
  - 图谱节点
  - 时序预测
---

# LSTF 基准

> **基准** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]]

## 注释

由 ETT/Weather/ECL/Traffic 组成的固定窗口长序列基准（H∈{96,192,336,720}）：推动 Transformer 与线性模型的早期迭代，但数据集规模小、指标趋于饱和。


## 文档中的定位

- **年份 / 机构**：2021 起
- **规模与特点**：固定窗口长序列（H \in \{96,192,336,720\}）
- **解决的核心评测痛点**：推动 Transformer 与线性模型早期迭代，但数据集偏小且易饱和
- **原始链接**：Informer · iTransformer

## 原文与代码

- [Informer](https://arxiv.org/abs/2012.07436)
- [iTransformer](https://arxiv.org/html/2310.06625v4)

## 相关条目

- [[Transformer 时序模型]]：该基准推动 Transformer 时序模型早期迭代
- [[M4 与 Monash Archive]]：另一类跨频率单变量基准

## 相关术语

- [[长程时序预测（LTSF）]]：ETT/Weather/ECL/Traffic 的固定窗口长序列设定。
- [[预测窗口（Horizon）]]：H 取 96/192/336/720 是该基准的核心超参。

## 本地论文 PDF

- [[论文PDF/时序预测/2020_Informer__arXiv-2012.07436.pdf|2020 · Informer]]
- [[论文PDF/时序预测/2023_iTransformer__arXiv-2310.06625.pdf|2023 · iTransformer]]
