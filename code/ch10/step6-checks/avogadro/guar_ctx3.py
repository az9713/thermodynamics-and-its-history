import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
g = open(OUT + "s6a/dbc.wroc.pl.003875_djvu.txt", encoding="utf-8", errors="replace").read()
g = g[g.find("Mémoire intéressant", 344000):g.find("Traduzione della Memoria precedente", 344000)]
for k in ["1,9869", "9,97", "0,96782", "1,5196", "2,2", "17,4", "34,9", "4,212"]:
    for m in list(re.finditer(re.escape(k), g))[:2]:
        print("###", k, m.start(), repr(g[max(0, m.start() - 200):m.start() + 160]))
i = g.find("13 + 3")
print("### p64 ammonia", repr(g[i - 350:i + 300]))
rep = open(OUT + "avogadro/part2.md", encoding="utf-8").read() + open(OUT + "avogadro/part3.md", encoding="utf-8").read()
for k in ["1,9862", "13 + 5", "13+5"]:
    for m in list(re.finditer(re.escape(k), rep))[:2]:
        print("### REPORT", k, repr(rep[max(0, m.start() - 250):m.start() + 200]))
