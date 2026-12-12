"""Render a region of a PDF page at high zoom. Usage: pdf_crop.py FILE idx zoom x0 y0 x1 y1 OUT (fractions of page 0..1)"""
import sys, fitz
f, idx, z = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
x0, y0, x1, y1 = map(float, sys.argv[4:8])
out = sys.argv[8]
d = fitz.open(f)
p = d[idx]
r = p.rect
clip = fitz.Rect(r.x0 + x0 * r.width, r.y0 + y0 * r.height, r.x0 + x1 * r.width, r.y0 + y1 * r.height)
pix = p.get_pixmap(matrix=fitz.Matrix(z, z), clip=clip)
pix.save(out, jpg_quality=85)
print(out, pix.width, pix.height)
