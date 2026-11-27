# 异常检测（AD）论文价值分级 · 技术穿刺用

> **范围**：`.dsh-work/analysis/ad-papers.json` 全部 43 篇（视觉/工业 18、时序 10、表格/通用 11、图 2、日志与 AIOps 2）。
> **数据源**：论文结构化数据（标题/年份/会议/摘要/OpenAlex 引用数）+ 研究笔记 `05_异常检测_技术概括介绍.md`、`06_异常检测_前沿论文与技术.md` 的重点论文名单与对比表。
> **引用数口径**：OpenAlex 快照（2026-11），`未获取` 表示 OpenAlex 无匹配（MVTec AD 原论文、TU Delft 技术报告），按其他维度评分、不因此降级。
> **分级结果**：5★ 5 篇 / 4★ 19 篇 / 3★ 18 篇 / 2★ 1 篇 / 1★ 0 篇。本清单是笔记已筛过的高相关论文集合，故最低为「背景」级，无低优先级项。

---

## 一、Top 5 必读（5★，技术穿刺首选）

| # | 论文（年份） | 引用 | 一句话理由 |
| :-: | :--- | :-: | :--- |
| 1 | **PatchCore**：Towards Total Recall in Industrial Anomaly Detection（2021，CVPR 2022） | 2636 | 局部中层 patch + 贪心 Coreset 记忆库 + 最大近邻打分，工业视觉单类检测的**精度与工程双料范式**（MVTec AD 99.6% AUROC），后续几乎所有工业基线都绕不开它。 |
| 2 | **Anomaly Transformer**：Time Series Anomaly Detection with Association Discrepancy（2021，ICLR 2022） | 1526 | 用「先验关联 vs 序列关联的 KL 差异」做可解释异常判据 + minimax 训练，是**时序 AD 表征学习最有影响力的单一范式**，也是后续频域/多尺度工作的对照基准。 |
| 3 | **AnomalyCLIP**：Object-agnostic Prompt Learning for Zero-shot Anomaly Detection（2023，ICLR 2024） | 682 | 对象无关可学习文本提示 + 对角占优注意力（DPAM），把零样本 AD 从 WinCLIP 的**手工提示**推进到**可训练、跨域可迁移**，ZSAD 主线的枢纽节点。 |
| 4 | **Dinomaly**：The Less Is More Philosophy in Multi-Class Unsupervised Anomaly Detection（2024，CVPR 2025） | 314 | DINOv2 + Noisy Bottleneck + Linear Attention + 宽松重构，**单模型统一多类 UAD 首次追平专用单类模型**（MVTec 99.6%/98.2%），「简洁归纳偏置胜过复杂模块」的代表作。 |
| 5 | **VisualAD**：Language-Free Zero-Shot Anomaly Detection via Vision Transformer（2026，CVPR 2026） | 26 | 去掉文本分支的**纯视觉 ZSAD 新范式**（冻结 ViT + 可学习正常/异常 token + SCA/SAF），13 个跨工业/医疗基准 SOTA，是 2026 年最值得押注的前沿方向。 |

**推荐穿刺顺序**：PatchCore → Dinomaly（视觉重构/记忆库主线）→ AnomalyCLIP → VisualAD（零样本视觉主线）→ Anomaly Transformer（时序主线）。先建立「正常性如何被表征」的骨架，再看 2026 年「去语言/去冗余」的收敛。

---

## 二、低引用高潜力名单（2025–2026，引用 ≤ 30）

> 判定原则：引用低是发表新（2025–2026）所致，不构成降级理由；看**是否提出新范式/新基准/基础模型**、是否被笔记主线直接引用。

