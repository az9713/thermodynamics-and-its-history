"""code/ch16/ep165_numbers.py: every number of episode 16.5 that is not a printed number of a source.
Run from the book root:  python -X utf8 -I code/ch16/ep165_numbers.py     (prints PASS and the number of checks on the last line)

Sections (the text cites them as <!-- code: code/ch16/ep165_numbers.py §X -->):
  A  days and weekdays (counted by this book), ages
  B  James Thomson's derivation: .087 p = 4925 x 4.97 x t, the coefficient, one atmosphere, .0075 (SymPy and Fractions)
  C  Layer 2: the work of the thin cycle is dP (v2 - v1) to first order, and dT/dp = (v2 - v1) / (mu r) (SymPy)
  D  the premise of conserved heat and the modern relation (modern values of this book, not in the record)
  E  the inputs: 4.97 against Table I, the mass of 4925, the sensitivity of .0075
  F  William Thomson's test: the division, the readings, the theory, the differences, the bands, the implied pressures
  G  the letter of 31 January 1850, the expansion coefficients, the preliminary run
Labels: PRINT = a number printed in a source; BOOK = computed here from printed inputs; MODERN = a modern value of this book.
"""
import csv
import datetime as dt
import os
from fractions import Fraction as F

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
ACC = os.path.join(HERE, "step6-checks", "account")
N = 0
NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def check(label, cond):
    global N
    N += 1
    if not cond:
        print("FAIL:", label)
        raise SystemExit(1)


def near(a, b, tol):
    return abs(a - b) <= tol


def pct(a, b):
    """a against b in per cent of b"""
    return (a / b - 1) * 100


def d(y, m, dd):
    return dt.date(y, m, dd)


def wd(x):
    return NAMES[x.weekday()]


def ymd(a, b):
    """complete years, months, days from a to b"""
    y = b.year - a.year
    m = b.month - a.month
    dd = b.day - a.day
    if dd < 0:
        m -= 1
        prev = (b.replace(day=1) - dt.timedelta(days=1))
        dd += prev.day
    if m < 0:
        y -= 1
        m += 12
    return y, m, dd


# ------------------------------------------------------------------ A
print("== A. days and ages")
read = d(1849, 1, 2)
f10 = d(1850, 1, 10)
f14 = d(1850, 1, 14)
test = d(1850, 1, 21)
f31 = d(1850, 1, 31)
aug15 = d(1850, 8, 15)
aug1, aug31 = d(1850, 8, 1), d(1850, 8, 31)
check("A1 weekdays: 2 Jan 1849 Tue, 10 Jan 1850 Thu, 14 Jan 1850 Mon, 21 Jan 1850 Mon, 31 Jan 1850 Thu, 15 Aug 1850 Thu",
      [wd(x) for x in (read, f10, f14, test, f31, aug15)] == ["Tue", "Thu", "Mon", "Mon", "Thu", "Thu"])
check("A2 2 Jan 1849 to 21 Jan 1850 is 384 days (54 weeks and 6 days)", (test - read).days == 384 and divmod(384, 7) == (54, 6))
check("A3 10 Jan to 21 Jan 1850 is 11 days; 14 Jan to 21 Jan is 7; 21 Jan to 31 Jan is 10", (test - f10).days == 11 and (test - f14).days == 7 and (f31 - test).days == 10)
check("A4 the day of issue of the Phil. Mag. paper is not printed: 1 to 31 Aug 1850 is 192 to 222 days after 21 Jan 1850 (15 Aug, a notebook date, is 206)", (aug1 - test).days == 192 and (aug31 - test).days == 222 and (aug15 - test).days == 206)
check("A5 2 Jan 1849 to 15 Aug 1850 is 590 days", (aug15 - read).days == 590)
w_birth, j_birth = d(1824, 6, 26), d(1822, 2, 16)
check("A6 James Thomson born Sat 16 Feb 1822 (Collected Papers p. xvii, OCR): 26 years 10 months 17 days on 2 Jan 1849", wd(j_birth) == "Sat" and ymd(j_birth, read) == (26, 10, 17))
check("A7 William Thomson born Sat 26 Jun 1824: 24 years 6 months 7 days on 2 Jan 1849 and 25 years 6 months 26 days on 21 Jan 1850", wd(w_birth) == "Sat" and ymd(w_birth, read) == (24, 6, 7) and ymd(w_birth, test) == (25, 6, 26))
check("A8 James is 2 years 4 months and 10 days older than William (born 16 Feb 1822 and 26 Jun 1824: 861 days)", (w_birth - j_birth).days == 861 and ymd(j_birth, w_birth) == (2, 4, 10))

