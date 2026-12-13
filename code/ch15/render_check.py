"""Render ch15/chapter15.html in headless Chrome and list layout defects (adapted from code/ch14/render_check.py).
Usage: python -X utf8 code/ch15/render_check.py [html path relative to ROOT]      (default ch15/chapter15.html)
Starts `python -m http.server PORT` on ROOT, keeps its process handle, and stops only that process at the end.
PORT = 8815, or the free port in RENDER_PORT when the caller started its own server (the caller stops it by its PID).
Prints display equations wider than the text column, MathJax errors (attribute data-mjx-error), broken images, blocks wider than the page.
PASS when all are 0.
"""
import json, os, pathlib, socket, subprocess, sys, time
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]
PAGE = sys.argv[1] if len(sys.argv) > 1 else "ch15/chapter15.html"
EXTERNAL = os.environ.get("RENDER_PORT")   # set it to use a server that the caller started (and stops by its PID)
PORT = int(EXTERNAL or 8815)
JS = r"""() => {
 const col = document.body.clientWidth - parseFloat(getComputedStyle(document.body).paddingLeft) - parseFloat(getComputedStyle(document.body).paddingRight);
 const out = [];
 for (const it of MathJax.startup.document.math) {
   if (!it.display) continue;
   const c = it.typesetRoot; const s = c.querySelector('svg'); if (!s) continue;
   const mw = parseFloat(getComputedStyle(s).minWidth) || 0; const w = Math.max(s.getBoundingClientRect().width, mw);
   if (w > col + 1) out.push({w: Math.round(w), col: Math.round(c.clientWidth), tag: (it.math.match(/\\tag\{([^}]*)\}/)||[])[1], tex: it.math.slice(0, 90)});
 }
 // MathJax 3 SVG output marks a TeX error with the attribute data-mjx-error and makes no mjx-merror element (ch02 review A, N1)
 const errs = [...document.querySelectorAll('[data-mjx-error], mjx-merror, mjx-container [fill="red"]')].map(e => e.getAttribute('data-mjx-error') || 'merror');
 // the build loads MathJax with noundefined: an unknown macro (for example \multicolumn) is drawn as red text, with no error attribute (ch15)
 const err = errs.length;
 const imgs = [...document.images].filter(i => !(i.complete && i.naturalWidth > 0)).map(i => i.src);
 const wide = [...document.querySelectorAll('img,figure,table,svg.fig')].filter(e => e.getBoundingClientRect().right > document.body.getBoundingClientRect().right + 1).length;
 return {col: Math.round(col), overflow: out, merror: err, merrors: errs.slice(0, 10), badimg: imgs, wideblocks: wide, nimg: document.images.length,
         nfig: document.querySelectorAll('figure').length};
}"""
def port_open():
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", PORT)) == 0
if EXTERNAL:
    srv = None
    for _ in range(50):
        if port_open():
            break
        time.sleep(0.1)
    if not port_open():
        sys.exit(f"RENDER_PORT={PORT} given, but no server answers")
elif port_open():
    sys.exit(f"port {PORT} already answers; stop that server first (this script stops only the server it starts)")
else:
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"], cwd=ROOT,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        if port_open():
            break
        time.sleep(0.1)
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page(viewport={"width": 1400, "height": 900})
        pg.goto(f"http://127.0.0.1:{PORT}/{PAGE}", wait_until="load")
        pg.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise", timeout=60000)
        pg.evaluate("() => MathJax.startup.promise")
        pg.wait_for_function("[...document.images].every(i => i.complete)", timeout=60000)   # wait until every image has finished loading or failed
        # the local http.server can drop a request under load: load each failed image once more; a missing file fails twice
        retried = pg.evaluate("() => [...document.images].filter(i => i.naturalWidth === 0).map(i => { i.src = i.src.split('?')[0] + '?retry'; return i.src; })")
        pg.wait_for_function("[...document.images].every(i => i.complete)", timeout=60000)
        r = pg.evaluate(JS)
        if os.environ.get("SHOTS"):   # optional: PNG of each figure, for a look by eye (folder given in SHOTS)
            outd = pathlib.Path(os.environ["SHOTS"])
            for k, fg in enumerate(pg.query_selector_all("figure"), 1):
                fg.screenshot(path=str(outd / f"fig{k:02d}.png"))
        b.close()
finally:
    if srv:
        srv.terminate()          # the handle captured above; no kill by name
        srv.wait(timeout=10)
r["retried"] = retried
print(json.dumps(r, indent=1, ensure_ascii=False))
ok = not r["overflow"] and r["merror"] == 0 and not r["badimg"] and r["wideblocks"] == 0
print("PASS" if ok else "FAIL")
