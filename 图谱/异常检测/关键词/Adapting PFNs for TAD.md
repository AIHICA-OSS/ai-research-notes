---
aliases:
  - "先验拟合网络（PFN / TabPFN）在表格与图异常检测中的适配（2026）"
type: "论文"
category: "异常检测"
year: 2026
venue: "arXiv 2026"
docs:
  - "[[05_异常检测_技术概括介绍]]"
  - "[[06_异常检测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 异常检测
---

# Adapting PFNs for TAD

> **论文** · 异常检测 ｜ 所属文档：[[05_异常检测_技术概括介绍|异常检测 · 技术概览]] · [[06_异常检测_前沿论文与技术|异常检测 · 前沿论文]]

## 注释

系统研究先验拟合网络（TabPFN）在表格异常检测参考集受未知异常污染时的适配问题，量化原始 kNN 掉点 11 AUROC 的退化并提出鲁棒策略，把上下文学习基础模型推向抗污染的真实无监督场景。


## 文档中的定位

- **所属模态**：表格基础模型
- **机构 / 主要作者**：2026 前沿研究
- **发表会议与年份**：arXiv 2026
- **学习设定**：零/少样本抗污染
- **核心技术创新**：先验拟合网络（PFN / TabPFN）在参考集污染下的表格异常检测适配
- **代表性基准表现**：量化参考集污染影响（原始 kNN 掉点 11 AUROC）并提出鲁棒策略
- **原始链接**：arXiv:2610.06693 · From Zero to Hero

## 文档摘录

- **代表工作**：[Adapting PFNs for Tabular Anomaly Detection (arXiv:2610.06693)](https://arxiv.org/html/2610.06693v1) 与基于 TabPFN 的图异常检测迁移研究（[arXiv:2601.17301](https://arxiv.org/pdf/2601.17301)）。
- **核心进展**：系统验证了基于上下文学习的表格基础模型在极小样本与跨领域表格异常检测中的优势，同时重点攻克了参考集含未知异常污染（Contamination）时的性能退化问题。

## 原文与代码

- [arXiv:2610.06693](https://arxiv.org/html/2610.06693v1)
- [From Zero to Hero](https://arxiv.org/abs/2602.03018)
- [arXiv:2601.17301](https://arxiv.org/pdf/2601.17301)

## 相关条目

- [[FoMo-0D]]：同属 PFN 零样本表格异常检测
- [[Isolation Forest]]：表格异常检测的经典基线
- [[PyOD]]：表格异常检测的工具生态
- [[图异常检测]]：TabPFN 正被迁移到图异常检测

## 相关术语

- [[污染率]]：本页核心变量：参考集混入未知异常的比例
- [[异常分数]]：PFN 输出离群概率后的打分对象

## 本地论文 PDF

- [[论文PDF/异常检测/2026_Adapting prior-data fitted networks for tabular anomaly detection__arXiv-2610.06693.pdf|2026 · Adapting prior-data fitted networks for tabular anomaly dete]]
- [[论文PDF/异常检测/2026_From Zero to Hero__arXiv-2602.03018.pdf|2026 · From Zero to Hero]]
- [[论文PDF/异常检测/2026_Tabular Foundation Models are Strong Graph Anomaly Detectors__arXiv-2601.17301.pdf|2026 · Tabular Foundation Models are Strong Graph Anomaly Detectors]]
