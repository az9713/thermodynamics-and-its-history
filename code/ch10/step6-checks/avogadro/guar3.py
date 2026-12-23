import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
g = open(OUT + "s6a/dbc.wroc.pl.003875_djvu.txt", encoding="utf-8", errors="replace").read()
def ctx(pos, a=200, b=500):
    print("----", pos)
    print(g[max(0, pos - a):pos + b])
print("=== ammonia fraction, reprint")
for m in re.finditer(r"8,119", g[340000:400000]):
    ctx(340000 + m.start(), 400, 250)
print("=== note (1) on molecules integrantes, reprint")
i = g.find("molécules intégrantes (1)", 344000)
print(i)
seg = g[345600:347200]
print(seg)
print("=== 0,0732 p.63 water")
ctx(356379, 300, 300)
print("=== 1811 essay: Italian head and Guareschi notes")
for m in re.finditer(r"SAGGIO\s+DI\s+UN\s+MODO", g):
    print(m.start(), repr(g[m.start() - 100:m.start() + 250]))
    break