| 论文（年份） | 引用 | 星级 | 为何值得提前关注 |
| :--- | :-: | :-: | :--- |
| **VisualAD**（CVPR 2026） | 26 | 5★ | 首个系统论证「ZSAD 不需要文本分支」并给出通用纯视觉框架，若后续被复现，将成为 CLIP 适配线的替代范式。 |
| **Adapting PFNs for TAD**（2026，ICLR 2027 在投） | 0 | 4★ | 把参考集**污染率**（笔记 05 §5.3 的核心痛点）做成可量化的鲁棒适配问题（原始 kNN 掉点 11 AUROC），是表格 FM 落地前必须解决的工程前提。 |
| **Normality Constraint Learning**（2026） | 0 | 4★ | 正面处理「时序基础模型把异常也重构/预测得很准 → 误差型异常分数失效」这一 2026 主线悖论，给出范数约束式适配方案，思路可直接迁移到 DADA/MOMENT。 |
| **MuSc-V2**（TPAMI 2026） | 12 | 3★ | 把无训练互评分从 2D 扩到 2D+3D 多模态，是零样本工业检测走向 3D 质检的少数可行路线。 |
| **From Zero to Hero / OUTFORMER**（ICML 2026） | 12 | 3★ | 合成先验混合 + 自进化课程训练，是 FoMo-0D 之后表格零样本 OD 的性能上限探索，可能定义下一代表格 FM 训练法。 |
| **Tabular Foundation Models are Strong Graph Anomaly Detectors**（WWW 2026 short） | 18 | 3★ | 用表格 FM 做「一模多用」图 AD，是图主线 2026 年唯一的范式更新信号（但为短文，需等长文验证）。 |
| **FoMo X**（2026） | 2 | 3★ | 给离群点基础模型补模块化可解释信号，直击「标量分数无法进安全关键运维」的落地瓶颈。 |
| **CoAD**（2026，KDD 2026 在投） | 1 | 3★ | 用 Outlier Exposure 分类 + MAE 重构互补专治「微弱/长持续异常漏检」，方向对但尚无独立评测验证。 |

---

## 三、评分口径

- **五维加权**：影响力（引用，做年代校正：2017–2021 高引用属正常，2025–2026 低引用属正常）· 前沿性（2025–2026 核心前沿 > 2024 > 更早）· 创新/代表性（是否开创范式、是否被笔记列为重点、是否被广泛复现）· 工程可用性（开源/工业采用/可复现；数据集与工具库在此维度权重极高）· 与笔记契合（docs 引用次数、labels 密度、是否处于视觉/时序/表格/图四大主线）。
- **强价值信号**：笔记 `05`/`06` 的「重点论文」名单、对比总表条目、被 `docs` 同时引用（05+06）、labels 中出现 3 次以上 → 基本锁定 4★ 以上。
- **星级含义**：5★ 必读精读（穿刺首选）；4★ 重要，值得读；3★ 参考/选读；2★ 背景了解；1★ 低优先级。
- **建议映射**：精读 = 逐节复现核心机制；泛读 = 读方法与实验结论；选读 = 只读核心思路/结论；背景 = 只需知道存在。

| 星级 | 篇数 | 占比 | 名单特征 |
| :-: | :-: | :-: | :--- |
| 5★ | 5 | 12% | 各自模态的范式定义者 + 最新前沿（视觉 4、时序 1） |
| 4★ | 19 | 44% | 笔记重点论文、必用基准/数据集/工具链、2026 前沿主线 |
| 3★ | 18 | 42% | 增量改进、被超越的经典基线、未定稿前沿、非论文级资料 |
| 2★ | 1 | 2% | 与深度/基础模型主线关联弱的经典综述 |
| 1★ | 0 | 0% | —（本集合为已筛选集合） |

---

## 四、论文价值分级表（按星级降序，43 篇全覆盖）

