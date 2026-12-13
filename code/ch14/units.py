# code/ch14/units.py -- every number that ch14/CH14-FRAME.md fixes and that is not a printed number of a source,
# checked by assertion. Exact arithmetic with fractions.Fraction where a source prints ratios; SymPy where the
# frame fixes a derivation; float (math, 15 digits) for logarithms and powers (marked). Data are typed inline from the
# step 6 reports (EVIDENCE.md Part 19 from line 50149; LEDGER.md from line 16813). The agent scripts of step 6
# (code/ch14/step6-checks/) were read for the data layout and every number was recomputed here. Modern values come only from
# code/ch14/ch14_modern_values.py (NIST SP 811 Appendix B.8 and B.9). No inference with a constant that no cited table gives is used.
# Run from ROOT:  python -X utf8 code/ch14/units.py      (prints PASS at the end)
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


def pct(x, ref):
    return (float(x) / float(ref) - 1.0) * 100.0


def section(title):
    print("\n== " + title + " ==")


# =====================================================================================
section("0. Modern values (NIST SP 811 B.8, B.9, through ch14_modern_values.py)")
_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    mv = runpy.run_path(os.path.join(HERE, "ch14_modern_values.py"))
check(_buf.getvalue().strip().endswith("PASS"), "ch14_modern_values.py prints PASS")
GN, T0, KCAL, kgm = mv["G"], mv["T0"], mv["KCAL"], mv["kgm"]
check(GN == F("9.80665") and T0 == F("273.15"), "exact NIST constants")
J_IT = kgm["IT"]
print("1 unit of heat (1 kg water, 1 degree) in kgf m: IT %.2f, th %.2f, mean %.2f" % (kgm["IT"], kgm["th"], kgm["mean"]))
print("alpha modern = 1/273.15 = %.7f; 100 alpha = %.6f" % (float(1 / T0), float(100 / T0)))
for k_, v_, lo, hi in (("0,003665", F(1, 1) / F("0.003665"), -0.12, -0.10), ("0,003670", F(1, 1) / F("0.003670"), -0.25, -0.23)):
    d_ = pct(v_, T0)
    check(lo < d_ < hi, "1/" + k_ + " against 273.15")
    print("1/%s = %.3f, %.3f per cent against 273.15" % (k_, float(v_), d_))
print("267 against 273.15: %.2f per cent; 266.67 against 273.15: %.2f per cent" % (pct(267, T0), pct(F(800, 3), T0)))
check(round(pct(267, T0), 2) == -2.25 and round(pct(F(800, 3), T0), 2) == -2.37, "267 and 266.67 against 273.15")
# Regnault's printed comparisons (ledger): 267 against 272,851 and 274,60 and 273 against 272,851
inv665 = F(1) / F("0.003665")
check(round(pct(267, inv665), 2) == -2.14, "Clapeyron 267 against 272.851: -2.14")
check(round(pct(F(1) / F("0.00364166"), inv665), 2) == 0.64 and round(float(F(1) / F("0.00364166")), 2) == 274.60, "Rankine 274.60, +0.64 per cent")
check(round(pct(273, inv665), 3) == 0.055, "Clausius 273: +0.055 per cent")
print("267 against 272.851: %.2f; Rankine 1/0,00364166 = %.2f, %.2f; Clausius 273: %.3f" % (pct(267, inv665), float(F(1) / F("0.00364166")), pct(F(1) / F("0.00364166"), inv665), pct(273, inv665)))

# =====================================================================================
section("1. Dates, weekdays and intervals (CH14-PLAN section 9; New Style)")
D = datetime.date
DATES = [
    (D(1802, 1, 31), "Sun"), (D(1810, 7, 21), "Sat"), (D(1829, 11, 30), "Mon"), (D(1830, 11, 1), "Mon"),
    (D(1839, 5, 18), "Sat"), (D(1840, 7, 6), "Mon"), (D(1840, 12, 11), "Fri"), (D(1841, 4, 12), "Mon"),
    (D(1841, 4, 21), "Wed"), (D(1841, 11, 25), "Thu"), (D(1841, 12, 13), "Mon"), (D(1843, 12, 15), "Fri"),
    (D(1844, 4, 1), "Mon"), (D(1844, 7, 22), "Mon"), (D(1844, 8, 16), "Fri"), (D(1845, 1, 20), "Mon"),
    (D(1845, 3, 3), "Mon"), (D(1845, 3, 5), "Wed"), (D(1845, 3, 15), "Sat"), (D(1845, 12, 15), "Mon"),
    (D(1847, 9, 14), "Tue"), (D(1847, 12, 20), "Mon"), (D(1853, 4, 18), "Mon"), (D(1854, 8, 14), "Mon"), (D(1856, 9, 1), "Mon"),
    (D(1858, 3, 22), "Mon"), (D(1858, 4, 19), "Mon"), (D(1864, 1, 28), "Thu"), (D(1870, 4, 4), "Mon"),
    (D(1871, 1, 19), "Thu"), (D(1877, 12, 24), "Mon"), (D(1878, 1, 19), "Sat"), (D(1878, 1, 21), "Mon"),
    (D(1878, 1, 22), "Tue"), (D(1878, 11, 30), "Sat"), (D(1878, 12, 16), "Mon"), (D(1881, 3, 14), "Mon"),
]
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for d_, w_ in DATES:
    check(WD[d_.weekday()] == w_, "weekday of %s is %s" % (d_.isoformat(), w_))
print("%d dates, every weekday asserted" % len(DATES))


def days(a, b):
    return (b - a).days


I = {
    "1840-07-06 to 1840-12-11": days(D(1840, 7, 6), D(1840, 12, 11)),
    "1840-12-11 to 1841-04-12": days(D(1840, 12, 11), D(1841, 4, 12)),
    "1841-04-12 to 1841-11-25": days(D(1841, 4, 12), D(1841, 11, 25)),
    "1841-11-25 to 1841-12-13": days(D(1841, 11, 25), D(1841, 12, 13)),
    "1841-04-12 to 1841-12-13": days(D(1841, 4, 12), D(1841, 12, 13)),
    "1841-12-13 to 1844-04-01": days(D(1841, 12, 13), D(1844, 4, 1)),
    "1844-07-22 to 1844-08-16": days(D(1844, 7, 22), D(1844, 8, 16)),
    "1844-04-01 to 1844-07-22": days(D(1844, 4, 1), D(1844, 7, 22)),
    "1845-03-03 to 1845-03-15": days(D(1845, 3, 3), D(1845, 3, 15)),
    "1845-03-15 to 1845-05-07": days(D(1845, 3, 15), D(1845, 5, 7)),
    "1845-05-07 to 1845-12-15": days(D(1845, 5, 7), D(1845, 12, 15)),
    "1844-04-01 to 1845-12-15": days(D(1844, 4, 1), D(1845, 12, 15)),
    "1845-12-15 to 1853-04-18": days(D(1845, 12, 15), D(1853, 4, 18)),
    "1856-09-01 to 1858-03-22": days(D(1856, 9, 1), D(1858, 3, 22)),
    "1858-03-22 to 1864-01-28": days(D(1858, 3, 22), D(1864, 1, 28)),
    "1871-01-19 to 1878-01-19": days(D(1871, 1, 19), D(1878, 1, 19)),
    "1878-01-19 to 1878-01-22": days(D(1878, 1, 19), D(1878, 1, 22)),
    "1878-01-19 to 1881-03-14": days(D(1878, 1, 19), D(1881, 3, 14)),
    "1840-07-06 to 1878-11-30": days(D(1840, 7, 6), D(1878, 11, 30)),
    "1858-04-19 to 1878-11-30": days(D(1858, 4, 19), D(1878, 11, 30)),
    "1878-11-30 to 1878-12-16": days(D(1878, 11, 30), D(1878, 12, 16)),
    "1839-05-18 to 1847-12-20": days(D(1839, 5, 18), D(1847, 12, 20)),
    "1810-07-21 to 1878-01-19": days(D(1810, 7, 21), D(1878, 1, 19)),
}
for k_, v_ in I.items():
    print("%s: %d days" % (k_, v_))
