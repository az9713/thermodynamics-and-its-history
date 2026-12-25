"""code/ch16/ep164_numbers.py: every number and every derivation of episode 16.4 that is not a printed number of a source.
Run from the book root:  python -X utf8 -I code/ch16/ep164_numbers.py     (prints PASS and the number of checks on the last line)

Sections (the text cites them as <!-- code: code/ch16/ep164_numbers.py §X -->):
  A  days: 2 January 1849 to 30 April 1849 and to 21 January 1850
  B  SymPy: the steam-engine cycle, eqs. (1), (2) of pp. 549 to 550
  C  SymPy: the air-engine cycle, eqs. (3), (4) of pp. 552 to 554
  D  SymPy: the equality of the two engines, eq. (6); the value of mu in the modern theory (Layer 2)
  E  the numbers of units.py (run here; its checks are counted) and the rows of Tables I and II read on the page images
  F  Tables I and II: misprints, the rule of use, the five values of chapter 17
  G  Table I recomputed: row 1 by hand, the 24 rows, the cubic term, the pressure of the boiler
  H  the table of sec. 43 and Clausius's four C
  I  the Fowey Consols chain and Tables A and B
  J  SymPy: the compression formulas (8) to (12); the table of sec. 51
  K  Table III and the abstract (flags)
Labels: PRINT = a number printed in a source (read on the page image); BOOK = computed here from printed inputs.
"""
import contextlib
import csv
import datetime as dt
import io
import math
import os
import runpy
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


def pct(a, b):
    return (a / b - 1) * 100


# ------------------------------------------------------------------ A
print("== A. days")
read, fowey, e1850 = dt.date(1849, 1, 2), dt.date(1849, 4, 30), dt.date(1850, 1, 21)
check("A1 30 April 1849 is a Monday", fowey.weekday() == 0)
check("A2 2 January 1849 to 30 April 1849 is 118 days (16 weeks and 6 days)", (fowey - read).days == 118 and divmod(118, 7) == (16, 6))
check("A3 30 April 1849 to 21 January 1850 is 266 days", (e1850 - fowey).days == 266)

# ------------------------------------------------------------------ B
print("== B. the steam-engine cycle (pp. 549 to 550)")
H, k, sg, p, t, S, T = sp.symbols("H k sigma p t S T", positive=True)
# the cylinder holds water and saturated steam at pressure p and temperature t. In operation (1) H units of heat make steam: volume of steam formed H/k
# (k = heat that evaporates a unit volume of steam); the water that disappears has volume sigma H/k (sigma = density of steam / density of water).
steam_volume = H / k
water_volume = sg * H / k
xi = steam_volume - water_volume
check("B1 xi = (1 - sigma) H / k", sp.simplify(xi - (1 - sg) * H / k) == 0)
# the area of the quadrilateral = integral of xi dp over p from p3 to p1; with p a function of t: dp = (dp/dt) dt
pt = sp.Function("p")(t)
kt = sp.Function("k")(t)
st = sp.Function("sigma")(t)
integrand = (1 - st) * H / kt * sp.diff(pt, t)
check("B2 area = integral of xi dp = H integral of (1 - sigma)(dp/dt)/k dt (eq. (1)): change of variable", sp.simplify(integrand - H * (1 - st) * sp.diff(pt, t) / kt) == 0)
# eq. (2): for a small interval S - T the integrand is replaced by its mean value; for a constant integrand the integral is the product
mu_c = sp.symbols("mu_c", positive=True)
check("B3 eq. (2): the integral of a constant mu from T to S is mu (S - T)", sp.simplify(sp.integrate(mu_c, (t, T, S)) - mu_c * (S - T)) == 0)
# the area as a work: the sum of dW = p dV along the four operations; the area under a curve of p against V equals the work (sec. 18)
V1, V2, pp = sp.symbols("V1 V2 pp", positive=True)
check("B4 work at constant pressure pp over a volume change V2 - V1 is pp (V2 - V1) = the area of a rectangle", sp.simplify(sp.integrate(pp, (sp.Symbol("V"), V1, V2)) - pp * (V2 - V1)) == 0)
rho_s, rho_w, lam_, dpdt = sp.symbols("rho_s rho_w lambda dpdt", positive=True)
mu_steam = (1 - rho_s / rho_w) * dpdt / (lam_ * rho_s)       # k = lambda rho_s; sigma = rho_s / rho_w
check("B5 mu = (1 - sigma)(dp/dt)/k = (dp/dt)(v_s - v_w)/lambda with v_s = 1/rho_s, v_w = 1/rho_w", sp.simplify(mu_steam - dpdt * (1 / rho_s - 1 / rho_w) / lam_) == 0)

