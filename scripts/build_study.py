# -*- coding: utf-8 -*-
"""把詳解、必背法條、猜題打包成 app/detail.js 與 app/study.js"""
import json, glob, os, re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def jl(p): return json.load(open(p,encoding='utf-8'))
dt={}
for p in sorted(glob.glob(R+'/scripts/detail/d[0-9][0-9].json')):
    for k,v in jl(p).items():
        dt[k]=[v.get('kp',''),v.get('ok',''),v.get('opt',{}),v.get('tip',''),v.get('doubt','')]
open(R+'/app/detail.js','w',encoding='utf-8').write('window.__DT='+json.dumps(dt,ensure_ascii=False,separators=(',',':'))+';')
memo=[]
for p in sorted(glob.glob(R+'/scripts/memo/m*.json')): memo+=jl(p)
for g in memo:
    if g['law']=='長期照顧服務機構法': g['law']='長期照顧服務機構法人條例'
fc=[]
for p in sorted(glob.glob(R+'/scripts/forecast/f*.json')): fc.append(jl(p))
open(R+'/app/study.js','w',encoding='utf-8').write('window.__ST='+json.dumps({'memo':memo,'forecast':fc},ensure_ascii=False,separators=(',',':'))+';')
print('detail',len(dt),'memo laws',len(memo),'forecast subjects',len(fc))
