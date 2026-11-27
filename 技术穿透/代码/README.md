# 技术穿透报告 · 复现代码

三篇报告（[[语义路由篇]] · [[时序预测篇]] · [[异常检测篇]]）的 5.9 节数据都从 arXiv HTML 版本提取，提取与核对脚本在本目录。只依赖 Python 标准库。

## 脚本

| 脚本 | 用途 | 用法 |
| :--- | :--- | :--- |
| `fetch_arxiv_html.py` | 下载 arXiv HTML 版本并压平成纯文本（含 ar5iv 回退、可选 CA 证书） | `python fetch_arxiv_html.py 2510.15821` |
| `parse_catch_table2.py` | 从 CATCH 论文文本里重建 Table 2（18 数据集 × Aff-F/A-R），逐行对比最强基线 | `python parse_catch_table2.py 2410.12261.txt out.json` |

## 相关论文 ID

- 语义路由：`2603.04444`（vLLM Semantic Router）、`2510.08731`（When to Reason，MMLU-Pro 实测出处）
- 时序预测：`2510.15821`（Chronos-2）
- 异常检测：`2410.12261`（CATCH）

## 模型侧实现（官方入口，按各仓库 README 为准）

- vLLM Semantic Router：`vllm-project/semantic-router`（GitHub）+ `llm-semantic-router`（Hugging Face）
- Chronos-2：`amazon-science/chronos-forecasting`，Hugging Face 权重 `amazon/chronos-2`
- CATCH：`decisionintelligence/CATCH`

## 注意

- 若网络有 TLS 拦截，`fetch_arxiv_html.py` 需传 `--cafile`（导出受信任根证书 PEM）。
- 5.9 的表格数字以脚本输出与论文原文为准；论文更新版本后重跑一遍再引用。
