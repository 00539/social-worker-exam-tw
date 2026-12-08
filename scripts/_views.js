/* ═══ 必背法條 ═══ */
var MEMO_METHODS=[
  ['數字配口訣','把天數、年齡、人數、比例編成短句，例如低收入戶「六成當底、七成封頂」。同一組數字放一起背，比一條一條背快。'],
  ['對照表背','相似的兩個制度放在一起比：誰通報、幾小時、誰決定、誰負擔。考試愛考「看起來差不多、其實差一個字」的選項。'],
  ['先背架構再背細節','每部法規先記章節順序與一句話主旨（看每組的「整部怎麼記」），再把條號掛上去；細節忘了還能靠架構推回來。'],
  ['錯誤選項反推','看「常見陷阱」：把題庫真正出現過的錯誤寫法背起來，遇到類似選項就警覺。'],
  ['間隔複習','當天背完，隔 1、3、7 天各看一次；再到刷題頁測自己，錯的丟進錯題筆記。'],
  ['蓋住默寫','每天挑 5 條蓋住內容默寫條號與重點，寫不出來的做記號，隔天先複習它們。']
];
function viewMemo(){
  leave(); setProg(0); bar.meta.textContent='必背法條'; CURRENT='memo';
  var M=(window.__ST||{}).memo||[];
  var GROUPS=[['社救・社工師・倫理・志工',0,4],['兒少・少年',4,8],['身權・老人',8,11],['家暴・性侵・性騷・性工',11,15],['長照・年金・特境',15,19],['精神・勸募・病主・民法・就保',19,24]];
  var gi=armed.memoG||0, g=GROUPS[gi];
  var chips=el('div',{cls:'chips'},GROUPS.map(function(x,i){
    return el('button',{cls:'chip mini','aria-pressed':i===gi,text:x[0],onclick:function(){ armed.memoG=i; viewMemo(); }});
  }));
  var input=el('input',{type:'search',value:armed.memoKw||'',placeholder:'搜尋條號或關鍵字，例如：72、通報、陷阱',
    oninput:function(e){ armed.memoKw=e.target.value; render(); }});
  var out=el('div',{cls:'stack',style:'gap:14px'});
  function render(){
    out.innerHTML=''; var k=(armed.memoKw||'').trim(), n=0;
    var laws=k? M : M.slice(g[1],g[2]);
    laws.forEach(function(L){
      var items=(L.items||[]).filter(function(it){ return !k || (L.law+it.art+it.title+it.content+it.mem+(it.trap||'')).indexOf(k)>=0; });
      if(!items.length) return; n+=items.length;
      out.appendChild(el('div',{cls:'card stack',style:'gap:8px'},[
        el('div',{cls:'eyebrow',text:L.amended||''}),
        el('h3',{style:'margin:0;font-family:var(--serif);font-size:21px',text:L.law}),
        el('div',{cls:'muted',text:'考什麼：'+L.overview}),
        L.mem_law? el('div',{cls:'mm-art'},[el('b',{text:'整部怎麼記　'}),document.createTextNode(L.mem_law)]):null,
        el('div',{},[el('a',{href:lawLink(L.law),target:'_blank',rel:'noopener',text:'查「'+L.law+'」現行條文 ↗',style:'color:var(--accent);text-decoration:underline;font-size:13.5px'})])
      ]));
      items.forEach(function(it){
        out.appendChild(el('div',{cls:'mm-art'},[
          el('h4',{},[document.createTextNode(it.art+'　'+it.title), it.tested? el('span',{cls:'tag',text:'近年考過 '+it.tested+' 題'}):null]),
          el('div',{text:it.content}),
          it.mem? el('div',{cls:'mem'},[el('b',{text:'怎麼記　'}),document.createTextNode(it.mem)]):null,
          it.trap? el('div',{cls:'trap'},[el('b',{text:'常見陷阱　'}),document.createTextNode(it.trap)]):null
        ]));
      });
    });
    if(!n) out.appendChild(el('div',{cls:'card muted',text:'找不到符合的條文。'}));
  }
  var how=el('div',{cls:'card stack',style:'gap:8px'},[
    el('div',{cls:'eyebrow',text:'怎麼背'}),
    el('ul',{style:'margin:0 0 0 1.2em;padding:0;line-height:1.9'},MEMO_METHODS.map(function(m){
      return el('li',{},[el('b',{text:m[0]+'：'}),document.createTextNode(m[1])]);
    }))
  ]);
  show([
    el('div',{cls:'sechead'},[el('h2',{text:'必背法條'}),
      el('p',{text:'依近十年題庫整理的高頻條文，附記憶法與常見陷阱。內容為 AI 整理，法規以全國法規資料庫現行條文為準，僅供參考，不負法律責任。'})]),
    how, chips, input, out
  ], true);
  render();
}

