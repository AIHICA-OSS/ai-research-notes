---
aliases:
  - "MuSc / MuSc-V2"
  - "MuSc（ICLR 2024）与 MuSc-V2（2025–2026）"
type: "论文"
category: "异常检测"
year: 2026
venue: "ICLR 2024 / TPAMI 2025–2026"
docs:
  - "[[05_异常检测_技术概括介绍]]"
  - "[[06_异常检测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 异常检测
---

# MuSc

> **论文** · 异常检测 ｜ 所属文档：[[05_异常检测_技术概括介绍|异常检测 · 技术概览]] · [[06_异常检测_前沿论文与技术|异常检测 · 前沿论文]]

## 注释

完全免训练、免文本提示的零样本工业异常检测：利用同批次待测图像中正常 Patch 占多数的先验做多尺度互评分，完成分类与像素定位；扩展 MuSc-V2 进一步走向多模态。


## 文档中的定位

- **所属模态**：视觉/多模态
- **机构 / 主要作者**：华中科技大学、特伦托大学（Xurui Li 等）
- **发表会议与年份**：ICLR 2024 / TPAMI 2025–2026
- **学习设定**：无训练零样本
- **核心技术创新**：批量无标签图像多尺度互评分（Mutual Scoring），免文本提示
- **代表性基准表现**：免训练、免辅助集下在 MVTec AD / VisA 取得领先零样本精度
- **原始链接**：arXiv:2401.16753 · MuSc-V2

## 文档摘录

- **英文原标题**：*MuSc: Zero-Shot Industrial Anomaly Classification and Segmentation with Mutual Scoring of the Unlabeled Images*
- **核心创新**：完全摆脱文本提示词与辅助训练集依赖，提出**无训练（Training-Free）的批量无标签图像互评分机制（Mutual Scoring）**——利用同一批次待测工业图像中正常 Patch 占绝大多数的隐式先验，通过多尺度局部 Patch 聚合与相互相似度计算实现零样本分类与像素定位（[arXiv:2401.16753](https://arxiv.org/abs/2401.16753)）。其扩展版 [MuSc-V2](https://arxiv.org/html/2511.10047v2) 进一步拓展至多模态场景。

## 原文与代码

- [arXiv:2401.16753](https://arxiv.org/abs/2401.16753)
- [MuSc-V2](https://arxiv.org/html/2511.10047v2)

## 相关条目

- [[AnomalyCLIP]]：零样本视觉 AD 的对照方法
- [[VisualAD]]：后续去语言分支的零样本框架

## 相关术语

- [[零样本异常检测]]：无训练批量互评分所属的零样本设定。
- [[像素级指标]]：其异常分割与像素定位的评测口径。
- [[图像级指标]]：零样本分类的主报告口径

## 本地论文 PDF

- [[论文PDF/异常检测/2024_MuSc__arXiv-2401.16753.pdf|2024 · MuSc]]
- [[论文PDF/异常检测/2025_MuSc-V2__arXiv-2511.10047.pdf|2025 · MuSc-V2]]
