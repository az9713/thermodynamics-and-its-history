"""Word census of the essay, pp. 58-76, on the text layer of the Notre Dame PDF (OCR). Counts are a locator only;
each rare word was then looked for on the page images (see the report)."""
import fitz, re, unicodedata
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/avogadro/")
d = fitz.open(OUT + "avogadro1811.pdf")
def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.replace("\u017f", "s")
words = {
 "molecule (all)": r"mol[eé]cule",
 "molecule integrante": r"mol[eé]cules?\s+int[eé]grante",
 "molecule elementaire": r"mol[eé]cules?\s+[eé]l[eé]mentaire",
 "molecule constituante": r"mol[eé]cules?\s+constituante",
 "molecule composee": r"mol[eé]cules?\s+compos[eé]e",
 "demi-molecule": r"demi-?\s*mol[eé]cule",
 "quart(s) de molecule": r"quarts?\s+de\s+mol[eé]cule",
 "particule": r"particule",
 "atome": r"atom",
 "partage": r"partage",
 "hypothese": r"hypoth[eè]se",
 "supposition": r"supposition",
 "loi": r"\bloi\b|\blois\b",
 "densite": r"densit[eé]",
 "masse": r"\bmasses?\b",
 "volume": r"volumes?\b",
 "calorique": r"calorique",
 "Dalton": r"Dalton",
 "Gay-Lussac": r"Gay-?\s*Lussac",
 "Davy": r"\bDavy",
 "Thenard": r"Th[eé]nard",
 "Berthollet": r"Berthol+et",
 "Berzelius": r"Berzelius",
 "Biot": r"\bBiot",
 "Arago": r"Arago",
 "Kirwan": r"Kirwan",
 "Rose": r"\bRose\b",
 "Fourcroy": r"Fourcroy",
 "Proust": r"Proust",
 "Hassenfratz": r"Hassenfratz",
 "Thomson": r"Thomson",
 "Laplace": r"Laplace",
 "Hauy": r"Ha[uü]y",
 "Richter": r"Richter",
 "Ampere": r"Amp[eè]re",
 "Lavoisier": r"Lavoisier",
 "Wollaston": r"Wollaston",
 "Humboldt": r"Humboldt",
 "Vauquelin": r"Vauquelin",
 "Arcueil": r"Arcueil",
 "Journal de Physique": r"Journal\s+de\s+Phy",
}
tot = {k: 0 for k in words}
perpage = {k: {} for k in words}
for i, p in enumerate(d):
    pg = 57 + i + 1
    t = norm(p.get_text())
    t = re.sub(r"-\n\s*", "", t)   # join hyphenated line breaks
    t = re.sub(r"\s+", " ", t)
    for k, rx in words.items():
        n = len(re.findall(norm(rx) if k not in ("Dalton",) else rx.lower(), t, flags=re.I))
        if n:
            perpage[k][pg] = n
            tot[k] += n
for k in words:
    print("%-24s total %3d  %s" % (k, tot[k], dict(perpage[k])))
print("PASS")
