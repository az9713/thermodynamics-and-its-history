"""Source 3: locate key strings in the Journal de l'Ecole polytechnique OCR between the head (p.189) and the end (p.294)."""
import re
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/cooling/")
t = open(S + "jep.txt", encoding="utf-8", errors="replace").read()
m0 = re.search(r"LA\s+MESURE\s+DES\s+TEMPERATURES", t)
assert m0, "head not found"
A = m0.start()
print("head at", A)
# find the next page header after p. 294
for m in re.finditer(r"PHYSIQUE\.\s*(\d{3})|(\d{3})\s*PHYSIQUE\.", t[A:A + 260000]):
    pass
pages = [(A + m.start(), m.group(1) or m.group(2)) for m in re.finditer(r"PHYSIQUE\.\s*(\d{3})|(\d{3})\s*PHYSIQUE\.", t[A:A + 260000])]
print("page markers:", [(p[1]) for p in pages][:120])
last = [p for p in pages if p[1] == "294"]
print("294 marker:", last)
keys = ["1,0077", "1,233", "5,707", "0,315", "0,38", "0,517", "0,501", "0,00919", "0,0318", "1,366", "1,301", "1,431", "1,415",
        "2,037", "0,45 pour", "7e Loi", "7.me", "septième", "SECONDE PARTIE", "PREMIÈRE PARTIE", "PREMIERE PARTIE", "Seconde partie", "Première partie",
        "TROISIÈME", "capacités", "chaleurs spécifiques", "calorique spécifique", "400", "prix", "Chevreul", "CHEVREUL"]
E = A + 260000
for k in keys:
    hits = [m.start() + 0 for m in re.finditer(re.escape(k), t[A:E])]
    print("%-22s %3d" % (k, len(hits)), [h + A for h in hits[:8]])
print("PASS")
