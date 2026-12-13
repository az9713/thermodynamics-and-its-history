# code/ch13/ep139_numbers.py -- the numbers and dates of episode 13.9 (the letter of 30 November 1878, the sitting of
# 16 December 1878, the note of p. 95 of the Extrait), checked by assertion.
# Exact arithmetic with fractions.Fraction; SymPy for the one derivation (section E); float only for percentages.
# Printed data are typed inline from the page images read by the writer of 13.9 (Carnot 1878, pp. 67 to 70, 94, 95;
# Comptes rendus 87, 1878, pp. 967 to 969; Carnot 1824, pp. 60, 82). Modern values only through
# code/ch13/ch13_modern_values.py (NIST SP 811 B.8 and B.9). Run from the book root:
#     python -X utf8 -I code/ch13/ep139_numbers.py          (prints PASS at the end)
# Sections: A dates; B the note of p. 95; C the letter against Mayer, Joule and the modern value;
# D the coal example and the print of 1824; E the reconstruction (SymPy); F "dix ou quinze ans"; G the three-ratio check.
import contextlib
import io
import os
import runpy
from datetime import date, timedelta
from fractions import Fraction as F

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def section(t):
    print("\n== " + t + " ==")


def pct(x, ref):
    return (float(x) / float(ref) - 1.0) * 100.0


def ymd(d1, d2):
    """whole years from d1 to d2, and the days left after the last anniversary"""
    y = d2.year - d1.year - ((d2.month, d2.day) < (d1.month, d1.day))
    last = date(d1.year + y, d1.month, d1.day)
    return y, (d2 - last).days


DAY = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def wd(d):
    return DAY[d.weekday()]


_b = io.StringIO()
with contextlib.redirect_stdout(_b):
    mv = runpy.run_path(os.path.join(HERE, "ch13_modern_values.py"))
check(_b.getvalue().strip().endswith("PASS"), "ch13_modern_values.py prints PASS")
kgm = mv["kgm"]
J_IT = kgm["IT"]
check(round(float(J_IT), 2) == 426.93, "the modern value of one unit of heat (kcal IT) in kgf m is 426.93")

# ------------------------------------------------------------------------------------------
section("A. dates")
letter, sitting = date(1878, 11, 30), date(1878, 12, 16)
death_sadi, election, death_cl = date(1832, 8, 24), date(1858, 3, 22), date(1864, 1, 28)
death_h = date(1888, 3, 16)
check(wd(letter) == "Saturday" and wd(sitting) == "Monday", "30 Nov 1878 is a Saturday; 16 Dec 1878 is a Monday")
check((sitting - letter).days == 16, "30 Nov to 16 Dec 1878: 16 days")
mondays = [letter + timedelta(days=i) for i in range(1, 17) if (letter + timedelta(days=i)).weekday() == 0]
check([m.isoformat() for m in mondays] == ["1878-12-02", "1878-12-09", "1878-12-16"],
      "the Mondays after the letter: 2, 9 and 16 December 1878 (the sitting is the third)")
check(ymd(death_sadi, letter) == (46, 98), "24 Aug 1832 to 30 Nov 1878: 46 years and 98 days")
dd = (letter - death_sadi).days
check(dd == 16899, "24 Aug 1832 to 30 Nov 1878: %d days" % dd)
check((letter - election).days == 7558 and ymd(election, letter) == (20, 253), "election 22 Mar 1858 to the letter: 7558 days, 20 years 253 days (as 13.8)")
check((letter - death_cl).days == 5420 and ymd(death_cl, letter) == (14, 306), "death of Clapeyron 28 Jan 1864 to the letter: 5420 days, 14 years 306 days (as 13.8)")
check(wd(death_h) == "Friday", "16 Mar 1888 is a Friday")
check(ymd(letter, death_h) == (9, 107), "30 Nov 1878 to 16 Mar 1888: 9 years and 107 days")
for b in (date(1801, 4, 6), date(1801, 10, 6)):               # BnF; Wikipedia fr (they differ)
    check(ymd(b, letter)[0] == 77, "Hippolyte Carnot is 77 years old on 30 Nov 1878, from %s" % b)
