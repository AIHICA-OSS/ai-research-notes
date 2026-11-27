# -*- coding: utf-8 -*-
"""Explore: extract arXiv IDs / URLs from 语义路由 nodes, compare to manifest."""
import csv, json, os, re, sys

BASE = r'C:\Users\BTPA\Documents\Obsidian Vault\inline review'
NODE_DIR = os.path.join(BASE, '图谱', '语义路由', '关键词')
OUT = os.path.join(BASE, '.dsh-work', 'task-pdf-links', '语义路由', 'explore.json')

ARXIV_ORG = re.compile(r'arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})(?:v\d+)?', re.I)
ARXIV_COLON = re.compile(r'arxiv\s*[:：]\s*(\d{4}\.\d{4,5})', re.I)
URL_RE = re.compile(r'https?://[^\s<>"\'\)\]\}，。、；：！？（）【】《》\|]+')
ID_IN_URL = re.compile(r'(?<!\d)(\d{4}\.\d{4,5})(?!\d)')
SECTION = '## 本地论文 PDF'


def norm_url(u):
    u = u.strip()
    u = re.sub(r'^https?://', '//', u, flags=re.I)
    u = u.rstrip('/')
    return u


def load_manifest():
    p = os.path.join(BASE, '论文PDF', 'manifest.csv')
    with open(p, encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    sel = [r for r in rows if r['direction'] == '语义路由'
           and r['status'] == 'downloaded' and r['local_file'].strip()]
    for r in sel:
        r['pdf_name'] = os.path.basename(r['local_file'].replace('\\', '/'))
        r['norm_url'] = norm_url(r['original_url'])
    return sel


def parse_aliases(text):
    """Very small YAML frontmatter aliases reader (inline list or dash list)."""
    m = re.match(r'^---\r?\n(.*?)\r?\n---\r?\n', text, re.S)
    if not m:
        return []
    fm = m.group(1)
    lines = fm.split('\n')
    aliases = []
    in_alias = False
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
    n = name.strip().lower()
    t = title.strip().lower()
    if not n:
        return False
    if t == n:
        return True
    if t.startswith(n):
        nxt = t[len(n):len(n) + 1]
        if nxt in (':', '：', ' ', '-', '–', '—'):
            return True
    return False


def main():
    papers = load_manifest()
    report = {'papers': papers, 'nodes': []}
    used_files = {}
    for fn in sorted(os.listdir(NODE_DIR)):
        if not fn.endswith('.md'):
            continue
        path = os.path.join(NODE_DIR, fn)
        with open(path, 'rb') as f:
            raw = f.read()
        text = raw.decode('utf-8')
        name = fn[:-3]
        entry = {
            'node': name,
            'bytes': len(raw),
            'ends_with_newline': text.endswith('\n'),
            'trailing_newlines': len(text) - len(text.rstrip('\n')),
            'has_section': SECTION in text,
            'lines': text.count('\n') + (0 if text.endswith('\n') else 1),
            'aliases': parse_aliases(text),
            'arxiv_ids': [],
            'urls': [],
            'id_sources': [],
            'url_sources': [],
            'prefix_candidates': [],
            'title_mentions': [],
        }
        # arXiv IDs with context
        for m in ARXIV_ORG.finditer(text):
            entry['arxiv_ids'].append(m.group(1))
            entry['id_sources'].append({'id': m.group(1), 'via': 'arxiv.org', 'ctx': text[max(0, m.start() - 40):m.end() + 40]})
        for m in ARXIV_COLON.finditer(text):
            entry['arxiv_ids'].append(m.group(1))
            entry['id_sources'].append({'id': m.group(1), 'via': 'arXiv colon', 'ctx': text[max(0, m.start() - 40):m.end() + 40]})
        # URLs
        for m in URL_RE.finditer(text):
            u = norm_url(m.group(0).rstrip('.,;:!?）)]}》」』"'))
            entry['urls'].append(u)
            ids = ID_IN_URL.findall(u)
            for i in ids:
                entry['arxiv_ids'].append(i)
                entry['id_sources'].append({'id': i, 'via': 'url', 'ctx': u})
        entry['arxiv_ids'] = sorted(set(entry['arxiv_ids']))
        entry['urls'] = sorted(set(entry['urls']))
        # title prefix candidates
        names = [(name, 'node name')] + [(a, 'alias') for a in entry['aliases']]
        for paper in papers:
            for nm, src in names:
                if prefix_match(nm, paper['title']):
                    entry['prefix_candidates'].append({
                        'name': nm, 'name_source': src, 'title': paper['title'],
                        'pdf_name': paper['pdf_name'], 'year': paper['year'],
                    })
        # whole title mention (report only)
        low = text.lower()
        for paper in papers:
            t = re.sub(r'\s+', ' ', paper['title']).strip()
            if t.lower() in re.sub(r'\s+', ' ', low):
                entry['title_mentions'].append(paper['pdf_name'])
            elif ':' in t:
                short = t.split(':')[0].strip()
                if len(short) >= 12 and short.lower() in low:
                    entry['title_mentions'].append(paper['pdf_name'] + ' [short]')
        report['nodes'].append(entry)
        used_files[fn] = entry

    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    print('nodes:', len(report['nodes']), 'papers:', len(papers))
    print('written:', OUT)
    # ASCII summary
    for e in report['nodes']:
        print('%-40s ids=%d urls=%d prefix=%d mentions=%d section=%s' % (
            e['node'], len(e['arxiv_ids']), len(e['urls']),
            len(e['prefix_candidates']), len(e['title_mentions']), e['has_section']))


if __name__ == '__main__':
    main()
