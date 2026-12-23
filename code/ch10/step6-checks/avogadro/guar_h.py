import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
G = open(OUT + "s6a/dbc.wroc.pl.003875_djvu.txt", encoding="utf-8", errors="replace").read()
heads = [(m.start(), m.group(0).replace("\n", " ")) for m in re.finditer(r"(?:[IVXL]+\s+DISCORSO STORICO-CRITICO|DISCORSO STORICO-CRITICO\s+[IVXL]+)", G[:200000])]
def page(p):
    h = [x for x in heads if x[0] <= p]
    return h[-1][1] if h else "?"
for off, a, b in [(98638, 500, 900), (85690, 500, 900), (55659, 700, 300), (115179, 500, 700)]:
    print("=====", off, "after head:", page(off))
    print(G[off - a:off + b])
g = G[G.find("Mémoire intéressant", 344000):G.find("Traduzione della Memoria precedente", 344000)]
print("===== Guareschi notes in the French reprint")
for m in re.finditer(r"\n\s*\(([1-9a])\)\s+[A-ZÀ-Ý][^\n]{10,}", g):
    print(m.start(), repr(g[m.start():m.start() + 330]))
i = g.find("4,21")
print("4,21 at", i, repr(g[i - 100:i + 120]) if i > 0 else "")
print("PASS")
