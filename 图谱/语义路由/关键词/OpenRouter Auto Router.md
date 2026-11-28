---
aliases:
  - "OpenRouter Auto"
type: "工具"
category: "语义路由"
docs:
  - "[[01_语义路由_技术概括介绍]]"
  - "[[02_语义路由_前沿论文与技术]]"
tags:
  - 图谱节点
  - 语义路由
---

# OpenRouter Auto Router

> **工具** · 语义路由 ｜ 所属文档：[[01_语义路由_技术概括介绍|语义路由 · 技术概览]] · [[02_语义路由_前沿论文与技术|语义路由 · 前沿论文]]

## 注释

OpenRouter 网关内建的自动选模路由，通过 openrouter/auto 同时决定模型与推理强度，2026 年升级为基于市场流量信号驱动的新版 Auto Router。


## 文档中的定位

- **类型**：商业网关内建路由
- **核心技术机制与定位（截至 2026 年 11 月）**：通过 openrouter/auto 自动选择模型与推理强度（reasoning effort），2026 年升级为基于市场流量信号驱动的新版 Auto Router
- **官方链接**：文档 · 2026 公告

## 原文与代码

- [文档](https://openrouter.ai/docs/guides/routing/routers/auto-router)
- [2026 公告](https://openrouter.ai/blog/announcements/introducing-the-new-auto-router/)

## 相关条目

- [[LiteLLM Router]]：同属网关内建自动选模
- [[Envoy AI Gateway]]：基础设施层网关的对照
- [[Not Diamond]]：商业路由 API 的同类

## 相关术语

- [[语义路由]]：Auto Router 是语义路由的商业网关实现
- [[Token 预算曲线]]：2026 版把推理强度纳入选模，与预算曲线同源