check(1878 - 1824 == 54 and 1878 - 1832 == 46 and 1878 - 1842 == 36, "year gaps 1824 to 1878, 1832 to 1878, 1842 to 1878: 54, 46, 36")
print("30 Nov 1878 (Sat) to 16 Dec 1878 (Mon): 16 days; 24 Aug 1832 to the letter: 46 y 98 d = %d days" % dd)

# ------------------------------------------------------------------------------------------
section("B. the note of p. 95 and the editor's conversion")
R = F("2.70")
H = F(1000) / R
check(H == F(10000, 27) and round(float(H), 2) == 370.37, "1000/2,70 = 10000/27 = 370.37")
check(round(float(H)) == 370, "the letter's 370 is 370.37 rounded to the unit")
check(round(pct(370, H), 2) == -0.10, "the letter's 370 is 0.10 per cent below 370.37")
check(1 / H == R / 1000 and round(float(R / 1000), 4) == 0.0027, "1 kg m is 2,70/1000 = 0,0027 unit of heat = 1/370.37")
lo, hi = F(1000) / F("2.705"), F(1000) / F("2.695")
check(round(float(lo), 2) == 369.69 and round(float(hi), 2) == 371.06, "2,70 read as 2.695 to 2.705 gives 371.06 down to 369.69 kg m")
check(round(pct(lo, H), 2) == -0.18 and round(pct(hi, H), 2) == 0.19, "the interval is 0.18 per cent below and 0.19 per cent above 370.37")
check(F("369.5") <= lo < F("370.5") and hi >= F("370.5"), "the low end of the interval rounds to 370 and the high end to 371")
rr = F(1000) / F("370.5"), F(1000) / F("369.5")                # the values of the note whose 1000/x rounds to 370: 2.69906 to 2.70636
check(round(float(rr[0]), 5) == 2.69906 and round(float(rr[1]), 5) == 2.70636, "1000/x rounds to 370 for x from 2.69906 to 2.70636")
check(max(F("2.695"), rr[0]) == rr[0] and min(F("2.705"), rr[1]) == F("2.705"), "with the print 2,70 (2.695 to 2.705) the value x lies from 2.69906 to 2.705 if the letter's 370 is a rounding of 1000/x")
x = F(20) * R / 7000
check(x == F(27, 3500) and round(float(x), 7) == 0.0077143 and round(float(1 / x), 2) == 129.63, "20 x 2,70/7000 = 27/3500 = 0.0077143 = 1/129.63")
check(F(1, 100) / x == F(35, 27) and round(float(F(1, 100) / x), 3) == 1.296, "1/100 is 1.296 times 27/3500")
check(round(pct(F(8, 1000), x), 1) == 3.7, "8/1000 is 3.7 per cent above 27/3500")
check(F(1, 2000) / x < F("0.065") and round(float(F(1, 2000) / x) * 100, 1) == 6.5, "the half-step of a rounding to 1/1000 is 6.5 per cent of 27/3500, so 8/1000 is the nearest 1/1000")
check(F(75, 10000) <= x < F(85, 10000), "27/3500 lies between 0.0075 and 0.0085, so it rounds to 8/1000")
check(x < F(1, 100), "27/3500 is less than 1/100")
check(20 * R == 54, "20 x 2,70 = 54 units of heat destroyed for 20 units of motive power")
check(F(54, 7000) == x, "54/7000 = 27/3500")
print("370.37; interval %.2f to %.2f; 27/3500 = %.7f = 1/%.2f; 8/1000 is %.1f per cent above" % (float(lo), float(hi), float(x), float(1 / x), pct(F(8, 1000), x)))

