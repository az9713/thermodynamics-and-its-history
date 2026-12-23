import fitz, sys
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/avogadro/")
d = fitz.open(OUT + "avogadro1811.pdf")
# spec: name, page index, y0, y1 in the 2.2x coordinates (page image 936 x 1257)
specs = [
 ("c59a", 1, 880, 1040),
 ("c60a", 2, 70, 170),
 ("c62a", 4, 880, 1010),
 ("c63a", 5, 80, 300),
 ("c63b", 5, 560, 760),
 ("c64a", 6, 60, 140),
 ("c64b", 6, 720, 900),
 ("c65a", 7, 380, 520),
 ("c66a", 8, 340, 460),
 ("c66b", 8, 470, 590),
 ("c69a", 11, 60, 180),
 ("c70a", 12, 180, 360),
 ("c70b", 12, 560, 720),
 ("c71a", 13, 150, 330),
 ("c71b", 13, 380, 560),
 ("c72a", 14, 60, 140),
 ("c72b", 14, 800, 900),
]
k = 4.0
for name, pi, y0, y1 in specs:
    p = d[pi]
    s = 2.2
    r = fitz.Rect(0, y0 / s, p.rect.width, y1 / s)
    pix = p.get_pixmap(matrix=fitz.Matrix(k, k), clip=r)
    pix.save(OUT + name + ".png")
    print(name, pix.width, pix.height)
print("PASS")
