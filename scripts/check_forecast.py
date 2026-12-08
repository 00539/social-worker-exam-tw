# -*- coding: utf-8 -*-
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__))
b = sys.argv[1]
src = json.load(open(os.path.join(H, '..', 'build', 'forecast', b + '.json'), encoding='utf-8'))
o = json.load(open(os.path.join(H, 'forecast', b + '.json'), encoding='utf-8'))
bad = []
if o.get('subject') != src['subject']: bad.append('subject')
T = o.get('topics', [])
if not 12 <= len(T) <= 18: bad.append('topics數量 %d' % len(T))
names = {c['name'] for c in src['concepts']}
for t in T:
    if t.get('name') not in names: bad.append('考點名稱不在輸入：%s' % t.get('name'))
    if t.get('level') not in ('高', '中'): bad.append('level:%s' % t.get('name'))
    if len(t.get('reason', '')) < 20 or not 3 <= len(t.get('points', [])) <= 7 or len(t.get('how', '')) < 15: bad.append('內容不足：%s' % t.get('name'))
E = o.get('essays', [])
if len(E) != 4: bad.append('essays數量 %d' % len(E))
for e in E:
    if len(e.get('question', '')) < 30 or len(e.get('why', '')) < 30 or not 4 <= len(e.get('outline', [])) <= 8 or len(e.get('keywords', [])) < 4 or e.get('confidence') not in ('高', '中', '低'): bad.append('申論不足：%s' % e.get('title'))
if not 3 <= len(o.get('watch', [])) <= 6: bad.append('watch')
if len(o.get('note', '')) < 80: bad.append('note')
print('考點', len(T), '申論', len(E), '問題', len(bad))
for x in bad[:12]: print('  ', x)
sys.exit(1 if bad else 0)
