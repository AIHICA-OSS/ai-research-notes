# 本库地图（inline review Obsidian 知识库）

> 位置：`C:\Users\BTPA\Documents\Obsidian Vault\inline review`（它是父级 `Obsidian Vault` 里嵌套的一个独立 vault）
> 远端：https://github.com/AIHICA-OSS/ai-research-notes （public，main；用 gh CLI 的 GitHub API 上传，本机未装 git）
> 环境：Obsidian 1.15.1（zh-CN，黑暗主题）、Windows、无 git 仓库；DSH 桌面 profile 常驻。
> 主题：**语义路由 / 时序预测 / 异常检测** 三个 AI 方向，6 篇中文深度综述 + 时间线图。

## 目录结构（2026-11-26 定稿）

```
inline review/
├─ 00_研究笔记总览.md            # 首页：内嵌数据库、按方向速览、属性字典、新增约定
├─ README.md                     # 合集说明（文件清单/阅读建议/入口链接）
├─ 研究笔记数据库.base            # 文档库：6 篇研究笔记（filter: tag AI研究）
├─ 图谱节点.base                 # 节点库：173 个图谱节点（filter: tag 图谱节点）
├─ images/                       # 3 张时间线 PNG
├─ 01..06_*.md                   # 6 篇研究笔记（用户会在线编辑，勿手改正文）
├─ 论文PDF/                      # 104 篇论文 PDF（按方向分目录，已入 Git）
│  ├─ 00_论文清单.md             # 112 条引用清单（104 篇已下载；用户明确：节点不要连接它）
│  └─ manifest.csv               # 论文元数据：direction/year/title/arxiv_id/local_file/original_url/status
└─ 图谱/
   ├─ 00_图谱索引.md             # 唯一索引：85 子项目 + 85 术语，按方向分章
   ├─ 语义路由/ 关键词(30) 术语(22)
   ├─ 时序预测/ 关键词(26) 术语(22)
   ├─ 异常检测/ 关键词(23) 术语(22)
   └─ 通用/术语(16)              # 跨方向通用术语（LLM/Transformer/MoE/RAG/…）
```

计数：图谱 **173 个节点** = 88 关键词（图谱单元） + 85 术语；另有 6 篇文档、索引、总览、README。全库 235 个 `.md`（含 `技术穿透/`、`论文PDF/00_论文清单.md` 等）。
标签：`#图谱节点` 173 个；`#术语` 85 个；`#AI研究` 6 个。

## 六篇文档

| 文件 | 方向 | 类型 | 代码锚点数量 |
|---|---|---|---|
| 01_语义路由_技术概括介绍.md | 语义路由 | 技术概览 | 51 内链（含 20 节点 + 31 术语） |
| 02_语义路由_前沿论文与技术.md | 语义路由 | 前沿论文 | 45（20 + 25） |
| 03_时序预测_技术概括介绍.md | 时序预测 | 技术概览 | 42（14 + 28） |
| 04_时序预测_前沿论文与技术.md | 时序预测 | 前沿论文 | 35（17 + 18） |
| 05_异常检测_技术概括介绍.md | 异常检测 | 技术概览 | 48（21 + 27） |
| 06_异常检测_前沿论文与技术.md | 异常检测 | 前沿论文 | 39（18 + 21） |

6 篇共 318 个双链（136 节点 + 170 术语 + 12 个其他：文档/图片），全部按“每篇每目标一次”插入，内容与插入前逐字一致（只是包了 `[[...]]`）。

## frontmatter 规范

**文档（6 篇）**：
```yaml
aliases: [...]            # 英文/简称
category: 语义路由 | 时序预测 | 异常检测
kind: 技术概览 | 前沿论文
period: "2023–2026"      # 覆盖年份
paper_count: 13           # 仅前沿论文
summary: "一句话"
related: "[[配对文档]]"
cover: "[[images/xxx.png]]"
updated: 2026-11-26
tags: [AI研究, <方向>, <类型>]
```

**图谱单元（关键词/）**：`aliases, type(论文|模型|技术路线|基准|工具), category, year, venue, docs:[[概览文档],[前沿文档]], related, tags:[图谱节点, 方向]`
**术语（术语/）**：`aliases, type: 术语, category(方向|通用), docs, related, tags:[图谱节点, 术语, 方向]`

## 数据库（.base）要点

- `研究笔记数据库.base`：`filters: and [file.ext=="md", file.hasTag("AI研究")]`；5 视图：全部笔记 / 按方向分组 / 前沿论文速览 / 时间线画廊(cards) / 阅读清单(list)。
- `图谱节点.base`：`filters: and [file.ext=="md", file.hasTag("图谱节点")]`；5 视图：全部节点 / 按类型分组(论文/模型/技术路线/基准/工具/术语) / 按方向分组 / 术语词典(type==术语) / 子项目清单(type!=术语)。
- 其余 schema 见 `references/bases-schema.md`。

