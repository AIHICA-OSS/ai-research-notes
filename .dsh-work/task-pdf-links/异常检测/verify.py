# -*- coding: utf-8 -*-
"""Task-13 自检 v2：基线逐字节比对、链接目标存在性、mapping 一致性、范围外未改。"""
import hashlib, json, os, re, sys, time

VAULT = os.getcwd()
NODE_DIR = os.path.join(VAULT, '图谱', '异常检测', '关键词')
BASELINE = os.path.join(VAULT, '.dsh-work', 'task-pdf-links', 'baseline-nodes', '异常检测')
PDF_DIR = os.path.join(VAULT, '论文PDF', '异常检测')
MAPPING_JSON = os.path.join(VAULT, '.dsh-work', 'task-pdf-links', '异常检测-mapping.json')
SECTION = '## 本地论文 PDF'
OUT = os.path.join(VAULT, '.dsh-work', 'task-pdf-links', '异常检测', 'verify_report.txt')

PEER_SCOPES = ('图谱/语义路由/关键词/', '图谱/时序预测/关键词/')  # 其他并行任务写域

results, errors = [], []


def sha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest().upper()


def rb(p):
    with open(p, 'rb') as f:
        return f.read()


def read_sha_manifest(rel):
    p = os.path.join(VAULT, rel)
    out = []
    with open(p, encoding='utf-8-sig') as f:  # 关键：去 BOM
        for line in f:
            line = line.strip()
            if not line:
                continue
            h, path = line.split(None, 1)
            out.append((h.upper(), path))
    return out


# ---------- 1) 23 节点：剥掉追加小节后与基线逐字节相等 ----------
names = sorted(fn for fn in os.listdir(BASELINE) if fn.endswith('.md'))
assert names == sorted(fn for fn in os.listdir(NODE_DIR) if fn.endswith('.md')), 'node set drift'
changed, unchanged, link_total = [], [], 0
actual_links = {}
for fn in names:
    cur_b = rb(os.path.join(NODE_DIR, fn))
    base_b = rb(os.path.join(BASELINE, fn))
    text = cur_b.decode('utf-8')
    if SECTION in text:
        idx = text.index('\n' + SECTION)  # 追加的 "\n## " 起点
        stripped_b = text[:idx].encode('utf-8')
        if stripped_b != base_b:
            errors.append('BASELINE-MISMATCH: ' + fn)
        changed.append(fn)
        body = text[idx + 1 + len(SECTION):]
        links = re.findall(r'^- \[\[论文PDF/异常检测/([^|\]]+)\|([^\]]*)\]\]$', body, re.M)
        actual_links[fn] = links
        link_total += len(links)
        if SECTION in base_b.decode('utf-8'):
            errors.append('BASELINE-ALREADY-HAD-SECTION: ' + fn)
        if len(links) != len(re.findall(r'^- \[\[', body, re.M)):
            errors.append('UNPARSED-LINK: ' + fn)
        # 空行要求：正文与 "## 本地论文 PDF" 之间恰好一个空行
        # 原文以单个 \n 结尾，追加 "\n## " 后 join 处应为 "...\n\n## "
        if not (text[:idx].endswith('\n') and (idx < 2 or text[idx - 2] != '\n')):
            errors.append('BLANK-LINE-FORMAT: ' + fn)
        # 小节格式：标题下一空行，再列表
        if not body.startswith('\n\n- [[') and body != '\n':
            errors.append('SECTION-FORMAT: ' + fn)
    else:
        unchanged.append(fn)
        if cur_b != base_b:
            errors.append('UNCHANGED-BUT-DIFF: ' + fn)
results.append('1) baseline strip check: files=%d changed=%d unchanged=%d link_total=%d -> %s'
               % (len(names), len(changed), len(unchanged), link_total,
                  'PASS' if not any(e.startswith('BASELINE-MISMATCH') for e in errors) else 'FAIL'))
results.append('   changed (%d): %s' % (len(changed), ', '.join(f[:-3] for f in changed)))
results.append('   unchanged (%d): %s' % (len(unchanged), ', '.join(f[:-3] for f in unchanged)))

