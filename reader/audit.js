'use strict';
(() => {
  const el=id=>document.getElementById(id);
  const chapter=el('chapter'), view=el('view'), query=el('query'), rows=el('rows');
  const source='https://github.com/az9713/thermodynamics-and-its-history/blob/f573969c7b8cd717fc6005893842a290c710d290/';
  const reasons={
    symbol:'Symbol assignment or definition. Check the governing relation.',
    value:'Numerical assignment. Trace the measurement or calculation that supplied it.',
    calculus:'Calculus or summation. Confirm the limits, hypotheses and intermediate steps.',
    function:'Function or radical. Check the domain and conventions.',
    equation:'Equation requiring additional premises.',
    notation:'Notation or unit label requires interpretation.',
    fragment:'Incomplete clause. Use the surrounding display.',
    context:'Read the expression in context to resolve its notation and premises.',
    repeat:'Repeated expression. Check the original statement.'
  };
  const size=8;
  let data=[], active='', request=0, page=0, target=0;
  function add(parent,tag,text,cls=''){
    const child=document.createElement(tag);
    child.className=cls;
    child.textContent=text;
    parent.append(child);
    return child;
  }
  function matches(row,index){
    const [,tex,,count,results,note,proof,opened]=row;
    const kinds=Object.values(results).map(r=>r[0]);
    const term=query.value.toLowerCase().trim();
    if(/^#\d+$/.test(term)) return index+1===Number(term.slice(1));
    if(term && ![tex,proof,...(note||[]),...Object.values(results).map(r=>r[1]), ...Object.values(opened).map(r=>r[2])].some(t=>t && t.toLowerCase().includes(term))) return false;
    switch(view.value){
      case 'all':return true;
      case 'tested':return proof || kinds.length;
      case 'tags':return tex.includes('\\tag{');
      case 'proof':return proof;
      case 'open':return count>kinds.length;
      case 'fifth':return Object.values(results).some(r=>r[3]==='fifth');
      case 'fourth':return Object.values(results).some(r=>r[3]==='fourth');
      case 'third':return kinds.some(k=>['chain','recheck','isolate'].includes(k));
      case 'shared':return Object.values(results).some(r=>r[5]>1);
      case 'follow':return kinds.some(k=>['step','substitution','rearrangement','algebra','evaluation','derivative','number'].includes(k));
      case 'rounded':return kinds.some(k=>['rounded','scaled','whole'].includes(k));
      case 'conditional':return kinds.some(k=>['grouped','conditional'].includes(k));
      default:return kinds.includes(view.value);
    }
  }
  function entry(index){
    const [line,tex,unit,total,results,note,proof,opened]=data[index];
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
    for(const [j,[kind,value,statement,,location,groupSize]] of Object.entries(results)){
      const labels={
        combination:'Combine earlier residuals · '+value,
        calculation:(groupSize>1?'Shared calculation · ':'Calculation check · ')+value,
        historical:'Historical comparison · '+value,
        simplify:'Scalar identity · '+value,
        elimination:'Conditional elimination using '+value,
        local:'Local substitution using '+value,
        evaluation_chain:'Numerical chain · '+value,
        given:'Input · '+value,
        index:'Bound index · '+value,
        repeat:'Repetition · '+value,
        worked:'Independent calculation · '+value,
        quoted:'Historical discrepancy · '+value,
        notation_match:'Numerical comparison · '+value,
        instance:'Example using '+value,
        equivalent:'Equivalent relation with '+value,
        chain:'Conditional substitution using '+value,isolate:'Solve for the symbol using '+value,
        recheck:'Targeted check · '+value,
        step:'Independent step · '+value,algebra:'Scalar identity · zero residual',
        number:'Numerical match · '+value,evaluation:'Local numerical substitution · '+value,
        derivative:'Differentiate '+value,rearrangement:'Common numerator up to sign with '+value,
        substitution:'Conditional substitution from '+value,
        exact:'Exact match',identity:'Scalar identity',whole:'Whole-unit rounding · '+value,
        rounded:'Rounding · '+value,scaled:'Scaled result · '+value,
        grouped:'Grouped denominator · '+value,conditional:'Follows using pair '+value,
        inspect:'Raw left minus right · '+value
      };
      add(item,'p','Pair '+j+' · '+labels[kind],'result');
      if(groupSize){
        const line=add(item,'div','','meta');
        if(location) add(line,'a','View check in Python').href=
          'https://github.com/az9713/thermodynamics-and-its-history/blob/main/code/'+location;
        if(groupSize>1) add(line,'span',' Shared evidence for '+groupSize+' pairs in this chapter.');
      }
      if(['chain','isolate','instance','equivalent','elimination','local','combination'].includes(kind)){
        for(const ref of value.split(' → ')[0].split(', ')){
          const [span,pair]=ref.split('.');
          const premise=data[Number(span)-1];
          const details=add(item,'details','');
          add(details,'summary',(kind==='equivalent'?'Related pair ':'Premise ')+ref);
          add(details,'code',premise[4][pair]?.[2] || premise[7][pair][1],'soft');
        }
      }
      if(total>1) add(item,'code',statement,'soft');
    }
    if(data[index][8]){
      const context=add(item,'details','','context');
      add(context,'summary','Read surrounding text');
      add(context,'p',data[index][8],'soft');
    }
    for(const [j,[kind,statement,support]] of Object.entries(opened)){
      add(item,'p','Pair '+j+' · Open · '+reasons[kind],'soft');
      if(support) add(item,'p',support,'soft');
      if(total>1) add(item,'code',statement,'soft');
    }
    if(!total) add(item,'p','No equality or approximation pair extracted.','soft');
  }
  function show(){
    if(active!==chapter.value) return;
    const ids=target?[target-1]:data.map((_,i)=>i).filter(i=>matches(data[i],i));
    const start=page*size;
    rows.replaceChildren();
    el('status').textContent=ids.length?'Chapter '+active+' · Showing '+(start+1)+'–'+Math.min(start+size,ids.length)+' of '+ids.length+' spans'+(target?' · Change a filter to see other entries.':''):
      view.value==='open' && !query.value.trim()?'No open comparisons in Chapter '+active+'.':'No matches in this chapter.';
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
      view.value=target?'all':(a.dataset.view||'proof');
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
