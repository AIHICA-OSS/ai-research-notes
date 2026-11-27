---
aliases:
  - "FoMo-0D（及 FoMo-X）"
  - "FoMo-0D（2024–2025）及其 2026 演进（FoMo-X / From Zero to Hero）"
type: "论文"
category: "异常检测"
year: 2026
venue: "arXiv 2024–2026"
docs:
  - "[[05_异常检测_技术概括介绍]]"
  - "[[06_异常检测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 异常检测
---

# FoMo-0D

> **论文** · 异常检测 ｜ 所属文档：[[05_异常检测_技术概括介绍|异常检测 · 技术概览]] · [[06_异常检测_前沿论文与技术|异常检测 · 前沿论文]]

## 注释

基于合成高斯混合先验预训练的首个零样本表格离群点基础模型，推理时以单次上下文前向直接输出异常分数，免去目标表格重训与调参，并衍生出可解释的 FoMo-X。


## 文档中的定位

- **所属模态**：表格基础模型
- **机构 / 主要作者**：Leman Akoglu 等
- **发表会议与年份**：arXiv 2024–2026
- **学习设定**：零样本 ICL
- **核心技术创新**：基于合成高斯混合先验的零样本表格离群点基础模型 + 可解释扩展
- **代表性基准表现**：免训练单次前向推理，跨表零样本性能优异
- **原始链接**：arXiv:2409.05672 · FoMo-X · GitHub

## 文档摘录

- **英文原标题**：*FoMo-0D: A Foundation Model for Zero-shot Tabular Outlier Detection*
- **核心创新**：受先验拟合网络（PFN）启发，基于高斯混合模型合成先验预训练首个**零样本表格离群点检测基础模型**，推理时直接以单次上下文前向（In-Context Learning）完成异常打分，无需针对下游表格重新训练或调参（[arXiv:2409.05672](https://arxiv.org/abs/2409.05672)）。2026 年该方向进一步拓展至可解释性模块 [FoMo-X (arXiv:2603.17570)](https://arxiv.org/html/2603.17570v1) 与更强零样本先验演进 [Advancing Zero-Shot Foundation Models for Tabular Outlier Detection (arXiv:2602.03018)](https://arxiv.org/abs/2602.03018)。

## 原文与代码

- [arXiv:2409.05672](https://arxiv.org/abs/2409.05672)
- [FoMo-X](https://arxiv.org/html/2603.17570v1)
- [GitHub](https://github.com/A-Chicharito-S/FoMo-0D)
- [Advancing Zero-Shot Foundation Models for Tabular Outlier Detection (arXiv:2602.03018)](https://arxiv.org/abs/2602.03018)

## 相关术语

- [[污染率]]：参考集污染的鲁棒性是零样本表格离群检测的重点。
- [[异常分数]]：单次上下文前向直接输出离群分数。

## 本地论文 PDF

- [[论文PDF/异常检测/2024_FoMo-0D__arXiv-2409.05672.pdf|2024 · FoMo-0D]]
- [[论文PDF/异常检测/2026_FoMo X__arXiv-2603.17570.pdf|2026 · FoMo X]]
- [[论文PDF/异常检测/2026_From Zero to Hero__arXiv-2602.03018.pdf|2026 · From Zero to Hero]]
