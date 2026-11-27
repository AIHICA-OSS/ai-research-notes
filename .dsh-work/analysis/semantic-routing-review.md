# 语义路由（LLM Routing）论文价值分级 · 技术穿刺

> 评估对象：`.dsh-work/analysis/semantic-routing-papers.json`（21 篇）｜评估日期：2026-11-27
> 评分口径：加权 1–5 星 —— 影响力 20% · 前沿性 20% · 创新/代表性 25% · 工程可用性 15% · 与笔记契合 20%（详见文末）
> 依据：两篇研究笔记（01/02）的「重点论文」名单、对比表、GitHub 链接密度、docs 引用次数、labels 与关键词节点；不做网络请求、不读 PDF。

## 一、Top 5 必读（技术穿刺首选）

1. **RouteLLM: Learning to Route LLMs with Preference Data（2024，引用 882）** ★★★★★ — 偏好数据路由的事实标准：Chatbot Arena 偏好矩阵分解 + CPT/PGR 指标，开源成熟、工业复现最多，吃透单篇即掌握预测式路由主干。
2. **vLLM Semantic Router: Signal Driven Decision Routing for Mixture-of-Modality Models（2026，引用 13）** ★★★★★ — 信号驱动神经-符号系统级路由的工业天花板：13 类信号 + 布尔 DSL + HaluGate，vLLM 官方开源，对应笔记路线六主线。
3. **R2-Router: A New Paradigm for LLM Routing with Reasoning（2026，引用 28）** ★★★★★ — 把路由从「选模型」推进到「模型 × 输出 Token 预算」二维决策并自建 R2-Bench，ICML 2026 最值得跟的新范式。
4. **LLMRouterBench: A Massive Benchmark and Unified Framework for LLM Routing（2026，引用 44）** ★★★★★ — 39 万实例 × 33 模型 × 10 基线的统一重测，证明不少复杂路由打不过简单基线并强调固定层级对照——技术穿刺的实证底座。
5. **Router-R1: Teaching LLMs Multi-Round Routing and Aggregation via Reinforcement Learning（2025，引用 135）** ★★★★★ — NeurIPS 2025 的 RL 多轮「思考-路由-聚合」，把路由器从单跳分类器变成会推理的 agent，多跳任务范式代表。

**Top 5 之外，建议优先补的两篇历史脉络**：FrugalGPT（级联范式起源，全方向引用最高）→ RouterBench（首个标准基准，理解评测口径的起点）；两篇合起来是一节「路由为什么存在」的现成骨架。

## 二、低引用高潜力名单（引用数掩盖了价值）

| 论文 | 年份 | 引用 | 星级 | 为什么被低估 |
| :--- | :--- | ---: | :--- | :--- |
| vLLM Semantic Router | 2026 | 13 | ★★★★★ | 2026-02 才上线，引用来不及积累；但已是 vLLM 官方项目、Envoy 网关集成，工业采用领先于学术引用。 |
| DiSRouter | 2025 | 8 | ★★★★☆ | ICLR 2026 接收、去中心化自路由属全新范式，引用低纯粹因为新；中心化 vs 去中心化是穿刺值得单列的一节。 |
| MMR-Bench | 2026 | 16 | ★★★★☆ | 多模态路由基准，卡位「文本→多模态」迁移空白；后续被引大概率上台阶。 |
| EvoRoute | 2026 | 22 | ★★★★☆ | Agent 级路由是 2026 趋势（笔记趋势 3），它把「三角困境」问题化；缺开源是主要短板。 |
| When to Reason | 2025 | 22 | ★★★☆☆ | 仅 5 页但提出「何时推理」这一被工业界普遍采纳的开关式路由；引用低于其概念影响力。 |

> 另注：R2-Router（28）、LLMRouterBench（44）也是 2026 新文，但已被本分级直接列入 Top 5，不重复计入低引用名单。2023–2024 论文引用天然高于 2025–2026 新论文，跨年代比较时请以「前沿性 + 创新」为主、引用为辅。

## 三、分级总表（按星级降序）

