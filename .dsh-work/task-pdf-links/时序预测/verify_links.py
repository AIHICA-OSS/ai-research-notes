#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""task-12 自检：基线逐字节比对、链接目标存在、格式/排序/去重、无清单链接。"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import match_preview as mp  # noqa: E402

ROOT = mp.ROOT
NODE_DIR = mp.NODE_DIR
BASE_DIR = ROOT / '.dsh-work' / 'task-pdf-links' / 'baseline-nodes' / '时序预测'
MAPPING = ROOT / '.dsh-work' / 'task-pdf-links' / '时序预测-mapping.json'
SECTION_HEAD = '## 本地论文 PDF'
LINK_LINE = re.compile(r'^- \[\[论文PDF/时序预测/([^\]|]+)\|(\d{4}) · ([^\]]+)\]\]$')

errors, checks = [], []


def ok(msg):
    checks.append(msg)


def fail(msg):
    errors.append(msg)


def main():
    base_files = sorted(p.name for p in BASE_DIR.glob('*.md'))
    cur_files = sorted(p.name for p in NODE_DIR.glob('*.md'))
    if base_files != cur_files:
        fail('节点文件名集合变化: %s' % (set(cur_files) ^ set(base_files)))
    else:
        ok('26 个节点文件名与基线完全一致（无新增/重命名/移动）: %d 个' % len(cur_files))
    all_entries = list(NODE_DIR.iterdir())
    if sorted(p.name for p in all_entries) != sorted(p.name for p in NODE_DIR.glob('*.md')):
        fail('关键词目录出现非 .md 文件')
    else:
        ok('关键词目录内仍只有 26 个 .md 文件')

    rows = mp.load_manifest()
    lf_rows = {r['local_file']: r for r in rows}

    changed, unchanged, total_links = [], [], 0
    mapping_data = json.loads(MAPPING.read_text(encoding='utf-8'))
    mapped_nodes = mapping_data['mapping']  # 节点名（不带 .md）-> 链接列表
    seen_per_node = {}
    for name in cur_files:
        cur = (NODE_DIR / name).read_bytes()
        base = (BASE_DIR / name).read_bytes()
        text = cur.decode('utf-8')  # 必须能按 UTF-8 解码
        if cur == base:
            unchanged.append(name)
            if SECTION_HEAD in text:
                fail('%s 未改动但含小节' % name)
            if mapped_nodes.get(name[:-3]):
                fail('%s 未改动但 mapping 有链接' % name)
            continue
        # 1) 原有内容逐字节保留
        if not cur.startswith(base):
            fail('%s 既有内容被改动（新文件不以基线字节为前缀）' % name)
            continue
        appended_bytes = cur[len(base):]
        # 2) 追加块格式
        appended = appended_bytes.decode('utf-8')
        if not appended.startswith('\n' + SECTION_HEAD + '\n\n'):
            fail('%s 追加块起始格式不符: %r' % (name, appended[:60]))
            continue
        lines = appended.split('\n')
        # ['', '## 本地论文 PDF', '', '- ...', ... , ''] 末尾 split 产生空串
        if lines[0] != '' or lines[1] != SECTION_HEAD or lines[2] != '':
            fail('%s 小节头部不符' % name)
            continue
        link_lines = [ln for ln in lines[3:] if ln]
        if lines[-1] != '':
            fail('%s 文件末尾缺少换行' % name)
        body_after = '\n'.join(lines[3:])
        parsed = []
        for ln in link_lines:
            m = LINK_LINE.match(ln)
            if not m:
                fail('%s 链接行格式不符: %r' % (name, ln))
                continue
            fname_, year, short = m.group(1), m.group(2), m.group(3)
            target = '论文PDF/时序预测/' + fname_
            if target not in lf_rows:
                fail('%s 链接目标不在 manifest 时序预测 downloaded 行: %s' % (name, target))
            else:
                row = lf_rows[target]
                if row['year'] != year:
                    fail('%s 年份不符 %s: %s vs %s' % (name, fname_, year, row['year']))
                exp_short = mp.short_title(row['title'])
                if short != exp_short:
                    fail('%s 短标题不符 %s: %r vs %r' % (name, fname_, short, exp_short))
            p = ROOT / target.replace('/', '\\')
            if not p.is_file():
                fail('%s 链接目标文件不存在: %s' % (name, target))
            parsed.append((year, fname_))
        if len({x[1] for x in parsed}) != len(parsed):
            fail('%s 存在重复链接' % name)
        if parsed != sorted(parsed, key=lambda x: x[0]):
            fail('%s 未按年份升序: %s' % (name, parsed))
        # 同一年按完整标题排序
        years_titles = []
        for year, fname_ in parsed:
            row = lf_rows['论文PDF/时序预测/' + fname_]
            years_titles.append((year, row['title']))
        if years_titles != sorted(years_titles, key=lambda x: (x[0], x[1])):
            fail('%s 未按(年份,标题)排序: %s' % (name, years_titles))
        # 3) 禁止链接/提及清单
        if '00_论文清单' in text:
            fail('%s 含 00_论文清单' % name)
        if 'manifest.csv' in text:
            fail('%s 含 manifest.csv' % name)
        # 4) 小节只出现一次且位于末尾
        if text.count(SECTION_HEAD) != 1:
            fail('%s 小节出现 %d 次' % (name, text.count(SECTION_HEAD)))
        if body_after.strip('') and not appended.endswith('\n'):
            fail('%s 末尾格式异常' % name)
        seen_per_node[name] = len(parsed)
        total_links += len(parsed)
        changed.append(name)

    # 5) mapping JSON 与实际一致
    for name in cur_files:
        key = name[:-3]
        m = mapped_nodes.get(key)
        if m is None:
            fail('mapping 缺节点: ' + name)
            continue
        if m:
            if name not in changed:
                fail('mapping 有链接但文件未改: ' + name)
            if len(m) != seen_per_node.get(name, -1):
                fail('mapping 链接数与文件不符: ' + name)
        else:
            if name in changed:
                fail('mapping 无链接但文件已改: ' + name)
            if seen_per_node.get(name, 0) != 0:
                fail('mapping 无链接但文件有链接: ' + name)

    if total_links != 76:
        fail('链接总数 %d != 76' % total_links)
    if len(changed) != 25:
        fail('更新节点数 %d != 25' % len(changed))

    print('=== 自检结果 ===')
    for c in checks:
        print('OK  ', c)
    print('更新节点数: %d | 链接总数: %d | 未改节点: %s'
          % (len(changed), total_links, unchanged))
    if errors:
        print('\n失败项 (%d):' % len(errors))
        for e in errors:
            print('FAIL', e)
        sys.exit(1)
    print('\n全部自检通过，0 失败项。')


if __name__ == '__main__':
    main()
