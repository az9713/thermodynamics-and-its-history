# code/ch02/ep22_numbers.py -- every number printed in ch02/ep22.md (episode 2.2,
# London 1679 to 1687: the Digester and its valve). The values fixed by
# CH02-FRAME.md (units.py §2) are asserted against the frame. Exact fractions.
# Run from ROOT:  python -X utf8 code/ch02/ep22_numbers.py
from fractions import Fraction as F
from datetime import date, timedelta
from itertools import combinations

def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol

print("== 1. Dates and money ==")
OS = timedelta(days=10)                       # 17th century: Julian + 10 = Gregorian
assert date(1679, 5, 25) + OS == date(1679, 6, 4)
print("25 May 1679 OS =", date(1679, 5, 25) + OS, "NS (the editors' heading '4 juin 1679')")
assert (date(1679, 5, 25) - date(1679, 5, 22)).days == 3
print("22 May 1679 (meeting) to 25 May 1679 (letter):", 3, "days")
# 'plus de trois annees' before 25 May 1679 -> before 25 May 1676
print("three years before 25 May 1679: 25 May 1676")
# Huygens's letter carried by Papin: Paris 11 Jul 1675 NS = 1 Jul 1675 OS
span = (date(1679, 5, 25) - (date(1675, 7, 11) - OS)).days
print("from 11 Jul 1675 NS (= 1 Jul 1675 OS) to 25 May 1679 OS:", span, "days")
assert span == 1424
# Oldenburg 22 Jul 1675 OS: Papin has delivered the letter
span2 = (date(1679, 5, 25) - date(1675, 7, 22)).days
assert span2 == 1403
print("from 22 Jul 1675 OS to 25 May 1679 OS:", span2, "days =", round(span2 / 365.25, 2), "years")
# Birch IV p. 553: 22 l. 10 s. = three quarters' salary
s_pd = 20                                     # shillings a pound (assumption)
total_s = 22 * s_pd + 10
assert total_s == 450 and F(total_s, 3) == 150 and 150 * 4 == 600 and F(600, s_pd) == 30
print("22 l. 10 s. = 450 s; /3 = 150 s = 7 l. 10 s. a quarter; x 4 = 600 s = 30 l. a year")
# 2 Apr 1684 to 23 Nov 1687
dd = (date(1687, 11, 23) - date(1684, 4, 2)).days
assert dd == 1330
print("2 Apr 1684 to 23 Nov 1687:", dd, "days =", round(dd / 365.25, 2), "years")

print("\n== 2. (2.20), (2.21) the valve ==")
a_ratio = F(2, 5) ** 2
assert a_ratio == F(4, 25) and 1 / a_ratio == F(25, 4)
air_on_P = 12 * a_ratio
assert air_on_P == F(48, 25)
print("(2/5)^2 =", a_ratio, "; 25/4 =", float(1 / a_ratio), "; 12 x 4/25 =", air_on_P, "=", float(air_on_P), "lb")

print("\n== 3. (2.22) the balance of moments ==")
assert F(12, 2) == 6 and F(4, 2) == 2 and 6 + 2 == 8          # Papin's count
w_alone = 12 / air_on_P
rod = 4 / air_on_P
excess = 16 / air_on_P
assert w_alone == F(25, 4) and rod == F(25, 12) and excess == F(25, 3)
assert 1 + excess == F(28, 3)
print("weight:", w_alone, "; rod:", rod, "; excess:", excess, "= 8 1/3 airs; inside:", 1 + excess, "= 9 1/3 airs")
assert F(4, 6) == F(2, 3)
f = 2 / air_on_P
assert f == F(25, 24) and close(f, 1.0417, 5e-5) and 8 * f == F(25, 3)
print("2/1.92 =", f, "=", round(float(f), 4), "; 8 x 2/1.92 =", 8 * f)
print("uniform rod of 12 in with moment 4 lb.in about L: weight", F(4, 6), "lb")
# Papin's count is exact if the air on P is exactly 2 lb, i.e. 12.5 lb on a round inch
assert 2 / a_ratio == F(25, 2)
print("2 lb on P <=> 12 1/2 lb on a round inch:", 2 / a_ratio)