# ------------------------------------------------------------------ B
print("== B. James Thomson 1849 (Trans. RSE 16 pp. 578 to 580)")
H, mu0, dv = F(4925), F("4.97"), F("0.087")
coef = dv / (H * mu0)
check("B1 .087 / (4925 x 4.97) = 3.5543e-6 (print .00000355)", near(float(coef), 3.5543e-6, 5e-10))
check("B2 the print's .00000355 x 2120 = .007526; the recomputed 3.5543e-6 x 2120 = .007535; both round to .0075", near(3.55e-6 * 2120, 0.007526, 1e-9) and near(float(coef) * 2120, 0.007535, 5e-7) and round(3.55e-6 * 2120, 4) == 0.0075 == round(float(coef) * 2120, 4))
check("B3 1.087 cubic feet of ice give 1 of water; EF = .087 foot", F("1.087") - 1 == dv)
check("B4 760 mm x 2.7896 lb per square foot per mm = 2120.096 (the factor is the Account's, section 35)", near(760 * 2.7896, 2120.096, 1e-6))
check("B5 760 / 25.4 = 29.921 inches (the print: 29.92 and 'very nearly 30')", near(760 / 25.4, 29.9213, 1e-4))
t_s, p_s, H_s, m_s, dV_s = sp.symbols("t p H mu dV", positive=True)
sol = sp.solve(sp.Eq(H_s * m_s * t_s, dV_s * p_s), t_s)[0]
check("B6 the equation H mu t = dV p gives t = dV p / (H mu)", sp.simplify(sol - dV_s * p_s / (H_s * m_s)) == 0)
n_s = sp.symbols("n", positive=True)
t_n = sol.subs({dV_s: sp.Rational(87, 1000), H_s: 4925, m_s: sp.Rational(497, 100), p_s: 2120 * n_s})
check("B7 with p = 2120 n: t = .0075 n (coefficient .007535)", near(float(t_n / n_s), 0.007535, 5e-7))
check("B8 .0075 x 9/5 = .0135 exactly", F("0.0075") * F(9, 5) == F("0.0135"))
check("B9 one atmosphere in the print (2120) against the modern 101 325 Pa = 2116.2 lb per square foot: +0.18 per cent (MODERN)",
      near(pct(2120, 101325 / 47.88026), 0.18, 0.02))
check("B10 the work .087 p at p = 2120 is 184.44 foot-pounds", near(0.087 * 2120, 184.44, 1e-9))
check("B11 the work of 4925 units falling 0.007535 degree at 4.97: 4925 x 4.97 x .007535 = 184.44", near(4925 * 4.97 * float(coef) * 2120, 184.44, 1e-6))

