import fitz, sys, json
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/avogadro/")
d = fitz.open(OUT + "avogadro1811.pdf")
# spec file (JSON): list of [name, page index, x0, y0, x1, y1 (2.2x coordinates), zoom]
specs = json.load(open(sys.argv[1], encoding="utf-8"))
s = 2.2
for name, pi, x0, y0, x1, y1, k in specs:
    p = d[pi]
    r = fitz.Rect(x0 / s, y0 / s, x1 / s, y1 / s)
    pix = p.get_pixmap(matrix=fitz.Matrix(k, k), clip=r)
    pix.save(OUT + name + ".png")
    print(name, pix.width, pix.height)
print("PASS")
