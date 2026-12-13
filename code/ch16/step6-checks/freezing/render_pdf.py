"""Render pages of a PDF (scratch folder) to PNG. Usage: python render_pdf.py PDF OUTPREFIX FIRST LAST [ZOOM]. Prints PASS."""
import sys, fitz
pdf, out, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
z = float(sys.argv[5]) if len(sys.argv) > 5 else 2.0
doc = fitz.open(pdf)
print("pages", len(doc))
for i in range(a, b + 1):
    pix = doc[i].get_pixmap(matrix=fitz.Matrix(z, z))
    f = f"{out}_leaf{i}.png"
    pix.save(f)
    print(f, pix.width, pix.height)
print("PASS")
