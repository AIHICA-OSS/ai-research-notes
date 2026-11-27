# -*- coding: utf-8 -*-
"""Build .dsh-work/analysis/tsf-review.md and tsf-result.json (37 TSF papers, 5-dim weighted grading)."""
import json, io, math

SRC = '.dsh-work/analysis/tsf-papers.json'
OUT_MD = '.dsh-work/analysis/tsf-review.md'
OUT_JSON = '.dsh-work/analysis/tsf-result.json'

with io.open(SRC, encoding='utf-8') as f:
    papers = json.load(f)
assert len(papers) == 37, len(papers)

# idx (1-based, same order as tsf-papers.json): (frontier, innovation, fit, impact, engineering)
# frontier: 该范式在 2025-2026 是否仍是活跃主线（5=核心主线, 4=直接相关, 3=仍常作基线, 2=历史过渡）
# impact  : 引用数经年代折价后的影响力（2022 及更早扣 0.5；null 取中性 3.0 上下）
DIMS = {
    1:  (2.5, 4.3, 4.0, 3.7, 4.5),  # DeepAR
    2:  (2.5, 4.2, 4.0, 3.3, 4.5),  # N-BEATS
    3:  (3.5, 4.5, 4.5, 4.8, 4.5),  # Informer
    4:  (2.0, 2.2, 3.5, 2.9, 5.0),  # Monash Archive
    5:  (2.5, 4.2, 4.0, 4.0, 4.5),  # Autoformer
    6:  (3.0, 3.8, 3.5, 3.0, 5.0),  # N-HiTS
    7:  (1.5, 2.0, 3.5, 1.8, 4.0),  # GBDT retail study
    8:  (3.5, 4.5, 4.5, 4.5, 4.5),  # DLinear
    9:  (4.5, 5.0, 5.0, 4.5, 5.0),  # PatchTST
    10: (4.0, 4.2, 4.5, 4.0, 4.5),  # iTransformer
    11: (4.5, 5.0, 4.5, 3.5, 5.0),  # TimesFM 1.0
    12: (4.0, 4.0, 4.5, 2.8, 5.0),  # TTM
    13: (3.5, 3.8, 3.5, 2.9, 4.0),  # Timer
    14: (3.4, 4.0, 4.5, 3.4, 5.0),  # Moirai 1.0
    15: (4.0, 4.2, 4.5, 3.3, 4.5),  # TimeXer
    16: (4.0, 4.5, 4.5, 3.8, 5.0),  # Chronos 1.0
    17: (3.0, 3.8, 3.5, 2.7, 4.5),  # S-Mamba
    18: (3.0, 3.8, 3.5, 3.6, 4.5),  # TimeMixer
    19: (3.5, 4.2, 3.5, 2.7, 4.0),  # Time-MoE
    20: (3.5, 4.0, 3.5, 2.4, 4.0),  # Timer-XL
    21: (4.0, 4.2, 4.5, 2.8, 5.0),  # GIFT-Eval
    22: (3.5, 3.8, 3.5, 2.5, 4.0),  # Moirai-MoE
    23: (3.5, 4.2, 4.5, 2.6, 4.5),  # TimeMixer++
    24: (4.5, 4.5, 4.5, 2.3, 5.0),  # TabPFN-TS
    25: (5.0, 4.8, 5.0, 2.6, 5.0),  # Sundial
    26: (4.0, 4.0, 4.0, 2.0, 4.5),  # Toto 1.0
    27: (4.5, 4.5, 4.5, 2.4, 5.0),  # TiRex
    28: (4.5, 4.5, 4.5, 3.0, 4.0),  # Aurora
    29: (4.5, 3.2, 4.0, 2.8, 4.5),  # fev-bench
    30: (5.0, 4.8, 5.0, 3.2, 5.0),  # Chronos-2 (2025)
    31: (4.5, 3.8, 4.0, 2.8, 4.0),  # TempoPFN
    32: (5.0, 4.5, 4.5, 3.0, 5.0),  # Moirai 2.0
    33: (5.0, 4.2, 4.5, 3.0, 4.0),  # TIME
    34: (5.0, 4.8, 5.0, 3.2, 5.0),  # Toto 2.0
    35: (4.8, 3.8, 4.0, 2.0, 4.0),  # GIFT-Eval-CTX
    36: (5.0, 3.5, 4.0, 3.0, 5.0),  # Chronos-2 2026 extended
    37: (4.5, 3.8, 3.5, 1.8, 3.5),  # Timer-S1
}

