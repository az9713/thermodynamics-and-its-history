import fitz
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/avogadro/")
d = fitz.open(OUT + "avogadro1811.pdf")
print("pages", len(d))
for i, p in enumerate(d):
    t = p.get_text()[:150].replace("\n", " | ")
    print(i, p.rect, len(p.get_text()), t)
    pix = p.get_pixmap(matrix=fitz.Matrix(2.2, 2.2))
    pix.save(OUT + "nd_p%02d.png" % i)
print("PASS")
