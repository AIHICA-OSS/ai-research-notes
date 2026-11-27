# -*- coding: utf-8 -*-
"""生成语义路由论文价值分级（review.md + result.json）。
评分维度（1-5，加权）：
  影响力 I 20% / 前沿性 F 20% / 创新代表性 C 25% / 工程可用性 E 15% / 与笔记契合 M 20%
星级映射：>=4.30 -> 5；3.90-4.29 -> 4；3.30-3.89 -> 3；2.60-3.29 -> 2；<2.60 -> 1
"""
import json
import io
from pathlib import Path

ROOT = Path(r"C:\Users\BTPA\Documents\Obsidian Vault\inline review")
SRC = ROOT / ".dsh-work" / "analysis" / "semantic-routing-papers.json"
OUT_MD = ROOT / ".dsh-work" / "analysis" / "semantic-routing-review.md"
OUT_JSON = ROOT / ".dsh-work" / "analysis" / "semantic-routing-result.json"

W = {"I": 0.20, "F": 0.20, "C": 0.25, "E": 0.15, "M": 0.20}

# key -> (I, F, C, E, M, verdict, extra_note)
S = {
    "arXiv:2305.05176": (5, 2, 5, 3.5, 5,
        "级联路由开山作、本方向引用最高，范式已成熟并被「预测初筛+级联升级」混合式超越，作经典补课。", ""),
    "arXiv:2403.12031": (4.5, 2.5, 4.5, 4.5, 5,
        "首个标准离线路由基准（40.5 万条推理结果、11 模型×8 数据集），评测口径奠基者，现已被 2026 新基准部分取代。", ""),
    "arXiv:2404.14618": (4.5, 3, 4.5, 3, 5,
        "ICLR 2024 主会的难度预测路由代表作：预测「小模型相对大模型的质量损失」，测试时用单标量阈值滑调帕累托前沿，思想至今沿用。", ""),
    "arXiv:2406.18665": (5, 3.5, 5, 5, 5,
        "偏好数据路由的事实标准：Chatbot Arena 偏好矩阵分解 + CPT/PGR 指标，开源成熟、工业复现最多，吃透单篇即掌握预测式路由主干。", ""),
    "arXiv:2409.19886": (4, 3, 4, 4, 4.5,
        "双对比学习解决「多个模型同时答对」导致单标签交叉熵失效的问题，NeurIPS 2024 代表作，开源可复现。", ""),
    "arXiv:2410.02223": (3.5, 3.5, 4.5, 4, 5,
        "ICLR 2025 Spotlight：为数百个 LLM 学统一低维嵌入，路由退化为线性映射，大规模动态模型池的代表方案。", ""),
    "arXiv:2410.03834": (4, 3.5, 4, 4, 5,
        "任务-查询-LLM 异构图 + 少量探针边实现新模型零重训接入，是模型池高频迭代/冷启动问题的代表解法。", ""),
    "arXiv:2502.20576": (3.5, 4, 4.5, 3, 4.5,
        "拉格朗日对偶把逐条贪心升级为全局预算/质量/并发约束优化，是生产配额管控的直接参考（官方代码未获取）。", ""),
    "arXiv:2506.09033": (4, 4.5, 4.5, 3.5, 5,
        "NeurIPS 2025 的 RL 多轮「思考-路由-聚合」，把路由器从单跳分类器变成会推理的 agent，多跳任务范式代表。", ""),
    "arXiv:2510.00202": (3.5, 4.5, 4, 4.5, 4.5,
        "首个开放路由器对比平台与动态榜单，路由最优性/扰动鲁棒性指标的出处，适合评测选型阶段参考。", ""),
    "arXiv:2510.08731": (3, 4, 3.5, 5, 3.5,
        "「何时开启推理」的 5 页原始出处，工程价值高但已被 2026 vLLM SR 系统报告覆盖，作溯源式选读。", ""),
    "arXiv:2510.19208": (2.5, 4.5, 4.5, 2.5, 5,
        "ICLR 2026 去中心化自路由：取消中心路由器、模型自认知识边界后转交，引用极低但范式确属新，值得一读。", ""),
    "arXiv:2601.02695": (3.5, 5, 4, 2.5, 4.5,
        "面向 Agent 轨迹的经验驱动自路由，正面提出「性能-成本-时延」三角困境，2026 Agentic 路由前沿（无开源）。", ""),
    "arXiv:2601.07206": (3.5, 5, 5, 4, 4.5,
        "39 万实例 × 33 模型 × 10 基线的统一重测，证明不少复杂路由打不过简单基线并强调固定层级对照——技术穿刺的实证底座。", ""),
    "arXiv:2601.17814": (3, 5, 4, 3, 4.5,
        "面向多模态 LLM 的路由基准（11k 实例、10 MLLM×8 数据集），补齐多模态评测空白，引用低但卡位新。", ""),
    "arXiv:2602.02823": (3.5, 5, 5, 3.5, 5,
        "把路由从「选模型」推进到「模型 × 输出 Token 预算」二维决策并自建 R2-Bench，ICML 2026 最值得跟的新范式。", ""),
    "arXiv:2603.04444": (3, 5, 5, 5, 5,
        "信号驱动神经-符号系统级路由的工业天花板：13 类信号 + 布尔 DSL + HaluGate，vLLM 官方开源，对应笔记路线六主线。", ""),
    "arXiv:2603.04445": (3.5, 4.5, 4, 3, 4,
        "TMLR 2026 综述，系统统一预测式/级联/混合管线的理论权衡，作框架参考即可，不必逐节精读。", ""),
    "arXiv:2608.14641": (2, 4, 3, 3.5, 3.5,
        "2026-07 通用协议实测：多家开源路由器输出近似恒定层级、仅 vLLM SR 随内容显著变化；结论可作证据引用，原文不必通读。", ""),
    "ACL:2026.findings-emnlp.2072": (2.5, 4.5, 4, 2.5, 4.5,
        "EMNLP Findings 2026 全景综述，重点覆盖路由器安全攻击面与开放问题；摘要与引用未有效获取，按会议等级与笔记引用位置判断。", "数据源缺摘要/作者，0 引用疑为新上线未索引。"),
    "ACL:2026.findings-eacl.160": (3, 4, 4, 2.5, 3,
        "LLM-as-Knowledge-Router 的知识源筛选取向，与「选模型」是近邻子问题而非主线，选读以了解路由概念外延。", "数据源缺摘要/作者。"),
}

