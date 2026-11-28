---
title: MemCache issue #382：外部前缀缓存导致 TPOT 劣化
category: 生态技术
kind: 问题报告
dir: Ascend 推理
source_type: AtomGit
year: 2026
date: 2026
url: https://atomgit.com/Ascend/memcache/issues/382
local: 
tags:
  - 生态技术
summary: DeepSeek-V4-Flash w8a8 单机 A2 + vllm_ascend 0.23.0，触发外部前缀缓存后 TTFT/TPOT 劣化到不可用。
---

# MemCache issue #382：外部前缀缓存导致 TPOT 劣化

> DeepSeek-V4-Flash w8a8 单机 A2 + vllm_ascend 0.23.0，触发外部前缀缓存后 TTFT/TPOT 劣化到不可用。

- 类型：问题报告 ｜ 方向：Ascend 推理 ｜ 来源：AtomGit
- 日期：2026
- 链接：https://atomgit.com/Ascend/memcache/issues/382
- 本地文件：（无）

## 要点

实测 TPOT 从 14.8–27.6ms 劣化到约 200–224ms。对「路由层做 KV Cache 亲和」是直接警告：前缀缓存/外部 KV 池在昇腾上不是白拿的。

返回：[[00_生态技术库总览]]