# ------------------------------------------------------------------------------------------
section("C. the letter against Mayer, Joule and the modern value")
check(round(pct(H, 365), 1) == 1.5, "370.37 is 1.5 per cent above 365")
check(F(425) / H - 1 == F(3, 20) - F(1, 400) and round(-pct(H, 425), 1) == 12.9, "425 is exactly 14.75 per cent above 370.37 (425 x 27/10000 = 1.1475); 370.37 is 12.9 per cent below 425")
check(round(-pct(365, 425), 1) == 14.1, "365 is 14.1 per cent below 425")
d_h, d_m = 425 - H, 425 - F(365)
check(round(float(d_h), 2) == 54.63 and d_m == 60, "distance to 425: 54.63 for 370.37 and 60 for 365")
check(round((1 - float(d_h / d_m)) * 100, 1) == 9.0, "the distance of 370.37 to 425 is 9.0 per cent smaller than that of 365 (1 - 54.63/60 = 8.95 per cent)")
check(abs(H - 425) < abs(F(365) - 425) and abs(lo - 425) < abs(F(365) - 425), "370.37 is nearer to 425 than 365 is, and so is the low end 369.69 of the rounding interval")
for k_, v_ in kgm.items():
    check(-13.4 < pct(H, v_) < -13.0, "370.37 against %s: 13.2 to 13.3 per cent below" % k_)
check(round(pct(H, J_IT), 1) == -13.2 and round(pct(365, J_IT), 1) == -14.5 and round(pct(425, J_IT), 2) == -0.45,
      "against 426.93: 370.37 is 13.2 below, 365 is 14.5 below, 425 is 0.45 per cent below")
check(round(float(F(1000) / J_IT), 4) == 2.3423 and round(pct(R, F(1000) / J_IT), 1) == 15.3,
      "modern: 1000/426.93 = 2.3423 units of heat per unit of motive power; 2,70 is 15.3 per cent above it")
check(round(float(20 * 1000 / J_IT), 2) == 46.85 and round(float(20 * 1000 / J_IT / 7000) * 100, 3) == 0.669,
      "modern: 20 units of motive power are 46.85 units of heat, 0.669 per cent of 7000 (the note: 54 units, 0.771 per cent)")
check(round(float(H / 267), 4) == 1.3872 and round(pct(F("1.395"), H / 267), 2) == 0.57,
      "370.37/267 = 1.3872; Carnot's 1,395 is 0.57 per cent above it")
print("370.37 vs 365: +%.1f%%; vs 425: -%.1f%%; vs 426.93: %.1f%%; 1.3872 vs 1,395: %.2f%%" % (pct(H, 365), -pct(H, 425), pct(H, J_IT), pct(F("1.395"), H / 267)))

# ------------------------------------------------------------------------------------------
section("D. the coal example and the print of 1824")
check(F(7000) / R == F(7000 * 100, 270) and round(float(F(7000) / R), 2) == 2592.59, "by the note, 7000 units of heat give at most 7000/2,70 = 2592.59 units of motive power")
check(round(float(F(3920) * R), 1) == 10584.0 and round(float(F(3920) * R / 7000), 4) == 1.512,
      "3920 units of motive power would need 3920 x 2,70 = 10 584 units of heat, 1.512 times the 7000")
check(round(float(F(3920) / (F(7000) / R)), 4) == 1.512, "3920 is 1.512 times 2592.59")
modern_max = F(7000) * J_IT / 1000
check(round(float(modern_max), 1) == 2988.5, "modern: 7000 units of heat are 2988.5 units of motive power")
check(round(float(F(3920) / modern_max - 1) * 100, 1) == 31.2, "3920 is 31.2 per cent above the modern 2988.5")
check(round(float((F(7000) / R) / modern_max) * 100, 1) == 86.8, "2592.59 is 86.8 per cent of 2988.5 (the ratio of 370.37 to 426.93)")
check(round(float(F(20, 22)), 3) == 0.909, "the note's 20 units per kg of coal is 0.909 of the 22 units of the engine of Chaillot (print of 1824, p. 117)")
x22 = F(22) * R / 7000
check(round(float(x22), 5) == 0.00849 and F(75, 10000) <= x22 < F(85, 10000), "22 units would give 0.00849, which also rounds to 8/1000: the printed '8/1000 environ' does not tell 20 and 22 apart")
x195 = F(195) * R / 7000
check(F(195) * R == F("526.5"), "195 x 2,70 = 526.5 units of heat")
check(round(float(x195) * 100, 2) == 7.52 and not x195 < F(1, 100), "195 units (the Cornish figure of 1824, p. 115) would use 7.52 per cent of 7000, not less than 1/100")
check(round(float(F(195) * 1000 / J_IT / 7000) * 100, 2) == 6.52, "modern: 195 units are 6.52 per cent of 7000 units of heat")
check(F(7000) == 7000 and F(7 * 560) == 3920, "3920 = 7 x 560 (13.3)")
print("by the note: 7000/2,70 = %.2f; 3920 needs %.0f units of heat = %.3f x 7000; modern max %.1f" % (float(F(7000) / R), float(F(3920) * R), float(F(3920) * R / 7000), float(modern_max)))

