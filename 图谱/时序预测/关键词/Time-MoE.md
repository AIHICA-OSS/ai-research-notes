---
aliases:
  - "轻量化与十亿级 MoE 两极探索：IBM TTM 与 Time-MoE"
type: "模型"
category: "时序预测"
year: 2025
venue: "ICLR 2025 Spotlight"
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 时序预测
---

# Time-MoE

> **模型** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

首个十亿级时序 MoE：Decoder-only 稀疏专家扩展到 2.4B 参数，推理时只激活部分专家，并开源 3,000 亿点的 Time-300B 语料，验证了时序基础模型的规模化扩展路线。


## 文档中的定位

- **机构 / 主要作者**：蚂蚁集团 / 普林斯顿等（Xiaoming Shi, Shiyu Wang 等）
- **发表会议与年份**：ICLR 2025 Spotlight
- **骨干架构与参数规模**：首个十亿级稀疏 MoE Decoder-only（最高 2.4B 参数）
- **预训练语料规模**：Time-300B（3,000 亿时间点，9 领域）
- **多变量 / 协变量支持**：单变量为主（多分辨率预测头）
- **概率输出机制**：点预测（支持 4096 上下文）
- **原始链接**：arXiv:2409.16040 · GitHub

## 文档摘录

- **[IBM TTM (NeurIPS 2024)](https://arxiv.org/abs/2401.03955)**：基于 MLP-Mixer 与自适应分块，仅 **1M 参数起步**，在零样本与 5% 数据少样本微调中媲美十亿级模型，支持普通笔记本 CPU 推理与微调（[Hugging Face](https://huggingface.co/ibm-research/ttm-research-r2)）。
- **[Time-MoE (ICLR 2025 Spotlight)](https://arxiv.org/abs/2409.16040)**：首次从零将时序基础模型扩展至 **2.4B 参数**，推理时稀疏激活部分专家并配套开源 **Time-300B**（3,000 亿点）预训练语料。

## 原文与代码

- [arXiv:2409.16040](https://arxiv.org/abs/2409.16040)
- [GitHub](https://github.com/Time-MoE/Time-MoE)
- [IBM TTM (NeurIPS 2024)](https://arxiv.org/abs/2401.03955)
- [Hugging Face](https://huggingface.co/ibm-research/ttm-research-r2)

## 本地论文 PDF

- [[论文PDF/时序预测/2024_Time-MoE__arXiv-2409.16040.pdf|2024 · Time-MoE]]
- [[论文PDF/时序预测/2024_Tiny Time Mixers (TTMs)__arXiv-2401.03955.pdf|2024 · Tiny Time Mixers (TTMs)]]