# ---------- 2) 链接目标存在性 + 只指向 论文PDF/异常检测/ ----------
targets = []
for fn, links in actual_links.items():
    for target, label in links:
        targets.append(target)
        p = os.path.join(PDF_DIR, target)
        if not os.path.isfile(p):
            errors.append('MISSING-TARGET: %s -> %s' % (fn, target))
        if os.path.basename(p) != target or os.path.dirname(p) != PDF_DIR:
            errors.append('OUTSIDE-PDF-DIR: ' + target)
        if not re.match(r'^\d{4}_.+\.pdf$', target):
            errors.append('ODD-FILENAME: ' + target)
        if re.search(r'[|#\[\]]', target):
            errors.append('BAD-TARGET-NAME: ' + target)
        if not re.match(r'^\d{4} · .{1,60}$', label):
            errors.append('BAD-LABEL: %s -> %r' % (target, label))
results.append('2) targets: total=%d exists=%d only-in-PDF_DIR=%s unique_pdfs=%d'
               % (len(targets), sum(os.path.isfile(os.path.join(PDF_DIR, t)) for t in targets),
                  all(os.path.dirname(os.path.join(PDF_DIR, t)) == PDF_DIR for t in targets),
                  len(set(targets))))

# ---------- 3) 禁止串 ----------
for fn in changed:
    t = open(os.path.join(NODE_DIR, fn), encoding='utf-8').read()
    for bad in ('00_论文清单', 'manifest.csv'):
        if bad in t:
            errors.append('FORBIDDEN-STRING %s in %s' % (bad, fn))
results.append('3) forbidden strings (00_论文清单 / manifest.csv) in changed nodes: %s'
               % ('NONE' if not any(e.startswith('FORBIDDEN') for e in errors) else 'FOUND'))

# ---------- 4) mapping JSON 一致性 ----------
mp = json.load(open(MAPPING_JSON, encoding='utf-8'))
map_links = 0
for fn, links in actual_links.items():
    name = fn[:-3]
    m = mp['mapping'].get(name, [])
    map_links += len(m)
    if sorted(t for t, _ in links) != sorted(x['pdf'] for x in m):
        errors.append('MAPPING-MISMATCH: ' + name)
    for x in m:
        if not os.path.isfile(os.path.join(VAULT, x['local_file'])):
            errors.append('MAPPING-BAD-LOCALFILE: ' + name)
if map_links != link_total or mp['pdf_links'] != link_total or mp['nodes_updated'] != len(changed):
    errors.append('MAPPING-COUNT: json=%d md=%d field=%d updated_field=%d'
                  % (map_links, link_total, mp['pdf_links'], mp['nodes_updated']))
results.append('4) mapping JSON: nodes=%d links=%d matches_edit=%s unmatched=%s'
               % (len(mp['mapping']), map_links, map_links == link_total, mp['unmatched_nodes']))

# ---------- 5) 范围外文件未改 ----------
docs = read_sha_manifest('.dsh-work/task-pdf-links/docs-baseline.sha256')
bad_docs = [p for h, p in docs if sha(os.path.join(VAULT, p.replace('/', os.sep))) != h]
results.append('5a) 7 篇文档/总览 baseline: checked=%d %s'
               % (len(docs), 'IMMUTABLE-OK' if not bad_docs else 'CHANGED: ' + str(bad_docs)))
if bad_docs:
    errors.append('OUTSIDE-MODIFIED(docs): %s' % bad_docs)

base = read_sha_manifest('.dsh-work/task-pdf-links/baseline.sha256')
DIRS = ('语义路由', '时序预测', '异常检测')


def resolve_base_path(rel):
    """baseline.sha256 混合约定：节点条目 = <方向>/<文件名>（实为 图谱/<方向>/关键词/<文件名>），
    其余条目 = vault 根相对路径。"""
    norm = rel.replace('\\', '/')
    parts = norm.split('/')
    if len(parts) == 2 and parts[0] in DIRS:
        p = os.path.join(VAULT, '图谱', parts[0], '关键词', parts[1])
        return p, norm
    return os.path.join(VAULT, norm.replace('/', os.sep)), norm