# ------------------------------------------------------------------------------------------
section("E. the reconstruction: J = N/(cp - cv) from the data of the print of 1824 (SymPy)")
# premises (Layer 2): P1 first law dQ = dU + p dV / J; P2 perfect gas, p V = N' (267 + t) per kg, dU = cv dt
Nn, cp, cv, J, k, dT, p, V, x_ = sp.symbols("N cp cv J k dT p V x", positive=True)
# step 1: at constant pressure, one kg, a rise dT: heat = cp dT ; dU = cv dT ; p dV = N dT
step1 = sp.Eq(cp * dT, cv * dT + Nn * dT / J)
Jsol = sp.solve(step1, J)[0]
check(sp.simplify(Jsol - Nn / (cp - cv)) == 0, "E1: cp dT = cv dT + N dT/J gives J = N/(cp - cv)")
# step 2: the print's 1/116 is 1/(267 (k - 1)); and x = 1/116 + 1/267 = k/(267 (k - 1))
xk = 1 / (267 * (k - 1)) + sp.Rational(1, 267)
check(sp.simplify(xk - k / (267 * (k - 1))) == 0, "E2: 1/116 + 1/267 = k/(267 (k - 1)) when 1/116 = 1/(267 (k - 1))")
# step 3: the print's work per degree per kg is N x ; the print divides by cp ; in the first-law model that ratio is J/267
ratio = Nn * xk / cp
check(sp.simplify(ratio * 267 - Nn * k / ((k - 1) * cp)) == 0, "E3: 267 x (N x / cp) = N k / ((k - 1) cp)")
# step 4: with cv = cp/k, N/(cp - cv) = N k /((k - 1) cp)
check(sp.simplify(Nn / (cp - cp / k) - Nn * k / ((k - 1) * cp)) == 0, "E4: N/(cp - cp/k) = N k / ((k - 1) cp)")
# numbers of the print
kk = F(383, 267)
check(1 / (267 * (kk - 1)) == F(1, 116), "E5: with k = 383/267 the compression that raises the temperature 1 degree is exactly 1/116")
N_air = F("0.77") * F("10.40") * 1000 / 267
check(F("0.77") * F("10.40") * 1000 == 8008 and round(float(N_air), 3) == 29.993, "E6: N = 0,77 x 10,40 x 1000 / 267 = 8008/267 = 29.993 kg m per kg per degree (p. 80)")
cp_p = F("0.267")
Ja = N_air * kk / ((kk - 1) * cp_p)
check(round(float(Ja), 2) == 370.89, "E7: J = N k / ((k - 1) cp) = 370.89 kg m per unit of heat")
check(round(float(F(1000) / Ja), 4) == 2.6962 and round(float(F(1000) / Ja), 2) == 2.70, "E8: 1000/370.89 = 2.6962, which rounds to 2,70")
prod_air = (F(1, 116) + F(1, 267)) * F("0.77") * F("10.40") / 267000          # p. 80, the unrounded product
check(round(float(prod_air) * 1e7, 3) == 3.709, "E9: the unrounded product of p. 80 is 3.709e-7")
x_unr = prod_air * 1000 * 1000 / cp_p
check(round(float(x_unr), 4) == 1.3891 and 267 * x_unr == Ja, "E10: 1000 x (product x 1000) / 0,267 = 1.3891, and 267 x 1.3891 is the same J exactly")
cands = {
    "unrounded product 1.3891 (3.709e-7)": 267 * x_unr,
    "372/267 = 1.3933 from the printed 3,72e-7": 267 * F(372, 267),
    "the printed 1,395": 267 * F("1.395"),
    "N/(0.300 x 0,267) from the table of p. 47": N_air / (F("0.300") * cp_p),
}
res = {}
for name, Jc in cands.items():
    res[name] = (round(float(Jc), 2), round(float(F(1000) / Jc), 4), "%.2f" % float(F(1000) / Jc))
    print("  %-46s J = %.3f   1000/J = %.4f   rounds to %s" % (name, float(Jc), float(F(1000) / Jc), res[name][2]))
