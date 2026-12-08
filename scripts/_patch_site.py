# -*- coding: utf-8 -*-
import re
p='app/index.html'
s=open(p,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:50],s.count(old))
    s=s.replace(old,new)

rep('<script src="questions.js?v=03241ebb8c"></script>',
    '<script src="questions.js?v=03241ebb8c"></script>\n<script src="study.js?v=r4"></script>')

css=open('scripts/_site.css',encoding='utf-8').read()
i=s.index('</style>')
s=s[:i]+css+s[i:]

rep("""    doubt? el('div',{cls:'doubt',text:'⚑ 正解疑義：'+doubt}):null,
    q.mock?""","""    doubt? el('div',{cls:'doubt',text:'⚑ 正解疑義：'+doubt}):null,
    detailBox(q),
    q.mock?""")
rep("function explainBox(q){",open('scripts/_detailbox.js',encoding='utf-8').read()+"\nfunction explainBox(q){")

rep("  {id:'nums',  label:'法規數字',","  {id:'memo',  label:'必背法條', go:function(){ CURRENT='memo'; viewMemo(); }},\n  {id:'forecast',label:'明年猜題', go:function(){ CURRENT='forecast'; viewForecast(); }},\n  {id:'nums',  label:'法規數字',")

rep("    feat('#','法規數字速記',","""    feat('§','必背法條與記憶法','24 部法規逐條整理重點，附口訣、常見陷阱與近年考過幾題。',function(){CURRENT='memo';viewMemo();}),
    feat('✦','116 年猜題','依近十年命題趨勢，列出各科高機率考點與可能的申論題目（資料推測，僅供參考）。',function(){CURRENT='forecast';viewForecast();}),
    feat('#','法規數字速記',""")

views=open('scripts/_views.js',encoding='utf-8').read()
rep("function viewNums(){",views+"\nfunction viewNums(){")
open(p,'w',encoding='utf-8').write(s)
print('ok')
