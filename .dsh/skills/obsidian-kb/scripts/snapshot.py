# -*- coding: utf-8 -*-
"""知识库快照 / 恢复：批量改库前先快照，改坏了可整库回滚。

用法:
  python snapshot.py --create                 # 快照到 .dsh/snapshots/<时间戳>/
  python snapshot.py --create --note "before merge"
  python snapshot.py --list
  python snapshot.py --restore <时间戳>       # 用快照覆盖当前 .md/.base（只覆盖快照内文件）

快照包含所有 .md/.base（跳过以 . 开头的目录，因此不含 .obsidian/.dsh）。
manifest.json 记录相对路径、字节数与 sha256，恢复时逐文件校验。
"""
import argparse
import hashlib
import json
import os
import shutil
import sys
from datetime import datetime

VAULT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
if not os.path.isdir(os.path.join(VAULT, "图谱")):
    VAULT = os.getcwd()
SNAP_ROOT = os.path.join(VAULT, ".dsh", "snapshots")


def walk(vault):
    out = []
    for root, dirs, files in os.walk(vault):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for f in files:
            if f.endswith((".md", ".base")):
                p = os.path.join(root, f)
                out.append(os.path.relpath(p, vault).replace(os.sep, "/"))
    return sorted(out)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def create(note=""):
    files = walk(VAULT)
    if len(files) > 2000:
        print("拒绝快照：文件过多（%d）" % len(files), file=sys.stderr)
        return 2
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    dest = os.path.join(SNAP_ROOT, stamp)
    os.makedirs(dest, exist_ok=True)
    manifest = {"vault": VAULT, "created": stamp, "note": note, "files": {}}
    total = 0
    for rel in files:
        src = os.path.join(VAULT, rel.replace("/", os.sep))
        dst = os.path.join(dest, rel.replace("/", os.sep))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        size = os.path.getsize(src)
        total += size
        manifest["files"][rel] = {"size": size, "sha256": sha256(src)}
    with open(os.path.join(dest, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print("snapshot:", dest, "| files:", len(files), "| bytes:", total)
    return 0


def list_snapshots():
    if not os.path.isdir(SNAP_ROOT):
        print("no snapshots")
        return 0
    for name in sorted(os.listdir(SNAP_ROOT)):
        mf = os.path.join(SNAP_ROOT, name, "manifest.json")
        note = ""
        count = 0
        if os.path.isfile(mf):
            try:
                m = json.load(open(mf, encoding="utf-8"))
                note = m.get("note") or ""
                count = len(m.get("files") or {})
            except Exception:  # noqa: BLE001
                pass
        print("%s  files=%d  %s" % (name, count, note))
    return 0


def restore(name):
    dest = os.path.join(SNAP_ROOT, name)
    mf = os.path.join(dest, "manifest.json")
    if not os.path.isfile(mf):
        print("snapshot not found:", dest, file=sys.stderr)
        return 2
    m = json.load(open(mf, encoding="utf-8"))
    restored = 0
    for rel, info in (m.get("files") or {}).items():
        src = os.path.join(dest, rel.replace("/", os.sep))
        if not os.path.isfile(src):
            print("missing in snapshot:", rel, file=sys.stderr)
            continue
        if sha256(src) != info.get("sha256"):
            print("snapshot file corrupt:", rel, file=sys.stderr)
            continue
        dst = os.path.join(VAULT, rel.replace("/", os.sep))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        restored += 1
    print("restored:", restored, "/", len(m.get("files") or {}))
    print("提示：如果在 Obsidian 运行中恢复，请按 Ctrl+R 重载，避免出现缓存幽灵条目。")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--create", action="store_true")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--restore", default=None)
    ap.add_argument("--note", default="")
    args = ap.parse_args()
    if args.list:
        return list_snapshots()
    if args.restore:
        return restore(args.restore)
    if args.create:
        return create(args.note)
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
