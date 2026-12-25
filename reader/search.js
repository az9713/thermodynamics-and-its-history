const form = document.querySelector('#search'), statusLine = document.querySelector('#status');
const hits = document.querySelector('#hits'), more = document.querySelector('#more');
const params = new URLSearchParams(location.search);
const query = (params.get('q') || '').trim();
form.elements.q.value = query;
form.elements.ch.value = params.get('ch') || '';
const fold = s => s.normalize('NFD').replace(/\p{M}/gu,'').toLowerCase();
const needle = fold(query), matches = [];
let start = 0;
function display(){
  for(const [n,id,title,text,i] of matches.slice(start,start+20)){
    const article=document.createElement('article'), link=document.createElement('a');
    const ch=String(n).padStart(2,'0');
    link.href='ch'+ch+'/chapter'+ch+'.html#'+id;
    link.textContent='Ch. '+n+' · '+title;
    const excerpt=document.createElement('p'), highlight=document.createElement('mark');
    highlight.textContent=text.slice(i,i+needle.length);
    excerpt.append((i>95?'…':'')+text.slice(Math.max(0,i-95),i),highlight,
      text.slice(i+needle.length,i+needle.length+145)+(text.length>i+needle.length+145?'…':''));
    article.append(link,excerpt);
    hits.append(article);
  }
  start+=20;
  more.hidden=start>=matches.length;
}
more.onclick=display;
async function search(){
  const selected=Number(form.elements.ch.value);
  const ids=selected?[selected]:Array.from({length:39},(_,i)=>i+1);
  const errors=[];
  let done=0;
  async function worker(){
    while(ids.length){
      const n=ids.shift();
      statusLine.textContent='Searching… '+done+' chapters checked';
      try{
        const response=await fetch('reader/index-'+n+'.json');
        if(!response.ok)throw Error(response.status);
        for(const [id,title,text] of await response.json()){
          const i=fold(text).indexOf(needle);
          if(i>=0)matches.push([n,id,title,text,i]);
        }
        done++;
      }catch{errors.push(n)}
    }
  }
  await Promise.all(Array.from({length:4},worker));
  matches.sort((a,b)=>a[0]-b[0]);
  statusLine.textContent=matches.length.toLocaleString('en')+' matching passages · '+done+(done===1?' chapter':' chapters')+' searched.'+
    (errors.length?' Could not load chapters '+errors.join(', ')+'. Reload to retry.':'')+
    (!matches.length?' Try a shorter phrase.':'');
  display();
}
if(needle)search();
