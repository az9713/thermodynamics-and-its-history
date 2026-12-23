"""names.py: OCR count of every person named in Clausius's steam-engine paper (Annalen 97, No. 3 pp. 441-476 and No. 4 pp. 513-558), task clausius, chapter 19.
Run: python -X utf8 -I names.py   (last line PASS). OCR only: a count is a lower bound (OCR splits or garbles names); the page of a name is read on the image, see the page map."""
import re

D = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch19/clausius/")
t3 = open(D + "sim_annalen-der-physik_1856_97_3/sim_annalen-der-physik_1856_97_3_djvu.txt", encoding="utf-8", errors="replace").read()
t4 = open(D + "sim_annalen-der-physik_1856_97_4/sim_annalen-der-physik_1856_97_4_djvu.txt", encoding="utf-8", errors="replace").read()

# Part 1: from the head of the paper to the head of the next article (VI, Kupferwismutherz).
a = re.search(r"Ueber\s+die\s+Anwendung\s+der\s+mechanischen", t3)
b = re.search(r"Kupferwismutherz", t3[a.end():]) if a else None
assert a and b, "head or end of Part 1 not found in OCR"
p1 = t3[a.start():a.end() + b.start()]
# Part 2: from the head 'Ueber die Anwendung' in No. 4 to the next article (look for 'VI.' or 'II.' after the table); keep to the end of the table 'Tabelle' + 20000 characters as a cap.
a4 = re.search(r"Ueber\s+die\s+Anwendung\s+der\s+mechanischen", t4)
assert a4, "head of Part 2 not found in OCR"
rest = t4[a4.start():]
e4 = re.search(r"\n\s*(II|III|IV|V|VI|VII)\.\s+[A-Z][^\n]{10,}\n", rest[60000:])   # next article after the paper, if any
p2 = rest[:60000 + e4.start()] if e4 else rest[:140000]

names = {
    "Carnot": r"Carnot", "Clapeyron": r"Clapeyron", "Thomson": r"Thomson", "Joule": r"Joule", "Rankine": r"Rankine",
    "Holtzmann": r"Holtzmann|Holzmann", "Regnault": r"Regnault", "Pambour": r"Pambour|Pam\s*bour", "Zeuner": r"Zeuner",
    "Hirn": r"\bHirn\b", "Watt": r"Watt", "Woolf": r"Woolf", "Wicksteed": r"Wicksteed", "Poncelet": r"Poncelet", "Combes": r"Combes",
    "Navier": r"Navier", "Helmholtz": r"Helmholtz", "Moritz": r"Moritz", "Mariotte": r"Mariotte", "Gay-Lussac": r"Gay-?\s*Lussac",
    "Du Tremblay": r"Tremblay", "Mayer": r"\bMayer\b", "Poisson": r"Poisson", "Cornwall": r"Cornwall|Cornwal", "Napier": r"Napier",
}
for nm, rx in names.items():
    c1 = len(re.findall(rx, p1)); c2 = len(re.findall(rx, p2))
    print("%-12s Part 1 (OCR) %3d   Part 2 (OCR) %3d" % (nm, c1, c2))
print("OCR text lengths: Part 1 %d characters, Part 2 %d characters (Part 2 cut by the next article head or a 140000 cap)" % (len(p1), len(p2)))
for w in ("Wirkungsgrad", "Nutzeffect", "Nutzeffekt", "Entropie", "Aequivalenzwerth", "Aequivalenz", "unvollständige", "unvollkommen", "Unvollkommenheit", "schädlich"):
    print("word %-18s Part 1 %3d  Part 2 %3d" % (w, len(re.findall(w, p1, re.I)), len(re.findall(w, p2, re.I))))
print("PASS")
