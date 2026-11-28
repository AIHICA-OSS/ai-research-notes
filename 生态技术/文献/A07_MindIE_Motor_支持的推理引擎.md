---
title: MindIE Motor 支持的推理引擎
category: 生态技术
kind: 官方文档
dir: MindIE
source_type: 官方文档
year: 2026
date: 2026-11
url: https://mindie-motor.readthedocs.io/zh-cn/latest/user_guide/supported_inference_engines/
local: 
tags:
  - 生态技术
summary: MindIE Motor 已支持 vLLM 与 SGLang 两个引擎，通过 engine_type 配置；控制面与数据面解耦。
---

# MindIE Motor 支持的推理引擎

> MindIE Motor 已支持 vLLM 与 SGLang 两个引擎，通过 engine_type 配置；控制面与数据面解耦。

- 类型：官方文档 ｜ 方向：MindIE ｜ 来源：官方文档
- 日期：2026-11
- 链接：https://mindie-motor.readthedocs.io/zh-cn/latest/user_guide/supported_inference_engines/
- 本地文件：（无）

## 要点

vLLM 以 PagedAttention + continuous batching 为特点；SGLang 的 RadixAttention 适合多轮/前缀复用场景。

返回：[[00_生态技术库总览]]