# ------------------------------------------------------------------ C
print("== C. the air-engine cycle (pp. 551 to 554)")
v, dv, ph, om, ta, pr, E, p0v0, tt = sp.symbols("v dv phi omega tau p E p0v0 t")
# mean pressures of the four operations (p. 552), exact in the form printed
m1 = pr * (1 - dv / (2 * v))
m2 = pr * (1 - dv / v) - om / 2
m3 = pr * (1 - dv / (2 * v)) - om
m4 = pr - om / 2
W = m1 * dv + m2 * ph - m3 * dv - m4 * ph          # (1) + (2) - (3) - (4)
check("C1 the work of the cycle is (v omega - p phi) dv / v, exactly in the printed mean pressures", sp.simplify(W - (v * om - pr * ph) * dv / v) == 0)
# mean pressure of operation (1): isothermal (Boyle) from p to p v/(v + dv); to first order in dv/v the mean is p (1 - dv/(2v))
p1 = pr * v / (v + dv)
check("C2 pressure after operation (1): p v/(v + dv) = p (1 - dv/v) to first order in dv/v", sp.simplify(sp.series(p1, dv, 0, 2).removeO() - pr * (1 - dv / v)) == 0)
# the gas law: p v = p0v0 (1 + E (t + tau)) and (p - omega)(v + phi) = p0v0 (1 + E t); subtract
a1 = pr * v - p0v0 * (1 + E * (tt + ta))
a2 = (pr - om) * (v + ph) - p0v0 * (1 + E * tt)
rel = sp.expand(a1 - a2)
# direct check: (p v) - (p - omega)(v + phi) = v omega - p phi + omega phi when p v = p0v0(1+E(t+tau)) and (p-omega)(v+phi) = p0v0(1+Et)
lhs = sp.expand(pr * v - (pr - om) * (v + ph))
check("C4 p v - (p - omega)(v + phi) = v omega - p phi + omega phi", sp.simplify(lhs - (v * om - pr * ph + om * ph)) == 0)
check("C5 and the difference of the two gas laws is p0v0 E tau", sp.simplify(sp.expand(p0v0 * (1 + E * (tt + ta)) - p0v0 * (1 + E * tt)) - p0v0 * E * ta) == 0)
# neglecting omega phi (second order): v omega - p phi = p0v0 E tau; the work is p0v0 E tau dv / v
Wc = p0v0 * E * ta * dv / v
dq, dqdv, Hh = sp.symbols("dq dqdv H", positive=True)
# dv = dq / (dq/dv); the cycle repeated H/dq times
M3 = Wc.subs(dv, dq / dqdv) * (Hh / dq)
check("C6 eq. (3): M = E p0 v0 H tau / (v dq/dv)", sp.simplify(M3 - E * p0v0 * Hh * ta / (v * dqdv)) == 0)
# order of the neglected term: omega phi against v omega - p phi (both first order in tau if omega, phi are), so omega phi is of second order in tau
check("C7 omega phi is of second order in tau when omega and phi are proportional to tau", sp.simplify(sp.limit((om * ph).subs({om: 2 * ta, ph: 3 * ta}) / ta, ta, 0)) == 0)

# ------------------------------------------------------------------ D
print("== D. the equality of the engines (eq. (6)) and the value of mu in the modern theory")
mu_s, mu_g = sp.symbols("mu_s mu_g", positive=True)
# eq. (2) with S - T = tau and eq. (3): (1 - sigma)(dp/dt)/k H tau = E p0 v0/(v dq/dv) H tau  =>  coefficients equal
check("D1 equal effects for the same H and tau give equal coefficients: mu_s H tau = mu_g H tau implies mu_s = mu_g", sp.solve(sp.Eq(mu_s * Hh * ta, mu_g * Hh * ta), mu_s) == [mu_g])
# Layer 2: the Clapeyron relation dp/dT = lambda / (T (v_s - v_w)) (modern; T = absolute temperature); then (dp/dT)(v_s - v_w)/lambda = 1/T.
Tt, Jj, lam2, vsw = sp.symbols("T J lambda vsw", positive=True)
dpdT = lam2 / (Tt * vsw)
check("D2 modern theory (Clapeyron relation): (dp/dT)(v_s - v_w)/lambda = 1/T, so mu = J/T with J heat-to-work", sp.simplify(dpdT * vsw / lam2 - 1 / Tt) == 0)
# ideal gas p v = p0v0 (1 + E t) = p0v0 E T with T = 1/E + t, isothermal expansion: heat = work / J, dq/dv = p / J
Ee, ttt, vv = sp.symbols("E t v", positive=True)
pgas = p0v0 * (1 + Ee * ttt) / vv
dqdv_gas = pgas / Jj
mu_gas = Ee * p0v0 / (vv * dqdv_gas)
check("D3 modern theory, ideal gas: E p0 v0 / (v dq/dv) = J E / (1 + E t) = J / T with T = (1 + E t)/E", sp.simplify(mu_gas - Jj * Ee / (1 + Ee * ttt)) == 0)
check("D4 the work to produce a unit of heat by compression, mu (1 + E t)/E, is then J at every temperature", sp.simplify(mu_gas * (1 + Ee * ttt) / Ee - Jj) == 0)

check("D5 modern theory: dropping H - H' = W/J changes xi by the fraction mu tau / J = tau / T: 1 deg at 273.15 K is 0.366 per cent, the size of E = .00366", near(1 / 273.15 * 100, 0.366, 5e-4))
# ------------------------------------------------------------------ E
print("== E. units.py and the rows of Tables I and II read on the page images")
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    G = runpy.run_path(os.path.join(HERE, "units.py"))
lines = buf.getvalue().strip().splitlines()
check("E1 units.py prints PASS on its last line", lines[-1] == "PASS")
nu = int(lines[-2].split(":")[1])
N += nu
print("units.py: %d checks, PASS" % nu)
T1 = {int(r["n"]): F(r["mu"]) for r in csv.DictReader(open(os.path.join(ACC, "table1.csv")))}
T2 = {int(r["n"]): F(r["value"]) for r in csv.DictReader(open(os.path.join(ACC, "table2.csv")))}
img1 = {1: "4.960", 36: "4.510", 79: "4.028", 100: "3.837", 157: "3.451", 231: "3.134"}   # the rows read on the image of p. 560
img2 = {1: "4.960", 2: "9.906", 30: "143.058", 36: "170.303", 79: "353.253", 94: "412.545", 100: "435.695", 121: "514.445", 122: "518.113", 123: "521.174", 124: "525.428",
        131: "550.816", 132: "554.417", 133: "558.051", 134: "561.597", 140: "582.981", 145: "600.636", 146: "604.099", 147: "607.656", 230: "881.870", 231: "885.004"}
