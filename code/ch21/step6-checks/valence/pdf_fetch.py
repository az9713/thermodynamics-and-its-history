"""Download a PDF (https only, host in an allowed list) to the scratch folder and render its pages to PNG with PyMuPDF.
usage: python -X utf8 -I pdf_fetch.py URL OUTNAME [ZOOM]
  writes scratch/OUTNAME.pdf and scratch/OUTNAME_pN.png (N from 1), prints the page count, the text length per page and the first 150 chars.
Last line PASS."""
import re, sys, os, urllib.request, urllib.parse
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/valence/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
url, name = sys.argv[1], sys.argv[2]
zoom = float(sys.argv[3]) if len(sys.argv) > 3 else 1.6
assert re.fullmatch(r"[A-Za-z0-9._-]+", name)
host = urllib.parse.urlparse(url).netloc
assert url.startswith("https://") and host in ("zenodo.org", "archive.org", "ia800805.us.archive.org", "ia601600.us.archive.org"), host
p = OUT + name + ".pdf"
if not os.path.exists(p):
    open(p, "wb").write(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300).read())
print(p, os.path.getsize(p), "bytes")
import fitz
d = fitz.open(p)
print("pages:", len(d))
for i, pg in enumerate(d):
    pix = pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom))
    pix.save(OUT + "%s_p%d.png" % (name, i + 1))
    t = pg.get_text()
    print(i + 1, len(t), repr(t[:100]))
print("PASS")
