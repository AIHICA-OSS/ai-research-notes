# -*- coding: utf-8 -*-
"""Plan: match 语义路由 nodes to local PDFs per task rules; write plan.json (no writes to nodes)."""
import csv, hashlib, json, os, re

BASE = r'C:\Users\BTPA\Documents\Obsidian Vault\inline review'
NODE_DIR = os.path.join(BASE, '图谱', '语义路由', '关键词')
BASELINE_DIR = os.path.join(BASE, '.dsh-work', 'task-pdf-links', 'baseline-nodes', '语义路由')
WORK = os.path.join(BASE, '.dsh-work', 'task-pdf-links', '语义路由')
PDF_DIR = os.path.join(BASE, '论文PDF', '语义路由')
SECTION = '## 本地论文 PDF'

ARXIV_ORG = re.compile(r'arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})(?:v\d+)?', re.I)
ARXIV_COLON = re.compile(r'arxiv\s*[:：]\s*(\d{4}\.\d{4,5})', re.I)
URL_RE = re.compile(r'https?://[^\s<>"\'\)\]\}，。、；：！？（）【】《》\|]+')
ID_IN_URL = re.compile(r'(?<!\d)(\d{4}\.\d{4,5})(?!\d)')


def norm_url(u):
    u = u.strip()
    u = re.sub(r'^https?://', '//', u, flags=re.I)
    return u.rstrip('/')


def url_variants(u):
    """Strict normalized form plus the .pdf-suffix-stripped canonical form."""
    n = norm_url(u)
    out = [n]
    if n.lower().endswith('.pdf'):
        out.append(n[:-4])
    return out


def parse_aliases(text):
    m = re.match(r'^---\r?\n(.*?)\r?\n---\r?\n', text, re.S)
    if not m:
        return []
    lines = m.group(1).split('\n')
    aliases, in_alias = [], False
    for ln in lines:
        if re.match(r'^aliases\s*:', ln):
            rest = ln.split(':', 1)[1].strip()
            if rest.startswith('['):
                aliases += [x.strip().strip('"\'') for x in rest.strip('[]').split(',') if x.strip()]
            in_alias = True
            continue
        if in_alias:
            mm = re.match(r'^\s*-\s*(.+?)\s*$', ln)
            if mm:
                aliases.append(mm.group(1).strip().strip('"\''))
            elif ln.strip() and not ln.startswith(' '):
                in_alias = False
    return aliases


def prefix_match(name, title):
    n = name.strip().casefold()
    t = title.strip().casefold()
    if not n:
        return False
    if t == n:
        return True
    if t.startswith(n) and t[len(n):len(n) + 1] in (':', '：', ' ', '-', '–', '—'):
        return True
    return False


def short_title(title):
    prefix = re.split(r'[：:]', title, maxsplit=1)[0].strip()
    if len(prefix) <= 60:
        return prefix
    cut = prefix[:60]
    sp = cut.rfind(' ')
    if sp >= 30:
        cut = cut[:sp]
    return cut.rstrip(' ,;:-–—')


