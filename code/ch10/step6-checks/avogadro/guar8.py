import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
g = open(OUT + "s6a/dbc.wroc.pl.003875_djvu.txt", encoding="utf-8", errors="replace").read()
seg = g[31000:60000]
# running heads give the page: find page heads "XIV DISCORSO" / "DISCORSO STORICO-CRITICO XV"
heads = [(m.start(), m.group(0)) for m in re.finditer(r"(?:[IVXL]+\s+DISCORSO STORICO-CRITICO|DISCORSO STORICO-CRITICO\s+[IVXL]+)", g[28000:62000])]
print(heads[:40])
for kw in ["ignor", "silenzio", "primo a ", "Gerhardt", "Dalton", "Berzelius ", "Davy", "citat", "Thomson", "Dumas"]:
    for m in list(re.finditer(kw, seg))[:3]:
        p = 31000 + m.start()
        print("###", kw, p, repr(g[max(0, p - 220):p + 320]))
