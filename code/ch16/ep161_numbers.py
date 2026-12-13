"""code/ch16/ep161_numbers.py: every number of episode 16.1 that is not a printed number of a source.
Run from the book root:  python -X utf8 -I code/ch16/ep161_numbers.py     (prints PASS and the number of checks on the last line)

Sections (the text cites them as <!-- code: code/ch16/ep161_numbers.py §n -->):
  A  dates, weekdays, day counts and ages (the join with chapter 15, the election of 1846, the meeting of 5 June 1848)
  B  the algebra of the definition of p. 316 with SymPy: unit invariance, uniqueness, mu and the value of a degree, the example
     that whole degrees alone do not fix the scale
  C  the scale of 1848 read from Table II of the Account (data: step6-checks/account/table1.csv and table2.csv)
  D  the relation of the note of 1881 to the scale read from Table II (assumptions named in the text)
  E  the zero of the air-thermometer, -100/.366, and the form mu (1 + E t)
Labels: PRINT = a number printed in a source; BOOK = computed here from printed inputs.
"""
import csv
import datetime as dt
import math
import os
from fractions import Fraction as F

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
ACC = os.path.join(HERE, "step6-checks", "account")
N = 0


def check(label, cond):
    global N
    N += 1
    if not cond:
        print("FAIL:", label)
        raise SystemExit(1)


def near(a, b, tol):
    return abs(a - b) <= tol


NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def days(a, b):
    return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days


# ------------------------------------------------------------------ A
print("== A. dates, weekdays, day counts")
WD = {
    "1824-06-26": "Sat", "1845-01-17": "Fri", "1845-03-15": "Sat", "1845-05-07": "Wed", "1846-05-10": "Sun", "1846-05-11": "Mon",
    "1846-05-26": "Tue", "1846-06-20": "Sat", "1846-07-01": "Wed", "1846-07-06": "Mon", "1846-09-11": "Fri", "1846-10-13": "Tue",
    "1848-06-05": "Mon", "1848-10-01": "Sun", "1849-01-02": "Tue", "1878-01-24": "Thu", "1878-11-30": "Sat", "1877-11-15": "Thu",
}
for s, w in WD.items():
    check("A weekday of %s is %s" % (s, w), NAMES[dt.date.fromisoformat(s).weekday()] == w)
INT = [
    ("1848-06-05", "1878-11-30", 11135),   # (16.2) the join with chapter 15
    ("1845-01-17", "1848-06-05", 1235),
    ("1846-09-11", "1848-06-05", 633),
    ("1846-10-13", "1848-06-05", 601),
    ("1848-06-05", "1848-10-01", 118),
    ("1848-06-05", "1849-01-02", 211),
    ("1824-06-26", "1848-06-05", 8745),    # (16.8)
    ("1824-06-26", "1846-09-11", 8112),
    ("1824-06-26", "1845-01-17", 7510),
    ("1845-03-15", "1845-05-07", 53),
    ("1846-05-11", "1846-09-11", 123),
    ("1846-06-20", "1846-09-11", 83),
    ("1846-07-01", "1846-09-11", 72),
    ("1846-07-06", "1846-09-11", 67),
    ("1846-09-11", "1846-10-13", 32),
    ("1845-05-07", "1846-05-11", 369),
    ("1878-01-24", "1878-11-30", 310),
    ("1848-06-05", "1878-01-24", 10825),
]
for a, b, n in INT:
    check("A days %s to %s = %d" % (a, b, n), days(a, b) == n)
# ages in years and months: 26 June 1824 to 5 June 1848 is 23 years, 11 months (and 10 days); to 11 Sept 1846 is 22 years, 2 months (and 16 days)
check("A 26 June 1824 + 23 years 11 months = 26 May 1848, 10 days to 5 June", dt.date(1848, 5, 26) + dt.timedelta(days=10) == dt.date(1848, 6, 5))
check("A 26 June 1824 + 22 years 2 months = 26 Aug 1846, 16 days to 11 Sept", dt.date(1846, 8, 26) + dt.timedelta(days=16) == dt.date(1846, 9, 11))
check("A 26 June 1824 to 17 Jan 1845 is 20 years 6 months 22 days: 26 Dec 1844 + 22 days", dt.date(1844, 12, 26) + dt.timedelta(days=22) == dt.date(1845, 1, 17))
check("A 53 days are 7.57 weeks (about seven weeks)", near(53 / 7, 7.571, 0.001))
check("A three months are 90 or 92 days, more than the 53 days of the two letters", 53 < 90)
check("A 8745 days / 365.25 = 23.94 years", near(8745 / 365.25, 23.943, 0.001))
print("11135 days = %.2f years; 8745 days = %.3f years" % (11135 / 365.25, 8745 / 365.25))
check("A 11135 days are 30.49 years", round(11135 / 365.25, 2) == 30.49)

