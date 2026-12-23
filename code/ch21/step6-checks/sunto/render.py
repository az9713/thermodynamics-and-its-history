"""Render PDF pages of an archive.org item to PNG in the scratch folder.
usage: python -X utf8 -I render.py PDF OUTPREFIX FIRST LAST [ZOOM]   (0-based PDF page indices, inclusive)"""
import sys, re, fitz
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/sunto/img/")
import os; os.makedirs(SCR, exist_ok=True)
pdf, pre, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
z = float(sys.argv[5]) if len(sys.argv) > 5 else 1.5
assert re.fullmatch(r"[A-Za-z0-9._-]+", pre)
d = fitz.open(pdf)
print("pages", len(d))
for i in range(a, b + 1):
    pix = d[i].get_pixmap(matrix=fitz.Matrix(z, z))
    fn = f"{SCR}{pre}_{i:03d}.png"
    pix.save(fn)
    print(fn, pix.width, pix.height)
