# -*- coding: utf-8 -*-
"""批量给图谱节点笔记插入 `## 注释` 小节（插在引言行之后，不动其他内容）。

用法:
  python apply_annotations.py --json annotations.json [--dir 图谱/<方向>] [--dry-run]

annotations.json:
  {"FrugalGPT": "该工作提出提示适配 + 语义缓存 + LLM 级联三段式降本框架……", ...}
键 = 文件名去 .md。默认扫描 图谱/ 下三个方向目录。
已有 `## 注释` 的文件会跳过，可安全重复执行。
"""
import argparse
import json
import os
import sys

VAULT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
if not os.path.isdir(os.path.join(VAULT, "图谱")):
    VAULT = os.getcwd()


def annotate(path, text):
    lines = open(path, encoding="utf-8").read().split("\n")
    if "## 注释" in text:
        return "skip: already annotated"
    h1 = -1
    quote = -1
    for i, line in enumerate(lines):
        if h1 < 0 and line.startswith("# "):
            h1 = i
        if quote < 0 and line.startswith("> **"):
            quote = i
    anchor = quote if quote >= 0 else h1
    if anchor < 0:
        return "no anchor"
    insert = ["", "## 注释", "", text.strip(), ""]
    new_lines = lines[: anchor + 1] + insert + lines[anchor + 1:]
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(new_lines))
    return "ok"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", required=True)
    ap.add_argument("--dir", default=None)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    data = json.load(open(args.json, encoding="utf-8"))
    dirs = [args.dir] if args.dir else [os.path.join(VAULT, "图谱", d) for d in ("语义路由", "时序预测", "异常检测")]
    done, skipped, missing = [], [], []
    for d in dirs:
        if not os.path.isdir(d):
            continue
        for f in sorted(os.listdir(d)):
            if not f.endswith(".md"):
                continue
            stem = f[:-3]
            if stem not in data:
                missing.append(stem)
                continue
            path = os.path.join(d, f)
            if args.dry_run:
                print("[dry] would annotate:", f)
                done.append(stem)
                continue
            res = annotate(path, data[stem])
            if res == "ok":
                done.append(stem)
            else:
                skipped.append((stem, res))
    print(json.dumps({"annotated": len(done), "skipped": skipped,
                      "missing_annotations": len(missing), "missing": missing[:20]},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