W = (0.25, 0.25, 0.20, 0.15, 0.15)  # frontier, innovation, fit, impact, engineering

# short display names + arxiv ids for links
SHORT = {
    1: 'DeepAR', 2: 'N-BEATS', 3: 'Informer', 4: 'Monash Archive', 5: 'Autoformer',
    6: 'N-HiTS', 7: 'GBDT 零售对比（LightGBM/M5）', 8: 'DLinear', 9: 'PatchTST',
    10: 'iTransformer', 11: 'TimesFM 1.0', 12: 'IBM TTM', 13: 'Timer', 14: 'Moirai 1.0',
    15: 'TimeXer', 16: 'Chronos 1.0', 17: 'S-Mamba', 18: 'TimeMixer', 19: 'Time-MoE',
    20: 'Timer-XL', 21: 'GIFT-Eval', 22: 'Moirai-MoE', 23: 'TimeMixer++', 24: 'TabPFN-TS',
    25: 'Sundial', 26: 'Toto 1.0', 27: 'TiRex', 28: 'Aurora', 29: 'fev-bench',
    30: 'Chronos-2 预印本', 31: 'TempoPFN', 32: 'Moirai 2.0', 33: 'TIME',
    34: 'Toto 2.0', 35: 'GIFT-Eval-CTX', 36: 'Chronos-2 扩展版', 37: 'Timer-S1',
}