check(I["1841-04-12 to 1841-11-25"] == 227 and I["1841-11-25 to 1841-12-13"] == 18 and I["1841-04-12 to 1841-12-13"] == 245, "227, 18 and 245 days of 1841")
check(I["1841-04-12 to 1841-11-25"] + I["1841-11-25 to 1841-12-13"] == I["1841-04-12 to 1841-12-13"], "the 1841 intervals add")
check(I["1871-01-19 to 1878-01-19"] == 2557, "2557 days from 19 Jan. 1871 to 19 Jan. 1878")
check(I["1871-01-19 to 1878-01-19"] == 7 * 365 + 2, "2557 = 7 x 365 + 2 leap days (1872 and 1876)")
check(I["1844-07-22 to 1844-08-16"] == 25, "Izarn's series: 25 days between the two dates")
check(I["1845-03-03 to 1845-03-15"] == 12, "Thomson: 12 days from the introduction to the first day of work")
check(I["1845-03-15 to 1845-05-07"] == 53, "Thomson: 53 days to about 7 May")
check(I["1878-11-30 to 1878-12-16"] == 16, "the letter of 30 Nov. to the sitting of 16 Dec. 1878: 16 days")
check(I["1840-07-06 to 1878-11-30"] == 14026, "6 July 1840 to 30 Nov. 1878: 14026 days")
# the age of Regnault at his death: 21 July 1810 to 19 Jan. 1878 = 67 years, 5 months, 29 days
check((1878 - 1810) - 1 == 67, "Regnault died aged 67 (the 21 July birthday of 1877 passed, that of 1878 not)")
# ties of the office: Regnault in the Academy from Mon. 6 July 1840; Clapeyron from Mon. 22 Mar. 1858 to Thu. 28 Jan. 1864
check(I["1858-03-22 to 1864-01-28"] == 2138, "Regnault and Clapeyron sat together 2138 days")
print("6 July 1840 to 30 Nov. 1878: %d days = 38 years 4 months 24 days; 19 Apr. 1858 to 30 Nov. 1878: %d days" % (I["1840-07-06 to 1878-11-30"], I["1858-04-19 to 1878-11-30"]))
check(datetime.date(1878, 11, 30).year - datetime.date(1840, 7, 6).year == 38, "chapter 14 starts 38 years before the letter of 1878")

# =====================================================================================
section("2. Air: the five series and the two coefficients (memoir 1, p. 73 on the image)")
S = {1: F("1.36623"), 2: F("1.36633"), 3: F("1.36679"), 4: F("1.36650"), 5: F("1.36706")}
spread = max(S.values()) - min(S.values())
check(spread == F("0.00083"), "spread of the five means 0,00083")
mean5 = sum(S.values()) / 5
mean4 = sum(S[i] for i in (1, 2, 3, 4)) / 4
check(mean5 == F("1.366582") and mean4 == F("1.3664625"), "mean of five 1,366582; of the first four 1,3664625")
check(S[5] - mean4 == F("0.0005975"), "series 5 minus the mean of the first four: 0,0005975")
a4, a5 = (S[4] - 1) / 100, (S[5] - 1) / 100
check(a4 == F("0.003665") and a5 == F("0.0036706"), "alpha of series 4 and 5")
# the adopted numbers 0,003665 (series 4, exact) and 0,003670 (series 5 rounded to the 6th decimal: 0,0036706 -> 0,003671 or 0,003670)
check(F("0.003670") - F("0.003665") == F("0.000005"), "0,003670 - 0,003665 = 0,000005")
check(round(pct(F("0.003670"), F("0.003665")), 2) == 0.14, "the two coefficients differ by 0.14 per cent")
check(round(float(F("0.0036706")) - 0.003670, 7) == 0.0000006, "0,0036706 printed to the mean; the adopted 0,003670 is 0,0000006 below it")
print("alpha series 4 = %s, series 5 = %s (p. 66 prints 0,36706 as 100 alpha); the adopted 0,003670 is a rounding of 0,0036706 to the 6th decimal" % (a4, a5))
# Babinet's 11/30 and the memoir's other numbers
check(F(11, 30) == F("0.366666666666666666666") or abs(float(F(11, 30)) - 0.3666667) < 1e-7, "11/30 = 0,366666...")
check(round(float(F(11, 30)) * 100, 4) == 36.6667, "11/30 = 0.3667 to 4 decimals")
print("11/30 = %.7f; against 0,3665: +%.3f per cent" % (float(F(11, 30)), pct(F(11, 30), F("0.3665"))))
# Rudberg's 0,3646 and Gay-Lussac's 0,375 against 0,3665 (100 alpha)
check(round(pct(F("0.3646"), F("0.3665")), 2) == -0.52, "Rudberg 0,3646 is 0.52 per cent below 0,3665")
check(round(pct(F("0.375"), F("0.3665")), 2) == 2.32, "Gay-Lussac 0,375 is 2.32 per cent above 0,3665")
check(round(float((F("0.375") - F("0.3646")) / F("0.375")), 4) == 0.0277, "the 1841 note: (0,375 - 0,3646)/0,375 = 0,0277, about 1/36 (OCR: fraction illegible)")
# Rudberg's twelve values (Bd. 44; same set printed by Regnault p. 22) against the printed mean 0,36457
RU = [F(x) for x in ("0.3640 0.3648 0.3641 0.3648 0.3640 0.3656 0.3643 0.3648 0.3653 0.3640 0.3664 0.3645".split())]
check(len(RU) == 12, "twelve values of Rudberg")
mruber = sum(RU) / 12
check(round(float(mruber), 6) == 0.364717, "Rudberg's twelve values average 0,364717")
check(round(float(mruber) - 0.36457, 5) == 0.00015, "printed mean 0,36457 is 0,00015 below")
# Dalton (Regnault p. 23, via Rudberg): 1000 parts of air at 55 F become 1321 at 212 F, +4 for the glass = 1325; 100 alpha from V(55) = V0 (1 + x 23/180), V(212) = V0 (1 + x)
xx = sp.symbols("x")
solD = sp.solve(sp.Eq((1 + xx) / (1 + xx * sp.Rational(23, 180)), sp.Rational(1325, 1000)), xx)[0]
check(round(float(solD), 5) == 0.39124, "Dalton's proportion 1325/1000 over 55 to 212 F gives 100 alpha = 0,39124 (the ledger: 0,39125; Regnault prints 0,392)")
print("Dalton: 100 alpha = %.5f from the proportion; Regnault prints 0,392; Rudberg 0,3912" % float(solD))
check(round(pct(F("0.392"), F("0.39124")), 2) == 0.19, "0,392 is 0.19 per cent above the proportion's 0,39124")
# Magnus: 0,366508 x 1,00075 = 0,366783 (boiling point correction)
check(round(0.366508 * 1.00075, 6) == 0.366783, "Magnus 0,366508 x 1,00075 = 0,366783")
print("Magnus: air 0,366508, hydrogen 0,365659, CO2 0,369087, SO2 0,385618 (OCR); against air: %.2f, %.2f, %.2f per cent" % (pct(F("0.365659"), F("0.366508")), pct(F("0.369087"), F("0.366508")), pct(F("0.385618"), F("0.366508"))))
check(round(pct(F("0.365659"), F("0.366508")), 2) == -0.23 and round(pct(F("0.369087"), F("0.366508")), 2) == 0.70 and round(pct(F("0.385618"), F("0.366508")), 1) == 5.2, "Magnus: H2 -0.23, CO2 +0.70, SO2 +5.2 per cent")
# Magnus and Regnault on 1/alpha
check(round(float(F(1) / F("0.366508") * 100), 2) == 272.85, "Magnus 0,366508 gives 1/alpha = 272.85")
# the sensitivity of the series 4 mean to e = 0.1 mm of vapour pressure (error_check.py): 0,367 mm of 760 = 0,00048
check(round(0.1 * 3.67, 3) == 0.367 and round(0.367 / 760, 5) == 0.00048, "e = 0,1 mm adds 0,367 mm = 0,00048 of 760")
# SymPy: alpha from constant volume: p = p0 (1 + alpha t); from free expansion: v = v0 (1 + alpha t)
al, t_, R_ = sp.symbols("alpha t R", positive=True)
sol = sp.solve(sp.Eq(R_, 1 + al * t_), al)[0]
check(sp.simplify(sol - (R_ - 1) / t_) == 0, "alpha = (R - 1)/t from R = 1 + alpha t")
check(sol.subs({R_: sp.Rational(13665, 10000), t_: 100}) == sp.Rational(3665, 1000000), "R = 1,3665 at t = 100 gives alpha = 0,003665")
check(sol.subs({R_: sp.Rational(136706, 100000), t_: 100}) == sp.Rational(36706, 10000000), "R = 1,36706 at t = 100 gives alpha = 0,0036706")

