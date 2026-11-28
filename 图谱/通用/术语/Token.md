---
aliases:
  - "词元"
  - "Token"
type: 术语
category: 通用
docs:
  - "[[01_语义路由_技术概括介绍]]"
  - "[[02_语义路由_前沿论文与技术]]"
  - "[[03_时序预测_技术概括介绍]]"
  - "[[04_时序预测_前沿论文与技术]]"
  - "[[06_异常检测_前沿论文与技术]]"
related:
  - "[[R2-Router]]"
  - "[[FrugalGPT]]"
  - "[[vLLM Semantic Router]]"
tags:
  - 图谱节点
  - 术语
  - 通用
---

# Token

> **术语** · 通用 ｜ 相关文档：[[01_语义路由_技术概括介绍|语义路由 · 技术概览]] · [[04_时序预测_前沿论文与技术|时序预测 · 前沿论文]]

## 定义

Token 是语言模型处理文本的最小离散单元（词元），也是计费、上下文长度与推理成本的基本计量单位。

## 注释

文档中 Token 在三条主线都出现：语义路由里 R2-Router 把“Token 预算”作为与模型并列的第二决策维度，vLLM Semantic Router 报告降低 48.5% Token 消耗，FrugalGPT 的级联升级则会因丢弃前序 Token 产生额外成本；时序预测里 PatchTST 把连续多个时间步聚合为 Patch Token，Timer-XL 把 Next-Token Prediction 推广到多变量时空序列；异常检测里 VisualAD 引入可学习的“正常/异常 Token”。Token 数量同时决定上下文窗口能否容纳多轮历史与检索片段，因此长上下文模型会围绕 Token 效率做专门优化。常见误区是把 Token 只当作文本单位——在时序与视觉模型中它已被泛化为任意可学习的基本建模单元。

## 文档出处

- [[01_语义路由_技术概括介绍#2.2 路线二：预测式路由（Predictive Routing）]]：R2-Router 联合优化（模型, Token 预算）二元组。
- [[02_语义路由_前沿论文与技术#3.2 推理感知、强化学习、去中心化与系统级前沿（2025–2026）]]：vLLM Semantic Router 降低 48.5% Token 消耗。
- [[03_时序预测_技术概括介绍#3.4 第四代：Transformer 时代（从点级注意力到 Patch 与变量级反转）]]：PatchTST 将连续时间步聚合为 Patch Token。
- [[04_时序预测_前沿论文与技术#3.5 清华 THUML 体系：Timer-XL、Sundial 与 TimeXer]]：Timer-XL 把 Next-Token Prediction 从一维推广至多变量时空序列。

## 相关节点

- [[R2-Router]]：把 Token 预算纳入路由决策空间。
- [[FrugalGPT]]：级联升级会造成前序 Token 的额外成本浪费。
- [[vLLM Semantic Router]]：以多信号路由降低 Token 消耗与响应延迟。

## 相关术语

- [[Transformer]]：以 Token 序列为输入的骨干架构。
- [[Embedding（向量嵌入）]]：Token 经嵌入层转换为稠密向量。
- [[LLM（大语言模型）]]：Token 计费的主要对象。