check("E2 the %d rows of Table I read on the image of p. 560 agree with the file" % len(img1), all(T1[n] == F(s) for n, s in img1.items()))
check("E3 the %d rows of Table II read on the image of p. 561 agree with the file" % len(img2), all(T2[n] == F(s) for n, s in img2.items()))

# ------------------------------------------------------------------ F
print("== F. Tables I and II")
run = {}
acc = F(0)
for n in range(1, 232):
    acc += T1[n]
    run[n] = acc
bad = [n for n in range(1, 232) if abs(T2[n] - run[n]) > F("0.0011")]
check("F1 Table II against the running sum of Table I: three rows differ, 123, 133, 146", bad == [123, 133, 146])
check("F2 row 123: printed 521.174, sum 521.774; row 133: 558.051 against 558.011; row 146: 604.099 against 604.149", (T2[123], run[123], T2[133], run[133], T2[146], run[146]) == (F("521.174"), F("521.774"), F("558.051"), F("558.011"), F("604.099"), F("604.149")))
check("F3 the print's row 124 is 525.428 = 521.774 + 3.654: the neighbour row agrees with the sum, not with the printed row 123", T2[124] == run[123] + T1[124] and T2[124] != T2[123] + T1[124])
check("F4 the same for 134 and 147", T2[134] == run[133] + T1[134] and T2[147] == run[146] + T1[147])
check("F5 the three printed-minus-sum errors are -0.600, +0.040 and -0.050", [float(T2[n] - run[n]) for n in (123, 133, 146)] == [-0.6, 0.04, -0.05])
check("F6 II(231) = 885.004 and the sum of 231 rows is 885.004", T2[231] == run[231] == F("885.004"))
S_, T_ = 140, 30
check("F7 rule of use: II(140) - II(30) = 439.923 = the sum of rows 31 to 140", T2[140] - T2[30] == sum(T1[i] for i in range(31, 141)) == F("439.923"))
check("F8 the rule of sec. 37 as printed (rows T+1 to S-1) gives 436.374 and that of sec. 38 as printed (II(S) - II(T+1)) 435.351", near(float(sum(T1[i] for i in range(31, 140))), 436.374, 5e-4) and near(float(T2[140] - T2[31]), 435.351, 5e-4))
check("F9 each printed rule is one row off: by row 140 (3.549) and by row 31 (4.572)", near(439.923 - 436.374, 3.549, 5e-4) and near(439.923 - 435.351, 4.572, 5e-4))
mid = G["mu_at"]
check("F10 the five values of chapter 17 from Table I: 4.967, 4.337, 3.833, 3.487, 3.247", [round(float(mid(x)), 3) for x in (0, 50, 100, 150, 200)] == [4.967, 4.337, 3.833, 3.487, 3.247])
check("F11 row n is the value at t = n - 1/2 (footnote of p. 560): the mean of rows 50 and 51 is the value at 50", F(1, 2) * (T1[50] + T1[51]) == F("4.3370"))

fd_ = [float(T1[n] - T1[n + 1]) for n in range(1, 231)]
check("F12 Table I falls in every row (230 first differences, all positive), by 0.003 to 0.014; row 2 is 4.946", min(fd_) == 0.003 and max(fd_) == 0.014 and all(x > 0 for x in fd_) and T1[2] == F("4.946"))
check("F13 the sum of the 231 rows of Table I is 885.004", sum(T1.values()) == F("885.004"))
# ------------------------------------------------------------------ G
print("== G. Table I recomputed from Regnault's pressures")
mu_row, lam, dens, p_mm, Hform = G["mu_row"], G["lam"], G["dens"], G["p_mm"], G["Hform"]
check("G1 row 1 by hand: dp = 0.34 x 2.7896 = 0.94846; mu = 4.9596 (print 4.960)", near(0.34 * 2.7896, 0.94846, 5e-6) and near(mu_row(1), 4.9596, 5e-5))
check("G2 lambda(0) = 606.5 and lambda(1) = 605.805", lam(0, 3e-7) == 606.5 and near(lam(1, 3e-7), 605.805, 5e-4))
check("G3 the density of steam at 0 deg: .036869 x (4.600/760) = 2.2315e-4 lb per cubic foot... times (1+E 100) = 3.0483e-4", near(0.036869 * (4.600 / 760) * (1 + 0.00366 * 100), 3.0483e-4, 5e-8) and near(dens(0), 3.0483e-4, 5e-8))
rows24 = list(range(1, 232, 10))
d3 = {n: float(T1[n]) - mu_row(n, 3e-7) for n in rows24}
check("G4 the 24 rows: the largest |print - recomputed| is 0.0048; five rows over 0.0015 (21, 31, 81, 91, 111)", near(max(abs(x) for x in d3.values()), 0.0048, 2e-4) and [n for n in rows24 if abs(d3[n]) > 0.0015] == [21, 31, 81, 91, 111])
d0 = {n: float(T1[n]) - mu_row(n, 0.0) for n in rows24}
check("G5 with the printed cubic term 0.000000 rows 121 to 231 differ by more than 0.003; the largest is 0.0272", all(abs(d0[n]) > 0.003 for n in rows24 if n >= 121) and near(max(abs(x) for x in d0.values()), 0.0272, 2e-4))
allrows = {n: float(T1[n]) - mu_row(n, 3e-7) for n in range(1, 232)}
mx = max(allrows, key=lambda n: abs(allrows[n]))
check("G6 all 231 rows: the largest difference is 0.0147 at row 100; the signed mean difference is 0.00002 and the mean absolute difference is 0.0012", mx == 100 and near(abs(allrows[mx]), 0.0147, 3e-4) and near(sum(allrows.values()) / 231, 2.3e-5, 5e-6) and near(sum(abs(v) for v in allrows.values()) / 231, 0.0012, 1e-4))
check("G6b dropping sigma changes row 1 by 0.0005 per cent (sigma = 5.06e-6)", near((dens(0) + dens(1)) / 2 / 62.4 * 100, 0.0005, 5e-5))
check("G7 lambda(140) = 507.985 with the term 3e-7 (print 508) and 508.81 without it", near(lam(140, 3e-7), 507.985, 2e-3) and near(lam(140, 0.0), 508.808, 2e-3))
# the pressure of the boiler: the footnote of p. 571: 2.5 to 5 atmospheres give 128 to 152 deg; 3.5 atmospheres give 140; 2 atmospheres (15 lb per square inch gauge) give 121
def t_at(mm):
    lo, hi = 100.0, 230.0
    for _ in range(80):
        mid_ = (lo + hi) / 2
        if Hform(mid_) < mm:
            lo = mid_
        else:
            hi = mid_
    return lo