# =====================================================================================
section("3. Instruments: the litre of air, mercury, thermometers (memoirs 2 to 5)")
m_air, V_l = F("12.7781"), F("9.881086")
litre = m_air / V_l
check(round(float(litre), 6) == 1.293188 or round(float(litre), 5) == 1.29319, "12,7781 / 9,881086 = 1,29319 (print 1,293187)")
print("12,7781 / 9,881086 = %.7f" % float(litre))
check(close(litre, F("1.293187"), 2e-6), "the litre of air agrees with 1,293187 to 2e-6")
check(round(float(F("12.77827") / V_l), 6) == 1.293205 or abs(float(F("12.77827") / V_l) - 1.293205) < 2e-6, "the mean of the nine weights 12,77827 gives 1,293205 (flag A16)")
BA = F("1.299541")
check(round(pct(F("1.293187"), BA), 2) == -0.49, "1,293187 is 0.49 per cent below Biot and Arago's 1,299541")
hg = [F("13.59599"), F("13.59578"), F("13.59602")]
check(sum(hg) / 3 == F("13.59593"), "mean of the three mercury densities 13,59593")
check(round(pct(F("13.59593"), F("13.588597")), 3) == 0.054, "13,59593 is 0.054 per cent above Biot and Arago's 13,588597")
print("mercury: 13,59593 against 13,588597: %+.3f per cent" % pct(F("13.59593"), F("13.588597")))
d100 = F("0.018153")
check(round(float(1 / (d100 / 100)), 1) == 5508.7 or round(float(1 / (d100 / 100)), 0) == 5509, "delta 100 = 0,018153 is the mean 1/5509 per degree")
check(round(pct(F(5550, 1), F(5509, 1)), 2) == 0.74, "1/5550 against 1/5509: 0.74 per cent in the denominator")
print("1/5509 vs 1/5550: denominators differ by %.2f per cent" % pct(F(5550), F(5509)))
# thermometer: R (volume ratio of the air thermometer) = 1 + alpha T; a different alpha changes T by the ratio of the alphas
T_dp, a_dp, a_r = F("292.70"), F("0.00375"), F("0.003665")
check(round(float(a_dp * T_dp), 6) == 1.097625, "Dulong and Petit: 0,00375 x 292,70 = 1,097625")
T_new = a_dp * T_dp / a_r
check(round(float(T_new), 3) == 299.488, "the same ratio read with 0,003665: 299.488 degrees")
T_rounded = F("1.0976") / a_r
check(round(float(T_rounded), 2) == 299.48, "with the column rounded to 1,0976: 299.48 (the air report's number)")
print("DP ratio 1.097625; with 0,003665: %.3f (unrounded), %.3f (from 1,0976)" % (float(T_new), float(T_rounded)))
check(F(300) - T_dp == F("7.30"), "7,30 = 300 - 292,70")
check(round(float(F(300) - F("294.61")), 2) == 5.39 and round(float(F(300) - F("298.95")), 2) == 1.05, "crystal 5,39 and glass no. 5 1,05")
check(round(float(F(300) - T_new), 2) == 0.51 and round(float(F(300) - T_rounded), 2) == 0.52, "difference with 0,003665: 0,51 (unrounded), 0,52 (from 1,0976)")
check(round(pct(a_dp, a_r), 2) == 2.32, "0,00375 is 2.32 per cent above 0,003665: the factor by which each reading changes")
check(round(float(T_new / T_dp), 5) == 1.02319, "the readings change by the factor 1,02319")
# memoir 4 p. 239: glass no. 5 at 300 reads 298,95 air degrees; the corrected D&P 299,49: 0,54 above
check(round(float(T_new - F("298.95")), 2) == 0.54, "corrected Dulong and Petit 299,488 is 0,54 above glass no. 5 (298,95)")

# =====================================================================================
section("4. The laboratory, 1843 to 1845 (days, atmospheres)")
check(28 * 760 == 21280, "28 atmospheres of 760 mm = 21280 mm")
check(round(20926.40 / 760, 3) == 27.535, "20926,40 mm = 27,535 atmospheres of 760 mm")
check(round((28 - 20926.40 / 760) * 760, 2) == 353.6, "28 atm is 353,60 mm above the top row of the table")
print("20926,40 mm = %.4f atm; 28 atm = %d mm" % (20926.40 / 760, 28 * 760))
print("1 Apr. 1844 to 15 Dec. 1845: %d days" % I["1844-04-01 to 1845-12-15"])

# =====================================================================================
section("5. Memoir 9: Watt's table, the laws, the formula; memoir 10: the heat of water")
# Watt's table of 1781 as copied by Regnault (p. 639): cold water 17500 grains; recomputed x = 17500 * rise / weight + t_final
WT = [  # (t cold, vapour grains, t final, rise, sum F printed, sum C printed)
    (F("43.5"), F("760"), F("89.5"), F("46.5"), F("1159.5"), F("626.5")),
    (F("44.5"), F("708"), F("86.5"), F("42.5"), F("1136.9"), F("613.7")),
    (F("44.5"), F("899"), F("98.0"), F("54.0"), F("1149.1"), F("620.4")),
    (F("44.5"), F("467.5"), F("73.5"), F("29.5"), F("1175.6"), F("637.1")),
    (F("44.5"), F("369"), F("67.25"), F("23.0"), F("1158.0"), F("625.2")),
    (F("47.5"), F("642"), F("87.0"), F("40.0"), F("1177.3"), F("636.0")),
    (F("49.0"), F("588.5"), F("84.5"), F("36.0"), F("1155.0"), F("623.6")),
    (F("47.0"), F("675"), F("87.5"), F("41.0"), F("1150.5"), F("622.3")),
    (F("45.0"), F("680.5"), F("86.5"), F("42.0"), F("1166.5"), F("630.1")),
    (F("45.0"), F("664.25"), F("85.5"), F("41.0"), F("1165.7"), F("629.8")),
    (F("45.0"), F("975"), F("102.0"), F("57.5"), F("1134.0"), F("612.9")),
]
CDIFF = []
exp_diff = [F("0.7"), F("0.1"), F("0.1"), F("2.2"), F("0"), F("0"), F("0"), F("0"), F("0.1"), F("0"), F("0.1")]
for i_, (tc, w, tf, rise, sF, sC) in enumerate(WT, 1):
    x_ = F(17500) * rise / w + tf
    check(abs(float(x_ - sF) - float(exp_diff[i_ - 1])) <= 0.06, "Watt table row %d: recomputed minus printed = %s (got %.2f)" % (i_, exp_diff[i_ - 1], float(x_ - sF)))
    CDIFF.append(float((sF - 32) * 5 / 9 - sC))
