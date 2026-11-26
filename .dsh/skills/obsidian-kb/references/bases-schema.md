# Obsidian 1.15.1 Bases（数据库）文件格式（本机实测 + 源码核对）

`.base` 是 YAML 文件。以下键来自 Obsidian 1.15.1 内置 Bases 解析器源码（`obsidian.asar`）与本库实际可用文件。

## 顶层键

```yaml
filters:      # 全局筛选（所有视图共用）
formulas:     # 公式属性定义
properties:   # 属性显示名等配置
summaries:    # 自定义汇总公式
views:        # 视图列表（必需才有内容）
display:      # 显示选项（可选）
newItemFolder / newItemTemplate  # 可选
```

## filters

```yaml
filters:
  and:
    - 'file.ext == "md"'
    - 'file.hasTag("AI研究")'
    - not:
        - 'file.hasTag("术语")'
```
- 也可以是字符串或 `or:` / `not:` 对象，可任意嵌套。
- 常用函数：`file.hasTag("x")`、`file.inFolder("x")`、`file.hasLink("Note")`；文件属性 `file.name / file.ext / file.mtime …`；笔记属性可直接写 `category == "语义路由"` 或 `note.category`；公式 `formula.x`。
- 比较运算符：`== != > < >= <= && || !`；字符串用引号（外层 YAML 单引号、内层双引号最稳）。

## properties（显示名）

```yaml
properties:
  file.name:
    displayName: 笔记
  category:
    displayName: 方向
```
键可直接写笔记属性名（等价 `note.category`）、`file.*`、`formula.*`。

## views

```yaml
views:
  - type: table          # table | list | cards | kanban | map
    name: 全部笔记
    limit: 100           # 正整数；省略=不限制
    groupBy:
      property: category # 笔记属性名（可 note. 前缀）/ file.* / formula.*
      direction: ASC     # ASC | DESC
    groupOrder:          # 可选：手动分组顺序；null 代表无值分组；缺省显示全部分组
      - 语义路由
      - 时序预测
    filters:
      and:
        - 'type == "术语"'
    order:               # 列顺序
      - file.name
      - category
      - year
    sort:
      - property: file.name
        direction: ASC
    summaries:           # 列汇总（值为汇总公式名，如 Average/Sum）
      paper_count: Sum
```

### 视图专属设置（写在视图对象顶层，键名固定）

- table：`rowHeight`（`""` 默认 / `medium` / `tall` / `extra`）
- cards：`image`（属性名，如 `cover`）、`imageFit`（`""`=cover / `contain`）、`imageAspectRatio`（0.25–2.5，默认 1）、`cardSize`（50–800，默认 200）
- list：`markers`（`bullet`/`number`/`""`）、`indentProperties`、`separator`
- kanban：`groupBy` 必填 + `groupOrder` 控制列

### 注意

- 序列化时 Obsidian 会把笔记属性写成**去掉 `note.` 前缀**的形式（`note.age` → `age`），两种写法解析器都接受。
- 未知键不会报错，会被存进视图私有 data。
- 文件被 Obsidian 打开/调整后会被规范化重写（键顺序变化、去掉引号），属正常现象。
- 校验：`scripts/validate_vault.py` 会检查 `.base` 的 filters/views/type；最权威的验证还是在 Obsidian 中打开确认。

## 本库两个库的筛选语义

- `研究笔记数据库.base` → `file.hasTag("AI研究")`（6 篇文档；只有文档带此标签）。
- `图谱节点.base` → `file.hasTag("图谱节点")`（161 个节点；节点全部带此标签，其中 82 个术语另带 `术语` 标签）。
- 新增术语/节点时：打上 `图谱节点` 标签即自动入库；不要给文档之外的其他笔记打 `AI研究`。
