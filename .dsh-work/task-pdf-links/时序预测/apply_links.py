#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""时序预测 26 节点：末尾追加「## 本地论文 PDF」小节（只追加，不改既有字符）。"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import match_preview as mp  # noqa: E402

ROOT = mp.ROOT
NODE_DIR = mp.NODE_DIR
TMP = mp.TMP
SECTION_HEAD = '## 本地论文 PDF'
LINK_LINE = re.compile(r'^- \[\[论文PDF/时序预测/([^\]|]+)\|(\d{4}) · (.+)\]\]$')


def compute_matches():
    rows = mp.load_manifest()
    by_id = {}
    for r in rows:
        aid = (r['arxiv_id'] or '').strip()
        if aid:
            by_id[aid] = r
    by_url = {}
    for r in rows:
        ou = (r['original_url'] or '').strip()
        if ou:
            by_url.setdefault(mp.norm_url(ou), []).append(r)

    out = {}
    for p in sorted(NODE_DIR.glob('*.md')):
        text = p.read_text(encoding='utf-8')
        names = [p.stem] + mp.frontmatter_aliases(text)
        hits = {}
        ids_found = set()
        urls_found = set()
        for m in mp.ARXIV_URL_RE.finditer(text):
            ids_found.add(m.group(1))
        for m in mp.ARXIV_TXT_RE.finditer(text):
            ids_found.add(m.group(1))
        for m in mp.URL_RE.finditer(text):
            urls_found.add(m.group(0))
            for mid in mp.ID_RE.finditer(m.group(0)):
                ids_found.add(mid.group(0))
        for aid in sorted(ids_found):
            r = by_id.get(aid)
            if r:
                hits.setdefault(r['local_file'], set()).add('arxiv:' + aid)
        for u in urls_found:
            for r in by_url.get(mp.norm_url(u), []):
                hits.setdefault(r['local_file'], set()).add('url')
        prefix_hits = [r for r in rows if mp.title_prefix_hit(names, r['title'])]
        if len(prefix_hits) == 1 and prefix_hits[0]['local_file'] not in hits:
            hits.setdefault(prefix_hits[0]['local_file'], set()).add('title-prefix')

        matched = []
        for lf, reasons in hits.items():
            row = next(r for r in rows if r['local_file'] == lf)
            matched.append({
                'year': row['year'],
                'title': row['title'],
                'arxiv_id': row['arxiv_id'],
                'local_file': row['local_file'],
                'short_title': mp.short_title(row['title']),
                'reasons': sorted(reasons),
            })
        matched.sort(key=lambda x: (x['year'], x['title']))
        out[p.name] = {'path': p, 'names': names, 'matched': matched,
                       'ids_found': sorted(ids_found),
                       'prefix_hits': [r['title'] for r in prefix_hits]}
    return out


def build_section(matched):
    lines = ['', SECTION_HEAD, '']
    for m in matched:
        lines.append('- [[%s|%s · %s]]' % (m['local_file'], m['year'], m['short_title']))
    return '\n'.join(lines) + '\n'


def main():
    matches = compute_matches()
    changed, skipped_existing, unchanged = [], [], []
    total_links = 0
    detail = {}
    for fname in sorted(matches):
        info = matches[fname]
        p = info['path']
        matched = info['matched']
        old_bytes = p.read_bytes()
        text = old_bytes.decode('utf-8')
        if not matched:
            unchanged.append(fname)
            detail[fname] = {'updated': False, 'reason': '正文无 arXiv/URL/标题前缀命中',
                             'links': []}
            continue
        if SECTION_HEAD in text:
            skipped_existing.append(fname)
            detail[fname] = {'updated': False, 'reason': '已存在小节，跳过', 'links': []}
            continue
        section = build_section(matched)
        # 逐字节追加：旧字节完全保留，仅尾部加 UTF-8 小节
        p.write_bytes(old_bytes + section.encode('utf-8'))
        changed.append(fname)
        total_links += len(matched)
        detail[fname] = {
            'updated': True,
            'links': [{'year': m['year'], 'title': m['title'],
                       'arxiv_id': m['arxiv_id'], 'file': m['local_file'],
                       'short_title': m['short_title'],
                       'reasons': m['reasons']} for m in matched],
        }

    mapping = {
        'task': 'task-12',
        'direction': '时序预测',
        'generated_by': 'pdf-timeseries',
        'node_dir': '图谱/时序预测/关键词',
        'baseline_dir': '.dsh-work/task-pdf-links/baseline-nodes/时序预测',
        'data_source': '论文PDF/manifest.csv (direction=时序预测, status=downloaded, local_file 非空)',
        'manifest_ts_downloaded': 37,
        'rules': ['arxiv id in body', 'normalized url == original_url',
                  'unique title-prefix fallback (node name/aliases)'],
        'node_count': len(matches),
        'updated_node_count': len(changed),
        'pdf_link_total': total_links,
        'unmatched_nodes': [{
            'node': f,
            'reason': detail[f]['reason'],
        } for f in detail if not detail[f]['updated']],
        'excluded_candidates': [
            {
                'paper': 'Timer-S1: A Billion-Scale Time Series Foundation Model with Serial Scaling (arXiv 2603.04791, 2026)',
                'mentioned_in_nodes': ['Sundial', 'Timer-XL', 'TimeXer'],
                'reason': '节点正文仅给出 ResearchGate 链接，未出现 arXiv ID 2603.04791，'
                          'URL 与 manifest.original_url 不相等；标题前缀亦不命中 → 按宁缺勿错不链接',
            }
        ],
        'nodes': detail,
    }
    out = ROOT / '.dsh-work' / 'task-pdf-links' / '时序预测-mapping.json'
    out.write_text(json.dumps(mapping, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    print('更新节点:', len(changed), '/', len(matches))
    print('PDF 链接总数:', total_links)
    print('未匹配/跳过:', [(f, detail[f]['reason']) for f in detail if not detail[f]['updated']])
    print('mapping:', out)
    print('changed:', changed)


if __name__ == '__main__':
    main()
