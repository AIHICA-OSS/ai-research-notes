# -*- coding: utf-8 -*-
"""Lead 验收：检查 3 个 subagent 给图谱节点追加「本地论文 PDF」小节的结果。"""
import csv
import hashlib
import json
import os
import re
import sys

VAULT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
if not os.path.isdir(os.path.join(VAULT, "图谱")):
    VAULT = os.getcwd()
WORK = os.path.join(VAULT, ".dsh-work", "task-pdf-links")
SNAP = os.path.join(VAULT, ".dsh", "snapshots", "20261126-192424")
DIRS = ["语义路由", "时序预测", "异常检测"]

errors, warnings = [], []
errors_by_cat = {d: [] for d in DIRS}


def read(path):
    return open(path, encoding="utf-8").read()


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


# manifest: 已下载论文
downloaded = {}
with open(os.path.join(VAULT, "论文PDF", "manifest.csv"), encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        if row.get("status") == "downloaded" and row.get("local_file"):
            downloaded[row["local_file"].replace("\\", "/")] = row
print("manifest downloaded:", len(downloaded))

# 快照基线（全部 .md/.base）
snap_manifest_path = os.path.join(SNAP, "manifest.json")
snap = json.load(open(snap_manifest_path, encoding="utf-8"))
snap_files = snap["files"]
print("snapshot files:", len(snap_files))

changed, unchanged = [], []
for d in DIRS:
    folder = os.path.join(VAULT, "图谱", d, "关键词")
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith(".md"):
            continue
        rel = "图谱/%s/关键词/%s" % (d, fn)
        cur_path = os.path.join(folder, fn)
        base_path = os.path.join(WORK, "baseline-nodes", d, fn)
        cur = read(cur_path)
        base = read(base_path)
        if cur == base:
            unchanged.append(rel)
            continue
        # 必须恰好是“基线 + 追加的小节”
        if not cur.startswith(base):
            errors.append("节点被改动且不是尾部追加: " + rel)
            errors_by_cat[d].append(rel)
            continue
        rest = cur[len(base):]
        m = re.match(r"^\n*## 本地论文 PDF\n\n((?:- \[\[[^\n\]]+\]\]\n?)+)\s*$", rest)
        if not m:
            errors.append("追加内容格式不对: " + rel + " || " + rest[:120].replace("\n", "\\n"))
            errors_by_cat[d].append(rel)
            continue
        if cur.count("## 本地论文 PDF") != 1:
            errors.append("本地论文 PDF 小节重复: " + rel)
        links = re.findall(r"- \[\[([^\]]+)\]\]", m.group(1))
        targets = []
        for raw in links:
            target = raw.split("|")[0].strip()
            display = raw.split("|", 1)[1].strip() if "|" in raw else ""
            if not display:
                errors.append("链接缺少显示文字: %s -> %s" % (rel, raw))
            if not target.startswith("论文PDF/%s/" % d) or not target.endswith(".pdf"):
                errors.append("链接方向/类型错误: %s -> %s" % (rel, target))
                continue
            if target in targets:
                errors.append("同一节点重复链接同一 PDF: %s -> %s" % (rel, target))
            targets.append(target)
            if target not in downloaded:
                errors.append("PDF 不在 manifest 下载清单: %s -> %s" % (rel, target))
            elif not os.path.isfile(os.path.join(VAULT, target)):
                errors.append("PDF 文件不存在: %s -> %s" % (rel, target))
            elif downloaded[target]["direction"] != d:
                errors.append("PDF 方向不匹配: %s -> %s" % (rel, target))
        if not targets:
            errors.append("追加了空小节: " + rel)
            continue
        if "00_论文清单" in cur or "manifest.csv" in cur:
            errors.append("节点中出现了论文清单/manifest 链接: " + rel)
        changed.append((rel, len(targets)))

# 快照对比：节点与文档允许的改动之外，其它文件不得变
allowed_changed = set(rel for rel, _ in changed)
problems = []
for rel, info in snap_files.items():
    cur_path = os.path.join(VAULT, rel.replace("/", os.sep))
    if not os.path.isfile(cur_path):
        problems.append(("MISSING", rel))
        continue
    if sha(cur_path) != info["sha256"]:
        if rel in allowed_changed:
            continue
        if rel == "AGENTS.md":
            warnings.append("lead 更新了项目记忆 AGENTS.md（预期）")
            continue
        if re.match(r"^0\d_.*\.md$", rel):
            warnings.append("研究笔记有变化（可能是用户在线编辑）: " + rel)
        elif rel.startswith("图谱/") and "/关键词/" in rel:
            errors.append("节点改动但未列入允许集合: " + rel)
        else:
            errors.append("受保护文件被改动: " + rel)
print("\n=== 改动节点 ===")
for rel, n in changed:
    print("  %-52s PDFx%d" % (rel.replace("图谱/", ""), n))
print("改动节点数:", len(changed), "| 未改动节点:", len(unchanged))
print("PDF 链接总数:", sum(n for _, n in changed))
print("未匹配节点（无 PDF 可连）:")
for d in DIRS:
    folder = os.path.join(VAULT, "图谱", d, "关键词")
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith(".md"):
            continue
        rel = "图谱/%s/关键词/%s" % (d, fn)
        if rel in unchanged:
            print("  -", rel.replace("图谱/", ""))

# mapping 文件
for d in DIRS:
    mp = os.path.join(WORK, "%s-mapping.json" % d)
    if os.path.isfile(mp):
        try:
            data = json.load(open(mp, encoding="utf-8"))
            print("mapping[%s]: %d 节点" % (d, len(data)))
        except Exception as e:  # noqa: BLE001
            warnings.append("mapping JSON 解析失败 %s: %s" % (d, e))
    else:
        warnings.append("缺少 mapping JSON: " + d)

# 受保护文件哈希（任务前 baseline.sha256，UTF-8 BOM，哈希为大写）
base_hashes = {}
with open(os.path.join(WORK, "baseline.sha256"), encoding="utf-8-sig") as f:
    for line in f.read().splitlines():
        if "  " in line:
            h, rel = line.split("  ", 1)
            base_hashes[rel.strip()] = h.strip().lower()
for rel, h in base_hashes.items():
    p = os.path.join(VAULT, rel.replace("/", os.sep))
    if os.path.isfile(p) and sha(p) != h:
        if rel == "AGENTS.md":
            warnings.append("lead 更新了项目记忆 AGENTS.md（预期）")
            continue
        if rel.startswith("图谱/") and "/关键词/" in rel:
            continue  # 节点允许
        errors.append("受保护文件哈希变化: " + rel)

print("\n=== 结果 ===")
print("warnings:", len(warnings))
for w in warnings:
    print("  WARN:", w)
print("errors:", len(errors))
for e in errors:
    print("  ERROR:", e)
sys.exit(1 if errors else 0)
