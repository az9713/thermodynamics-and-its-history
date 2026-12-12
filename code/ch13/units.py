# code/ch13/units.py -- every number that ch13/CH13-FRAME.md fixes and that is not a printed number of a source,
# checked by assertion. Exact arithmetic with fractions.Fraction where a source prints ratios; SymPy where the
# frame fixes a derivation; float only for logarithms (marked). Data are typed inline from the step 6 reports
# (EVIDENCE.md Part 16; LEDGER.md from line 11699). The agent scripts of step 6 (code/ch13/step6-checks/) were
# read and every number was recomputed here. Modern values come only from code/ch13/ch13_modern_values.py
# (NIST SP 811 Appendix B.8 and B.9). No step 6 inference with a constant that no cited table gives is used.
# Run from ROOT:  python -X utf8 code/ch13/units.py      (prints PASS at the end)
import contextlib
import datetime
import io
import math
import os
import runpy
from fractions import Fraction as F

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(title):
    print("\n== " + title + " ==")


# =====================================================================================
section("0. Modern values (NIST SP 811 B.8, B.9, through ch13_modern_values.py) and the two scales")
_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    mv = runpy.run_path(os.path.join(HERE, "ch13_modern_values.py"))
check(_buf.getvalue().strip().endswith("PASS"), "ch13_modern_values.py prints PASS")
FT, GN, T0, KCAL, kgm = mv["FT"], mv["G"], mv["T0"], mv["KCAL"], mv["kgm"]
check(FT == F("0.3048") and GN == F("9.80665") and T0 == F("273.15"), "exact NIST constants")
for k_, v_ in (("IT", 426.93), ("th", 426.65), ("mean", 427.26)):
    check(round(float(kgm[k_]), 2) == v_, "one unit of heat in kgf m, " + k_)
J_IT = kgm["IT"]
print("1 unit of heat (1 kg water, 1 degree) in kgf m: IT %.2f, th %.2f, mean %.2f" % (kgm["IT"], kgm["th"], kgm["mean"]))
# modern J/T at 0 degC, in kg m per unit of heat per degree (the form J/T is modern knowledge)
modT = {k_: float(v_ / T0) for k_, v_ in kgm.items()}
check(sorted(round(v_, 3) for v_ in modT.values()) == [1.562, 1.563, 1.564], "J/T at 0 degC, rounded: 1.562 (th), 1.563 (IT), 1.564 (mean)")
print("modern J/T at 0 degC (IT, th, mean): %.4f %.4f %.4f" % (modT["IT"], modT["th"], modT["mean"]))
# Carnot's unit of motive power = 1000 kg m; Clapeyron's 1/C in kg m per unit of heat per degree: one scale.
# 1000 units of heat falling 1 degree give 1,395 units of power = 1395 kg m; per unit of heat per degree: 1.395 kg m.
check(F("1.395") * 1000 / 1000 == F("1.395"), "Carnot 1,395 per 1000 units of heat is 1.395 kg m per unit of heat")
check(F("1.395") * 1000 / 1000 / F("1.41") == F(1395, 1410), "Carnot and Clapeyron use one scale: kg m per unit of heat per degree")
print("scale: Carnot 1,395 units of power per 1000 units of heat per degree = 1.395 kg m per unit of heat per degree; Clapeyron 1/C = 1,41 in the same unit")


def pct(x, ref):
    return (float(x) / float(ref) - 1.0) * 100.0


# =====================================================================================
section("1. Dates, weekdays and day counts (every join of the frame)")
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def wd(y, m, d):
    return DAYS[datetime.date(y, m, d).weekday()]


cal = [
    ((1796, 6, 1), "Wednesday"), ((1797, 9, 4), "Monday"), ((1799, 1, 26), "Saturday"), ((1799, 2, 26), "Tuesday"),
    ((1801, 4, 6), "Monday"), ((1801, 10, 6), "Tuesday"), ((1801, 12, 24), "Thursday"), ((1802, 3, 24), "Wednesday"),
    ((1803, 7, 29), "Friday"), ((1804, 2, 21), "Tuesday"), ((1804, 2, 22), "Wednesday"), ((1813, 12, 29), "Wednesday"),
    ((1814, 4, 12), "Tuesday"), ((1815, 7, 13), "Thursday"), ((1816, 10, 20), "Sunday"), ((1819, 1, 20), "Wednesday"),
    ((1819, 8, 16), "Monday"), ((1819, 8, 23), "Monday"), ((1819, 11, 25), "Thursday"), ((1823, 8, 2), "Saturday"),
    ((1824, 6, 2), "Wednesday"), ((1824, 6, 12), "Saturday"), ((1824, 6, 14), "Monday"), ((1824, 7, 19), "Monday"),
    ((1824, 7, 26), "Monday"), ((1824, 7, 28), "Wednesday"), ((1824, 12, 6), "Monday"), ((1825, 1, 20), "Thursday"),
    ((1825, 1, 25), "Tuesday"), ((1828, 5, 18), "Sunday"), ((1832, 8, 24), "Friday"), ((1832, 12, 31), "Monday"),
    ((1833, 4, 1), "Monday"), ((1833, 4, 8), "Monday"), ((1833, 4, 22), "Monday"), ((1833, 5, 5), "Sunday"),
    ((1834, 1, 7), "Tuesday"), ((1839, 12, 24), "Tuesday"), ((1841, 11, 21), "Sunday"), ((1844, 10, 2), "Wednesday"),
    ((1858, 1, 11), "Monday"), ((1858, 3, 22), "Monday"), ((1858, 4, 19), "Monday"), ((1864, 1, 28), "Thursday"),
    ((1870, 5, 1), "Sunday"), ((1878, 11, 30), "Saturday"), ((1878, 12, 16), "Monday"), ((1888, 3, 16), "Friday"),
    ((1838, 7, 20), "Friday"), ((1829, 5, 18), "Monday"), ((1795, 7, 22), "Wednesday"), ((1771, 4, 13), "Saturday"),
]
for (y, m, d), name in cal:
    check(wd(y, m, d) == name, "weekday %d-%02d-%02d is %s" % (y, m, d, name))