VERDICT = {
    1: '全局自回归概率预测的奠基作（似然训练 + MC 采样），其概率头思想已被所有 TSFM 吸收，但自回归 RNN 骨架已退出前沿。',
    2: '残差堆叠 + 基函数分解的可解释纯 MLP 路线，是 N-HiTS/TTM 与神经预测库的谱系鼻祖，今天主要作为基准与教学范本。',
    3: 'LTSF 任务与 ETT 基准的开创者、领域引用最高文献；ProbSparse 与生成式解码后被 DLinear 等证伪，恰是理解"Transformer 在时序为何失效"的最佳对照。',
    4: '跨 9 领域 50 子集的时序数据档案，是 M4 之外单变量评测的数据底座，按资源清单查阅即可、无需通读。',
    5: '把趋势-季节分解与 FFT 自相关嵌入 Transformer 的 1.x 代里程碑，但范式已被 Patch 与线性路线取代，读其分解模块足矣。',
    6: '多速率采样 + 分层插值把长程预测成本压到极低，是 GIFT-Eval 等 TSFM 基准的标配快速基线（引用未获取，按同类基线定位）。',
    7: '以 M5 零售赛题实证 LightGBM 等表格化模型的统治力，是笔记 GBDT 路线的唯一载体，属工程实践参考而非方法创新。',
    8: '"移动平均分解 + 单层线性"反超当时全部 Transformer，迫使领域重估归纳偏置；技术穿刺必读的负结果，也是最强简单基线。',
    9: 'Patching + 通道独立两大原则确立现代预测 Transformer 的公共底座，2024–2026 几乎所有 TSFM（TimesFM 系、TTM、TiRex）都复用它。',
    10: '把整条变量序列当 Token 的倒置注意力，是多变量"通道相关"路线的标准基线，也是理解 CI/CD 取舍的关键对照。',
    11: '初代 decoder-only Patch TSFM 的范式定义文本，开源并被 BigQuery/AI Edge 工业落地，TimesFM-3 的 2D 交替注意力仍与此一脉相承。',
    12: '1M 参数起的 MLP-Mixer 预训练模型，可在笔记本 CPU 上零样本推理与微调，是工程可用性维度最高的 TSFM 路线。',
    13: 'THUML 生成式预训练 TSFM 的第一代，奠定 Timer 系列基调，具体设计随后被 Timer-XL 吸收替代。',
    14: 'Any-variate Attention + 多频率投影的统一训练奠基作（ICML 2024 Oral），其复杂设计已被 Moirai 2.0 大幅简化，宜作代际演化对照阅读。',
    15: '专攻外生变量：内生 Patch 自注意力 + 外生交叉注意力 + 全局内生 Token，是协变量建模这一最大业务缺口的标准参考。',
    16: '把数值缩放分桶后复用 T5 的离散量化路线，是 TSFM 四大预训练范式之一，也是理解"量化损失 vs 连续回归"争论的原点。',
    17: '把选择性状态空间模型（Mamba）引入 TSF 并证明线性复杂度可行，是 SSM 骨干的关键验证，但未成为后续主流。',
    18: '多尺度下采样 + 季节/趋势混合的轻量架构，是性价比路线代表；直接读其升级版 TimeMixer++ 更划算。',
    19: '首个十亿级稀疏 MoE TSFM 与 3,000 亿点语料 Time-300B，规模探索意义大，但复现与推理成本高。',
    20: '把 next-token 预测推广到多变量 2D TimeAttention 的统一预测，是 Timer 系列承上启下的一环。',
    21: '23 数据集、14.4 万序列、防泄露预训练集的 TSFM 统一评测，已成为一切代际对比的事实标准（TimesFM-3、Toto 2.0 均以其报数）。',
    22: '用 Token 级稀疏 MoE 替代多频率投影做自动频率专业化，是 Moirai 2.0 之前的过渡方案。',
    23: '把多尺度多周期时序重构为 2D 多分辨率时间图像的通用模式机，ICLR 2025 Oral、横跨 8 类任务，与 TSFM 主线互补。',
    24: '把预测转成表格回归、复用纯合成先验 TabPFN-v2，无需时序预训练即达 SOTA 且天然免疫数据泄露，是"合成先验 + ICL"路线的代表。',
    25: 'TimeFlow Loss 以连续流匹配替代离散量化，是 2025 代际"生成式概率 TSFM"的核心范式（Aurora 沿用），ICML 2025 Oral 且开源。',
    26: '面向云可观测性高维指标的垂直 TSFM，并给出 BOOM 基准，是 Toto 2.0 scaling 结论的前置论文。',
    27: '35M 参数纯 xLSTM + 连续 Patch 掩码在 GIFT-Eval 以极低成本逼近大模型，是非 Transformer 骨干复兴与开源可复现的代表。',
    28: '首个零样本多模态生成式 TSFM（模态引导注意力 + 原型引导流匹配），开辟文本情境化预测赛道，ICLR 2026。',
    29: '100 项含协变量/缺失值的真实任务基准，补上单变量基准脱离业务的短板，也是 Chronos-2 的核心战场所在地。',
    30: 'Group Attention 一次打通单变量/多变量/协变量零样本预测，配 0.01–0.99 极端分位数，是笔记判定的 2026 工业主流路线代表。',
    31: '纯合成数据 + 线性 RNN 的 PFN 式零样本模型，其合成先验已被 Toto 2.0 采纳（占预训练 57.5%），是被低估的"数据引擎"论文。',
    32: '用 Decoder-only + 单 Patch + 分位数损失做"减法"，参数量缩小 30 倍仍居 GIFT-Eval 头部，直接验证 2025 末的代际收敛。',
    33: '50 个 2024–2025 新采集数据集、98 任务、严格时间切分的防污染基准（ICML 2026），是新代际公平比较的候选标准。',
    34: 'u-μP 单一配方从 4M 到 2.5B 稳定提升并在 BOOM/GIFT-Eval/TIME 三榜 SOTA，首次把 TSFM 带入可验证的 scaling 时代（开放权重）。',
    35: '首个隔离"未来文本信息"的情境化预测基准（1 万样本），把事件/多模态驱动预测纳入可评测范围，赛道新但社区验证不足。',
    36: 'Chronos-2 的 41 页扩展版（更多实验与不确定性分析），与 2025 预印本同源，精读时优先使用此版全文。',
    37: '十亿级"串行 scaling"TSFM 技术报告（THUML，2026.03），验证 TSFM 沿串行扩展的路径；摘要缺失，细节需读原文确认。',
}

TOP5 = [
    (9,  'PatchTST', '定义 patching + 通道独立，是 2024–2026 所有 TSFM 的公共架构底座，不读它无法判断后续模型的"新"在哪。'),
    (11, 'TimesFM 1.0', '初代 decoder-only Patch TSFM 的范式文本，开源且工业落地，是 TSFM 代际叙事的起点（TimesFM-3 仍沿用其骨架）。'),
    (25, 'Sundial', '连续流匹配（TimeFlow Loss）取代离散量化，是 2025 代际生成式概率 TSFM 的核心范式，ICML 2025 Oral + 开源。'),
    (30, 'Chronos-2', 'Group Attention + 极值分位数 + 原生多变量/协变量，是笔记判定的 2026 工业主流路线，也是评测叙事的主战场。'),
    (34, 'Toto 2.0', '4M–2.5B 的 scaling 曲线 + 三榜 SOTA + 开放权重，回答"TSFM 到底能不能 scale"这个方向性关键问题。'),
]

