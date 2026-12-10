# usage: pdfpage.py PDF find REGEX | pdfpage.py PDF render OUTPREFIX page... (0-based) | pdfpage.py PDF text page...
import sys, re, fitz
doc = fitz.open(sys.argv[1])
cmd = sys.argv[2]
if cmd == "find":
    pat = re.compile(sys.argv[3], re.I)
    for i, p in enumerate(doc):
        t = p.get_text()
        if pat.search(t):
            print("page", i, "chars", len(t))
elif cmd == "text":
    for n in sys.argv[3:]:
        print("=== page", n); print(doc[int(n)].get_text())
elif cmd == "render":
    pre = sys.argv[3]
    for n in sys.argv[4:]:
        p = doc[int(n)]
        z = 1100 / p.rect.width
        pix = p.get_pixmap(matrix=fitz.Matrix(z, z))
        pix.save(f"{pre}_p{n}.jpg")
        print("saved", f"{pre}_p{n}.jpg", pix.width, pix.height)
print("pages", len(doc))