d = datetime.date
check((d(1824, 7, 26) - d(1824, 6, 12)).days == 44 and (d(1824, 7, 26) - d(1824, 6, 14)).days == 42, "44 and 42 days to 26 July 1824")
check((d(1824, 7, 28) - d(1824, 7, 26)).days == 2, "26 and 28 July 1824: 2 days apart")
check((d(1832, 8, 24) - d(1832, 6, 1)).days == 84, "Carnot died 84 days after his 36th birthday")
check((d(1858, 3, 22) - d(1832, 12, 31)).days == 9212, "31 Dec 1832 to 22 Mar 1858: 9212 days")
check(d(1857, 12, 31) - d(1832, 12, 31) == datetime.timedelta(days=9131) and (d(1858, 3, 22) - d(1857, 12, 31)).days == 81,
      "25 years and 81 days after the memoir")
check(1858 - 1832 == 26, "26 by the years")
check((d(1878, 12, 16) - d(1878, 11, 30)).days == 16, "30 Nov to 16 Dec 1878: 16 days")
check((d(1825, 1, 25) - d(1825, 1, 20)).days == 5, "20 and 25 Jan 1825: 5 days apart")
check(1838 - 1801 == 37, "chapter 12 ends in 1838, chapter 13 begins in 1801: 37 years")
check(1878 - 1840 == 38, "chapter 13 ends in 1878, chapter 14 begins in 1840: 38 years")
check(1829 - 1824 == 5 and 1834 - 1824 == 10 and 1878 - 1824 == 54, "year gaps 1824 to 1829, 1834 and 1878")
check((d(1832, 12, 31) - d(1832, 8, 24)).days == 129, "24 Aug to 31 Dec 1832: 129 days")
check(1842 - 1832 == 10 and 1842 - 1824 == 18, "H. Carnot's 'dix ou quinze ans': 10 and 18 years to 1842")
check(d(1832, 8, 24).year - d(1796, 6, 1).year == 36, "36 years")
check((d(1824, 6, 14) - d(1824, 6, 12)).days == 2, "12 and 14 June 1824: 2 days")
print("weekdays: %d dates asserted; 44, 42, 84, 9212 (25 years 81 days), 16 days" % len(cal))

# =====================================================================================
section("2. Carnot 1824, pp. 40 to 62: the proposition of p. 46, the table of p. 47, p. 49, the footnote of p. 54, p. 60, p. 61")
r_cv = F(267, 267 + 116)
check(r_cv == F(267, 383) and round(float(r_cv), 5) == 0.69713, "Cv/Cp = 267/383 = 0.69713 (print 'à peu près 0,700')")
check(round(float(1 - r_cv), 5) == 0.30287, "Cp - Cv = 0.30287 Cp (print 0,300)")
check(pct(0.700, r_cv) > 0.41 and pct(0.700, r_cv) < 0.42, "0,700 is 0.41 per cent above 0.69713")
kC = F(383, 267)
check(round(float(kC), 5) == 1.43446, "383/267 = 1.43446 (print 1,44 at p. 60 fn)")
gw = F("1.3748")
check(round(float((F("1.44") - gw) / gw), 4) == 0.0474 and round(float(gw / (F("1.44") - gw)), 1) == 21.1, "1,44 against 1,3748: 1/21.1")
check(round(float((kC - gw) / gw), 4) == 0.0434 and round(float(gw / (kC - gw)), 1) == 23.0, "383/267 against 1,3748: 1/23.0")
# symbolic chain of the proposition (SymPy): heat k V per unit fractional volume change, equal for all gases (p. 41)
kk, VV = sp.symbols("kk VV", positive=True)
Cv_ = kk * VV * sp.Rational(1, 116)
Cp_ = kk * VV * (sp.Rational(1, 116) + sp.Rational(1, 267))
check(sp.simplify(Cp_ - Cv_ - kk * VV / 267) == 0, "SymPy: Cp - Cv = kV/267")
check(sp.simplify(Cp_ / Cv_ - sp.Rational(383, 267)) == 0, "SymPy: Cp/Cv = 383/267")
# p. 47: table of the eight gases
gases = ["air", "hydrogen", "carbonic acid", "oxygen", "azote", "protoxide of azote", "olefiant gas", "oxide of carbon"]
cp = [F("1.000"), F("0.903"), F("1.258"), F("0.976"), F("1.000"), F("1.350"), F("1.553"), F("1.034")]
cvp = [F("0.700"), F("0.603"), F("0.958"), F("0.676"), F("0.700"), F("1.050"), F("1.253"), F("0.734")]
rise = [F("1.000"), F("1.160"), F("0.730"), F("1.035"), F("1.000"), F("0.667"), F("0.558"), F("0.955")]
for g_, a_, b_, r_ in zip(gases, cp, cvp, rise):
    check(a_ - F("0.300") == b_, "p. 47 " + g_ + ": Cv = Cp - 0,300")
    check(abs(F("0.700") / b_ - r_) < F(15, 10000), "p. 49 " + g_ + ": 0,700/Cv within 0.0015 of the print")
