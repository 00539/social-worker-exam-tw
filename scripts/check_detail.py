# -*- coding: utf-8 -*-
"""檢查詳解檔：python check_detail.py d01"""
import json, os, sys, re
H = os.path.dirname(os.path.abspath(__file__))
b = sys.argv[1]
src = json.load(open(os.path.join(H, '..', 'build', 'd3', b + '.json'), encoding='utf-8'))
out = json.load(open(os.path.join(H, 'detail', b + '.json'), encoding='utf-8'))
ids = [q['id'] for q in src]
miss = [i for i in ids if i not in out]
extra = [k for k in out if k not in ids]
bad = []
for q in src:
    v = out.get(q['id'])
    if v is None:
        continue
    letters = [chr(65 + i) for i in range(len(q['options']))]
    why = []
    if not isinstance(v, dict) or set(v) - {'kp', 'ok', 'opt', 'tip', 'doubt'}:
        why.append('欄位')
    else:
        if not isinstance(v.get('kp'), str) or not 4 <= len(v['kp']) <= 40: why.append('kp')
        if not isinstance(v.get('ok'), str) or len(v['ok']) < 60: why.append('ok太短')
        o = v.get('opt')
        if not isinstance(o, dict) or sorted(o) != letters: why.append('opt鍵')
        else:
            for L, t in o.items():
                if not isinstance(t, str) or len(t) < 14: why.append('opt%s太短' % L)
        for k in ('tip', 'doubt'):
            if k in v and not isinstance(v[k], str): why.append(k)
        txt = json.dumps(v, ensure_ascii=False)
        if '同上' in txt: why.append('同上')
    if why:
        bad.append((q['id'], why))
print('題數', len(ids), '已寫', len(out), '缺', len(miss), '多', len(extra), '格式錯', len(bad))
for x in (miss + extra)[:5]: print('  ', x)
for x in bad[:12]: print('  ', x)
sys.exit(1 if miss or extra or bad else 0)
