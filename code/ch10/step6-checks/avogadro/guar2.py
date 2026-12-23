import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
g = open(OUT + "s6a/dbc.wroc.pl.003875_djvu.txt", encoding="utf-8", errors="replace").read()
def ctx(pos, a=250, b=350):
    print("----", pos)
    print(g[max(0, pos - a):pos + b])
print("=== footnote (1) and head of the reprint")
print(g[344352:345700])
for pos in [357896, 363109, 364539, 378856, 380592, 408077, 410488, 409461]:
    ctx(pos)
# find the ammonia fraction in the reprint
for m in re.finditer(r"doit\s+être", g[364000:366500]):
    ctx(364000 + m.start(), 50, 300)
