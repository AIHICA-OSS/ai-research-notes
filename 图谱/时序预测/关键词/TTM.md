---
aliases:
  - "Tiny Time Mixers (TTM)"
  - "轻量化与十亿级 MoE 两极探索：IBM TTM 与 Time-MoE"
type: "模型"
category: "时序预测"
year: 2024
venue: "NeurIPS 2024"
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 时序预测
---

# TTM

> **模型** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

IBM 轻量路线：以 MLP-Mixer 与自适应分块仅用 1M 级参数，在零样本与 5% 数据少样本微调中逼近十亿级模型，普通笔记本 CPU 即可训练与推理。


## 文档中的定位

- **机构 / 主要作者**：IBM Research（Vijay Ekambaram 等）
- **发表会议与年份**：NeurIPS 2024
- **骨干架构与参数规模**：轻量级预训练 MLP-Mixer（TSMixer），1M 参数起步
- **预训练语料规模**：跨领域公开时序预训练
- **多变量 / 协变量支持**：少样本外生变量混合微调
- **概率输出机制**：点预测为主（支持扩展）
- **原始链接**：arXiv:2401.03955 · Hugging Face

## 文档摘录

- **[IBM TTM (NeurIPS 2024)](https://arxiv.org/abs/2401.03955)**：基于 MLP-Mixer 与自适应分块，仅 **1M 参数起步**，在零样本与 5% 数据少样本微调中媲美十亿级模型，支持普通笔记本 CPU 推理与微调（[Hugging Face](https://huggingface.co/ibm-research/ttm-research-r2)）。
- **[Time-MoE (ICLR 2025 Spotlight)](https://arxiv.org/abs/2409.16040)**：首次从零将时序基础模型扩展至 **2.4B 参数**，推理时稀疏激活部分专家并配套开源 **Time-300B**（3,000 亿点）预训练语料。

## 原文与代码

- [arXiv:2401.03955](https://arxiv.org/abs/2401.03955)
- [Hugging Face](https://huggingface.co/ibm-granite/granite-timeseries-ttm-r2)
- [Hugging Face](https://huggingface.co/ibm-research/ttm-research-r2)
- [Time-MoE (ICLR 2025 Spotlight)](https://arxiv.org/abs/2409.16040)

## 相关条目

- [[TimesFM]]：同为 TSFM 代表
- [[TiRex]]：同为轻量级 TSFM

## 相关术语

- [[外生协变量]]：TTM 支持外生变量混合微调
- [[Fine-tuning（微调）]]：少样本微调是其核心用法

## 本地论文 PDF

- [[论文PDF/时序预测/2024_Time-MoE__arXiv-2409.16040.pdf|2024 · Time-MoE]]
- [[论文PDF/时序预测/2024_Tiny Time Mixers (TTMs)__arXiv-2401.03955.pdf|2024 · Tiny Time Mixers (TTMs)]]
