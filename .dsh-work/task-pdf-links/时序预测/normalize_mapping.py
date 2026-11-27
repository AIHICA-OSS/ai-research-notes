#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 时序预测-mapping.json 归一为与兄弟任务一致的 schema（不改节点文件）。"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import match_preview as mp  # noqa: E402

ROOT = mp.ROOT
OUT = ROOT / '.dsh-work' / 'task-pdf-links' / '时序预测-mapping.json'
old = json.loads(OUT.read_text(encoding='utf-8'))
nodes = old['nodes']
rows = {r['local_file']: r for r in mp.load_manifest()}

mapping = {}
written = []
unmatched = []
for name in sorted(nodes):
    info = nodes[name]
    if not info['updated']:
        unmatched.append(name[:-3] if name.endswith('.md') else name)
        mapping[name[:-3] if name.endswith('.md') else name] = []
        continue
    written.append(name)
    key = name[:-3] if name.endswith('.md') else name
    mapping[key] = [{
        'pdf': pathlib.PurePosixPath(link['file']).name,
        'year': link['year'],
        'title': link['title'],
        'short_title': link['short_title'],
        'local_file': link['file'],
        'matched_by': [
            ('url:' + rows[link['file']]['original_url'])
            if r == 'url' else r
            for r in link['reasons']
        ],
    } for link in info['links']]

new = {
    'task': 'task-12',
    'direction': '时序预测',
    'rule': 'arxiv-id / exact-normalized-url / conservative-title-prefix; dedup; sort by (year,title)',
    'manifest_downloaded_rows': 37,
    'nodes_total': 26,
    'nodes_matched': len(written),
    'nodes_updated': len(written),
    'pdf_links': sum(len(v) for v in mapping.values()),
    'mapping': mapping,
    'unmatched_nodes': unmatched,
    'unmatched_notes': {
        name: nodes[name]['reason'] for name in nodes if not nodes[name]['updated']
    },
    'excluded_candidates': old.get('excluded_candidates', []),
    'written_files': written,
    'baseline_dir': '.dsh-work/task-pdf-links/baseline-nodes/时序预测',
    'data_source': '论文PDF/manifest.csv (direction=时序预测, status=downloaded, local_file 非空)',
}
OUT.write_text(json.dumps(new, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('mapping 重写完成: nodes=%d links=%d unmatched=%s'
      % (len(written), new['pdf_links'], unmatched))
print('top keys:', list(new.keys()))
