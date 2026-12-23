"""ocr_search.py: search the OCR of Part I (printed pp. 19 to 32) of londonedinburghp19maga for words; print the counts and the printed page of each hit.
The OCR file has no page marks; the page is found from the running heads (the OCR misreads some numbers, so pages are numbered in order from 19)."""
import re
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/law1860/londonedinburghp19maga/djvu.txt")
t = open(S, encoding="utf-8", errors="replace").read()
start = t.find("On the Motions and Collisions of Perfectly Elastic Spheres. 19")
head = re.compile(r"\n\n\n[^\n]{0,12}(?:Prof\. Maxwell on the Motions|of Perfectly Elastic Spheres)[^\n]*\n")
seg = t[start:start + 90000]
end = seg.find("[To be continued")
assert end > 0
seg = seg[:end]  # Part I ends at "[To be continued."; the next article follows
print("last page key 31 holds printed pp. 31 and 32 (the OCR head of p. 32 was not found)")
ms = [m for m in head.finditer(seg)]
cuts = [0] + [m.start() for m in ms]
pages = {}
for k, c in enumerate(cuts):
    e = cuts[k + 1] if k + 1 < len(cuts) else len(seg)
    pages[19 + k] = seg[c:e]
# keep 19..32 only
pages = {p: x for p, x in pages.items() if p <= 32}
print("pages found:", sorted(pages), "chars:", {p: len(x) for p, x in pages.items()})
words = ["precarious", "assumption", "assume", "suppose", "Clausius", "Bernouilli", "Bernoulli", "Herapath", "Joule", "Kr", "Boyle", "Mariotte", "Avogadro", "Ampere", "Gay-Lussac", "Poisson", "Laplace", "Gauss", "Regnault", "Stokes", "Graham", "Thomson", "Dulong", "Petit", "least squares", "independent", "mean path", "mean free", "mean distance", "mean length", "molecule", "vis viva", "viscosity", "friction", "specific heat", "Aberdeen", "British Association", "demon", "equipartition", "kinetic", "Maxwell", "Brande", "diffusion", "transpiration"]
for w in words:
    hits = [(p, len(re.findall(re.escape(w), x, flags=re.I))) for p, x in sorted(pages.items())]
    hits = [h for h in hits if h[1]]
    print(f"{w!r}: total {sum(n for _, n in hits)}; printed pages {hits}")
print("PASS")
