import csv, json, os, re, sys, hashlib
sys.stdout.reconfigure(encoding='utf-8')
V = os.getcwd()
ND = os.path.join(V,'图谱','异常检测','关键词')
PDF = os.path.join(V,'论文PDF','异常检测')
# 1) 全 23 节点禁止串检查
bad = []
for fn in os.listdir(ND):
    t = open(os.path.join(ND,fn),encoding='utf-8').read()
    for s in ('00_论文清单','manifest.csv'):
        if s in t: bad.append((fn,s))
print('forbidden-in-all-23:', bad or 'NONE')
# 2) 节点目录文件清单（无多余备份文件）
print('node dir files:', len(os.listdir(ND)), 'all .md:', all(f.endswith('.md') for f in os.listdir(ND)))
# 3) 已下载 43 篇中未被任何节点链接的 PDF
mapping = json.load(open('.dsh-work/task-pdf-links/异常检测-mapping.json',encoding='utf-8'))
linked = set()
for v in mapping['mapping'].values():
    for x in v: linked.add(os.path.basename(x['local_file']))
rows = [r for r in csv.DictReader(open('论文PDF/manifest.csv',encoding='utf-8-sig'))
        if r.get('direction')=='异常检测' and r.get('status')=='downloaded' and r.get('local_file')]
unlinked = sorted(os.path.basename(r['local_file']) for r in rows if os.path.basename(r['local_file']) not in linked)
print('downloaded=%d linked=%d unlinked=%d' % (len(rows), len(linked), len(unlinked)))
for u in unlinked: print('  UNLINKED', u)
# 4) 每节点链接数
print('per-node counts:', {k: len(v) for k,v in mapping['mapping'].items() if v})
# 5) 重复链接检查
dup = [fn for fn in os.listdir(ND) if len(re.findall(r'^- \[\[论文PDF/异常检测/', open(os.path.join(ND,fn),encoding='utf-8').read(), re.M)) != len(set(re.findall(r'^- \[\[论文PDF/异常检测/([^|\]]+)', open(os.path.join(ND,fn),encoding='utf-8').read(), re.M)))]
print('nodes-with-duplicate-pdf-link:', dup or 'NONE')
# 6) 全局同名 PDF 检查（确保链接不歧义）
import collections
names = collections.Counter()
for root,_,files in os.walk(os.path.join(V,'论文PDF')):
    for f in files: names[f]+=1
print('duplicate pdf basenames across 论文PDF:', [n for n,c in names.items() if c>1] or 'NONE')
# 7) 追加块首尾字节
for fn in ['TSB-AD.md','视觉与工业异常检测.md']:
    t = open(os.path.join(ND,fn),encoding='utf-8').read()
    i = t.index('\n## 本地论文 PDF')
    print('---',fn,'join repr:',repr(t[i-2:i+30]))
    print('   tail repr:',repr(t[-90:]))