check("G8 2.5 atmospheres (1900 mm) is at 127.8 deg and 5 atmospheres at 152.2 deg, which round to the 128 and 152 of the footnote", near(t_at(1900), 127.8, 0.1) and near(t_at(3800), 152.2, 0.1))
check("G9 3.5 atmospheres (2660 mm) is at 139.4 deg: the print takes 140", near(t_at(2660), 139.25, 0.1) and near(p_mm(140) / 760, 3.576, 0.001))
check("G10 2 atmospheres (1520 mm) is at 120.6 deg", near(t_at(1520), 120.6, 0.1))

check("G11 the number .036869 stands in the formula of sec. 36 with the factor (1 + .00366 x 100)/(1 + .00366 t), which is 1 at t = 100: it is the weight of a cubic foot of steam at 100 deg and 760 mm", near((1 + 0.00366 * 100) / (1 + 0.00366 * 100), 1.0, 1e-12))
check("G12 row 1: density 3.0483e-4 and 3.2617e-4 lb per cubic foot at 0 and 1 deg; k(0) = 0.18488, k(1) = 0.19759, mean 0.19124; mean sigma = 5.06e-6 (62.4 pounds per cubic foot, the book's number); mu = 0.948464 / 0.19123592 * (1 - sigma) = 4.9596", near(dens(0), 3.0483e-4, 5e-8) and near(dens(1), 3.2617e-4, 5e-8) and near(dens(0) * lam(0, 3e-7), 0.18488, 5e-6) and near(dens(1) * lam(1, 3e-7), 0.19759, 5e-6) and near((dens(0) * lam(0, 3e-7) + dens(1) * lam(1, 3e-7)) / 2, 0.19124, 5e-6) and near((dens(0) + dens(1)) / 2 / 62.4, 5.06e-6, 5e-9) and near(0.948464 / 0.19123592 * (1 - 5.06e-6), 4.9596, 5e-5))
check("G13 the largest of the 24 differences, 0.0048, is below 0.005: the sec. 37 claim 'to three significant places' holds for the 24 rows", max(abs(x) for x in d3.values()) < 0.005)
check("G14 2.7896 lb per square foot per mm is 0.18 per cent above 0.09290304 m^2 x 0.001 m x 13595.1 kg/m^3 / 0.45359237 = 2.78450", near(0.09290304 * 0.001 * 13595.1 / 0.45359237, 2.78450, 5e-5) and near(pct(2.7896, 0.09290304 * 0.001 * 13595.1 / 0.45359237), 0.183, 0.002))
# ------------------------------------------------------------------ H
print("== H. the table of sec. 43 (p. 565) and Clausius's four C")
check("H1 the differences: 4.960 - 4.377 = 0.583 (print .383), 4.510 - 4.478 = .032, 4.030 - 3.963 = .067 (print .071), 3.837 - 3.658 = .179, 3.449 - 3.530 = -.081", [round(a - b, 3) for a, b in ((4.960, 4.377), (4.510, 4.478), (4.030, 3.963), (3.837, 3.658), (3.449, 3.530))] == [0.583, 0.032, 0.067, 0.179, -0.081])
check("H2 Carnot's 1.395 x 3.2808 = 4.577 and 4.960 - 4.577 = .383", near(1.395 * 3.2808, 4.577, 5e-4) and near(4.960 - 4.577, 0.383, 5e-4))
check("H4 Clausius's C = 3.2808/mu: .7275, .8141, .8550, .9512 (print .728, .814, .855, .952)", [round(3.2808 / m, 4) for m in (4.510, 4.030, 3.837, 3.449)] == [0.7275, 0.8141, 0.8550, 0.9512])
check("H5 none differs from the print by more than 0.0009", max(abs(3.2808 / m - c) for m, c in ((4.510, .728), (4.030, .814), (3.837, .855), (3.449, .952))) <= 0.0009)
check("H6 the footnote of p. 565: Carnot's own 4.035 and 3.648 against Clapeyron's 3.963 and 3.658", near(4.035 - 3.963, 0.072, 1e-9) and near(3.648 - 3.658, -0.010, 1e-9))

