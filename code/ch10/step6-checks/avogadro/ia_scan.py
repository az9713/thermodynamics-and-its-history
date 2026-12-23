import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/avogadro/")
t = open(OUT + "ia_MxgT.txt", encoding="utf-8", errors="replace").read()
print(len(t))
print("--- head")
print(t[:3500])
print("--- JUILLET/AOUT signature lines")
for m in re.finditer(r"(Tome\s+LXXIII|JUILLET\s+an|AOUT\s+an|AOÛT\s+an)", t):
    s = max(0, m.start() - 80); e = min(len(t), m.end() + 80)
    print(m.start(), repr(t[s:e]))
