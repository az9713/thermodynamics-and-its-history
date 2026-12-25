// Render each chapter independently so a single large book never occupies a browser tab.
const { chromium } = require('playwright');
const fs = require('node:fs');
const {pathToFileURL} = require('node:url');
const dir = '.ignore/editions';
fs.mkdirSync(dir,{recursive:true});
async function render(browser,n) {
  const ch = String(n).padStart(2,'0');
  const page = await browser.newPage({viewport:{width:739,height:1014}});
  try {
    await page.emulateMedia({media:'print'});
    await page.goto(pathToFileURL('_site/ch'+ch+'/chapter'+ch+'.html').href,{timeout:120000});
    await page.addStyleTag({path:'reader/print.css'});
    const data = await page.evaluate(async () => {
      await MathJax.startup.promise;
      await document.fonts.ready;
      if(document.querySelector('mjx-merror,[data-mjx-error]') ||
          [...document.images].some(i=>!i.naturalWidth)) throw Error('Missing image or math');
      document.querySelectorAll('nav,script,.skip,.chapter-menu,.reader-tools').forEach(el=>el.remove());
      document.querySelectorAll('details').forEach(el=>el.open=true);
      const math = new Map();
      for(const item of MathJax.startup.document.math){
        math.set(item.typesetRoot,{xml:MathJax.startup.toMML(item.root),source:item.math});
      }
      const book = document.body.cloneNode(true);
      const equations = [...document.querySelectorAll('mjx-container')];
      book.querySelectorAll('mjx-container').forEach((el,i)=>{
        const {xml,source} = math.get(equations[i]);
        if(!xml) throw Error('Missing MathML '+i);
        const tree = new DOMParser().parseFromString(xml,'application/xml');
        if(tree.querySelector('parsererror')) throw Error(xml.slice(0,120));
        const root = tree.documentElement;
        root.setAttribute('alttext',source);
        el.replaceWith(root);
      });
      book.querySelectorAll('svg,mjx-assistive-mml').forEach(node=>node.remove());
      book.querySelectorAll('details,summary,aside').forEach(el=>{
        const node = document.createElement(el.tagName==='SUMMARY'?'h4':'div');
        if(el.id) node.id=el.id;
        node.append(...el.childNodes);
        el.replaceWith(node);
      });
      book.querySelectorAll('*').forEach(el=>{
        if(el.namespaceURI==='http://www.w3.org/1999/xhtml'){
          for(const a of [...el.attributes]) if(!['id','src','alt','href','colspan','rowspan','class','start','title','lang'].includes(a.name))el.removeAttribute(a.name);
        }
      });
      for(const a of document.links){
        if(a.getAttribute('href').startsWith('#'))continue;
        if(a.protocol==='file:')a.href='https://az9713.github.io/thermodynamics-and-its-history/'+a.href.split('/_site/').pop();
      }
      for(const table of document.querySelectorAll('table')){
        if(table.scrollWidth>table.parentNode.clientWidth) table.style.zoom=0.97*table.parentNode.clientWidth/table.scrollWidth;
      }
      const width = document.documentElement.scrollWidth;
      return {xml:new XMLSerializer().serializeToString(book),count:math.size,width};
    });
    fs.writeFileSync(dir+'/'+ch+'.xml',data.xml);
    await page.pdf({path:dir+'/'+ch+'.pdf',preferCSSPageSize:true,printBackground:true,
      displayHeaderFooter:true,headerTemplate:'<span></span>',tagged:false,
      footerTemplate:'<div style="font:10px sans-serif;color:#345;margin:0 7%;width:86%">THERMODYNAMICS AND ITS HISTORY　 /　 CHAPTER '+n+' <span style="float:right" class="pageNumber"></span></div>'});
    console.log(ch,data.count,data.width,fs.statSync(dir+'/'+ch+'.pdf').size);
  } finally { await page.close(); }
}
(async()=>{
  const browser=await chromium.launch({channel:process.env.CHROME_CHANNEL||'chrome'});
  const numbers=process.argv.slice(2).length?process.argv.slice(2).map(Number):Array.from({length:39},(_,i)=>i+1);
  try{for(const n of numbers)await render(browser,n)}finally{await browser.close()}
})().catch(error=>{console.error(error);process.exitCode=1});
