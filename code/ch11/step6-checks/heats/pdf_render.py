"""Render PDF pages to JPEG. Usage: pdf_render.py FILE OUTPREFIX zoom idx1 idx2 ... (0-based indexes; ranges a-b allowed)"""
import sys, fitz
f, pre, z = sys.argv[1], sys.argv[2], float(sys.argv[3])
idx = []
for a in sys.argv[4:]:
    if "-" in a:
        x, y = a.split("-")
        idx += list(range(int(x), int(y) + 1))
    else:
        idx.append(int(a))
d = fitz.open(f)
for i in idx:
    pix = d[i].get_pixmap(matrix=fitz.Matrix(z, z))
    p = f"{pre}{i}.jpg"
    pix.save(p, jpg_quality=80)
    print(p, pix.width, pix.height)
