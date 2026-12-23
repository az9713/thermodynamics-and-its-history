import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/avogadro/")
ia = open(OUT + "ia_MxgT.txt", encoding="utf-8", errors="replace").read()
for pat in [r"Gay-Lussac\s+a\s+fait\s+voir", r"Berthollet\s+sur\s+les\s+combinaisons", r"proportions\s+fixes\."]:
    print(pat, [(m.start(), ia[m.start():m.start()+60].replace("\n", "|")) for m in re.finditer(pat, ia)][:5])
