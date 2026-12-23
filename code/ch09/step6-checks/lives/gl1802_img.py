import fitz
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch09/lives/")
d = fitz.open(SCR + "gaylussac1802.pdf")
p = d[10]
pm = p.get_pixmap(matrix=fitz.Matrix(1.6, 1.6))
pm.save(SCR + "img/gl1802_idx10.png")
print(pm.width, pm.height)
print("PASS")
