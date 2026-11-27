---
aliases:
  - "MOMENT（ICML 2024）"
type: "论文"
category: "异常检测"
year: 2024
venue: "ICML 2024"
docs:
  - "[[05_异常检测_技术概括介绍]]"
  - "[[06_异常检测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 异常检测
---

# MOMENT

> **论文** · 异常检测 ｜ 所属文档：[[05_异常检测_技术概括介绍|异常检测 · 技术概览]] · [[06_异常检测_前沿论文与技术|异常检测 · 前沿论文]]

## 注释

首个开源多任务时序基础模型家族，基于掩码时序建模在跨领域语料上预训练，经零样本重构打分或轻量微调即可覆盖预测、分类、插补与异常检测。


## 文档中的定位

- **所属模态**：时序基础模型
- **机构 / 主要作者**：CMU、宾大等（Mononito Goswami 等）
- **发表会议与年份**：ICML 2024
- **学习设定**：零样本 / 微调
- **核心技术创新**：首个开源多任务时序基础模型（Masked Time-Series Modeling）
- **代表性基准表现**：零样本下在 UCR 档案 44 条时序上展现出强竞争力
- **原始链接**：arXiv:2402.03885 · GitHub

## 文档摘录

- **英文原标题**：*MOMENT: A Family of Open Time-series Foundation Models*
- **核心创新**：开源首个覆盖预测、分类、插补与异常检测的多任务时序基础模型家族，基于 Masked Time-Series Modeling 编码器在跨领域语料 Time-series Pile 上预训练，支持无需参数更新的零样本重构打分与轻量微调（[arXiv:2402.03885](https://arxiv.org/abs/2402.03885)）。

## 原文与代码

- [arXiv:2402.03885](https://arxiv.org/abs/2402.03885)
- [GitHub](https://github.com/moment-timeseries-foundation-model/moment)

## 本地论文 PDF

- [[论文PDF/异常检测/2024_MOMENT__arXiv-2402.03885.pdf|2024 · MOMENT]]
