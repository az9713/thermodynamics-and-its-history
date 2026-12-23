import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
a = open(OUT + "s6a/b2168764x_djvu.txt", encoding="utf-8", errors="replace").read()
d = open(OUT + "avogadro/german_H3c6.txt", encoding="utf-8", errors="replace").read()
print("=== Alembic: head of Avogadro")
for m in re.finditer(r"AVOGADRO|Avogadro", a[44000:50000]):
    pass
i = a.find("Essay  on  a  Manner")
print(i)
j = a.find("Essay")
print([m.start() for m in re.finditer(r"Essay\s+on", a)][:4])
for m in list(re.finditer(r"Essay\s+on", a))[:1]:
    print(repr(a[m.start() - 300:m.start() + 700]))
print("=== Alembic: ammonia sentence")
for m in re.finditer(r"ammonia", a[60000:66000]):
    print(60000 + m.start(), repr(a[60000 + m.start() - 150:60000 + m.start() + 350])); break
k = a.find("(13", 56000)
print("(13 at", k, repr(a[k - 300:k + 250]) if k > 0 else "")
print("=== Alembic 92.02 context")
print(repr(a[69900:70500]))
print("=== German: translator / source of text")
for pat in [r"[Üü]bersetz", r"Uebersetz", r"aus dem Franz", r"Journal de Physique"]:
    print(pat, [(m.start(), d[max(0, m.start() - 100):m.start() + 160].replace("\n", " ")) for m in re.finditer(pat, d)][:3])
print("=== German: 92 context")
print(repr(d[21200:21500]))
print("PASS")
