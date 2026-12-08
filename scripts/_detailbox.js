var DT_STATE=0;
function loadDetail(){
  if(DT_STATE) return; DT_STATE=1;
  var sc=document.createElement('script'); sc.src='detail.js?v=r4'; sc.async=true;
  sc.onload=function(){ DT_STATE=2; }; document.head.appendChild(sc);
}
function detailBox(q){
  if(!window.__DT){ loadDetail(); return null; }
  var d=window.__DT[q.id]; if(!d) return null;
  var opts=d[2]||{}, ans=String(q.ans||'');
  var body=el('div',{cls:'dtb'},[
    el('div',{cls:'kp',text:'考點：'+d[0]}),
    el('div',{text:d[1]})
  ]);
  Object.keys(opts).forEach(function(k){
    body.appendChild(el('div',{cls:'dopt'+(ans.indexOf(k)>=0?' right':'')},[el('b',{text:k+'　'}),document.createTextNode(opts[k])]));
  });
  if(d[3]) body.appendChild(el('div',{cls:'tipb'},[el('b',{text:'記憶方法　'}),document.createTextNode(d[3])]));
  if(d[4]) body.appendChild(el('div',{cls:'doubt',text:'⚑ 疑義提醒：'+d[4]}));
  return el('details',{cls:'dt'},[el('summary',{text:'詳細解說（每個選項為什麼對／錯）'}),body]);
}
