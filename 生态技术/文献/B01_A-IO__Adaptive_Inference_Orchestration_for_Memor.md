---
title: A-IO: Adaptive Inference Orchestration for Memory-Bound NPUs
category: 生态技术
kind: 论文
dir: Ascend 推理
source_type: arXiv
year: 2026
date: 2026-04
url: https://arxiv.org/abs/2604.09752
local: 生态技术/附件/B01_A-IO__Adaptive_Inference_Orchestration_for_Memor.pdf
tags:
  - 生态技术
summary: 专为 Ascend 910B 设计的请求级自适应路由：1B probe 做意图感知，按类别/熵/上下文长度路由到 1B 或 7B。
---

# A-IO: Adaptive Inference Orchestration for Memory-Bound NPUs

> 专为 Ascend 910B 设计的请求级自适应路由：1B probe 做意图感知，按类别/熵/上下文长度路由到 1B 或 7B。

- 类型：论文 ｜ 方向：Ascend 推理 ｜ 来源：arXiv
- 日期：2026-04
- 链接：https://arxiv.org/abs/2604.09752
- 本地文件：[[生态技术/附件/B01_A-IO__Adaptive_Inference_Orchestration_for_Memor.pdf|PDF]]

## 要点

数据：2K 上下文 1B 21.58 TPS vs 7B 17.18 TPS；路由 512-token 任务使 HBM 传输 7.1→1.0 TB；每请求开销约 15ms（1B prefill 11.8ms）；混合负载 70.85%/19.80 TPS。作者声明该方向无同行评审的 Ascend 路由 SOTA。

返回：[[00_生态技术库总览]]