check(res["unrounded product 1.3891 (3.709e-7)"] == (370.89, 2.6962, "2.70"), "E11: the unrounded product gives 370.89, 2.6962, 2,70")
check(res["372/267 = 1.3933 from the printed 3,72e-7"] == (372.0, 2.6882, "2.69"), "E12: 3,72e-7 gives 372.00, 2.6882, 2,69")
check(cands["the printed 1,395"] == F("372.465") and res["the printed 1,395"][1:] == (2.6848, "2.68"), "E13: the printed 1,395 gives exactly 372.465, 1000/J = 2.6848, 2,68")
check(res["N/(0.300 x 0,267) from the table of p. 47"] == (374.44, 2.6707, "2.67"), "E14: the difference 0,300 of p. 47 gives 374.44, 2.6707, 2,67")
inside = [n for n, Jc in cands.items() if lo <= Jc <= hi]
check(inside == ["unrounded product 1.3891 (3.709e-7)"], "E15: of the four values only the first lies in the interval 369.69 to 371.06")
check(round(float(hi - lo), 2) == 1.37 and round(float((hi - lo) / H) * 100, 2) == 0.37, "E16: the interval is 1.37 kg m wide, 0.37 per cent of 370.37")
vals = list(cands.values())
check(round(pct(max(vals), min(vals)), 2) == 0.96, "E16b: the four values lie within 0.96 per cent of each other (370.89 to 374.44)")
check(round(pct(Ja, H), 2) == 0.14, "E17: 370.89 is 0.14 per cent above 370.37")
check(round(pct(Ja, J_IT), 1) == -13.1, "E18: 370.89 is 13.1 per cent below 426.93")
# the reconstruction does not need the modern value; the modern N of the gas is not used here
print("J = N k/((k-1) cp) = %.2f; 1000/J = %.4f; interval %.2f to %.2f" % (float(Ja), float(F(1000) / Ja), float(lo), float(hi)))

# ------------------------------------------------------------------------------------------
section('F. "dix ou quinze ans plus tot"')
check((1842 - 10, 1842 - 15) == (1832, 1827), "F1: 10 and 15 years before 1842 are 1832 and 1827")
check((1842 - 1832, 1842 - 1824) == (10, 18), "F2: the window 1824 to 1832 is 18 to 10 years before 1842")
ok = [Y for Y in range(1820, 1860) if 1824 <= Y - 15 and Y - 10 <= 1832]
check((ok[0], ok[-1]) == (1839, 1842), "F3: both ends of 'dix ou quinze ans' fall inside 1824 to 1832 only for a year of reference from 1839 to 1842")
check(1842 - 1830 == 12 and 10 <= 12 <= 15, "F4: 1842 less 1830 (the Revolution of July, the end of the researches by the Notice) is 12 years, inside 10 to 15")
check(1843 - 10 == 1833 and 1833 > 1832, "F5: for a reference of 1843, ten years earlier is 1833, after the death")
check(1850 - 15 == 1835, "F6: for a reference of 1850, fifteen years earlier is 1835, after the death")
check(date(1830, 7, 27).year == 1830, "F7: July 1830")
print("reference year 1839 to 1842 for the whole claim; 1842 - 1832 = 10, 1842 - 1824 = 18, 1842 - 1830 = 12")

# ------------------------------------------------------------------------------------------
section("G. the printed numbers of the 1878 letter and of the 1824 print, one more time")
check(F("0.267") * 1000 == 267, "G1: 0,267 x 1000 = 267")
check(round(float(F(372, 267)), 4) == 1.3933 and round(pct(F("1.395"), F(372, 267)), 2) == 0.12, "G2: 372/267 = 1.3933 and the print's 1,395 is 0.12 per cent above")
check(round(float(F(383, 267)), 5) == 1.43446, "G3: 383/267 = 1.43446 (13.2)")
check(round(F(116, 1) / 267 * 1000) == 434, "G4: k - 1 = 116/267 = 0.434")
print("N checks: %d" % N)
print("PASS")
