'use strict';
(() => {
  const el=id=>document.getElementById(id);
  const chapter=el('chapter'), view=el('view'), query=el('query'), rows=el('rows');
  const source='https://github.com/az9713/thermodynamics-and-its-history/blob/f685a8ce4e040773bb22cbfab5ac471c2d7a5a1c/';
  const size=8;
  let data=[], active='', request=0, page=0, target=0;
  function add(parent,tag,text,cls=''){
    const child=document.createElement(tag);
    child.className=cls;
    child.textContent=text;
    parent.append(child);
    return child;
  }
  function matches(row){
    const [,tex,,count,results,note,proof]=row;
    const kinds=Object.values(results).map(r=>r[0]);
    const term=query.value.toLowerCase().trim();
    if(term && ![tex,proof,...(note||[])].some(t=>t && t.toLowerCase().includes(term))) return false;
    switch(view.value){
      case 'all':return true;
      case 'tested':return proof || kinds.length;
      case 'tags':return tex.includes('\\tag{');
      case 'proof':return proof;
      case 'open':return count>kinds.length;
      case 'rounded':return kinds.some(k=>['rounded','scaled','whole'].includes(k));
      case 'conditional':return kinds.some(k=>['grouped','conditional'].includes(k));
      default:return kinds.includes(view.value);
    }
  }
  function entry(index){
    const [line,tex,unit,total,results,note,proof]=data[index];
    const item=add(rows,'article','');
    item.dataset.span=index+1;
    if(proof) item.dataset.proof=active;
    const meta=add(item,'div','','meta');
    const n=active.padStart(2,'0');
    add(meta,'a','Chapter '+active+' · Span '+(index+1)+' · Line '+line).href=source+'ch'+n+'/chapter'+n+'.html#L'+line;
    const formula=add(item,'div','','formula');
    add(formula,'code',tex);
    if(unit) add(item,'p','Following text includes “'+unit+'”.','soft');
    const render=add(item,'button','Typeset expression');
    render.onclick=async()=>{
      if(render.textContent==='Show source TeX'){
        formula.replaceChildren();
        add(formula,'code',tex);
        render.textContent='Typeset expression';
        return;
      }
      try{
        render.disabled=true;
        await window.MathJax.startup.promise;
        const svg=await window.MathJax.tex2svgPromise(tex,{display:true});
        if(svg.querySelector('[data-mml-node="merror"]')) throw Error('TeX');
        formula.replaceChildren(svg);
        render.textContent='Show source TeX';
      }catch{
        render.textContent='Source TeX only';
      }finally{render.disabled=false;}
    };
    if(proof) add(item,'p',proof);
    if(note) add(item,'p',note[0]+' · '+note[1]);
    for(const [j,[kind,value,statement]] of Object.entries(results)){
      const labels={
        exact:'Exact match',identity:'Scalar identity',whole:'Whole-unit rounding · '+value,
        rounded:'Rounding · '+value,scaled:'Scaled result · '+value,
        grouped:'Grouped denominator · '+value,conditional:'Follows using pair '+value,
        inspect:'Raw left minus right · '+value
      };
      add(item,'p','Pair '+j+' · '+labels[kind],'result');
      if(total>1) add(item,'code',statement,'soft');
    }
    const open=total-Object.keys(results).length;
    if(open) add(item,'p',open+' of '+total+' candidate pairs without an automated verdict.','soft');
    if(!total) add(item,'p','No equality or approximation pair extracted.','soft');
  }
  function show(){
    if(active!==chapter.value) return;
    const ids=target?[target-1]:data.map((_,i)=>i).filter(i=>matches(data[i]));
    const start=page*size;
    rows.replaceChildren();
    el('status').textContent=ids.length?'Chapter '+active+' · Showing '+(start+1)+'–'+Math.min(start+size,ids.length)+' of '+ids.length+' spans'+(target?' · Change a filter to see other entries.':''):'No matches in this chapter.';
    ids.slice(start,start+size).forEach(entry);
    el('prev').disabled=!page;
    el('next').disabled=start+size>=ids.length;
  }
  async function load(){
    const version=++request, n=chapter.value;
    page=0;
    if(n!==active){
      rows.replaceChildren();
      el('prev').disabled=el('next').disabled=true;
      el('status').textContent='Loading Chapter '+n+'…';
      try{
        const response=await fetch('phase9-'+n+'.json');
        if(!response.ok) throw Error(response.status);
        const incoming=await response.json();
        if(version!==request) return;
        data=incoming;
        active=n;
      }catch{
        if(version===request) el('status').textContent='The ledger could not load. Retry online or open the files under Method.';
        return;
      }
    }
    show();
  }
  chapter.onchange=view.onchange=query.oninput=()=>{target=0;load();};
  for(const a of document.querySelectorAll('[data-n]')){
    a.onclick=()=>{
      chapter.value=a.dataset.n;
      query.value='';
      target=Number(a.dataset.i||0);
      view.value=target?'all':'proof';
      load();
    };
  }
  for(const id of ['prev','next']) el(id).onclick=()=>{
    page+=id==='prev'?-1:1;
    show();
    el('ledger').scrollIntoView();
  };
  load();
})();
