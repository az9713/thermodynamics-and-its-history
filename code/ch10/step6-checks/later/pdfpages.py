"""Render pages of a PDF to JPEG and dump the text layer. Usage: pdfpages.py pdf first_index last_index outdir prefix zoom
Writes outdir/prefix_<index>.jpg and outdir/prefix_text.txt (text of each page with a marker)."""
import sys, os
import fitz
pdf, a, b, out, pre, zoom = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5], float(sys.argv[6])
os.makedirs(out, exist_ok=True)
d = fitz.open(pdf)
txt = []
for i in range(a, b + 1):
    p = d[i]
    pix = p.get_pixmap(matrix=fitz.Matrix(zoom, zoom))
    pix.save(os.path.join(out, "%s_%d.jpg" % (pre, i)), jpg_quality=80)
    txt.append("\n=====[INDEX %d]=====\n%s" % (i, p.get_text()))
open(os.path.join(out, pre + "_text.txt"), "w", encoding="utf-8").write("".join(txt))
print("done", a, b)
print("PASS")
