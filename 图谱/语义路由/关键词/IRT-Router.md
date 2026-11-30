---
aliases:
  - "IRT-Router（ACL 2025）"
type: "论文"
category: "语义路由"
year: 2025
venue: "ACL 2025"
docs:
  - "[[02_语义路由_前沿论文与技术]]"
tags:
  - 图谱节点
  - 语义路由
---

# IRT-Router

> **论文** · 语义路由 ｜ 所属文档：[[02_语义路由_前沿论文与技术|语义路由 · 前沿论文]]

## 注释

把心理测量学的项目反应理论引入路由：LLM 的隐能力与查询的难度、区分度显式建模，答对概率可解释，新查询用语义近邻预热。

## 文档中的定位

- **机构 / 主要作者**：中科大 / 新加坡国立 / 网易伏羲（Wei Song, Zhenya Huang 等）
- **发表会议与年份**：ACL 2025（Long Papers, pp.15629–15644）
- **核心技术范式**：项目反应理论（IRT）隐能力 × 查询难度/区分度
- **新模型零样本接入**：弱（引入未见 LLM 时路由 ACC 仅 0.67）
- **推理预算/多模态支持**：否（成本按输出定价近似为常数）
- **代表性实验结论**：20 个 LLM × 12 个数据集上优于多数基线，冷启动与可解释性突出
- **原始链接**：ACL Anthology · arXiv:2506.01048 · GitHub

## 文档摘录

- **英文原标题**：*IRT-Router: Effective and Interpretable Multi-LLM Routing via Item Response Theory*
- **核心架构与创新**：LLM 视为「考生」、查询视为「题目」，考生有隐能力 $\boldsymbol{\theta}$，题目有难度 $b$ 与区分度 $\mathbf{a}$；MIRT-Router 用 logistic 函数预测答对概率 $\hat{\mathcal{P}}(q,M_j)=\sigma(\mathbf{a}_q^\top\boldsymbol{\theta}_{M_j}-b_q)$，NIRT-Router 再引入能力相关性向量（UMAP + HDBSCAN 聚类后由 LLM 标注能力维度，测试查询取 5-NN 近似）。决策按质量-成本加权 $S=\alpha\hat{\mathcal{P}}-\beta\mathcal{C}$，冷启动用语义最相近的历史查询预热参数。
- **关键结论与局限**：20 个 LLM × 12 个数据集上效果与可解释性优于多数基线；单调性假设对「专长型」小模型不成立，未见 LLM 泛化仅 0.67，成本不看实际 token 数。

## 原文与代码

- [ACL 2025](https://aclanthology.org/2025.acl-long.761/)
- [arXiv:2506.01048](https://arxiv.org/abs/2506.01048)
- [GitHub](https://github.com/Mercidaiha/IRT-Router)

## 相关术语

- [[预测式路由]]：IRT-Router 属于用轻量模型预测各 LLM 作答质量的预测式路线。
- [[路由最优性]]：其「质量-成本加权取最大」的决策规则是路由最优性讨论的经典形式。

## 本地论文 PDF

- [[论文PDF/语义路由/2025_IRT-Router__ACL-2025.pdf|2025 · IRT-Router]]
