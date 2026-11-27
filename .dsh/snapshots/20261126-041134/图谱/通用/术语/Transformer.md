---
aliases:
  - "Transformer 架构"
type: 术语
category: 通用
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
  - "[[05_异常检测_技术概括介绍]]"
  - "[[06_异常检测_前沿论文与技术]]"
related:
  - "[[Transformer 时序模型]]"
  - "[[TimeXer]]"
  - "[[Dinomaly]]"
tags:
  - 图谱节点
  - 术语
  - 通用
---

# Transformer

> **术语** · 通用 ｜ 相关文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[05_异常检测_技术概括介绍|异常检测 · 技术概览]]

## 定义

Transformer 是以多头自注意力为核心、支持序列并行建模的神经网络架构，也是当代大语言模型与时序基础模型的默认骨干网络。

## 注释

文档中 Transformer 的“统治”与“被反思”同时出现：时序方向第四代以 Transformer 为主线（Informer、PatchTST、iTransformer），第五代 DLinear、xLSTM 又质疑其归纳偏置是否匹配时序数据；异常检测方向 TranAD、Dinomaly 同样以 Transformer 重构为核心，Dinomaly 甚至用“Attention + MLP”的极简纯 Transformer 追平专用单类模型。它的优势来自可并行训练与长程依赖建模，但计算与显存开销随序列长度平方增长，Patch 化正是为缓解这一代价。常见误区是认为 Transformer 一定优于线性模型——文档明确指出在小数据或强周期场景下 DLinear 等线性基线可以反超，架构选择需配合数据规模与归纳偏置。

## 文档出处

- [[03_时序预测_技术概括介绍#3.4 第四代：Transformer 时代（从点级注意力到 Patch 与变量级反转）]]：PatchTST、iTransformer 等奠定现代 Transformer 时序范式。
- [[04_时序预测_前沿论文与技术#3.6 垂直高维、非 Transformer、上下文先验与多模态新范式]]：TiRex 以 xLSTM 证明非 Transformer 骨干仍具竞争力。
- [[05_异常检测_技术概括介绍#3.2 时序异常检测（Time Series Anomaly Detection, TSAD）]]：TranAD 用双阶段 Transformer 放大微小异常的重构偏差。
- [[06_异常检测_前沿论文与技术#3.1 视觉与多模态零样本 / 基础模型异常检测]]：Dinomaly 以极简纯 Transformer 重构实现多类统一检测。

## 相关节点

- [[Transformer 时序模型]]：梳理 Transformer 在时序预测中的模型族与代际演进。
- [[TimeXer]]：面向外生变量的专用 Transformer 架构。
- [[Dinomaly]]：CVPR 2025 的纯 Transformer 多类统一异常检测模型。

## 相关术语

- [[自注意力机制]]：Transformer 的核心计算单元。
- [[LLM（大语言模型）]]：以 Transformer 为骨干的大规模语言模型。
- [[Token]]：Transformer 的输入离散单元。
