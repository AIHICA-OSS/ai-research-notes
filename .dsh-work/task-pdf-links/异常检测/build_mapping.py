# -*- coding: utf-8 -*-
"""Task-13: 异常检测 节点 ↔ 本地论文 PDF 匹配（dry-run + apply）。

规则（宁缺勿错）：
1. arXiv ID: arxiv.org/(abs|pdf|html)/<id>、arXiv[:：]<id>、URL 内 \d{4}\.\d{4,5}
2. 正文 URL 与 manifest.original_url 规范化（去尾部 /、忽略 http/https）后精确比对
3. 补强（保守）：仅当节点无规则 1/2 命中时，节点名/aliases 去括注后与 manifest.title
   强前缀匹配（前缀 >=6 字符且在词边界），且唯一命中才采用
4. 去重，按 (year, title) 升序
只写 图谱/异常检测/关键词/*.md，追加小节；已有 `## 本地论文 PDF` 则跳过。
"""
import csv, json, os, re, sys

VAULT = os.getcwd()
NODE_DIR = os.path.join(VAULT, '图谱', '异常检测', '关键词')
MANIFEST = os.path.join(VAULT, '论文PDF', 'manifest.csv')
WORK = os.path.join(VAULT, '.dsh-work', 'task-pdf-links', '异常检测')
BASELINE = os.path.join(VAULT, '.dsh-work', 'task-pdf-links', 'baseline-nodes', '异常检测')
MAPPING_JSON = os.path.join(VAULT, '.dsh-work', 'task-pdf-links', '异常检测-mapping.json')
PDF_DIR = os.path.join(VAULT, '论文PDF', '异常检测')
SECTION = '## 本地论文 PDF'
APPLY = '--apply' in sys.argv

os.makedirs(WORK, exist_ok=True)

# ---------- helpers ----------
def normalize_url(u):
    u = (u or '').strip().rstrip('/')
    u = re.sub(r'(?i)^https?://', '', u)
    return u.lower()


# ---------- manifest ----------
with open(MANIFEST, encoding='utf-8-sig', newline='') as f:
    all_rows = list(csv.DictReader(f))
rows = [r for r in all_rows
        if r.get('direction') == '异常检测'
        and r.get('status') == 'downloaded'
        and (r.get('local_file') or '').strip()]
rows_by_file = {}
for r in rows:
    lf = r['local_file'].strip()
    rows_by_file[lf] = r

by_id = {}
by_url = {}
for r in rows:
    aid = (r.get('arxiv_id') or '').strip()
    if aid:
        by_id.setdefault(aid, []).append(r)
    u = normalize_url(r.get('original_url') or '')
    if u:
        by_url.setdefault(u, []).append(r)


def pdf_name(r):
    return os.path.basename(r['local_file'].strip())


def short_title(title):
    t = title.strip()
    t = re.split(r'[:：]', t, maxsplit=1)[0].strip()
    return t[:60]


# ---------- node parsing ----------
def read_text(p):
    with open(p, encoding='utf-8', newline='') as f:
        return f.read()


def frontmatter_aliases(text):
    if not text.startswith('---'):
        return []
    end = text.find('\n---', 3)
    if end < 0:
        return []
    fm = text[3:end]
    aliases = []
    in_alias = False
    for line in fm.splitlines():
        stripped = line.strip()
        if re.match(r'^aliases\s*:', stripped):
            in_alias = True
            continue
        if in_alias:
            m = re.match(r'^-\s*["\']?(.*?)["\']?\s*$', stripped)
            if m and line.startswith((' ', '\t')):
                aliases.append(m.group(1).strip())
            elif stripped and not line.startswith((' ', '\t')):
                in_alias = False
    return aliases


ARXIV_PATTERNS = [
    r'(?i)arxiv(?:\.org)?/(?:abs|pdf|html)/(\d{4}\.\d{4,5})',
    r'(?i)arxiv\s*[:：]\s*(\d{4}\.\d{4,5})',
]
URL_RE = re.compile(r'https?://[^\s)\]>"\'）]+')


def extract_arxiv_ids(text):
    ids = set()
    for pat in ARXIV_PATTERNS:
        for m in re.finditer(pat, text):
            ids.add(m.group(1))
    # URL 内的 \d{4}\.\d{4,5}（规则1第三项）
    for u in URL_RE.findall(text):
        for m in re.finditer(r'\b(\d{4}\.\d{4,5})\b', u):
            ids.add(m.group(1))
    return ids


def extract_urls(text):
    urls = set()
    for u in URL_RE.findall(text):
        u = u.rstrip('.,;:')
        urls.add(normalize_url(u))
    return urls


def clean_key(k):
    k = re.sub(r'（[^）]*）|\([^)]*\)', '', k).strip()
    return k.lower()


def title_prefix_matches(keys, explicit_file_set):
    hits = {}
    for r in rows:
        title = (r.get('title') or '').strip().lower()
        if not title:
            continue
        for k in keys:
            if len(k) < 6:
                continue
            if title.startswith(k):
                nxt = title[len(k):len(k) + 1]
                if nxt and (nxt.isalnum() or nxt in '_-'):
                    continue  # 必须词边界
                hits.setdefault(r['local_file'], set()).add(k)
                break
    if len({r for r in rows if r['local_file'] in hits}) == 1:
        return hits
    return {}


node_files = sorted(fn for fn in os.listdir(NODE_DIR) if fn.endswith('.md'))
baseline_files = sorted(os.listdir(BASELINE))
assert node_files == baseline_files, (node_files, baseline_files)
report = {}
to_append = {}
stats = {'nodes': 0, 'matched_nodes': 0, 'pdf_links': 0}

