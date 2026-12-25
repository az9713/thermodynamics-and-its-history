// Run with Node after building the site. Only the WebKit tests require Playwright.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const models = require('../reader/models.js');
const trials = {pressure:[3,200],ice:[6.68,20],engine:[450,25],
                mixing:[.5,8.314462618*Math.LN2],osmotic:[20,49.886775708],walk:[400,Math.sqrt(560)]};
assert.equal(models.length,6);
for(const m of models){
  const [x,y]=trials[m.id];
  assert(Math.abs(m.f(x)-y)<1e-7,m.id);
  for(let i=0;i<=Math.round((m.max-m.min)/m.step);i++){
    const output=m.f(m.min+m.step*i);
    assert(Number.isFinite(output)&&output>=0&&output<=m.top,m.id);
  }
}
console.log('Six model predictions and slider ranges passed');
if(process.argv.includes('--models')) process.exit(0);

async function test(){
  const {webkit,devices}=require('playwright');
  const browser=await webkit.launch();
  try{
    const p=await browser.newPage({...devices['iPhone 13']});
    const errors=[];
    p.on('pageerror',e=>errors.push(e.message));
    const base='https://book.test/';
    await p.route('**/*',route=>{
      const url=new URL(route.request().url());
      if(url.origin!==new URL(base).origin) return route.abort();
      const path='_site'+url.pathname;
      if(!fs.existsSync(path)){errors.push(path);return route.abort()}
      return route.fulfill({path});
    });
    for(const name of ['index.html','phases.html','lab.html','glossary.html','search.html?q=porous+plug']){
      await p.goto(base+name);
      if(name.startsWith('search'))await p.waitForSelector('#hits article');
      for(const width of [320,375,390,430,844]){
        await p.setViewportSize({width,height:780});
        assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),name+' '+width);
      }
      if(name==='lab.html'){
        for(const m of models){
          await p.click('#'+m.id);
          await p.waitForFunction(ch=>document.querySelector('#chapter').textContent.endsWith(ch),String(m.chapter).padStart(2,'0'));
          await p.locator('#value').press('End');
          assert.equal(Number(await p.inputValue('#value')),m.max);
          assert((await p.textContent('#result')).includes(String(+m.f(m.max).toFixed(2))));
          await p.click('#reset');
          assert.equal(Number(await p.inputValue('#value')),m.start);
        }
      }
    }
    assert.match(await p.textContent('#status'),/39 chapters searched/);
    await p.selectOption('select','18');
    await p.fill('input','Joule');
    await p.click('form button');
    await p.waitForSelector('#hits article');
    assert.match(await p.getAttribute('#hits a','href'),/^ch18\//);
    await p.click('#more');
    await p.click('#hits a');
    await p.waitForSelector(':target');
    await p.goto(base+'ch17/chapter17.html');
    await p.evaluate(()=>MathJax.startup.promise);
    // WebKit's link-navigation shortcut varies with the host's keyboard preferences.
    await p.keyboard.press('Tab');
    if (!await p.locator('.skip').evaluate(el=>el===document.activeElement)) {
      await p.goto(base+'ch17/chapter17.html?links');
      await p.evaluate(()=>MathJax.startup.promise);
      await p.keyboard.press('Alt+Tab');
    }
    assert(await p.locator('.skip').evaluate(el=>el===document.activeElement));
    await p.keyboard.press('Enter');
    assert(p.url().includes('#chapter-17-'));
    await p.locator('.chapter-menu summary').press('Enter');
    await p.locator('.chapter-menu a').nth(2).press('Enter');
    assert(p.url().includes('#173-'));
    const ref=p.locator('sup[id^="fnref:173-"] a').first();
    const id=await ref.getAttribute('href');
    await ref.press('Enter');
    assert(p.url().endsWith(id));
    await p.locator(':target a.footnote-backref').first().press('Enter');
    assert(p.url().includes('#fnref:173-'));
    assert.deepEqual(errors,[]);
    console.log('Reader pages, search, keyboard navigation and controls passed');
  }finally{await browser.close()}
}
test().catch(e=>{console.error(e);process.exitCode=1});
