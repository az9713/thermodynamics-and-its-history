"""Page lists of the heat words in Carnot 1824 pp. 1-59 (OCR of IA bub_gb_QX9iIWF3yOMC; label OCR).
Page starts are the damaged page heads of the OCR, numbered in order; the four heads that the OCR lost
(p.2, p.10, p.25, p.51) are found by their damaged forms. The split is checked against known pages
(read on the images): p.6 Smeathon, p.22 'Quel est ici le sens', p.38 theorem, p.46 proposition,
p.47 table, p.59 Welter. A word count is an OCR count, not a finding. Last line PASS.
"""
import re
T = open((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch13/s6a/carnot_djvu.txt"), encoding="utf-8").read()
b = T[T.index("Pebsokne"):]
heads = [m.start() for m in re.finditer(r"(?m)^\s*\(\s*[^)\n]{1,6}\)\s*$", b)]
# pages that have a recognised head, in order, starting with p.3; the OCR lost heads of p.10 and p.25 and p.51
pnums = [3, 4, 5, 6, 7, 8, 9, 11] + list(range(12, 25)) + list(range(26, 51)) + list(range(52, 61))
heads = heads[:len(pnums)]
starts = dict(zip(pnums, heads))
starts[1] = 0
starts[2] = b.index("(O")
starts[10] = b.index("( \n\ntion")          # head of p.10 ('(' alone) before 'tion. Elle s'échauffe'
starts[25] = b.index("(«M")
starts[51] = b.index("(5i ;")
order = sorted(starts)
assert order == list(range(1, 61)), order
offs = [starts[p] for p in order]
assert offs == sorted(offs), "heads out of order"
pages = {p: b[starts[p]: (starts[p + 1] if p < 60 else len(b))] for p in order}
checks = {6: "Smeathon", 22: "Quel est ici le sens du mot", 38: "dépendante des agens", 46: "proposition", 47: "Table de la chaleur", 59: "Gay-Lussac et Welter", 37: "besoin de l'examen", 28: "hauteur de sa", 17: "foyer et le second réfrigérant"}
ok = True
for p, s in checks.items():
    hit = s in pages[p]
    print("page check", p, repr(s[:28]), "->", hit)
    ok &= hit
assert ok, "page split is off"
words = ["calorique", "chaleur", "puissance motrice", "chute", "équilibre", r"mouvement\s+per", "réservoir",
         "corps A", "corps B", "renvers", "inverse", "cycle", "cercle", "opération", "maximum", "principe", "théorème", r"\bloi\b|\blois\b",
         "hypothèse", "rendement", "effet utile", "réversible", "réfrigérant", "foyer", r"\bagens?\b", "démonstration", "proposition", "irréversible", "adiabat", "entropie", "isotherme"]
for w in words:
    ps = []
    for p in order:
        if p > 59:
            continue          # page 60 slice runs to the end of the file: not counted here
        n = len(re.findall(w, pages[p], flags=0 if w.startswith("corps ") else re.I))   # corps A / corps B: case-sensitive
        if n:
            ps.append(f"{p}" if n == 1 else f"{p}x{n}")
    print(f"{w!r}: {', '.join(ps) if ps else 'none'}")
print("PASS")
