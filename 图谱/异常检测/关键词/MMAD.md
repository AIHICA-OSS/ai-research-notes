---
aliases:
  - "MMAD（及 AnomalyR1）"
  - "MMAD（ICLR 2025）与 MLLM 推理式检测（AnomalyGPT / AnomalyR1）"
type: "基准"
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

# MMAD

> **基准** · 异常检测 ｜ 所属文档：[[05_异常检测_技术概括介绍|异常检测 · 技术概览]] · [[06_异常检测_前沿论文与技术|异常检测 · 前沿论文]]

## 注释

覆盖 8,366 张工业图像与 39,672 个多模态问答对的 MLLM 异常检测全谱系基准，定义 7 大子任务并揭示 GPT-4o 平均仅 74.9%，直接催生 GRPO 推理式模型 AnomalyR1。


## 文档中的定位

- **所属模态**：视觉 + MLLM
- **机构 / 主要作者**：南科大、腾讯优图、上交大等（Xi Jiang 等）
- **发表会议与年份**：ICLR 2025
- **学习设定**：MLLM 推理评测
- **核心技术创新**：7 大工业子任务、8,366 图、39,672 问答对全谱系基准
- **代表性基准表现**：揭示 GPT-4o 平均仅 74.9%，催生 GRPO 推理模型 AnomalyR1
- **原始链接**：arXiv:2410.09453 · GitHub

## 文档摘录

- **英文原标题**：*MMAD: A Comprehensive Benchmark for Multimodal Large Language Models in Industrial Anomaly Detection*
- **核心创新**：继 [AnomalyGPT (AAAI 2024 Oral)](https://arxiv.org/abs/2308.15366) 将多模态大模型引入工业异常检测并消除手工阈值后，MMAD 构建了涵盖 **8,366 张工业图像与 39,672 个多模态问答对** 的全谱系评测基准，定义异常判定、缺陷分类、定位、描述与成因分析等 7 大子任务。
- **关键结论**：即便是当时领先的商业模型 **GPT-4o 平均准确率也仅达 74.9%**，揭示通用 MLLM 在细粒度工业缺陷上的短板，直接催生了采用强化学习（GRPO）提升视觉缺陷推理的新方向，如 3B 端到端推理模型 [AnomalyR1 (arXiv:2504.11914)](https://arxiv.org/abs/2504.11914)（[arXiv:2410.09453](https://arxiv.org/ab…

## 原文与代码

- [AnomalyR1](https://arxiv.org/abs/2504.11914)
- [arXiv:2410.09453](https://arxiv.org/abs/2410.09453)
- [GitHub](https://github.com/jam-cc/mmad)
- [AnomalyGPT (AAAI 2024 Oral)](https://arxiv.org/abs/2308.15366)

## 本地论文 PDF

- [[论文PDF/异常检测/2023_AnomalyGPT__arXiv-2308.15366.pdf|2023 · AnomalyGPT]]
- [[论文PDF/异常检测/2024_MMAD__arXiv-2410.09453.pdf|2024 · MMAD]]
- [[论文PDF/异常检测/2025_AnomalyR1__arXiv-2504.11914.pdf|2025 · AnomalyR1]]
