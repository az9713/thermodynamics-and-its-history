import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/avogadro/")
ia = open(OUT + "ia_MxgT.txt", encoding="utf-8", errors="replace").read()
s = ia[124427:171173]
for w in [r"\bloi\b", r"\bloix\b", r"particule", r"atome", r"supposition", r"densit[ée]"]:
    hits = [(m.start(), s[max(0, m.start() - 50):m.start() + 60].replace("\n", " ")) for m in re.finditer(w, s, flags=re.I)]
    print(w, len(hits))
    if w in (r"\bloi\b",):
        for h in hits: print("   ", h)
print("PASS")
