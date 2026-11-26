# -*- coding: utf-8 -*-
"""把文档中每个目标词（图谱节点名/术语名，可带别名与手动变体）第一次“纯文本”出现处包成双链。

用法:
  python link_first.py --doc <doc.md> --targets <targets.json> --report <report.json> [--dry-run]

targets.json:
  [{"target": "FrugalGPT", "aliases": ["FrugalGPT（TMLR 2024）"]}, ...]

规则（这些规则是为 Obsidian 知识库验证过的，改动前先读 references/obsidian-pitfalls.md）:
- 跳过 frontmatter / 代码块 / 标题行 / 含 $$ 的公式行；
- 跳过已存在的 [[...]]、[..](..)、行内代码、行内公式、HTML 标签内部；
- 每个 target 在整篇文档中只插入一次（若文档已有指向同一文件的双链则跳过）；
- 匹配到 alias/变体时用 [[target|原文]] 保留原文字；
- 只插入、不改动其他字符；脚本自检标题与 frontmatter 未被改动、无嵌套链接。
"""
import argparse
import json
import os
import re
import sys

MD_LINK = re.compile(r"!?\[\[[^\]]*\]\]")
LINK = re.compile(r"\[[^\]]*\]\([^)]*\)")
CODE = re.compile(r"`[^`]*`")
MATH = re.compile(r"\$[^$\n]*\$")
HTML = re.compile(r"<[^>]+>")
WIKI = re.compile(r"!?\[\[([^\]]+)\]\]")
HEAD = re.compile(r"^#{1,6}\s")


def is_word_char(ch):
    return ch.isascii() and (ch.isalnum() or ch == "_")


def boundary_ok(text, i, variant):
    before = text[i - 1] if i > 0 else ""
    after = text[i + len(variant)] if i + len(variant) < len(text) else ""
    if variant[0].isascii() and is_word_char(variant[0]):
        if before and (is_word_char(before) or before in "-+.#"):
            return False
    if variant[-1].isascii() and is_word_char(variant[-1]):
        if after and (is_word_char(after) or after in "-+.#"):
            return False
    return True


def spans_for(line):
    spans = []
    for rx in (MD_LINK, LINK, CODE, MATH, HTML):
        for m in rx.finditer(line):
            spans.append((m.start(), m.end()))
    return spans


def inside(spans, i):
    for s, e in spans:
        if s <= i < e:
            return True
    return False


def unlink(text):
    def repl(m):
        inner = m.group(1)
        return inner.split("|", 1)[1] if "|" in inner else inner
    return WIKI.sub(repl, text)


def load_targets(path):
    data = json.load(open(path, encoding="utf-8"))
    out = []
    for item in data:
        if isinstance(item, str):
            item = {"target": item, "aliases": []}
        target = item["target"].strip()
        if not target:
            continue
        variants = [target]
        for a in item.get("aliases") or []:
            a = (a or "").strip()
            if a and a != target and a not in variants:
                variants.append(a)
        out.append({"target": target, "variants": variants, "done": False})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--doc", required=True)
    ap.add_argument("--targets", required=True)
    ap.add_argument("--report", required=True)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    path = args.doc
    raw = open(path, encoding="utf-8").read()
    lines = raw.split("\n")
    targets = load_targets(args.targets)

    existing = set()
    for m in WIKI.finditer(raw):
        inner = m.group(1).split("|")[0].split("#")[0].strip()
        existing.add(inner)
    for t in targets:
        if t["target"] in existing:
            t["done"] = True

    forbidden = set()
    fm_end = -1
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                fm_end = i
                forbidden.update(range(0, i + 1))
                break
    in_code = False
    for i, line in enumerate(lines):
        if i in forbidden:
            continue
        st = line.strip()
        if st.startswith("```"):
            forbidden.add(i)
            in_code = not in_code
            continue
        if in_code:
            forbidden.add(i)
            continue
        if HEAD.match(line):
            forbidden.add(i)
            continue
        if "$$" in st:
            forbidden.add(i)

    original_headings = [ln for ln in lines if HEAD.match(ln)]
    fm_block = lines[: fm_end + 1] if fm_end >= 0 else []

    report = {"doc": os.path.basename(path), "linked": [], "not_found": [], "new_len": 0}
    for i, line in enumerate(lines):
        if i in forbidden or not line:
            continue
        spans = spans_for(line)
        res = []
        pos = 0
        while pos < len(line):
            best = None
            for t in targets:
                if t["done"]:
                    continue
                for v in t["variants"]:
                    if line.startswith(v, pos) and boundary_ok(line, pos, v):
                        if best is None or len(v) > len(best[1]):
                            best = (t, v)
            if best is None or inside(spans, pos):
                res.append(line[pos])
                pos += 1
                continue
            t, v = best
            if v == t["target"]:
                res.append("[[" + t["target"] + "]]")
                report["linked"].append({"target": t["target"], "line": i + 1})
            else:
                res.append("[[" + t["target"] + "|" + v + "]]")
                report["linked"].append({"target": t["target"], "variant": v, "line": i + 1})
            t["done"] = True
            pos += len(v)
        new_line = "".join(res)
        if new_line != line:
            lines[i] = new_line

    new_raw = "\n".join(lines)
    report["not_found"] = [t["target"] for t in targets if not t["done"]]
    report["new_len"] = len(new_raw)

    problems = []
    if [ln for ln in lines if HEAD.match(ln)] != original_headings:
        problems.append("headings changed")
    if fm_block and lines[: len(fm_block)] != fm_block:
        problems.append("frontmatter changed")
    if re.search(r"\[\[[^\]]*\[\[", new_raw):
        problems.append("nested wikilink")
    if unlink(new_raw) != unlink(raw):
        problems.append("content differs beyond inserted links")
    report["problems"] = problems

    if not args.dry_run:
        if problems:
            print("ABORT: ", problems, file=sys.stderr)
            json.dump(report, open(args.report, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            sys.exit(2)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(new_raw)
    json.dump(report, open(args.report, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({"doc": report["doc"], "linked": len(report["linked"]),
                      "not_found": len(report["not_found"]), "problems": problems},
                     ensure_ascii=False))
    for item in report["linked"]:
        print("  LINKED: %s%s (line %d)" % (item["target"],
                                            (" <= " + item["variant"]) if "variant" in item else "",
                                            item["line"]))
    if report["not_found"]:
        print("  NOT_FOUND:", ", ".join(report["not_found"]))


if __name__ == "__main__":
    main()
