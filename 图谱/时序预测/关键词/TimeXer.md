---
aliases:
  - "清华 THUML 体系：Timer-XL、Sundial 与 TimeXer"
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

# TimeXer

> **模型** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

THUML 面向外生变量预测的专用 Transformer：内生变量走 Patch 自注意力，外生变量走交叉注意力，并以全局内生 Token 桥接两者，专精含协变量的预测场景。


## 文档中的定位

- **机构 / 主要作者**：清华大学 THUML（Yuxuan Wang, Haixu Wu 等）
- **发表会议与年份**：NeurIPS 2024
- **骨干架构与参数规模**：专用 Transformer：内生 Patch + 外生交叉注意力 + 全局内生 Token
- **预训练语料规模**：领域内有监督训练
- **多变量 / 协变量支持**：专精外生变量建模
- **概率输出机制**：点预测
- **原始链接**：arXiv:2402.19072 · OpenReview

## 文档摘录

- **[Timer-XL (ICLR 2025)](https://arxiv.org/abs/2410.04803)**：以 2D **TimeAttention** 将 Next-Token Prediction 从一维推广至多变量时空序列。
- **[Sundial (ICML 2025 Oral)](https://arxiv.org/abs/2502.00816)**：在万亿点 TimeBench 预训练，以 **TimeFlow Loss**（连续空间流匹配）替代离散量化，实现毫秒级多峰概率轨迹采样；该团队 2026 年 3 月进一步发布了十亿级串行扩展技术报告 [Timer-S1](https://www.researchgate.net/publication/401600997_Timer-S1_A_Billion-Scale_Time_Series_Foundation_Model_with_Serial_Scaling)。
- **[TimeXer (NeurIPS 2024)](https://arxiv.org/abs/2402.19072)**：面向外生变量预测，通过内生 Patch 自注意力、…

## 原文与代码

- [arXiv:2402.19072](https://arxiv.org/abs/2402.19072)
- [OpenReview](https://openreview.net/forum?id=INAeUQ04lT)
- [Timer-XL (ICLR 2025)](https://arxiv.org/abs/2410.04803)
- [Sundial (ICML 2025 Oral)](https://arxiv.org/abs/2502.00816)
- [Timer-S1](https://www.researchgate.net/publication/401600997_Timer-S1_A_Billion-Scale_Time_Series_Foundation_Model_with_Serial_Scaling)

## 相关术语

- [[外生协变量]]：模型专精的建模对象，含过去与未来协变量。
- [[通道相关（CD）]]：外生交叉注意力本质上是受控的通道交互。

## 本地论文 PDF

- [[论文PDF/时序预测/2024_TimeXer__arXiv-2402.19072.pdf|2024 · TimeXer]]
- [[论文PDF/时序预测/2024_Timer-XL__arXiv-2410.04803.pdf|2024 · Timer-XL]]
- [[论文PDF/时序预测/2025_Sundial__arXiv-2502.00816.pdf|2025 · Sundial]]
- [[论文PDF/时序预测/2026_Timer-S1__arXiv-2603.04791.pdf|2026 · Timer-S1]]
