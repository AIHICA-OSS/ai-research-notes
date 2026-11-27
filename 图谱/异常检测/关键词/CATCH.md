---
aliases:
  - "CATCH（ICLR 2025）"
type: "论文"
category: "异常检测"
year: 2025
venue: "ICLR 2025"
docs:
  - "[[05_异常检测_技术概括介绍]]"
  - "[[06_异常检测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 异常检测
---

# CATCH

> **论文** · 异常检测 ｜ 所属文档：[[05_异常检测_技术概括介绍|异常检测 · 技术概览]] · [[06_异常检测_前沿论文与技术|异常检测 · 前沿论文]]

## 注释

将多变量时序经 FFT 转入频域并按频带分块，配合通道感知融合显式捕捉跨变量相关性，使单一模型同时高精度检测高频点异常与低频周期/形态子序列异常。


## 文档中的定位

- **所属模态**：时序（频域）
- **机构 / 主要作者**：DecisionIntelligence（Xingjian Wu 等）
- **发表会议与年份**：ICLR 2025
- **学习设定**：无监督多变量
- **核心技术创新**：频域分块（Frequency Patching）+ 通道感知融合
- **代表性基准表现**：同步高精度检测异构点异常与周期/形态子序列异常
- **原始链接**：arXiv:2410.12261 · GitHub

## 文档摘录

- **英文原标题**：*CATCH: Channel-Aware Multivariate Time Series Anomaly Detection via Frequency Patching*
- **核心创新**：将多变量时序转换至频域并进行**频域分块（Frequency Patching）**，结合通道感知融合机制显式捕捉不同频段上的跨变量相关性，使单一模型能够同时高精度检测异构点异常与周期/形态子序列异常（[arXiv:2410.12261](https://arxiv.org/abs/2410.12261)）。

## 原文与代码

- [arXiv:2410.12261](https://arxiv.org/abs/2410.12261)
- [GitHub](https://github.com/decisionintelligence/CATCH)

## 相关术语

- [[频域异常检测]]：频域分块与通道感知融合的方法归属。
- [[群体异常]]：周期破坏与形态漂移是其核心检测对象。

## 本地论文 PDF

- [[论文PDF/异常检测/2024_CATCH__arXiv-2410.12261.pdf|2024 · CATCH]]
