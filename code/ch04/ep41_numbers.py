# code/ch04/ep41_numbers.py -- episode 4.1 of chapter 4 (ch04/ep41.md): the steam of one stroke on Roebuck's engine, 2 Oct. 1765.
# Every number of the episode that is not a printed number of a source is checked here. Exact arithmetic with Fraction and
# SymPy where the source prints fractions; float only for pi, square roots and the NIST ratio (marked).
# Printed data: Muirhead 1854 vol. 1 pp. 3 to 8 (page images seen), Robison/Watt 1822 vol. II pp. 113, 114, 116 (images seen).
# The NIST value R = v_g/v_f at 212 F is cut from code/ch04/units.py between the markers NIST-BEGIN and NIST-END (one source of truth).
# Run from ROOT:  python -X utf8 code/ch04/ep41_numbers.py     It prints PASS at the end.
import datetime
import math
import pathlib
from fractions import Fraction as F

import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


src = pathlib.Path(__file__).with_name("units.py").read_text(encoding="utf8")
nist_text = src.split("# NIST-BEGIN")[1].split("# NIST-END")[0]
ns = {}
exec(nist_text[nist_text.index("\nNIST = "):], ns)
NIST = ns["NIST"]
R_NIST = NIST[212][2] / NIST[212][1]          # [NIST] v_g / v_f at 212 F (float)

# ------------------------------------------------------------------
section("A. (4.1) to (4.5): the cylinder and the steam of one stroke (Muirhead 1854, vol. 1, p. 7)")
d, l = sp.symbols("d l", positive=True)
Vcyl = sp.pi * d ** 2 * l / 4                       # (4.1) cylinder volume
d_ft, l_ft = sp.Rational(32, 12), sp.Rational(26, 5)
Vc = Vcyl.subs({d: d_ft, l: l_ft})
check(sp.simplify(Vc - sp.pi * sp.Rational(64, 9) * sp.Rational(26, 5) / 4) == 0, "(4.1) V_cyl = pi (8/3)^2 (26/5) / 4 ft3")
check(sp.simplify(Vc - 416 * sp.pi / 45) == 0, "(4.1) V_cyl = 416 pi / 45 ft3 exactly")
Vc_f = float(Vc)
print("V_cyl = %.4f ft3" % Vc_f)
check(close(Vc_f, 29.0423, 5e-5), "(4.1) 29.0423 cubic feet")
Vst = F(629, 5)                                      # 125 4/5
check(Vst == F("125.8"), "125 4/5 = 125.8")
ns_ = sp.Rational(629, 5) / Vc                       # (4.2)
check(abs(float(ns_) - 4.3320) < 5e-4, "(4.2) n_s = 4.332")
print("n_s = %.4f" % float(ns_))
# method (d): a fifth of a foot in the steam, a fifth of a foot in the stroke, one inch in the diameter
dn = abs(float(sp.Rational(1, 5) / Vc))
check(close(dn, 0.0069, 5e-4), "(4.2) a fifth of a cubic foot of steam moves n_s by 0.0069")
check(close(0.5 * dn, 0.0034, 5e-4), "(4.2) the bound of method (d) on 125 4/5 (half of the last printed unit, a fifth) is 0.003")
n_hi = float(sp.Rational(629, 5) / Vcyl.subs({d: sp.Rational(63, 24), l: l_ft}))
n_lo = float(sp.Rational(629, 5) / Vcyl.subs({d: sp.Rational(65, 24), l: l_ft}))
print("n_s with d = 31.5 and 32.5 in: %.3f and %.3f" % (n_hi, n_lo))
check(close(n_hi, 4.470, 0.0006) and close(n_lo, 4.199, 0.0006), "(4.2) half an inch in the diameter moves n_s from 4.199 to 4.470")
boiler = sp.pi * 8 ** 2
check(close(float(boiler), 201.06, 0.005) and abs(float(boiler) - 202) < 1.5, "(4.3) boiler pi 8^2 = 201.06, printed 202")
check(close(1454 / float(Vst), 11.558, 0.001), "(4.4) 1454 / 125.8 = 11.56 strokes a minute, printed 11 1/2")
check(close(11.5 * float(Vst), 1446.7, 0.05) and close(1454 - 11.5 * float(Vst), 7.3, 0.05), "(4.4) 11 1/2 strokes of 125.8 give 1446.7, 7.3 below the printed 1454")
check(3 < float(ns_) and float(ns_) > 4, "(4.5) 'at least three times' is below 4.332")