| 星级 | 论文（年份） | 引用数 | 一句话价值判断 | 建议 |
| :-: | :--- | :-: | :--- | :-: |
| 5★ | PatchCore：Towards Total Recall in Industrial Anomaly Detection（2021，CVPR 2022） | 2636 | 局部中层 patch + 贪心 Coreset 记忆库 + 最大近邻打分，工业视觉单类检测的精度与工程双料范式 | 精读 |
| 5★ | Anomaly Transformer: Time Series Anomaly Detection with Association Discrepancy（2021，ICLR 2022） | 1526 | 关联差异（先验/序列关联 KL）作为可解释异常判据，时序 AD 表征学习最有影响力的范式 | 精读 |
| 5★ | AnomalyCLIP: Object-agnostic Prompt Learning for Zero-shot Anomaly Detection（2023，ICLR 2024） | 682 | 对象无关可学习提示 + DPAM，把零样本 AD 从手工提示推进到可训练、跨域可迁移 | 精读 |
| 5★ | Dinomaly: The Less Is More Philosophy in Multi-Class Unsupervised Anomaly Detection（2024，CVPR 2025） | 314 | DINOv2 + Noisy Bottleneck + 宽松重构，单模型统一多类 UAD 首次追平专用单类模型 | 精读 |
| 5★ | VisualAD: Language-Free Zero-Shot Anomaly Detection via Vision Transformer（2026，CVPR 2026） | 26 | 去掉文本分支的纯视觉 ZSAD 新范式（可学习正常/异常 token + SCA/SAF），2026 年最新主线 | 精读 |
| 4★ | PaDiM: a Patch Distribution Modeling Framework for Anomaly Detection and Localization（2020，ICPR 2021） | 2181 | patch 级多元高斯 + 多尺度特征，PatchCore 之前的视觉 AD 标准基线，代码极简、复现成本最低 | 泛读 |
| 4★ | MVTec AD -- A Comprehensive Real-World Dataset for Unsupervised Anomaly Detection（2019，CVPR 2019） | 未获取 | 视觉 AD 的事实标准数据集与像素级度量协议来源，工程必用；引用数未获取、按代表性给 4★ | 泛读 |
| 4★ | Deep One-Class Classification（2018，ICML 2018） | 3650 | 深度单类分类范式开创（超球表示 + 坍缩问题），是 PatchCore/Dinomaly 表征路线的理论根 | 泛读 |
| 4★ | PyOD: A Python Toolbox for Scalable Outlier Detection（2019，JMLR） | 996 | 异常检测工程生态事实标准（PyOD 2 / AD-AGENT 均由它扩展），落地必装、必知其接口 | 泛读 |
| 4★ | 时序评测反思：Towards a Rigorous Evaluation of Time-series Anomaly Detection（2021，AAAI 2022） | 420 | 揭穿 Point Adjustment 会把随机分数抬成 SOTA，做时序 AD 前必须建立的评测意识 | 泛读 |
| 4★ | ADBench: Anomaly Detection Benchmark（2022，NeurIPS 2022） | 454 | 30 算法 × 57 数据集的监督度/异常类型系统性结论，表格 AD 选型首选参考 | 泛读 |
| 4★ | WinCLIP: Zero-/Few-Shot Anomaly Classification and Segmentation（2023，CVPR 2023） | 1143 | CLIP 零/少样本视觉 AD 开山，AnomalyCLIP → MuSc → VisualAD 整条 ZSAD 线的起点 | 泛读 |
| 4★ | SimpleNet: A Simple Network for Image Anomaly Detection and Localization（2023，CVPR 2023） | 1116 | 特征噪声合成异常 + 轻量判别器，99.6% AUROC / 77 FPS，工程性价比最高的单类基线之一 | 泛读 |
| 4★ | MuSc: Zero-Shot Industrial Anomaly Classification and Segmentation with Mutual Scoring of the Unlabeled Images（2024，ICLR 2024） | 130 | 免训练、免文本提示的批量互评分零样本范式，多 SKU 冷启动可直接迁移 | 泛读 |
| 4★ | MMAD: A Comprehensive Benchmark for Multimodal Large Language Models in Industrial Anomaly Detection（2024，ICLR 2025） | 110 | 首个 MLLM 工业 AD 全谱系基准，GPT-4o 仅 74.9% 说明通用 MLLM 存在真实缺口 | 泛读 |
| 4★ | MOMENT: A Family of Open Time-series Foundation Models（2024，ICML 2024） | 967 | 首个开源多任务时序基础模型，是时序 AD 零样本重构打分的标准底座（也是「过度重构」问题的来源） | 泛读 |
| 4★ | CATCH: Channel-Aware multivariate Time Series Anomaly Detection via Frequency Patching（2024，ICLR 2025） | 185 | 频域分块 + 通道感知融合，单模型同时抓异构点异常与周期/形态子序列异常 | 泛读 |
| 4★ | DADA: Towards a General Time Series Anomaly Detector with Adaptive Bottlenecks and Dual Adversarial Decoders（2024，arXiv v4 2025） | 65 | 自适应瓶颈 + 双对抗解码器实现跨域「一模多用」，正面回应基础模型过度重构异常的缺陷 | 泛读 |
| 4★ | The MVTec AD 2 Dataset: Advanced Scenarios for Unsupervised Anomaly Detection（2025） | 103 | 针对 MVTec AD 指标饱和推出的进阶基准（极端光照/复杂场景），2026 年视觉评测新标尺 | 泛读 |
| 4★ | TAB: Unified Benchmarking of Time Series Anomaly Detection Methods（2025，VLDB 2025） | 137 | 29 个多变量数据集 + 1,635 条单变量序列的统一基准，与 TSB-AD 共同确立去 PA、VUS-PR 的评测标准 | 泛读 |
| 4★ | CrossAD: Time Series Anomaly Detection with Cross-scale Associations and Cross-window Modeling（2025，NeurIPS 2025） | 46 | 跨尺度「由粗到细重构」+ 查询库突破固定滑窗，多尺度 TSAD 的当前代表 | 泛读 |
| 4★ | FoMo-0D: A Foundation Model for Zero-shot Tabular Outlier Detection（2024，TMLR 2025） | 15 | 首个零样本表格离群点基础模型（PFN/上下文学习），打开 2026 年整条表格 FM 路线 | 泛读 |
| 4★ | Adapting prior-data fitted networks for tabular anomaly detection（2026，ICLR 2027 在投） | 0 | 系统量化参考集污染下 PFN/kNN 的表征退化（掉点 11 AUROC）并给鲁棒方案，直击无监督落地前提 | 泛读 |
| 4★ | Normality Constraint Learning: Adapting Foundation Models for Time Series Anomaly Detection（2026） | 0 | 指出并修复「TSFM 把异常也重构好 → 误差型分数失效」悖论，是 2026 时序 FM 适配主线 | 泛读 |
| 3★ | Student-Teacher Feature Pyramid Matching for Anomaly Detection（2021，BMVC 2021） | 658 | 师生特征金字塔蒸馏，理解「蒸馏式 AD」的最小范例，但效果已被 PatchCore/Dinomaly 覆盖 | 选读 |
| 3★ | TranAD: Deep Transformer Networks for Anomaly Detection in Multivariate Time Series Data（2022，VLDB 2022） | 1793 | 经典 Transformer 时序重构基线，引用高但自条件化/对抗方法已被频域与多尺度工作超越 | 选读 |
| 3★ | Hyperparameter Sensitivity in Deep Outlier Detection: Analysis and a Scalable Hyper-Ensemble Solution（2022） | 36 | 揭露深度 OD「无标签就无法调参」的现实，并给出可扩展超参集成方案，是选型风险提示 | 选读 |
| 3★ | SPot-the-Difference / VisA（2022，ECCV 2022） | 1295 | 第二大工业视觉基准（12 类 / 10,821 图）与跨数据集泛化协议：数据集必用、论文只需选读结论 | 选读 |
| 3★ | GADBench: Revisiting and Benchmarking Supervised Graph Anomaly Detection（2023，NeurIPS 2023 D&B） | 187 | 图 AD 基准，实证「带邻域聚合的树集成常胜专用 GNN」，是图主线选型的清醒剂 | 选读 |
| 3★ | AnomalyGPT: Detecting Industrial Anomalies Using Large Vision-Language Models（2023，AAAI 2024 Oral） | 653 | 首个把 LVLM 引入工业 AD 并去掉手工阈值，开对话式诊断方向，但精度已被 MMAD 证明有限 | 选读 |
| 3★ | AdaCLIP: Adapting CLIP with Hybrid Learnable Prompts for Zero-Shot Anomaly Detection（2024，ECCV 2024） | 426 | 静态 + 动态混合可学习提示，是 AnomalyCLIP → VisualAD 之间的过渡优化 | 选读 |
| 3★ | AA-CLIP: Enhancing Zero-shot Anomaly Detection via Anomaly-Aware CLIP（2025，CVPR 2025） | 208 | 两阶段残差适配器补 CLIP 的「异常无感知」，属 CLIP 适配线上的又一次增量 | 选读 |
| 3★ | AnomalyR1: A GRPO-based End-to-end MLLM for Industrial Anomaly Detection（2025） | 48 | GRPO 强化学习端到端 MLLM 检测，代表 MLLM 推理新分支，但为预印本、结论尚未定稿 | 选读 |
| 3★ | MuSc-V2: Zero-Shot Multimodal Industrial Anomaly Classification and Segmentation with Mutual Scoring of Unlabeled Samples（2025，TPAMI 2026） | 12 | 把无训练互评分扩展到 2D/3D 多模态，是 MuSc 的工程化延伸 | 选读 |
| 3★ | Tabular Foundation Models are Strong Graph Anomaly Detectors（2026，WWW 2026 short） | 18 | 用表格 FM 做「一模多用」图 AD，图主线唯一 2026 新方向，但为短文待长文验证 | 选读 |
| 3★ | From Zero to Hero: Advancing Zero-Shot Foundation Models for Tabular Outlier Detection（2026，ICML 2026） | 12 | 合成先验混合 + 自进化课程升级 FoMo-0D，性能上限更高但生态尚早期 | 选读 |
| 3★ | FoMo X: Modular Explainability Signals for Outlier Detection Foundation Models（2026） | 2 | 给离群点基础模型加模块化可解释信号，解决「标量分数不可进安全关键运维」，属扩展工作 | 选读 |
| 3★ | Bridging Classification and Reconstruction: Cooperative Time Series Anomaly Detection（2026，KDD 2026 在投） | 1 | 用 OE 分类 + MAE 重构互补专治微弱/长持续异常漏检，方向对但尚无独立评测 | 选读 |
| 3★ | PyOD 2: A Python Library for Outlier Detection with LLM-powered Model Selection（2024） | 47 | 统一 45 种算法 + LLM 自动模型选择，工程看文档即可，论文本身信息增量有限 | 选读 |
| 3★ | DeepLog: Anomaly Detection and Diagnosis from System Logs through Deep Learning（2017，ACM CCS） | 2786 | 日志序列「下一事件预测 + 工作流根因诊断」的范式开创，但方法/数据集已老，现由 LLM 日志 AD 接棒 | 选读 |
| 3★ | AD-AGENT: A Multi-agent Framework for End-to-end Anomaly Detection（2025） | 11 | LLM 多智能体编排端到端 AD（PyOD 生态延伸），结构化数据缺摘要，工程价值大于论文价值 | 选读 |
| 3★ | Multi-modal Telemetry Fault Coverage（2026，TU Delft 技术报告） | 未获取 | 唯一的多模态遥测故障覆盖实证（22 类故障从单模态最高 19/22 提升至 21/22），AIOps 组合价值直接证据；引用未获取、非论文级严谨度 | 选读 |
| 2★ | Anomaly Detection Based on Isolation Mechanisms: A Survey（2024，MIR 2025） | 71 | 隔离机制（iForest 系）综述，只覆盖经典表格路线，与笔记的深度/基础模型主线关联弱 | 背景 |

