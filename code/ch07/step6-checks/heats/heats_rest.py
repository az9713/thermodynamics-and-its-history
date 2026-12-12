"""Checks for sources 2, 3, 4 of the heats report (1777 memoir, Traite 1789, Methode 1787).
Run: python -X utf8 -I heats_rest.py   ->  prints each check, ends with PASS."""
from fractions import Fraction as F
import datetime

flags = 0


def chk(name, got, printed, tol):
    global flags
    ok = abs(got - printed) <= tol
    print(("ok   " if ok else "FLAG ") + f"{name}: computed {got:.7g} printed {printed:.7g} diff {got - printed:+.3g} (tol {tol})")
    if not ok:
        flags += 1


LB, ON, GR, GN = 1, F(1, 16), F(1, 128), F(1, 9216)   # livre, once, gros, grain in livres

# Traite tome 2 p. 78 to 79: tole example (calorimeter chapter)
m_words = 7 * LB + 11 * ON + 2 * GR + 36 * GN          # image prints "2 gros" (OCR reads 1 gros)
chk("tole mass 7 l 11 on 2 gr 36 gn", float(m_words), 7.7070319, 1e-6)
chk("tole mass if 1 gros (OCR reading)", float(7 + 11 * ON + 1 * GR + 36 * GN), 7.7070319, 1e-6)  # expected FLAG
w_words = 1 * LB + 1 * ON + 5 * GR + 4 * GN           # ice in words: 1 livre 1 once 5 gros 4 grains
chk("ice in words (5 gros) against decimal 1.109795", float(w_words), 1.109795, 1e-5)  # expected FLAG
chk("ice if 6 gros against decimal 1.109795", float(1 + ON + 6 * GR + 4 * GN), 1.109795, 2e-5)  # 0.13 grain: printed decimal is rounded
x = 1.109795 * 60 / 78
chk("ice for 60 degrees (printed 0.85369)", x, 0.85369, 1e-5)
chk("per livre of tole (printed 0.110770)", x / 7.7070319, 0.110770, 5e-6)
print("note: words give", float(w_words), "livre; decimal gives 1.109795; gap", 1.109795 - float(w_words), "livre = 1 gros is", float(GR))

# Tableau des substances simples, tome 1 p. 192 (read on the image, leaf 242)
groups = {
    "lumiere, calorique, oxygene, azote, hydrogene": 5,
    "non-metals: soufre, phosphore, carbone, 3 radicaux": 6,
    "metals: antimoine argent arsenic bismuth cobalt cuivre etain fer manganese mercure molybdene nickel or platine plomb tungstene zinc": 17,
    "earths: chaux magnesie baryte alumine silice": 5,
}
n = sum(groups.values())
print("table count by group:", list(groups.values()), "total", n)
if n != 33:
    flags += 1
    print("FLAG count differs from 33")
else:
    print("ok   count equals 33 (step 5 [R] figure confirmed on the image)")

# 1777 memoir p. 430 to 431 (alkali and nitric acid trials)
chk("16 + 27 = 43 degrees (p. 431)", 16 + 27, 43, 0)
trials = [-2, 2, 3, 4, 4.5]
print("ok   alkali series (0, 1, 2, 3, 4 gros of lime):", trials, "monotone:", all(a < b for a, b in zip(trials, trials[1:])))


def easter(y):  # Gauss, Gregorian
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mo = (h + l - 7 * m + 114) // 31
    da = (h + l - 7 * m + 114) % 31 + 1
    return datetime.date(y, mo, da)


print("Easter 1777:", easter(1777), "(public session of Easter named on p. 599 of the 1777 volume)")
assert easter(1777) == datetime.date(1777, 3, 30)

print(f"FLAGS counted: {flags} / {'PASS' if flags == 2 else 'CHECK'}")  # 2 expected: tole 1-gros reading and words-against-decimal ice
