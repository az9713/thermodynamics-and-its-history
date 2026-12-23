"""Render pages of a PDF in the scratch folder with PyMuPDF; or search its text layer.
python -X utf8 -I pdfpages.py find FILE.pdf PATTERN
python -X utf8 -I pdfpages.py render FILE.pdf INDEX0 [INDEX0...] [--zoom 1.6]   (0-based page index; output FILE_pN.png in scratch)"""
import sys, re, os
import fitz
S = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch11/theory')
cmd, f = sys.argv[1], sys.argv[2]
doc = fitz.open(f)
base = os.path.splitext(os.path.basename(f))[0]
if cmd == 'find':
    pat = re.compile(sys.argv[3].replace(' ', r'\s+'), re.I)
    for i, p in enumerate(doc):
        t = p.get_text()
        if pat.search(t):
            print(i, re.sub(r'\s+', ' ', t)[:100])
elif cmd == 'render':
    zoom = 1.6
    idx = []
    a = sys.argv[3:]
    j = 0
    while j < len(a):
        if a[j] == '--zoom': zoom = float(a[j + 1]); j += 2
        else: idx.append(int(a[j])); j += 1
    for i in idx:
        pix = doc[i].get_pixmap(matrix=fitz.Matrix(zoom, zoom))
        out = f'{S}/{base}_p{i}.png'
        pix.save(out)
        print(out, pix.width, pix.height)
print('pages', len(doc))
