---
aliases:
  - "OrcaRouter（2026）"
type: "论文"
category: "语义路由"
year: 2026
venue: "arXiv preprint"
docs:
  - "[[02_语义路由_前沿论文与技术]]"
tags:
  - 图谱节点
  - 语义路由
---

# OrcaRouter

> **论文** · 语义路由 ｜ 所属文档：[[02_语义路由_前沿论文与技术|语义路由 · 前沿论文]]

## 注释

把路由建成 LinUCB 上下文 Bandit：全信息奖励矩阵离线预热，上线后只更新被选中的臂；RouterArena 第 2，把在线自适应做成可运维开关。

## 文档中的定位

- **机构 / 主要作者**：Continuum AI（Zhenghua Bao, Yi Shi 等）
- **发表会议与年份**：arXiv 2026（技术报告，6 页）
- **核心技术范式**：LinUCB 上下文 Bandit + 全信息离线预热 + 部分信息在线更新
- **新模型零样本接入**：强（模型池可配置，新臂只需补预热奖励）
- **推理预算/多模态支持**：否（奖励里含成本与延迟项）
- **代表性实验结论**：RouterArena 第 2：S=72.08、75.54% 准确率 @ $1.00/千次；释义鲁棒性 22.62 偏弱
- **原始链接**：arXiv:2605.30736 · 产品站 orcarouter.ai

## 文档摘录

- **英文原标题**：*OrcaRouter: A Production-Oriented LLM Router with Hybrid Offline-Online Learning*
- **核心架构与创新**：上下文是 40 维手工词法特征 + 384 维 MiniLM 句向量（424 维），每个臂一个 ridge 回归，LinUCB 打分 $s_a(x)=x^\top\hat{\theta}_a+\alpha\sqrt{x^\top A_a^{-1}x}$；离线用全信息奖励矩阵闭式解 $\hat{\theta}_a=(X^\top X+\lambda I)^{-1}X^\top\mathbf{r}_a$ 预热，在线只更新被选臂（可选冻结或持续更新）。奖励 = 质量 − 成本 − 延迟 − 运维惩罚。
- **关键结论与局限**：提交 RouterArena 时（2026-05-20）列第 2，S=72.08、75.54% @ $1.00/千次；同池最强单模型 70.31、全信息拟合 74.05、oracle 80.72。鲁棒性是短板（pick-flip 16.7%，加 0.02 边际平手规则降到 2.4%、代价 −0.86 分）。

## 原文与代码

- [arXiv:2605.30736](https://arxiv.org/abs/2605.30736)
- [OrcaRouter 产品站](https://www.orcarouter.ai/)

## 相关术语

- [[路由鲁棒性]]：其 22.62 的鲁棒性分数与 pick-flip 分析是「路由稳定性」的直接度量案例。
- [[路由最优性]]：在线 Bandit 的遗憾界与「同成本下最优」的评估口径在这里汇合。

## 本地论文 PDF

- [[论文PDF/语义路由/2026_OrcaRouter__arXiv-2605.30736.pdf|2026 · OrcaRouter]]