# ------------------------------------------------------------------ B
print("== B. the algebra of the definition (SymPy)")
t, s, a, c, k, tt = sp.symbols("t s a c k tt", real=True)
Phi = sp.Function("Phi")
mu = sp.Function("mu")
# B1. unit invariance: the scale theta = 100 Phi(t)/Phi(100) does not change if Phi is multiplied by a positive constant k
theta = 100 * Phi(t) / Phi(100)
check("B1 theta is unchanged when Phi is replaced by k Phi", sp.simplify((100 * (k * Phi(t)) / (k * Phi(100))) - theta) == 0)
# B2. the value of a degree: if Phi' = mu, then mu/(d theta/dt) = Phi(100)/100, a constant
dtheta = sp.diff(theta, t).subs(sp.Derivative(Phi(t), t), mu(t))
w = sp.simplify(mu(t) / dtheta)
check("B2 mu/(d theta/dt) = Phi(100)/100", sp.simplify(w - Phi(100) / 100) == 0)
# B3. uniqueness: if Phi(t) - Phi(t') = c (g(t) - g(t')) for all t, t', with g(0)=0, g(100)=100, then c = Phi(100)/100 and g = 100 Phi/Phi(100)
g = sp.Function("g")
c_sol = sp.solve(sp.Eq(Phi(100) - Phi(0), c * (100 - 0)), c)[0]
check("B3 c = (Phi(100) - Phi(0))/100", sp.simplify(c_sol - (Phi(100) - Phi(0)) / 100) == 0)
gt = (Phi(t) - Phi(0)) / c_sol
check("B3 g(0) = 0 and g(100) = 100", sp.simplify(gt.subs(t, 0)) == 0 and sp.simplify(gt.subs(t, 100) - 100) == 0)
# B4. whole degrees alone do not fix the scale: g2 = g1 + e sin(2 pi g1) agrees with g1 at every integer value of g1 and is still increasing for e = 0.1
g1 = sp.symbols("g1", real=True)
e = sp.Rational(1, 10)
g2 = g1 + e * sp.sin(2 * sp.pi * g1)
check("B4 g2 equals g1 at integer g1", all(sp.simplify(g2.subs(g1, n) - n) == 0 for n in range(0, 6)))
dg2 = sp.diff(g2, g1)
check("B4 the derivative of g2 is at least 1 - 2 pi e = 0.3717 > 0", near(float(1 - 2 * sp.pi * e), 0.3717, 5e-5) and float(1 - 2 * sp.pi * e) > 0)
check("B4 g2 differs from g1 at g1 = 0.25 by e = 0.1", sp.simplify(g2.subs(g1, sp.Rational(1, 4)) - sp.Rational(1, 4) - e) == 0)
# B5. mu constant: theta = t
cc = sp.symbols("cc", positive=True)
th_const = sp.simplify(100 * sp.integrate(cc, (s, 0, t)) / sp.integrate(cc, (s, 0, 100)))
check("B5 constant mu gives theta = t", sp.simplify(th_const - t) == 0)
# B6. the mean-value step: the effect of one degree from n-1 to n is Phi(n) - Phi(n-1) = mu(xi): for mu = c/(1 + alpha s) check the xi that exists
al = sp.symbols("alpha", positive=True)
check("B6 integral of c/(1+alpha s) from 0 to t = (c/alpha) log(1 + alpha t)", sp.simplify(sp.integrate(cc / (1 + al * s), (s, 0, t)) - cc / al * sp.log(1 + al * t)) == 0)