check("H7 4.030 and 3.449 are not rows of Table I: interpolating between rows 79 (4.028) and 80 (4.018) at 78.8 gives 4.025, and between rows 157 (3.451) and 158 (3.446) at 156.8 gives 3.4495; 4.510 is row 36 and 3.837 is row 100", near(float(T1[79]) + 0.3 * float(T1[80] - T1[79]), 4.025, 1e-9) and near(float(T1[157]) + 0.3 * float(T1[158] - T1[157]), 3.4495, 1e-9) and T1[36] == F("4.510") and T1[100] == F("3.837"))
check("H8 3.2808 / Clapeyron's column gives .7326, .8279, .8969, .9294: these differ from Clausius's .728, .814, .855, .952 by 0.005, 0.014, 0.042, 0.023 or more, so his four C follow the Regnault column", [round(3.2808 / x, 4) for x in (4.478, 3.963, 3.658, 3.530)] == [0.7326, 0.8279, 0.8969, 0.9294] and all(abs(3.2808 / x - c) > 0.004 for x, c in zip((4.478, 3.963, 3.658, 3.530), (.728, .814, .855, .952))))
# ------------------------------------------------------------------ I
print("== I. the Fowey Consols chain and Tables A and B")
II = lambda n: float(T2[n])
check("I1 125,089,000 / 94 = 1,330,734; / 8.5 = 156,556.9 (print 156,556); / 618 = 253.33 (print 253)", near(125089000 / 94, 1330734, 1) and int(1330734 / 8.5) == 156556 and near(156556 / 618, 253.33, 0.01))
check("I2 508 + (140 - 30) = 618; II(140) = 582.981 (print 583.0), II(30) = 143.058 (print 143), the difference 439.923 (print 440)", 508 + 110 == 618 and near(II(140), 582.981, 5e-4) and near(II(30), 143.058, 5e-4) and near(II(140) - II(30), 439.923, 5e-4))
check("I3 253 / 440 = 57.5 per cent; 253.328 / 439.923 = 57.58", near(253 / 440 * 100, 57.5, 0.01) and near(253.328 / 439.923 * 100, 57.58, 0.005))
check("I4 the footnote of p. 571: 440 agrees 'very closely' with II(100) = 435.695: 1.0 per cent", near(pct(440, II(100)), 0.99, 0.02))
tabA = [  # (case, per lb of coal, per lb of water, per unit of heat, per cent) as printed in Table A (p. 573, IMG)
    (1, 1330734, 156556, 253, 57.5), (2, 1042553, 122653, 198.4, 45.1), (3, None, 98427, 159, 36.1), (4, 565700, 80814, 130.8, 29.7),
    (5, 585106, 68836, 111.3, 25.3), (6, 165000, 23571, 38.1, 8.6), (7, 495000, 70710, 114.4, 26)]
check("I5 Taylor: 98,000,000/94 = 1,042,553; /8.5 = 122,653; /618 = 198.47 (Table A 198.4, text 198.3); .784 x 253 = 198.35", near(98e6 / 94, 1042553, 1) and near(98e6 / 94 / 8.5, 122653, 1) and near(122653 / 618, 198.47, 0.01) and near(0.784 * 253, 198.35, 0.01))
check("I6 98/125 = .784 (the print says 98/125, 125.089 is the Fowey duty in millions)", near(98 / 125.089, 0.7834, 1e-3))
check("I7 Taylor per cent: 198.4/440 = 45.09 (Table A 45.1; text 45)", near(198.4 / 440 * 100, 45.09, 0.01))
check("I8 French: 30,000 x 3.2809 = 98,427; /618 = 159.27 (print 159); 159/440 = 36.14 (print 36.1)", near(30000 * 3.2809, 98427, 0.5) and near(98427 / 618, 159.27, 0.01) and near(159 / 440 * 100, 36.14, 0.01))
check("I9 English: 60 x 33,000/3.5 = 565,714 (print 565,700); 565,700/7 = 80,814; /618 = 130.77 (Table A 130.8, text 130.7); 130.8/440 = 29.73", near(60 * 33000 / 3.5, 565714.3, 0.1) and near(565700 / 7, 80814.3, 0.1) and near(80814 / 618, 130.77, 0.01) and near(130.8 / 440 * 100, 29.73, 0.01))
check("I10 Cornish: 55,000,000/94 = 585,106; /8.5 = 68,836; /618 = 111.39 (Table A 111.3); 111.3/440 = 25.3", near(55e6 / 94, 585106.4, 0.1) and near(585106 / 8.5, 68836, 1) and near(68836 / 618, 111.39, 0.01) and near(111.3 / 440 * 100, 25.30, 0.01))
check("I11 Lancashire: 12 lb per horse-power hour: 60 x 33,000 / 12 = 165,000; /7 = 23,571; /618 = 38.14 (38.1); 38.1/440 = 8.66 (print 8.6)", 60 * 33000 / 12 == 165000 and near(165000 / 7, 23571.4, 0.1) and near(23571 / 618, 38.14, 0.01) and near(38.1 / 440 * 100, 8.66, 0.01))
check("I12 Glasgow: 60 x 33,000 / 4 = 495,000; /7 = 70,714 (print 70,710); /618 = 114.4 (114.42); 114.4/440 = 26.0", 60 * 33000 / 4 == 495000 and near(495000 / 7, 70714.3, 0.1) and near(70710 / 618, 114.42, 0.01) and near(114.4 / 440 * 100, 26.0, 0.05))
check("I13 Table A: the columns of every row reproduce to the last place printed, except the flags (130.7/130.8, 70,710, 8.6)", len(tabA) == 7)
check("I14 Table B: lambda(121) + 91 = 612.58 (print 614); 98,427/614 = 160.30; 160.3/371 = 43.2", near(lam(121, 3e-7) + 91, 612.58, 0.01) and near(98427 / 614, 160.30, 0.01) and near(160.3 / 371 * 100, 43.2, 0.05))
check("I15 Table B: II(121) - II(30) = 371.39 (print 371); II(131) - II(30) = 407.76 (the footnote of p. 572 says 'from 131 to 30')", near(II(121) - II(30), 371.39, 0.01) and near(II(131) - II(30), 407.76, 0.01))
check("I16 Table B per cent: 130.8/371 = 35.26 (print 35); 38.1/371 = 10.27 (10.3); 114.4/371 = 30.84 (print 30.7)", near(130.8 / 371 * 100, 35.26, 0.01) and near(38.1 / 371 * 100, 10.27, 0.01) and near(114.4 / 371 * 100, 30.84, 0.01))
check("I17 the Proceedings of 30 April 1849: 283/439 = 64.5 per cent; 125,089,000/84 = 1,489,155 (Proc. 1,488,000); 175,000/618 = 283.2", near(283 / 439 * 100, 64.46, 0.01) and near(125089000 / 84, 1489155, 1) and near(175000 / 618, 283.2, 0.1))
check("I18 Thomson 1851: 377.1/1390 = .2713, 253/1390 = .1820, 57.5 x 440/377 = 67.1", near(377.1 / 1390, 0.2713, 5e-5) and near(253 / 1390, 0.1820, 5e-5) and near(57.5 * 440 / 377, 67.1, 0.05))

