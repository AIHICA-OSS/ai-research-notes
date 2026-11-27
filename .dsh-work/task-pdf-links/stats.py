import csv, os, re
vault=os.getcwd()
rows=[r for r in csv.DictReader(open(os.path.join(vault,'论文PDF','manifest.csv'),encoding='utf-8-sig')) if r.get('status')=='downloaded' and r.get('local_file')]
allp={r['local_file'].replace('\\','/'):r for r in rows}
links={} ; nodes=set()
for d in ['语义路由','时序预测','异常检测']:
    for fn in os.listdir(os.path.join(vault,'图谱',d,'关键词')):
        if not fn.endswith('.md'): continue
        rel=d+'/'+fn[:-3]
        text=open(os.path.join(vault,'图谱',d,'关键词',fn),encoding='utf-8').read()
        for m in re.finditer(r'\[\[(论文PDF/[^\]]+\.pdf)(?:\|[^\]]+)?\]\]', text):
            links.setdefault(m.group(1),[]).append(rel); nodes.add(rel)
print('节点总数=79 有PDF链接节点=%d 无链接节点=%d' % (len(nodes), 79-len(nodes)))
print('PDF链接总数=%d 涉及不同PDF=%d/%d' % (sum(len(v) for v in links.values()), len(links), len(allp)))
# 平均每个节点链接数
print('平均每节点链接=%.1f' % (sum(len(v) for v in links.values())/max(1,len(nodes))))