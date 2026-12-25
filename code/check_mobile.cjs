// Run after building _site, with Playwright and its WebKit browser installed.
// node code/check_mobile.cjs [chapter numbers]
const {webkit, devices} = require('playwright');
const {pathToFileURL} = require('node:url');
const numbers = process.argv.slice(2).length ? process.argv.slice(2) : Array.from({length:39}, (_, i) => i+1);
async function test(browser, number) {
  const n = String(number).padStart(2, '0');
  const page = await browser.newPage({...devices['iPhone 13'], deviceScaleFactor:3});
  try {
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    await page.goto(pathToFileURL('_site/ch'+n+'/chapter'+n+'.html').href);
    await page.evaluate(async () => {await MathJax.startup.promise; await document.fonts.ready});
    const sizes = [];
    for (const width of [390, 320, 375, 402, 430, 440, 844]) {
      await page.setViewportSize({width, height:width===844 ? 390 : 844});
      await page.evaluate(async () => {
        // Allow the resize observer and subsequent formula layout to settle.
        for (let i = 0; i < 3; i++) await new Promise(requestAnimationFrame);
      });
      const result = await page.evaluate(() => {
        const math = [...document.querySelectorAll('mjx-container')];
        const wide = math.filter(m => m.scrollWidth > m.clientWidth + 1);
        const clipped = wide.filter(m => !['scroll','auto'].includes(getComputedStyle(m).overflowX));
        const left = wide.filter(m => m.querySelector('svg')?.getBoundingClientRect().left < m.getBoundingClientRect().left - 2);
        return {
          page:document.documentElement.scrollWidth,
          images:[...document.images].filter(i => !i.naturalWidth || !i.width || !i.height).length,
          math:math.length, failures:document.querySelectorAll('mjx-merror,[data-mjx-error]').length,
          clipped:clipped.length, left:left.length, scrollable:wide.length,
          font:parseFloat(getComputedStyle(document.querySelector('p')).fontSize)
        };
      });
      sizes.push(result.page);
      if(result.page!==width || result.images || !result.math || result.failures || result.clipped || result.left || result.font<16) errors.push({width,...result});
    }
    console.log(n,sizes.join('/'),JSON.stringify(errors));
    if(errors.length) process.exitCode = 1;
  } finally { await page.close(); }
}
(async () => {
  const browser = await webkit.launch();
  try {
    while(numbers.length) await Promise.all(numbers.splice(0,2).map(n=>test(browser,n)));
  } finally { await browser.close(); }
})();