# ------------------------------------------------------------------ C
print("== C. the scale read from Table II of the Account")
T1 = {int(r["n"]): F(r["mu"]) for r in csv.DictReader(open(os.path.join(ACC, "table1.csv")))}
T2 = {int(r["n"]): F(r["value"]) for r in csv.DictReader(open(os.path.join(ACC, "table2.csv")))}
check("C1 231 rows each", len(T1) == 231 and len(T2) == 231)
II100 = float(T2[100])
check("C2 II(100) = 435.695", T2[100] == F("435.695"))
check("C3 the first hundred rows of Table I sum to 435.695", sum(T1[i] for i in range(1, 101)) == F("435.695"))
w_tab = II100 / 100
check("C4 w = 4.357 foot-pounds per thermic unit per degree of the scale (4.35695)", round(w_tab, 3) == 4.357 and near(w_tab, 4.35695, 1e-9))


def theta_tab(n):
    return 100 * float(T2[n]) / II100


vals = {n: theta_tab(n) for n in (50, 100, 150, 200, 230)}
print("theta from Table II:", {n: round(v, 3) for n, v in vals.items()})
check("C5 theta(50) = 53.291", round(vals[50], 3) == 53.291)
check("C5 theta(100) = 100", near(vals[100], 100.0, 1e-12))
check("C5 theta(150) = 141.875", round(vals[150], 3) == 141.875)
check("C5 theta(200) = 180.442", round(vals[200], 3) == 180.442)
check("C5 theta(230) = 202.405", round(vals[230], 3) == 202.405)
II = {n: float(T2[n]) for n in (30, 50, 100, 140, 150, 200, 230)}
print("II(n):", II)
# mu at t: the mean of rows t and t+1 (t >= 1); at t = 0 the extrapolation (3 x row 1 - row 2) / 2


def mu_at(tv):
    return float((T1[tv] + T1[tv + 1]) / 2) if tv >= 1 else float((3 * T1[1] - T1[2]) / 2)


check("C8 mu(0) = 4.967 and mu(100) = 3.833 (the five values of chapter 17)", near(mu_at(0), 4.967, 5e-4) and near(mu_at(100), 3.833, 5e-4))
check("C9 row 100 (the value at t = 99.5) is 3.837 and row 1 (t = 0.5) is 4.960", T1[100] == F("3.837") and T1[1] == F("4.960"))
check("C10 mu(0)/w = 1.140 and mu(100)/w = 0.880 (row 100: 0.881)", round(mu_at(0) / w_tab, 3) == 1.140 and round(mu_at(100) / w_tab, 3) == 0.880 and round(float(T1[100]) / w_tab, 3) == 0.881)
print("rows 1, 2, 100, 101, 231:", [str(T1[n]) for n in (1, 2, 100, 101, 231)])
check("C10b rows 2 and 101 are 4.946 and 3.829 (so mu(0) = (3 x 4.960 - 4.946)/2 = 4.967 and mu(100) = (3.837 + 3.829)/2 = 3.833)", T1[2] == F("4.946") and T1[101] == F("3.829") and near((3 * 4.960 - 4.946) / 2, 4.967, 5e-4) and near((3.837 + 3.829) / 2, 3.833, 5e-4))
check("C11 Table I falls in every row", all(T1[n] > T1[n + 1] for n in range(1, 231)))
check("C12 the first row over the last row is 1.583", round(float(T1[1] / T1[231]), 3) == 1.583)
cum = {}
run = F(0)
for n in range(1, 232):
    run += T1[n]
    cum[n] = run
