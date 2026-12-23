import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/avogadro/")
ia = open(OUT + "ia_MxgT.txt", encoding="utf-8", errors="replace").read()
s = ia[124427:171173]
names = ["Gay-Lussac", "Dalton", "Thomson", "Davy", "Kirwan", "Rose", "Hassenfratz", "Proust", "Fourcroy", "Thenard", "Thénard", "Biot", "Arago", "Berthollet", "Laplace", "Haüy", "Ampère", "Berzelius", "Richter", "Humboldt", "Lavoisier", "Wollaston", "Cruikshank", "Vauquelin", "Wenzel", "Higgins", "Bérard", "Tralès", "Delamétherie", "Turin", "Italie", "atome", "particule", "partage", "oxigénicité", "ci-après"]
for n in names:
    c = len(re.findall(n, s, flags=re.I))
    print(f"{n:14s} {c}")
print("PASS")
