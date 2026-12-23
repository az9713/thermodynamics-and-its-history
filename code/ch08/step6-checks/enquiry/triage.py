"""Triage leaves 97-202 (pp. 77-182) by key words. Prints a table: page, hits."""
import json, re
d = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/enquiry/")
leaves = {int(k): v for k, v in json.load(open(d + "leaves.json", encoding="utf-8")).items()}
words = ["caloric", "frigorific", "latent", "capacity", "motion", "vibrat", "undulat", "ether", "aether", "material", "substance",
         "Pictet", "Prevost", "Saussure", "Davy", "Leslie", "Lavoisier", "Black", "Crawford", "Irvine", "Newton", "Banks", "Fordyce",
         "Berthollet", "Institution", "Institute", "Euler", "Lambert", "Herschel", "Franklin", "Wedgwood", "Priestley", "Laplace", "Boyle", "Bacon", "Locke", "Hooke", "Count", "friction", "mechanical"]
print("page leaf | digits% | hits")
for lf in range(97, 203):
    t = leaves[lf]
    pg = lf - 20
    nd = sum(c.isdigit() for c in t); dens = 100 * nd / max(1, len(t))
    hits = {}
    for w in words:
        n = len(re.findall(w, t, re.I))
        if n: hits[w] = n
    print(pg, lf, f"{dens:4.1f}", len(t), hits)
for lf in range(203, 207):
    print(lf, repr(leaves[lf][:100]))
print("PASS")
