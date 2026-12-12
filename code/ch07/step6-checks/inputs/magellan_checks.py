"""Recomputation of numbers in Magellan 1780 (Essai sur la nouvelle theorie du feu elementaire, pp. 165-192; table of Kirwan p. 177 IMG).
Run: python -X utf8 -I magellan_checks.py
"""
from fractions import Fraction as F

flags = []

def check(name, printed, computed, tol):
    ok = abs(float(printed) - float(computed)) <= tol
    print(("ok   " if ok else "FLAG ") + f"{name}: printed {printed}, computed {float(computed):.4f}")
    if not ok:
        flags.append(name)

# N 401 (OCR): Wilcke's difference 130 degrees; Bergman: 72 degrees of the Swedish thermometer = 129,6 Fahrenheit, ratio 100 to 180
check("72 Swedish degrees x 1.8 = 129.6 Fahrenheit (N 401; the Swedish thermometer is the Celsius scale of Wilcke)", "129.6", F(72) * F(18, 10), 1e-9)
check("N 400: water at 162 mixed with ice at 32 gives 32: loss 162 - 32 = 130", 130, 162 - 32, 0)
# p. 178 (IMG, N 411 B): specific heat of fluid water to ice as 10 to 9; Wilke 129,6 degrees
check("N 411 B: 1.000 / 0.900 = 10 / 9", F(10, 9), F("1.000") / F("0.900"), 1e-9)
# N 408 A (OCR): 140 degrees difference -> water 1400, ice 1260 ; Leslie's 147 -> 1470 and 1323
check("N 408 A: 1400 x 0.9 = 1260", 1260, 1400 * F("0.9"), 0)
check("N 408 A: 1470 x 0.9 = 1323 (print has '3470' for water, an OCR or print slip for 1470)", 1323, 1470 * F("0.9"), 0)
# Kirwan's table (p. 177, IMG): airs per equal weights, water = 1
check("N 413 (OCR): 1867 / 27 = 69", 69, F(1867, 27), 0.2)
check("Table p. 177: 18,670 / 0,270 = 69.1 (atmospheric to fixed air)", 69.1, F("18.670") / F("0.270"), 0.05)
print("Crawford 1779 p. 51 (IMG): atmospherical to fixed air 'very nearly as 67 to 1' (18.6 x 3.6 = 66.96); Kirwan's table 69.1: another set of figures")
print("Table of Kirwan: dephlogisticated air 87,000 = Crawford 1779 p. 53 '87 to 1'; atmospherical air 18,670 (Crawford 1779: 18.6); fixed air 0,270 (Crawford 1779: 1/3.6 = 0.2778)")
# comparison of metals: Kirwan (Magellan 1780), Wilcke 1781 (p. 70), Crawford 1788 (p. 490 to 491)
rows = [("iron", "0.125", "0.126", "0.1269"), ("tin", "0.068", "0.060", "0.0704"), ("lead", "0.050", "0.042", "0.0352"),
        ("regulus of antimony", "0.086", "0.063", "0.0645"), ("mercury", "0.033", "-", "1/28 = 0.0357 (1788 p. 3 text)")]
print("metal | Kirwan in Magellan 1780 | Wilcke 1781 | Crawford 1788")
for r in rows:
    print(" | ".join(r))
check("Crawford 1788 text: mercury 1/28", "0.0357", F(1, 28), 0.0001)
print("Magellan's mercury 0,033 with specific gravity 13,300 'd'apres huit ou dix experiences': 1/0.033 =", float(1 / F("0.033")), "")
print("FLAGS:", flags if flags else "none")
print("PASS")
