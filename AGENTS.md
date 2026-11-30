# 项目记忆：inline review Obsidian 知识库

> **权威项目记忆已迁移到跨项目记忆库**：`C:\Users\BTPA\.memory\projects\inline-review-obsidian-kb.md`（salience 1，任何 session 自动加载）。
> 本文件只是入口：保留红线速查与快速索引；形态、命令、历史教训以记忆库页为准。
> 处理本库任务前，先加载 skill **`obsidian-kb`**。

## 红线（速查）

1. Obsidian 开着时不做外部批量移动/重命名/删除；完成后立刻请用户 **Ctrl+R** 重载，否则文件树出现幽灵条目。
2. 不手改 6 篇研究笔记的正文、标题、frontmatter；双链用 `link_first.py` 纯插入。
3. 文件名全局唯一；根目录 0 字节 `.md` 是断链占位，发现即删。
4. 目录层级已定稿：`图谱/<方向>/关键词|术语/`、`图谱/通用/术语/`；不改回 `条目/`。
5. 批量改动先 `snapshot.py --create`，改完 `validate_vault.py` 0 错误再汇报。

## 快速索引

- 位置：`C:\Users\BTPA\Documents\Obsidian Vault\inline review`
- 入口：`00_研究笔记总览.md`、`图谱/00_图谱索引.md`、两个 `.base`
- 记忆库页：`C:\Users\BTPA\.memory\projects\inline-review-obsidian-kb.md`
- 校验/快照/链接脚本：`.dsh/skills/obsidian-kb/scripts/`
- 远端：https://github.com/AIHICA-OSS/ai-research-notes（无本地 git，走 gh api；2026-11-27 起**全量**推送）
- 论文库：`论文PDF/`（104 篇 PDF，**已入 Git**）+ `00_论文清单.md` + `manifest.csv`

## 汇报

中文；先结论后证据（校验输出、计数、0 断链/0 重名）。