peer_changed, mine_changed, other_changed = [], [], []
for h, rel in base:
    p, norm = resolve_base_path(rel)
    ok = os.path.isfile(p) and sha(p) == h
    if norm.startswith(tuple(d + '/' for d in DIRS)):
        d = norm.split('/')[0]
        if d == '异常检测':
            # 本任务写域：已在第 1 步用 baseline-nodes 副本剥离追加块后逐字节校验
            if not ok and norm.split('/')[-1][:-3] not in [f[:-3] for f in changed]:
                errors.append('OUTSIDE-MODIFIED(anomaly): ' + norm)
        elif not ok:
            peer_changed.append(norm)
    elif not ok:
        other_changed.append(norm)
if mine_changed:
    errors.append('OUTSIDE-MODIFIED: ' + str(mine_changed))  # 不应出现（已由第1步覆盖）
if other_changed:
    errors.append('OUTSIDE-MODIFIED(other): ' + str(other_changed))
results.append('5b) baseline.sha256 lines=%d; 本任务外异常改动=%s; 并行的他方向节点改动(预期)=%d %s'
               % (len(base), other_changed if other_changed else 'NONE',
                  len(peer_changed), '(语义路由/时序预测，属其他任务)' if peer_changed else ''))

# ---------- 6) 关键文件 mtime/hash 快照 ----------
for rel in ['图谱节点.base', '研究笔记数据库.base', '图谱/00_图谱索引.md', 'README.md',
            'AGENTS.md', '论文PDF/manifest.csv', '论文PDF/00_论文清单.md']:
    p = os.path.join(VAULT, rel.replace('/', os.sep))
    if os.path.isfile(p):
        results.append('6) %s sha256=%s mtime=%s' % (
            rel, sha(p)[:16],
            time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(os.path.getmtime(p)))))
    else:
        errors.append('MISSING: ' + rel)
# 论文PDF 全量：mtime 不得晚于本任务首个写入
first_write = min(os.path.getmtime(os.path.join(NODE_DIR, fn)) for fn in changed)
late_pdf = []
for root, dirs, files in os.walk(os.path.join(VAULT, '论文PDF')):
    for f in files:
        p = os.path.join(root, f)
        if os.path.getmtime(p) > first_write + 1:
            late_pdf.append(os.path.relpath(p, VAULT).replace(os.sep, '/'))
results.append('6b) 论文PDF/** 文件数=%d；晚于本任务首个写入(%s)的文件=%s'
               % (sum(len(fs) for _, _, fs in os.walk(os.path.join(VAULT, '论文PDF'))),
                  time.strftime('%H:%M:%S', time.localtime(first_write)),
                  late_pdf if late_pdf else 'NONE'))
if late_pdf:
    errors.append('PDF-DIR-TOUCHED: ' + str(late_pdf))

# ---------- 7) 编码/结尾 ----------
for fn in changed:
    raw = rb(os.path.join(NODE_DIR, fn))
    if raw.startswith(b'\xef\xbb\xbf'):
        errors.append('BOM: ' + fn)
    try:
        raw.decode('utf-8')
    except UnicodeDecodeError:
        errors.append('NOT-UTF8: ' + fn)
    if not raw.endswith(b'\n'):
        errors.append('NO-TRAILING-NEWLINE: ' + fn)
results.append('7) UTF-8 no-BOM + trailing newline: %s'
               % ('OK' if not any(e.startswith(('BOM', 'NOT-UTF8', 'NO-TRAILING')) for e in errors) else 'FAIL'))

# ---------- 8) 改动清单（我的写域） ----------
results.append('8) 本任务写入 %d 个文件，最小/最大 mtime: %s / %s'
               % (len(changed),
                  time.strftime('%H:%M:%S', time.localtime(min(os.path.getmtime(os.path.join(NODE_DIR, f)) for f in changed))),
                  time.strftime('%H:%M:%S', time.localtime(max(os.path.getmtime(os.path.join(NODE_DIR, f)) for f in changed)))))

verdict = 'PASS' if not errors else 'FAIL'
results.append('')
results.append('ERRORS: ' + (json.dumps(errors, ensure_ascii=False) if errors else 'NONE'))
results.append('VERDICT: ' + verdict)
with open(OUT, 'w', encoding='utf-8') as f:
    f.write('\n'.join(results) + '\n')
print('VERDICT: %s  errors=%d' % (verdict, len(errors)))
print(OUT)
