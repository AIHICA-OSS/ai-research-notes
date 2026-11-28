---
aliases:
  - "DADA（2025）"
type: "论文"
category: "异常检测"
year: 2025
venue: "arXiv 2025（v4）"
docs:
  - "[[05_异常检测_技术概括介绍]]"
  - "[[06_异常检测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 异常检测
---

# DADA

> **论文** · 异常检测 ｜ 所属文档：[[05_异常检测_技术概括介绍|异常检测 · 技术概览]] · [[06_异常检测_前沿论文与技术|异常检测 · 前沿论文]]

## 注释

面向跨领域零样本的通用时序检测器：用自适应瓶颈按领域动态调节表征压缩容量，并以双对抗解码器拉大正常-异常决策边界，实现一模多用并媲美专用 SOTA。


## 文档中的定位

- **所属模态**：时序通用基础模型
- **机构 / 主要作者**：Qichao Shentu 等
- **发表会议与年份**：arXiv 2025（v4）
- **学习设定**：跨领域零样本
- **核心技术创新**：自适应瓶颈（Adaptive Bottlenecks）+ 双对抗解码器
- **代表性基准表现**：零样本“一模多用”媲美或超越单数据集专用 SOTA 模型
- **原始链接**：arXiv:2405.15273

## 文档摘录

- **英文原标题**：*Towards a General Time Series Anomaly Detector with Adaptive Bottlenecks and Dual Adversarial Decoders*
- **核心创新**：针对通用基础模型难以适配多领域不同重构难度的问题，提出面向跨领域零样本检测（“one-model-for-many”）的通用时序异常检测器：设计**自适应瓶颈（Adaptive Bottlenecks）** 动态调节不同领域的表征压缩容量，并引入**双对抗解码器（Dual Adversarial Decoders）** 显式拉大正常序列与常见异常之间的决策边界，在零样本设定下媲美甚至超越针对单数据集专门训练的 SOTA 模型（[arXiv:2405.15273](https://arxiv.org/html/2405.15273v4)）。

## 原文与代码

- [arXiv:2405.15273](https://arxiv.org/html/2405.15273v4)

## 相关条目

- [[MOMENT]]：通用时序基础模型的对照基线
- [[时序基础模型（TSFM）]]：DADA 属于通用 TSFM 路线

## 相关术语

- [[重构式异常检测]]：DADA 以重构难度与瓶颈调控为核心
- [[零样本异常检测]]：跨领域“一模多用”的设定

## 本地论文 PDF

- [[论文PDF/异常检测/2024_Towards a General Time Series Anomaly Detector with Adaptive Bottlenecks and Dual__arXiv-2405.15273.pdf|2024 · Towards a General Time Series Anomaly Detector with Adaptive]]