# ------------------------------------------------------------------
section("B. (4.6) to (4.8): water, heat and the share beyond one cylinder-full")
RHO = F(125, 2)                                      # [assumption] 62.5 lb per cubic foot
Mw1800 = float(Vst * RHO / 1800)
MwN = float(Vst * RHO) / R_NIST
print("R_NIST = %.2f ; M_s = %.3f lb (R = 1800), %.3f lb (R = NIST)" % (R_NIST, Mw1800, MwN))
check(close(R_NIST, 1601.6, 0.05), "[NIST] R = 1601.6 at 212 F")
check(close(Mw1800, 4.368, 5e-4) and close(MwN, 4.909, 5e-4), "(4.6) 4.368 lb and 4.909 lb")
check(close(1800 / R_NIST, 1.1239, 5e-4), "(4.6) 1800 is 1.124 of the NIST ratio")
for L, Qs, Qc in ((825, 3603.6, 831.9), (810, 3538.1, 816.8)):
    q = Mw1800 * L
    check(close(q, Qs, 0.05) and close(q / float(ns_), Qc, 0.05), "(4.7) L = %d: stroke %.1f, one cylinder-full %.1f" % (L, Qs, Qc))
    print("L = %d: stroke %.2f, cylinder-full %.2f" % (L, q, q / float(ns_)))
Q_N = MwN * 825
check(close(Q_N, 4050.1, 0.1), "(4.7) with R = 1601.6 and L = 825 the stroke takes 4050.1")
combo = {(R, L): m * L for R, m in ((1800, Mw1800), (1601.6, MwN)) for L in (810, 825)}
cyl = {k: v / float(ns_) for k, v in combo.items()}
print("stroke heat by (R, L):", {k: round(v, 1) for k, v in combo.items()}, "\ncylinder-full:", {k: round(v, 1) for k, v in cyl.items()})
check(close(min(combo.values()), 3538.1, 0.1) and close(max(combo.values()), 4050.1, 0.1) and close(min(cyl.values()), 816.8, 0.1) and close(max(cyl.values()), 935.0, 0.1),
      "(4.7) over the four pairs (R, L) the stroke takes 3538 to 4050 and one cylinder-full 817 to 935")
# the symbolic identity: the heat of one cylinder-full, M_s L / n_s, does not contain V_st
L_, R_, rho = sp.symbols("L R rho", positive=True)
VcylS, VstS = sp.symbols("Vcyl Vst", positive=True)
nS = VstS / VcylS
heat_stroke = (VstS * rho / R_) * L_
heat_cyl = heat_stroke / nS
check(sp.simplify(heat_cyl - VcylS * rho * L_ / R_) == 0, "(4.7) the heat of one cylinder-full is L rho_w V_cyl / R, with no V_st in it")
check(close(float((Vc * 125 / 2 / 1800) * 825), 831.9, 0.1), "(4.7) L rho V_cyl / R = 831.9 (same number by the other route)")
phi = 1 - 1 / float(ns_)
check(close(phi, 0.7691, 5e-4) and close(1 / float(ns_), 0.2309, 5e-4), "(4.8) phi = 0.769; one cylinder-full is 0.231")
check(close(3603.6 - 831.9, 2771.7, 0.05) and close(phi * 3603.6, 2771.7, 0.1), "(4.8) heat beyond one cylinder-full: 2771.7")
check(phi > 0.75 and close(0.75, 3 / 4, 0), "(4.8) 0.769 is above 3/4 (Robison's 'more than three-fourths', Muirhead 1858 p. 67: a different object, a model)")
check(abs(1 - 0.75 - 1 / 4.0) < 1e-12 and 1 / 4.0 > 1 / float(ns_), "(4.8) 'more than three-fourths wasted' leaves less than 1/4; 1/4.332 = 0.231 is less than 1/4")

