# -*- coding: utf-8 -*-
"""Obsidian 知识库校验工具：frontmatter、唯一文件名、双链、标题锚点、.base、目录结构。

用法:
  python validate_vault.py [--vault <path>] [--json] [--no-structure]

退出码 0 = 全部通过；1 = 有错误。纯标准库实现，不依赖 PyYAML
（若环境里恰好有 PyYAML，会额外做一次完整 YAML 解析）。
"""
import argparse
import json
import os
import re
import sys
import unicodedata

WIKI = re.compile(r"(!?)\[\[([^\]]+)\]\]")
HEAD = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.M)
KEY = re.compile(r"^([A-Za-z0-9_][A-Za-z0-9_\- .\u4e00-\u9fff]*):")
INVALID = re.compile(r'[\\/:*?"<>|]')
DIRS = ["语义路由", "时序预测", "异常检测"]
DOC_FILES = [
    "01_语义路由_技术概括介绍.md", "02_语义路由_前沿论文与技术.md",
    "03_时序预测_技术概括介绍.md", "04_时序预测_前沿论文与技术.md",
    "05_异常检测_技术概括介绍.md", "06_异常检测_前沿论文与技术.md",
]


def walk(vault, ext):
    out = {}
    for root, dirs, files in os.walk(vault):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for f in files:
            if f.endswith(ext):
                p = os.path.join(root, f)
                rel = os.path.relpath(p, vault).replace(os.sep, "/")
                out[rel] = p
    return out