def main():
    # ---- manifest ----
    with open(os.path.join(BASE, '论文PDF', 'manifest.csv'), encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    papers = [r for r in rows if r['direction'] == '语义路由'
              and r['status'] == 'downloaded' and r['local_file'].strip()]
    for r in papers:
        r['pdf_name'] = os.path.basename(r['local_file'].replace('\\', '/'))
        r['norm_url'] = norm_url(r['original_url'])
        r['short'] = short_title(r['title'])
        r['year_int'] = int(r['year']) if r['year'].strip().isdigit() else 9999
    by_id = {}
    for r in papers:
        if r['arxiv_id'].strip():
            by_id[r['arxiv_id'].strip()] = r
    by_url = {}
    for r in papers:
        by_url[r['norm_url']] = r

    disk_pdfs = set(f for f in os.listdir(PDF_DIR) if f.lower().endswith('.pdf'))
    manifest_pdfs = set(r['pdf_name'] for r in papers)
    pdf_issues = {
        'manifest_not_on_disk': sorted(manifest_pdfs - disk_pdfs),
        'disk_not_in_manifest': sorted(disk_pdfs - manifest_pdfs),
        'bad_filename_chars': sorted(n for n in manifest_pdfs if re.search(r'[\[\]|#^]', n)),
    }

    # ---- baseline check ----
    node_files = sorted(f for f in os.listdir(NODE_DIR) if f.endswith('.md'))
    baseline_files = sorted(f for f in os.listdir(BASELINE_DIR) if f.endswith('.md'))
    baseline_mismatch, missing_baseline = [], []
    for fn in node_files:
        bp = os.path.join(BASELINE_DIR, fn)
        if not os.path.isfile(bp):
            missing_baseline.append(fn)
            continue
        with open(os.path.join(NODE_DIR, fn), 'rb') as f:
            cur = f.read()
        with open(bp, 'rb') as f:
            base = f.read()
        if cur != base:
            baseline_mismatch.append({'node': fn, 'current_sha': hashlib.sha256(cur).hexdigest(),
                                      'baseline_sha': hashlib.sha256(base).hexdigest(),
                                      'current_bytes': len(cur), 'baseline_bytes': len(base)})

    # ---- matching ----
    plan_nodes, mapping, matched_files = [], {}, set()
    for fn in node_files:
        path = os.path.join(NODE_DIR, fn)
        with open(path, 'rb') as f:
            raw = f.read()
        text = raw.decode('utf-8')
        name = fn[:-3]
        aliases = parse_aliases(text)
        hits = {}     # pdf_name -> (paper, via)
        detail = []

        def add(paper, via, evidence):
            if paper['pdf_name'] not in hits:
                hits[paper['pdf_name']] = (paper, via, evidence)

        ids = []
        for m in ARXIV_ORG.finditer(text):
            ids.append((m.group(1), 'arxiv.org ID', m.group(0)))
        for m in ARXIV_COLON.finditer(text):
            ids.append((m.group(1), 'arXiv: ID', m.group(0)))
        for m in URL_RE.finditer(text):
            u = m.group(0).rstrip('.,;:!?）)]}》"\'')
            for i in ID_IN_URL.findall(u):
                ids.append((i, 'URL 中 arXiv ID', u))
        for i, via, ev in ids:
            if i in by_id:
                add(by_id[i], via, ev)

        for m in URL_RE.finditer(text):
            u = m.group(0).rstrip('.,;:!?）)]}》"\'')
            for v in url_variants(u):
                if v in by_url:
                    via = '原 URL 精确匹配（规范化）' if v == norm_url(u) else 'URL 去 .pdf 后缀匹配（同一 ACL Anthology 条目）'
                    add(by_url[v], via, u)

        names = [(name, '节点名')] + [(a, 'alias') for a in aliases]
        for nm, src in names:
            cands = [p for p in papers if prefix_match(nm, p['title'])]
            if len(cands) == 1:
                add(cands[0], '标题前缀补强（%s）' % src, '%s ↔ %s' % (nm, cands[0]['title']))
            elif len(cands) > 1:
                detail.append({'skipped_ambiguous_prefix': nm, 'candidates': [c['title'] for c in cands]})

        selected = sorted((h[0] for h in hits.values()), key=lambda p: (p['year_int'], p['title'].casefold()))
        links = []
        for p in selected:
            links.append({
                'file': '论文PDF/语义路由/' + p['pdf_name'],
                'pdf_name': p['pdf_name'],
                'title': p['title'],
                'short': p['short'],
                'year': p['year'],
                'label': '%s · %s' % (p['year'], p['short']),
                'via': hits[p['pdf_name']][1],
                'evidence': hits[p['pdf_name']][2],
            })
            matched_files.add(p['pdf_name'])
        if links:
            block = '\n## 本地论文 PDF\n\n' + ''.join(
                '- [[%s|%s]]\n' % (l['file'], l['label']) for l in links)
            plan_nodes.append({'node': name, 'file': fn, 'links': links, 'append': block,
                               'has_section': SECTION in text,
                               'ends_with_newline': text.endswith('\n'),
                               'trailing_newlines': len(text) - len(text.rstrip('\n')),
                               'bytes_before': len(raw),
                               'sha_before': hashlib.sha256(raw).hexdigest(),
                               'ambiguous': detail})
            mapping[name] = [{'file': l['file'], 'title': l['title'], 'year': l['year']} for l in links]
        else:
            mapping[name] = []

    plan = {
        'papers': [{'pdf_name': p['pdf_name'], 'year': p['year'], 'title': p['title'],
                    'arxiv_id': p['arxiv_id'], 'local_file': p['local_file']} for p in papers],
        'pdf_issues': pdf_issues,
        'baseline': {'node_count': len(node_files), 'baseline_count': len(baseline_files),
                     'missing_baseline': missing_baseline, 'mismatch': baseline_mismatch},
        'nodes': plan_nodes,
        'unchanged_nodes': [n for n in mapping if not mapping[n]],
        'unmatched_pdfs': sorted(manifest_pdfs - matched_files),
        'stats': {
            'nodes_total': len(node_files),
            'nodes_updated': len(plan_nodes),
            'links_total': sum(len(n['links']) for n in plan_nodes),
            'distinct_pdfs_linked': len(matched_files),
        },
    }
    os.makedirs(WORK, exist_ok=True)
    with open(os.path.join(WORK, 'plan.json'), 'w', encoding='utf-8') as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
    print(json.dumps(plan['stats'], ensure_ascii=False))
    print('pdf_issues:', json.dumps(pdf_issues, ensure_ascii=False))
    print('baseline:', 'node_count=%d baseline_count=%d missing=%d mismatch=%d' % (
        len(node_files), len(baseline_files), len(missing_baseline), len(baseline_mismatch)))
    print('unmatched_pdfs:', len(plan['unmatched_pdfs']))
    print('unchanged_nodes:', len(plan['unchanged_nodes']))
    for n in plan_nodes:
        print('%-26s %d links' % (n['file'][:-3], len(n['links'])))


if __name__ == '__main__':
    main()