th_run = lambda n: 100 * float(cum[n]) / float(cum[100])
check("C13 mu/(increment of theta) is w = 4.35695 in every row (theta from the running sums of Table I)", all(near(float(T1[n]) / (th_run(n) - (th_run(n - 1) if n > 1 else 0.0)), w_tab, 1e-9) for n in range(1, 232)))
check("C13b theta from the printed Table II and from the running sums agree to 0.15 at rows 50, 150, 200, 230 (misprints are at rows 123, 133, 146)", all(near(theta_tab(n), th_run(n), 0.15) for n in (50, 150, 200, 230)))
print("theta by running sum at 150, 200, 230:", [round(th_run(n), 3) for n in (150, 200, 230)])
print("mu(0)/w = %.4f, mu(100)/w = %.4f, row 1 / row 231 = %.4f" % (mu_at(0) / w_tab, mu_at(100) / w_tab, float(T1[1] / T1[231])))
# the effect of one unit of heat from 100 to 0 is 100 w (all degrees have the same value)
check("C14 100 w = II(100)", near(100 * w_tab, II100, 1e-9))
# the first degree of the scale in air degrees: a degree of the scale near 0 covers 1/1.140 of an air-degree
check("C15 near 0 one degree of the scale is 0.877 of an air-degree and near 100 it is 1.137 of an air-degree", round(w_tab / mu_at(0), 3) == 0.877 and round(w_tab / mu_at(100), 3) == 1.137)

# ------------------------------------------------------------------ D
print("== D. the note of 1881 against the scale read from Table II")
alpha = F(1, 273)
T273 = lambda tv: 100 * math.log((273 + tv) / 273) / math.log(373 / 273)
for tv, tabv, forv, diff in ((50, 53.291, 53.886, -0.595), (150, 141.875, 140.305, 1.570), (200, 180.442, 176.101, 4.340), (230, 202.405, 195.804, 6.601)):
    f = T273(tv)
    check("D formula at %d is %.3f" % (tv, forv), round(f, 3) == forv)
    check("D difference at %d is %+.3f" % (tv, diff), round(theta_tab(tv) - f, 3) == diff)
check("D the formula gives 0 at t = 0 and 100 at t = 100", near(T273(0), 0.0, 1e-12) and near(T273(100), 100.0, 1e-12))
x = sp.symbols("x", positive=True)
th881 = 100 * (sp.log(x) - sp.log(273)) / (sp.log(373) - sp.log(273))
th_alpha = sp.simplify(100 * sp.integrate(1 / (1 + sp.Rational(1, 273) * s), (s, 0, t)) / sp.integrate(1 / (1 + sp.Rational(1, 273) * s), (s, 0, 100)))
check("D the form of the note with T = 273 + t equals the integral of 1/(1 + t/273)", sp.simplify(sp.expand_log(th881.subs(x, 273 + t) - th_alpha, force=True)) == 0)
check("D the base of the logarithm does not matter (ratio of two logarithms)", sp.simplify(sp.log(373, 10) - sp.log(273, 10) - (sp.log(373) - sp.log(273)) / sp.log(10)) == 0)
check("D the derivative of the formula is 100/((273 + t) ln(373/273))", sp.simplify(sp.diff(th881.subs(x, 273 + t), t) - 100 / ((273 + t) * (sp.log(373) - sp.log(273)))) == 0)
lim = sp.limit(th881.subs(x, 273 + t), t, -273, "+")
check("D theta tends to minus infinity as t tends to -273 from above", lim == -sp.oo)
print("table II / formula differences:", [round(theta_tab(n) - T273(n), 3) for n in (50, 150, 200, 230)])

# ------------------------------------------------------------------ E
print("== E. the zero of the air-thermometer and the form mu (1 + E t)")
check("E1 -100/.366 = -273.22", round(-100 / 0.366, 2) == -273.22)
check("E2 -1/E with E = .00366 is -273.22", round(-1 / 0.00366, 2) == -273.22)
check("E3 the air volume v0 (1 + E t) is zero at t = -1/E", sp.simplify((1 + sp.Rational(366, 100000) * t).subs(t, -sp.Rational(100000, 366))) == 0)
E = 0.00366
dep = [mu_at(tv) * (1 + E * tv) for tv in (0, 100, 230)]
print("mu(1 + E t) at 0, 100, 230:", [round(d, 3) for d in dep])
check("E4 mu(1 + E t) = 4.967, 5.236, 5.775", [round(d, 3) for d in dep] == [4.967, 5.236, 5.775])
check("E5 it rises 5.4 per cent from 0 to 100 and 16.3 per cent from 0 to 230", round((dep[1] / dep[0] - 1) * 100, 1) == 5.4 and round((dep[2] / dep[0] - 1) * 100, 1) == 16.3)
# divergence: the integral of c/(1 + alpha s) from t0 to 0 diverges at t0 = -1/alpha (logarithm), the integral of a bounded mu does not
t0 = sp.symbols("t0", negative=True)
check("E6 the integral of 1/(1 + s/273) from t0 to 0 tends to infinity as t0 tends to -273", sp.limit(sp.integrate(1 / (1 + s / 273), (s, t0, 0)), t0, -273, "+") == sp.oo)
check("E7 the integral of a bounded mu over (-273, 0) is finite (mu = 4.967: 1355.9)", near(4.967 * 273, 1356.0, 0.2))