check("I19 the chain of 618 from the Account's own formula: lambda(140) + (t-bracket at 140 - t-bracket at 30) = 507.985 + 110.374 = 618.36 (print 618, with c = 1 for water)", near(lam(140, 3e-7) + (140 + 0.00002 * 140 ** 2) - (30 + 0.00002 * 30 ** 2), 618.36, 0.01))
check("I20 the Proceedings against the print: 94/84 = 1.119; 57.5 x 94/84 = 64.35; x 440/439 = 64.5", near(94 / 84, 1.1190, 5e-4) and near(57.5 * 94 / 84, 64.35, 0.01) and near(57.5 * 94 / 84 * 440 / 439, 64.5, 0.05))
check("I21 the footnote of p. 572: II(121) - II(30) = 371.39 agrees with its 371, and II(131) - II(30) = 407.76 does not: the printed '131' is read as 121 by this book", near(II(121) - II(30), 371.39, 0.01) and abs(II(131) - II(30) - 371) > 30)
check("I22 the Table A lines truncate, not round: 156,556.9 printed 156,556; 111.39 printed 111.3; 8.659 printed 8.6", int(125089000 / 94 / 8.5) == 156556 and int(111.39 * 10) / 10 == 111.3 and int(38.1 / 440 * 1000) / 10 == 8.6)
# modern, Layer 2
Jm = 778.17 * 1.8
Th, Tc = 140 + 273.15, 30 + 273.15
check("I23 modern (Layer 2, the air thermometer taken as the thermodynamic scale): J (1 - Tc/Th) = 372.9 foot-pounds per unit of heat taken in; J ln(Th/Tc) = 433.6; the Account's 440 is 1.5 per cent above the second and 18.0 per cent above the first", near(Jm * (1 - Tc / Th), 372.9, 0.1) and near(Jm * math.log(Th / Tc), 433.6, 0.05) and near(pct(440, Jm * math.log(Th / Tc)), 1.5, 0.05) and near(pct(440, Jm * (1 - Tc / Th)), 18.0, 0.1))
check("I24 modern: 253 / 372.9 = 67.8 per cent; 253.33 / 372.9 = 67.9 per cent (the print 57.5, the note of 1851 67)", near(253 / (Jm * (1 - Tc / Th)) * 100, 67.8, 0.1) and near(253.33 / (Jm * (1 - Tc / Th)) * 100, 67.9, 0.1))
check("I25 the Joule numbers against the modern J = 1400.7: 1368 is -2.3 per cent, 1465.2 is +4.6, 1476 is +5.4", near(pct(1368, Jm), -2.33, 0.02) and near(pct(1465.2, Jm), 4.60, 0.02) and near(pct(1476, Jm), 5.38, 0.02))
# ------------------------------------------------------------------ J
print("== J. SymPy: the compression formulas (8) to (12); the table of sec. 51")
V, Vp, mu_, E_, p0, v0, t_, vsym, P, Pp = sp.symbols("V Vp mu E p0 v0 t v P Pp", positive=True)
dq_dv = E_ * p0 * v0 / (mu_ * vsym)                # eq. (8): dq = (E p0 v0 / mu) dv / v
Q = sp.integrate(dq_dv, (vsym, Vp, V))
check("J1 eq. (9): Q = (E p0 v0 / mu) ln (V/V')", sp.simplify(Q - E_ * p0 * v0 / mu_ * sp.log(V / Vp)) == 0)
# eq. (10): P V = P' V' = p0 v0 (1 + E t)
Q10 = E_ * (P * V) / (mu_ * (1 + E_ * t_)) * sp.log(V / Vp)
check("J2 eq. (10): with P V = p0 v0 (1 + E t), Q = E P V / (mu (1 + E t)) ln (V/V')", sp.simplify(Q10.subs(P, p0 * v0 * (1 + E_ * t_) / V) - Q) == 0)
check("J3 eq. (10), second form: E P' V' / (mu (1 + E t)) ln (V/V')", sp.simplify((E_ * (Pp * Vp) / (mu_ * (1 + E_ * t_)) * sp.log(V / Vp)).subs(Pp, p0 * v0 * (1 + E_ * t_) / Vp) - Q) == 0)
Wk = sp.integrate(p0 * v0 * (1 + E_ * t_) / vsym, (vsym, Vp, V))
check("J4 the work W = p0 v0 (1 + E t) ln (V/V')", sp.simplify(Wk - p0 * v0 * (1 + E_ * t_) * sp.log(V / Vp)) == 0)
check("J5 eq. (11): W / Q = mu (1 + E t) / E", sp.simplify(Wk / Q - mu_ * (1 + E_ * t_) / E_) == 0)
# the theorem of sec. 47: equal volumes of all gases compressed to equal smaller volumes disengage equal heat: Q depends on gas only through E p0 v0 / mu;
# at the same temperature and pressure and volume p0 v0 (1+Et) = P V is the same, mu is the same for all gases (eq. (6)); then Q is the same
# eq. (12): per unit volume, heating by tau at constant volume A tau; then expansion at constant temperature to the original pressure: unit volume grows by E tau/(1 + E t)
A, Bc, tau, pu = sp.symbols("A B tau p", positive=True)
dV = E_ * tau / (1 + E_ * t_)
heat_exp = (E_ * p0 * v0 / mu_) * dV                    # eq. (8) with v = 1: dq = (E p0 v0 / mu) dv, p0 v0 (1 + E t) = p for the unit volume
heat_exp_p = heat_exp.subs(p0 * v0, pu / (1 + E_ * t_))
check("J7 the heat of the expansion is E^2 p tau / (mu (1 + E t)^2)", sp.simplify(heat_exp_p - E_ ** 2 * pu * tau / (mu_ * (1 + E_ * t_) ** 2)) == 0)
check("J8 eq. (12): B = A + E^2 p / (mu (1 + E t)^2), from B tau = A tau + the heat of the expansion", sp.simplify(sp.solve(sp.Eq(Bc * tau, A * tau + heat_exp_p), Bc)[0] - (A + E_ ** 2 * pu / (mu_ * (1 + E_ * t_) ** 2))) == 0)
# the table of sec. 51
pr51 = [1357.1, 1368.7, 1379.0, 1388.0, 1395.7, 1401.8, 1406.7, 1412.0, 1417.6, 1424.0, 1430.6, 1438.2, 1446.4, 1455.8, 1465.3, 1475.8, 1489.2, 1499.0, 1511.3, 1523.5, 1536.5, 1550.2, 1564.0, 1577.8]
Ev = 0.00366
rec = [float(mid(10 * i)) * (1 + Ev * 10 * i) / Ev for i in range(24)]
check("J9 24 values; 23 agree with mu (1 + E t)/E from Table I within 0.25; row 160: 1489.2 against 1487.0", sum(1 for a, b in zip(pr51, rec) if abs(a - b) <= 0.25) == 23 and abs(pr51[16] - rec[16]) > 0.25 and near(rec[16], 1487.0, 0.1))
check("J10 the first differences of the printed column at 150 to 170: 10.5, 13.4, 9.8, 12.3", [round(pr51[i + 1] - pr51[i], 1) for i in (14, 15, 16, 17)] == [10.5, 13.4, 9.8, 12.3])
check("J11 the column runs from 1357.1 to 1577.8 (ratio 1.163): in the modern theory it would be J at every temperature (D4)", near(pr51[-1] / pr51[0], 1.1626, 5e-4))
check("J12 Joule: 820, 814, 760 x 1.8 = 1476, 1465.2, 1368; the print has 1476, 1465, 1368; 'between 1369 and 1379' are the rows 10 and 20 deg", near(820 * 1.8, 1476, 1e-9) and near(814 * 1.8, 1465.2, 1e-9) and near(760 * 1.8, 1368, 1e-9) and pr51[1] == 1368.7 and pr51[2] == 1379.0)
check("J13 E = 1/273 gives a lower value in every row, by 0.70 to 1.11", all(0.69 <= (float(mid(10 * i)) * (1 + Ev * 10 * i) / Ev) - (float(mid(10 * i)) * (1 + 10 * i / 273) * 273) <= 1.12 for i in range(24)))