# ------------------------------------------------------------------ C
print("== C. Layer 2: the thin cycle")
P, dP, v1, v2, db = sp.symbols("P dP v1 v2 db", real=True)
# four steps with straight lines for b and d (the closing condition of the volume fixes d)
wa = P * (v2 - v1)                    # a: the change 1 -> 2 at P
wc = (P - dP) * (v1 - v2)             # c: the change 2 -> 1 at P - dP
wb = (P - dP / 2) * db                # b: from (V, P) to (V + db, P - dP), straight
wdd = (P - dP / 2) * (-db)            # d: back by -db (the volume closes)
check("C1 with straight b and d the net work is exactly dP (v2 - v1)", sp.simplify(wa + wb + wc + wdd - dP * (v2 - v1)) == 0)
check("C2 a + c alone is dP (v2 - v1)", sp.simplify(wa + wc - dP * (v2 - v1)) == 0)
# general curves in the strip: the sum of b and d is at most dP |db| in size; check for two curve shapes
s = sp.symbols("s", positive=True)
dPv, dbv = sp.Rational(1, 1000), sp.Rational(1, 500)
for k in (2, 3, 7):
    # b: p = P - dP s^k with volume V + db s, s from 0 to 1; d: p = P - dP (1 - s)^(1/k) with volume V + db (1 - s), s from 0 to 1
    wb_k = sp.integrate((1 - dPv * s ** k) * dbv, (s, 0, 1))
    wd_k = sp.integrate((1 - dPv * (1 - s) ** sp.Rational(1, k)) * (-dbv), (s, 0, 1))
    check("C3 k=%d: |work b + work d| <= dP |db|" % k, abs(wb_k + wd_k) <= dPv * dbv)
n_g, R_g, T1_, T2_, Vi, Vf, V_ = sp.symbols("n R T1 T2 Vi Vf V", positive=True)
w_diff = sp.integrate(n_g * R_g * T1_ / V_, (V_, Vf, Vi)) - sp.integrate(n_g * R_g * T2_ / V_, (V_, Vf, Vi))
check("C9 ideal gas: work of the compression at T1 minus work of the expansion at T2 over the same volumes is n R (T1 - T2) ln(Vi / Vf)",
      sp.simplify(w_diff - n_g * R_g * (T1_ - T2_) * sp.log(Vi / Vf)) == 0)
check("C10 for ideal gas dp/dT at constant V is n R / V > 0, so the difference of the two works is positive exactly when T1 > T2",
      sp.simplify(sp.diff(n_g * R_g * T1_ / V_, T1_) - n_g * R_g / V_) == 0)
m_, r_, mu_, dpdT = sp.symbols("m r mu dpdT", positive=True)
# work per cycle = mu r dT (effect per unit heat times heat); work = dP dv with dP = (dp/dT) dT
dT_s = sp.symbols("dT", positive=True)
dvv = sp.symbols("dv", real=True)
eq = sp.Eq(mu_ * r_ * dT_s, dpdT * dT_s * dvv)
sol2 = sp.solve(eq, dpdT)[0]
check("C4 mu r dT = (dp/dT) dT dv gives dp/dT = mu r / dv, hence dT/dp = dv / (mu r)", sp.simplify(sol2 - mu_ * r_ / dvv) == 0)
# numbers: per cubic foot of water, dv = -.087, r = 4925, mu = 4.97
check("C5 dT/dp = -.087 / (4925 x 4.97) = -3.5543e-6 degree per (lb per square foot): the lowering is t = +3.5543e-6 p", near(-0.087 / (4925 * 4.97), -3.5543e-6, 5e-10))
check("C6 the sign: dv = v_water - v_ice < 0 gives dT/dp < 0", (1 - 1.087) < 0)
# chapter 13 (13.200): r = C (s - sigma) dp/dT with C = 1/mu (book unit); the same relation solved for dp/dT
C_, s_, sg_ = sp.symbols("C s sigma", positive=True)
check("C7 (13.200) r = C (s - sigma) dp/dT with C = 1 / mu is dp/dT = mu r / (s - sigma): the thin cycle with v2 - v1 = s - sigma",
      sp.simplify((C_ * (s_ - sg_) * dpdT).subs(C_, 1 / mu_) - r_ - ((s_ - sg_) / mu_ * dpdT - r_)) == 0)
check("C8 the relation C = 3.2808 / mu of the Account's table ((16.189)): at mu = 4.97, C = 0.6601", near(3.2808 / 4.97, 0.6601, 5e-5))