/* ═══ 明年猜題 ═══ */
function viewForecast(){
  leave(); setProg(0); bar.meta.textContent='明年猜題'; CURRENT='forecast';
  var F=(window.__ST||{}).forecast||[];
  var si=armed.fcS||0, f=F[si]||F[0];
  var chips=el('div',{cls:'chips'},F.map(function(x,i){
    return el('button',{cls:'chip mini','aria-pressed':i===si,text:x.subject,onclick:function(){ armed.fcS=i; viewForecast(); }});
  }));
  var kids=[
    el('div',{cls:'sechead'},[el('h2',{text:'116 年猜題'}),
      el('p',{text:'依 106–115 年題數、出現頻率、申論輪替與近期時事推測。這是資料分析，不是內部消息，也不保證會考；請當成複習優先順序參考，僅供參考，不負法律責任。'})]),
    chips
  ];
  if(f){
    if(f.note) kids.push(el('div',{cls:'card muted',text:f.note}));
    kids.push(el('div',{cls:'sechead'},[el('h2',{text:'高機率考點'})]));
    (f.topics||[]).forEach(function(t){
      var lc=t.level==='高'?'h':t.level==='中'?'m':'l';
      kids.push(el('div',{cls:'fc-topic'},[
        el('h4',{},[document.createTextNode(t.name),el('span',{cls:'lv '+lc,text:'機率'+t.level})]),
        el('div',{cls:'muted',text:t.reason}),
        el('ul',{},(t.points||[]).map(function(p){return el('li',{text:p});})),
        t.how? el('div',{cls:'mm-art mem',style:'border-top:none;border-right:none;border-bottom:none',text:'可能怎麼考：'+t.how}):null
      ]));
    });
    kids.push(el('div',{cls:'sechead'},[el('h2',{text:'可能的申論題'})]));
    (f.essays||[]).forEach(function(e){
      kids.push(el('div',{cls:'fc-topic'},[
        el('h4',{},[document.createTextNode(e.title),el('span',{cls:'lv m',text:'把握度'+(e.confidence||'')})]),
        el('div',{text:e.question}),
        el('div',{cls:'muted',style:'margin-top:4px',text:'為什麼猜這題：'+e.why}),
        el('div',{style:'margin-top:6px'},[el('b',{text:'擬答架構'}),el('ol',{style:'margin:4px 0 4px 1.4em;padding:0'},(e.outline||[]).map(function(o){return el('li',{text:o});}))]),
        el('div',{cls:'muted',text:'關鍵字：'+(e.keywords||[]).join('、')})
      ]));
    });
    if((f.watch||[]).length){
      kids.push(el('div',{cls:'sechead'},[el('h2',{text:'冷門但值得留意'})]));
      f.watch.forEach(function(w){ kids.push(el('div',{cls:'fc-topic'},[el('h4',{text:w.name}),el('div',{cls:'muted',text:w.why})])); });
    }
  }
  show(kids,true);
}
