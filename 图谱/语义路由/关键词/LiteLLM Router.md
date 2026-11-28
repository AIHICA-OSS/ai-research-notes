---
aliases:
  - "LiteLLM Router / Auto Router"
type: "工具"
category: "语义路由"
docs:
  - "[[01_语义路由_技术概括介绍]]"
tags:
  - 图谱节点
  - 语义路由
---

# LiteLLM Router

> **工具** · 语义路由 ｜ 所属文档：[[01_语义路由_技术概括介绍|语义路由 · 技术概览]]

## 注释

统一 LLM 网关与 SDK，提供负载均衡、重试与冷却；Auto Router v2 已演进为融合语义关键词、启发式、LLM 与自定义分类器的混合路由，是轻量工程落地的代表。


## 文档中的定位

- **类型**：开源代理与 SDK
- **核心技术机制与定位（截至 2026 年 11 月）**：统一 LLM 网关，提供负载均衡、重试与冷却；Auto Router v2 已演进为融合语义关键词、启发式、LLM 与自定义分类器的混合路由
- **官方链接**：Routing 文档 · Auto Router

## 原文与代码

- [Routing 文档](https://docs.litellm.ai/docs/routing)
- [Auto Router](https://docs.litellm.ai/docs/proxy/auto_routing)

## 相关条目

- [[Envoy AI Gateway]]：基础设施层网关，与 LiteLLM 的应用侧代理互补
- [[OpenRouter Auto Router]]：同为网关内建自动选模的代表
- [[vLLM Semantic Router]]：系统级信号路由的同层对照

## 相关术语

- [[语义路由]]：LiteLLM 的 Auto Router 属于语义路由的工程落地
- [[模型互补性]]：统一网关聚合多供应商模型的前提
