import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
a = open(OUT + "s6a/b2168764x_djvu.txt", encoding="utf-8", errors="replace").read()
g = open(OUT + "s6a/dbc.wroc.pl.003875_djvu.txt", encoding="utf-8", errors="replace").read()
d = open(OUT + "avogadro/german_H3c6.txt", encoding="utf-8", errors="replace").read()
pats = [r"Avogadro.{0,3}s\s+(hypothesis|law|rule|principle)", r"hypothesis\s+of\s+Avogadro", r"loi\s+d.Avogadro", r"hypoth[eè]se\s+d.Avogadro",
        r"legge\s+di\s+Avogadro", r"ipotesi\s+di\s+Avogadro", r"Avogadro.?sche[sn]?\s+(Gesetz|Hypothese|Regel)", r"Avogadro.?s\s+Gesetz",
        r"legge\s+d.Avogadro", r"Avogadro.{0,6}Ampère", r"Ampère.{0,8}Avogadro"]
for name, t in [("Alembic 1893", a), ("Guareschi 1911", g), ("Klassiker 1889", d)]:
    for p in pats:
        hits = [(m.start(), t[max(0, m.start() - 70):m.end() + 70].replace("\n", " ")) for m in re.finditer(p, t, flags=re.I | re.S)]
        if hits:
            print(name, p, len(hits))
            for h in hits[:2]:
                print("   ", h)
print("PASS")
