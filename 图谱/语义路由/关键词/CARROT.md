---
aliases:
  - "CARROT（2025）"
type: "论文"
category: "语义路由"
year: 2025
venue: "arXiv preprint"
docs:
  - "[[02_语义路由_前沿论文与技术]]"
tags:
  - 图谱节点
  - 语义路由
---

# CARROT

> **论文** · 语义路由 ｜ 所属文档：[[02_语义路由_前沿论文与技术|语义路由 · 前沿论文]]

## 注释

给出路由问题的极小极大下界，并证明「同时预测成本与准确率、再按加权风险取最小」的 plug-in 路由器已达最优速率；配套 SPROUT 数据集。

## 文档中的定位

- **机构 / 主要作者**：密歇根大学 / IBM Research / 滑铁卢大学（Seamus Somerstep, Subha Maity 等）
- **发表会议与年份**：arXiv 2025（v2 2025-05）
- **核心技术范式**：成本 + 准确率双预测的 plug-in 路由器（统计最优）
- **新模型零样本接入**：中（模型池或价格变动需重估 $\hat{\Phi}$）
- **推理预算/多模态支持**：显式建模输出 token 成本，但非预算曲线
- **代表性实验结论**：GPT-4o 30% 成本下各基准持平或更优；RouterBench 上预测式路由相对随机分配几乎无增益
- **原始链接**：arXiv:2502.03261 · Hugging Face（CARROT-LLM-Routing）

## 文档摘录

- **英文原标题**：*CARROT: A Cost Aware Rate Optimal Router*
- **核心架构与创新**：先做极小极大分析，给出任何路由器超额风险的下界；再证明 plug-in 路由器可达该下界——① 学 $\hat{\Phi}(X)\approx\mathbb{E}[Y\mid X]$（每条 query 上「成本、准确率」的 $M\times K$ 矩阵）；② 给定权重 $\mu$，取 $\hat{g}_\mu(X)=\arg\min_m\sum_k\mu_k[\hat{\Phi}(X)]_{m,k}$。估计的是 $\Phi$ 而非路由器本身，换成本偏好不用重训。
- **关键结论与局限**：配套 SPROUT（14 个模型 × 约 4.5 万 prompt × 6 个基准，记录真实输入/输出 token 数）；GPT-4o 30% 成本下各基准持平或更优。局限是采集每模型每查询的实际 token 成本很贵，最优性依赖平滑与 margin 假设。

## 原文与代码

- [arXiv:2502.03261](https://arxiv.org/abs/2502.03261)
- [Hugging Face: CARROT-LLM-Routing](https://huggingface.co/CARROT-LLM-Routing)

## 相关术语

- [[预测式路由]]：CARROT 是预测式路线里第一个给出统计效率保证的工作。
- [[路由最优性]]：极小极大下界即「任何路由器都逃不掉的最优性极限」。

## 本地论文 PDF

- [[论文PDF/语义路由/2025_CARROT__arXiv-2502.03261.pdf|2025 · CARROT]]