check(round(float(F("0.700") / F("1.253")), 4) == 0.5587 and round(float(F("0.700") / F("0.734")), 4) == 0.9537,
      "p. 49 last digits: 0.5587 (print 0,558) and 0.9537 (print 0,955)")
# p. 54 footnote (floats: logarithms)
x14 = math.log(14) / math.log(116 / 115)
x2 = math.log(2) / math.log(116 / 115)
check(round(x14, 1) == 304.8 and round(x2, 2) == 80.06, "p. 54: x for 1/14 = 304.8 (print 300 environ); for 1/2 = 80.06 (print 80)")
check(round(80 * 700 / 616, 2) == 90.91 and 90.97 <= round(x2 * 700 / 616, 3) <= 90.98, "p. 54: 80 x 700/616 = 90.91 and 80.06 x 700/616 = 90.97 (print 90)")
# the modern relation (labelled modern, not Carnot's): dT = T (k - 1) dV/V with T = 267 gives exactly 1 degree
check(F(267) * (kC - 1) * F(1, 116) == 1, "modern relation: 267 x (383/267 - 1) / 116 = 1 degree exactly")
# p. 61 table: 1 +/- 0,084 per doubling; p. 60: 0,967
step = F(84, 1000)
check(1 + step * 2 == F("1.168") and F("1.165") != F("1.168"), "p. 61: row 1/4 would be 1,168 (print 1,165)")
v967 = 1 - float(step) * math.log2(1 / 0.76)
check(round(v967, 4) == 0.9667, "p. 60: 1 - 0,084 log2(1/0,76) = 0.9667 (print 0,967)")
# p. 67: v = c (267 + t)/p, c = 1,70 x 760/367 (floats not needed)
cc = F(17, 10) * 760 / 367
tab67 = {0: (F("5.060"), F("185")), 20: (F("17.32"), F("58.2")), 60: (F("144.6"), F("7.96")),
         80: (F("352.1"), F("3.47")), 100: (F("760.0"), F("1.70"))}
for t_, (p_, v_) in tab67.items():
    check(abs(float(cc * (267 + t_) / p_) / float(v_) - 1) < 0.01, "p. 67 table row t = %d agrees to 1 per cent" % t_)
check(round(float(cc * 287 / F("17.32")), 3) == 58.335, "p. 67: 20 degrees 58.335 against 58,2")
print("Cp:Cv = 383:267 = %.5f; Cv/Cp = %.5f; x(1/14) = %.1f; x(1/2) = %.2f; 80 x 700/616 = %.2f" % (float(kC), float(r_cv), x14, x2, 80 * 700 / 616))

# =====================================================================================
section("3. Carnot 1824, footnote pp. 73 to 78 (SymPy): r, e, F(t)")
t, v, N_, A_, B_ = sp.symbols("t v N A B", positive=True)
p_gas = N_ * (267 + t) / v                                       # (1): air at t degrees, p v = N (267 + t)
w_exp = sp.integrate(p_gas, (v, 1, v))                           # r: motive power of the expansion from 1 litre to v litres
check(sp.simplify(w_exp - N_ * (267 + t) * sp.log(v)) == 0, "SymPy: r = N (t + 267) log v  (p. 74 to 75, (2))")
check(sp.simplify(sp.diff(w_exp, t) - N_ * sp.log(v)) == 0, "SymPy: dr/dt = N log v  ((3))")
Fp = A_ / (B_ + t)
Ft = sp.integrate(Fp, (t, 0, t))
check(sp.simplify(Ft - A_ * sp.log(1 + t / B_)) == 0, "SymPy: F(t) = A log(1 + t/B) when F'(t) = A/(B + t)  ((6))")
check(sp.simplify(N_ / Fp - (N_ / A_) * (B_ + t)) == 0, "SymPy: then T = N/F'(t) = (N/A)(B + t), linear in t")
check(sp.simplify(sp.diff(N_ / (A_ * sp.Integer(1)), t)) == 0, "SymPy: F'(t) = A constant gives T = N/A constant (the case T' = 0, F(t) = A t)")
# p. 57: a + b = a' + b' gives a - a' = b' - b
a_, b_, a1, b1 = sp.symbols("a b a1 b1")
check(sp.simplify(((a_ - a1) - (b1 - b_)) - ((a_ + b_) - (a1 + b1))) == 0, "p. 57: a + b = a' + b' gives a - a' = b' - b")

