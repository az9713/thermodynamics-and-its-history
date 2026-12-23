import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
t = open(OUT + "s6a/bub_gb_Nl87AAAAcAAJ_2_djvu.txt", encoding="utf-8", errors="replace").read()
# the region before the table: find memoir head and page numbers
for m in re.finditer(r"M[ÉE]MOIRE\s+SUR\s+[^\n]{0,80}", t[300000:335000]):
    print(300000 + m.start(), repr(m.group(0)))
print("======= table region")
print(t[331600:334300])
print("======= ammonia / nitreux volumes in memoir")
for k in [r"gaz\s+ammoniac", r"100\s+(parties|de)\s+gaz\s+azote", r"deux\s+fois\s+son\s+volume"]:
    print(k, [m.start() for m in re.finditer(k, t[240000:300000])][:6])