print("(F - 32) 5/9 minus the printed centigrade sum, rows 1 to 11:", [round(x_, 2) for x_ in CDIFF])
check([i_ + 1 for i_, x_ in enumerate(CDIFF) if abs(x_) > 0.5] == [4, 8, 11] and round(CDIFF[3], 2) == -1.77, "the printed centigrade column differs from (F - 32) 5/9 by more than 0,5 in rows 4, 8 and 11 only (-1,77, -0,91, -0,68): flag W1; the ledger flagged row 4 only")
mF = sum(r[4] for r in WT) / 11
mC = sum(r[5] for r in WT) / 11
check(round(float(mF), 2) == 1157.10 and round(float(mC), 2) == 625.24, "means of the printed sums: 1157,10 F and 625,24 C")
check(round(float((F("1175.6") - 32) * 5 / 9), 1) == 635.3 and round(float((F("1178.8") - 32) * 5 / 9), 1) == 637.1, "row 4: 1175,6 gives 635,3 C; 637,1 C needs 1178,8 F")
check(round(float((F(1172) - 32) * 5 / 9), 2) == 633.33 and 960 + 212 == 1172, "Watt's adopted 1172 (960 + 212) = 633,33 C (print 633,3)")
check(F("1160.2") - F("1159.5") == F("0.7"), "row 1: recomputed 1160,2 is 0,7 above the printed 1159,5")
# memoir 9: the formula lambda = A + B T fitted to 637 at 100 and 666 at 195
Ts = sp.symbols("T")
A_, B_ = sp.symbols("A B")
solAB = sp.solve([sp.Eq(A_ + 100 * B_, 637), sp.Eq(A_ + 195 * B_, 666)], [A_, B_])
check(solAB[B_] == sp.Rational(29, 95) and solAB[A_] == sp.Rational(637) - 100 * sp.Rational(29, 95), "B = 29/95, A = 637 - 100 B")
print("exact: B = 29/95 = %.5f, A = %.4f; printed A = 606,5 and B = 0,305" % (float(solAB[B_]), float(solAB[A_])))
check(round(float(solAB[B_]), 5) == 0.30526 and round(float(solAB[A_]), 3) == 606.474, "B = 0,30526, A = 606,474")
lam = lambda T: F("606.5") + F("0.305") * T
check(lam(100) == F("637.0") and lam(195) == F("665.975"), "606,5 + 0,305 T gives 637,0 and 665,975")
check(lam(10) == F("609.55") and lam(63) == F("625.715"), "at 10: 609,55 (print 609,6 in the text, 609,5 in the table); at 63: 625,715 (print 625,2 in the column, 625 in the text)")
check(round(float(F("625.715") - F("625.2")), 3) == 0.515, "625,715 - 625,2 = 0,515")
# Watt's law and Southern's law
check(666 - 637 == 29 and round(29 / 637 * 100, 1) == 4.6, "Watt's law fails by +29 units, 4.6 per cent of 637")
check(637 - 100 == 537 and 666 - 195 == 471 and 471 - 537 == -66, "Southern's law: total minus T is 537 and 471, change -66")
print("Watt's law: +%d = %.2f per cent of 637; Southern's: %d to %d, change %d" % (29, 29 / 637 * 100, 537, 471, -66))
# the latent heat at 100 degrees
check(F("637.0") - F("100.5") == F("536.5"), "latent heat at 100 degrees 536,5 = 637,0 - 100,5")
# memoir 10: Q = T + A T^2 + B T^3 through Q(100) = 100,5 and Q(200) = 203,2
A2, B2 = sp.symbols("A2 B2")
Tq = sp.symbols("T")
solq = sp.solve([sp.Eq(100 + A2 * 100**2 + B2 * 100**3, sp.Rational(1005, 10)), sp.Eq(200 + A2 * 200**2 + B2 * 200**3, sp.Rational(2032, 10))], [A2, B2])
check(solq[A2] == sp.Rational(2, 100000) and solq[B2] == sp.Rational(3, 10000000), "A = 0,00002 and B = 0,0000003 exactly")
Q = Tq + sp.Rational(2, 100000) * Tq**2 + sp.Rational(3, 10000000) * Tq**3
c_ = sp.diff(Q, Tq)
check(sp.simplify(c_ - (1 + sp.Rational(4, 100000) * Tq + sp.Rational(9, 10000000) * Tq**2)) == 0, "dQ/dT = 1 + 0,00004 T + 0,0000009 T^2")
check(Q.subs(Tq, 100) == sp.Rational(1005, 10) and Q.subs(Tq, 200) == sp.Rational(2032, 10), "Q(100) = 100,5 and Q(200) = 203,2")
check(c_.subs(Tq, 0) == 1 and c_.subs(Tq, 100) == sp.Rational(1013, 1000) and c_.subs(Tq, 200) == sp.Rational(1044, 1000), "c = 1,0000; 1,0130; 1,0440 at 0, 100, 200")
check(round(float(Q.subs(Tq, 230)), 3) == 234.708 and round(float(c_.subs(Tq, 230)), 4) == 1.0568, "Q(230) = 234,708 and c(230) = 1,0568")
check(round(float(Q.subs(Tq, 10)), 3) == 10.002 and round(float(c_.subs(Tq, 10)), 4) == 1.0005, "Q(10) = 10,002 and c(10) = 1,0005")
check(round(float(Q.subs(Tq, 70)), 3) == 70.201 and round(float(Q.subs(Tq, 60)), 3) == 60.137 and round(float(Q.subs(Tq, 80)), 3) == 80.282, "Q(60), Q(70), Q(80) = 60,137; 70,201; 80,282 (print 70,210: transposed digits)")
print("Q(70) from the formula %.3f against the printed 70,210" % float(Q.subs(Tq, 70)))
check(round(float(sp.Rational(1005, 10) / 100), 3) == 1.005 and round(float(sp.Rational(2032, 10) / 200), 3) == 1.016, "mean specific heat 1,005 between 0 and 100 and 1,016 between 0 and 200")
check(F("606.5") + 0 == F("606.5") and lam(230) == F("676.65"), "lambda(230) = 676,65 (the table prints 676,6)")
# latent heat column (5) of the table of memoir 10: lambda - Q: 606,5 at 0; 599,5 at 10; 536,5 at 100; 464,3 at 200; 441,9 at 230
Qf = lambda T: F(T) + F(2, 100000) * F(T)**2 + F(3, 10000000) * F(T)**3
for T_, ref_ in ((0, F("606.5")), (10, F("599.5")), (100, F("536.5")), (200, F("464.3")), (230, F("441.9"))):
    check(abs(float(lam(T_) - Qf(T_) - ref_)) <= 0.06, "latent heat at %d: lambda - Q = %.3f (print %s)" % (T_, float(lam(T_) - Qf(T_)), ref_))
print("latent heat lambda - Q: 0: %.2f, 10: %.2f, 100: %.2f, 200: %.2f, 230: %.2f" % tuple(float(lam(T_) - Qf(T_)) for T_ in (0, 10, 100, 200, 230)))
# the mean of Table I: 636,67 (extremes 635,6 and 638,4); the formula at the mean T
check(round(637.0 - 636.67, 2) == 0.33, "Table I mean 636,67 is 0,33 below 637,0")
# memoir 10, group means of c at T near 110 and 186
check(round(1.01569 - 1.00539, 4) == 0.0103, "rise of the group means of c from T = 110 to 186: 0,0103")
check(round(1.0130 - 1.0000, 4) == 0.013 and round(1.0440 - 1.0130, 4) == 0.031, "c rises by 0,013 from 0 to 100 and by 0,031 from 100 to 200 (formula)")

# =====================================================================================
section("6. Memoir 8: the formulas (E), (D), (H), the table, and the older numbers")
lg = math.log10


