"""Render one page of a scratch PDF at a given zoom.
usage: python -X utf8 -I pdf_page.py NAME PAGE ZOOM  -> scratch/NAME_pPAGE_zZOOM.png ; last line PASS"""
import re, sys, fitz
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/valence/")
name, page, zoom = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
assert re.fullmatch(r"[A-Za-z0-9._-]+", name)
d = fitz.open(OUT + name + ".pdf")
out = OUT + "%s_p%d_z%s.png" % (name, page, sys.argv[3])
d[page - 1].get_pixmap(matrix=fitz.Matrix(zoom, zoom)).save(out)
print(out)
print("PASS")