---

## 五、按主线的穿刺阅读路线（建议）

- **视觉/工业（强度最高，建议主攻）**：PatchCore（记忆库范式）→ Dinomaly（多类统一重构）→ AnomalyCLIP（零样本）→ VisualAD（2026 去语言），对比基线补 SimpleNet / PaDiM。
- **时序（第二主攻）**：Anomaly Transformer（关联差异）→ CATCH / CrossAD（频域/跨尺度）→ MOMENT / DADA / NCL（基础模型与瓶颈调控），**评测必须先读 Kim et al. + TAB**，否则会被 PA 虚高误导。
- **表格/通用（2026 最活跃的新线）**：FoMo-0D → Adapting PFNs for TAD（污染鲁棒）→ From Zero to Hero / FoMo X（性能上限与可解释）；工程侧直接用 PyOD / PyOD 2。
- **图与日志（低优先，作为覆盖面）**：GADBench（选型警示）+ DeepLog（历史范式）、Tabular FMs for GAD（2026 新信号）；仅当场景涉及反欺诈/日志运维时深入。
- **评测/基准必知（不进 Top 5 但必读结论）**：MVTec AD / MVTec AD 2 / VisA（视觉）、ADBench（表格）、TAB（时序）、Kim et al.（PA 陷阱）。

---

## 六、数据备注

- 43 篇全部覆盖，逐篇给出星级与建议，无遗漏。
- `citations = null` 共 2 篇：MVTec AD 原论文（CVPR 2019，OpenAlex 无匹配）、TU Delft 技术报告（2026，非期刊论文）——均未按引用数降级。
- 2025–2026 年引用 ≤ 5 的新论文共 4 篇（NCL 0、Adapting PFNs for TAD 0、CoAD 1、FoMo X 2），连同引用 12–26 的同代前沿（VisualAD / MuSc-V2 / From Zero to Hero / Tabular FMs-GAD）共 8 篇，已按「新范式 / 新基准 / 基础模型」标准单独说明（见第二节）。
- 判级为文本级判断：仅依据标题/摘要/会议/引用/笔记引用密度，未下载阅读 PDF 全文，也未发起网络请求。