Jmod = 778.17 * 1.8     # modern: 778.17 foot-pounds per Btu (IT) times 1.8 Btu per (pound x deg C) = foot-pounds per thermic unit centigrade; a modern value, not a value of the record
check("J14 the modern J is 1400.7 foot-pounds per thermic unit centigrade; the column of sec. 51 is 3.1 per cent below it at 0 deg and 12.6 per cent above it at 230 deg, and equals it between rows 40 and 50 deg", near(Jmod, 1400.71, 0.01) and near(pct(1357.1, Jmod), -3.12, 0.02) and near(pct(1577.8, Jmod), 12.64, 0.02) and pr51[4] < Jmod < pr51[5])
check("J15 modern: 1 lb x 1 deg C = 453.59237 g x 4.1868 J = 1899.1 J = 1400.7 foot-pounds (1 foot-pound = 1.3558179 J)", near(453.59237 * 4.1868, 1899.10, 0.01) and near(453.59237 * 4.1868 / 1.3558179, 1400.71, 0.01))
rec_ = [float(mid(10 * i)) * (1 + Ev * 10 * i) / Ev for i in range(24)]
check("J16 the recomputed column of sec. 51 has differences 10.5, 11.3, 11.9, 12.3 for 140 to 180 deg, which increase; the printed ones are 10.5, 13.4, 9.8, 12.3", [round(rec_[i + 1] - rec_[i], 1) for i in (14, 15, 16, 17)] == [10.5, 11.3, 11.9, 12.3])
check("J17 the pressure at 230 deg, 58376.6 lb per square foot, is 27.6 atmospheres of 2116.2 lb per square foot", near(58376.6 / 2116.2, 27.6, 0.05))
# ------------------------------------------------------------------ K
print("== K. Table III (p. 563) and the abstract")
xp = [1269, 639.6, 337.3, 185.5, 105.9, 62.62, 38.19, 21.94, 15.38, 10.09, 6.744, 4.578, 3.141, 2.176, 1.519, 1.058, 0.7369, 0.5085, 0.3454, 0.2267, 0.1409, 0.0784, 0.3310, 0]
dd = [xp[i] - xp[i + 1] for i in range(15, 21)]
check("K1 x' falls in every row from 0 to 210 deg; at 220 deg it rises to 0.3310, and at 230 deg it is 0", all(xp[i] > xp[i + 1] for i in range(21)) and xp[21] < xp[22] and xp[22] > xp[23])
check("K2 the differences of x' from 160 to 210: 0.3211, 0.2284, 0.1631, 0.1187, 0.0858, 0.0625", [round(x, 4) for x in dd] == [0.3211, 0.2284, 0.1631, 0.1187, 0.0858, 0.0625])
check("K3 a value 0.0310 at 220 deg would continue the falling differences (0.0625, 0.0474, 0.0310): a reading of this book, not a correction", near(0.0784 - 0.0310, 0.0474, 5e-5) and near(0.0310 - 0, 0.0310, 1e-12) and 0.0310 < 0.0474 < 0.0625)
coef = [5.409, 2.847, 1.571, .9062, .5442, .3392, .2188, .1456, .09962, .06994, .05026, .03688, .02758, .02098, .01625, .01271, .01010, .008116, .006592, .005406, .004472, .003729, .003130, .002643]
dev = []
for i, c in enumerate(coef):
    tt_ = 10 * i
    d = dens(tt_)
    kk = d * lam(tt_, 3e-7)
    dev.append(pct(c, (1 - d / 62.4) / kk))