# ------------------------------------------------------------------ F
print("== F. Layer 2: the scale of equal effect per degree, two readings of 'a unit of heat'")
# F1. finite form (Layer 1): effects add. F(t1,t2) = Phi(t1) - Phi(t2) and the degrees of the scale are steps of Phi of size w
check("F1 table II is a running sum: II(n) - II(m) is the effect from n to m (the sum of rows m+1..n)", T2[150] - T2[100] == sum(T1[i] for i in range(101, 151)))
check("F1b the effect of the 50 degrees from 100 to 150 is 182.447 and of 0 to 50 is 232.185", T2[150] - T2[100] == F("182.447") and T2[50] == F("232.185"))
# F2. integer steps alone do not fix the scale: h(T) = w T + p(T), p of period 1, solves h(T) - h(T-1) = w
Tt, wsym = sp.symbols("Tt wsym", positive=True)
h = wsym * Tt + sp.Rational(1, 10) * sp.sin(2 * sp.pi * Tt)
check("F2 h(T) - h(T-1) = w for all T with a periodic term", sp.simplify(sp.expand_trig(h - h.subs(Tt, Tt - 1)) - wsym) == 0)
check("F2b h is increasing for w = 1 (derivative at least 1 - 2 pi / 10 > 0)", 1 - 2 * math.pi / 10 > 0)
# F3. the equal-efficiency reading: a unit of heat taken in at T gives work c, the heat passed on is 1 - c; the second scale t = ratio of heats
t0, t100 = 273.0, 373.0
r = (t100 / t0) ** (1 / 100)          # t(n+1)/t(n) for one degree
c_eff = 1 - 1 / r                     # work per unit of heat taken in, the same for every degree
print("t(n+1)/t(n) = %.7f ; work per unit of heat taken in, per degree: c = %.7f" % (r, c_eff))
check("F3 c = 0.0031162", round(c_eff, 7) == 0.0031162)
tn = lambda n: t0 * r ** n
check("F3b every degree has the same work per unit of heat taken in", all(near(1 - tn(n) / tn(n + 1), c_eff, 1e-12) for n in range(0, 230)))
check("F3c the readings are 273 and 373 at n = 0 and 100", near(tn(0), 273.0, 1e-9) and near(tn(100), 373.0, 1e-9))
th = lambda tv: 100 * math.log(tv / t0) / math.log(t100 / t0)
check("F3d theta = 100 ln(t/273)/ln(373/273) gives theta(tn(n)) = n", all(near(th(tn(n)), n, 1e-9) for n in range(0, 231, 10)))
# F4. the conserved-heat reading: the effect of a unit of heat falling from t_a to t_b is ln(t_a/t_b) if the effect of dt is dt/t; equal per degree as well
check("F4 ln(t(n+1)/t(n)) is the same for every degree: ln(373/273)/100 = 0.0031211", all(near(math.log(tn(n + 1) / tn(n)), math.log(373 / 273) / 100, 1e-12) for n in range(0, 230)) and round(math.log(373 / 273) / 100, 7) == 0.0031211)
# F5. the two efficiencies per degree: c = 1 - exp(-0.0031195) against the conserved-heat 0.0031195: they differ in the 6th figure, the scale is the same function
check("F5 the ln-per-degree 0.0031211 is 0.156 per cent above c = 0.0031162", round((math.log(373 / 273) / 100 / c_eff - 1) * 100, 3) == 0.156)
# F6. the fixed points: tn(0.0) = 273 and tn(100) = 373 with the note's numbers; the air-degree n and the second scale: T = 273 + n assumed
check("F6 the second-scale reading at air-degree 230 is 503 and 273 + 230 = 503", 273 + 230 == 503)

print("checks: %d" % N)
print("PASS")
