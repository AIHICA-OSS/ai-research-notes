---
title: MindIE-Motor PD 分离
category: 生态技术
kind: 官方文档
dir: MindIE
source_type: 官方文档
year: 2026
date: 2026-10
url: https://mindie-motor.readthedocs.io/zh-cn/stable/user_guide/features/pd_disaggregation/
local: 
tags:
  - 生态技术
summary: PD 分离把 Prefill 与 Decode 部署到不同实例：P 计算密集、D 访存密集，按阶段配卡提升吞吐。
---

# MindIE-Motor PD 分离

> PD 分离把 Prefill 与 Decode 部署到不同实例：P 计算密集、D 访存密集，按阶段配卡提升吞吐。

- 类型：官方文档 ｜ 方向：MindIE ｜ 来源：官方文档
- 日期：2026-10
- 链接：https://mindie-motor.readthedocs.io/zh-cn/stable/user_guide/features/pd_disaggregation/
- 本地文件：（无）

## 要点

控制面（Controller/Coordinator）与数据面解耦；支持 K8s/Docker/Slurm；硬件 Atlas 800I A2/A3、Ascend 950PR/950DT；KV 传输由引擎侧 Connector 完成（RDMA）。

返回：[[00_生态技术库总览]]
