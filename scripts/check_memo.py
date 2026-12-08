# -*- coding: utf-8 -*-
import json, os, sys, re
H = os.path.dirname(os.path.abspath(__file__))
b = sys.argv[1]
src = json.load(open(os.path.join(H, '..', 'build', 'memo', b + '.json'), encoding='utf-8'))
out = json.load(open(os.path.join(H, 'memo', b + '.json'), encoding='utf-8'))
bad = []
want = [s['law'] for s in src]
got = [x.get('law') for x in out]
if want != got: bad.append(('法規名單不符', want, got))
for x in out:
    for k in ('law', 'pcode', 'amended', 'overview', 'mem_law', 'items'):
        if k not in x: bad.append((x.get('law'), '缺' + k))
    its = x.get('items', [])
    if len(its) < 8: bad.append((x.get('law'), '條數<8', len(its)))
    for it in its:
        w = []
        if not re.match(r'^第\s?\d+\s?條(之\s?\d+)?$', it.get('art', '')): w.append('art')
        if not 2 <= len(it.get('title', '')) <= 20: w.append('title')
        if not 30 <= len(it.get('content', '')) <= 220: w.append('content')
        if len(it.get('mem', '')) < 22: w.append('mem')
        if set(it) - {'art', 'title', 'content', 'mem', 'trap', 'tested'}: w.append('欄位')
        if '同上' in json.dumps(it, ensure_ascii=False): w.append('同上')
        if w: bad.append((x.get('law'), it.get('art'), w))
print('法規', len(out), '條', sum(len(x.get('items', [])) for x in out), '問題', len(bad))
for x in bad[:12]: print('  ', x)
sys.exit(1 if bad else 0)