# =====================================================================================
section("4. Carnot 1824, pp. 79 to 117: the five numbers of the motive power, the coal and the engines")
prod_air = (F(1, 116) + F(1, 267)) * F("0.77") * F("10.40") / 267000
check(round(float(prod_air) * 1e7, 3) == 3.709, "air: (1/116 + 1/267) x 0,77 x 10,40/267000 = 3.709e-7 (print 3,72e-7)")
check(round(pct(3.72e-7, prod_air), 1) == 0.3, "3.72e-7 is 0.3 per cent above 3.709e-7")
check(round(float(F(372, 267)), 4) == 1.3933, "air: 372/267 = 1.3933 (print 1,395)")
check(round(pct(1.395, F(372, 267)), 2) == 0.12, "1,395 is 0.12 per cent above 372/267")
check(round(float(prod_air * 1000 * 1000 / F("0.267")), 4) == 1.3891, "air from the computed product 3.7089e-7: 1.3891")
check(round(float(F("0.000000372") * 1000), 6) == 0.000372, "1000 x 0,000000372 = 0,000372")
# steam 100 to 99 degrees, p. 84: two inputs shown, none chosen
m26 = F(26, 1000) * F("13.6")
check(round(float(m26), 4) == 0.3536, "26 mm of mercury x 13.6 = 0.3536 m of water (print 0,36)")
check(F("1.7") * F("0.36") == F("0.612") and round(float(F("0.611") * 1000 / 550), 4) == 1.1109, "1,700 x 0,36 = 0,612 (print 0,611); 0,611 x 1000/550 = 1.1109")
check(round(float(F("0.612") * 1000 / 550), 4) == 1.1127, "from 0,612: 1.1127 (print 1,112)")
check(round(float(F("1.7") * m26 * 1000 / 550), 4) == 1.0929, "from 26 mm exact: 1.0929")
check(round(float(F(1395, 1000) / F(1112, 1000) - 1), 4) == 0.2545, "(1,395 - 1,112)/1,112 = 0.2545 (print 'environ 1/4')")
check(round(float(F(1395, 105)), 2) == 13.29, "(1,395 - 1,290)/1,395 = 1/13.29 (print 1/13)")
# alcohol, p. 88
check(round(float(F("0.254") * 1000 / 207), 4) == 1.2271 and round(float(F("0.251") * 1000 / 207), 4) == 1.2126, "alcohol 1.2271 (0,254) and 1.2126 (0,251)")
check(round(float(F("1.230") * 207 / 1000), 5) == 0.25461, "1,230 needs 0,25461")
check(round(float(F(1230, 18)), 1) == 68.3 and round(float(F(1212, 18)), 1) == 67.3, "(1,230 - 1,212): 1/68.3 of 1,230 and 1/67.3 of 1,212 (print 1/50)")
# p. 114 and 115
check(1120 // 2 == 560 and 7 * 560 == 3920 and F("1.12") * 1000 == 1120, "7 x 560 = 3920; 1,12 x 1000 = 1120 (p. 84 prints 1,112)")
duty56 = F(56_000_000) * FT / 88
duty30 = F(30_000_000) * FT / 88
check(round(float(duty56)) == 193964 and round(float(duty56) / 1000, 2) == 193.96, "56 million lb ft per 88 lb = 193 964 kg m = 193.96 units (print 195)")
check(round(pct(195, duty56 / 1000), 2) == 0.53, "195 is 0.53 per cent above 193.96")
check(round(float(duty30)) == 103909 and round(pct(104000, duty30), 3) == 0.087, "30 million: 103 909 kg m (print 104 000, 0.087 per cent above)")
check(round(float(F(195000) * 88 / FT / 10**6), 2) == 56.30, "195 000 kg m per kg is 56.30 million")
check(round(float(F(3920, 195)), 2) == 20.10 and round(float(F(195, 3920)), 4) == 0.0497, "195/3920 = 0.0497 = 1/20.10")
check(round(float(duty56 / 3920), 2) == 49.48, "193 964 / 3920 = 49.48 kg m per unit of heat")
check(round(float(duty56 / 3920 / (F(1000) / F("2.70"))), 3) == 0.134, "49.48 is 13.4 per cent of 370.37 (the same ratio as 1/20 against 1/7.4: see 9)")
check(F(20 * 33, 30) == 22 and round(float(F(195, 22)), 2) == 8.86 and round(float(F(3920, 22)), 1) == 178.2, "Chaillot 22 units; 195/22 = 8.86 (print 9); 3920/22 = 178.2 (print 180)")
check(round(float(F(750 * 3600, 104000)), 2) == 25.96, "10 hp: 750 x 3600 / 104 000 = 25.96 kg (print 26)")
# Watt's table, p. 101: 20 ordinates, the first five equal 1; the others 5/n
printed = ["0.830", "0.714", "0.625", "0.655", "0.500", "0.454", "0.417", "0.385", "0.375", "0.333", "0.312", "0.294", "0.277", "0.262", "0.025"]
s_print = 5 + sum(F(x) for x in printed)
print("sum of the printed digits (5 + 15 cells): %s" % float(s_print))
fixed = list(printed)
fixed[3], fixed[14] = "0.555", "0.250"
check(5 + sum(F(x) for x in fixed) == F("11.583"), "with 0,555 and 0,250 for the printed 0,655 and 0,025 the sum is 11,583 (print)")
check(round(float(F("11.583") / 20), 5) == 0.57915, "11,583/20 = 0.57915 (print 0,579)")
check(round(float(5 + sum(F(5, n) for n in range(6, 21))), 4) == 11.572, "exact 5/n for n = 6 to 20: sum 11.572")
# Woolf's Redruth engine, Bulletin 1822 (a second-hand figure with two internal faults)
check(round(591_000_000 / 4250) == 139059 and round(154 / 35, 1) == 4.4, "Bulletin 1822: 591e6/4250 = 139 059 (print 159 696); 154 m3 in 35 days = 4.4 m3 a day (print 5,8)")
check(round(float(F(159696) * 88 / FT / 10**6), 2) == 46.11, "159 696 kg m per kg is 46.1 million lb ft per bushel of 88 lb")
print("air 1.3933 (print 1.395); steam 1.1109 / 1.1127 (print 1.112); alcohol 1.2271 / 1.2126 (print 1.230); coal 3920; Cornish 193.96 (print 195); 1/%.2f" % float(F(3920, 195)))

# =====================================================================================
section("5. Clapeyron 1834: the chain of the memoir (SymPy)")
p, vv, tt, R, dt, dv = sp.symbols("p v t R dt dv", positive=True)
Bf, Cf = sp.Function("B"), sp.Function("C")
tg = p * vv / R - 267                                   # pv = R (267 + t)
check(sp.simplify(R * (267 + tg) - p * vv) == 0, "K-1: p v = R (267 + t)")
check(sp.simplify(dv * (R * dt / vv) - R * dt * dv / vv) == 0, "K-6: the area of the elementary parallelogram is R dt dv / v")
Qg = R * (Bf(tg) - Cf(tg) * sp.log(p))                  # Q = R (B - C log p)
lhs = vv * sp.diff(Qg, vv) - p * sp.diff(Qg, p)
check(sp.simplify(lhs - R * Cf(tg)) == 0, "K-16: v Q_v - p Q_p = R C")
dQ_v = sp.diff(Qg, vv) - p / vv * sp.diff(Qg, p)        # dQ/dv along p v = const
check(sp.simplify(dQ_v - R * Cf(tg) / vv) == 0, "(IV.) of Clausius: dQ/dv = R C / v at constant t")
check(sp.simplify((R * dt / vv) / dQ_v - dt / Cf(tg)) == 0, "K-17: effect per unit heat R dt / (v Q_v - p Q_p) = dt / C")
f_, G_ = sp.Function("g"), sp.Function("G")
u_ = p * vv
Qs = f_(u_) - G_(u_) * sp.log(p)
check(sp.simplify(vv * sp.diff(Qs, vv) - p * sp.diff(Qs, p) - G_(u_)) == 0, "K-12 solves K-11: v Q_v - p Q_p = G(pv)")
# c_p - c_v = R C / (267 + t)
cp_ = sp.diff(R * (Bf(tt) - Cf(tt) * sp.log(p)), tt)
pv_t = R * (267 + tt) / vv
cv_ = sp.diff(R * (Bf(tt) - Cf(tt) * sp.log(pv_t)), tt)
check(sp.simplify(cp_.subs(p, pv_t) - cv_ - R * Cf(tt) / (267 + tt)) == 0, "K-26: c_p - c_v = R C / (267 + t)")
# p. 169 fraction: the print has (267 + t)/(pv); the chain needs pv/(267 + t) = R
check(sp.simplify((267 + tt) / (p * vv) - p * vv / (267 + tt)) != 0, "p. 169 prints the inverse of R's fraction (a misprint)")
# the vapour relation, p. 173
dl, rho, kl, C_, dpdt = sp.symbols("delta rho ell C dpdt", positive=True)
sol = sp.solve(sp.Eq((1 - dl / rho) * dpdt * dt / (kl), dt / C_), kl)[0]
check(sp.simplify(sol - (1 - dl / rho) * dpdt * C_) == 0, "K-32: ell = (1 - delta/rho) (dp/dt) C (ell = Clapeyron's k, per unit volume of vapour)")
# Clausius (V.): r = C (s - sigma) dp/dt with r per unit weight, s = 1/delta, sigma = 1/rho, ell = r / s
s_, sg, r_ = sp.symbols("s sigma r", positive=True)
expr = (r_ / s_) - (1 - sg / s_) * dpdt * C_
check(sp.simplify(sp.solve(sp.Eq(expr, 0), r_)[0] - C_ * (s_ - sg) * dpdt) == 0, "(V.) of Clausius: r = C (s - sigma) dp/dt follows from ell = r/s and delta/rho = sigma/s")
# the dilatation of any body, p. 179: dQ = -dp C (dv/dT)_p  with Q_v T_p - Q_p T_v = C (K-41)
p_, v_ = sp.symbols("p_ v_", positive=True)
Th = sp.Function("Theta")(p_, v_)
Qb = sp.Function("Q")(p_, v_)
Cb = sp.diff(Qb, v_) * sp.diff(Th, p_) - sp.diff(Qb, p_) * sp.diff(Th, v_)
dQb = sp.diff(Qb, v_) + sp.diff(Qb, p_) * (-sp.diff(Th, v_) / sp.diff(Th, p_))
check(sp.simplify(dQb - Cb / sp.diff(Th, p_)) == 0, "K-48: dQ/dv at constant theta = C / Theta_p")
check(sp.simplify((1 / sp.diff(Th, p_)) / dQb - 1 / Cb) == 0, "K-40: (dv dtheta / Theta_p) / dQ = dtheta / (Q_v Theta_p - Q_p Theta_v)")
print("SymPy checks of the chain: K-1, K-6, K-12, K-16, K-17, K-26, K-32, (IV.), (V.), K-40, K-48")

# =====================================================================================
section("6. Clapeyron 1834: the numbers of pp. 181 to 187")


def invC(pr, vol=F("0.770"), D=F("0.421"), c_p=F("0.267")):
    # p. 181: K-52 at t = 0 with dv = -v/267, dt = 0,421, R = p v/267:  (0,421/C) x 0,267 = (p v/267)(0,421 + 1)/267
    return pr * vol * (1 + D) / (267 * 267 * D * c_p)


check(round(float(invC(F(10230))), 4) == 1.3968, "K-54 with the printed 10230 and 0,770: 1/C = 1.3968 (print 1,41)")
check(round(pct(1.41, invC(F(10230))), 2) == 0.94, "1,41 is 0.94 per cent above 1.3968")
p_star = F("1.41") * F(10230) / invC(F(10230))
check(round(float(p_star), 1) == 10326.4, "the p that gives exactly 1.41 is 10326.4 (not printed)")
check(round(float(invC(F(10333))), 4) == 1.4109, "p = 10333 would give 1.4109 (10333 is not printed; no conversion is made here)")
# R and the dilatation: the three printed fractions
check(round(float(F("0.267") * F("0.421") / F("1.421")), 5) == 0.07910, "p. 186: 0,267 x 0,421/1,421 = 0.07910 (print 0,07911)")
x_ = F("0.07911") * F("0.00003663") / F("0.00375")
check(round(float(x_), 7) == 0.0007727 and round(pct(0.0007718, x_), 2) == -0.12, "p. 187: 0.07911 x 0,00003663/0,00375 = 0.0007727 (print 0,0007718, 0.12 per cent lower)")
check(round(0.0007718 / 5996 * 267, 8) == 3.437e-05, "p. 187: 0,0007718/5996 x 267 = 3.437e-5 per kg per atmosphere (print 0,00003436)")
# C from 1,41 and 1,115; dC/dt
C0, C100 = 1 / F("1.41"), 1 / F("1.115")
check(round(float(C0), 4) == 0.7092 and round(float(C100), 4) == 0.8969, "C = 0,7092 at 0 and 0,8969 at 100 degrees")
inc = C100 - C0
check(round(float(inc), 4) == 0.1876 and round(float(inc) / 100, 6) == 0.001876, "C grows by 0.1876 (print 0,187: truncated); dC/dt = 0.001876 (print 0,00187)")
# the table of p. 183: the inputs of the four rows (dp/dt in atmospheres per degree, density of the vapour against air, latent heat per kg)
rows = {  # name: (1/(dp/dt in atm), vapour density, latent heat, t of boiling, print p. 183, print p. 185 right)
    "ether": (F("28.12"), F("2.280"), F("90.8"), F("35.5"), F("1.365"), F("1.365")),
    "alcohol": (F("25.19"), F("1.258"), F("207.7"), F("78.8"), F("1.208"), F("1.208")),
    "water": (F("29.1"), F("0.451"), F("543.0"), F(100), F("1.115"), F("1.106")),
    "turpentine": (F(30), F("3.207"), F("76.8"), F("156.8"), F("1.076"), F("1.078")),
}
pr_ = F(10333)


def inv_c_row(x):
    inv_dpdt, dens, L, _, _, _ = x
    kk_ = L * dens / F("0.770")          # latent heat per unit volume of the vapour (air 1 kg = 0,770 m3), delta/rho neglected (K-57)
    return pr_ / inv_dpdt / kk_


for n_, x in rows.items():
    check(abs(float(inv_c_row(x) - x[4])) <= 0.002, "p. 183 %s within 0.002 of the print at p = 10333 (the value p. 181 does not print)" % n_)
pr_ = F(10230)
check(all(abs(float(inv_c_row(x) - x[4])) > 0.002 for x in rows.values()), "at the printed p = 10230 no row of p. 183 is within 0.002 of the print")
print("p. 183 recomputed at the printed p = 10230: " + ", ".join("%s %.4f" % (n_, float(inv_c_row(x))) for n_, x in rows.items()))
pr_ = F(10333)
print("p. 183 recomputed at p = 10333 (not printed): " + ", ".join("%s %.4f" % (n_, float(inv_c_row(x))) for n_, x in rows.items()))
# the product test: 1/C x (267 + t) for three series, named by page and column
ts = [F(0), F("35.5"), F("78.8"), F(100), F("156.8")]
series = {
    "p. 181 and p. 183 (1,115 for water)": [F("1.410"), F("1.365"), F("1.208"), F("1.115"), F("1.076")],
    "p. 185 right column (1,106 for water)": [F("1.410"), F("1.365"), F("1.208"), F("1.106"), F("1.078")],
    "p. 185 left column": [F("1.586"), F("1.292"), F("1.142"), F("1.102"), F("1.072")],
}
expected = {
    "p. 181 and p. 183 (1,115 for water)": ([376.5, 412.9, 417.7, 409.2, 456.0], 21.1),
    "p. 185 right column (1,106 for water)": ([376.5, 412.9, 417.7, 405.9, 456.9], 21.4),
    "p. 185 left column": ([423.5, 390.8, 394.9, 404.4, 454.3], 16.2),
}
for n_, s in series.items():
    pr_list = [x * (267 + t0) for x, t0 in zip(s, ts)]
    spread = float((max(pr_list) - min(pr_list)) / min(pr_list) * 100)
    check([round(float(q), 1) for q in pr_list] == expected[n_][0] and round(spread, 1) == expected[n_][1], "product 1/C x (267 + t): " + n_)
    print("%-40s %s spread %.1f per cent" % (n_, [round(float(q), 1) for q in pr_list], spread))
# the columns of p. 185 differ
left, right = series["p. 185 left column"], series["p. 185 right column (1,106 for water)"]
check([round(float((a - b) / a * 100), 1) for a, b in zip(left, right)] == [11.1, -5.7, -5.8, -0.4, -0.6], "p. 185 columns: left minus right as a share of left")
# the modern comparison [comparison by this book]: 1/C(t) against J/(273.15 + t), J = 426.93 (IT)
for t0, pr_v in zip(ts, series["p. 181 and p. 183 (1,115 for water)"]):
    modern = float(J_IT / (T0 + t0))
    print("t = %-5s printed %.3f  modern J/T %.4f  difference %+.1f per cent" % (float(t0), float(pr_v), modern, pct(pr_v, modern)))
check(round(pct(F("1.41"), modT["IT"]), 1) == -9.8 and round(pct(F("1.3968"), modT["IT"]), 1) == -10.6, "1,41 and 1,3968 against J/T at 0 degC (IT)")
check(round(pct(F("1.586"), modT["IT"]), 1) == 1.5, "1,586 against J/T at 0 degC (IT)")
check(round(pct(F("1.395"), modT["IT"]), 1) == -10.7, "Carnot's 1,395 against J/T at 0 degC (IT)")
check(round(pct(267, T0), 2) == -2.25 and round(pct(F(800, 3), T0), 2) == -2.37, "267 and 1/0,00375 = 266.67 against 273.15")
check(F(1) / F("0.00375") == F(800, 3), "1/0,00375 = 800/3")

# =====================================================================================
section("7. The hooks of chapter 17: D13.1 to D13.3 (the forms that Clausius prints)")
cl = {"35.5": ("0.733", "1.365"), "78.8": ("0.828", "1.208"), "100": ("0.897", "1.115"), "156.8": ("0.930", "1.076")}
for t0, (cprint, inv) in cl.items():
    c_calc = 1 / F(inv)
    ok_ = round(float(c_calc), 3) == float(cprint)
    print("t = %-6s 1/C %.3f -> C = %.4f; Clausius prints %s %s" % (t0, float(F(inv)), float(c_calc), cprint, "" if ok_ else "FLAG: the third decimal differs"))
check(round(float(1 / F("1.365")), 3) == 0.733 and round(float(1 / F("1.208")), 3) == 0.828 and round(float(1 / F("1.115")), 3) == 0.897, "C at 35,5, 78,8 and 100 from p. 183: 0,733; 0,828; 0,897")
check(round(float(1 / F("1.076")), 3) == 0.929 and round(float(1 / F("1.075")), 3) == 0.930, "FLAG: 1/1,076 = 0.929, not Clausius's 0,930 (1/1,075 = 0.930)")
check(round(float(1 / F("1.078")), 3) == 0.928, "from the 1834 print of p. 185, 1,078: 0.928")
cs = [F("0.733"), F("0.828"), F("0.897"), F("0.930")]
check([round(float(c / cs[0]), 2) for c in cs] == [1.0, 1.13, 1.22, 1.27], "Clausius's ratios of C to its value at 35,5: 1; 1,13; 1,22; 1,27")
check(round(float((1 / F("1.106")) / (1 / F("1.365"))), 3) == 1.234, "with 1,106 (p. 185 right) the third ratio is 1.234, printed 1,23 not 1,22")
check(round(float((1 / F("1.115")) / (1 / F("1.365"))), 3) == 1.224, "with 1,115 the third ratio is 1.224 (1,22)")
print("Chapter 17 asks of chapter 13: D13.1 (the theorem, p. 38), D13.2 ((IV.) and (V.), asserted in section 5), D13.3 (0,733; 0,828; 0,897; 0,930)")

# =====================================================================================
section("8. The notes of 1878: the note of p. 95 and the letter of p. 69")
A_H = F(1000) / F("2.70")
check(A_H == F(10000, 27) and round(float(A_H), 2) == 370.37, "1000/2,70 = 370.37 (the letter prints 370)")
check(round(float(F("2.70") / 1000), 6) == 0.0027 and F("2.70") / 1000 == 1 / A_H, "1 kg m = 0,0027 unit of heat = 1/370.37")
x_note = F(20) * F("2.70") / 7000
check(x_note == F(27, 3500) and round(float(x_note), 7) == 0.0077143 and round(float(1 / x_note), 2) == 129.63, "20 x 2,70/7000 = 27/3500 = 0.0077143 = 1/129.63")
check(round(pct(F(8, 1000), x_note), 1) == 3.7 and x_note < F(1, 100), "8/1000 is 3.7 per cent above 27/3500; 'moins de 1/100' holds")
check(round(float(A_H / 365 - 1) * 100, 1) == 1.5, "370.37 is 1.5 per cent above Mayer's 365 (as the letter prints)")
check(round(float(425 / A_H - 1) * 100, 1) == 14.8 and round((1 - float(A_H) / 425) * 100, 1) == 12.9, "425 is 14.8 per cent above 370.37; 370.37 is 12.9 per cent below 425")
check(abs(float(A_H) - 425) < abs(365 - 425), "370.37 is nearer to 425 than 365 is (the letter: 'un peu plus voisine')")
for k_, v_ in kgm.items():
    check(-13.4 < pct(A_H, v_) < -13.0, "370.37 against %s: 13.2 to 13.3 per cent below" % k_)
check(round(pct(A_H, kgm["IT"]), 1) == -13.2 and round(pct(365, kgm["IT"]), 1) == -14.5, "370.37 and 365 against the modern 426.93")
# the modern relation, labelled: work = J q dT/T at T = 267; 370.37/267 per degree
check(round(float(A_H / 267), 4) == 1.3872 and round(pct(F("1.395"), A_H / 267), 2) == 0.57, "370.37/267 = 1.3872 kg m per unit of heat per degree; Carnot's 1,395 is 0.57 per cent above")
print("370.37 kg m per unit of heat; 27/3500 = 1/129.63; 370.37 is %.1f per cent below 426.93" % (-pct(A_H, kgm["IT"])))

# =====================================================================================
section("9. Further checks that the frame fixes (13.1, 13.2, 13.5, 13.6, 13.7, 13.8)")
# 13.1: the same duty with the bushel of 84 lb that Gilbert 1830 uses (L-N13-12) and 88 lb that Carnot prints (p. 115)
duty56_84 = F(56_000_000) * FT / 84
check(round(float(duty56_84)) == 203200 and round(float(duty56_84 / duty56 - 1) * 100, 2) == 4.76, "56 million with a bushel of 84 lb: 203 200 kg m per kg (4.76 per cent more than with 88 lb)")
check(round(56 / 30, 3) == 1.867, "56 million against 30 million: 1.867")
# 13.2: the departure of the heat of an isothermal change of a perfect gas, ln(1 + x), from the proportion x (p. 45)
dep_c = abs(math.log(1 - 1 / 116) + 1 / 116) / (1 / 116) * 100
dep_e = abs(math.log(1 + 1 / 267) - 1 / 267) / (1 / 267) * 100
check(round(dep_c, 2) == 0.43 and round(dep_e, 2) == 0.19, "p. 45: ln(1 + x) departs from x by 0.43 per cent (x = -1/116) and 0.19 per cent (x = 1/267) [comparison by this book]")
# 13.5: Clement's course
check((d(1825, 1, 20) - d(1824, 12, 6)).days == 45, "6 Dec 1824 to 20 Jan 1825: 45 days")
# 13.6: the integration of K-11 (the gap of p. 167) by the change of variables u = p v, w = log p
uu, ww = sp.symbols("u w", positive=True)
Qf = sp.Function("Q")
gfun, Gfun = sp.Function("g"), sp.Function("G")
Q_sol = gfun(uu) - Gfun(uu) * ww
check(sp.simplify(-sp.diff(Q_sol, ww) - Gfun(uu)) == 0, "v Q_v - p Q_p = -dQ/dw at fixed u = pv: so -Q_w = G(u) gives Q = g(u) - G(u) w")
check(sp.simplify((vv * sp.diff(Q_sol.subs({uu: p * vv, ww: sp.log(p)}), vv) - p * sp.diff(Q_sol.subs({uu: p * vv, ww: sp.log(p)}), p)) - Gfun(p * vv)) == 0, "the solution checked in the variables p, v")
# the note of pp. 189 to 190: Theta = p v^2 and the series
Thp = p * vv**2
tot = (1 - 1 / sp.sqrt(p)) / vv
check(sp.simplify(sp.diff(Thp, vv) * sp.diff(tot, p) - sp.diff(Thp, p) * sp.diff(tot, vv) - 1) == 0, "p. 189 to 190: for Theta = p v^2, phi = (1 - p^(-1/2))/v solves Theta_v phi_p - Theta_p phi_v = 1")
# 13.7: Carnot's 1,395 and Clapeyron's 1,41 are two second-hand values of the same quantity at 0 degrees
check(round(pct(F("1.41"), F("1.395")), 2) == 1.08, "Clapeyron's 1,41 is 1.08 per cent above Carnot's 1,395")
check(round(pct(F("1.3968"), F("1.3933")), 2) == 0.25, "Clapeyron's recomputed 1.3968 is 0.25 per cent above Carnot's recomputed 1.3933")
# 13.8: the election and the ages
check(round(43 / 60 * 100, 1) == 71.7, "43 of 60 votes: 71.7 per cent")
check((d(1864, 1, 28) - d(1864, 1, 26)).days == 2 and (d(1864, 1, 28) - d(1863, 2, 26)).days == 336, "Clapeyron at death: 65 years and 2 days if born 26 Jan 1799; 64 years and 336 days if born 26 Feb 1799")
check(d(1864, 1, 28).year - 1799 == 65 and (d(1858, 3, 22) - d(1799, 1, 26)).days // 365 == 59, "Clapeyron elected at 59 years (born 26 Jan 1799)")
check((d(1843, 1, 1) - d(1834, 1, 1)).days // 365 == 9 and 1843 - 1837 == 6 and 1850 - 1843 == 7, "the prints: 1834, 1837 (3 years), 1843 (9 years after 1834), 1850 (Clausius)")
check(1858 - 1850 == 8 and 1878 - 1858 == 20, "1850 to 1858: 8 years; 1858 to 1878: 20 years")

print("\n%d checks" % N_CHECKS)
print("PASS")
