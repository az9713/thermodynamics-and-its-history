"""Name search in the text layer of b21687158 (the translation of 1910): count per name, pages (printed English page and head).
Normalises spaces and joins line-end hyphens. Prints the table and writes names_tr.json."""
import fitz, re, json
PDF = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/sunto/b21687158/b21687158.pdf")
d = fitz.open(PDF)
pages = {}
for i in range(8, 63):
    t = d[i].get_text()
    t = re.sub(r"-\s*\n\s*", "", t)
    t = re.sub(r"\s+", " ", t)
    pages[i] = t
heads = {}
for i, t in pages.items():
    m = re.search(r"[\[Pp][Pp]?\.\s*\d{3}[-\d]*\s*\]?", t[:80])
    heads[i] = m.group(0).strip() if m else ""
NAMES = {
 "Avogadro": r"Avogadro", "Ampère": r"Amp[eè]re", "Dumas": r"Dumas", "Gerhardt": r"Gerhardt", "Berzelius": r"Berzelius",
 "Gaudin": r"Gaudin", "Clausius": r"Clausius", "Wurtz": r"Wurtz", "Laurent": r"Laurent", "Williamson": r"Williamson",
 "Hofmann": r"Hofmann", "Berthelot": r"Berthelot", "Frankland": r"Frankland", "Regnault": r"Regnault", "Woestyn": r"Woestyn",
 "Garnier": r"Garnier|Gamier", "Bineau": r"Bineau", "Gay-Lussac": r"Gay-?\s?Lussac", "Dalton": r"Dalton", "Wollaston": r"Wollaston",
 "Richter": r"Richter", "Proust": r"Proust", "Lavoisier": r"Lavoisier", "Mitscherlich": r"Mitscherlich", "Dulong": r"Dulong",
 "Petit": r"\bPetit\b", "Neumann": r"Neumann", "Kopp": r"\bKopp\b", "Deville": r"Deville", "Kekulé": r"Kekul", "Couper": r"Couper",
 "Liebig": r"Liebig", "Wöhler": r"W[öo]hler", "Piria": r"Piria", "Pavesi": r"Pavesi", "Karlsruhe": r"Karlsruhe|Carlsruhe",
 "De Luca": r"De\s?Luca", "Matteucci": r"Matteucci",
 "revive/forgotten/ignored/neglect": r"reviv|forgot|ignor|neglect|unrecognis",
 "abnormal/anomal/dissociat/decompos": r"abnormal|anomal|dissociat|decompos",
 "Dulong-Petit law words": r"specific heat",
}
out = {}
for n, rx in NAMES.items():
    hits = []
    for i, t in pages.items():
        c = len(re.findall(rx, t))
        if c:
            hits.append((i - 7, heads[i], c))
    tot = sum(c for _, _, c in hits)
    out[n] = {"total": tot, "pages": hits}
    print(f"{n:38s} {tot:3d}  " + "; ".join(f"p.{p} {h} x{c}" for p, h, c in hits))
json.dump(out, open((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/sunto/names_tr.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("PASS")
