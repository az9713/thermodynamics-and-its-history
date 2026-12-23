import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
g = open(OUT + "s6a/dbc.wroc.pl.003875_djvu.txt", encoding="utf-8", errors="replace").read()
g = g[g.find("Mémoire intéressant", 344000):g.find("Traduzione della Memoria precedente", 344000)]
rep = ""
for f in ["part1.md", "part2.md", "part3.md", "part4.md"]:
    rep += open(OUT + "avogadro/" + f, encoding="utf-8").read()
# take only the quoted essay text (inside "quote" lines) from the report
quotes = " ".join(re.findall(r'^- (?:quote|footnote)[^\n]*', rep, flags=re.M))
pat = r"\d+[,.]\d+"
G = re.findall(pat, g); R = re.findall(pat, quotes)
from collections import Counter
cg, cr = Counter(G), Counter(R)
print("Guareschi essay numbers:", len(G), " report quotes numbers:", len(R))
print("in Guareschi, not in report quotes:", sorted(k for k in cg if k not in cr))
print("in report quotes, not in Guareschi:", sorted(k for k in cr if k not in cg))
# the three non-decimal forms
for k in ["13 + 5", "13+5", "13 + 3", "13+3", "6 + 5", "6 + 1"]:
    print(repr(k), [m.start() for m in re.finditer(re.escape(k), g)][:5])
print("PASS")
