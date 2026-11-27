import csv, os, re
vault=os.getcwd()
rows=[r for r in csv.DictReader(open(os.path.join(vault,'论文PDF','manifest.csv'),encoding='utf-8-sig')) if r.get('status')=='downloaded' and r.get('local_file')]
all_pdfs={r['local_file'].replace('\\','/'):r for r in rows}
linked={}
for d in ['语义路由','时序预测','异常检测']:
    folder=os.path.join(vault,'图谱',d,'关键词')
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith('.md'): continue
        text=open(os.path.join(folder,fn),encoding='utf-8').read()
        for m in re.finditer(r'\[\[(论文PDF/[^\]]+\.pdf)(?:\|[^\]]+)?\]\]', text):
            linked.setdefault(m.group(1), []).append(d+'/'+fn[:-3])
print('已下载 PDF:', len(all_pdfs), '| 已被节点链接:', len(linked), '| 未被任何节点链接:', len(all_pdfs)-len(linked))
print('未被链接的 PDF:')
for p,r in sorted(all_pdfs.items()):
    if p not in linked:
        print('  -', r['direction'], r['year'], r['title'][:90])
print('\n跨方向检查:')
for p in linked:
    if p not in all_pdfs: print('  ERROR not in manifest:', p)