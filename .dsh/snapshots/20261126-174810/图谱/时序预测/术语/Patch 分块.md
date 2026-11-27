---
aliases:
  - "Patching"
  - "子序列分块"
  - "Patch Token"
type: 术语
category: 时序预测
docs:
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
related:
  - "[[TimesFM]]"
tags:
  - 图谱节点
  - 术语
  - 时序预测
---

# Patch 分块

> **术语** · 时序预测 ｜ 相关文档：[[03_时序预测_技术概括介绍|时序预测 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 定义

将相邻 $P$ 个时间步聚合为一个 Patch Token 的序列切分方式，把长度 $L$ 的序列压缩为 $L/P$ 个建模单元。

## 注释

PatchTST 将 Patch 分块确立为现代标准范式。机制上，每个 Patch 内部保留局部连续语义（趋势片段与周期相位），跨 Patch 再由 Transformer 建模长程依赖；序列长度被压缩 $P$ 倍，注意力复杂度下降 $P^2$ 倍，长程预测的计算瓶颈因此显著缓解。它重要在于几乎全部现代 TSFM 都以 Patch 作为基本建模单元，TimesFM 的 Decoder-only Patch、Chronos-Bolt 的 Patch 编码、Moirai 2.0 的单 Patch 设计均属此列。常见误区是 Patch 越大越好：过大损失局部细节与预测分辨率，过小则退化为点级注意力且计算昂贵，$P$ 需与预测窗口、数据周期匹配。

$$\{\mathbf{p}_1, \dots, \mathbf{p}_{L/P}\},\quad \mathbf{p}_i = \mathbf{X}_{(i-1)P+1:iP}$$

## 文档出处

- [[03_时序预测_技术概括介绍#3.4 第四代：Transformer 时代（从点级注意力到 Patch 与变量级反转）]]：子序列分块的两大收益——保留局部语义与压缩注意力复杂度。
- [[04_时序预测_前沿论文与技术#2. 13 篇里程碑论文与基础模型多维对比总表]]：各模型骨干架构列普遍以 Patch 为基本单元。

## 相关节点

- [[TimesFM]]：Decoder-only Patch 预测范式的代表，Patch 是其架构核心。
- [[Transformer 时序模型]]：PatchTST 在第四代路线中提出并标准化该做法。
- [[Moirai]]：多尺度 Patch 投影与 2.0 的单 Patch 设计体现 Patch 粒度的演化。

## 相关术语

- [[连续 Patch 掩码]]：以 Patch 为掩码单位实现单次非自回归解码。
- [[倒置注意力]]：常与 Patch 化组合，形成“时间分块 + 变量注意力”结构。