print("\n== 4. (2.27) Boyle's 12 lb against a column of 30 inches of mercury (assumption: modern data) ==")
INCH_M, LB_KG, RHO_HG = F("0.0254"), F("0.45359237"), F("13595.1")
psi30 = 30 * INCH_M * RHO_HG * INCH_M ** 2 / LB_KG
round_in = float(psi30) * 3.141592653589793 / 4                 # float: pi
assert close(psi30, 14.735, 0.002) and close(round_in, 11.573, 0.002)
print("30 in Hg: %.3f lb on a square inch, %.2f lb on a round inch" % (float(psi30), round_in))
h12 = 12 / round_in * 30
print("12 lb on a round inch <=> %.1f in of mercury" % h12)
assert close(h12, 31.1, 0.05)

print("\n== 5. (2.23), (2.25) coals and water ==")
assert 7 * F(5, 7) == 5
assert 8 - F(1, 8) * 8 == 7
assert 7 - F(1, 2) == F(13, 2)                 # Exp. I: 7 oz, 1/2 oz left: 6 1/2 consumed
assert 3 + 4 + 5 == 12                         # Exp. V: 'the fire of twelve ounces of coals'
assert F(20) * F(3, 10) == 6                   # Exp. VIII: 20 s, 'as 10 to 3'
print("7 x 5/7 = 5; 8 - 1/8 x 8 = 7; 7 - 1/2 = 6 1/2; 3 + 4 + 5 = 12; 20 x 3/10 = 6")

print("\n== 6. (2.24), (2.26) drop time and pressure, Chap. 2 ==")
# (label, drop time in s, pressure in airs as printed); rows with both numbers only
rows = [
    ("I", 3, 9), ("III", 4, 9), ("IV", 3, 9), ("V Jun 12", 90, 3), ("V Jun 13", 40, 5),
    ("VI", 4, 9), ("VII", F(23, 2), 8), ("XI", 4, 6), ("XII", 5, 10), ("XII 2nd", 3, 5),
    ("XIII", 10, 7), ("XV", 6, 7), ("XVI", 5, 10), ("XVII", 4, 10),
]
assert len(rows) == 14
# bound (d): +-1/2 s and +-1/2 air on each reading; a pair contradicts 'shorter time,
# higher pressure' if t_i < t_j beyond the bound (difference > 1) and p_i < p_j beyond it (> 1)
bad = []
for (ni, ti, pi_), (nj, tj, pj) in combinations(rows, 2):
    for (a, ta, pa), (b, tb, pb) in (((ni, ti, pi_), (nj, tj, pj)), ((nj, tj, pj), (ni, ti, pi_))):
        if tb - ta > 1 and pb - pa > 1:
            bad.append((a, b))
print("pairs in which the shorter time has the lower pressure, beyond the bounds:", len(bad))
print(sorted(bad))
assert len(bad) == 6
# same drop time, different pressure
same3 = sorted(p for n, t, p in rows if t == 3)
same4 = sorted(p for n, t, p in rows if t == 4)
assert same3 == [5, 9, 9] and same4 == [6, 9, 9, 10]
one = [b for b in bad if "XII 2nd" not in b]
assert one == [("XI", "VII")] and 13 * 12 // 2 == 78
print("first engine only: 1 of 78 pairs reversed:", one)
print("t = 3 s:", same3, "; t = 4 s:", same4)
n_pairs = 14 * 13 // 2
assert n_pairs == 91
print("pairs in all:", n_pairs)

print("\n== 7. Papin's pendulum 'about three foot long' (p. 4): one swing (assumption: modern g, simple pendulum, small arcs) ==")
from math import pi, sqrt                      # float: pi, sqrt
L = 36 * 0.0254
swing = pi * sqrt(L / 9.80665)
assert close(swing, 0.960, 0.001)
L_sec = 9.80665 / pi ** 2 / 0.0254
assert close(L_sec, 39.11, 0.01)
short = 1 - swing
assert close(short * 100, 4.1, 0.05)
print("about a second is %.1f %% longer than the swing" % (short / swing * 100))
print("one swing of a 36-inch pendulum: %.3f s; a pendulum of one-second swings: %.2f in" % (swing, L_sec))
print("\nPASS")
