---
aliases:
  - "第二代：传统机器学习（GBDT 全局表格化范式）"
type: "技术路线"
category: "时序预测"
docs:
  - "[[03_时序预测_技术概括介绍]]"
tags:
  - 图谱节点
  - 时序预测
---

# GBDT 全局表格化

> **技术路线** · 时序预测 ｜ 所属文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]]

## 注释

第二代路线：用滞后特征、多窗口滚动统计量与日历特征把时序预测转成表格监督回归，并在全量序列上训练单一全局模型；M5 竞赛前 50 名均采用 LightGBM，但树模型缺乏线性外推能力。


## 文档摘录

- **核心机制**：以 [LightGBM](https://arxiv.org/pdf/2203.06848)、XGBoost、CatBoost 为代表，通过手工构造**滞后特征（Lag）**、**多窗口滑动统计量（Rolling Mean/Std）**、**日历周期特征**与静态类别特征，将时序预测转化为标准表格监督回归，并在全量序列上训练单一**全局模型（Global Model）**。
- **多步策略**：采用递归单步预测（Recursive，易累积误差）或为每个未来步长训练独立模型（Direct）。在 M5 零售预测竞赛中前 50 名全部采用 LightGBM（[INFORMS Demand Forecasting Study](https://pubsonline.informs.org/doi/10.1287/inte.2024.0126)）。
- **核心局限**：树模型天然缺乏线性外推能力（对超出训练集极值的新高趋势预测会截断），且强依赖领域特征工程。

## 原文与代码

- [LightGBM](https://arxiv.org/pdf/2203.06848)
- [INFORMS Demand Forecasting Study](https://pubsonline.informs.org/doi/10.1287/inte.2024.0126)

## 相关条目

- [[传统统计模型]]：第一代局部模型，GBDT 表格化的前代
- [[早期深度学习]]：第三代深度模型，接续表格化路线
- [[Transformer 时序模型]]：第四代路线，与 GBDT 形成对照

## 相关术语

- [[外生协变量]]：GBDT 的强项是任意静态/动态特征融合
- [[概率预测]]：分位数回归目标输出预测分布

## 本地论文 PDF

- [[论文PDF/时序预测/2022_A Comparative Study on Forecasting of Retail Sales__arXiv-2203.06848.pdf|2022 · A Comparative Study on Forecasting of Retail Sales]]
