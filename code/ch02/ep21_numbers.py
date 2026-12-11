# code/ch02/ep21_numbers.py -- every number printed in ch02/ep21.md (episode 2.1,
# Paris 1673 to 1675). Recomputed here; the values fixed by CH02-FRAME.md
# (from units.py §0, §1) are asserted against the frame. Exact fractions where
# the sources print fractions; float only for pi (marked).
# Run from ROOT:  python -X utf8 code/ch02/ep21_numbers.py
from fractions import Fraction as F
from math import pi
from datetime import date, timedelta

def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol

print("== 1. (2.1) the air that stays (Huygens, 10 Feb. 1673) ==")
r = F(1, 6)
assert 1 - r == F(5, 6)
print("1 - 1/6 =", 1 - r)

print("\n== 2. (2.4) Huygens's load from his own data ==")
H_pied = F(55, 2) / 12            # 27 1/2 pouces -> pied (12 pouces a pied: Amontons p. 125)
assert H_pied == F(55, 24)
w72 = 72                           # livres per cubic pied of water (OC XXII, April 1673)
L14 = pi / 4 * float(H_pied) * w72 * 14          # float: pi
L136 = pi / 4 * float(H_pied) * w72 * 13.5955
assert close(L14, 1814.3, 0.05) and close(L136, 1761.9, 0.05)
print("sigma = 14:", round(L14, 1), "livres; sigma = 13.596:", round(L136, 1), "livres")
# exact part: sigma*w*H = 14*72*55/24 = 2310 livres per square pied
assert 14 * w72 * H_pied == 2310
print("14 x 72 x 55/24 =", 14 * w72 * H_pied, "livres on a square pied; x pi/4 =", round(L14, 1))
print("Huygens 1800 against 1814.3: difference", round(L14 - 1800, 1), "livres =", round((L14 - 1800) / L14 * 100, 2), "%")

print("\n== 3. (2.5) modern conversion (assumption) ==")
PIED_M = F(144) / F("443.296")
assert PIED_M == F(4500, 13853)
LIVRE_KG, RHO_HG, RHO_W = F("0.489506"), F("13595.1"), F("999.972")
def load(pouces):
    h = F(pouces) / 12 * PIED_M
    return pi / 4 * float(PIED_M ** 2 * h * RHO_HG / LIVRE_KG)
L275, L28 = load(F(55, 2)), load(28)
assert close(L275, 1713.45, 0.01) and close(L28, 1744.60, 0.01)
w_mod = RHO_W * PIED_M ** 3 / LIVRE_KG
assert close(w_mod, 70.02, 0.01)
print("27 1/2 pouces ->", round(L275, 1), "; 28 pouces ->", round(L28, 1), "livres; water", round(float(w_mod), 2), "livres per cubic pied")
print("mercury/water modern =", round(float(RHO_HG / RHO_W), 4))

print("\n== 4. (2.6) Papin 2000 against Huygens 1800 ==")
assert F(2000, 1800) == F(10, 9)
print("2000/1800 =", F(2000, 1800))

print("\n== 5. (2.7) the force at the start with 1/6 left; (2.8) half the air left ==")
assert F(5, 6) * 1800 == 1500
print("5/6 x 1800 =", F(5, 6) * 1800, "; 5/6 x 1814.3 =", round(5 / 6 * L14, 1))
assert close(5 / 6 * L14, 1511.9, 0.05)
assert F(1, 2) * 1800 == 900
print("1693 trial, half the air left: 1/2 x 1800 =", F(1, 2) * 1800)

print("\n== 6. (2.9) Huygens's design figure for one livre of powder ==")
assert 3000 * 30 == 90000
print("3000 livres x 30 pieds =", 3000 * 30, "livre-pied")

print("\n== 7. (2.10) a cylinder of 3 pieds: load 9 times the 1-pied load ==")
assert F(3) ** 2 == 9
print("9 x 1800 =", 9 * 1800, "; 9 x 1814.3 =", round(9 * L14, 1))
assert close(9 * L14, 16328.4, 0.05)

print("\n== 8. Dates ==")
# Huygens to Oldenburg, Paris 11 Jul 1675 (NS): 'Il y a deux ans' -> about 11 Jul 1673
d_letter = date(1675, 7, 11)
two_years = date(1673, 7, 11)
# Huygens MS 10 Feb 1673: 'Il y a environ 3 mois' -> about 10 Nov 1672
ms = date(1673, 2, 10)
three_months = date(1672, 11, 10)
print("two years before 11 Jul 1675:", two_years, "; three months before 10 Feb 1673:", three_months)
gap = (two_years - ms).days
print("from the manuscript of 10 Feb 1673 to 11 Jul 1673:", gap, "days")
assert gap == 151
# Old Style -> New Style in the 17th century: +10 days
OS = timedelta(days=10)
assert date(1675, 7, 22) + OS == date(1675, 8, 1)
assert date(1675, 9, 13) + OS == date(1675, 9, 23)
print("22 Jul 1675 OS =", date(1675, 7, 22) + OS, "NS; 13 Sep 1675 OS =", date(1675, 9, 13) + OS, "NS")
dd = (date(1675, 8, 1) - d_letter).days
assert dd == 21
print("from 11 Jul 1675 (Paris, NS) to 22 Jul 1675 OS (London) =", dd, "days")
# 1695 p. 116: 60 times the air (under Huygens); chapter 1 (1.140): 64 times (London, 1679)
assert (1688 - 1675, 1688 - 1673) == (13, 15)
print("Papin 1688 looks back on 1673 to 1675:", 1688 - 1675, "to", 1688 - 1673, "years")
print("60 against 64 (chapter 1, (1.140)): ratio", F(64, 60))
print("\nPASS")