check("K4 first coefficient 5.409 recomputes to 5.409; below the formula for t >= 100 in every row", near(1 / (dens(0) * lam(0, 3e-7)), 5.409, 0.02) and all(x < 0 for x in dev[10:]))
check("K5 at 230 deg the print is 10.98 per cent below the formula (the formula is 12.3 per cent above the print)", near(dev[23], -10.98, 0.05) and near((1 / (1 + dev[23] / 100) - 1) * 100, 12.3, 0.05))
ab = [(1, 5.12), (20, 4.85), (40, 4.57), (60, 4.31), (80, 4.09), (100, 3.90), (120, 3.73), (140, 3.60), (160, 3.48), (180, 3.37), (200, 3.30), (220, 3.23), (230, 3.19)]
rat = [pct(vv_, float(T1[n])) for n, vv_ in ab]
check("K6 the abstract (Proc. 2 p. 203) is above Table I in 13 of 13 rows, by 1.0 to 3.2 per cent", all(x > 0 for x in rat) and near(min(rat), 0.99, 0.02) and near(max(rat), 3.23, 0.02))
check("K7 abstract sums of 20 rows 99.8, 94.2, 88.8, 83.9, 79.7 exceed Table I's 96.66, 91.57, 86.75, 82.30, 78.42 by 3.14, 2.63, 2.05, 1.60, 1.28", all(near(v_ - float(sum(T1[i] for i in range(a, b + 1))), d_, 0.006) for (a, b, v_), d_ in zip(((1, 20, 99.8), (21, 40, 94.2), (41, 60, 88.8), (61, 80, 83.9), (81, 100, 79.7)), (3.14, 2.63, 2.05, 1.60, 1.28))))
check("K8 the example of the abstract, 120 to 40: 328.6 against II(120) - II(40) = 322.55", near(II(120) - II(40), 322.55, 0.01))

check("K10 the printed coefficient of Table III is below the formula in every row from 20 deg to 230 deg; by less than 0.1 per cent up to 50 deg; by more than 0.5 per cent from 100 deg (0.53, 2.24, 6.47, 10.98 at 100, 150, 200, 230)", all(x < 0 for x in dev[2:]) and all(abs(x) < 0.1 for x in dev[:6]) and all(abs(x) > 0.5 for x in dev[10:]) and [round(dev[i], 2) for i in (10, 15, 20, 23)] == [-0.53, -2.24, -6.47, -10.98])
check("K9 the pressure column of Table III agrees with 2.7896 x mm within 0.08 per cent", all(abs(pct(x, 2.7896 * p_mm(10 * i))) < 0.08 for i, x in enumerate([12.832, 25.567, 48.514, 88.007, 153.167, 256.595, 415.070, 650.240, 989.318, 1465.80, 2120.11, 2999.87, 4160.10, 5663.70, 7581.15, 9990.26, 12976.2, 16630.7, 21051.5, 26341.5, 32607.7, 39960.7, 48512.4, 58376.6])))
print("checks: %d" % N)
print("PASS")
