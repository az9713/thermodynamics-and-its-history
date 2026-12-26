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
    for(const name of ['index.html','phases.html','phase9.html','lab.html','glossary.html','search.html?q=porous+plug']){
      await p.goto(base+name);
      if(name.startsWith('search'))await p.waitForSelector('#hits article');
      for(const width of [320,375,390,430,844]){
        await p.setViewportSize({width,height:780});
        assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),name+' '+width);
      }
      if(name==='phase9.html'){
        await p.setViewportSize({width:320,height:780});
        assert(await p.evaluate(()=>{
          const menu=document.querySelector('#view');
          const probe=new Option('Wide label '.repeat(12),'probe');
          menu.add(probe);
          menu.value='probe';
          const within=menu.getBoundingClientRect().right<=innerWidth &&
            document.documentElement.scrollWidth<=innerWidth;
          probe.remove();
          menu.selectedIndex=0;
          return within;
        }),'Phase 9 narrow filter');
        await p.click('a[data-i="461"]');
        await p.waitForSelector('#rows article[data-span="461"]');
        assert.match(await p.textContent('#rows'),/Combine earlier residuals/);
        await p.click('a[data-i="2475"]');
        await p.waitForSelector('#rows article[data-span="2475"]');
        assert.match(await p.textContent('#rows'),/8125/);
        await p.selectOption('#view','fifth');
        await p.selectOption('#chapter','10');
        await p.waitForSelector('#rows article[data-span="18"]');
        assert.match(await p.textContent('#rows'),/101.3666/);
        await p.click('a[data-i="1217"]');
        await p.waitForSelector('#rows article[data-span="1217"]');
        assert.match(await p.textContent('#rows'),/8,804.5/);
        await p.selectOption('#view','fourth');
        await p.selectOption('#chapter','1');
        await p.waitForSelector('#rows article[data-span="18"] summary');
        await p.click('#rows article[data-span="18"] summary');
        assert.match(await p.textContent('#rows details[open]'),/Related pair 19.1/);
        await p.click('a[data-i="892"]');
        await p.waitForSelector('#rows article[data-span="892"]');
        assert.match(await p.textContent('#rows'),/Historical discrepancy/);
        await p.click('a[data-i="917"]');
        await p.waitForSelector('#rows article[data-span="917"]');
        assert.match(await p.textContent('#rows'),/derivative is negative/);
        await p.selectOption('#view','third');
        await p.selectOption('#chapter','1');
        await p.waitForSelector('#rows article[data-span="192"] summary');
        await p.click('#rows article[data-span="192"] summary');
        assert(await p.isVisible('#rows article[data-span="192"] details[open] code'));
        await p.click('a[data-i="281"]');
        await p.waitForSelector('#rows article[data-span="281"]');
        assert.match(await p.textContent('#rows'),/normal equations/);
        await p.selectOption('#chapter','26');
        await p.selectOption('#view','shared');
        await p.waitForSelector('#rows span:text("Shared evidence")');
        assert.match(await p.textContent('#rows'),/View check in Python/);
        await p.selectOption('#chapter','23');
        await p.click('a[data-i="291"]');
        await p.waitForSelector('#rows article[data-span="291"]');
        assert.match(await p.textContent('#rows'),/498\.146/);
        await p.click('a[data-n="39"][data-i="1335"]');
        await p.waitForSelector('#rows article[data-span="1335"]');
        assert.match(await p.textContent('#rows'),/0\.01516/);
        await p.click('[data-n="39"]:not([data-view]):not([data-i])');
        await p.waitForSelector('#rows article[data-proof="39"]');
        assert.match(await p.textContent('#rows'),/1,012,781/);
        await p.setViewportSize({width:320,height:780});
        for(let n=1;n<=39;n++){
          await p.selectOption('#chapter',String(n));
          const row='#rows article[data-proof="'+n+'"]';
          await p.waitForSelector(row);
          await p.click(row+' button');
          await p.waitForSelector(row+' svg',{timeout:5000});
          assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'Audit '+n);
        }
        await p.selectOption('#chapter','26');
        await p.selectOption('#view','step');
        await p.waitForSelector('#rows article[data-span="97"]');
        assert.match(await p.textContent('#rows'),/All six sensitivities/);
        await p.selectOption('#view','shared');
        await p.waitForSelector('#rows article .context');
        await p.click('#rows article .context summary');
        await p.waitForSelector('#rows article .context[open] p.soft');
        assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'Open source context');
        await p.selectOption('#view','open');
        assert.match(await p.textContent('#status'),/No open comparisons in Chapter 26/);
        assert.equal(await p.locator('#rows article').count(),0);
        for(const [ch,span] of [[17,431],[17,3753],[26,2390],[27,3058]]){
          await p.click('a[data-n="'+ch+'"][data-i="'+span+'"]');
          const item='#rows article[data-span="'+span+'"]';
          await p.waitForSelector(item+' a[href*="phase9_ch'+ch+'.py#L"]');
          assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'Audit span '+span);
        }
        await p.click('a[data-n="19"][data-i="4590"]');
        const steam='#rows article[data-span="4590"]';
        await p.waitForSelector(steam+' a[href*="phase9_steam.py#L"]');
        assert.match(await p.textContent(steam),/Shared evidence/);
        await p.click(steam+' .context summary');
        assert.match(await p.textContent(steam+' .context'),/281\.26/);
        await p.click('a[data-i="1065"]');
        await p.waitForSelector('#rows article[data-span="1065"]');
        assert.match(await p.textContent('#rows'),/173\.0071/);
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