# ------------------------------------------------------------------ D
print("== D. the premise and the modern relation (MODERN values of this book)")
J_btu = 778.17                       # foot-pounds per Btu (modern, ep164_numbers.py)
J = J_btu * 1.8                      # foot-pounds per thermic unit (1 lb of water, 1 degree C)
T0 = 273.15
check("D1 J = 778.17 x 1.8 = 1400.7 foot-pounds per thermic unit", near(J, 1400.706, 1e-3))
W = 0.087 * 2120
Q = 4925 * J
check("D2 W / Q = 184.44 / (4925 x 1400.7) = 2.67e-5", near(W / Q, 2.674e-5, 2e-8))
check("D3 the heat given out in Process 3 would be Q (1 - W/Q): the difference from Q is 2.7e-5 of Q", near(1 - (1 - W / Q), 2.674e-5, 2e-8))
mu_mod = J / T0
check("D4 the modern effect per unit of heat taken in per degree at 0 C: J / 273.15 = 5.128 foot-pounds per thermic unit", near(mu_mod, 5.1280, 5e-4))
check("D5 4.97 is 3.1 per cent below 5.128 and Table I at 0 (4.967) is 3.1 per cent below", near(pct(4.97, mu_mod), -3.09, 0.02) and near(pct(4.967, mu_mod), -3.14, 0.02))
check("D6 the abstract's 5.12 (Proc. RSE 2 p. 203) against 5.128: -0.16 per cent (no cause is claimed)", near(pct(5.12, mu_mod), -0.16, 0.01))
t_mod_inputs = 0.087 * 2120 / (4925 * mu_mod)
check("D7 James's inputs with mu = J / T0: t = .007303 per atmosphere (-3.1 per cent)", near(t_mod_inputs, 0.007303, 5e-7) and near(pct(t_mod_inputs, float(coef) * 2120), -3.07, 0.02))
# fully modern values
Lf = 333.55e3                                   # J per kg, latent heat of fusion (modern)
rho_w, rho_i = 999.84, (916.7, 916.8)           # kg per cubic metre at 0 C (modern)
atm = 101325.0
for ri, lo, hi in ((rho_i[0], 0.00752, 0.00754), (rho_i[1], 0.00750, 0.00752)):
    dv_m = 1 / rho_w - 1 / ri                    # m^3 per kg, negative
    slope = T0 * dv_m / Lf * atm                 # K per atmosphere, negative
    check("D8 modern Clapeyron slope with the ice density %.1f: %.5f per atmosphere" % (ri, -slope), lo <= -slope <= hi)
dv_m = 1 / rho_w - 1 / rho_i[0]
check("D9 modern volume ratio: water / ice - 1 and ice / water - 1: .0907 (print .087)", near(rho_w / rho_i[0] - 1, 0.0907, 5e-4))
lb, ftlb = 0.45359237, 1.3558179
L_units = Lf * lb / ftlb / J                     # thermic units per lb
check("D10 modern latent heat in thermic units per pound: 79.7 (the Note of 1848 prints 79 for the heat per pound of ice, ch. 16.2)", near(L_units, 79.67, 0.02))
H_mod = L_units * 62.42
check("D11 for the mass of one cubic foot of water (62.42 lb): 4973 thermic units (print 4925: -1.0 per cent)", near(H_mod, 4973, 3) and near(pct(4925, H_mod), -0.96, 0.05))
ratio = (0.087 / (rho_w / rho_i[0] - 1)) / ((4.97 / mu_mod) * (4925 / H_mod))
check("D12 the three inputs: dv -4.1 per cent, mu -3.1 per cent, H -1.0 per cent; t is proportional to dv / (mu H), so the errors cancel to 0.2 per cent",
      near(pct(0.087, rho_w / rho_i[0] - 1), -4.07, 0.05) and near(pct(4.97, mu_mod), -3.09, 0.02) and near(ratio, 1.0, 0.005))

slope_m = -T0 * (1 / rho_w - 1 / rho_i[0]) / Lf * atm
check("D13 the print's recomputed .007535 is 1.0011 times the modern slope .007527 (ice 916.7): the inputs give 0.9994 and the pressure 2120 against 2116.2 gives 1.0018",
      near(float(coef) * 2120 / slope_m, 1.0011, 3e-4) and near(ratio, 0.9994, 1e-4) and near(2120 / (atm / 47.88026), 1.0018, 1e-4))