| 星级 | 论文（年份） | 引用数 | 一句话价值判断 | 建议 |
| :--- | :--- | ---: | :--- | :--- |
| ★★★★★ | RouteLLM: Learning to Route LLMs with Preference Data（2024） | 882 | 偏好数据路由的事实标准：Chatbot Arena 偏好矩阵分解 + CPT/PGR 指标，开源成熟、工业复现最多，吃透单篇即掌握预测式路由主干。 | 精读 |
| ★★★★★ | vLLM Semantic Router: Signal Driven Decision Routing for Mixture-of-Modality Models（2026） | 13 | 信号驱动神经-符号系统级路由的工业天花板：13 类信号 + 布尔 DSL + HaluGate，vLLM 官方开源，对应笔记路线六主线。 | 精读 |
| ★★★★★ | R2-Router: A New Paradigm for LLM Routing with Reasoning（2026） | 28 | 把路由从「选模型」推进到「模型 × 输出 Token 预算」二维决策并自建 R2-Bench，ICML 2026 最值得跟的新范式。 | 精读 |
| ★★★★★ | LLMRouterBench: A Massive Benchmark and Unified Framework for LLM Routing（2026） | 44 | 39 万实例 × 33 模型 × 10 基线的统一重测，证明不少复杂路由打不过简单基线并强调固定层级对照——技术穿刺的实证底座。 | 精读 |
| ★★★★★ | Router-R1: Teaching LLMs Multi-Round Routing and Aggregation via Reinforcement Learning（2025） | 135 | NeurIPS 2025 的 RL 多轮「思考-路由-聚合」，把路由器从单跳分类器变成会推理的 agent，多跳任务范式代表。 | 精读 |
| ★★★★☆ | RouterBench: A Benchmark for Multi-LLM Routing System（2024） | 426 | 首个标准离线路由基准（40.5 万条推理结果、11 模型×8 数据集），评测口径奠基者，现已被 2026 新基准部分取代。 | 泛读 |
| ★★★★☆ | RouterArena: An Open Platform for Comprehensive Comparison of LLM Routers（2025） | 34 | 首个开放路由器对比平台与动态榜单，路由最优性/扰动鲁棒性指标的出处，适合评测选型阶段参考。 | 泛读 |
| ★★★★☆ | FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance（2023） | 1563 | 级联路由开山作、本方向引用最高，范式已成熟并被「预测初筛+级联升级」混合式超越，作经典补课。 | 泛读 |
| ★★★★☆ | EmbedLLM: Learning Compact Representations of Large Language Models（2024） | 98 | ICLR 2025 Spotlight：为数百个 LLM 学统一低维嵌入，路由退化为线性映射，大规模动态模型池的代表方案。 | 泛读 |
| ★★★★☆ | GraphRouter: A Graph-based Router for LLM Selections（2024） | 199 | 任务-查询-LLM 异构图 + 少量探针边实现新模型零重训接入，是模型池高频迭代/冷启动问题的代表解法。 | 泛读 |
| ★★★★☆ | Hybrid LLM: Cost-Efficient and Quality-Aware Query Routing（2024） | 678 | ICLR 2024 主会的难度预测路由代表作：预测「小模型相对大模型的质量损失」，测试时用单标量阈值滑调帕累托前沿，思想至今沿用。 | 泛读 |
| ★★★★☆ | EvoRoute: Experience-Driven Self-Routing LLM Agent Systems（2026） | 22 | 面向 Agent 轨迹的经验驱动自路由，正面提出「性能-成本-时延」三角困境，2026 Agentic 路由前沿（无开源）。 | 泛读 |
| ★★★★☆ | OmniRouter: Budget and Performance Controllable Multi-LLM Routing（2025） | 56 | 拉格朗日对偶把逐条贪心升级为全局预算/质量/并发约束优化，是生产配额管控的直接参考（官方代码未获取）。 | 泛读 |
| ★★★★☆ | MMR-Bench: A Comprehensive Benchmark for Multimodal LLM Routing（2026） | 16 | 面向多模态 LLM 的路由基准（11k 实例、10 MLLM×8 数据集），补齐多模态评测空白，引用低但卡位新。 | 泛读 |
| ★★★★☆ | DiSRouter: Distributed Self-Routing for LLM Selections（2025） | 8 | ICLR 2026 去中心化自路由：取消中心路由器、模型自认知识边界后转交，引用极低但范式确属新，值得一读。 | 泛读 |
| ★★★★☆ | RouterDC: Query-Based Router by Dual Contrastive Learning for Assembling Large Language Models（2024） | 222 | 双对比学习解决「多个模型同时答对」导致单标签交叉熵失效的问题，NeurIPS 2024 代表作，开源可复现。 | 泛读 |
| ★★★☆☆ | Dynamic Model Routing and Cascading for Efficient LLM Inference: A Survey（2026） | 45 | TMLR 2026 综述，系统统一预测式/级联/混合管线的理论权衡，作框架参考即可，不必逐节精读。 | 选读 |
| ★★★☆☆ | When to Reason: Semantic Router for vLLM（2025） | 22 | 「何时开启推理」的 5 页原始出处，工程价值高但已被 2026 vLLM SR 系统报告覆盖，作溯源式选读。 | 选读 |
| ★★★☆☆ | A Systematic Survey of Large Language Model Routing（2026） | 0 | EMNLP Findings 2026 全景综述，重点覆盖路由器安全攻击面与开放问题；摘要与引用未有效获取，按会议等级与笔记引用位置判断。（数据源缺摘要/作者，0 引用疑为新上线未索引。） | 选读 |
| ★★★☆☆ | DeepSieve: Information Sieving via LLM-as-a-Knowledge-Router（2026） | 13 | LLM-as-Knowledge-Router 的知识源筛选取向，与「选模型」是近邻子问题而非主线，选读以了解路由概念外延。（数据源缺摘要/作者。） | 选读 |
| ★★☆☆☆ | Task- and Session-Level Model Routing: A Common-Interface Hybrid Evaluation of Four Open-Source Routers Across Four Benchmarks（2026） | 2 | 2026-07 通用协议实测：多家开源路由器输出近似恒定层级、仅 vLLM SR 随内容显著变化；结论可作证据引用，原文不必通读。 | 背景 |

