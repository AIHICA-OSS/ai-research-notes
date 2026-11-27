---
aliases:
  - "AnomalyCLIP（ICLR 2024）"
type: "论文"
category: "异常检测"
year: 2024
venue: "ICLR 2024"
docs:
  - "[[05_异常检测_技术概括介绍]]"
  - "[[06_异常检测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 异常检测
---

# AnomalyCLIP

> **论文** · 异常检测 ｜ 所属文档：[[05_异常检测_技术概括介绍|异常检测 · 技术概览]] · [[06_异常检测_前沿论文与技术|异常检测 · 前沿论文]]

## 注释

以对象无关的可学习文本提示专门学习通用「正常/异常」状态语义，并用 DPAM 对角占优注意力增强局部缺陷感知，实现跨数据集零样本分类与像素级定位。


## 文档中的定位

- **所属模态**：视觉/多模态
- **机构 / 主要作者**：浙江大学、SMU（Qihang Zhou, Guansong Pang 等）
- **发表会议与年份**：ICLR 2024
- **学习设定**：零样本（ZSAD）
- **核心技术创新**：对象无关可学习文本提示 + DPAM 注意力
- **代表性基准表现**：MVTec AD 91.5%/91.1%；VisA 82.1%/95.5%（图/像素 AUROC）
- **原始链接**：arXiv:2310.18961 · GitHub

## 文档摘录

- **英文原标题**：*AnomalyCLIP: Object-agnostic Prompt Learning for Zero-shot Anomaly Detection*
- **核心创新**：针对原生 CLIP 偏向物体前景类别而非细粒度缺陷状态的问题，提出**对象无关的可学习文本提示（Object-agnostic Prompt Learning）**，专门学习通用的“正常/异常”状态语义；并将视觉编码器深层自注意力替换为对角占优注意力（DPAM），联合优化全局与局部损失。
- **关键结论**：在跨数据集零样本设定下，于 MVTec AD 取得 **91.5% 图像级 AUROC / 91.1% 像素级 AUROC**，在 VisA 取得 **82.1% 图像级 / 95.5% 像素级 AUROC**，并能直接迁移至多类医疗影像缺陷检测（[arXiv:2310.18961](https://arxiv.org/abs/2310.18961)）。

## 原文与代码

- [arXiv:2310.18961](https://arxiv.org/abs/2310.18961)
- [GitHub](https://github.com/zqhang/AnomalyCLIP)

## 相关术语

- [[零样本异常检测]]：论文所属的 ZSAD 设定。
- [[视觉-语言对齐]]：对象无关可学习文本提示的跨模态对齐基础。

## 本地论文 PDF

- [[论文PDF/异常检测/2023_AnomalyCLIP__arXiv-2310.18961.pdf|2023 · AnomalyCLIP]]