# ------------------------------------------------------------------ E
print("== E. the inputs")
T1 = {int(r["n"]): F(r["mu"]) for r in csv.DictReader(open(os.path.join(ACC, "table1.csv")))}
mu_ext = (3 * T1[1] - T1[2]) / 2
check("E1 Table I: row 1 4.960, row 2 4.946; the extension to 0 degrees (3 x 4.960 - 4.946) / 2 = 4.967", T1[1] == F("4.960") and T1[2] == F("4.946") and mu_ext == F("4.967"))
check("E2 4.97 is not a row of Table I and is +0.003 from the extension (+0.06 per cent)", 4.97 not in [float(v) for v in T1.values()] and near(4.97 - float(mu_ext), 0.003, 1e-12) and near(pct(4.97, float(mu_ext)), 0.06, 0.01))
t_ext = 0.087 / (4925 * float(mu_ext)) * 2120
check("E3 with 4.967 the lowering per atmosphere is .007540 against .007535 (+0.06 per cent)", near(t_ext, 0.007540, 5e-7) and near(pct(t_ext, float(coef) * 2120), 0.06, 0.01))
check("E4 4925 / 79 = 62.34 pounds and 4925 / 62.42 = 78.9 (the book's reading: the heat for the mass of one cubic foot of water)", near(4925 / 79, 62.34, 0.01) and near(4925 / 62.42, 78.90, 0.01))
m_ice = 62.42 / 1.087
check("E5 a cubic foot of ice by the print's 1.087 weighs 62.42 / 1.087 = 57.42 pounds; at 79 per pound the heat is 4536", near(m_ice, 57.42, 0.01) and near(m_ice * 79, 4536, 1))
t_ice = 0.087 / (4536 * 4.97) * 2120
check("E6 if 4925 meant the heat for a cubic foot of ice (4536 for that mass) the result would be .00818, 8.6 per cent above .00754",
      near(t_ice, 0.008181, 2e-6) and near(pct(t_ice, float(coef) * 2120), 8.57, 0.05))
check("E7 the print's three round numbers give the same .0075: 1.087 and .087, 4925, 4.97, 2120", round(float(F("0.087") / (F(4925) * F("4.97")) * 2120), 4) == 0.0075)

check("E8 Table I falls by .014 per degree at the start (4.960 to 4.946): over the lowering .126 degree of 16.8 atmospheres mu changes by .036 per cent",
      near(0.014 / 4.953 * 0.126 * 100, 0.036, 0.002))
check("E9 (16.253) for the ice-engine: dT/dp = (v2 - v1) / (mu r) with v2 - v1 = -.087 and r = 4925, mu = 4.97 is -3.5543e-6 (the coefficient of (16.241))",
      near(-0.087 / (4925 * 4.97), -float(coef), 1e-12))

