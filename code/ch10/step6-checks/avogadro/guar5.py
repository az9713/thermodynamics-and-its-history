import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
g = open(OUT + "s6a/dbc.wroc.pl.003875_djvu.txt", encoding="utf-8", errors="replace").read()
seg = g[344000:392011]
for m in re.finditer(r"\n[\(\[]?\s?(\d)\s?[\)\]]\s+[A-Za-zÀ-ÿ]", seg):
    p = 344000 + m.start()
    print(p, repr(g[p:p + 420]))
    print()