STAR_USE = {5: "精读", 4: "泛读", 3: "选读", 2: "背景", 1: "背景"}


def stars(score):
    if score >= 4.30:
        return 5
    if score >= 3.90:
        return 4
    if score >= 3.30:
        return 3
    if score >= 2.60:
        return 2
    return 1


papers = json.loads(SRC.read_text(encoding="utf-8"))
assert len(papers) == 21, len(papers)
missing = [p["key"] for p in papers if p["key"] not in S]
assert not missing, missing

rows = []
for p in papers:
    I, F, C, E, M, verdict, note = S[p["key"]]
    score = round(I * W["I"] + F * W["F"] + C * W["C"] + E * W["E"] + M * W["M"], 3)
    st = stars(score)
    rows.append({
        "title": p["title"],
        "year": p["year"],
        "citations": p["citations"],
        "stars": st,
        "use": STAR_USE[st],
        "verdict": verdict,
        "note": note,
        "_score": score,
        "_venue": p.get("venue", ""),
        "_docs": p.get("docs", []),
        "_url": p.get("url", ""),
    })

# 排序：星级降序 -> 综合分降序 -> 年份降序
rows.sort(key=lambda r: (-r["stars"], -r["_score"], -int(r["year"])))

# ---------- result.json ----------
result = [{
    "title": r["title"],
    "year": r["year"],
    "citations": r["citations"],
    "stars": r["stars"],
    "verdict": r["verdict"],
    "use": r["use"],
} for r in rows]
OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---------- review.md ----------
top5 = [r for r in rows if r["stars"] == 5]
top5 = top5[:5]
lowpot = [
    ("vLLM Semantic Router", "2026", 13, "★★★★★", "2026-02 才上线，引用来不及积累；但已是 vLLM 官方项目、Envoy 网关集成，工业采用领先于学术引用。"),
    ("DiSRouter", "2025", 8, "★★★★☆", "ICLR 2026 接收、去中心化自路由属全新范式，引用低纯粹因为新；中心化 vs 去中心化是穿刺值得单列的一节。"),
    ("MMR-Bench", "2026", 16, "★★★★☆", "多模态路由基准，卡位「文本→多模态」迁移空白；后续被引大概率上台阶。"),
    ("EvoRoute", "2026", 22, "★★★★☆", "Agent 级路由是 2026 趋势（笔记趋势 3），它把「三角困境」问题化；缺开源是主要短板。"),
    ("When to Reason", "2025", 22, "★★★☆☆", "仅 5 页但提出「何时推理」这一被工业界普遍采纳的开关式路由；引用低于其概念影响力。"),
]

