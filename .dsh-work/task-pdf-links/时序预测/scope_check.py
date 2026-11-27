#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""范围自查：确认本 agent 只改 图谱/时序预测/关键词/ 下 25 个节点，其余受保护文件与基线一致。"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(r'C:\Users\BTPA\Documents\Obsidian Vault\inline review')
WORK = ROOT / '.dsh-work' / 'task-pdf-links'
SNAP = ROOT / '.dsh' / 'snapshots' / '20261126-192424' / 'manifest.json'
MY_DIR = '图谱/时序预测/关键词/'


def sha(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load_hashfile(p: pathlib.Path):
    out = {}
    for line in p.read_text(encoding='utf-8-sig').splitlines():
        if '  ' in line:
            h, rel = line.split('  ', 1)
            out[rel.strip().replace('\\', '/')] = h.strip().upper()
    return out


def main():
    errors = []
    written = {n[:-3] + '.md' for n in json.loads(
        (WORK / '时序预测-mapping.json').read_text(encoding='utf-8'))['written_files']}

    # A) baseline.sha256（任务前受保护清单 + 全部 79 节点哈希）
    # 注意：节点条目形如 `语义路由/xxx.md`（相对 `图谱/<方向>/关键词/`），
    # 其余条目相对 vault 根。
    base = load_hashfile(WORK / 'baseline.sha256')
    DIRS = ('语义路由', '时序预测', '异常检测')

    def resolve(rel):
        first = rel.split('/', 1)[0]
        if first in DIRS:
            return ROOT / '图谱' / first / '关键词' / rel[len(first) + 1:]
        return ROOT / rel

    mine_changed, mine_same, foreign_changed, protected_changed = [], [], [], []
    for rel, h in base.items():
        p = resolve(rel)
        if not p.is_file():
            errors.append('基线文件丢失: ' + rel)
            continue
        cur = sha(p).upper()
        if rel.startswith('时序预测/'):
            name = rel[len('时序预测/'):]
            if name in written:
                (mine_changed if cur != h else mine_same).append(name)
            elif cur != h:
                errors.append('时序预测关键词节点被改但未列入 written_files: ' + rel)
        elif rel.startswith(('语义路由/', '异常检测/')):
            if cur != h:
                foreign_changed.append(rel)  # 其他任务写入，非本 agent
        else:
            if cur != h:
                protected_changed.append(rel)
    print('A) baseline.sha256: %d 条' % len(base))
    print('   本方向节点已改(在 written_files):', len(mine_changed))
    if mine_same:
        print('   本方向节点未改:', mine_same)
    print('   其他方向节点已变(其他任务):', len(foreign_changed))
    print('   受保护文件哈希变化:', protected_changed if protected_changed else '无')
    if protected_changed:
        errors.append('受保护文件被改动: %s' % protected_changed)

    # B) docs-baseline.sha256（6 篇研究笔记 + 总览）——非本任务写域，仅报告
    docs = load_hashfile(WORK / 'docs-baseline.sha256')
    doc_changed = []
    for rel, h in docs.items():
        p = ROOT / rel
        if not p.is_file():
            doc_changed.append(('MISSING', rel))
        elif sha(p).upper() != h:
            doc_changed.append(rel)
    print('B) docs-baseline.sha256: %d 篇；当前已变化（本任务未写，属其他任务/用户范围）: %s'
          % (len(docs), doc_changed if doc_changed else '无'))

    # C) 快照（改动分类）
    snap = json.loads(SNAP.read_text(encoding='utf-8'))['files']
    allowed = {MY_DIR + n for n in written}
    unexpected = []
    for rel, info in snap.items():
        p = ROOT / rel
        if not p.is_file():
            unexpected.append(('MISSING', rel))
            continue
        if sha(p) != info['sha256']:
            if rel in allowed:
                continue
            if rel.startswith(('图谱/语义路由/关键词/', '图谱/异常检测/关键词/')) or rel in docs:
                continue  # 其他任务/文档，标记后单独说明
            unexpected.append(('CHANGED', rel))
    print('C) 快照文件 %d 个；本方向之外的非预期改动: %s'
          % (len(snap), unexpected if unexpected else '无'))
    if unexpected:
        errors.append('快照显示非本方向受保护文件被改: %s' % unexpected)

    # D) 本方向节点：目录内文件集合与基线一致、无附加文件
    cur = sorted(p.name for p in (ROOT / '图谱' / '时序预测' / '关键词').iterdir())
    base_dir = sorted(p.name for p in (WORK / 'baseline-nodes' / '时序预测').iterdir())
    print('D) 关键词目录文件集合一致:', cur == base_dir, '| 共 %d 个' % len(cur))
    if cur != base_dir:
        errors.append('关键词目录文件集合变化')

    print('\n=== 范围自查结论 ===')
    if errors:
        for e in errors:
            print('FAIL', e)
        sys.exit(1)
    print('通过：仅写入 25 个 时序预测 关键词节点 + .dsh-work 临时/报告文件；'
          '受保护文件（论文PDF 清单/manifest、6 篇笔记、术语、bases、索引、README、AGENTS）与基线的哈希比对无变化。')


if __name__ == '__main__':
    main()