def FD(t):   # (D) 0 to 100 degrees: log F = a + b alpha^t - c beta^t
    a = 4.7384380
    la, lb = 0.006865036, lg(1) - 1.8659661     # log alpha; log b = 2,1340339 (bar 2)
    lbeta, lc = -0.0032751, 0.6116485              # log beta = 1,9967249 (bar 1); log c
    return 10 ** (a + 10 ** lb * 10 ** (la * t) - 10 ** lc * 10 ** (lbeta * t))


def FE(t):   # (E) -32 to 0 degrees: F = a + b alpha^x, x = t + 32
    a, lb, la = -0.08038, -0.3975276, 0.0333980    # log b = 1,6024724 (bar 1); log alpha
    return a + 10 ** lb * 10 ** (la * (t + 32))


def FH(T):   # (H) 100 to 230 degrees, air thermometer: log F = a - b alpha^x - c beta^x, x = T + 20
    a = 6.2640348
    la, lbeta = -0.005950708, -0.001656138          # log alpha = 1,994049292; log beta = 1,998343862 (bar 1)
    lb, lc = 0.1397743, 0.6924351
    x = T + 20
    return 10 ** (a - 10 ** lb * 10 ** (la * x) - 10 ** lc * 10 ** (lbeta * x))


for t_, f_ in ((0, 4.60), (25, 23.55), (50, 91.98), (75, 288.50), (100, 760.00)):
    check(abs(FD(t_) / f_ - 1) < 2e-4, "(D) reproduces its data point (%d; %.2f): %.3f" % (t_, f_, FD(t_)))
for t_, f_ in ((-32, 0.32), (-16, 1.29), (0, 4.60)):
    check(abs(FE(t_) - f_) < 0.012, "(E) reproduces its data point (%d; %.2f): %.4f" % (t_, f_, FE(t_)))
for T_, f_ in ((-20, 0.91), (40, 54.91), (100, 760.00), (160, 4651.60), (220, 17390.0)):
    check(abs(FH(T_) / f_ - 1) < 3e-4, "(H) reproduces its data point (%d; %.2f): %.3f" % (T_, f_, FH(T_)))
print("(D) at 0, 25, 50, 75, 100:", [round(FD(t_), 3) for t_ in (0, 25, 50, 75, 100)])
print("(E) at -32, -16, 0:", [round(FE(t_), 4) for t_ in (-32, -16, 0)])
print("(H) at -20, 40, 100, 160, 220:", [round(FH(T_), 3) for T_ in (-20, 40, 100, 160, 220)])
for T_, mm_ in ((100, 760.000), (224, 18746.07), (225, 19097.04), (230, 20926.40)):
    check(abs(FH(T_) - mm_) <= 0.04 * max(1.0, 1.0), "(H) against the printed table at %d: %.3f against %.2f" % (T_, FH(T_), mm_))
    print("T = %d: (H) %.3f, table %.2f, difference %+.3f mm" % (T_, FH(T_), mm_, FH(T_) - mm_))
check(abs(FH(230) / 760 - 27.535) < 5e-4, "(H) at 230 degrees is 27,535 atmospheres")
check(round(18746.07 / 760, 3) == 24.666 and round(19097.04 / 760, 3) == 25.128, "mm/760 at 224 and 225: 24,666 and 25,128 (the ledger prints 24,663 and 25,125: flag; re-read p. 626)")
check(round(18746.07 / 760 - 24.663, 3) == 0.003 and round(19097.04 / 760 - 25.125, 3) == 0.003, "the two atmosphere cells differ from mm/760 by 0,003")
# Dalton: 30 inches of mercury at 25,4 mm per inch against Regnault's 760,000 mm
check(F(30) * F("25.4") == F("762.0") and round(float(F("762.0") / 760 - 1) * 100, 2) == 0.26, "Dalton 30 in = 762,0 mm, +2,0 mm = 0.26 per cent against 760,000")
# Dulong and Arago: F = (1 + 0.7153 u)^5 atmospheres, u = (T - 100)/100
def DA(T):
    return (1 + 0.7153 * (T - 100) / 100) ** 5 * 760
check(abs(DA(50) - 83.11) < 0.02 and abs(DA(0) - 1.42) < 0.02, "Dulong and Arago: 83,11 mm at 50 and 1,42 mm at 0")
print("Dulong and Arago formula: 0: %.2f, 50: %.2f, 100: %.2f mm (Regnault's table: 4,60; 91,98; 760,00)" % (DA(0), DA(50), DA(100)))
check(abs(DA(100) - 760) < 1e-9, "their formula gives 760 mm at 100 degrees by construction")
check(round((DA(0) / 4.60 - 1) * 100, 1) == -69.1 and round((DA(50) / 91.98 - 1) * 100, 1) == -9.6, "their formula against the table: -69.1 per cent at 0, -9.6 at 50")
# their point no. 30: 23,934 atmospheres at 224,15 degrees (mercury thermometer), reduced to 220,33 on the air thermometer
tab224 = FH(224.15) / 760
tab220 = FH(220.33) / 760
print("table (H) at 224,15: %.3f atm (ledger 24,735); at 220,33: %.3f atm (ledger 23,026)" % (tab224, tab220))
check(abs(tab224 - 24.735) < 0.01 and abs(tab220 - 23.026) < 0.01, "(H) at 224,15 and 220,33 gives 24,735 and 23,026 atmospheres to 0,01")
check(round((23.934 / 24.735 - 1) * 100, 2) == -3.24 and round((23.934 / 23.026 - 1) * 100, 2) == 3.94, "their 23,934 is 3.24 per cent below at 224,15 and 3.94 per cent above at 220,33")
# the three values at -10 degrees: 2,05 (curve), 2,190 (formula D), 2,093 (table: formula E)
print("at -10 degrees: (D) %.3f, (E) %.3f" % (FD(-10), FE(-10)))
check(abs(FD(-10) - 2.190) < 0.01, "(D) extended to -10 degrees gives 2,190")
check(abs(FE(-10) - 2.093) < 0.01, "(E) at -10 degrees gives 2,093")
# the slope at 100 degrees: dF/dT from (H) and its comparison with Clapeyron's 1/29,1 atmosphere per degree (chapter 13, p. 183 of the memoir)
h = 1e-4
slope = (FH(100 + h) - FH(100 - h)) / (2 * h)
print("(H): dF/dT at 100 degrees = %.4f mm per degree = %.5f atm per degree = 1/%.3f atm per degree" % (slope, slope / 760, 760 / slope))
check(26.9 < slope < 27.4, "dF/dT at 100 degrees is 27,2 mm per degree")
clap_slope = 760 / 29.1
print("Clapeyron p. 183: 1/29,1 atm per degree = %.3f mm per degree; Regnault's slope is %+.2f per cent from it" % (clap_slope, pct(slope, clap_slope)))
check(round(clap_slope, 2) == 26.12 and 3.0 < pct(slope, clap_slope) < 5.0, "(H) slope is 4 per cent above Clapeyron's 1/29,1")
# Clapeyron's row for water: L = 543,0 (print) against Regnault's 536,5 at 100 degrees
check(round(pct(F("543.0"), F("536.5")), 2) == 1.21, "Clapeyron's latent heat 543,0 is 1.21 per cent above Regnault's 536,5")
# 1/C = (dp/dt)/k with k = L d / 0,770; p in kgf per m2: 10333 kgf/m2 per atmosphere (the trial value of chapter 13)
d_vap, v_air = F("0.451"), F("0.770")
def invC(dp_atm, L, P=10333):
    return float(F(P) * dp_atm / (F(L) * d_vap / v_air))
