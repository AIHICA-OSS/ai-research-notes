# Obsidian 相关坑（本库实战总结）

## 1. 绝不在 Obsidian 运行时“外部批量移动/重命名/删除”文件

**现象**：用脚本移动了 161 个笔记后，Obsidian 文件树里出现大量**同一文件的旧路径幽灵条目**（点开报错/打不开），同时新路径也存在；文档里的双链显示为未解析，点击会在仓库根目录生成 0 字节空笔记。

**原因**：Obsidian 的文件监听对批量外部移动只处理了部分事件，内存索引里残留旧路径。索引只在内存里，重启/重载才重建。

**正确做法**：
1. 批量移动前先让用户**退出 Obsidian**（最稳），或在移动完成后立刻请用户按 **Ctrl+R** 重载（等价命令：Ctrl+P → “重新加载应用 / Reload app without saving”）。
2. 移动保持**文件名（basename）不变**：Obsidian 双链按文件名解析，移动文件夹不会断链。
3. 移动后运行 `scripts/validate_vault.py`，确认 0 重名、0 断链。
4. 重载前不要相信文件树、不要点任何链接。

**重载后仍未消失**：让用户彻底退出 Obsidian 再打开（托盘 → 退出）；仍异常时用 `scripts/snapshot.py --restore <时间戳>` 回滚。

## 2. 点击“未解析链接”会生成 0 字节空笔记

Obsidian 点击指向不存在文件的 `[[X]]` 会新建 `X.md`（默认在仓库根目录）。这些空文件会**抢占同名链接**，造成“点开是空白”。
- 处理：立即删除所有 0 字节 `.md`（`Get-ChildItem -Recurse -Filter *.md | Where Length -eq 0`）。
- 预防：不要让用户点灰色链接；修复链接后让用户重载。

## 3. 文件名必须全局唯一

`[[Token]]` 若同时存在根目录 `Token.md` 和 `图谱/通用/术语/Token.md`，点击可能命中空文件。任何重名都会造成歧义；`validate_vault.py` 会把重名报错。

## 4. 标题锚点

`[[文档#2. 六大核心技术路线深度拆解]]` 依赖标题原文（含编号）。给文档加内联链接时**禁止修改任何标题行**（`^#{1,6} `）。`validate_vault.py` 会校验所有 `#锚点` 是否存在。

## 5. 内联链接只做“纯插入”

用 `scripts/link_first.py`：
- 跳过 frontmatter、代码块、标题行、含 `$$` 的公式行、已有 `[[...]]`/[..](..)/行内代码/行内公式；
- 每个目标每篇文档只插一次；匹配到别名时输出 `[[目标|原文]]` 保留原文字；
- 自带自检：标题/frontmatter 未变、无嵌套、`unlink(新)==unlink(旧)`。
不要手写或整篇重写文档；用户可能正在 Obsidian 里编辑同一篇。

## 6. 用户在线编辑文档

6 篇研究笔记会被用户实时编辑（改表格、删图）。改动前后检查 mtime/哈希；只做脚本化插入；不要“顺手格式化”。

## 7. Windows / Shell 环境坑

- 本会话 shell 是 **Windows PowerShell 5.1**：`Get-Content` 默认按 ANSI 解码 UTF-8 文件会变乱码；必须 `-Encoding UTF8`，或改用 Python 的 `open(..., encoding="utf-8")`。
- 写文件用 Python `newline="\n"`、UTF-8 无 BOM；PowerShell `Set-Content` 默认可能带 BOM/CRLF，不要用来改 Markdown 正文。
- 文件名禁用 `\ / : * ? " < > |`；中文、括号、`+`、`、` 都合法。
- 无 PyYAML 时：可用 `pip install --proxy http://127.0.0.1:7897 --target .libs pyyaml`，或下载 wheel 解包其中的纯 Python `yaml/` 目录（`_yaml*.pyd` 可忽略，PyYAML 会回退纯 Python 实现）。

## 8. .base 文件

- 只有 Obsidian 会“校验并重写” .base；手改后可在 Obsidian 里打开验证（用户打开/调整视图后 Obsidian 会规范化重写，说明解析成功）。
- 未知顶层键会被忽略；视图 `type` 必须是 `table/list/cards/kanban/map`；`groupBy` 的 `direction` 必须是 `ASC`/`DESC`；`limit` 必须 > 0。
- 详细 schema 见 `references/bases-schema.md`。

## 9. 报告与沟通

- 用户用中文；汇报要给**证据**（文件数、链接数、0 断链、0 重名、校验命令输出）。
- 任何“移动/删除/重命名”都要先说明影响，并在之后提醒重载 Obsidian。
