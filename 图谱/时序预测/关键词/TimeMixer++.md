---
aliases:
  - "垂直高维、非 Transformer、上下文先验与多模态新范式"
type: "模型"
category: "时序预测"
year: 2025
venue: "ICLR 2025 Oral"
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 时序预测
---

# TimeMixer++

> **模型** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

把多周期序列重构成 2D 多分辨率时间图像的通用时序模式机：通过分解混合在微观与宏观尺度间交互，统一覆盖预测、分类、插补与异常检测等 8 大任务。


## 文档中的定位

- **机构 / 主要作者**：蚂蚁集团 / 浙大等（Shiyu Wang 等）
- **发表会议与年份**：ICLR 2025 Oral
- **骨干架构与参数规模**：通用时序模式机（TSPM）：2D 多分辨率时间图像 + 分解混合
- **预训练语料规模**：领域内有监督训练（8 大任务）
- **多变量 / 协变量支持**：多变量全任务支持
- **概率输出机制**：点预测 / 分类 / 插补 / 异常检测
- **原始链接**：arXiv:2410.16032 · GitHub

## 文档摘录

- **[Toto 1.0 (NeurIPS 2025)](https://arxiv.org/abs/2505.14766) → [Toto 2.0 (2026)](https://arxiv.org/html/2605.20119v2)**：面向高维云可观测性指标，1.0 在 BOOM 上较 Moirai-Base 降 13.1% MASE 与 12.4% CRPS；2.0 通过 u-μP 扩展至 4M–2.5B 参数族，并融入 57.5% 基于 [TempoPFN](https://arxiv.org/html/2510.25502v1) 的合成先验。
- **[TiRex (NeurIPS 2025)](https://arxiv.org/abs/2505.23719)**：仅 **35M 参数**的纯 **xLSTM（sLSTM 块）** 架构配连续 Patch 掩码，在 GIFT-Eval 取得 **0.411 CRPS**。
- **[TabPFN-TS (2025–2026)](https://arxiv.org/abs/2501.02945)**：复用纯合成数据预训练的表格基础模型 **TabPFN-v2*…

## 原文与代码

- [arXiv:2410.16032](https://arxiv.org/abs/2410.16032)
- [GitHub](https://github.com/kwuking/TimeMixer)
- [Toto 1.0 (NeurIPS 2025)](https://arxiv.org/abs/2505.14766)
- [Toto 2.0 (2026)](https://arxiv.org/html/2605.20119v2)
- [TempoPFN](https://arxiv.org/html/2510.25502v1)
- [TiRex (NeurIPS 2025)](https://arxiv.org/abs/2505.23719)

## 相关术语

- [[多速率采样]]：多尺度下采样与 PDM/FMM 跨尺度混合的基础。
- [[时序分解]]：2D 多分辨率时间图像建立在多尺度分解混合之上。

## 本地论文 PDF

- [[论文PDF/时序预测/2024_TimeMixer++__arXiv-2410.16032.pdf|2024 · TimeMixer++]]
- [[论文PDF/时序预测/2025_From Tables to Time__arXiv-2501.02945.pdf|2025 · From Tables to Time]]
- [[论文PDF/时序预测/2025_TempoPFN__arXiv-2510.25502.pdf|2025 · TempoPFN]]
- [[论文PDF/时序预测/2025_This Time is Different__arXiv-2505.14766.pdf|2025 · This Time is Different]]
- [[论文PDF/时序预测/2025_TiRex__arXiv-2505.23719.pdf|2025 · TiRex]]
- [[论文PDF/时序预测/2026_Toto 2.0__arXiv-2605.20119.pdf|2026 · Toto 2.0]]
