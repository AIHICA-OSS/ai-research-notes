---
name: obsidian-kb
description: Use when maintaining this Obsidian knowledge base (the "inline review" vault)：调整/新增图谱单元（关键词）、技术术语注释、Bases 数据库（.base）、研究笔记里的内联双链、批量移动/整理文件，或校验 vault 完整性（frontmatter、唯一文件名、双链、锚点、数据库）。该 skill 内含安全移动协议、接链/校验/快照脚本、frontmatter 与 .base schema、以及 Obsidian 1.15 缓存幽灵条目的处理办法。
---

# Obsidian 知识库维护（inline review vault）

本 skill 面向 `C:\Users\BTPA\Documents\Obsidian Vault\inline review` 这个 Obsidian vault：6 篇 AI 研究方向笔记 + 79 个图谱单元（`图谱/<方向>/关键词/`）+ 82 条术语注释（`图谱/<方向>/术语/` 与 `图谱/通用/术语/`）+ 2 个 Bases 数据库。

详细事实与规则在本 skill 的 base 目录下（`skill` 工具加载时会报告 base 目录路径；下表路径相对该目录）。

## 先读

| 内容 | 文件 |
|---|---|
| 目录结构、frontmatter 规范、计数、历史决策 | `references/vault-map.md` |
| Obsidian 缓存/幽灵条目/空占位/重载等坑 | `references/obsidian-pitfalls.md` |
| `.base`（Bases 数据库）YAML schema | `references/bases-schema.md` |
| 图谱单元 / 术语 笔记模板 | `templates/unit-note.md`、`templates/term-note.md` |

## 绝对红线（违反会破坏用户库）

1. **Obsidian 运行时不做外部批量移动/重命名/删除。** 要么先让用户退出 Obsidian，要么一次批量完成后立刻请用户按 **Ctrl+R** 重载；否则文件树会出现旧路径“幽灵条目”、双链未解析、点开报错。
2. **不手改 6 篇研究笔记的正文/标题/frontmatter。** 需要让文中子项目/术语可点击时，用 `scripts/link_first.py` 做纯插入；用户可能正在 Obsidian 里编辑。
3. **文件名全局唯一**（basename 唯一）。重名会导致点击歧义/空占位。
4. **不点击/不创建未解析链接**；发现根目录 0 字节 `.md` 立即删除（那是 Obsidian 点击断链生成的占位）。
5. 批量改动前先 `scripts/snapshot.py --create`，改完运行 `scripts/validate_vault.py`，把结果如实汇报给用户。
6. 当前目录层级是用户确认的最终版：`图谱/<方向>/关键词|术语/`、`图谱/通用/术语/`。不要再改成 `条目/`、不要把单元摊在方向根目录。

## 标准工作流

```
1) 现状核对
   python <base>/scripts/validate_vault.py            # 0 错才算健康
   读 references/vault-map.md（如计数/结构不清楚）
2) 改前快照（批量改动/移动/重命名时必做）
   python <base>/scripts/snapshot.py --create --note "变更说明"
3) 变更（优先脚本，最小 diff）
   - 文档内联链接:  scripts/link_first.py --doc <doc> --targets <json> --report <json>
   - 节点加注释:    scripts/apply_annotations.py --json <json> --dir 图谱/<方向>
   - 新建单元/术语: 复制 templates/，文件名唯一，frontmatter 齐全
   - 移动/重组:     先确认 Obsidian 已退出；保持 basename 不变则双链自动跟随
4) 校验
   python <base>/scripts/validate_vault.py
   期望：0 errors；重名/断链/锚点/计数全部通过
5) 让用户重载 Obsidian（如动过文件位置/数量），并汇报证据（文件数、链接数、校验输出）
```

## 当前结构与计数（会随内容增长，先以校验脚本为准）

- 170 个 `.md`：6 文档 + 79 关键词 + 82 术语 + 索引 + 总览 + README
- 6 篇文档内联双链 272 个：110 指向关键词、150 指向术语、12 个 frontmatter 内链；每篇每目标只一次
- `图谱节点.base`（161 行；type 分 论文/模型/技术路线/基准/工具/术语）、`研究笔记数据库.base`（6 行）
- 标签：`#图谱节点`=图谱成员、`#术语`=术语类型、`#AI研究`=文档库
- 索引：`图谱/00_图谱索引.md`（唯一索引）

## 常用脚本（都在 `scripts/`）

| 脚本 | 用途 |
|---|---|
| `validate_vault.py` | frontmatter 轻校验、唯一名、双链/锚点、.base、目录结构（纯标准库；有 PyYAML 时深校验） |
| `snapshot.py` | `--create` 快照到 `.dsh/snapshots/<时间戳>/`；`--list`；`--restore <时间戳>` 回滚 |
| `link_first.py` | 目标词首次出现处插入双链（跳过标题/代码/公式/已有链接，自带未改动自检） |
| `apply_annotations.py` | 批量给图谱节点插入 `## 注释`（引言行之后，幂等） |

Python 路径：`C:\Users\BTPA\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`（3.12；无 PyYAML 时轻校验仍可用）。

## 多 subagent 批量任务的约定

- 用共享任务板：每个方向/文档对建一个 task，写明 `write_scopes`（例如 `图谱/语义路由/关键词/`、`01_…md`），subagent 认领后只写自己的 scope。
- 同一文档同一时间只允许一个 agent 修改；不同方向互不越界。
- 批次结束由 lead 统一跑 `validate_vault.py` + 抽查哈希，再向用户汇报。

## 验收标准

- `validate_vault.py` 退出码 0；无重名、无断链、无失效锚点。
- 6 篇文档哈希除“插入的双链”外不变（可用 `unlink(新)==unlink(旧)` 对比；link_first 内置该自检）。
- 两个 `.base` 能在 Obsidian 打开（用户打开后 Obsidian 会规范化重写，属正常）。
- 移动过文件时，明确告知用户“请 Ctrl+R 重载 Obsidian”。

## 出现问题时

- 文件树有旧路径幽灵条目/链接打不开 → 见 `references/obsidian-pitfalls.md` §1，让用户重载；仍不行则 `snapshot.py --restore <时间戳>` 回滚。
- 根目录冒出 0 字节同名笔记 → 删除；检查是否有重名。
- 用户实时编辑的文档被影响 → 用快照恢复该文件，并在下一轮只做插入式修改。
