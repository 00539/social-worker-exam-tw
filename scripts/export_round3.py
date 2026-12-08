# -*- coding: utf-8 -*-
"""第三輪：從 app/questions.js 匯出
  1. 詳解批次（111–115 年、仍列考 5 科、未修法題）  → build/d3/dNN.json
  2. 猜題統計（各科考點逐年題數、趨勢）              → build/forecast/fN.json
  3. 必背法條各組的輸入（法規名單、考過的題數）       → build/memo/mN.json
"""
import json, os, re, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
B = os.path.join(ROOT, 'build')

js = open(os.path.join(ROOT, 'app', 'questions.js'), encoding='utf-8').read()
db = json.loads(js[js.index('{'):js.rindex('}') + 1])
EX, SUB, CONS = db['exams'], db['subjects'], db['cons']
LIVE = [s for s in SUB if s != '社會工作管理']
qid = lambda r: '%s|%s|%d' % (EX[r[0]], SUB[r[1]], r[2])
yr = lambda r: int(EX[r[0]][:3])

for d in ('d3', 'forecast', 'memo'):
    os.makedirs(os.path.join(B, d), exist_ok=True)

# ── 1. 詳解批次 ───────────────────────────
fixed = set(db['lawfix'])
pick = [r for r in db['rows'] if SUB[r[1]] in LIVE and yr(r) >= 111 and qid(r) not in fixed]
pick.sort(key=lambda r: (SUB[r[1]], EX[r[0]], r[2]))
N = 100
for k in range(0, len(pick), N):
    out = []
    for r in pick[k:k + N]:
        out.append({'id': qid(r), 'subject': SUB[r[1]], 'exam': EX[r[0]], 'stem': r[3],
                    'options': r[4], 'answer': r[5],
                    'concepts': [CONS[i][1] for i in (r[8] or [])],
                    'why': r[12][0] if r[12] else '', 'law': r[12][1] if r[12] else ''})
    json.dump(out, open(os.path.join(B, 'd3', 'd%02d.json' % (k // N + 1)), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
print('詳解題數', len(pick), '批數', (len(pick) + N - 1) // N)

# ── 2. 猜題統計 ──────────────────────────
news = db['news']
ess = db['ess']
for n, s in enumerate(LIVE, 1):
    si = SUB.index(s)
    rows = [r for r in db['rows'] if r[1] == si]
    exams = sorted({EX[r[0]] for r in rows})
    stat = collections.defaultdict(lambda: collections.Counter())
    papers = collections.defaultdict(set)
    ex_by_con = collections.defaultdict(list)
    for r in rows:
        for i in (r[8] or []):
            stat[i][yr(r)] += 1
            papers[i].add(EX[r[0]])
            if yr(r) >= 111 and len(ex_by_con[i]) < 4:
                ex_by_con[i].append(r[3][:80])
    cons = []
    for i, c in stat.items():
        y = {k: c.get(k, 0) for k in range(106, 116)}
        recent = sum(y[k] for k in range(111, 116))
        old = sum(y[k] for k in range(106, 111))
        last2 = y[114] + y[115]
        first3 = y[111] + y[112] + y[113]
        trend = '升溫' if last2 / 2 > first3 / 3 * 1.3 else ('降溫' if last2 / 2 < first3 / 3 * 0.6 else '穩定')
        if recent == 0 and old >= 4:
            trend = '久未考'
        cons.append({'group': CONS[i][0], 'name': CONS[i][1], 'recent5': recent, 'old5': old,
                     'papers': len(papers[i]), 'of': len(exams), 'byYear': y, 'trend': trend,
                     'recent_stems': ex_by_con[i]})
    cons.sort(key=lambda c: (-c['recent5'], -c['papers']))
    esy = [{'exam': EX[e[0]], 'no': e[2], 'text': e[3][:260], 'pts': e[4]} for e in ess if SUB[e[1]] == s]
    json.dump({'subject': s, 'exams': exams, 'concepts': cons[:40],
               'concepts_cold': [c for c in cons if c['trend'] == '久未考'][:12],
               'essays': esy,
               'news': [{k: v for k, v in x.items() if k in ('date', 'title', 'summary', 'angle')}
                        for x in news if s in x.get('subjects', [])],
               'amendments': [{'law': a[0], 'date': a[1], 'scope': a[2]} for a in db['laws']]
               if s == '社會政策與社會立法' else []},
              open(os.path.join(B, 'forecast', 'f%d.json' % n), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(s, '考點', len(cons), '申論', len(esy), '時事', sum(1 for x in news if s in x.get('subjects', [])))

# ── 3. 必背法條輸入 ──────────────────────
GROUPS = [
    ['社會救助法', '社會工作師法', '社會工作倫理守則', '志願服務法'],
    ['兒童及少年福利與權益保障法', '兒童及少年性剝削防制條例', '兒童及少年未來教育與發展帳戶條例', '少年事件處理法'],
    ['身心障礙者權益保障法', '身心障礙者權利公約施行法', '老人福利法'],
    ['家庭暴力防治法', '性侵害犯罪防治法', '性騷擾防治法', '性別平等工作法'],
    ['長期照顧服務法', '長期照顧服務機構法', '國民年金法', '特殊境遇家庭扶助條例'],
    ['精神衛生法', '公益勸募條例', '病人自主權利法', '民法（成年監護、親屬部分）', '就業保險法'],
]
cnt = collections.Counter()
arts = collections.defaultdict(collections.Counter)
for r in db['rows']:
    if not (r[12] and r[12][1]):
        continue
    for part in re.split('[、；;]', r[12][1]):
        m = re.match(r'(.+?(?:法|條例|辦法|守則|施行法|細則))\s*(第[^、；;]*)?', part.strip())
        if m:
            cnt[m.group(1)] += 1
            if m.group(2):
                arts[m.group(1)][m.group(2).strip()] += 1
nums = collections.defaultdict(list)
for x in db['nums']:
    nums[x[0]].append({'item': x[1], 'rule': x[2], 'art': x[3], 'trap': x[4]})
amend = {a[0]: {'date': a[1], 'scope': a[2]} for a in db['laws']}
for n, g in enumerate(GROUPS, 1):
    out = []
    for law in g:
        key = law.split('（')[0]
        out.append({'law': law, 'questions_total': cnt.get(key, 0),
                    'articles_tested': arts[key].most_common(25),
                    'verified_numbers': nums.get(key, []),
                    'amendment': amend.get(key)})
    json.dump(out, open(os.path.join(B, 'memo', 'm%d.json' % n), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('必背法條組', len(GROUPS))