cl1 = invC(F(1, 1) / F("29.1"), F("543.0"))
print("1/C with Clapeyron's printed slope and latent heat, P = 10333: %.4f (print 1,115)" % cl1)
check(abs(cl1 - 1.1165) < 0.0005, "chapter 13: the row of water at 10333 gives 1.1165")
rn1 = invC(slope / 760, F("536.5"))
rn2 = invC(slope / 760, F("543.0"))
rn3 = invC(F(1, 1) / F("29.1"), F("536.5"))
print("1/C with Regnault's slope (H) and Regnault's 536,5: %.4f; slope (H) and 543,0: %.4f; Clapeyron's slope and 536,5: %.4f" % (rn1, rn2, rn3))
check(round(rn1, 4) == 1.1764 and round(rn2, 4) == 1.1623 and round(rn3, 4) == 1.1300, "1/C with Regnault's slope: 1,1764 (L = 536,5), 1,1623 (L = 543,0); Clapeyron's slope with 536,5: 1,1300")
print("modern J/T at 100 degC for comparison: %.4f kg m per unit of heat per degree (IT)" % (float(J_IT) / 373.15))
check(round(float(J_IT) / 373.15, 3) == 1.144, "modern J/T at 100 degC = 1.144 (IT): the figure of chapter 13 (13.37 notes)")
# Roche's form F = a alpha^(t/(1 + m t)): at m = 0 it is a geometric progression; the chapter states the form, no constants (K), (L) read
mm_, a_, al_, t__ = sp.symbols("m a alpha t", positive=True)
Fr = a_ * al_ ** (t__ / (1 + mm_ * t__))
check(sp.simplify(Fr.subs(mm_, 0) - a_ * al_**t__) == 0, "Roche's form with m = 0 is a alpha^t")
check((t__ / (1 + mm_ * t__)).subs(t__, 0) == 0, "Roche's exponent t/(1 + m t) vanishes at t = 0, so F(0) = a")

# =====================================================================================
section("7. Memoir 6: Mariotte's law (deviations recomputed from the printed ratios)")
MT = [("air", F("1"), F("1.997828"), F("0.998914"), "-0.11"), ("air", F("1"), F("7.945696"), F("0.993212"), "-0.68"),
      ("air", F("1"), F("15.804480"), F("0.987780"), "-1.22"), ("air", F("1"), F("19.719880"), F("0.985994"), "-1.40"),
      ("nitrogen", F("1"), F("7.964112"), F("0.995514"), "-0.45"), ("nitrogen", F("1"), F("15.859712"), F("0.991232"), "-0.88"),
      ("carbon dioxide", F("1"), F("1.98292"), F("0.99146"), "-0.85"), ("carbon dioxide", F("1"), F("7.51936"), F("0.93992"), "-6.01"),
      ("carbon dioxide", F("1"), F("13.92608"), F("0.87038"), "-12.96"), ("hydrogen", F("1"), F("8.033944"), F("1.004243"), "+0.42"),
      ("hydrogen", F("1"), F("16.161632"), F("1.010102"), "+1.01")]
for g_, p0_, p1_, r_, d_ in MT:
    dev = (r_ - 1) * 100
    check(abs(float(dev) - float(d_)) < 0.006, "%s at %s m: (%s - 1) x 100 = %.3f (print %s)" % (g_, p1_, r_, float(dev), d_))
print("deviations:", [(g_, float(p1_), round(float((r_ - 1) * 100), 3)) for g_, p0_, p1_, r_, d_ in MT])
# the pressures in atmospheres of 0,76 m
check(round(float(F(1) / F("0.76")), 4) == 1.3158 and round(float(F("19.71988") / F("0.76")), 2) == 25.95, "P0 = 1 m = 1,3158 atm; 19,71988 m = 25,95 atm")
check(round(float(F("7.945696") / F("0.76")), 2) == 10.45, "7,945696 m = 10,45 atmospheres")
# with the volume ratio V0/V1 near 2 the pressure ratio is P1/P0; F of memoir 6 = (V0/V1)/(P1/P0) - 1
check(round(float(F("1.997828") - 1), 6) == 0.997828, "the pressure ratio of the first air row")
# memoir 6, Mariotte's law as a definition: r = P1 V1/(P0 V0); r < 1 means the gas is compressed more than the law gives
r_air = F("0.993212")
check(r_air < 1 and F("1.004243") > 1, "r < 1 for air, r > 1 for hydrogen")
# a sympy statement of the sign: V1/V0 = r (P0/P1) < P0/P1 if r < 1
pr_, vr_, rr_ = sp.symbols("pr vr rr", positive=True)
check(sp.solve(sp.Eq(rr_, pr_ * vr_), vr_)[0] == rr_ / pr_, "V1/V0 = r/(P1/P0)")
# the printed nitrogen table print error: 16,942920 against 16,84292 (m = 17)
check(round(16.942920 - 16.84292, 5) == 0.1, "nitrogen print error: 16,942920 against 16,84292 differ by 0,1 exactly")
# Dulong and Arago's stated limit 1/100 against 0,68 and 1,40 per cent
check(0.68 < 1.0 and 1.40 > 1.0, "0,68 per cent is below 1/100 and 1,40 per cent above it")

# =====================================================================================
section("8. c_p of air: three prints; 1853 and 1862; the fraction 1/20; the table of c_p")
cp1853 = [F("0.2377"), F("0.2379"), F("0.2376")]
cp1862 = [F("0.23771"), F("0.23741"), F("0.23751")]
check(max(cp1853) - min(cp1853) == F("0.0003"), "1853: the three c_p differ by 0,0003")
check(F("0.2379") - F("0.23741") == F("0.00049"), "1853 +10 to 100 against 1862 0 to 100: 0,00049")
check(F("0.2379") - F("0.2375") == F("0.0004") and round(pct(F("0.2379"), F("0.2375")), 2) == 0.17, "0,2379 against 0,2375: 0,0004 = 0.17 per cent")
check(round(pct(F("0.2669"), F("0.2375")), 2) == 12.38, "Delaroche and Bérard 0,2669 is 12.38 per cent above 0,2375")
joule = [F("0.2300"), F("0.2267"), F("0.2325")]
check(sum(joule) / 3 == F("0.2297333333333333333333") or round(float(sum(joule) / 3), 5) == 0.22973, "Joule's three values average 0,22973 (print 0,2296)")
check(round(pct(F("0.2296"), F("0.2375")), 2) == -3.33, "Joule 0,2296 is 3.33 per cent below 0,2375")
# heat of steam 653, 637, 619: differences 16 and 34
check(653 - 637 == 16 and 653 - 619 == 34, "653 - 637 = 16 and 653 - 619 = 34")
print("16/653 = 1/%.2f; 16/637 = 1/%.2f; 34/653 = 1/%.2f; 34/637 = 1/%.2f" % (653 / 16, 637 / 16, 653 / 34, 637 / 34))
check(round(653 / 16, 1) == 40.8 and round(637 / 16, 1) == 39.8 and round(653 / 34, 1) == 19.2 and round(637 / 34, 1) == 18.7, "the two denominators: 1/40,8 or 1/39,8; 1/19,2 or 1/18,7")
check(round(195 / 3920, 4) == 0.0497 and round(3920 / 195, 2) == 20.1, "Carnot's 195/3920 = 1/20,1 (chapter 13)")
# the weight and volume values of c_p (1862 pp. 303, 311, 313): volume value = weight value x density
CP = [("O2", "0.21751", "1.1056", "0.24049"), ("N2", "0.24380", "0.9713", "0.23680"), ("H2", "3.40900", "0.0692", "0.23590"),
      ("Cl", "0.12099", "2.4502", "0.29645"), ("Br", "0.05552", "5.4772", "0.30400"), ("NO", "0.2317", "1.0384", "0.2406"),
      ("CO", "0.2450", "0.9673", "0.2370"), ("HCl", "0.1852", "1.2596", "0.2333"), ("CO2", "0.2169", "1.5201", "0.3307"),
      ("N2O", "0.2262", "1.5241", "0.3447"), ("H2O", "0.4805", "0.6219", "0.2989"), ("SO2", "0.1544", "2.2113", "0.3414"),
      ("H2S", "0.2432", "1.1747", "0.2857"), ("CS2", "0.1569", "2.6258", "0.4122")]