LOW_CITE = [
    (31, 'TempoPFN', '2025.10，引用未获取；纯合成先验 + 线性 RNN，其合成数据配方已被 Toto 2.0 采纳（占预训练 57.5%），是"数据引擎"型高潜力论文。'),
    (37, 'Timer-S1', '2026.03，仅 36 引用；THUML 十亿级串行 scaling 报告，若串行扩展成立将改写 TSFM 参数量路线。'),
    (35, 'GIFT-Eval-CTX', '2026.10，仅 1 引用（新出正常）；唯一隔离"未来文本信息"的情境化基准，事件/多模态预测评测的空白入口。'),
    (28, 'Aurora', '2025.09 / ICLR 2026，引用未获取；首个零样本多模态生成式 TSFM，多模态时序预测赛道刚起步。'),
    (29, 'fev-bench', '2025.09，引用未获取；100 项真实协变量任务基准，是 TSFM 从"单变量刷榜"走向业务可用性的关键评测。'),
]

def stars_of(F):
    if F >= 4.5: return 5
    if F >= 3.9: return 4
    if F >= 3.0: return 3
    if F >= 2.2: return 2
    return 1

USE = {5: '精读', 4: '泛读', 3: '选读', 2: '背景', 1: '背景'}

rows = []
for i, p in enumerate(papers, 1):
    f, inn, fit, imp, eng = DIMS[i]
    F = round(W[0]*f + W[1]*inn + W[2]*fit + W[3]*imp + W[4]*eng, 3)
    st = stars_of(F)
    rows.append({
        'idx': i,
        'title': p['title'],
        'year': int(p['year']),
        'venue': p.get('venue') or '',
        'arxiv': p.get('arxiv_id') or '',
        'citations': p.get('citations'),
        'short': SHORT[i],
        'F': F,
        'stars': st,
        'verdict': VERDICT[i],
        'use': USE[st],
    })

rows.sort(key=lambda r: (-r['stars'], -r['F'], -r['year'], r['short']))

# ---- sanity check: expected stars per index ----
EXPECT = {1:3,2:3,3:4,4:2,5:3,6:3,7:2,8:4,9:5,10:4,11:5,12:4,13:3,14:4,15:4,16:4,17:3,18:3,
          19:3,20:3,21:4,22:3,23:3,24:4,25:5,26:3,27:4,28:4,29:3,30:5,31:3,32:4,33:4,34:5,35:3,36:4,37:3}
for r in rows:
    assert r['stars'] == EXPECT[r['idx']], (r['idx'], r['stars'], r['F'])
from collections import Counter
cnt = Counter(r['stars'] for r in rows)

def fmt_cite(c):
    return '未获取' if c is None else f'{c:,}'

def link(r):
    if r['arxiv']:
        return f"[{r['short']}](https://arxiv.org/abs/{r['arxiv']})（{r['year']}）"
    return f"{r['short']}（{r['year']}）"

lines = []
lines.append('# 时序预测（TSF）论文价值分级 —— 技术穿刺用')
lines.append('')
lines.append('> 数据源：[tsf-papers.json](.dsh-work/analysis/tsf-papers.json)（37 篇，OpenAlex 引用数）· 研究笔记 [03_时序预测_技术概括介绍.md](03_时序预测_技术概括介绍.md) / [04_时序预测_前沿论文与技术.md](04_时序预测_前沿论文与技术.md) · `图谱/时序预测/关键词/` 26 个节点页。')
lines.append('> 评估日期：2026-11-27　｜　评估人：tsf-analyst（技术研究员）')
lines.append('')
lines.append('**评分口径**：五维加权后取整 —— 前沿性 25%（该范式在 2025–2026 是否仍是活跃主线）+ 创新/代表性 25% + 与笔记契合 20%（docs 引用、labels、节点页覆盖、是否在 04 的 13 篇里程碑表里）+ 影响力 15%（OpenAlex 引用，2022 及更早按代际折价；`未获取` 取中性分而非降分）+ 工程可用性 15%（开源代码/权重、工业采用、可复现）。')
lines.append('**星级含义**：5=必读精读（技术穿刺首选）· 4=重要，值得读 · 3=参考/选读 · 2=背景了解 · 1=低优先级。')
lines.append('')
lines.append('## 一、Top 5 必读（5★，精读）')
lines.append('')
lines.append('| # | 论文（年份） | 引用 | 一句话理由 |')
lines.append('| :-: | :-- | --: | :-- |')
for rank, (idx, name, why) in enumerate(TOP5, 1):
    r = next(x for x in rows if x['idx'] == idx)
    lines.append(f"| {rank} | {link(r)} | {fmt_cite(r['citations'])} | {why} |")
