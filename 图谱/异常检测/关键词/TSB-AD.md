---
aliases:
  - "TSB-AD（NeurIPS 2024）与 TAB（VLDB 2025）"
type: "基准"
category: "异常检测"
year: 2024
venue: "NeurIPS 2024 D&B"
docs:
  - "[[05_异常检测_技术概括介绍]]"
  - "[[06_异常检测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 异常检测
---

# TSB-AD

> **基准** · 异常检测 ｜ 所属文档：[[05_异常检测_技术概括介绍|异常检测 · 技术概览]] · [[06_异常检测_前沿论文与技术|异常检测 · 前沿论文]]

## 注释

从 40 个数据集清洗出 1,070 条高质量时序、公平评测 40 种算法并确立 VUS-PR 指标的时序检测基准，揭示单变量与常规场景下简洁统计/机器学习方法常优于复杂深度模型。


## 文档中的定位

- **所属模态**：时序基准
- **机构 / 主要作者**：俄亥俄州立大学（Qinghua Liu, John Paparrizos）
- **发表会议与年份**：NeurIPS 2024 D&B
- **学习设定**：基准与指标重构
- **核心技术创新**：40 数据集清洗出 1,070 条高质量时序 + 40 算法公平评测
- **代表性基准表现**：确立 VUS-PR 指标；揭示单变量下简洁统计/ML 常优于深度网
- **原始链接**：OpenReview · GitHub
- **规模与核心特点**：精选清洗自 40 个数据集的 1,070 条高质量单/多变量时序，公平评测 40 种算法，推荐 VUS-PR
- **原始链接**：NeurIPS 2024 · GitHub

## 文档摘录

- **英文原标题**：*The Elephant in the Room: Towards A Reliable Time-Series Anomaly Detection Benchmark*
- **核心创新与结论**：[TSB-AD](https://openreview.net/forum?id=R6kJtWsTGy) 清洗构建了 40 个数据集共 1,070 条高质量时序，系统确立 **VUS-PR** 指标并公平评测 40 种算法，揭示**在单变量与常规场景下简洁统计/机器学习方法常优于复杂深度模型**；深度网络在多变量场景具有优势，而通用时序基础模型在点异常上表现突出但复杂子序列异常仍需专门优化。2025 年 VLDB 基准 [TAB](https://arxiv.org/html/2506.18046v1) 亦独立印证了这一结论。

## 原文与代码

- [OpenReview](https://openreview.net/forum?id=R6kJtWsTGy)
- [GitHub](https://github.com/thedatumorg/TSB-AD)
- [TAB](https://arxiv.org/html/2506.18046v1)

## 相关术语

- [[VUS-PR]]：本基准确立并推荐的时序检测核心指标。
- [[PA 指标]]：TSB-AD 所取代的旧式事件级评估协议。

## 本地论文 PDF

- [[论文PDF/异常检测/2021_Towards a Rigorous Evaluation of Time-series Anomaly Detection__arXiv-2109.05257.pdf|2021 · Rigorous TSAD Evaluation]]
- [[论文PDF/异常检测/2025_TAB__arXiv-2506.18046.pdf|2025 · TAB]]