for g_, w_, d_, v_ in CP:
    prod = F(w_) * F(d_)
    ok = abs(float(prod - F(v_))) <= (0.0011 if g_ == "CO2" else 0.0003)
    check(ok, "c_p volume value of %s: %s x %s = %.5f (print %s)" % (g_, w_, d_, float(prod), v_))
print("CO2: 0,2169 x 1,5201 = %.5f against the printed 0,3307 (0,3297 would agree)" % float(F("0.2169") * F("1.5201")))
check(round(float(F("0.2169") * F("1.5201")), 5) == 0.32971, "CO2 volume value computed 0,32971")

# =====================================================================================
section("9. Tome 3 (1870), p. 574: m and the equivalent E")
m_ratio = (F("330.6") / F("279.955")) ** 2
check(round(float(m_ratio), 5) == 1.39453, "(330,6/279,955)^2 = 1,39453 (print m = 1,3945)")
H_, M_, c_air, al_air = F(10333), F("1.293187"), F("0.2377"), F("0.00367")
m_pr = F("1.3945")
E_ = H_ * al_air / (M_ * c_air * (1 - 1 / m_pr))
print("E = H alpha / (M c (1 - 1/m)) = %.4f with m = 1,3945, c = 0,2377, alpha = 0,00367" % float(E_))
check(close(E_, 436.087, 0.002) and abs(float(E_) - 436.08) < 0.02, "E = 436,087 (print 436 km 08)")
E_c2375 = H_ * al_air / (M_ * F("0.2375") * (1 - 1 / m_pr))
check(round(float(E_c2375), 2) == 436.45 and round(float(E_c2375 - E_), 2) == 0.37, "with c = 0,2375: E = 436,45, +0,37 (0.08 per cent)")
check(round(pct(E_c2375, E_), 2) == 0.08, "0.08 per cent")
E_c23771 = H_ * al_air / (M_ * F("0.23771") * (1 - 1 / m_pr))
check(round(float(E_c23771), 2) == 436.07, "with c = 0,23771: E = 436,07")
E_a665 = H_ * F("0.003665") / (M_ * c_air * (1 - 1 / m_pr))
print("E with alpha = 0,003665: %.3f (%.2f per cent from 436,087); with m = 1,39453: %.3f" % (float(E_a665), pct(E_a665, E_), float(H_ * al_air / (M_ * c_air * (1 - 1 / m_ratio)))))
check(round(float(E_a665), 2) == 435.49 and round(pct(E_a665, E_), 2) == -0.14, "alpha = 0,003665 gives E = 435,49, 0.14 per cent below")
# the same number from Mayer's relation J (c_p - c_v) = R, R = p v / T = H alpha / M per kg and per degree (first law: chapter 17)
Ee, Hh, Mm, cc, mm, aa = sp.symbols("E H M c m alpha", positive=True)
R_kg = Hh * aa / Mm
cpmcv = cc * (1 - 1 / mm)
Esym = R_kg / cpmcv
check(sp.simplify(Esym - Hh * aa / (Mm * cc * (1 - 1 / mm))) == 0, "E = H alpha / (M c (1 - 1/m)) is R/(c_p - c_v) with c_v = c_p/m")
# Laplace c^2 = m P / rho with P in force units: m = c^2 rho / (P g); the print's 279,955 = sqrt(P g / rho) fixes g
g_implied = F("279.955") ** 2 * M_ / H_
print("the print's 279,955 implies g = %.4f m/s2 with H = 10333 and M = 1,293187 (this book's inference)" % float(g_implied))
check(9.80 < float(g_implied) < 9.82, "the implied g is 9,8087 m/s2")
check(round(float(g_implied), 4) == 9.8087, "g implied 9,8087")
# against the modern kgf m per unit of heat (NIST SP 811 B.8: kcal_IT / kgf)
for k_ in ("IT", "th", "mean"):
    d_ = pct(F("436.08"), kgm[k_])
    check(2.0 < d_ < 2.3, "436,08 against the modern kgf m per unit of heat (%s)" % k_)
print("436,08 against modern: IT %+.2f, th %+.2f, mean %+.2f per cent; Mayer 365 %+.2f; Joule 425 %+.2f; Carnot's 370,37 %+.2f (IT)" % (pct(F("436.08"), kgm["IT"]), pct(F("436.08"), kgm["th"]), pct(F("436.08"), kgm["mean"]), pct(365, kgm["IT"]), pct(425, kgm["IT"]), pct(F(100000, 270), kgm["IT"])))
check(round(pct(365, kgm["IT"]), 2) == -14.51 and round(pct(425, kgm["IT"]), 2) == -0.45 and round(pct(F(100000, 270), kgm["IT"]), 2) == -13.25, "Mayer 365, Joule 425 and 370,37 against the modern IT value (as chapter 13)")
check(round(float(F("436.08") - 425), 2) == 11.08 and round(float(F("436.08") - 365), 2) == 71.08, "436,08 is 11,08 above 425 and 71,08 above 365")
# m against the earlier values of k
check(round(float(F("1.3945") - F("1.3748")), 4) == 0.0197 and round(float(F("1.421") - F("1.3945")), 4) == 0.0265, "1,3945 is 0,0197 above 1,3748 and 0,0265 below 1,421")
check(round(pct(F("1.3945"), F("1.3748")), 1) == 1.4 and round(pct(F("1.421"), F("1.3945")), 1) == 1.9, "1.4 and 1.9 per cent")

# =====================================================================================
section("10. Lives: ages, the death of the son, the funeral; the join to chapter 13")
b1, d1 = D(1810, 7, 21), D(1878, 1, 19)
check(I["1810-07-21 to 1878-01-19"] == 24654, "Regnault lived 24654 days")
check(D(1878, 1, 19) - D(1871, 1, 19) == datetime.timedelta(days=2557), "2557 days to the day")
check(D(1871, 1, 19).weekday() == 3 and D(1878, 1, 19).weekday() == 5, "Thu. 19 Jan. 1871 and Sat. 19 Jan. 1878")
# Henri Regnault born 30 or 31 Oct. 1843, killed Thu. 19 Jan. 1871: age 27
for bd in (D(1843, 10, 30), D(1843, 10, 31)):
    check((D(1871, 1, 19) - bd).days in (9943, 9942), "Henri's age in days from %s" % bd.isoformat())
check((D(1871, 1, 19) - D(1843, 10, 30)).days == 9943 and (D(1871, 1, 19) - D(1843, 10, 31)).days == 9942, "Henri: 9943 or 9942 days (27 years)")
# Magnus: born 2 May 1802, died 4 or 5 Apr. 1870: 67 years
check((D(1870, 4, 4) - D(1802, 5, 2)).days == 24809, "Magnus lived 24809 days to 4 Apr. 1870 (24810 to 5 Apr.)")
print("Magnus: %d days from 2 May 1802 to 4 Apr. 1870; Regnault lived %d days" % ((D(1870, 4, 4) - D(1802, 5, 2)).days, I["1810-07-21 to 1878-01-19"]))
check(WD[D(1802, 5, 2).weekday()] == "Sun", "Magnus was born on a Sunday, 2 May 1802 (computed; the sources give no weekday)")
check(1870 - 1802 - 1 == 67, "Magnus died aged 67")
check(1878 - 1870 == 8 and 1810 - 1802 == 8, "Magnus was 8 years older than Regnault and Regnault outlived him by 8 years")
# Legrand sous-secretaire d'Etat 18 May 1839 to 20 Dec. 1847
print("Legrand's term (as printed by the record): %d days" % I["1839-05-18 to 1847-12-20"])
check(I["1839-05-18 to 1847-12-20"] == 3138, "Legrand's term of 3138 days (18 May 1839 to 20 Dec. 1847)")
# the join: chapter 13 ends 1878, chapter 14 starts 1840
check(1878 - 1840 == 38, "38 years back")
check(I["1841-12-13 to 1844-04-01"] == 840, "13 Dec. 1841 to 1 Apr. 1844: 840 days")
check(I["1845-12-15 to 1853-04-18"] == 2681, "15 Dec. 1845 to 18 Apr. 1853: 2681 days")