# ------------------------------------------------------------------
section("C. (4.13): the surface of a cylinder against its volume (Watt's note, p. 114)")
D, Lh = sp.symbols("D H", positive=True)
S = sp.pi * D * Lh + 2 * sp.pi * D ** 2 / 4          # side and two ends
SV = sp.simplify(S / (sp.pi * D ** 2 * Lh / 4))
check(sp.simplify(SV - (4 / D + 2 / Lh)) == 0, "(4.13) S/V = 4/d + 2/l")
sv = lambda dd, ll: float(F(4) / dd + F(2) / ll)
ROE = sv(F(32), F(312, 5))      # 5 1/5 ft = 62.4 in
UNI = sv(F(2), F(6))            # the University's model: 2 in x 6 in (p. 114)
WOOD = sv(F(6), F(12))          # the small engine of wood: 6 in x 12 in (p. 114)
FIRST = sv(F(7, 4), F(10))      # the first model: 1 3/4 in x 10 in (endorsement, Muirhead 1854 vol. 1 p. 5)
PLAN = sv(F(24), F(36))         # Lind 29 Apr. 1765: 2 ft x 3 ft
print("S/V per inch: Roebuck %.5f ; university model %.4f ; wooden %.4f ; first model %.4f ; planned 2 ft x 3 ft %.4f" % (ROE, UNI, WOOD, FIRST, PLAN))
check(close(ROE, 0.15705, 5e-6) and close(UNI, 2.33333, 5e-6) and close(WOOD, 0.83333, 5e-6) and close(FIRST, 2.48571, 5e-6) and close(PLAN, 0.22222, 5e-6),
      "(4.13) surface to volume, per inch")
check(close(UNI / ROE, 14.857, 0.001), "(4.13) the 2 x 6 in model has 14.86 times the surface per unit of volume of Roebuck's cylinder")
check(close(WOOD / ROE, 5.306, 0.001) and close(FIRST / ROE, 15.83, 0.01) and close(PLAN / ROE, 1.415, 0.001),
      "(4.13) 5.31 for the wooden cylinder, 15.8 for the first model, 1.41 for the cylinder of 29 Apr.")
check(sp.simplify(sp.diff(4 / D + 2 / Lh, D) + 4 / D ** 2) == 0, "(4.13) dS/V / dd = -4/d^2: a larger bore lowers the ratio")
# the same shape at all sizes: S/V is 6/d when l = d ... (a cylinder with l = d has S/V = 6/d)
check(sp.simplify(((4 / D + 2 / Lh).subs(Lh, D)) - 6 / D) == 0, "(4.13) for l = d the ratio is 6/d")
# the model of p. 114: boiler about nine inches across against the 2 in cylinder, the piston area against the boiler area
check(close(math.pi * 4.5 ** 2 / (math.pi * 1 ** 2), 20.25, 1e-9) and close(201.06 / (math.pi * (16 / 12) ** 2), 36.0, 0.01),
      "(4.13) boiler area over piston area: 20.25 in the model (9 in over 2 in), 36.0 in Roebuck's engine (16 ft over 32 in)")

# ------------------------------------------------------------------
section("D. (4.9): Lind, 29 April 1765; (4.10): 23 August 1765")
check(F(44, 32) == F(11, 8) and F(32, 44) == F(8, 11) and close(32 / 44, 0.7273, 5e-5), "(4.9) 44/32 = 11/8 = 1.375; 32/44 = 0.727")
check(close(1 / float(ns_), 0.2309, 5e-4) and 1 / float(ns_) < 32 / 44, "(4.9) the bound of (4.8), 0.231, and Lind's ratio 0.727 are different quantities")
A = F(18, 7)
dp = math.sqrt(4 * float(A) / math.pi)
check(A == F(18, 7) and close(float(A), 2.5714, 5e-5) and close(dp, 1.8094, 5e-4), "(4.10) 18 lb at 7 lb on the inch: 2.571 in2, diameter 1.81 in")
A_first = math.pi * 1.75 ** 2 / 4
print("first model 1 3/4 in: area %.4f in2; 18 lb over it %.3f lb/in2; 7 lb/in2 over it %.2f lb" % (A_first, 18 / A_first, 7 * A_first))
check(close(A_first, 2.4053, 5e-4) and close(18 / A_first, 7.484, 0.001) and close(7 * A_first, 16.84, 0.01), "(4.10) the first model of 1 3/4 in: 7.48 lb on the inch for 18 lb")
check(close(18 / A_first / 7 - 1, 0.069, 0.001) and close(1.8094 / 1.75 - 1, 0.034, 0.001), "(4.10) 6.9 per cent in the load per inch, 3.4 per cent in the diameter")
check(F(7, 1) <= 7 and 6 <= 7 <= 7, "(4.10) Watt's note p. 114: 'six or seven pounds on each square inch' covers 7")

