# -*- coding: utf-8 -*-
"""Apply: append '## 本地论文 PDF' sections to 语义路由 nodes, then run full self-check.

Writes only:
  - 图谱/语义路由/关键词/<node>.md  (append only, 22 nodes)
  - .dsh-work/task-pdf-links/语义路由-mapping.json
  - .dsh-work/task-pdf-links/语义路由/selfcheck.json
Never touches 论文PDF/**, docs, terms, bases, indexes, other directions.
"""
import csv, hashlib, json, os, re, sys

BASE = r'C:\Users\BTPA\Documents\Obsidian Vault\inline review'
NODE_DIR = os.path.join(BASE, '图谱', '语义路由', '关键词')
BASELINE_DIR = os.path.join(BASE, '.dsh-work', 'task-pdf-links', 'baseline-nodes', '语义路由')
WORK = os.path.join(BASE, '.dsh-work', 'task-pdf-links', '语义路由')
PLAN = os.path.join(WORK, 'plan.json')
MAPPING_OUT = os.path.join(BASE, '.dsh-work', 'task-pdf-links', '语义路由-mapping.json')
SELFCHECK_OUT = os.path.join(WORK, 'selfcheck.json')
PDF_ROOT_ABS = os.path.join(BASE, '论文PDF')
PDF_DIR_ABS = os.path.join(PDF_ROOT_ABS, '语义路由')
SECTION = '## 本地论文 PDF'
LINK_RE = re.compile(r'\[\[([^\]\|]+)\|([^\]]*)\]\]')

errors, warnings = [], []


def sha(b):
    return hashlib.sha256(b).hexdigest()


def note_ok(cond, msg):
    if not cond:
        errors.append(msg)


def forbidden_snapshot():
    """Hash every file I must not touch (excluding my own node dir)."""
    out = {}
    targets = []
    for root, dirs, files in os.walk(BASE):
        rel_root = os.path.relpath(root, BASE).replace(os.sep, '/')
        if rel_root.startswith('.dsh') or rel_root.startswith('.obsidian'):
            dirs[:] = []
            continue
        if rel_root.startswith('图谱/语义路由/关键词'):
            continue
        if rel_root.startswith('论文PDF') or rel_root.startswith('图谱') or rel_root in (
                '.', '图谱/语义路由/关键词'):
            for f in files:
                targets.append(os.path.join(root, f))
    # restrict to the client-declared red-line areas for focus
    keep_prefixes = ('论文PDF/', '图谱/语义路由/术语/', '图谱/时序预测/术语/',
                     '图谱/异常检测/术语/', '图谱/通用/', '图谱/00_图谱索引.md')
    for p in targets:
        rel = os.path.relpath(p, BASE).replace(os.sep, '/')
        if rel.startswith(keep_prefixes) or rel in (
                '图谱节点.base', '研究笔记数据库.base', '00_研究笔记总览.md', 'README.md', 'AGENTS.md') \
                or re.match(r'^0[1-6]_.*\.md$', rel):
            with open(p, 'rb') as f:
                out[rel] = sha(f.read())
    return out


