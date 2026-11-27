---
aliases:
  - "Dinomaly（CVPR 2025）"
type: "论文"
category: "异常检测"
year: 2025
venue: "CVPR 2025"
docs:
  - "[[05_异常检测_技术概括介绍]]"
  - "[[06_异常检测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 异常检测
---

# Dinomaly

> **论文** · 异常检测 ｜ 所属文档：[[05_异常检测_技术概括介绍|异常检测 · 技术概览]] · [[06_异常检测_前沿论文与技术|异常检测 · 前沿论文]]

## 注释

面向单模型统一多类 UAD 的极简纯 Transformer 重构架构，以 DINOv2 编码器、Noisy Bottleneck、Linear Attention 与宽松重构抑制恒等映射退化，使多类检测追平专用模型。


## 文档中的定位

- **所属模态**：视觉（多类 UAD）
- **机构 / 主要作者**：北京理工大学、清华大学（Jia Guo 等）
- **发表会议与年份**：CVPR 2025
- **学习设定**：统一多类单模型
- **核心技术创新**：DINOv2 + Noisy Bottleneck + Linear Attention + 宽松重构
- **代表性基准表现**：MVTec 99.6%/98.2% · VisA 98.7%/97.5% · Real-IAD 89.3%
- **原始链接**：arXiv:2405.14325 · CVPR 2025

## 文档摘录

- **英文原标题**：*Dinomaly: The Less Is More Philosophy in Multi-Class Unsupervised Anomaly Detection*
- **核心创新**：攻克“单模型统一检测所有工业类别（Multi-Class UAD）”中常见的恒等映射（Identity Mapping）退化问题，提出仅由 Attention 与 MLP 组成的极简纯 Transformer 重构架构，核心为四要素：（1）DINOv2-R 视觉基础编码器；（2）**Noisy Bottleneck**（利用 Dropout 注入噪声打破恒等捷径）；（3）**Linear Attention**（抑制局部直接复制）；（4）**Loose Reconstruction**（分组宽松约束）。
- **关键结论**：在统一多类设定下，**MVTec AD 图像级 AUROC 达 99.6%（像素级 98.2%）、VisA 达 98.7%（像素级 97.5%）、Real-IAD 达 89.3%**，首次使单模型多类检测全面追平甚至超越最先进单类专用模型（[arXiv:2405.14325](https:…

## 原文与代码

- [arXiv:2405.14325](https://arxiv.org/abs/2405.14325)
- [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Guo_Dinomaly_The_Less_Is_More_Philosophy_in_Multi-Class_Unsupervised_Anomaly_CVPR_2025_paper.html)

## 相关术语

- [[多类统一异常检测]]：论文攻克的单模型统一多类设定。
- [[重构式异常检测]]：纯 Transformer 重构范式的归属。

## 本地论文 PDF

- [[论文PDF/异常检测/2024_Dinomaly__arXiv-2405.14325.pdf|2024 · Dinomaly]]