## 四、按笔记六大技术路线的覆盖检查

| 笔记路线 | JSON 内对应论文 | 缺口提示 |
| :--- | :--- | :--- |
| 路线一 向量嵌入语义路由 | 无（semantic-router 是开源库而非论文，未入 JSON） | 该路线缺学术论文，穿刺时只能引 OSS 文档 + 第 5 章指标，需在笔记/报告里注明「无对应 paper」 |
| 路线二 预测式路由 | RouterBench、Hybrid LLM、RouteLLM、RouterDC、EmbedLLM、GraphRouter、OmniRouter、R2-Router | 覆盖最完整，Top 5 占两席 |
| 路线三 级联路由 | FrugalGPT | 仅 1 篇且为 2023 年，2026 无新级联专文，可说明「已被混合管线吸收」 |
| 路线四 RL / 在线 Bandit 路由 | Router-R1 | 在线 Bandit 方向无专文，可作后续检索方向 |
| 路线五 Agent / 去中心化 / 知识源路由 | EvoRoute、DiSRouter、DeepSieve | 三篇都较新，缺工业落地证据 |
| 路线六 信号驱动系统级路由 | When to Reason、vLLM Semantic Router | 覆盖良好，vLLM SR 是系统级唯一权威参考 |
| 评测/基准（横切） | RouterBench、RouterArena、LLMRouterBench、MMR-Bench、R2-Bench（在 R2-Router 内）、Task-and-Session | 2026 基准三连（LLMRouterBench / MMR-Bench / R2-Bench）务必至少精读一个 |

## 五、评分口径与数据说明

1. **五维加权**：影响力 20%（引用数，按年代校正：2023–2024 天然高引用，2025–2026 新文按增长斜率看）；前沿性 20%（2026 核心前沿 > 2025 > 2024 > 2023，被取代的旧范式降档）；创新/代表性 25%（是否开范式、是否被笔记列为重点、是否被后续广泛复现）；工程可用性 15%（官方 GitHub/工业采用/可复现性，参考笔记与关键词节点中的 GitHub 链接密度）；与笔记契合 20%（docs 引用次数、labels、关键词节点、是否直接落在六大路线主线上）。
2. **星级含义**：5=必读精读（穿刺首选）；4=重要，值得读（泛读）；3=参考/选读；2=背景了解；1=低优先级（本次无 1 星）。
3. **引用数据**：均来自 JSON 的 OpenAlex 标题匹配值，本次 21 篇**没有 null 值**，无「未获取」条目；唯 `A Systematic Survey of LLM Routing`（EMNLP Findings 2026）为 0 引用且数据源缺摘要/作者，`DeepSieve`（EACL Findings 2026）缺摘要/作者——这两篇的星级主要依据会议等级、标题信息与笔记中的引用位置判断，未因缺元数据直接打低分。
4. **特殊给分理由**：2026 年新文（vLLM SR 13、R2-Router 28、LLMRouterBench 44、MMR-Bench 16、EvoRoute 22）引用尚在积累期，按「方法是否属新范式/新基准 + 会议等级 + 工程可用性」给到 4 星以上；DiSRouter（8 引用）因 ICLR 2026 接收且范式确属新（去中心化自路由），给 4 星并列入低引用高潜力。

