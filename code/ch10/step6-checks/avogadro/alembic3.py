import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
a = open(OUT + "s6a/b2168764x_djvu.txt", encoding="utf-8", errors="replace").read()
g = open(OUT + "avogadro/german_H3c6.txt", encoding="utf-8", errors="replace").read()
a1 = re.sub(r"[ \t]+", " ", a)
print(a1[0:2500])
print("=== Alembic: ammonia")
for m in re.finditer(r"8\W{0,3}1\W?19|\(13", a):
    print(m.start(), repr(a[m.start() - 250:m.start() + 150]))
print("=== Alembic: 95.02 region")
print(repr(a[67380:67700]))
print("=== German: heads")
print(g[1400:2400])
for pat in [r"8\W{0,2}119", r"95\W{0,2}02", r"92\W{0,2}02", r"13\W{0,2}25", r"94", r"4\W{0,2}2126"]:
    print(pat, [(m.start(), g[max(0, m.start() - 60):m.start() + 60].replace("\n", " ")) for m in re.finditer(pat, g)][:4])
print("=== German: about hypothesis & Dalton, p.76 end")
k = g.find("Berthollet")
print(k, repr(g[k - 900:k + 300]))
