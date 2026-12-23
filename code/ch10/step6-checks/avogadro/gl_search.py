import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
t = open(OUT + "s6a/bub_gb_Nl87AAAAcAAJ_2_djvu.txt", encoding="utf-8", errors="replace").read()
print(len(t))
keys = ["1,10359", "0,07321", "0,96913", "1,03636", "1,52092", "0,625", "2,470", "1,278", "1,5196", "0,96782", "1,0645", "2,265", "4,16", "2,0967", "1,272", "0,59", "0,0732"]
for k in keys:
    pat = k.replace(",", r"[,.\s]\s?")
    hits = [m.start() for m in re.finditer(pat, t)]
    print(k, hits[:12])
# locate the memoir start and the page where densities are tabulated
for m in re.finditer(r"M[ÉE]MOIRE\s+SUR\s+LA\s+COMBINAISON", t):
    print("memoir head", m.start(), repr(t[m.start():m.start() + 300]))
    break
