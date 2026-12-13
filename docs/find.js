(() => {
  'use strict';
  const panel=document.getElementById('topic-finder');
  if (!panel) return;
  const data=JSON.parse(document.getElementById('topic-records').textContent);
  const input=panel.querySelector('input'), out=panel.querySelector('ol');
  const status=panel.querySelector('[role=status]');
  const choose=panel.querySelector('button');
  const stop=new Set('the an and or are for is in on of to a do at how does what which when should why with research project ideas topics can paper papers using llms llm'.split(' '));
  const terms=s=>s.toLowerCase().normalize('NFKC').match(/[a-z0-9]+|[\u3400-\u9fff]+/g)||[];
  const norm=s=>s.replace(/(ing|ed|s)$/,'').replace(/e$/,'');
  const split=s=>Array.from(new Set(terms(s).flatMap(w=>{
    if (/^[\u3400-\u9fff]{3,}$/.test(w)) return [w,...Array.from(w.slice(1),(_,i)=>w.slice(i,i+2))];
    if (stop.has(w)) return [];
    return [w.length>5 && /^[a-z]/.test(w)?norm(w):w];
  })));
  const rows=data.map(x=>({x,sets:[x.name+' '+x.zh+' '+x.title,x.description,x.readings,x.area].map(s=>new Set(split(s)))}));
  function draw(){
    const cn=document.documentElement.lang.toLowerCase().startsWith('zh');
    const q=input.value.trim(), parts=split(q);
    out.replaceChildren();
    status.textContent='';
    choose.hidden=!q;
    input.placeholder=cn?'例如检索拒答、KV cache 或 DPO':'Try RAG abstention, KV cache or DPO';
    if (!q) return;
    const found=[];
    for (const {x,sets} of rows) {
      let points=0,count=0;
      for (const key of parts) {
        const level=sets.findIndex(s=>s.has(key));
        if (level!==-1){count++;points+=[9,5,4,1][level];}
      }
      if(count) found.push({x,count,points});
    }
    found.sort((a,b)=>b.count-a.count||b.points-a.points);
    const picks=found.slice(0,8);
    status.textContent=!found.length ? (cn?'请换一个方法名或更具体的词，也可以直接浏览下方九个方向。':'Try a method name or browse the nine areas below.') :
      (cn?'相关专题，最多显示 8 条':'Related questions · up to 8 results');
    for (const {x} of picks) {
      const item=document.createElement('li'),a=document.createElement('a'),b=document.createElement('a'),intro=document.createElement('span');
      a.href=x.url; a.textContent=x.title;
      b.href=x.note; b.textContent='中文推演 ↗'; b.lang='zh-CN';
      intro.textContent=cn?x.zh:x.name;
      item.append(intro,a,b);out.appendChild(item);
    }
  }
  input.addEventListener('input',draw);
  choose.addEventListener('click',()=>{input.value='';draw();input.focus();});
  new MutationObserver(draw).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
  input.value=(new URLSearchParams(location.search).get('topic')||'').slice(0,160);
  panel.hidden=false;draw();
})();
