(() => {
  'use strict';
  const own=document.getElementById('literature'), field=document.getElementById(own?'paper-term':'topic-query');
  const items=window.TwinkleCatalogue;
  if (!field || !items) return;
  const prefix=document.currentScript.dataset.base || '';
  const lang=()=>document.documentElement.lang.startsWith('zh');
  let out, status;
  if(own){
    own.hidden=false;
    out=document.getElementById('paper-results');
    status=document.getElementById('paper-count');
    document.getElementById('show-clear').onclick=()=>{field.value='';draw();field.focus()};
    field.value=(new URLSearchParams(location.search).get('q')||'').slice(0,220);
  }else{
    const p=document.createElement('div');p.className='quick-papers';
    out=document.createElement('ul');status=document.createElement('p');
    status.setAttribute('aria-live','polite');p.append(status,out);
    field.closest('#topic-finder').after(p);
    p.hidden=true;
    new MutationObserver(draw).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
    field.closest('#topic-finder').querySelector('button').addEventListener('click',()=>queueMicrotask(draw));
  }
  const aliases={'Book':'原书书目','Worked reading':'精读笔记','Method guide':'方法','Prior work':'相关工作','Collection':'专题索引'};
  const common=new Set('a an to the and with of on language for at than how do does is can from in paper papers llm llms large models arxiv org research dataset code github using https pdf abs by'.split(' '));
  const norm=t=>t.normalize('NFKC').toLowerCase().replace(/τ/g,'tau').replace(/[^a-z0-9\u3400-\u9fff]+/g,' ').trim();
  function words(t) {
    return new Set(norm(t).split(' ').flatMap(w=>{
      if(!w || common.has(w)) return [];
      if(/^[\u3400-\u9fff]{3,}$/.test(w))return [w,...Array.from(w.slice(1),(_,i)=>w.slice(i,i+2))];
      return [w.length>5?w.replace(/s$/,''):w];
    }));
  }
  const db=items.map(([kind,title,url,meta,desc])=>({kind,title,url,meta,head:norm(title),full:norm(desc+' '+meta),a:words(title),b:words(desc+' '+meta)}));
  function rank(q){
    const s=norm(q),parts=Array.from(words(q)),id=q.match(/\b\d{4}\.\d{4,5}/);
    if(!s)return [];
    const rows=[];
    for(const r of db){
      if(id && !r.full.includes(norm(id[0])))continue;
      let score=0,n=0;
      for(const w of parts){if(r.a.has(w)){score+=9;n++}else if(r.b.has(w)){score+=4;n++}}
      const exact=r.head===s;
      const phrase=r.head.includes(s)||r.full.includes(s);
      if(!exact && !phrase && (!n||n<Math.ceil(parts.length*0.44)))continue;
      score+=n*14+(exact?500:0)+(phrase?45:0)+(r.kind==='Worked reading'?15:r.kind==='Method guide'?5:0);
      if(r.kind==='Collection' && r.head.startsWith(s))score+=20;
      if(r.meta.includes('Withdrawn')&&!exact)score-=10;
      rows.push({r,score});
    }
    return rows.sort((a,b)=>b.score-a.score);
  }
  const anchor=(label,url)=>{const a=document.createElement('a');a.textContent=label;a.href=/^https?:\/\//.test(url)?url:prefix+url;return a};
  function draw(){
    out.replaceChildren();status.replaceChildren();
    const q=field.value.trim().slice(0,220);
    if(!own)out.parentElement.hidden=true;
    if(!q)return;
    const rows=rank(q);
    if(!own && !rows.length)return;
    if(!own)out.parentElement.hidden=false;
    const limit=own?30:3, cn=lang();
    if(own){
      status.textContent=rows.length?(rows.length+' matching entries'+(rows.length>limit?' · showing the first 30. Add a method name to narrow the list.':'')):'No close match. Try a shorter title, an arXiv ID or a benchmark name.';
    } else status.append(anchor(cn?'匹配的论文与方法 →':'Matching papers and methods →','llm-papers.html?q='+encodeURIComponent(q)+'#literature'));
    for(const {r} of rows.slice(0,limit)){
      const li=document.createElement('li'),sm=document.createElement('small');
      sm.textContent=(cn?aliases[r.kind]:r.kind)+' · '+r.meta;
      li.append(anchor(r.title,r.url),sm);out.appendChild(li);
    }
  }
  field.addEventListener('input',draw);
  draw();
})();
