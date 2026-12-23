import re, fitz
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
d = fitz.open(OUT + "avogadro/avogadro1811.pdf")
txt = "\n".join(p.get_text() for p in d)
for w in ["ailleurs", "ci-apr", "mémoire suivant", "dans un autre", "suite", "je montrerai", "dans la suite", "j'exposerai", "nous verrons"]:
    for m in re.finditer(w, txt):
        s = max(0, m.start() - 70); e = min(len(txt), m.end() + 70)
        print("ND OCR", w, "|", txt[s:e].replace("\n", " "))
g = open(OUT + "s6a/dbc.wroc.pl.003875_djvu.txt", encoding="utf-8", errors="replace").read()
print(len(g))
for m in re.finditer(r"ESSAI\s+D.UNE\s+MANI", g):
    print("essay head at", m.start(), repr(g[m.start() - 200:m.start() + 300]))
for key in ["13 + 5", "13+5", "92,02", "95,02", "0,0732", "13,25", "13,26", "94 environ", "4,21267", "4,2126", "1,10359", "15,074"]:
    print(key, [m.start() for m in re.finditer(re.escape(key), g)][:20])