## 链接约定

- **只用 basename 双链**：`[[FrugalGPT]]`、`[[术语名|显示文字]]`。Obsidian 按唯一文件名解析，所以移动文件夹不影响链接。
- 全局文件名唯一（0 重名）；重名会导致点击歧义。
- 锚点：`[[文档#标题原文]]`，标题文本必须精确匹配（含编号/emoji）。加链接时**绝不修改标题**。
- 每篇文档每个目标只插一次；插入用 `scripts/link_first.py`，不要手写。
- 文档正文优先用“第一次出现处”内联链接；表格内允许，但不要嵌套链接。

## 论文 PDF 库与节点连接
- `论文PDF/<方向>/*.pdf`：104 篇本地论文（语义路由 24 / 时序预测 37 / 异常检测 43），命名 `年份_短标题__来源编号.pdf`；**PDF 已入 Git**（2026-11-27 全量推送）。
- `论文PDF/00_论文清单.md`：全量清单（112 条引用，104 篇已下载），带 `AI研究`/`论文` 标签；`论文PDF/manifest.csv` 是机器可读元数据（`local_file` 是精确相对路径）。
- 节点末尾的 `## 本地论文 PDF` 小节：格式 `- [[论文PDF/<方向>/<文件名>|<年份> · <短标题>]]`；当前 76/88 个关键词节点已连（95/104 篇 PDF 被引用）。
- **用户明确要求：不连接论文清单** —— 节点里不要链接 `00_论文清单.md`，也不要修改清单/manifest/PDF；连接一律直连 PDF 文件。
- 匹配依据优先级：节点正文中的 arXiv ID（`arxiv.org/(abs|pdf|html)/` / `arXiv:`）→ 精确 URL（去尾 `/`、忽略 http/https）→ 节点名与标题强前缀（仅唯一时）。宁缺勿错，未命中的节点保持原样。
- 临时映射/验收产物在 `.dsh-work/task-pdf-links/`（mapping JSON、baseline 副本、validate_result.py）。

## 工具与命令

- Python：`C:\Users\BTPA\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`（3.12，无 PyYAML；需要时用代理 `127.0.0.1:7897` pip 安装或解包纯 Python `yaml/`）。
- 校验：`python .dsh/skills/obsidian-kb/scripts/validate_vault.py`
- 快照：`python .dsh/skills/obsidian-kb/scripts/snapshot.py --create --note "..."`（恢复 `--restore <时间戳>`）
- 内联链接：`python .../scripts/link_first.py --doc <doc> --targets <json> --report <json>`
- 批量注释：`python .../scripts/apply_annotations.py --json <json> --dir 图谱/<方向>`

## 历史与决策记录

- **2026-11-26**：知识库从“6 篇文档 + 3 张图”扩展为：79 个图谱单元（论文/模型/路线/基准/工具）+ 82 条技术术语注释 + 2 个 Bases；6 篇文档内联可点击。
- **2026-11-27**：补链与元数据清理后新增 9 页（6 关键词 + 3 术语）：图谱 170 节点（85 + 85），6 篇文档内联 315 个双链；`docs:` 与正文双向一致（forward 31 为 blocked 缺口，reverse 0）。
- **2026-11-30**：语义路由补 3 篇（IRT-Router / CARROT / OrcaRouter）——PDF 入库（101→104，清单 21→24 篇）、各建关键词节点、价值分级 4★×3（引用 90/68/1）、02 笔记扩为 16 篇；图谱 173 节点（88 + 85），6 篇文档内联 318 个双链，校验 0 错误。`技术穿透/语义路由篇.md` 第四节同步重构为「六篇横览 + 逐篇拆解」。
- 术语最初是独立 `术语/` 分支，后与 `图谱/` 合并成单分支；布局经用户确认：`图谱/<方向>/关键词/`（图谱单元）+ `图谱/<方向>/术语/`（术语），通用术语在 `图谱/通用/术语/`。
- 教训：曾把图谱单元放进 `图谱/<方向>/条目/`，用户不接受；曾误把 79 个单元摊在方向根目录，用户要求独立 `关键词/` 文件夹。**当前布局是用户确认的最终版本，不要再改目录层级。**
- 事故：在 Obsidian 运行时批量移动文件 → 文件树出现“幽灵条目”、链接打不开；修法是让用户按 Ctrl+R 重载。详见 `references/obsidian-pitfalls.md`。
- 6 篇文档里用户会自己在线编辑（改表格、删图等）；只允许脚本做纯插入，绝不重写正文。
