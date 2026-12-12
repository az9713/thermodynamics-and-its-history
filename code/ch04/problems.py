"""Recomputes every number of the Solutions of ch04/chapter04.md (adapted from code/ch03/problems.py).
Run from ROOT: python -X utf8 code/ch04/problems.py
Each section computes with exact fractions or SymPy and asserts the rounded value that the text prints.
The code does not read the text. Prints PASS at the end (the first failed assert stops it).
"""
from fractions import Fraction as F
import math
import datetime
import sympy as sp

r2 = lambda x, n=2: round(float(x), n)


# ---------- Problem 4.1: Roebuck's engine, the steam of a stroke ((4.1) to (4.8))
d, stroke, Vst = F(32, 12), F(26, 5), F(1258, 10)               # feet; feet; cubic feet (125 4/5)
Vcyl = math.pi * float(d / 2) ** 2 * float(stroke)
ns = float(Vst) / Vcyl
assert r2(Vcyl) == 29.04 and r2(ns, 3) == 4.332 and r2(1 - 1 / ns, 3) == 0.769
for R, m in ((1800, 4.368), (1601.6, 4.909)):
    assert r2(62.5 * float(Vst) / R, 3) == m
# the case of the problem: a cylinder of 24 inches, a stroke of 4 feet, 80 cubic feet of steam, R = 1800
V2 = math.pi * 1.0 ** 2 * 4
assert r2(V2) == 12.57 and r2(80 / V2, 3) == 6.366 and r2(1 - V2 / 80, 3) == 0.843
assert r2(62.5 * 80 / 1800, 3) == 2.778 and r2(62.5 * 80 / 1601.6, 3) == 3.122

# ---------- Problem 4.2: surface to volume ((4.13))
d_, l_ = sp.symbols("d l", positive=True)
SV = (sp.pi * d_ * l_ + 2 * sp.pi * d_ ** 2 / 4) / (sp.pi * d_ ** 2 * l_ / 4)
assert sp.simplify(SV - (4 / d_ + 2 / l_)) == 0
assert sp.simplify(SV.subs(l_, d_) - 6 / d_) == 0
sv = lambda dd, ll: 4 / dd + 2 / ll
assert r2(sv(32, 62.4), 4) == 0.1571 and r2(sv(2, 6), 4) == 2.3333
assert r2(sv(6, 12), 4) == 0.8333 and r2(sv(6, 12) / sv(32, 62.4), 2) == 5.31
assert r2(sv(2, 6) / sv(32, 62.4), 2) == 14.86 and r2(sv(10, 10), 2) == 0.60

# ---------- Problem 4.3: cut-off ((4.120) to (4.137))
c = sp.symbols("c", positive=True)
f = c * (1 + sp.log(1 / c))
g = f / c
for cc, fv, gv in ((F(1, 4), 0.5966, 2.386), (F(1, 3), 0.6995, 2.099), (F(1, 2), 0.8466, 1.693)):
    assert r2(f.subs(c, cc), 4) == fv and r2(g.subs(c, cc), 3) == gv
p0, pb = 21, 3
w = p0 * g - pb / c
cstar = sp.solve(sp.diff(w, c), c)
assert cstar == [F(1, 7)] or [sp.nsimplify(x) for x in cstar] == [sp.Rational(1, 7)]
assert sp.simplify(w.subs(c, sp.Rational(1, 7)) - 21 * sp.log(7)) == 0
assert r2(21 * math.log(7), 2) == 40.86 and r2(w.subs(c, sp.Rational(1, 4)), 2) == 38.11
assert sp.diff(w, c, 2).subs(c, sp.Rational(1, 7)) < 0
assert r2(21 * math.log(7) / 18, 3) == 2.270 and r2(float(w.subs(c, sp.Rational(1, 4))) / 18, 3) == 2.117
assert r2(14 * math.log(14), 2) == 36.95 and r2(float((14 * g - 1 / c).subs(c, sp.Rational(1, 4))), 2) == 29.41  # the chapter's own case

# ---------- Problem 4.4: the sum of the ordinates ((4.127))
cc = sp.Rational(1, 3)
n = 12
phi = lambda t: 1 if t <= cc else cc / t
S = sum(phi(sp.Rational(i, n)) for i in range(1, n + 1))
S12 = S / n
assert S12 == sp.Rational(55991, 83160)
integral = float(f.subs(c, cc))
lower = integral - float(1 - cc) / n
assert r2(S12, 4) == 0.6733 and r2(integral, 4) == 0.6995 and r2(lower, 4) == 0.6440
assert lower <= float(S12) <= integral and r2(float(S12) / integral, 3) == 0.962 and r2(integral - float(S12), 4) == 0.0262

