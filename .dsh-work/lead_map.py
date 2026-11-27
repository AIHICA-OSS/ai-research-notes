import csv, os, re, json
vault = os.getcwd()
with open(os.path.join(vault, '论文PDF', 'manifest.csv'), encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f))
manifest = [r for r in rows if r.get('status') == 'downloaded' and r.get('local_file')]
by_id = {}
by_url = {}
by_title = {}
for r in manifest:
    if r.get('arxiv_id'):
        by_id[r['arxiv_id'].strip()] = r
    u = (r.get('original_url') or '').strip().rstrip('/')
    if u:
        by_url[u] = r
    if r.get('title'):
        by_title[r['title'].strip().lower()] = r

dirs = ['语义路由', '时序预测', '异常检测']
report = {}
stats = {'nodes': 0, 'matched_nodes': 0, 'pdf_links': 0, 'unmatched': []}
for d in dirs:
    folder = os.path.join(vault, '图谱', d, '关键词')
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith('.md'):
            continue
        node = fn[:-3]
        text = open(os.path.join(folder, fn), encoding='utf-8').read()
        stats['nodes'] += 1
        matches = {}
        # arxiv ids anywhere
        ids = set()
        for m in re.finditer(r'(?i)(?:arxiv(?:\.org)?/(?:abs|pdf)/|arxiv[:：]\s*)(\d{4}\.\d{4,5})', text):
            ids.add(m.group(1))
        for m in re.finditer(r'\b(\d{4}\.\d{4,5})\b', text):
            ids.add(m.group(1))
        for i in ids:
            r = by_id.get(i)
            if r:
                matches[r['local_file']] = r
        # urls
        urls = set(re.findall(r'https?://[^\s)\]>"\']+', text))
        for u in urls:
            r = by_url.get(u.rstrip('/'))
            if r:
                matches[r['local_file']] = r
        # own-title prefix match (node name vs title)
        key1 = node.lower()
        for title, r in by_title.items():
            if title.startswith(key1) or key1.startswith(title[:max(6, len(title))]):
                pass
        if matches:
            stats['matched_nodes'] += 1
            stats['pdf_links'] += len(matches)
        else:
            stats['unmatched'].append(d + '/' + node)
        report[d + '/' + node] = [
            {'file': r['local_file'], 'title': r['title'][:70], 'arxiv': r.get('arxiv_id', '')}
            for r in sorted(matches.values(), key=lambda x: x.get('year') or '')
        ]
print(json.dumps({'stats': {k: v for k, v in stats.items() if k != 'unmatched'}, 'unmatched': stats['unmatched'], 'report_sample': {k: report[k] for k in list(report)[:3]}}, ensure_ascii=False, indent=1))
with open(os.path.join('.dsh-work', 'lead_node_pdf_mapping.json'), 'w', encoding='utf-8') as f:
    json.dump(report, f, ensure_ascii=False, indent=1)