# =====================================================================================
section("11. Further numbers fixed by the frame (episodes 14.1 to 14.10)")
check(round(float(F(1) / F("0.003646")), 3) == 274.273, "1/0,003646 = 274.273 (Rudberg's coefficient as a temperature)")
check(round(pct(F(1) / F("0.003646"), F(1) / F("0.003665")), 2) == 0.52, "1/0,003646 is 0.52 per cent above 1/0,003665")
check(I["1840-07-06 to 1840-12-11"] + I["1840-12-11 to 1841-04-12"] == 280, "6 July 1840 to 12 Apr. 1841: 280 days")
# Rudberg's remark of 12 Apr. 1841: D&P recomputed with 0,003646 nearly agree for air and mercury thermometers
T_rud = a_dp * T_dp / F("0.003646")
check(round(float(T_rud), 2) == 301.05 and round(float(T_rud - 300), 2) == 1.05, "D&P 292,70 read with 0,003646: 301.05, 1.05 above mercury 300")
print("D&P at 300 mercury: with 0,00375 -> 292.70; with 0,003665 -> %.3f; with 0,003646 -> %.3f" % (float(T_new), float(T_rud)))
# the 1841 note: means of the legible values of the four series
means41 = [F("0.36629"), F("0.36627"), F("0.36678"), F("0.36650")]
check(sum(means41) / 4 == F("0.36646"), "mean of the four means of the 1841 note: 0,36646 ('environ 0,3665')")
check([round(float(x_ - y_) * 1e5) for x_, y_ in zip(means41, [F("0.36623"), F("0.36633"), F("0.36679"), F("0.36650")])] == [6, -6, -1, 0], "1841 means minus 1847 means, in units of 1e-5: +6, -6, -1, 0 (OCR of the note)")
check(I["1840-07-06 to 1840-12-11"] == 158 and I["1840-12-11 to 1841-04-12"] == 122, "6 July to 11 Dec. 1840: 158 days; 11 Dec. 1840 to 12 Apr. 1841: 122 days")
check(days(D(1802, 1, 31), D(1841, 4, 12)) == 14316 and days(D(1802, 1, 31), D(1840, 7, 6)) == 14036, "31 Jan. 1802 to 12 Apr. 1841: 14316 days; to 6 July 1840: 14036 days")
check(round(66 / 537 * 100, 1) == 12.3, "Southern's law: the latent heat falls from 537 to 471, by 66 = 12.3 per cent of 537")
check(days(D(1878, 1, 19), D(1878, 1, 21)) == 2, "19 Jan. to Mon. 21 Jan. 1878 (the sitting of the speeches): 2 days")
check(days(D(1853, 4, 18), D(1858, 4, 19)) == 1827, "18 Apr. 1853 to 19 Apr. 1858: 1827 days")
check(round(float(F("0.003646") * F(300) * 1), 4) == 1.0938, "0,003646 x 300 = 1,0938")
check(round(float(F("0.0065") / F("12.7781")), 7) == 0.0005087 and round(12.7781 / 0.0065) == 1966, "memoir 2: 0,0065 g on 12,7781 g = 1/1966 ('1/2000 environ')")
# the large boiler: copper, wall 5 mm, height 0,80 m, diameter 0,35 m, capacity 70 litres (print: 'environ')
vin = math.pi * 0.17 ** 2 * 0.80 * 1000
vout = math.pi * 0.175 ** 2 * 0.80 * 1000
check(round(vin, 1) == 72.6 and round(vout, 1) == 77.0, "cylinder of height 0,80 m and diameter 0,35 m: 77.0 litres outside, 72.6 litres inside the 5 mm wall; print '70 litres environ'")
# memoir 6: surface of the tube against the sphere of equal capacity
check(round(864.3 / 241.5, 3) == 3.579, "864,3 / 241,5 = 3.579 (the OCR prints 5,58)")
# memoir 11 worked example (OCR): log M + log(delta theta) - log P - log T = log c_p
lc_ = 2.8222695 + 1.0234047 - 2.1834636 - 2.2851746
check(abs(lc_ + 0.6229640) < 1e-7 and round(10 ** lc_, 5) == 0.23825, "memoir 11 p. 96 (OCR): c_p = 10^(-0,6229640) = 0,23825")
check(abs(math.log10(152.568) - 2.1834636) < 2e-7 and abs(math.log10(10.5537) - 1.0234047) < 2e-7 and abs(math.log10(192.83) - 2.2851746) < 2e-7, "the three printed logarithms agree with the numbers")
# Verdet's table of Joule and Thomson (as quoted by Regnault, tome 3 p. 679, IMG): the subtractions
check(F("22.0") - F("8.58") == F("13.42") and F("22.0") - F("11.65") == F("10.35") and F("22.0") - F("16.25") == F("5.75") and F("45.75") - F("22.0") == F("23.75") and F("39.23") - F("22.0") == F("17.23"), "Verdet's quoted tables: every subtraction agrees")
# tome 2, p. 890 (OCR): lambda at 18,21 degrees against the experiments
check(lam(F("18.21")) == F("612.05405") and round(float(F("623.18") - F("612.00")), 2) == 11.18 and round(11.18 / 623.18 * 100, 2) == 1.79, "tome 2: 606,5 + 0,305 x 18,21 = 612,054; experiment 623,18; difference from the printed 612,00 is 11,18 = 1.79 per cent of 623,18")
check(round(float(F("612.84") - F("611.53")), 2) == 1.31, "first series: formula 611,53 against experiment 612,84: 1,31")
# the three c_p of 1853 and the weights: Regnault 1862 p. 41 on Joule
check(round(float(sum(joule) / 3 - F("0.2296")), 5) == 0.00013, "Joule's mean 0,22973 is 0,00013 above the printed 0,2296")
# last sitting attended (Lapparent): Mon. 24 Dec. 1877, 26 days before the death
check(days(D(1877, 12, 24), D(1878, 1, 19)) == 26, "24 Dec. 1877 to 19 Jan. 1878: 26 days")
check(days(D(1856, 9, 1), D(1858, 3, 22)) == 567, "Biot's copy (Mon. 1 Sept. 1856) to Clapeyron's election (Mon. 22 Mar. 1858): 567 days")
check(days(D(1853, 4, 18), D(1856, 9, 1)) == 1232, "18 Apr. 1853 to 1 Sept. 1856: 1232 days")
print("Sections 1 to 11 done")

section("12. Numbers added while the frame was written")
check(I["1845-05-07 to 1845-12-15"] == 222, "about 7 May 1845 (the end of Thomson's work) to 15 Dec. 1845: 222 days")
check(days(D(1844, 4, 1), D(1844, 7, 22)) == I["1844-04-01 to 1844-07-22"] == 112, "1 Apr. to 22 July 1844: 112 days")
check(days(D(1845, 12, 15), D(1847, 9, 14)) == 638, "15 Dec. 1845 to 14 Sept. 1847 (the Moniteur): 638 days")
check(days(D(1871, 1, 19), D(1870, 4, 4)) == -290, "Magnus died 290 days before Henri was killed")
check(round((1 - 0.87038) / (1 - 0.987780), 1) == 10.6 and round(1 - 0.87038, 5) == 0.12962 and round(1 - 0.98778, 5) == 0.01222, "deviation of CO2 at 13,9 m over that of air at 15,8 m: 10.6")

print("\n%d checks" % N_CHECKS)
print("PASS")
