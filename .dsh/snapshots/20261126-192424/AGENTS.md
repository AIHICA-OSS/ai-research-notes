# 项目记忆：inline review Obsidian 知识库

> 这是本 vault 的持久项目记忆（每次新会话自动加载）。处理本库任务前，先加载 skill **`obsidian-kb`**，其中含详细地图、脚本、schema 与坑。
> 用户语言：中文；汇报要给证据（校验输出、文件数、0 断链）。

## 项目是什么

- 位置：`C:\Users\BTPA\Documents\Obsidian Vault\inline review`（父级 `Obsidian Vault` 中嵌套的独立 vault）。
- 内容：**语义路由 / 时序预测 / 异常检测** 三个 AI 方向的 6 篇中文深度笔记（概览 + 前沿论文各 3 篇）、3 张时间线图、79 个图谱单元（`图谱/<方向>/关键词/`）、82 条技术术语注释（`图谱/<方向>/术语/`、`图谱/通用/术语/`）、2 个 Bases 数据库、1 个合并索引。
- 使用方式：用户在 Obsidian 1.15.1（zh-CN）里阅读/点击/编辑；6 篇研究笔记是主要阅读面，正文内联了大量可点击双链。
- **远端仓库**：https://github.com/AIHICA-OSS/ai-research-notes（public，main 单提交）。本机**没有安装 git**，也没有本地 `.git`；本次用 GitHub CLI（`C:\Program Files\GitHub CLI\gh.exe`，账号 AIHICA-OSS）走 GitHub API（blob→tree→commit→ref）直接上传。后续如果要本地版本管理，先装 Git for Windows；否则继续用 gh api 增量更新。上传时排除 `.dsh/snapshots/`、`.obsidian/workspace.json`、`.DS_Store`（已写入 `.gitignore`）。

## 红线（违反会弄坏用户库）

1. **Obsidian 开着时不做外部批量移动/重命名/删除。** 必须先说明并让用户退出 Obsidian；或批量完成后立刻请用户按 **Ctrl+R** 重载。否则文件树出现旧路径幽灵条目、链接未解析、点开报错。
2. **不手改 6 篇研究笔记的正文、标题、frontmatter。** 用户会在线编辑；需要可点击链接时用 `skill obsidian-kb` 里的 `scripts/link_first.py` 做纯插入。
3. **文件名全局唯一**；不点未解析链接；根目录 0 字节 `.md` 是点击断链产生的占位，发现即删。
4. 目录层级已是用户确认的最终版：`图谱/<方向>/关键词|术语/`、`图谱/通用/术语/`；不要再改成 `条目/` 或把单元摊在方向根目录。
5. 批量改动前先 `snapshot.py --create`，改完跑 `validate_vault.py`，0 错误再汇报。

## 当前形态（2026-11-26 定稿，内容增长后以校验脚本为准）

- 170 个 `.md` = 6 文档 + 79 关键词 + 82 术语 + `图谱/00_图谱索引.md` + `00_研究笔记总览.md` + `README.md`
- 6 篇文档内联双链 272 个（110 节点 + 150 术语 + 12 frontmatter），每篇每目标只插一次，正文逐字未改
- `图谱节点.base` 161 行（type: 论文/模型/技术路线/基准/工具/术语）；`研究笔记数据库.base` 6 行
- 标签：`#图谱节点`（161，图谱成员）、`#术语`（82）、`#AI研究`（6 篇文档）
- 关键入口：`00_研究笔记总览.md`（首页）、`图谱/00_图谱索引.md`（索引）、两个 `.base`

## 工具与命令（细节见 skill `obsidian-kb`）

- 校验：`python .dsh/skills/obsidian-kb/scripts/validate_vault.py`
- 快照/回滚：`.../snapshot.py --create|--list|--restore <时间戳>`（快照在 `.dsh/snapshots/`）
- 内联链接：`.../link_first.py --doc <doc> --targets <json> --report <json>`
- Python：`C:\Users\BTPA\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`
- PowerShell 是 5.1：读 UTF-8 文件必须 `-Encoding UTF8`，改文件用 Python UTF-8 写入，不要用 `Set-Content` 改 Markdown。

## 历史教训（重要）

- 2026-11-26：在 Obsidian 运行时脚本批量移动 161 个文件 → 文件树幽灵条目、链接打不开；修法 = 请用户 Ctrl+R 重载 + 删除点击产生的 0 字节占位。
- 目录布局改过两轮（`条目/` → 摊平 → 最终 `关键词/`+`术语/`）；最终版是用户明确要求，不要回退。
- 用户偏好：批量工作派 subagent 分片（任务板 + 写域隔离），但移动/重组这类高危操作必须由 lead 收口并提醒重载 Obsidian。
- 合并前旧结构备份曾在 `.dsh-work/backup`（已清理）；现在用 `.dsh/snapshots/` 存基线快照。

## 汇报要求

- 用中文；先给结论再给证据（校验输出、计数、0 断链/0 重名）。
- 有移动/删除时，结尾必须提醒用户重载 Obsidian（Ctrl+R），并给出回滚办法。
- 不确定的事项先问，不要擅自改目录层级或批量重写文档。
