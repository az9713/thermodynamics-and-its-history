const el=id=>document.getElementById(id);
const slider=el('value');
const number=x=>Number(x.toFixed(2)).toLocaleString('en');
let model;
function draw(){
  const m=model, v=Number(slider.value), value=m.f(v);
  const X=x=>66+406*(x-m.min)/(m.max-m.min), Y=y=>243-198*y/m.top;
  el('readout').textContent=number(v)+' '+m.unit;
  el('result').textContent=m.y+' = '+number(value)+' '+m.out;
  slider.setAttribute('aria-valuetext',el('readout').textContent);
  let svg='<title id="chartTitle">'+m.y+' versus '+m.x+'</title><desc id="chartDesc">'+el('result').textContent+'. '+m.rule+'</desc>';
  svg+='<text x="66" y="24">'+m.y+' ('+m.out+')</text>';
  for(let i=0;i<=4;i++){
    const y=m.top*i/4,x=m.min+(m.max-m.min)*i/4;
    svg+='<path d="M66 '+Y(y)+'H472" stroke="#46546b"/><text x="57" y="'+(Y(y)+5)+'" text-anchor="end">'+number(y)+'</text>';
    svg+='<text x="'+X(x)+'" y="266" text-anchor="middle">'+number(x)+'</text>';
  }
  svg+='<text x="269" y="292" text-anchor="middle">'+m.x+(m.unit?' ('+m.unit+')':'')+'</text>';
  const points=Array.from({length:401},(_,i)=>{
    const x=m.min+(m.max-m.min)*i/400;
    return X(x)+','+Y(m.f(x));
  });
  svg+='<polyline points="'+points.join(' ')+'" fill="none" stroke="#5eead4" stroke-width="3"/>';
  svg+='<path d="M66 '+Y(value)+'H'+X(v)+'V243" stroke="#fdba74" stroke-dasharray="5 4" fill="none"/>';
  el('plot').innerHTML=svg+'<circle cx="'+X(v)+'" cy="'+Y(value)+'" r="7" fill="#fdba74" stroke="#101b2e" stroke-width="2"/>';
}
function choose(){
  model=models.find(m=>'#'+m.id===location.hash)||models[0];
  const ch=String(model.chapter).padStart(2,'0');
  el('chapter').textContent='CHAPTER '+ch;
  for(const key of ['question','setup','rule'])el(key).textContent=model[key];
  el('prediction').textContent=model.predict;
  document.querySelector('details').open=false;
  el('read').href='ch'+ch+'/chapter'+ch+'.html#practice';
  document.querySelector('label').textContent=model.x;
  for(const k of ['min','max','step'])slider[k]=model[k];
  slider.value=model.start;
  for(const link of el('choices').children)link.setAttribute('aria-current',link.hash==='#'+model.id?'true':'false');
  draw();
}
window.addEventListener('hashchange',choose);
slider.oninput=draw;
el('reset').onclick=()=>{slider.value=model.start;draw()};
choose();