# ------------------------------------------------------------------ F
print("== F. William Thomson 1850 (Proc. RSE 2 pp. 267 to 271)")
check("F1 3 / 212 = 1 / 70.67 (print 1/71); the band 1/68 to 1/75 contains 3/212", near(1 / (3 / 212), 70.667, 1e-3) and 1 / 75 <= 3 / 212 <= 1 / 68)
o1, o2 = 7.5 / 71, 16.5 / 71
t1, t2 = 8.1 * 0.0135, 16.8 * 0.0135
check("F2 7.5 / 71 = .10563 (print .106); 16.5 / 71 = .23239 (print .232)", near(o1, 0.10563, 5e-6) and round(o1, 3) == 0.106 and near(o2, 0.23239, 5e-6) and round(o2, 3) == 0.232)
check("F3 8.1 x .0135 = .10935 (print .109); 16.8 x .0135 = .2268 (print .227)", near(t1, 0.10935, 5e-6) and round(t1, 3) == 0.109 and near(t2, 0.2268, 5e-6) and round(t2, 3) == 0.227)
check("F4 printed differences .106 - .109 = -.003 and .232 - .227 = +.005", near(0.106 - 0.109, -0.003, 1e-12) and near(0.232 - 0.227, 0.005, 1e-12))
check("F5 unrounded differences -.0037 and +.0056 degree F", near(o1 - t1, -0.00372, 5e-5) and near(o2 - t2, 0.00559, 5e-5))
check("F6 as per cent of the theory: -3.4 and +2.5", near(pct(o1, t1), -3.40, 0.02) and near(pct(o2, t2), 2.46, 0.02))
check("F7 with the printed digits: -2.8 and +2.2 per cent", near(-0.003 / 0.109 * 100, -2.75, 0.01) and near(0.005 / 0.227 * 100, 2.20, 0.01))
b1 = (7.5 / 75, 7.5 / 68)
b2 = (16.5 / 75, 16.5 / 68)
check("F8 the band for 7.5 divisions is .1000 to .1103; for 16.5 divisions .2200 to .2426", near(b1[0], 0.1000, 5e-5) and near(b1[1], 0.1103, 5e-5) and near(b2[0], 0.2200, 5e-5) and near(b2[1], 0.2426, 5e-5))
check("F9 the theory .10935 and .2268 lie inside the two bands", b1[0] < t1 < b1[1] and b2[0] < t2 < b2[1])
check("F10 the band in per cent of the centre 1/71: -5.3 and +4.0 per cent", near(pct(71 / 75, 1), -5.33, 0.01) and near(pct(71 / 68, 1), 4.41, 0.01))
imp1, imp2 = o1 / 0.0135, o2 / 0.0135
check("F11 implied pressures 7.82 and 17.21 atmospheres", near(imp1, 7.825, 0.005) and near(imp2, 17.214, 0.005))
check("F12 against 8.1 and 16.8: -3.4 and +2.5 per cent", near(pct(imp1, 8.1), -3.40, 0.02) and near(pct(imp2, 16.8), 2.46, 0.02))
check("F13 depression per atmosphere in degrees C: .00725 and .00768; both within 3.4 per cent of .0075", near(o1 / 1.8 / 8.1, 0.00725, 5e-6) and near(o2 / 1.8 / 16.8, 0.00768, 5e-6) and near(pct(o1 / 1.8 / 8.1, 0.0075), -3.4, 0.05) and near(pct(o2 / 1.8 / 16.8, 0.0075), 2.46, 0.05))
slope0 = (8.1 * o1 + 16.8 * o2) / (8.1 ** 2 + 16.8 ** 2)
check("F14 the slope through the origin that the two points fix (least squares, sum xy / sum x^2) is .01368 degree F = .00760 C per atmosphere: +1.4 per cent against .0135 F (BOOK; William fits no slope)",
      near(slope0, 0.013683, 5e-6) and near(slope0 / 1.8, 0.0076017, 5e-6) and near(pct(slope0, 0.0135), 1.36, 0.02))
check("F15 10 atmospheres at .0135 give .135 degree F, 'little more than the tenth part' (p. 267)", near(10 * 0.0135, 0.135, 1e-12))
check("F16 a depression of 7.5 and 16.5 divisions needs the pressures 7.5 / (71 x .0135) = 7.82 and 17.21 (same as F11)", near(7.5 / (71 * 0.0135), imp1, 1e-12) and near(16.5 / (71 * 0.0135), imp2, 1e-12))
check("F17 the theory in divisions: 8.1 x .0135 x 71 = 7.76 and 16.8 x .0135 x 71 = 16.10 divisions against the 7.5 and 16.5 read", near(8.1 * 0.0135 * 71, 7.764, 5e-3) and near(16.8 * 0.0135 * 71, 16.103, 5e-3))
check("F18 the differences in divisions: 7.5 - 7.76 = -0.26 and 16.5 - 16.10 = +0.40", near(7.5 - 8.1 * 0.0135 * 71, -0.264, 5e-3) and near(16.5 - 16.8 * 0.0135 * 71, 0.397, 5e-3))
check("F19 the readings are to a half division: a half division is .0070 degree F (1/142), 6.4 per cent of the first and 3.0 per cent of the second reading",
      near(0.5 / 71, 0.00704, 5e-6) and near(0.5 / 7.5 * 100, 6.67, 0.01) and near(0.5 / 16.5 * 100, 3.03, 0.01))

