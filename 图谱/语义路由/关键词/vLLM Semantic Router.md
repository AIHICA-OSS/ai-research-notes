---
aliases:
  - "vLLM Semantic Router（2025–2026）"
  - "vLLM SR"
type: "工具"
category: "语义路由"
year: 2026
venue: "NeurIPS 2025 Workshop & 2026"
docs:
  - "[[01_语义路由_技术概括介绍]]"
  - "[[02_语义路由_前沿论文与技术]]"
tags:
  - 图谱节点
  - 语义路由
---

# vLLM Semantic Router

> **工具** · 语义路由 ｜ 所属文档：[[01_语义路由_技术概括介绍|语义路由 · 技术概览]] · [[02_语义路由_前沿论文与技术|语义路由 · 前沿论文]]

## 注释

vLLM 生态的系统级信号路由：并行提取 13 类异构信号，用强类型布尔 DSL 编排决策树，再以 HaluGate 幻觉检测与推理开关执行选模，已演进为 MoM 三层架构。


## 文档中的定位

- **机构 / 主要作者**：vLLM 团队 / Red Hat（Chen Wang 等）
- **发表会议与年份**：NeurIPS 2025 Workshop & 2026
- **核心技术范式**：推理开关 + 13 信号神经-符号 MoM + HaluGate
- **新模型零样本接入**：强（声明式策略配置）
- **推理预算/多模态支持**：推理模式 + 多模态
- **代表性实验结论**：MMLU-Pro +10.2 pp、延迟 -47.1%、Token -48.5%
- **原始链接**：arXiv:2510.08731 · arXiv:2603.04444
- **类型**：开源系统级路由（Apache 2.0）
- **核心技术机制与定位（截至 2026 年 11 月）**：vLLM 官方生态项目（2026 年发布 v0.4.0），Rust/Candle + Envoy ExtProc 架构，融合 13 类信号、布尔 DSL、13 种路由算法、HaluGate 幻觉检测与推理开关
- **官方链接**：GitHub · 官网 · vLLM 博客

## 文档摘录

- **英文原标题**：*When to Reason: Semantic Router for vLLM*（NeurIPS 2025 Workshop）与 *vLLM Semantic Router: Signal Driven Decision Routing for Mixture-of-Modality Models*（2026 系统报告）
- **核心架构与创新**：2025 年聚焦判断查询“何时需要开启链式推理”，拦截简单请求的过度思考；2026 年演进为面向混合模态（MoM）的 **Signal-Decision-Plugin 三层架构**，融合 13 类亚毫秒启发式与神经信号、强类型布尔 DSL 编排、13 种选模算法、三阶段幻觉检测管线 **HaluGate** 及情景记忆系统。
- **关键结论**：在 MMLU-Pro 上相对直接 vLLM 推理实现 **+10.2 个百分点** 准确率提升，同时降低 **47.1%** 响应延迟与 **48.5%** Token 消耗（[arXiv:2510.08731](https://arxiv.org/abs/2510.08731) · [arXiv:2603.…

## 原文与代码

- [arXiv:2510.08731](https://arxiv.org/abs/2510.08731)
- [arXiv:2603.04444](https://arxiv.org/abs/2603.04444)
- [GitHub](https://github.com/vllm-project/semantic-router)
- [官网](https://vllm-sr.ai/)
- [vLLM 博客](https://vllm.ai/blog/2025-09-11-semantic-router)

## 相关术语

- [[布尔 DSL 路由]]：13 类信号经强类型布尔 DSL 编排为可审计决策树。
- [[幻觉拦截]]：三阶段幻觉检测管线 HaluGate 即后置拦截实现。
- [[PII 脱敏]]：网关侧安全信号与脱敏回退策略的组成部分。

## 本地论文 PDF

- [[论文PDF/语义路由/2025_When to Reason__arXiv-2510.08731.pdf|2025 · When to Reason]]
- [[论文PDF/语义路由/2026_vLLM Semantic Router__arXiv-2603.04444.pdf|2026 · vLLM Semantic Router]]
