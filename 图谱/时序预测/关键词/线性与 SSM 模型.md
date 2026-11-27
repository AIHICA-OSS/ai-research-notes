---
aliases:
  - "第五代：线性、全 MLP 与状态空间模型（SSM / xLSTM）"
type: "技术路线"
category: "时序预测"
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
related:
  - "[[TimeMixer++]]"
  - "[[TiRex]]"
  - "[[TIME]]"
tags:
  - 图谱节点
  - 时序预测
---

# 线性与 SSM 模型

> **技术路线** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 注释

第五代技术路线：DLinear 用趋势-季节分解加单层线性投影反超复杂 Transformer，TimeMixer 做多尺度混合，S-Mamba 与 xLSTM 以线性复杂度支撑长程建模。


## 文档摘录

- **[DLinear (AAAI 2023)](https://arxiv.org/abs/2205.13504)**：指出自注意力的置换不变性会损失时序顺序信息，仅用“移动平均趋势-季节分解 + 两个单层线性投影”便在多个长序列基准上反超早期复杂 Transformer，引发全领域对归纳偏置的深刻反思。
- **[TimeMixer (ICLR 2024)](https://arxiv.org/abs/2405.14616) 与 [TimeMixer++ (ICLR 2025 Oral)](https://arxiv.org/abs/2410.16032)**：利用多尺度下采样在微观与宏观尺度间执行“自底向上季节混合 + 自顶向下趋势混合”（PDM/FMM）；TimeMixer++ 进一步将多周期序列重构为 2D 多分辨率时间图像。
- **状态空间模型与现代循环架构**：[S-Mamba (2024)](https://arxiv.org/abs/2403.11144) 利用选择性状态空间（Mamba）实现线性复杂度长程建模；[TiRex (NeurIPS 2025)](https://arxiv.org/abs/2505.23719) 采用纯 **xLSTM（sLSTM 块）** 以仅 35M 参数实现极强长程零样本预测，证明非 Transformer 序列架构的强大生命力。

## 原文与代码

- [DLinear (AAAI 2023)](https://arxiv.org/abs/2205.13504)
- [TimeMixer (ICLR 2024)](https://arxiv.org/abs/2405.14616)
- [TimeMixer++ (ICLR 2025 Oral)](https://arxiv.org/abs/2410.16032)
- [S-Mamba (2024)](https://arxiv.org/abs/2403.11144)
- [TiRex (NeurIPS 2025)](https://arxiv.org/abs/2505.23719)

## 相关条目

- [[TimeMixer++]]
- [[TiRex]]
- [[TIME]]

## 相关术语

- [[状态空间模型（SSM）]]：S-Mamba 的选择性状态空间实现线性复杂度长程建模。
- [[时序分解]]：DLinear 用移动平均分解加线性投影反超 Transformer。

## 本地论文 PDF

- [[论文PDF/时序预测/2022_Are Transformers Effective for Time Series Forecasting__arXiv-2205.13504.pdf|2022 · Are Transformers Effective for Time Series Forecasting?]]
- [[论文PDF/时序预测/2024_Is Mamba Effective for Time Series Forecasting__arXiv-2403.11144.pdf|2024 · Is Mamba Effective for Time Series Forecasting?]]
- [[论文PDF/时序预测/2024_TimeMixer++__arXiv-2410.16032.pdf|2024 · TimeMixer++]]
- [[论文PDF/时序预测/2024_TimeMixer__arXiv-2405.14616.pdf|2024 · TimeMixer]]
- [[论文PDF/时序预测/2025_TiRex__arXiv-2505.23719.pdf|2025 · TiRex]]