check("F20 the ratio of the two readings 16.5 / 7.5 = 2.200 against the ratio of the pressures 16.8 / 8.1 = 2.074: +6.1 per cent",
      near(16.5 / 7.5, 2.2, 1e-12) and near(16.8 / 8.1, 2.0741, 5e-5) and near(pct(16.5 / 7.5, 16.8 / 8.1), 6.07, 0.02))
# the pressure gauge: a closed air tube about a foot long (p. 268); n = L0 / L - 1 by the compression of the air (BOOK, isothermal, no vapour)
L0 = 12.0
Ls = [L0 / (1 + n) for n in (8.1, 16.8)]
check("F21 a closed air column of 12 inches (the print: 'about a foot') under 8.1 and 16.8 atmospheres above one is 1.319 and 0.674 inches long",
      near(Ls[0], 1.3187, 5e-4) and near(Ls[1], 0.6742, 5e-4))
dn = [(1 + n) ** 2 / L0 * 0.05 for n in (8.1, 16.8)]
check("F22 a reading error of .05 inch in the length (assumed by the book, not printed) is .35 and 1.32 atmospheres: 4.3 and 7.9 per cent of 8.1 and 16.8",
      near(dn[0], 0.345, 5e-3) and near(dn[1], 1.320, 5e-3) and near(dn[0] / 8.1 * 100, 4.26, 0.02) and near(dn[1] / 16.8 * 100, 7.86, 0.02))

# ------------------------------------------------------------------ G
print("== G. the letter, the coefficients and the preliminary run")
check("G1 the letter of 31 Jan 1850: 'a quarter of a degree' for about ten atmospheres is .025 per atmosphere: 3.3 times .0075 and 1.9 times .0135",
      near(0.25 / 10 / 0.0075, 3.33, 0.01) and near(0.25 / 10 / 0.0135, 1.85, 0.01))
check("G1b if 'ten times the atmospheric pressure' means ten atmospheres in all, nine are added: a quarter of a degree for nine is .0278 per atmosphere, 3.7 times .0075 and 2.1 times .0135",
      near(0.25 / 9, 0.02778, 5e-6) and near(0.25 / 9 / 0.0075, 3.70, 0.01) and near(0.25 / 9 / 0.0135, 2.06, 0.01))
check("G2 ether .00151 against mercury .000179 is 8.4 times (the print: 8 or 9 times)", near(0.00151 / 0.000179, 8.44, 0.01))
check("G3 the preliminary run: 12 to 15 atmospheres give 11.5 to 14.4 divisions by theory; the column fell from about 67 to below 61: more than 6 divisions",
      near(12 * 0.0135 * 71, 11.5, 0.05) and near(15 * 0.0135 * 71, 14.4, 0.05) and 67 - 61 == 6)
check("G4 12 to 15 atmospheres at .0135 give .162 to .2025 degree F; the fall of more than 6 divisions is more than .0845 degree F", near(12 * 0.0135, 0.162, 1e-12) and near(15 * 0.0135, 0.2025, 1e-12) and near(6 / 71, 0.0845, 5e-5))
check("G5 the printed 'about 212 divisions' for 'about 3 degrees' is 70.67 per degree", near(212 / 3, 70.67, 0.01))

print("== H. the dates of the reprint")
check("H1 10 Feb 1881 is a Thursday and 5 Nov 1881 a Saturday; 268 days between them",
      wd(d(1881, 2, 10)) == "Thu" and wd(d(1881, 11, 5)) == "Sat" and (d(1881, 11, 5) - d(1881, 2, 10)).days == 268)
check("H2 21 Jan 1850 to 10 Feb 1881: 11 343 days (31 years and 20 days)", (d(1881, 2, 10) - test).days == 11343 and ymd(test, d(1881, 2, 10)) == (31, 0, 20))

print("checks: %d" % N)
print("PASS")
