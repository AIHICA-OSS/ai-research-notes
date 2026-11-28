---
title: vLLM-Ascend v0.13.0 Release Notes
category: 生态技术
kind: 官方文档
dir: vLLM-Ascend
source_type: 官方文档
year: 2026
date: 2026-02-06
url: https://docs.vllm.ai/projects/ascend/zh-cn/v0.13.0/_sources/user_guide/release_notes.md
local: 
tags:
  - 生态技术
summary: v0.13.0 最终版说明：CANN 8.5.0 / torch-npu 2.8.0 / triton-ascend 3.2.0 / vLLM 0.13.0，新增 PCP/DCP、Full Graph、MTP、Eagle、PD 分离默认 ADXL、W8A16。
---

# vLLM-Ascend v0.13.0 Release Notes

> v0.13.0 最终版说明：CANN 8.5.0 / torch-npu 2.8.0 / triton-ascend 3.2.0 / vLLM 0.13.0，新增 PCP/DCP、Full Graph、MTP、Eagle、PD 分离默认 ADXL、W8A16。

- 类型：官方文档 ｜ 方向：vLLM-Ascend ｜ 来源：官方文档
- 日期：2026-02-06
- 链接：https://docs.vllm.ai/projects/ascend/zh-cn/v0.13.0/_sources/user_guide/release_notes.md
- 本地文件：（无）

## 要点

已知问题（选型风险）：Qwen3-32B 在 128K 输入下性能差；Qwen3-235B/480B 在 PD 分离 + EP=32 下不及预期；DeepSeek 3.1 PD 分离 decode 节点 TP=1 不工作。弃用 Ascend Scheduler 与 Torchair。

返回：[[00_生态技术库总览]]
