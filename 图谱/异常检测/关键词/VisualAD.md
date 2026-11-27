---
aliases:
  - "VisualAD（CVPR 2026）与 CLIP 适配演进（AdaCLIP / AA-CLIP）"
type: "论文"
category: "异常检测"
year: 2026
venue: "CVPR 2026"
docs:
  - "[[05_异常检测_技术概括介绍]]"
  - "[[06_异常检测_前沿论文与技术]]"
tags:
  - 图谱节点
  - 异常检测
---

# VisualAD

> **论文** · 异常检测 ｜ 所属文档：[[05_异常检测_技术概括介绍|异常检测 · 技术概览]] · [[06_异常检测_前沿论文与技术|异常检测 · 前沿论文]]

## 注释

CVPR 2026 的纯视觉无语言分支零样本框架：在冻结 ViT 中引入可学习正常/异常 Token，配合空间感知交叉注意力与自对齐函数校准特征，跨 13 个工业与医疗基准取得 SOTA。


## 文档中的定位

- **所属模态**：视觉（去语言）
- **机构 / 主要作者**：Yanning Hou, Peiyuan Li, Ke Xu 等
- **发表会议与年份**：CVPR 2026
- **学习设定**：零样本（ZSAD）
- **核心技术创新**：纯视觉无语言分支：冻结 ViT + 可学习正常/异常 Token + SCA/SAF
- **代表性基准表现**：跨工业与医疗 13 个零样本基准 SOTA，兼容 CLIP 与 DINOv2
- **原始链接**：CVPR 2026 · arXiv:2603.07952

## 文档摘录

- **英文原标题**：*VisualAD: Language-Free Zero-Shot Anomaly Detection via Vision Transformer*
- **核心创新**：在 [AdaCLIP (ECCV 2024)](https://arxiv.org/abs/2407.15795)（静态+动态混合提示）与 [AA-CLIP (CVPR 2025)](https://arxiv.org/abs/2503.06661)（两阶段残差适配器）将 CLIP 零样本检测推向成熟后，VisualAD 在 CVPR 2026 反思语言分支带来的跨模态对齐不稳定与参数冗余，提出**纯视觉、无语言分支的零样本框架**：在冻结 ViT 中引入可学习的“正常/异常”Token，配合空间感知交叉注意力（SCA）与轻量自对齐函数（SAF）校准空间特征。
- **关键结论**：在跨越工业与医疗的 **13 个零样本异常检测基准**上取得 SOTA，且无缝适配 CLIP 图像编码器与 DINOv2（[arXiv:2603.07952](https://arxiv.org/abs/2603.07952)）。
---

## 原文与代码

- [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Hou_VisualAD_Language-Free_Zero-Shot_Anomaly_Detection_via_Vision_Transformer_CVPR_2026_paper.html)
- [arXiv:2603.07952](https://arxiv.org/abs/2603.07952)
- [AdaCLIP (ECCV 2024)](https://arxiv.org/abs/2407.15795)
- [AA-CLIP (CVPR 2025)](https://arxiv.org/abs/2503.06661)

## 相关术语

- [[零样本异常检测]]：去语言零样本框架所属的检测设定。
- [[视觉-语言对齐]]：论文反思并去除的跨模态对齐分支。
- [[多类统一异常检测]]：兼容工业与医疗多类别的统一化趋势。

## 本地论文 PDF

- [[论文PDF/异常检测/2024_AdaCLIP__arXiv-2407.15795.pdf|2024 · AdaCLIP]]
- [[论文PDF/异常检测/2025_AA-CLIP__arXiv-2503.06661.pdf|2025 · AA-CLIP]]
- [[论文PDF/异常检测/2026_VisualAD__arXiv-2603.07952.pdf|2026 · VisualAD]]