lines = []
lines.append("# 语义路由（LLM Routing）论文价值分级 · 技术穿刺")
lines.append("")
lines.append("> 评估对象：`.dsh-work/analysis/semantic-routing-papers.json`（21 篇）｜评估日期：2026-11-27")
lines.append("> 评分口径：加权 1–5 星 —— 影响力 20% · 前沿性 20% · 创新/代表性 25% · 工程可用性 15% · 与笔记契合 20%（详见文末）")
lines.append("> 依据：两篇研究笔记（01/02）的「重点论文」名单、对比表、GitHub 链接密度、docs 引用次数、labels 与关键词节点；不做网络请求、不读 PDF。")
lines.append("")
lines.append("## 一、Top 5 必读（技术穿刺首选）")
lines.append("")
for i, r in enumerate(top5, 1):
    lines.append(f"{i}. **{r['title']}（{r['year']}，引用 {r['citations']}）** ★★★★★ — {r['verdict']}")
lines.append("")
lines.append("**Top 5 之外，建议优先补的两篇历史脉络**：FrugalGPT（级联范式起源，全方向引用最高）→ RouterBench（首个标准基准，理解评测口径的起点）；两篇合起来是一节「路由为什么存在」的现成骨架。")
lines.append("")
lines.append("## 二、低引用高潜力名单（引用数掩盖了价值）")
lines.append("")
lines.append("| 论文 | 年份 | 引用 | 星级 | 为什么被低估 |")
lines.append("| :--- | :--- | ---: | :--- | :--- |")
for name, y, c, st, why in lowpot:
    lines.append(f"| {name} | {y} | {c} | {st} | {why} |")
lines.append("")
lines.append("> 另注：R2-Router（28）、LLMRouterBench（44）也是 2026 新文，但已被本分级直接列入 Top 5，不重复计入低引用名单。2023–2024 论文引用天然高于 2025–2026 新论文，跨年代比较时请以「前沿性 + 创新」为主、引用为辅。")
lines.append("")
lines.append("## 三、分级总表（按星级降序）")
lines.append("")
lines.append("| 星级 | 论文（年份） | 引用数 | 一句话价值判断 | 建议 |")
lines.append("| :--- | :--- | ---: | :--- | :--- |")
for r in rows:
    st = "★" * r["stars"] + "☆" * (5 - r["stars"])
    cit = str(r["citations"]) if r["citations"] is not None else "未获取"
    title = r["title"]
    verdict = r["verdict"] + (f"（{r['note']}）" if r["note"] else "")
    lines.append(f"| {st} | {title}（{r['year']}） | {cit} | {verdict} | {r['use']} |")