def main():
    # ---------- load plan & manifest ----------
    plan = json.load(open(PLAN, encoding='utf-8'))
    with open(os.path.join(PDF_ROOT_ABS, 'manifest.csv'), encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    manifest_sha_before = sha(open(os.path.join(PDF_ROOT_ABS, 'manifest.csv'), 'rb').read())
    papers = [r for r in rows if r['direction'] == '语义路由'
              and r['status'] == 'downloaded' and r['local_file'].strip()]
    by_pdf = {}
    for r in papers:
        name = os.path.basename(r['local_file'].replace('\\', '/'))
        by_pdf[name] = r
    label_by_pdf = {}
    for r in papers:
        prefix = re.split(r'[：:]', r['title'], maxsplit=1)[0].strip()
        if len(prefix) > 60:
            cut = prefix[:60]
            sp = cut.rfind(' ')
            if sp >= 30:
                cut = cut[:sp]
            prefix = cut.rstrip(' ,;:-–—')
        label_by_pdf[os.path.basename(r['local_file'].replace('\\', '/'))] = '%s · %s' % (r['year'], prefix)

    forbidden_before = forbidden_snapshot()
    plan_by_file = {n['file']: n for n in plan['nodes']}
    all_nodes = sorted(f for f in os.listdir(NODE_DIR) if f.endswith('.md'))
    note_ok(len(all_nodes) == plan['stats']['nodes_total'], '节点数变化: %d' % len(all_nodes))

    # ---------- pre-flight guards ----------
    for n in plan['nodes']:
        path = os.path.join(NODE_DIR, n['file'])
        cur = open(path, 'rb').read()
        note_ok(sha(cur) == n['sha_before'], '前验失败(文件被改动): ' + n['file'])
        text = cur.decode('utf-8')
        note_ok(SECTION not in text, '已存在小节: ' + n['file'])
        note_ok(text.endswith('\n') and not text.endswith('\n\n'), '文件尾部换行异常: ' + n['file'])
    if errors:
        print('ABORT pre-flight:', json.dumps(errors, ensure_ascii=False))
        sys.exit(2)

    # ---------- write (append only) ----------
    for n in plan['nodes']:
        path = os.path.join(NODE_DIR, n['file'])
        cur = open(path, 'rb').read()
        new = cur + n['append'].encode('utf-8')
        with open(path, 'wb') as f:
            f.write(new)

    # ---------- self-check ----------
    # 1) byte-exact baseline + append-only
    for n in plan['nodes']:
        path = os.path.join(NODE_DIR, n['file'])
        new_raw = open(path, 'rb').read()
        new_text = new_raw.decode('utf-8')
        app = n['append'].encode('utf-8')
        note_ok(new_raw.endswith(app), '追加内容不在文件末尾: ' + n['file'])
        prefix_bytes = new_raw[:-len(app)]
        base_raw = open(os.path.join(BASELINE_DIR, n['file']), 'rb').read()
        note_ok(prefix_bytes == base_raw, '去掉追加小节后与基线不逐字节相等: ' + n['file'])
        note_ok(new_text.count(SECTION) == 1, '小节标题出现次数 != 1: ' + n['file'])
        sec_pos = new_text.rfind('\n' + SECTION + '\n\n')
        note_ok(sec_pos >= 0 and new_text[sec_pos:].startswith('\n' + SECTION + '\n\n'), '小节格式异常: ' + n['file'])
        # forbidden strings in whole node
        for bad in ('00_论文清单', 'manifest.csv', '论文PDF/00_'):
            note_ok(bad not in new_text, '出现禁用字符串 %r: %s' % (bad, n['file']))
    # 2) unchanged nodes byte-identical
    for name in plan['unchanged_nodes']:
        fn = name + '.md'
        cur = open(os.path.join(NODE_DIR, fn), 'rb').read()
        base = open(os.path.join(BASELINE_DIR, fn), 'rb').read()
        note_ok(cur == base, '未匹配节点被改动: ' + fn)
    # 3) links: targets exist, within 语义路由, labels correct, dedupe, sorted
    total_links = 0
    parsed_mapping = {}
    for fn in all_nodes:
        path = os.path.join(NODE_DIR, fn)
        text = open(path, 'rb').read().decode('utf-8')
        node_name = fn[:-3]
        node_links = []
        for m in LINK_RE.finditer(text):
            target, label = m.group(1).strip(), m.group(2).strip()
            if not target.startswith('论文PDF/'):
                continue
            total_links += 1
            note_ok(target.startswith('论文PDF/语义路由/'), '链接指向非本方向目录: %s -> %s' % (fn, target))
            abs_target = os.path.join(BASE, target.replace('/', os.sep))
            note_ok(os.path.isfile(abs_target), '断链(目标不存在): %s -> %s' % (fn, target))
            pdf_name = os.path.basename(target)
            note_ok(pdf_name in by_pdf, '不在 manifest(语义路由/downloaded): %s -> %s' % (fn, target))
            if pdf_name in by_pdf:
                note_ok(label == label_by_pdf[pdf_name], '标签不符: %s -> %r 期望 %r' % (fn, label, label_by_pdf[pdf_name]))
                node_links.append({'file': target, 'title': by_pdf[pdf_name]['title'],
                                   'year': by_pdf[pdf_name]['year']})
        # only check the appended section for order/dedupe
        if SECTION in text:
            sec = text[text.rfind('\n' + SECTION + '\n\n'):]
            sec_targets = [m.group(1).strip() for m in LINK_RE.finditer(sec)]
            note_ok(len(sec_targets) == len(set(sec_targets)), '同一 PDF 重复链接: ' + fn)
            keys = [(int(by_pdf[os.path.basename(t)]['year']), by_pdf[os.path.basename(t)]['title'].casefold())
                    for t in sec_targets if os.path.basename(t) in by_pdf]
            note_ok(keys == sorted(keys), '排序不正确(年份,标题): ' + fn)
            note_ok(len(sec_targets) == len(node_links), '小节外出现论文PDF链接: ' + fn)
            parsed_mapping[node_name] = node_links
        elif node_links:
            errors.append('未匹配节点出现 PDF 链接: ' + fn)
    note_ok(total_links == plan['stats']['links_total'],
            'PDF 链接总数 %d != 计划 %d' % (total_links, plan['stats']['links_total']))
    note_ok(len(parsed_mapping) == plan['stats']['nodes_updated'],
            '更新节点数 %d != 计划 %d' % (len(parsed_mapping), plan['stats']['nodes_updated']))
    # 4) no other changes
    note_ok(sha(open(os.path.join(PDF_ROOT_ABS, 'manifest.csv'), 'rb').read()) == manifest_sha_before,
            'manifest.csv 被改动')
    forbidden_after = forbidden_snapshot()
    changed_forbidden = sorted(k for k in forbidden_before
                               if forbidden_after.get(k) != forbidden_before[k])
    note_ok(not changed_forbidden, '禁改区域文件发生变化: %s' % changed_forbidden)

    # ---------- outputs ----------
    mapping = {fn[:-3]: parsed_mapping.get(fn[:-3], []) for fn in all_nodes}
    with open(MAPPING_OUT, 'w', encoding='utf-8') as f:
        json.dump(mapping, f, ensure_ascii=False, indent=1)
    result = {
        'status': 'PASS' if not errors else 'FAIL',
        'errors': errors,
        'warnings': warnings,
        'stats': {
            'nodes_total': len(all_nodes),
            'nodes_updated': len(parsed_mapping),
            'pdf_links_total': total_links,
            'distinct_pdfs_linked': len(set(l['file'] for links in parsed_mapping.values() for l in links)),
        },
        'baseline_prefix_equal_nodes': len(plan['nodes']),
        'unchanged_nodes_checked': len(plan['unchanged_nodes']),
        'forbidden_files_checked': len(forbidden_before),
        'forbidden_files_changed': changed_forbidden,
        'unmatched_nodes': plan['unchanged_nodes'],
        'unmatched_pdfs': plan['unmatched_pdfs'],
        'mapping': mapping,
    }
    with open(SELFCHECK_OUT, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    print(json.dumps({k: result[k] for k in ('status', 'stats', 'baseline_prefix_equal_nodes',
                                            'unchanged_nodes_checked', 'forbidden_files_checked',
                                            'forbidden_files_changed')}, ensure_ascii=False))
    if errors:
        print('ERRORS:', json.dumps(errors, ensure_ascii=False, indent=1))
        sys.exit(1)
    print('SELF-CHECK PASS')


if __name__ == '__main__':
    main()
