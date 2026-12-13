"""Crop a region of a PDF page at high zoom. Usage: python crop_pdf.py PDF LEAF OUT X0 Y0 X1 Y1 ZOOM
(X,Y as fractions 0..1 of the page width and height). Prints PASS."""
import sys, fitz
pdf, leaf, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
x0, y0, x1, y1 = map(float, sys.argv[4:8])
z = float(sys.argv[8])
doc = fitz.open(pdf)
r = doc[leaf].rect
clip = fitz.Rect(r.x0 + x0 * r.width, r.y0 + y0 * r.height, r.x0 + x1 * r.width, r.y0 + y1 * r.height)
pix = doc[leaf].get_pixmap(matrix=fitz.Matrix(z, z), clip=clip)
pix.save(out)
print(out, pix.width, pix.height)
print("PASS")
