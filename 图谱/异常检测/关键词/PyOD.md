---
aliases:
  - "PyOD 2"
  - "Python Outlier Detection"
type: 工具
category: 异常检测
year: 2019
venue: "JMLR 2019"
docs:
  - "[[05_异常检测_技术概括介绍]]"
related:
  - "[[表格与通用异常检测]]"
  - "[[Isolation Forest]]"
  - "[[异常分数]]"
tags:
  - 图谱节点
  - 异常检测
---

# PyOD

> **工具** · 异常检测 ｜ 所属文档：[[05_异常检测_技术概括介绍|异常检测 · 技术概览]]

## 注释

Python 异常检测工具箱：把数十种表格/通用异常检测算法统一到同一 API，覆盖从经典孤立森林、LOF 到深度方法的实现。PyOD 2 进一步统一 45 种算法，引入 LLM 自动模型选择，并扩展到多模态 Agent 框架 AD-AGENT，是文档里工程落地生态的代表。

## 文档中的定位

- **所属模态**：表格 / 通用数据
- **机构 / 主要作者**：Yue Zhao、Zain Nasrullah、Zheng Li
- **发表会议与年份**：JMLR 2019；PyOD 2 于 2024 年发布
- **核心机制**：统一算法 API + 自动模型选择
- **生态扩展**：PyOD 2（45 种算法、LLM 选型）与 AD-AGENT（多模态 Agent）
- **原始链接**：JMLR 2019 · GitHub · arXiv:2412.12154

## 文档摘录

开源工具生态：PyOD (JMLR 2019)（GitHub）已演进至 PyOD 2 (2024)（统一 45 种算法与 LLM 自动模型选择）及多模态 Agent 框架 AD-AGENT。

## 原文与代码

- [PyOD (JMLR 2019)](https://www.jmlr.org/papers/volume20/19-011/19-011.pdf)
- [GitHub](https://github.com/yzhao062/pyod)
- [PyOD 2 (arXiv:2412.12154)](https://arxiv.org/abs/2412.12154)

## 相关术语

- [[表格与通用异常检测]]：PyOD 覆盖的主要模态与路线。
- [[Isolation Forest]]：PyOD 内置的经典基线之一。
- [[异常分数]]：PyOD 各算法的统一输出形式。

## 本地论文 PDF

- [[论文PDF/异常检测/2019_PyOD A Python Toolbox__JMLR-2019.pdf|2019 · PyOD]]
- [[论文PDF/异常检测/2022_Hyperparameter Sensitivity in Deep Outlier Detection_ Analysis and a Scalable__arXiv-2206.07647.pdf|2022 · Hyperparameter Sensitivity]]
- [[论文PDF/异常检测/2024_PyOD 2__arXiv-2412.12154.pdf|2024 · PyOD 2]]
- [[论文PDF/异常检测/2025_AD-AGENT__arXiv-2505.12594.pdf|2025 · AD-AGENT]]
