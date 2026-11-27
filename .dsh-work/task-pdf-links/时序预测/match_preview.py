#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""时序预测 26 节点 <-> 论文PDF 匹配（只读预览，不写节点）。"""
import csv
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(r'C:\Users\BTPA\Documents\Obsidian Vault\inline review')
NODE_DIR = ROOT / '图谱' / '时序预测' / '关键词'
MANIFEST = ROOT / '论文PDF' / 'manifest.csv'
TMP = ROOT / '.dsh-work' / 'task-pdf-links' / '时序预测'
TMP.mkdir(parents=True, exist_ok=True)

ID_RE = re.compile(r'\d{4}\.\d{4,5}')
ARXIV_URL_RE = re.compile(r'arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})(?:v\d+)?', re.I)
ARXIV_TXT_RE = re.compile(r'arXiv\s*[:：]\s*(\d{4}\.\d{4,5})(?:v\d+)?', re.I)
URL_RE = re.compile(r'https?://[^\s<>"\'）)\]】，。；、]+')


def norm_url(u: str) -> str:
    u = u.strip().rstrip('/')
    u = re.sub(r'^https?://', '', u, flags=re.I)
    return u.lower()


def load_manifest():
    with open(MANIFEST, encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    ts = [r for r in rows
          if r['direction'] == '时序预测'
          and r['status'] == 'downloaded'
          and r['local_file'].strip()]
    return ts


def frontmatter_aliases(text: str):
    """极简解析 frontmatter 中的 aliases 列表。"""
    lines = text.splitlines()
    if not lines or lines[0].strip() != '---':
        return []
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == '---':
            end = i
            break
    if end is None:
        return []
    aliases = []
    in_alias = False
    for ln in lines[1:end]:
        if re.match(r'^aliases\s*:', ln):
            in_alias = True
            continue
        if in_alias:
            m = re.match(r'^\s+-\s*"?(.*?)"?\s*$', ln)
            if m:
                aliases.append(m.group(1).strip())
            elif ln and not ln.startswith(' ') and ':' in ln:
                in_alias = False
    return aliases


def title_prefix_hit(names, title):
    """节点名/aliases 与标题的强前缀匹配。返回是否命中。"""
    t = title.strip()
    for n in names:
        n = n.strip()
        if not n:
            continue
        if t.lower() == n.lower():
            return True
        if t.lower().startswith(n.lower()):
            rest = t[len(n):]
            # 强前缀：后面必须是词边界（空格/冒号/左括号/破折号），连字符不算
            if rest[:1] in ' :：(（—–·':
                return True
    return False


def short_title(title: str) -> str:
    t = re.split(r'[:：]', title, maxsplit=1)[0].strip()
    if len(t) <= 60:
        return t
    cut = t[:60]
    sp = cut.rfind(' ')
    if sp >= 40:
        cut = cut[:sp]
    return cut.strip()


def main():
    rows = load_manifest()
    by_id = {}
    for r in rows:
        aid = (r['arxiv_id'] or '').strip()
        if aid:
            by_id[aid] = r
    by_url = {}
    for r in rows:
        ou = (r['original_url'] or '').strip()
        if ou:
            by_url.setdefault(norm_url(ou), []).append(r)

    result = {}
    report = []
    for p in sorted(NODE_DIR.glob('*.md')):
        text = p.read_text(encoding='utf-8')
        name = p.stem
        aliases = frontmatter_aliases(text)
        names = [name] + aliases

        hits = {}   # local_file -> set(reason)
        ids_found = set()
        urls_found = set()
        for m in ARXIV_URL_RE.finditer(text):
            ids_found.add(m.group(1))
        for m in ARXIV_TXT_RE.finditer(text):
            ids_found.add(m.group(1))
        for m in URL_RE.finditer(text):
            u = m.group(0)
            urls_found.add(u)
            for mid in ID_RE.finditer(u):
                ids_found.add(mid.group(0))

        for aid in sorted(ids_found):
            r = by_id.get(aid)
            if r:
                hits.setdefault(r['local_file'], set()).add('arxiv:' + aid)

        for u in urls_found:
            for r in by_url.get(norm_url(u), []):
                hits.setdefault(r['local_file'], set()).add('url')

        prefix_hits = [r for r in rows if title_prefix_hit(names, r['title'])]
        prefix_only = [r for r in prefix_hits if r['local_file'] not in hits]
        prefix_used = []
        # 仅在唯一明确且该论文尚未通过 arXiv/URL 命中时，用标题前缀补强
        if len(prefix_hits) == 1:
            r = prefix_hits[0]
            if r['local_file'] not in hits:
                hits.setdefault(r['local_file'], set()).add('title-prefix')
                prefix_used.append(r['title'])

        matched = []
        for lf, reasons in hits.items():
            row = next(r for r in rows if r['local_file'] == lf)
            matched.append({
                'year': row['year'],
                'title': row['title'],
                'arxiv_id': row['arxiv_id'],
                'local_file': row['local_file'],
                'file_name': pathlib.PurePosixPath(row['local_file']).name,
                'short_title': short_title(row['title']),
                'reasons': sorted(reasons),
            })
        matched.sort(key=lambda x: (x['year'], x['title']))
        result[name] = {
            'file': str(p.relative_to(ROOT)).replace('\\', '/'),
            'matched': matched,
        }
        report.append({
            'node': name,
            'ids_found': sorted(ids_found),
            'urls': sorted(urls_found),
            'prefix_hits': [r['title'] for r in prefix_hits],
            'prefix_used': prefix_used,
            'matched': matched,
        })

    out = TMP / 'match-preview.json'
    out.write_text(json.dumps({'rows': report, 'summary': result}, ensure_ascii=False, indent=2),
                   encoding='utf-8')

    total = 0
    unmatched = []
    for rep in report:
        n = len(rep['matched'])
        total += n
        if n == 0:
            unmatched.append(rep['node'])
        ids = ', '.join(rep['ids_found']) if rep['ids_found'] else '-'
        print(f"{rep['node']}: {n} 篇 | ids={ids}")
        for m in rep['matched']:
            print(f"    - {m['year']} | {m['file_name']} | {m['short_title']} | {'+'.join(m['reasons'])}")
        if rep['prefix_used']:
            print(f"    [title-prefix 补强] {rep['prefix_used']}")
    print('---')
    print('节点数:', len(report), '| 有链接节点:', len(report) - len(unmatched),
          '| 链接总数:', total, '| 未匹配:', unmatched)
    print('preview json:', out)


if __name__ == '__main__':
    main()
