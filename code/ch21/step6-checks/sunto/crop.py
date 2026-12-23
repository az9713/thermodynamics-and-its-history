"""Render a PDF page region at a zoom, optional rotation. usage: python -X utf8 -I crop.py PDF IDX OUT ZOOM X0 Y0 X1 Y1 [ROT]
   region in fractions 0..1 of the page (before rotation). ROT in degrees (90 or 270) rotates the output image."""
import sys, re, fitz
from PIL import Image
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/sunto/img/")
pdf, idx, out, z = sys.argv[1], int(sys.argv[2]), sys.argv[3], float(sys.argv[4])
x0, y0, x1, y1 = [float(v) for v in sys.argv[5:9]]
rot = int(sys.argv[9]) if len(sys.argv) > 9 else 0
assert re.fullmatch(r"[A-Za-z0-9._-]+", out)
d = fitz.open(pdf); p = d[idx]; r = p.rect
clip = fitz.Rect(r.x0 + x0*r.width, r.y0 + y0*r.height, r.x0 + x1*r.width, r.y0 + y1*r.height)
pix = p.get_pixmap(matrix=fitz.Matrix(z, z), clip=clip)
fn = SCR + out + ".png"; pix.save(fn)
if rot:
    im = Image.open(fn); im = im.rotate(rot, expand=True); im.save(fn)
print(fn, pix.width, pix.height)