# ------------------------------------------------------------------
section("E. Dates, weekdays, ages (4.11), (4.12), and the days between the letters")
wd = lambda y, m, dd: datetime.date(y, m, dd).strftime("%A")
D1 = {"29 Apr": (1765, 4, 29), "4 Sep": (1765, 9, 4), "9 Sep": (1765, 9, 9), "13 Sep": (1765, 9, 13), "23 Aug": (1765, 8, 23),
      "2 Oct": (1765, 10, 2), "11 Oct": (1765, 10, 11), "12 Oct": (1765, 10, 12), "16 Oct": (1765, 10, 16)}
for k, v in D1.items():
    print(k, wd(*v))
check(wd(*D1["29 Apr"]) == "Monday" and wd(*D1["23 Aug"]) == "Friday" and wd(*D1["2 Oct"]) == "Wednesday", "weekdays of 29 Apr., 23 Aug., 2 Oct. 1765")
check(wd(*D1["4 Sep"]) == "Wednesday" and wd(*D1["9 Sep"]) == "Monday" and wd(*D1["13 Sep"]) == "Friday"
      and wd(*D1["11 Oct"]) == "Friday" and wd(*D1["12 Oct"]) == "Saturday" and wd(*D1["16 Oct"]) == "Wednesday", "weekdays of the other letters")
dd = lambda a, b: (datetime.date(*D1[b]) - datetime.date(*D1[a])).days
check(dd("29 Apr", "23 Aug") == 116 and dd("23 Aug", "2 Oct") == 40 and dd("2 Oct", "11 Oct") == 9 and dd("13 Sep", "11 Oct") == 28 and dd("23 Aug", "13 Sep") == 21,
      "days between the letters: 116, 40, 9; 28 from the 13 Sept. to the 11 Oct.; 21 from the 23 Aug. to the 13 Sept.")
check(dd("29 Apr", "16 Oct") == 170, "170 days from 29 Apr. to 16 Oct. 1765")
age = lambda a, b: (b.year - a.year - ((b.month, b.day) < (a.month, a.day)), None)
check(age(datetime.date(1736, 1, 19), datetime.date(1755, 6, 7))[0] == 19, "(4.11) Watt at 7 June 1755: 19 years")
check(age(datetime.date(1736, 1, 19), datetime.date(1765, 4, 29))[0] == 29 and age(datetime.date(1736, 1, 19), datetime.date(1764, 7, 1))[0] == 28,
      "(4.11) Watt at 29 Apr. 1765: 29 years; in July 1764: 28 years")
check((datetime.date(1819, 8, 19).year - 1736, datetime.date(1819, 8, 19).month - 1, datetime.date(1819, 8, 19).day - 19) == (83, 7, 0), "(4.11) 83 years 7 months 0 days at 19 Aug. 1819")
suns = [x for x in (datetime.date(1765, 1, 1) + datetime.timedelta(n) for n in range(119)) if x.weekday() == 6 and x <= datetime.date(1765, 4, 29)]
check(len(suns) == 17 and 1796 - 31 == 1765, "(4.12) 17 Sundays from 1 Jan. to 29 Apr. 1765; Robison 1796 'thirty-one years afterwards' is 1765")
check(1765 - 1759 == 6 and 1765 - 1764 == 1 and 1814 - 1765 == 49, "6 years from the model-engine talk of 1759; 49 years from 1765 to the note of 1814")
check(F(26, 5) * 12 == F("62.4"), "5 1/5 ft = 62.4 in")

print("\nPASS (%d checks)" % N)