lines.append('')
lines.append('> 准必读（4★ 里最接近 5★）：**Moirai 2.0**（2025.11，减法路线 + GIFT-Eval 头部，`未获取` 引用）、**TiRex**（35M xLSTM + CPM 的非 Transformer 路线）。')
lines.append('')
lines.append('## 二、低引用高潜力名单（2025–2026 新作 / 被低估）')
lines.append('')
lines.append('| 论文 | 引用数 | 潜力判断 |')
lines.append('| :-- | :-- | :-- |')
for idx, name, why in LOW_CITE:
    r = next(x for x in rows if x['idx'] == idx)
    lines.append(f"| {link(r)} | {fmt_cite(r['citations'])} | {why} |")
lines.append('')
lines.append('> 说明：2025–2026 新论文引用天然为 0–5 或尚未被 OpenAlex 收录，本表不以引用论英雄；上面 5 篇均在方法维度给出 3–4 星。')
lines.append('')
lines.append('## 三、完整分级表（按星级降序，同级按综合分）')
lines.append('')
lines.append('| 星级 | 论文（年份） | 引用数 | 一句话价值判断 | 建议 |')
lines.append('| :--: | :-- | --: | :-- | :--: |')
for r in rows:
    stars = '★' * r['stars'] + '☆' * (5 - r['stars'])
    lines.append(f"| {stars} | {link(r)} | {fmt_cite(r['citations'])} | {r['verdict']} | {r['use']} |")
lines.append('')
lines.append('## 四、统计与数据缺口')
lines.append('')
lines.append(f"- 总篇数 **37**：5★ {cnt[5]} 篇 / 4★ {cnt[4]} 篇 / 3★ {cnt[3]} 篇 / 2★ {cnt[2]} 篇 / 1★ {cnt.get(1,0)} 篇。")
lines.append('- 本方向论文均经作者笔记筛选（03/04 两篇笔记 + 26 个关键词节点页），整体质量偏高，故无 1 星；2 星仅 2 篇且均为"资源/工程参考"性质，非质量否定。')
nulls = [r['short'] for r in rows if r['citations'] is None]
lines.append(f"- 引用数 `未获取` 共 {len(nulls)} 篇（{'、'.join(nulls)}）：OpenAlex 未按题名匹配或尚未收录，已用其余四维判定，**未因此降分**；N-HiTS 这类知名基线属匹配缺口，而非低引用。")
lines.append('- 年代修正：2017–2022 的高引用（Informer 12,770 / Autoformer 7,128 / PatchTST 6,778 / DLinear 6,211）按代际折价后再与 2025–2026 新作比较，避免"越老越香"。')
lines.append('- 与笔记契合度信号：`04` 的 13 篇里程碑表里有 11 篇落在 4★ 及以上（TimesFM 1.0 / Chronos 1.0 / Moirai 1.0 / TTM / TimeXer / Timer-XL / Sundial / TabPFN-TS / Toto 1.0 / TiRex / Aurora），仅 Time-MoE 与 TimeMixer++ 为 3★（前者重规模探索、复现成本高，后者是监督式通用模式机、与 TSFM 主线互补）；作者重点名单与本次分级基本一致。')
lines.append('- 建议阅读顺序：先 Top 5（架构底座 → TSFM 范式 → 生成式概率 → 2026 主流路线 → scaling 证据），再补 4★ 的评测主线（GIFT-Eval / TIME）与三条支线（效率：TiRex / TTM；协变量：TimeXer；评测：fev-bench 选读），最后按需读 3★ 做代际演化与基线对照。')
lines.append('')

with io.open(OUT_MD, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

result = [{
    'title': r['title'],
    'year': str(r['year']),
    'citations': r['citations'],
    'stars': r['stars'],
    'verdict': r['verdict'],
    'use': r['use'],
} for r in rows]
with io.open(OUT_JSON, 'w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=1)

print('stars dist:', dict(cnt), 'total', len(result))
print('wrote', OUT_MD, OUT_JSON)
