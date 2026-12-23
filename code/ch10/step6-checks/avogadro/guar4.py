import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
g = open(OUT + "s6a/dbc.wroc.pl.003875_djvu.txt", encoding="utf-8", errors="replace").read()
print(g[392011:394400])
print("=======")
for m in re.finditer(r"errore\s+di\s+stampa|erroneamente|corre[gt]|stampa", g[392000:440000]):
    p = 392000 + m.start()
    print(p, repr(g[p - 150:p + 250]))
print("=== Guareschi notes to the French text (1), (2)... after the French essay")
j = g.find("avec la théorie \ndes proportions fixes (9)", 380000)
print(j)
# the notes are printed at the foot of pages; list lines starting with '(1)'..'(9)' between 344000 and 392000
for m in re.finditer(r"\n\((\d)\) ([^\n]{0,200})", g[344000:392011]):
    print(m.group(1), m.group(2))
