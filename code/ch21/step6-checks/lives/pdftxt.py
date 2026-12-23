"""Download a PDF (https, host allow-list) to scratch and write NAME.txt (text with page markers '=== page N ===') and NAME_pN.png on request.
usage: python -X utf8 -I pdftxt.py URL NAME            -> writes scratch/NAME.pdf and NAME.txt, prints pages and size
       python -X utf8 -I pdftxt.py grep NAME REGEX [CTX] -> prints each hit with its page number
       python -X utf8 -I pdftxt.py png NAME PAGE [ZOOM] -> renders page PAGE (1-based) to NAME_pPAGE.png
Last line PASS."""
import re, sys, os, urllib.request, urllib.parse
import fitz
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/lives/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
ALLOW = ("sites.unipa.it", "archive.org", "zenodo.org", "digbib.bibliothek.kit.edu")
a = sys.argv[1]
if a == "grep":
    name, rx = sys.argv[2], sys.argv[3]; ctx = int(sys.argv[4]) if len(sys.argv) > 4 else 150
    assert re.fullmatch(r"[A-Za-z0-9._-]+", name)
    t = open(OUT + name + ".txt", encoding="utf-8").read()
    pages = t.split("=== page ")
    n = 0
    for pg in pages[1:]:
        num, _, body = pg.partition(" ===")
        flat = re.sub(r"\s+", " ", body)
        last = -999
        for m in re.finditer(rx, flat, re.I):
            if m.start() - last < ctx: continue
            last = m.start(); n += 1
            print("[p%s] %s" % (num, flat[max(0, m.start() - ctx):m.end() + ctx]))
    print("hits:", n)
elif a == "png":
    name, pn = sys.argv[2], int(sys.argv[3]); z = float(sys.argv[4]) if len(sys.argv) > 4 else 1.6
    assert re.fullmatch(r"[A-Za-z0-9._-]+", name)
    d = fitz.open(OUT + name + ".pdf")
    pix = d[pn - 1].get_pixmap(matrix=fitz.Matrix(z, z)); p = OUT + "%s_p%d.png" % (name, pn); pix.save(p); print(p, pix.width, pix.height)
else:
    url, name = a, sys.argv[2]
    assert re.fullmatch(r"[A-Za-z0-9._-]+", name)
    assert url.startswith("https://") and urllib.parse.urlparse(url).netloc in ALLOW
    p = OUT + name + ".pdf"
    if not os.path.exists(p):
        open(p, "wb").write(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300).read())
    d = fitz.open(p)
    with open(OUT + name + ".txt", "w", encoding="utf-8") as f:
        for i, pg in enumerate(d):
            f.write("=== page %d ===\n%s\n" % (i + 1, pg.get_text()))
    print(p, os.path.getsize(p), "bytes; pages", len(d))
print("PASS")