def normalize(s):
    return unicodedata.normalize("NFC", s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vault", default=os.getcwd())
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--no-structure", action="store_true")
    args = ap.parse_args()
    vault = os.path.abspath(args.vault)
    errors, warnings = [], []

    md, bases = walk(vault, ".md"), walk(vault, ".base")
    text_cache = {}

    def read(rel):
        if rel not in text_cache:
            text_cache[rel] = open(md[rel], encoding="utf-8").read()
        return text_cache[rel]

    # 1) filenames
    for rel in list(md) + list(bases):
        stem = os.path.splitext(os.path.basename(rel))[0]
        if INVALID.search(stem):
            errors.append("非法文件名字符: " + rel)
    basenames = {}
    for rel in md:
        basenames.setdefault(os.path.splitext(os.path.basename(rel))[0], []).append(rel)
    for stem, rels in basenames.items():
        if len(rels) > 1:
            errors.append("重名笔记（会导致点击歧义）: %s -> %s" % (stem, rels))

    # 2) frontmatter light check
    try:
        import yaml  # noqa: F401
        has_yaml = True
    except Exception:  # noqa: BLE001
        has_yaml = False
    for rel in md:
        text = read(rel)
        if not text.startswith("---\n"):
            if rel not in ("README.md", "AGENTS.md", "CLAUDE.md", "AGENTS.local.md", "CLAUDE.local.md"):
                warnings.append("无 frontmatter: " + rel)
            continue
        end = text.find("\n---\n", 4)
        if end < 0:
            errors.append("frontmatter 未闭合: " + rel)
            continue
        fm = text[4:end]
        if "\t" in fm:
            errors.append("frontmatter 含 Tab: " + rel)
        keys = {}
        for line in fm.split("\n"):
            m = KEY.match(line)
            if not m:
                continue
            k = m.group(1).strip()
            keys[k] = keys.get(k, 0) + 1
            if keys[k] > 1:
                errors.append("frontmatter 重复键 %s: %s" % (k, rel))
        if has_yaml:
            try:
                yaml.safe_load(fm)
            except Exception as e:  # noqa: BLE001
                errors.append("frontmatter YAML 解析失败: %s: %s" % (rel, e))

    # 3) links + anchors
    headings = {}
    for rel in md:
        headings[rel] = set(h.strip() for h in HEAD.findall(read(rel)))

    def resolve(target):
        target = target.strip()
        if target in md or target in bases or target in text_cache:
            return target
        stem = os.path.splitext(target)[0]
        if stem in basenames:
            return basenames[stem][0]
        p = os.path.join(vault, target.replace("/", os.sep))
        if os.path.isfile(p):
            return target
        if os.path.isfile(p + ".md"):
            return target + ".md"
        return None

    link_total = 0
    for rel in md:
        text = read(rel)
        if re.search(r"\[\[[^\]]*\[\[", text):
            errors.append("嵌套双链: " + rel)
        for m in WIKI.finditer(text):
            link_total += 1
            raw = m.group(2)
            target = raw.split("|")[0]
            if "#" in target:
                fpart, anchor = target.split("#", 1)
                anchor = anchor.strip()
                if not anchor.startswith("^"):
                    tgt = resolve(fpart) if fpart else rel
                    if tgt is None:
                        errors.append("锚点目标不存在: %s -> %s" % (rel, raw))
                    elif tgt in headings and anchor not in headings[tgt]:
                        errors.append("标题锚点不存在: %s -> %s" % (rel, raw))
                continue
            if resolve(target) is None:
                errors.append("断链: %s -> [[%s]]" % (rel, raw))

    # 4) bases light check
    for rel in bases:
        text = open(bases[rel], encoding="utf-8").read()
        if "\t" in text:
            errors.append(".base 含 Tab: " + rel)
        if not re.search(r"^filters:", text, re.M):
            warnings.append(".base 缺少 filters: " + rel)
        if not re.search(r"^views:", text, re.M):
            errors.append(".base 缺少 views: " + rel)
        for vt in re.findall(r"^\s*- type:\s*(\S+)", text, re.M):
            if vt not in ("table", "list", "cards", "kanban", "map"):
                errors.append(".base 未知视图类型 %s: %s" % (vt, rel))
        if has_yaml:
            try:
                yaml.safe_load(text)
            except Exception as e:  # noqa: BLE001
                errors.append(".base YAML 解析失败: %s: %s" % (rel, e))

    # 5) known structure (only when this vault matches the KB layout)
    structure = {}
    if not args.no_structure and os.path.isdir(os.path.join(vault, "图谱")):
        units = [r for r in md if "/关键词/" in "/" + r]
        terms = [r for r in md if "/术语/" in "/" + r]
        structure["units"] = len(units)
        structure["terms"] = len(terms)
        structure["docs"] = sum(1 for d in DOC_FILES if d in md)
        for d in DIRS:
            u = sum(1 for r in units if r.startswith("图谱/%s/" % d))
            t = sum(1 for r in terms if r.startswith("图谱/%s/" % d))
            structure[d] = {"units": u, "terms": t}
        if structure["docs"] != 6:
            errors.append("研究笔记应为 6 篇，实际 %d" % structure["docs"])
        if structure["units"] != 79:
            errors.append("关键词（图谱单元）应为 79 个，实际 %d" % structure["units"])
        if structure["terms"] != 82:
            errors.append("术语应为 82 个，实际 %d" % structure["terms"])
        for d in DIRS:
            if structure[d]["units"] == 0 or structure[d]["terms"] == 0:
                errors.append("方向 %s 缺少关键词或术语目录" % d)
        for rel in ("图谱/00_图谱索引.md", "00_研究笔记总览.md", "README.md"):
            if rel not in md:
                errors.append("缺少入口文件: " + rel)
        for base in ("研究笔记数据库.base", "图谱节点.base"):
            if base not in bases:
                errors.append("缺少数据库: " + base)

    result = {
        "vault": vault,
        "markdown": len(md),
        "bases": sorted(bases),
        "wiki_links": link_total,
        "structure": structure,
        "errors": errors,
        "warnings": warnings,
    }
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=1))
    else:
        print("vault:", vault)
        print("markdown:", len(md), "| bases:", len(bases), "| wiki links:", link_total)
        if structure:
            print("structure:", json.dumps(structure, ensure_ascii=False))
        if warnings:
            print("warnings:", len(warnings))
            for w in warnings[:20]:
                print("  WARN:", w)
        print("errors:", len(errors))
        for e in errors:
            print("  ERROR:", e)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