# ---------- Problem 4.5: duty ((4.94) to (4.106))
B = 84
cwt = 7.56 * B
assert r2(cwt, 2) == 635.04 and r2(cwt / 40, 2) == 15.88
D1 = 1_980_000 * B / (cwt / 40)
D2 = 60 * (33000 * 40) * B / cwt
assert abs(D1 - D2) < 1e-6 * D1 and r2(D1 / 1e6, 2) == 10.48
assert r2(1_980_000 * B / 30e6, 3) == 5.544
assert r2(1_980_000 * B / 15 / 1e6, 3) == 11.088

# ---------- Problem 4.6: the saving ((4.92))
s = lambda r: 1 - 1 / r
assert s(F(33, 19)) == F(14, 33) and r2(s(F(33, 19)), 3) == 0.424
assert s(F(7, 4)) == F(3, 7) and r2(s(F(7, 4)), 3) == 0.429
rr = F(33, 2) / F(227, 24)
assert rr == F(396, 227) and r2(rr, 3) == 1.744 and s(rr) == F(169, 396) and r2(s(rr), 3) == 0.427
assert F(2100, 3) == 700 and F(2100) - 700 == 1400 and F(2100) * F(2, 3) == 1400

# ---------- Problem 4.7: the horse ((4.200), (4.201))
W = lambda Fl, sp_, m: F(Fl) * F(sp_) * m / 60
assert W(150, F(5, 2), 5280) == 33000 and W(150, F(5, 2), 5000) == 31250 and W(150, F(5, 2), 5300) == 33125
assert W(150, F(5, 2), 5281) - W(150, F(5, 2), 5280) == F(25, 4)
assert F(32400 * 60) / (150 * F(5, 2)) == 5184
assert W(200, F(3, 2), 5280) == 26400 and F(26400, 33000) == F(4, 5)

# ---------- Problem 4.8: the ratio of volumes ((4.244))
vg, vf, rw = 26.7702, 0.0167148, 62.5
Rh, Rc = vg / vf, vg * rw
assert r2(Rh, 1) == 1601.6 and r2(Rc, 1) == 1673.1 and r2(Rc / Rh, 4) == 1.0447
assert r2(rw * vf, 4) == 1.0447 and r2(1800 / Rh, 3) == 1.124 and r2(1800 / Rc, 3) == 1.076

# ---------- Problem 4.9: weekdays and days between ((4.260))
def jdn(y, m, dd):
    a = math.trunc((m - 14) / 12)
    return ((1461 * (y + 4800 + a)) // 4 + (367 * (m - 2 - 12 * a)) // 12
            - (3 * ((y + 4900 + a) // 100)) // 4 + dd - 32075)

names = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
wd = lambda y, m, dd: names[(jdn(y, m, dd) + 1) % 7]
assert jdn(2000, 1, 1) == 2451545 and wd(2000, 1, 1) == "Saturday"
assert wd(1765, 4, 29) == "Monday" and wd(1765, 8, 23) == "Friday" and wd(1765, 10, 2) == "Wednesday"
assert jdn(1781, 11, 19) == 2371880 and jdn(1783, 2, 13) == 2372331 and jdn(1765, 4, 29) == 2365832
assert wd(1781, 11, 19) == "Monday" and wd(1783, 2, 13) == "Thursday"
for y, m, dd in ((1765, 4, 29), (1781, 11, 19), (1783, 2, 13), (1822, 2, 14)):
    assert wd(y, m, dd) == names[(datetime.date(y, m, dd).weekday() + 1) % 7]
assert jdn(1765, 8, 23) - jdn(1765, 4, 29) == 116 and jdn(1765, 10, 2) - jdn(1765, 8, 23) == 40
assert jdn(1783, 2, 13) - jdn(1781, 11, 19) == 451 and wd(1822, 2, 14) == "Thursday"

# ---------- Problem 4.10: the indicator ((4.323a), (4.325b))
assert sp.simplify(4 * 33000 / sp.pi - 42017) < 1 and r2(4 * 33000 / math.pi, 0) == 42017
H = lambda dd, strokes, ft: dd ** 2 * 7 * (2 * ft * strokes) / 42017
assert r2(H(31.5, 17.5, 7), 2) == 40.50 and r2(H(23.75, 21.5, 5), 2) == 20.20 and r2(H(17.5, 25, 4), 2) == 10.20
assert r2((H(23.75, 21.5, 5) / 20 - 1) * 100, 1) == 1.0
rr = sp.symbols("r", positive=True)
assert sp.solve(sp.Eq(1 / (1 - rr ** 2), sp.Rational(102, 100)), rr) == [sp.sqrt(sp.Rational(1, 51))]
assert r2(math.sqrt(1 - 1 / 1.02), 4) == 0.14 and r2(math.sqrt(1 - 1 / 1.01), 4) == 0.0995
assert r2(1 / math.sqrt(1 - 1 / 1.02), 2) == 7.14 and r2(1 / math.sqrt(1 - 1 / 1.01), 2) == 10.05

print("PASS")
