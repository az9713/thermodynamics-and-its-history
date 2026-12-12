import sys, fitz
pdf, out = sys.argv[1], sys.argv[2]
d = fitz.open(pdf)
for i in range(len(d)):
    d[i].get_pixmap(dpi=110).save(f"{out}_p{i+1}.png")
print(len(d))
