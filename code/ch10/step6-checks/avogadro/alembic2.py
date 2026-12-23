import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
a = open(OUT + "s6a/b2168764x_djvu.txt", encoding="utf-8", errors="replace").read()
print(repr(a[48000:49300]))
print("-----")
i = [m.start() for m in re.finditer(r"8\.119", a)]
print("8.119 at", i)
for p in i[:2]:
    print(repr(a[p - 300:p + 200]))
print("-----")
j = a.find("ESSAY")
print(j, repr(a[51000:52300]))
print("----- 0.0732 context (water)")
print(repr(a[60900:61300]))
print("----- 92.02")
print(repr(a[70100:70600]))
print("----- 13.25")
print(repr(a[85900:86200]))
g = open(OUT + "avogadro/german_H3c6.txt", encoding="utf-8", errors="replace").read()
print("----- German heads")
for m in re.finditer(r"Avogadro", g):
    print(m.start(), repr(g[max(0, m.start() - 80):m.start() + 160]))
    if m.start() > 40000: break
