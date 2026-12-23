"""Search the OCR of the memoir (histoiredelacad80hist _djvu.txt, lines 21860 to 25200) for names and words.
The page of a hit = the last running head (a line with ACADEMIE or SCIENCES and a number 355 to 408) before the hit.
Long s variants: the OCR writes f for the long s; patterns below allow both."""
import re, sys
TXT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch07/histoiredelacad80hist.txt")
lines = open(TXT, encoding="utf-8", errors="replace").read().split("\n")
A, B = 21860, 25200
head_re = re.compile(r"(ACAD|SCIENCES|Sciences|S\s*C\s*I\s*E\s*N)")
num_re = re.compile(r"\b(3[5-9]\d|40\d)\b")
page_at = {}
cur = None
for i in range(A, min(B, len(lines))):
    ln = lines[i]
    if head_re.search(ln) and num_re.search(ln):
        cur = int(num_re.search(ln).group(1))
    page_at[i] = cur
pats = {
    "Black": r"Bl[a]ck|Blak",
    "Irvine": r"Irvin|Irwin|Ervin",
    "Magellan": r"Magel|Magall",
    "Crawford": r"Cra[wf]ord|Craford|Crawfurd",
    "Kirwan": r"Kirw|Kirv",
    "Wilcke": r"Vilk|Wilk|Wilc|Vilck",
    "Cavendish": r"Cavend",
    "De Luc": r"de Luc|De Luc",
    "Lagrange": r"Lagrang",
    "Newton": r"Newton",
    "Euler": r"Euler",
    "Boerhaave": r"Boerh|Boerr",
    "Mairan": r"Mairan",
    "Priestley": r"Priestl|Prieftl",
    "Scheele": r"Scheel",
    "Bergman": r"Bergm",
    "Crell": r"Crell",
    "Macquer": r"Macquer",
    "Meusnier": r"Meusnier",
    "Fahrenheit": r"Fahren",
    "Reaumur": r"R[ée]aumur",
    "Amontons": r"Amonton",
    "Franklin": r"Frankl",
    "Stockholm": r"Stockol|Stockhol",
    "chaleur latente": r"latente?",
    "calorique": r"calorique",
    "calorimetre": r"calorim",
    "matiere du feu": r"mati[èe]re du feu|feu [ée]l[ée]mentaire|fluide igne|fluide ign",
    "feu fixe": r"feu fixe",
    "force vive": r"forces? vives?",
    "neige": r"neige",
    "chaleur specifique": r"chaleurs? [sf]p[ée]cifiques?|chaleurs? [sf]phécifiques?",
    "capacite de chaleur": r"capacit[ée]s? de chaleur",
    "chaleur libre": r"chaleur libre",
    "chaleur combinee": r"chaleur combin",
    "chaleur absolue": r"chaleur abfolue|chaleur absolue",
    "Depuis la lecture / depuis": r"[Dd]epuis la le[cé]ture|nous avons vu depuis|[Dd]epuis la lecture",
    "footnote (a)": r"^\s*\(a\)",
    "footnote (b)": r"^\s*\(b\)",
    "footnote (c)": r"^\s*\(c\)",
    "M. (name-like)": r"\bM\. (?:de |le |l')?[A-Z][a-zé]+",
}
only = sys.argv[1:]  # optional list of keys
for key, pat in pats.items():
    if only and key not in only:
        continue
    rx = re.compile(pat.replace("[a]", "a"), re.I if key not in ("M. (name-like)", "De Luc") else 0)
    hits = []
    for i in range(A, min(B, len(lines))):
        if rx.search(lines[i]):
            hits.append((i + 1, page_at.get(i), lines[i].strip()[:110]))
    print(f"### {key}: {len(hits)} hit(s)")
    for h in hits[:40]:
        print("  line", h[0], "page~", h[1], "|", h[2])
print("PASS")