for fn in node_files:
    path = os.path.join(NODE_DIR, fn)
    text = read_text(path)
    stats['nodes'] += 1
    matches = {}  # local_file -> {'row': r, 'via': [..]}
    ids = extract_arxiv_ids(text)
    for aid in sorted(ids):
        for r in by_id.get(aid, []):
            rec = matches.setdefault(r['local_file'], {'row': r, 'via': []})
            rec['via'].append('arxiv:' + aid)
    urls = extract_urls(text)
    for u in sorted(urls):
        for r in by_url.get(u, []):
            rec = matches.setdefault(r['local_file'], {'row': r, 'via': []})
            rec['via'].append('url:' + r['original_url'].strip())
    if not matches:
        keys = [clean_key(fn[:-3])]
        for a in frontmatter_aliases(text):
            keys.append(clean_key(a))
        keys = sorted({k for k in keys if k})
        prefix_hits = title_prefix_matches(keys, set())
        for lf in prefix_hits:
            r = rows_by_file[lf]
            matches[lf] = {'row': r, 'via': ['title-prefix:' + '/'.join(sorted(prefix_hits[lf]))]}
    if not matches:
        report[fn[:-3]] = {'status': 'unmatched', 'links': [], 'arxiv_ids': sorted(ids),
                           'urls_in_manifest': []}
        continue
    links = []
    for lf, rec in matches.items():
        r = rec['row']
        links.append({
            'file': lf,
            'pdf': pdf_name(r),
            'year': r['year'].strip(),
            'title': r['title'].strip(),
            'short': short_title(r['title']),
            'via': sorted(set(rec['via'])),
        })
    links.sort(key=lambda x: (int(x['year']) if x['year'].isdigit() else 9999,
                              x['title'].lower()))
    report[fn[:-3]] = {'status': 'matched', 'links': links,
                       'arxiv_ids': sorted(ids),
                       'urls_in_manifest': sorted(u for u in urls if u in by_url)}
    stats['matched_nodes'] += 1
    stats['pdf_links'] += len(links)

    if SECTION in text:
        report[fn[:-3]]['status'] = 'skipped-existing-section'
        continue
    block = '\n' + SECTION + '\n\n' + '\n'.join(
        '- [[论文PDF/异常检测/%s|%s · %s]]' % (l['pdf'], l['year'], l['short']) for l in links) + '\n'
    new = text if text.endswith('\n') else text + '\n'
    new = new + block
    to_append[fn] = (text, new, block)

# ---------- pre-write checks ----------
problems = []
for fn, (old, new, block) in to_append.items():
    if block.replace('\n', '') and ('00_论文清单' in block or 'manifest.csv' in block):
        problems.append((fn, 'forbidden link'))
    # 逐字节校验：去掉追加块后应与旧文本完全一致
    if not new.endswith(block) or new[:-len(block)] != old:
        problems.append((fn, 'append reconstruction mismatch'))
    for line in block.splitlines():
        m = re.match(r'^- \[\[论文PDF/异常检测/([^|\]]+)\|', line)
        if m:
            target = os.path.join(PDF_DIR, m.group(1))
            if not os.path.isfile(target):
                problems.append((fn, 'missing target: ' + m.group(1)))

# ---------- output ----------
out = []
out.append('APPLY=%s  manifest d/l rows=%d  nodes=%d  matched_nodes=%d  links=%d  files_to_write=%d'
           % (APPLY, len(rows), stats['nodes'], stats['matched_nodes'], stats['pdf_links'],
              len(to_append)))
out.append('problems: %s' % (problems if problems else 'NONE'))
for name in sorted(report):
    rec = report[name]
    out.append('')
    out.append('[%s] %s  arxiv_ids=%s' % (rec['status'], name, rec['arxiv_ids']))
    for l in rec['links']:
        out.append('   %s | %s · %s | via %s' % (l['pdf'], l['year'], l['short'], l['via']))
report_txt = '\n'.join(out) + '\n'
with open(os.path.join(WORK, 'dryrun_report.txt'), 'w', encoding='utf-8') as f:
    f.write(report_txt)

# mapping json（相对 vault 路径）
mapping = {
    'task': 'task-13',
    'direction': '异常检测',
    'rule': 'arxiv-id / exact-normalized-url / conservative-title-prefix; dedup; sort by (year,title)',
    'manifest_downloaded_rows': len(rows),
    'nodes_total': stats['nodes'],
    'nodes_matched': stats['matched_nodes'],
    'nodes_updated': len(to_append),
    'pdf_links': stats['pdf_links'],
    'mapping': {
        name: [
            {
                'pdf': l['pdf'],
                'year': l['year'],
                'title': l['title'],
                'short_title': l['short'],
                'local_file': l['file'],
                'matched_by': l['via'],
            } for l in report[name]['links']
        ]
        for name in sorted(report)
    },
    'unmatched_nodes': [name for name in sorted(report) if report[name]['status'] == 'unmatched'],
}
if APPLY:
    for fn, (old, new, block) in to_append.items():
        with open(os.path.join(NODE_DIR, fn), 'w', encoding='utf-8', newline='') as f:
            f.write(new)
    mapping['written_files'] = sorted(to_append)
    with open(MAPPING_JSON, 'w', encoding='utf-8') as f:
        json.dump(mapping, f, ensure_ascii=False, indent=1)

print(json.dumps({'apply': APPLY, 'problems': problems,
                  'stats': {'nodes': stats['nodes'], 'matched_nodes': stats['matched_nodes'],
                            'pdf_links': stats['pdf_links'], 'files_to_write': len(to_append)},
                  'report_path': os.path.join(WORK, 'dryrun_report.txt')}, ensure_ascii=False))
