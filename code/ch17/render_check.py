"""Render ch17/chapter17.html in headless Chrome and list layout defects.
Usage: python code/ch17/render_check.py [port]   (needs a local http server on ROOT)
Prints display equations wider than the text column, MathJax errors, broken images. PASS when all are 0.
"""
import sys, json
from playwright.sync_api import sync_playwright
port = sys.argv[1] if len(sys.argv) > 1 else "8791"
JS = r"""() => {
 const col = document.body.clientWidth - parseFloat(getComputedStyle(document.body).paddingLeft) - parseFloat(getComputedStyle(document.body).paddingRight);
 const out = [];
 for (const it of MathJax.startup.document.math) {
   if (!it.display) continue;
   const c = it.typesetRoot; const s = c.querySelector('svg'); if (!s) continue;
   const mw = parseFloat(getComputedStyle(s).minWidth) || 0; const w = Math.max(s.getBoundingClientRect().width, mw);
   if (w > col + 1) out.push({w: Math.round(w), col: Math.round(c.clientWidth), tag: (it.math.match(/\\tag\{([^}]*)\}/)||[])[1], tex: it.math.slice(0, 90)});
 }
 const err = document.querySelectorAll('mjx-merror').length;
 const imgs = [...document.images].filter(i => !(i.complete && i.naturalWidth > 0)).map(i => i.src);
 const wide = [...document.querySelectorAll('img,figure,table,svg.fig')].filter(e => e.getBoundingClientRect().right > document.body.getBoundingClientRect().right + 1).length;
 return {col: Math.round(col), overflow: out, merror: err, badimg: imgs, wideblocks: wide, nimg: document.images.length};
}"""
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    pg = b.new_page(viewport={"width": 1400, "height": 900})
    pg.goto(f"http://127.0.0.1:{port}/ch17/chapter17.html")
    pg.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise", timeout=60000)
    pg.evaluate("() => MathJax.startup.promise")
    r = pg.evaluate(JS)
    b.close()
print(json.dumps(r, indent=1, ensure_ascii=False))
ok = not r["overflow"] and r["merror"] == 0 and not r["badimg"] and r["wideblocks"] == 0
print("PASS" if ok else "FAIL")
