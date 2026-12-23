import fitz, sys
for d in ("philtrans00461941", "paper-doi-10_1098_rspl_1866_0039"):
    base = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/transport/") + d + "/"
    doc = fitz.open(base + "p.pdf")
    print(d, "pages", len(doc))
    for i, pg in enumerate(doc):
        pix = pg.get_pixmap(matrix=fitz.Matrix(1.6, 1.6))
        pix.save(base + "pdfpage%d.png" % (i + 1))
        print(" page", i + 1, pix.width, pix.height, "chars", len(pg.get_text()))
print("PASS")
