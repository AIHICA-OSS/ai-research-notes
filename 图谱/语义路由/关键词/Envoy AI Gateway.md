---
type: "工具"
category: "语义路由"
docs:
  - "[[01_语义路由_技术概括介绍]]"
  - "[[02_语义路由_前沿论文与技术]]"
tags:
  - 图谱节点
  - 语义路由
---

# Envoy AI Gateway

> **工具** · 语义路由 ｜ 所属文档：[[01_语义路由_技术概括介绍|语义路由 · 技术概览]] · [[02_语义路由_前沿论文与技术|语义路由 · 前沿论文]]

## 注释

基于 Envoy 的云原生 AI 网关，把 LLM 路由下沉到 K8s 基础设施层，提供 OpenTelemetry 可观测性并原生集成 vLLM Semantic Router，使路由策略成为可复用的基础设施能力。


## 文档中的定位

- **类型**：开源云原生 AI 网关
- **核心技术机制与定位（截至 2026 年 11 月）**：基于 Envoy（2026 年进入 1.0 阶段）将 LLM 路由下沉至 K8s 基础设施层，支持 OpenTelemetry 可观测性并原生集成 vLLM Semantic Router
- **官方链接**：vLLM 集成文档 · 教程

## 原文与代码

- [vLLM 集成文档](https://docs.vllm.ai/projects/production-stack/en/latest/use_cases/semantic-router-integration.html)
- [教程](https://github.com/vllm-project/production-stack/blob/main/tutorials/24-semantic-router-integration.md)

## 相关条目

- [[vLLM Semantic Router]]：原生集成它，把语义路由下沉到 K8s 网关层
- [[信号驱动系统级路由]]：Envoy 是该路线在云原生网关层的承载
- [[LiteLLM Router]]：同属 LLM 网关/代理层的路由工具，侧重应用侧 SDK

## 相关术语

- [[语义路由]]：Envoy 把语义路由实现为可复用的基础设施能力
