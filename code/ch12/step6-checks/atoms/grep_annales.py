# Source 5 search: Annales de chimie et de physique, tomes 11-14 and 16-21 (IA s3id family), OCR text.
# Prints every hit of "Dulong et Petit", "Petit et Dulong", "capacit... pour la chaleur", "chaleurs sp... des atomes" with 1 line of context.
# usage: python -X utf8 -I grep_annales.py
import re, sys, urllib.request
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/atoms/")
IDS = {11: "s3id13207790", 12: "s3id13207800", 13: "s3id13207810", 14: "s3id13207820",
       16: "s3id13207840", 17: "s3id13207850", 18: "s3id13207860", 19: "s3id13207870", 20: "s3id13207880", 21: "s3id13207890"}
PATS = [r"Dulong\s+et\s+Petit", r"Petit\s+et\s+Dulong", r"capacit[eéè]s?\s+pour\s+la\s+chaleur", r"loi\s+de\s+MM", r"atomes?\s+[^.]{0,60}chaleur"]
def get(i):
    import os
    fn = S + f"annales_t{i}.txt"
    if not os.path.exists(fn):
        r = urllib.request.Request(f"https://archive.org/download/{IDS[i]}/{IDS[i]}_djvu.txt", headers={"User-Agent": "Mozilla/5.0"})
        open(fn, "wb").write(urllib.request.urlopen(r, timeout=300).read())
    return open(fn, encoding="utf8", errors="replace").read()
for i in IDS:
    try:
        t = get(i)
    except Exception as e:
        print("tome", i, "FAILED", e); continue
    m0 = re.search(r"TOME\s+([A-ZÉ]+)", t[:20000])
    print("=== tome", i, IDS[i], len(t), "chars; first TOME word:", m0.group(0) if m0 else None)
    for p in PATS:
        for m in re.finditer(p, t):
            print("  [%s] @%d: %s" % (p[:18], m.start(), " ".join(t[max(0, m.start() - 160):m.start() + 220].split())))
print("DONE")