lines.append("")
lines.append("## 四、按笔记六大技术路线的覆盖检查")
lines.append("")
lines.append("| 笔记路线 | JSON 内对应论文 | 缺口提示 |")
lines.append("| :--- | :--- | :--- |")
lines.append("| 路线一 向量嵌入语义路由 | 无（semantic-router 是开源库而非论文，未入 JSON） | 该路线缺学术论文，穿刺时只能引 OSS 文档 + 第 5 章指标，需在笔记/报告里注明「无对应 paper」 |")
lines.append("| 路线二 预测式路由 | RouterBench、Hybrid LLM、RouteLLM、RouterDC、EmbedLLM、GraphRouter、OmniRouter、R2-Router | 覆盖最完整，Top 5 占两席 |")
lines.append("| 路线三 级联路由 | FrugalGPT | 仅 1 篇且为 2023 年，2026 无新级联专文，可说明「已被混合管线吸收」 |")
lines.append("| 路线四 RL / 在线 Bandit 路由 | Router-R1 | 在线 Bandit 方向无专文，可作后续检索方向 |")
lines.append("| 路线五 Agent / 去中心化 / 知识源路由 | EvoRoute、DiSRouter、DeepSieve | 三篇都较新，缺工业落地证据 |")
lines.append("| 路线六 信号驱动系统级路由 | When to Reason、vLLM Semantic Router | 覆盖良好，vLLM SR 是系统级唯一权威参考 |")
lines.append("| 评测/基准（横切） | RouterBench、RouterArena、LLMRouterBench、MMR-Bench、R2-Bench（在 R2-Router 内）、Task-and-Session | 2026 基准三连（LLMRouterBench / MMR-Bench / R2-Bench）务必至少精读一个 |")
lines.append("")
lines.append("## 五、评分口径与数据说明")
lines.append("")
lines.append("1. **五维加权**：影响力 20%（引用数，按年代校正：2023–2024 天然高引用，2025–2026 新文按增长斜率看）；前沿性 20%（2026 核心前沿 > 2025 > 2024 > 2023，被取代的旧范式降档）；创新/代表性 25%（是否开范式、是否被笔记列为重点、是否被后续广泛复现）；工程可用性 15%（官方 GitHub/工业采用/可复现性，参考笔记与关键词节点中的 GitHub 链接密度）；与笔记契合 20%（docs 引用次数、labels、关键词节点、是否直接落在六大路线主线上）。")
lines.append("2. **星级含义**：5=必读精读（穿刺首选）；4=重要，值得读（泛读）；3=参考/选读；2=背景了解；1=低优先级（本次无 1 星）。")
lines.append("3. **引用数据**：均来自 JSON 的 OpenAlex 标题匹配值，本次 21 篇**没有 null 值**，无「未获取」条目；唯 `A Systematic Survey of LLM Routing`（EMNLP Findings 2026）为 0 引用且数据源缺摘要/作者，`DeepSieve`（EACL Findings 2026）缺摘要/作者——这两篇的星级主要依据会议等级、标题信息与笔记中的引用位置判断，未因缺元数据直接打低分。")
lines.append("4. **特殊给分理由**：2026 年新文（vLLM SR 13、R2-Router 28、LLMRouterBench 44、MMR-Bench 16、EvoRoute 22）引用尚在积累期，按「方法是否属新范式/新基准 + 会议等级 + 工程可用性」给到 4 星以上；DiSRouter（8 引用）因 ICLR 2026 接收且范式确属新（去中心化自路由），给 4 星并列入低引用高潜力。")
lines.append("")
OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")

# 校验
assert len(result) == 21
print("papers:", len(result))
print("stars dist:", {k: sum(1 for r in result if r["stars"] == k) for k in (5, 4, 3, 2, 1)})
print("top5:", [r["title"][:40] for r in top5])
print("missing verdicts:", [r["title"] for r in result if not r["verdict"]])
print("use dist:", {u: sum(1 for r in result if r["use"] == u) for u in ("精读", "泛读", "选读", "背景")})
for r in rows:
    print(f"{'*'*r['stars']:<5} {r['_score']:.3f}  {r['year']}  {r['citations']:>5}  {r['title'][:60]}")
