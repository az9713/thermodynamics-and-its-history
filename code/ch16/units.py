"""code/ch16/units.py: the checks behind CH16-FRAME.md (chapter 16, Thomson 1845 to 1851).
Run from ROOT: python -X utf8 -I code/ch16/units.py     (prints PASS and the number of checks on the last line).

Sections (the frame cites them as [units.py §n]):
  0 constants and exact conversions (SP 811 definitions only; no steam table, no fusion table, no density table)
  1 dates, weekdays and day counts
  2 the Note on p. 317 of the scale paper (Phil. Mag. 33), its units and the test of 135.7
  3 Tables I and II of the Account (CSV of step 6) and the rules of use
  4 Table I recomputed at rows 1, 11, ... 231 from Regnault's pressures and the formulas of sec. 36
  5 row 1 of Table I by hand
  6 Clausius's four C and the table of sec. 43
  7 the Fowey Consols engine and Tables A and B
  8 the table of sec. 51 (work per unit of heat by compression) and Joule's numbers
  9 Table III and the abstract of 2 Jan. 1849 (two unresolved flags)
 10 SymPy: mu, the compression formulas, the scale of 1848 and its relation to the note of 1881
 11 James Thomson 1849
 12 William Thomson 1850

Inputs that are not typed here: code/ch16/step6-checks/account/table1.csv and table2.csv (typed from the page images by the step 6
agent; every row compared by script with the running sum). The pressures of Regnault (section 4) are typed from
code/ch16/step6-checks/account/recompute_mu.py, which took them from code/ch14/step6-checks/steam/formula8_check.py (read only).
Labels: PRINT = a number printed in a source; BOOK = computed by this book from printed inputs (the frame says which).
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


def pct(a, b):
    """percent by which a is above b"""
    return (a / b - 1.0) * 100.0


# ---------------------------------------------------------------- 0
print("== 0. constants and exact conversions")
FOOT = 0.3048            # m, exact (SP 811)
INCH = 0.0254            # m, exact
POUND = 0.45359237       # kg, exact
GN = 9.80665             # m/s2, exact
LBF = POUND * GN         # N
RHO_HG_CONV = 13595.1    # kg/m3, conventional mercury (SP 811, "conventional millimeter of mercury")
MMHG = RHO_HG_CONV * GN * 0.001   # Pa
ATM = 101325.0           # Pa, exact
M2FT = 1.0 / FOOT
MMHG_LBF_FT2 = MMHG * FOOT ** 2 / LBF
ATM_LBF_FT2 = ATM * FOOT ** 2 / LBF
print("feet per metre 1/0.3048 = %.6f (the book's factor 3.2808 is this truncated; the print of 1848 has no such factor)" % M2FT)
print("1 conventional mmHg = %.6f lbf per square foot (print of 1849: 2.7896)" % MMHG_LBF_FT2)
print("1 atm = %.2f lbf per square foot (print of James Thomson: 2120)" % ATM_LBF_FT2)
check("0.1 foot", FOOT == 0.3048)
check("0.2 feet per metre", near(M2FT, 3.280840, 1e-5))
check("0.3 3.2808 is the truncation", near(3.2808, M2FT, 5e-5))
check("0.4 mmHg in lbf/ft2", near(MMHG_LBF_FT2, 2.78450, 2e-4))
check("0.5 print 2.7896 is above the conventional value", near(pct(2.7896, MMHG_LBF_FT2), 0.18, 0.02))
check("0.6 atm in lbf/ft2", near(ATM_LBF_FT2, 2116.2, 0.1))
check("0.7 print 2120 above the modern", near(pct(2120, ATM_LBF_FT2), 0.18, 0.02))
check("0.8 760 mm in inches", near(760 / 25.4, 29.9213, 1e-4))
check("0.9 print 29.92 and 29.922 are within 0.001", near(760 / 25.4, 29.92, 0.002) and near(760 / 25.4, 29.922, 0.002))
print("-100/0.366 = %.4f (print: -273 deg); 0 deg C = 273.15 K (SI): difference %.2f" % (-100 / 0.366, -100 / 0.366 + 273.15))
check("0.11 -100/.366", near(-100 / 0.366, -273.22, 0.005))
check("0.13 1.8 per degree C", F(9, 5) == F(18, 10))

# ---------------------------------------------------------------- 1
print("== 1. dates, weekdays, day counts")
D = {
    "1786-11-13": "Mon", "1815-03-06": "Mon", "1819-08-13": "Fri", "1819-08-18": "Wed", "1822-02-16": "Sat",
    "1824-06-26": "Sat", "1845-01-17": "Fri", "1845-01-31": "Fri", "1845-03-15": "Sat", "1845-05-07": "Wed",
    "1846-05-10": "Sun", "1846-05-11": "Mon", "1846-05-26": "Tue", "1846-06-20": "Sat", "1846-07-01": "Wed",
    "1846-07-06": "Mon", "1846-09-11": "Fri", "1846-10-13": "Tue", "1847-02-01": "Mon", "1847-02-05": "Fri",
    "1847-04-12": "Mon", "1847-06-11": "Fri", "1847-06-23": "Wed", "1847-07-12": "Mon", "1847-07-24": "Sat",
    "1847-08-29": "Sun", "1848-06-05": "Mon", "1848-06-27": "Tue", "1848-10-01": "Sun", "1848-12-09": "Sat",
    "1849-01-02": "Tue", "1849-01-12": "Fri", "1849-03-19": "Mon", "1849-04-30": "Mon", "1849-06-21": "Thu",
    "1849-07-25": "Wed", "1849-10-01": "Mon", "1849-10-15": "Mon", "1850-01-10": "Thu", "1850-01-14": "Mon",
    "1850-01-21": "Mon", "1850-01-31": "Thu", "1850-02-18": "Mon", "1850-08-14": "Wed", "1850-08-15": "Thu",
    "1850-09-14": "Sat", "1850-10-15": "Tue", "1851-03-15": "Sat", "1851-03-17": "Mon", "1851-06-06": "Fri",
    "1866-11-10": "Sat", "1878-01-24": "Thu", "1878-03-20": "Wed", "1878-11-30": "Sat", "1881-02-10": "Thu",
    "1881-11-04": "Fri", "1881-11-05": "Sat", "1892-02-23": "Tue", "1892-02-25": "Thu", "1907-12-17": "Tue",
    "1907-12-23": "Mon",
}
names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for s, wd in D.items():
    d = dt.date.fromisoformat(s)
    check("1 weekday of " + s + " is " + wd, names[d.weekday()] == wd)


def days(a, b):
    return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days


INT = [
    ("1848-06-05", "1878-11-30", 11135),   # the join with chapter 15: the letter of H. Carnot
    ("1878-01-24", "1878-11-30", 310),
    ("1878-03-20", "1878-11-30", 255),
    ("1845-01-17", "1848-06-05", 1235),
    ("1846-09-11", "1848-06-05", 633),
    ("1846-10-13", "1848-06-05", 601),
    ("1848-06-05", "1848-10-01", 118),
    ("1848-06-05", "1849-01-02", 211),
    ("1848-12-09", "1849-01-02", 24),
    ("1849-01-02", "1849-01-12", 10),
    ("1849-01-02", "1849-04-30", 118),
    ("1849-01-02", "1849-03-19", 76),
    ("1849-01-02", "1850-01-21", 384),
    ("1849-04-30", "1850-01-21", 266),
    ("1848-06-05", "1850-01-21", 595),
    ("1850-01-21", "1851-03-17", 420),
    ("1850-01-10", "1850-01-21", 11),
    ("1850-01-14", "1850-01-21", 7),
    ("1850-01-21", "1850-01-31", 10),
    ("1847-06-11", "1851-03-17", 1375),
    ("1849-01-02", "1851-03-17", 804),
    ("1848-06-05", "1881-11-04", 12205),
    ("1881-11-04", "1881-11-05", 1),
    ("1878-11-30", "1881-11-05", 1071),
    ("1849-01-02", "1881-11-05", 11995),
    ("1850-02-18", "1850-08-15", 178),
    ("1850-08-15", "1850-10-15", 61),
    ("1851-03-15", "1851-03-17", 2),
    ("1845-03-15", "1845-05-07", 53),
    ("1846-05-11", "1846-09-11", 123),
    ("1892-02-23", "1892-02-25", 2),
    ("1824-06-26", "1846-09-11", 8112),
    ("1824-06-26", "1848-06-05", 8745),
    ("1824-06-26", "1849-01-02", 8956),
    ("1824-06-26", "1907-12-17", 30488),
    ("1822-02-16", "1849-01-02", 9817),
    ("1815-03-06", "1849-01-02", 12356),
    ("1819-08-13", "1849-01-02", 10735),
    ("1786-11-13", "1849-01-12", 22705),
    ("1850-01-21", "1850-08-15", 206),
]
for a, b, n in INT:
    check("1 days %s to %s = %d" % (a, b, n), days(a, b) == n)
check("1 about seven weeks: 53 days is 7.6 weeks", near(53 / 7, 7.57, 0.01))
print("5 June 1848 to 30 Nov. 1878: %d days; 5 June 1848 to 2 Jan. 1849: %d; 2 Jan. 1849 to 21 Jan. 1850: %d" % (days("1848-06-05", "1878-11-30"), days("1848-06-05", "1849-01-02"), days("1849-01-02", "1850-01-21")))
# 10 May 1846 is a Sunday, 11 May a Monday (the letter of the father against Forbes's reply)
check("1 10 May 1846 Sunday and 11 May Monday", names[dt.date(1846, 5, 10).weekday()] == "Sun" and names[dt.date(1846, 5, 11).weekday()] == "Mon")
# Aug. 1850 and Oct. 1848 have no day: no weekday is claimed for them
# New Style: all dates above are Gregorian; none is before 1752.

# ---------------------------------------------------------------- 3 (read first: the tables are used by section 2)
print("== 3. Tables I and II of the Account (CSV of step 6)")
T1 = {int(r["n"]): F(r["mu"]) for r in csv.DictReader(open(os.path.join(ACC, "table1.csv")))}
T2 = {int(r["n"]): F(r["value"]) for r in csv.DictReader(open(os.path.join(ACC, "table2.csv")))}
check("3.1 Table I has 231 rows", len(T1) == 231 and sorted(T1) == list(range(1, 232)))
check("3.2 Table II has 231 rows", len(T2) == 231 and sorted(T2) == list(range(1, 232)))
check("3.3 first and last rows of Table I", T1[1] == F("4.960") and T1[231] == F("3.134"))
check("3.4 first and last rows of Table II", T2[1] == F("4.960") and T2[231] == F("885.004"))
check("3.5 Table I falls in every row", all(T1[n] > T1[n + 1] for n in range(1, 231)))
fd = [float(T1[n] - T1[n + 1]) for n in range(1, 231)]
check("3.6 first differences of Table I run 0.003 to 0.014", near(min(fd), 0.003, 1e-9) and near(max(fd), 0.014, 1e-9))
run = F(0)
bad = []
maxdiff = 0.0
for n in range(1, 232):
    run += T1[n]
    d = float(T2[n] - run)
    if abs(d) > 0.0011:
        bad.append((n, d))
    else:
        maxdiff = max(maxdiff, abs(d))
check("3.7 Table II against the running sum: three rows differ", [b[0] for b in bad] == [123, 133, 146])
check("3.8 the other 228 rows differ by at most 0.001", maxdiff <= 0.0011)
print("misprints of Table II (row, printed, running sum of Table I, difference):")
run = F(0)
for n in range(1, 232):
    run += T1[n]
    if n in (123, 133, 146):
        print("  row %d: printed %s, sum %s, difference %+.3f" % (n, float(T2[n]), float(run), float(T2[n] - run)))
check("3.9 row 123 printed 521.174, sum 521.774", T2[123] == F("521.174") and sum(T1[i] for i in range(1, 124)) == F("521.774"))
check("3.10 row 133 printed 558.051, sum 558.011", T2[133] == F("558.051") and sum(T1[i] for i in range(1, 134)) == F("558.011"))
check("3.11 row 146 printed 604.099, sum 604.149", T2[146] == F("604.099") and sum(T1[i] for i in range(1, 147)) == F("604.149"))


def mu_at(t):
    """mu at the integer temperature t: mean of rows t and t+1 (row n is the value at t = n - 1/2); t = 0 by linear extrapolation"""
    return (T1[t] + T1[t + 1]) / 2 if t >= 1 else (3 * T1[1] - T1[2]) / 2


five = [(0, 4.967), (50, 4.337), (100, 3.833), (150, 3.487), (200, 3.247)]
for t, v in five:
    check("3.12 chapter 17 value at %d" % t, near(float(mu_at(t)), v, 0.0015))
print("the five values of chapter 17 from Table I:", [round(float(mu_at(t)), 4) for t, _ in five], "vs", [v for _, v in five])
check("3.12b the values of article XV (4.969, 4.338, 3.832, 3.486, 3.248) are within 0.002 of Table I", all(near(float(mu_at(t)), v, 0.0021) for t, v in zip((0, 50, 100, 150, 200), (4.969, 4.338, 3.832, 3.486, 3.248))))
check("3.13 extrapolation to 0 deg gives 4.967 (James Thomson prints 4.97)", near(float(mu_at(0)), 4.967, 1e-9))
S, Tc = 140, 30
rows31_140 = sum(T1[i] for i in range(Tc + 1, S + 1))
check("3.14 rows 31 to 140 sum to 439.923 = II(140) - II(30)", rows31_140 == F("439.923") and T2[140] - T2[30] == rows31_140 or abs(float(T2[140] - T2[30]) - 439.923) < 0.0011)
print("II(140) = %s, II(30) = %s, II(140) - II(30) = %.3f; rows 31 to 140 sum to %.3f" % (float(T2[140]), float(T2[30]), float(T2[140] - T2[30]), float(rows31_140)))
check("3.15 II(140) is 582.98 (print: 583.0)", near(float(T2[140]), 582.98, 0.01))
check("3.16 II(30) is 143.06 (print: 143)", near(float(T2[30]), 143.06, 0.01))
r37 = float(sum(T1[i] for i in range(Tc + 1, S)))        # the rule of sec. 37 as printed: rows T+1 ... S-1
r38 = float(T2[S] - T2[Tc + 1])                          # the rule of sec. 38 as printed: value for T+1 subtracted
check("3.17 the rule of sec. 37 as printed gives 436.374", near(r37, 436.374, 0.0015))
check("3.18 the rule of sec. 38 as printed gives 435.351", near(r38, 435.351, 0.0015))
check("3.19 each printed rule is one row off", near(float(rows31_140) - r37, float(T1[140]), 0.0015) and near(float(rows31_140) - r38, float(T1[31]), 0.0015))
check("3.20 II(100) = 435.695", near(float(T2[100]), 435.695, 0.0011))
check("3.21 II(121) - II(30) = 371.39 (head of Table B: 371)", near(float(T2[121] - T2[30]), 371.39, 0.01))
check("3.22 II(131) - II(30) = 407.76 (the footnote of p. 572 says 'from 131 to 30')", near(float(T2[131] - T2[30]), 407.76, 0.01))
check("3.23 II(140) - II(30) is within 1.0 per cent of II(100) (the footnote of p. 571)", near(pct(float(T2[140] - T2[30]), float(T2[100])), 1.0, 0.1))
sample = [1, 36, 79, 100, 157, 231]
print("sample rows of Table I:", {n: float(T1[n]) for n in sample})

# ---------------------------------------------------------------- 2
print("== 2. the Note on p. 317 (Phil. Mag. 33)")
w79 = 79 * 135.7
check("2.1 79 x 135.7 = 10,720.3", near(w79, 10720.3, 1e-9))
check("2.2 printed 10,700 is 0.19 per cent below", near(pct(w79, 10700), 0.19, 0.005))
ftlb = 10700 * 3.2808
check("2.3 10,700 x 3.2808 = 35,104.6", near(ftlb, 35104.6, 0.05))
check("2.4 with the exact foot 35,105.0", near(10700 * M2FT, 35104.99, 0.05))
check("2.5 the print 35,100 is 0.013 per cent below 10,700 metre-pounds in foot-pounds", near(pct(35100, ftlb), -0.013, 0.002))
check("2.6 33,000 / 35,100 = 0.940 pound of ice per minute", near(33000 / 35100, 0.9402, 5e-4))
check("2.7 35,100 / 33,000 = 1.064 horse-power minutes", near(35100 / 33000, 1.0636, 5e-4))
print("Unit reading (BOOK, from the printed words): the unit of heat of the Note is the heat that melts one pound of ice; the unit of effect is the")
print("metre-pound; 79 x 135.7 = 10,720.3 metre-pounds; times 3.2808 feet per metre = foot-pounds. The first table (kilogramme of water, 1 degree;")
print("metre-kilogramme) has 135.7 for the first hundred rows, the same number in metre-pounds per pound of water, since the mass cancels.")
II100 = float(T2[100])
sum100 = II100 / 3.2808
print("BOOK: II(100) of 1849 = %.3f foot-pounds per thermic unit; / 3.2808 = %.3f (a number of the Account in the units of 1848; the table of 1848 is not printed)" % (II100, sum100))
check("2.8 II(100)/3.2808 = 132.80", near(sum100, 132.80, 0.01))
check("2.9 that is 2.1 per cent below the printed 135.7", near(pct(sum100, 135.7), -2.14, 0.02))
check("2.10 the step 6 tests (132.95 and 132.58) lie within 0.3 of it", near(132.95, sum100, 0.3) and near(132.58, sum100, 0.3))
check("2.11 79 x 132.80 = 10,491", near(79 * sum100, 10491, 2))
w_deg = 135.7 / 100
check("2.12 w = 1.357 metre-kilogramme per degree of the new scale (BOOK; the print has no w)", near(w_deg, 1.357, 1e-12))
check("2.13 first row of Table I in metre-kilogrammes 4.960/3.2808 = 1.5118 (step 6 test: 1.5125 at 0.5 deg)", near(4.960 / 3.2808, 1.5118, 5e-4))

# ---------------------------------------------------------------- 4
print("== 4. Table I recomputed from Regnault's pressures and the formulas of sec. 36")
pos = [4.600, 4.940, 5.302, 5.687, 6.097, 6.534, 6.998, 7.492, 8.017, 8.574, 9.165, 9.792, 10.457, 11.162, 11.908, 12.699, 13.536, 14.421, 15.357, 16.346,
       17.391, 18.495, 19.659, 20.888, 22.184, 23.550, 24.988, 26.505, 28.101, 29.782, 31.548, 33.406,
       35.359, 37.411, 39.565, 41.827, 44.201, 46.691, 49.302, 52.039, 54.906, 57.910, 61.055, 64.346, 67.790, 71.391, 75.158, 79.093, 83.204, 87.499, 91.982, 96.661,
       101.543, 106.636, 111.945, 117.478, 123.244, 129.251, 135.505, 142.015, 148.791, 155.839, 163.170,
       170.791, 178.714, 186.945, 195.496, 204.376, 213.596, 223.165, 233.093, 243.393, 254.073, 265.147, 276.624, 288.517, 300.838, 313.600, 326.811, 340.488, 354.643, 369.287, 384.435, 400.101,
       416.298, 433.041, 450.344, 468.221, 486.687, 505.759, 525.450, 545.778, 566.757, 588.406, 610.740, 633.778, 657.535, 682.029, 707.280, 733.305, 760.000]
check("4.1 101 pressures from 0 to 100 deg", len(pos) == 101 and pos[100] == 760.000)
hi = {110: 1075.370, 120: 1491.280, 130: 2030.28, 140: 2717.63, 150: 3581.23, 160: 4651.62, 170: 5961.66, 180: 7546.39, 190: 9442.70, 200: 11688.96,
      210: 14324.80, 220: 17390.36, 230: 20926.40}
la = -1 + 0.994049292
lb = -1 + 0.998343862
bH = 10 ** 0.1397743
cH = 10 ** 0.6924351
aH = 6.2640348


def Hform(t):
    return 10 ** (aH - bH * (10 ** la) ** (t + 20) - cH * (10 ** lb) ** (t + 20))


def p_mm(t):
    if t <= 100:
        return pos[t]
    return hi.get(t, Hform(t))


check("4.2 Regnault's formula reproduces 230 deg to 0.1 per cent", near(pct(Hform(230), 20926.40), 0.0, 0.1))
E = 0.00366          # the print's E (coefficient of expansion of air), BOOK name: alpha
P0 = 0.036869        # lb per cubic foot, the constant of sec. 36
C = 2.7896           # lb per sq. foot per mm
W_FT3 = 62.4         # lb per cubic foot of water (the agent's reading; not printed)


def lam(t, c3):
    return 606.5 + 0.305 * t - (t + 0.00002 * t * t + c3 * t ** 3)


def dens(t):
    return P0 * (p_mm(t) / 760) * (1 + E * 100) / (1 + E * t)


def mu_row(n, c3=3e-7):
    a, b = n - 1, n
    dp = (p_mm(b) - p_mm(a)) * C
    k = (dens(a) * lam(a, c3) + dens(b) * lam(b, c3)) / 2
    s = (dens(a) + dens(b)) / 2 / W_FT3
    return (1 - s) * dp / k


rows24 = list(range(1, 232, 10))
d3 = {n: float(T1[n]) - mu_row(n, 3e-7) for n in rows24}
d0 = {n: float(T1[n]) - mu_row(n, 0.0) for n in rows24}
worst3 = max(abs(v) for v in d3.values())
flag3 = [n for n in rows24 if abs(d3[n]) > 0.0015]
print("24 rows, cubic term 3e-7: largest |printed - recomputed| = %.4f; rows over 0.0015: %s" % (worst3, flag3))
check("4.3 largest difference over the 24 rows is 0.0048", near(worst3, 0.0048, 0.0002))
check("4.4 five rows differ by more than 0.0015: 21, 31, 81, 91, 111", flag3 == [21, 31, 81, 91, 111])
check("4.5 with the printed cubic term 0.000000, rows 121 to 231 differ by more than 0.003", all(abs(d0[n]) > 0.003 for n in rows24 if n >= 121))
check("4.6 with the printed cubic term the largest difference is 0.0272", near(max(abs(v) for v in d0.values()), 0.0272, 0.0002))
allrows = {n: float(T1[n]) - mu_row(n, 3e-7) for n in range(1, 232)}
mx = max(allrows, key=lambda n: abs(allrows[n]))
print("all 231 rows by the direct formula: largest |diff| %.4f at row %d" % (abs(allrows[mx]), mx))
check("4.7 all 231 rows: largest difference 0.0147 at row 100", near(abs(allrows[mx]), 0.0147, 0.0003) and mx == 100)
check("4.8 over the 231 rows the signed mean difference is 0.00002 and the mean absolute difference is 0.0012", near(sum(allrows.values()) / 231, 2.3e-5, 5e-6) and near(sum(abs(v) for v in allrows.values()) / 231, 0.0012, 1e-4))
lam140 = lam(140, 3e-7)
check("4.9 lambda(140) by the printed formula with 3e-7 is 507.985 (print: 508)", near(lam140, 507.985, 0.002))
check("4.10 with no cubic term lambda(140) is 508.81 (rounds to 509, not the printed 508)", near(lam(140, 0.0), 508.808, 0.002))
check("4.11 the cubic term is 0.0000003 x 140^3 = 0.823", near(3e-7 * 140 ** 3, 0.823, 0.001))

# ---------------------------------------------------------------- 5
print("== 5. row 1 of Table I by hand (4.960)")
p0m, p1m = pos[0], pos[1]
dp = (p1m - p0m) * C
l0, l1 = lam(0, 3e-7), lam(1, 3e-7)
dn0, dn1 = dens(0), dens(1)
k0, k1 = dn0 * l0, dn1 * l1
kbar = (k0 + k1) / 2
sig = (dn0 + dn1) / 2 / W_FT3
mu1 = (1 - sig) * dp / kbar
print("p(0) = %.3f mm, p(1) = %.3f mm; dp = %.5f lb per sq ft; lambda(0) = %.3f, lambda(1) = %.5f" % (p0m, p1m, dp, l0, l1))
print("density of steam at 0 deg = %.6e lb per cubic foot; k(0) = %.6e, k(1) = %.6e; sigma = %.3e; mu = %.4f" % (dn0, k0, k1, sig, mu1))
check("5.1 dp = 0.34 mm x 2.7896 = 0.9485", near(dp, 0.9485, 5e-4))
check("5.2 lambda(0) = 606.5", l0 == 606.5)
check("5.3 sigma is below 1/1700", sig < 1 / 1700)
check("5.4 mu of row 1 rounds to 4.960", round(mu1, 3) == 4.960 or near(mu1, 4.960, 0.0006))
check("5.5 1/k at 0 deg = 5.409 (first row of Table III)", near(1 / ((1 - 0) * k0) if False else 1 / k0, 5.409, 0.05))
# the footnote of p. 557: (1-sigma) is a factor below 1/1700, so mu is within 0.06 per cent of (dp/dt)/k
check("5.6 neglecting sigma changes mu by less than 0.06 per cent", abs(1 / (1 - sig) - 1) * 100 < 0.06)

# ---------------------------------------------------------------- 6
print("== 6. Clausius's four C and the table of sec. 43")
sec43 = [("air", 0.5, 4.377, 4.960, 0.383), ("ether", 35.5, 4.478, 4.510, 0.032), ("alcohol", 78.8, 3.963, 4.030, 0.071),
         ("water", 100.0, 3.658, 3.837, 0.179), ("turpentine", 156.8, 3.530, 3.449, -0.081)]
for nm, t, o, r, d in sec43:
    print("  %-10s t=%5.1f  other %.3f  Regnault column %.3f  printed difference %+.3f  arithmetic %+.3f" % (nm, t, o, r, d, r - o))
check("6.1 air: 4.960 - 4.377 = 0.583, print .383", near(4.960 - 4.377, 0.583, 1e-9) and 0.383 != round(4.960 - 4.377, 3))
check("6.2 air: 4.960 - 4.577 = 0.383", near(4.960 - 4.577, 0.383, 1e-9))
check("6.3 Carnot's 1.395 x 3.2808 = 4.577", near(1.395 * 3.2808, 4.577, 0.0005))
check("6.4 ether, water, turpentine differences follow", near(4.510 - 4.478, 0.032, 1e-9) and near(3.837 - 3.658, 0.179, 1e-9) and near(3.449 - 3.530, -0.081, 1e-9))
check("6.5 alcohol: 4.030 - 3.963 = 0.067, print .071", near(4.030 - 3.963, 0.067, 1e-9))
check("6.6 row 1 of Table I is 4.960, row 36 is 4.510, row 100 is 3.837", T1[1] == F("4.960") and T1[36] == F("4.510") and T1[100] == F("3.837"))
check("6.7 the alcohol value 4.030 is not a row of Table I (row 79 is 4.028, row 80 is %s)" % float(T1[80]), T1[79] == F("4.028") and F("4.030") not in (T1[79], T1[80]))
clausius = [(35.5, 0.728, 4.510, 0.7275), (78.8, 0.814, 4.030, 0.8141), (100.0, 0.855, 3.837, 0.8550), (156.8, 0.952, 3.449, 0.9512)]
for t, c, m, v in clausius:
    calc = 3.2808 / m
    print("  t=%5.1f  3.2808/%.3f = %.4f (Clausius %.3f, difference %+.4f)" % (t, m, calc, c, calc - c))
    check("6.8 C at %.1f: 3.2808/mu = %.4f" % (t, v), near(calc, v, 0.00006))
    check("6.9 within 0.0009 of Clausius at %.1f" % t, abs(calc - c) <= 0.0009)
check("6.10 the largest difference is 0.0008 (at 156.8: computed below the print)", near(max(abs(3.2808 / m - c) for _, c, m, _ in clausius), 0.0008, 0.0001))
cl_clap = [(0.733, 4.478), (0.828, 3.963), (0.897, 3.658), (0.930, 3.530)]
for c, m in cl_clap:
    check("6.11 C nach Clapeyron 3.2808/%.3f" % m, abs(3.2808 / m - c) <= 0.0007)
ratios = [1.0, 0.728 / 0.728, 0.855 / 0.728]
check("6.12 Clausius's third ratio 0.855/0.728 = 1.1745 prints 1.17", near(0.855 / 0.728, 1.1745, 5e-4))
mu_i = lambda t: float(T1[int(t + 0.5)] * (1 - F(t + 0.5 - int(t + 0.5)).limit_denominator(1000)) + T1[int(t + 0.5) + 1] * F(t + 0.5 - int(t + 0.5)).limit_denominator(1000))
check("6.13 C at 78.8 from the interpolated Table I would be 0.8151, not 0.814", near(3.2808 / mu_i(78.8), 0.8151, 0.0004))
check("6.14 C at 100 from the interpolated Table I would be 0.8559, not 0.855", near(3.2808 / mu_i(100.0), 0.8559, 0.0005))

# ---------------------------------------------------------------- 7
print("== 7. the Fowey Consols engine (sec. 57, p. 571) and Tables A and B")
step1 = 125089000 / 94
step2 = 1330734 / 8.5
check("7.1 125,089,000 / 94 = 1,330,734", near(step1, 1330734.04, 0.01))
check("7.2 1,330,734 / 8.5 = 156,556.9 (print 156,556: truncated)", near(step2, 156556.94, 0.01) and int(step2) == 156556)
check("7.3 508 + (140 - 30) = 618", 508 + (140 - 30) == 618)
check("7.4 156,556 / 618 = 253.3", near(156556 / 618, 253.33, 0.01))
duty = float(T2[140] - T2[30])
check("7.5 253 / 440 = 57.5 per cent", near(253 / 440 * 100, 57.5, 0.01))
check("7.6 253.33 / 439.923 = 57.58 per cent", near(156556 / 618 / duty * 100, 57.58, 0.01))
check("7.7 the Proceedings: 283 / 439 = 64.5 per cent", near(283 / 439 * 100, 64.46, 0.01))
check("7.8 the Proceedings: 1,488,000 / 8.5 = 175,059 and / 618 = 283.3", near(1488000 / 8.5, 175058.8, 0.5) and near(175000 / 618, 283.2, 0.1))
check("7.9 125,089,000 / 84 = 1,489,155 (Proceedings 1,488,000: the agent's reading of the divisor)", near(125089000 / 84, 1489155, 1))
check("7.10 the same engine at the duty 377: 57.5 x 440 / 377 = 67.1", near(57.5 * 440 / 377, 67.1, 0.05) and near(253 / 377 * 100, 67.1, 0.05))
check("7.11 253 = .1820 x 1390 and 377.1 = .2713 x 1390 (note of 15 Mar. 1851)", near(0.1820 * 1390, 253.0, 0.05) and near(0.2713 * 1390, 377.1, 0.05))
check("7.12 772 x 1.8 = 1389.6 (the 1390 of 1851)", near(772 * 1.8, 1389.6, 1e-9) and round(772 * 1.8, -1) == 1390)
check("7.13 377.1 / 1390 = .2713 and 253 / 1390 = .1820", near(377.1 / 1390, 0.2713, 5e-5) and near(253 / 1390, 0.1820, 5e-5))
# the other engines
check("7.15 Taylor: 98,000,000 / 94 = 1,042,553; / 8.5 = 122,653; / 618 = 198.47 (text 198.3, Table A 198.4)", near(98e6 / 94, 1042553, 1) and near(98e6 / 94 / 8.5, 122653, 1) and near(98e6 / 94 / 8.5 / 618, 198.47, 0.01))
check("7.16 Taylor: .784 x 253 = 198.35", near(0.784 * 253, 198.35, 0.01) and near(98 / 125.089, 0.7834, 1e-3))
check("7.17 French: 30,000 x 3.2809 = 98,427 and /618 = 159.3", near(30000 * 3.2809, 98427, 0.5) and near(98427 / 618, 159.27, 0.01))
check("7.18 English: 60 x 33,000 / 3.5 = 565,714; /7 = 80,816; 80,814 / 618 = 130.77 (text 130.7, Table A 130.8)", near(1980000 / 3.5, 565714.3, 0.1) and near(80814 / 618, 130.77, 0.01))
check("7.19 Cornish average: 55e6 / 94 / 8.5 = 68,836; / 618 = 111.39 (Table A 111.3)", near(55e6 / 94 / 8.5, 68836, 1) and near(68836 / 618, 111.39, 0.01))
check("7.20 Lancashire: 165,000 / 7 = 23,571; /618 = 38.14; 38.1 / 440 = 8.66 per cent (Table A 8.6)", near(165000 / 7, 23571.4, 0.1) and near(38.1 / 440 * 100, 8.66, 0.01))
check("7.21 Glasgow: 495,000 / 7 = 70,714 (print 70,710); / 618 = 114.4; /440 = 26.0 per cent", near(495000 / 7, 70714.3, 0.1) and near(114.4 / 440 * 100, 26.0, 0.05))
lam121 = lam(121, 3e-7)
check("7.22 Table B: lambda(121) + 91 = 612.58 (print 614)", near(lam121 + 91, 612.58, 0.01))
check("7.23 Table B: 98,427 / 614 = 160.3 and 160.3 / 371 = 43.2 per cent", near(98427 / 614, 160.30, 0.01) and near(160.3 / 371 * 100, 43.2, 0.05))
check("7.24 Table B: 114.4 / 371 = 30.84 per cent (print 30.7)", near(114.4 / 371 * 100, 30.84, 0.01))
check("7.26 the footnote p. 571: 440 against II(100) = 435.7 is 1.0 per cent", near(pct(440, II100), 0.99, 0.02))
check("7.27 the ratio of the Proceedings (283/439) to the print (253/440) is 1.12", near((283 / 439) / (253 / 440), 1.121, 0.002))

# ---------------------------------------------------------------- 8
print("== 8. the table of sec. 51 (p. 568) and Joule's numbers")
pr = [1357.1, 1368.7, 1379.0, 1388.0, 1395.7, 1401.8, 1406.7, 1412.0, 1417.6, 1424.0, 1430.6, 1438.2, 1446.4, 1455.8, 1465.3, 1475.8, 1489.2, 1499.0,
      1511.3, 1523.5, 1536.5, 1550.2, 1564.0, 1577.8]
cmp = []
for i, v in enumerate(pr):
    t = 10 * i
    a = float(mu_at(t)) * (1 + E * t) / E
    cmp.append((t, v, a))
within = [c for c in cmp if abs(c[1] - c[2]) <= 0.25]
print("24 values; within 0.25 foot-pound of the recomputation: %d; outside: %s" % (len(within), [(c[0], c[1], round(c[2], 1)) for c in cmp if abs(c[1] - c[2]) > 0.25]))
check("8.1 23 of 24 rows agree within 0.25 foot-pound", len(within) == 23)
r160 = [c for c in cmp if c[0] == 160][0]
check("8.2 row 160: printed 1489.2, computed 1487.0", r160[1] == 1489.2 and near(r160[2], 1487.0, 0.1))
check("8.3 first differences of the printed column at 150 to 170: 10.5, 13.4, 9.8, 12.3 (uneven)", [round(pr[i + 1] - pr[i], 1) for i in (14, 15, 16, 17)] == [10.5, 13.4, 9.8, 12.3])
check("8.4 value at 0 deg: mu(0)/.00366 = 1357.1", near(float(mu_at(0)) / E, 1357.1, 0.1))
check("8.5 the column runs from 1357.1 to 1577.8: ratio 1.163", near(1577.8 / 1357.1, 1.1626, 5e-4))
check("8.6 Joule's 820, 814, 760 times 1.8: 1476, 1465.2, 1368", near(820 * 1.8, 1476, 1e-9) and near(814 * 1.8, 1465.2, 1e-9) and near(760 * 1.8, 1368, 1e-9))
check("8.7 the range 'between 1369 and 1379' is the rows 10 and 20 deg", pr[1] == 1368.7 and pr[2] == 1379.0)
lo = [float(mu_at(10 * i)) * (1 + 10 * i / 273) * 273 - float(mu_at(10 * i)) * (1 + E * 10 * i) / E for i in range(24)]
print("E = 1/273 minus E = .00366: smallest %.2f, largest %.2f" % (min(lo), max(lo)))
check("8.9 E = 1/273 gives smaller values in every row (BOOK)", all(x < 0 for x in lo))
# (15.303): Joule's 772 and 838 in the units of the table of chapter 15 (cited, asserted as a guard only)
check("8.10 (15.303) guard: 772 x 0.54864 = 423.55", near(772 * FOOT * 1.8, 423.5, 0.1))
check("8.11 the work per thermic unit of Table II: 435.695 / 100 = 4.357 foot-pounds per degree", near(II100 / 100, 4.357, 5e-4))

# ---------------------------------------------------------------- 9
print("== 9. Table III (p. 563) and the abstract of 2 Jan. 1849 (flags, not resolved)")
T3 = [(0, 1269, 5.409, 12.832), (10, 639.6, 2.847, 25.567), (20, 337.3, 1.571, 48.514), (30, 185.5, .9062, 88.007), (40, 105.9, .5442, 153.167), (50, 62.62, .3392, 256.595),
      (60, 38.19, .2188, 415.070), (70, 21.94, .1456, 650.240), (80, 15.38, .09962, 989.318), (90, 10.09, .06994, 1465.80), (100, 6.744, .05026, 2120.11),
      (110, 4.578, .03688, 2999.87), (120, 3.141, .02758, 4160.10), (130, 2.176, .02098, 5663.70), (140, 1.519, .01625, 7581.15), (150, 1.058, .01271, 9990.26),
      (160, .7369, .01010, 12976.2), (170, .5085, .008116, 16630.7), (180, .3454, .006592, 21051.5), (190, .2267, .005406, 26341.5), (200, .1409, .004472, 32607.7),
      (210, .0784, .003729, 39960.7), (220, .3310, .003130, 48512.4), (230, 0, .002643, 58376.6)]
dev = []
for t, xp, co, pp in T3:
    d = dens(t)
    k = d * lam(t, 3e-7)
    c = (1 - d / W_FT3) / k
    dev.append((t, pct(co, c), pp, p_mm(t) * C))
print("coefficient column: printed against (1 - sigma)/k computed, per cent:", [(t, round(v, 1)) for t, v, _, _ in dev if t in (0, 50, 100, 150, 200, 230)])
check("9.1 the first coefficient is 5.409 and recomputes to it", near(1 / (dens(0) * lam(0, 3e-7)), 5.409, 0.02))
below = [(t, v) for t, v, _, _ in dev if t >= 100]
check("9.2 for t >= 100 the printed coefficient is below the formula in every row", all(v < 0 for _, v in below))
worstIII = min(below, key=lambda x: x[1])
print("largest shortfall: %.1f per cent at %d deg" % (worstIII[1], worstIII[0]))
check("9.3 the largest shortfall is 10.98 per cent of the formula at 230 deg (the formula is 12.3 per cent above the print)", worstIII[0] == 230 and near(abs(worstIII[1]), 10.98, 0.05) and near((1 / (1 + worstIII[1] / 100) - 1) * 100, 12.3, 0.05))
check("9.4 the pressure column agrees with 2.7896 x mm within 0.08 per cent", all(abs(pct(pp, pc)) < 0.08 for _, _, pp, pc in dev if pp))
check("9.5 x' at 220 deg is printed 0.3310 after 0.0784 at 210 deg (a rise): flag", 0.3310 > 0.0784)
# the abstract of 2 Jan. 1849 (Proc. RSE 2, p. 203, IMG)
ab = [(1, 5.12), (20, 4.85), (40, 4.57), (60, 4.31), (80, 4.09), (100, 3.90), (120, 3.73), (140, 3.60), (160, 3.48), (180, 3.37), (200, 3.30), (220, 3.23), (230, 3.19)]
rat = [(n, pct(v, float(T1[n]))) for n, v in ab]
print("abstract against Table I, per cent:", [(n, round(r, 1)) for n, r in rat])
check("9.6 the abstract is above Table I in all 13 rows", all(r > 0 for _, r in rat))
check("9.7 by 1.0 to 3.2 per cent", near(min(r for _, r in rat), 1.0, 0.1) and near(max(r for _, r in rat), 3.2, 0.1))
check("9.8 row 1: 5.12 against 4.960 is 3.2 per cent", near(pct(5.12, 4.960), 3.23, 0.01))
sums20 = [(1, 20, 99.8), (21, 40, 94.2), (41, 60, 88.8), (61, 80, 83.9), (81, 100, 79.7)]
for a, b, v in sums20:
    s = float(sum(T1[i] for i in range(a, b + 1)))
    check("9.9 sum of rows %d to %d: abstract %.1f, Table I %.2f" % (a, b, v, s), v > s)
check("9.9b the five sums exceed Table I by 3.14, 2.63, 2.05, 1.60, 1.28", all(near(v - float(sum(T1[i] for i in range(a, b + 1))), d, 0.006) for (a, b, v), d in zip(sums20, (3.14, 2.63, 2.05, 1.60, 1.28))))
check("9.10 the example of the abstract, 120 to 40: 328.6 against II(120) - II(40) = 322.55", near(float(T2[120] - T2[40]), 322.55, 0.01))

# ---------------------------------------------------------------- 10
print("== 10. SymPy: mu, the compression formulas, the scale of 1848 and the note of 1881")
rho_s, rho_w, lm, dpdt = sp.symbols("rho_s rho_w lambda dpdt", positive=True)
mu_sym = (1 - rho_s / rho_w) * dpdt / (lm * rho_s)
check("10.1 mu = (1-sigma)(dp/dt)/k equals (dp/dt)(v_s - v_w)/lambda", sp.simplify(mu_sym - dpdt * (1 / rho_s - 1 / rho_w) / lm) == 0)
Es, p0s, v0s, ts, vs, Vs, Vps, ms = sp.symbols("E p0 v0 t v V Vp mu", positive=True)
Q = sp.integrate(Es * p0s * v0s / (ms * vs), (vs, Vps, Vs))
check("10.2 eq. (9): Q = (E p0 v0/mu) ln(V/V')", sp.simplify(Q - Es * p0s * v0s / ms * sp.log(Vs / Vps)) == 0)
Wk = sp.integrate(p0s * v0s * (1 + Es * ts) / vs, (vs, Vps, Vs))
check("10.3 eq. (11): W/Q = mu (1+Et)/E", sp.simplify(sp.simplify(Wk / Q) - ms * (1 + Es * ts) / Es) == 0)
# the scale of 1848 (BOOK): w dT = mu dt, T(0) = 0, T(100) = 100
t_, a_, c_, s_ = sp.symbols("t alpha c s", positive=True)
muE = c_ / (1 + a_ * t_)
Tex = sp.simplify(100 * sp.integrate(muE, (t_, 0, t_)) / sp.integrate(muE, (t_, 0, 100)))
dT = sp.diff(Tex, t_)
check("10.4 value of a degree: mu / (dT/dt) is constant in t", sp.simplify(sp.diff(muE / dT, t_)) == 0)
check("10.5 T(0) = 0 and T(100) = 100", sp.simplify(Tex.subs(t_, 0)) == 0 and sp.simplify(Tex.subs(t_, 100) - 100) == 0)
T273 = Tex.subs(a_, sp.Rational(1, 273))
check("10.6 T tends to minus infinity as t tends to -273 (alpha = 1/273)", sp.limit(T273, t_, -273, "+") == -sp.oo)
T881 = 100 * (sp.log(s_) - sp.log(273)) / (sp.log(373) - sp.log(273))      # the note of 1881 (reprint p. 106), s = reading of the scale of 1854
check("10.7 the note of 1881 with s = 273 + t equals the form with alpha = 1/273", sp.simplify(sp.expand_log(T881.subs(s_, 273 + t_), force=True) - sp.expand_log(T273, force=True)) == 0)
check("10.8 the note: T = 0 at s = 273 and T = 100 at s = 373", sp.simplify(T881.subs(s_, 273)) == 0 and sp.simplify(T881.subs(s_, 373) - 100) == 0)
check("10.9 the base of the logarithm does not matter", sp.simplify(sp.log(373, 10) - sp.log(273, 10) - (sp.log(373) - sp.log(273)) / sp.log(10)) == 0)
# the discrete scale of Table II: T(n) = 100 II(n)/II(100); the value of a degree is the same in every row
w_tab = II100 / 100
vals = [float(T1[n]) / (100 * float(T1[n]) / II100) for n in range(1, 232)]
check("10.10 mu_n divided by the increment of T is 4.357 in every row", max(vals) - min(vals) < 1e-9 and near(vals[0], w_tab, 1e-9))
print("BOOK: T = 100 II(t)/II(100) from Table II against the formula of 1881 (alpha = 1/273), at t = 0, 50, 100, 150, 200, 230:")
for tt in (50, 150, 200, 230):
    Ttab = 100 * float(T2[tt]) / II100
    Tfor = 100 * math.log((273 + tt) / 273) / math.log(373 / 273)
    print("  t = %3d  from Table II %.3f  formula %.3f  difference %+.3f" % (tt, Ttab, Tfor, Ttab - Tfor))
chk50 = (100 * float(T2[50]) / II100, 100 * math.log(323 / 273) / math.log(373 / 273))
chk230 = (100 * float(T2[230]) / II100, 100 * math.log(503 / 273) / math.log(373 / 273))
check("10.10b a degree of the air-thermometer is 1.140 degrees of the scale near 0 deg and 0.880 near 100 deg (mu / w)", near(float(mu_at(0)) / w_tab, 1.140, 5e-4) and near(float(mu_at(100)) / w_tab, 0.880, 5e-4))
check("10.11 at 50 deg the two readings differ by less than 0.6", abs(chk50[0] - chk50[1]) < 0.6)
check("10.12 at 230 deg Table II gives about 202 and the formula about 196", near(chk230[0], 202.4, 0.3) and near(chk230[1], 195.7, 0.3))
check("10.13 -273 in the footnote: the zero of the air-thermometer at -1/E = -273.2", near(-1 / E, -273.22, 0.01))
# the zero: with Table I the 'mu (1+Et)' is not constant: the departure of Carnot's mu from c/(1+Et)
dep = [float(mu_at(t)) * (1 + E * t) for t in (0, 100, 230)]
print("mu(1+Et) at 0, 100, 230 (BOOK): %s; the form c/(1+Et) would make it constant" % [round(x, 3) for x in dep])
check("10.14 mu(1+Et) is not constant: it rises 5.4 per cent from 0 to 100 deg", near(pct(dep[1], dep[0]), 5.4, 0.1))

# ---------------------------------------------------------------- 11
print("== 11. James Thomson 1849 (Trans. RSE 16, pp. 575 to 580)")
H_ice, mu0, dv = F(4925), F("4.97"), F("0.087")
coef = dv / (H_ice * mu0)
check("11.1 .087 / (4925 x 4.97) = 3.5543e-6 (print .00000355)", near(float(coef), 3.5543e-6, 5e-10))
check("11.2 the print's .00000355 x 2120 = .007526 and 3.5543e-6 x 2120 = .007535", near(3.55e-6 * 2120, 0.007526, 1e-6) and near(float(coef) * 2120, 0.007535, 1e-6))
check("11.3 both round to .0075", round(3.55e-6 * 2120, 4) == 0.0075 and round(float(coef) * 2120, 4) == 0.0075)
check("11.4 760 x 2.7896 = 2120.096", near(760 * 2.7896, 2120.096, 1e-6))
check("11.5 4925 / 79 = 62.34 and 4925 / 62.4 = 78.93 (BOOK; neither 79 nor 62.4 is printed in the paper)", near(4925 / 79, 62.34, 0.01) and near(4925 / 62.4, 78.93, 0.01))
check("11.6 1.087 cubic feet of ice give 1 of water: .087 is the excess", F("1.087") - 1 == dv)
check("11.7 4.97 against the extrapolated 4.967 of Table I at 0 deg", near(4.97 - float(mu_at(0)), 0.003, 1e-6))
check("11.8 4.97 is not a row of Table I (row 1 4.960, row 2 4.946)", T1[1] == F("4.960") and T1[2] == F("4.946"))
d_s, pi_s, H_s, m_s, dV_s = sp.symbols("delta pi H mu0 dV", positive=True)
sol = sp.solve(sp.Eq(H_s * m_s * d_s, dV_s * pi_s), d_s)[0]
check("11.9 H mu0 delta = dV pi gives delta = dV pi / (H mu0)", sp.simplify(sol - dV_s * pi_s / (H_s * m_s)) == 0)
check("11.10 with the printed inputs 4925 x 4.97 x t = .087 p", near(float(H_ice * mu0) * 3.5543e-6, 0.087, 1e-6))
n_s = sp.symbols("n", positive=True)
check("11.11 eq. (2): t = .0075 n with n = pi / 2120", sp.simplify((sp.Rational(87, 1000) / (4925 * sp.Rational(497, 100))) * 2120 * n_s - sp.Rational(87, 1000) * 2120 * n_s / (4925 * sp.Rational(497, 100))) == 0)
check("11.12 .0075 per atmosphere times 9/5 = .0135 (exact)", F("0.0075") * F(9, 5) == F("0.0135"))
check("11.13 the print's pressure of one atmosphere 2120 is 0.18 per cent above the modern 2116.2 (BOOK, SP 811 definitions)", near(pct(2120, ATM_LBF_FT2), 0.18, 0.02))
check("11.14 James's .00000355 is the print; recomputed 3.554e-6 differs by 0.1 per cent", near(pct(float(coef), 3.55e-6), 0.12, 0.02))

# ---------------------------------------------------------------- 12
print("== 12. William Thomson 1850 (Proc. RSE 2 pp. 267 to 271)")
th = F("0.0135")
check("12.1 3 / 212 = 1/70.67 (print: 1/71)", near(3 / 212, 1 / 70.67, 2e-5) and near(1 / (3 / 212), 70.667, 0.001))
check("12.2 the band 1/68 to 1/75 contains 3/212", 1 / 75 <= 3 / 212 <= 1 / 68)
o1, o2 = 7.5 / 71, 16.5 / 71
t1, t2 = 8.1 * 0.0135, 16.8 * 0.0135
check("12.3 7.5 / 71 = .10563 (print .106)", near(o1, 0.10563, 5e-6) and round(o1, 3) == 0.106)
check("12.4 16.5 / 71 = .23239 (print .232)", near(o2, 0.23239, 5e-6) and round(o2, 3) == 0.232)
check("12.5 8.1 x .0135 = .10935 (print .109)", near(t1, 0.10935, 5e-6) and round(t1, 3) == 0.109)
check("12.6 16.8 x .0135 = .2268 (print .227)", near(t2, 0.2268, 5e-6) and round(t2, 3) == 0.227)
check("12.7 printed differences .106 - .109 = -.003 and .232 - .227 = +.005", near(0.106 - 0.109, -0.003, 1e-12) and near(0.232 - 0.227, 0.005, 1e-12))
check("12.8 unrounded differences -.0037 and +.0056", near(o1 - t1, -0.00372, 5e-5) and near(o2 - t2, 0.00559, 5e-5))
check("12.9 as per cent of theory: -3.4 and +2.5", near(pct(o1, t1), -3.40, 0.02) and near(pct(o2, t2), 2.46, 0.02))
check("12.10 as per cent of theory with the printed digits: -2.8 and +2.2", near(-0.003 / 0.109 * 100, -2.75, 0.01) and near(0.005 / 0.227 * 100, 2.20, 0.01))
b1 = (7.5 / 75, 7.5 / 68)
b2 = (16.5 / 75, 16.5 / 68)
check("12.11 the band of 1/68 to 1/75 for 7.5 divisions is .1000 to .1103", near(b1[0], 0.1000, 5e-5) and near(b1[1], 0.1103, 5e-5))
check("12.12 the band for 16.5 divisions is .2200 to .2426", near(b2[0], 0.2200, 5e-5) and near(b2[1], 0.2426, 5e-5))
check("12.13 theory .10935 and .2268 lie inside both bands", b1[0] < t1 < b1[1] and b2[0] < t2 < b2[1])
imp1, imp2 = o1 / 0.0135, o2 / 0.0135
check("12.14 implied pressures 7.82 and 17.21 atmospheres", near(imp1, 7.825, 0.005) and near(imp2, 17.214, 0.005))
check("12.15 against 8.1 and 16.8: -3.4 and +2.5 per cent", near(pct(imp1, 8.1), -3.40, 0.02) and near(pct(imp2, 16.8), 2.46, 0.02))
check("12.16 depression per atmosphere in deg C: .00725 and .00768", near(o1 / 1.8 / 8.1, 0.00725, 5e-6) and near(o2 / 1.8 / 16.8, 0.00768, 5e-6))
check("12.17 both lie within 3.4 per cent of .0075", near(pct(o1 / 1.8 / 8.1, 0.0075), -3.4, 0.05) and near(pct(o2 / 1.8 / 16.8, 0.0075), 2.46, 0.05))
check("12.18 the print p. 267: for ten atmospheres 'little more than the tenth part' of a degree F: 10 x .0135 = .135", near(10 * 0.0135, 0.135, 1e-12))
check("12.19 the letter of 31 Jan. 1850: a quarter of a degree for about ten atmospheres: .025 per atmosphere, 3.3 times .0075 and 1.9 times .0135", near(0.025 / 0.0075, 3.33, 0.01) and near(0.025 / 0.0135, 1.85, 0.01))
check("12.20 the print's 'about 212 divisions' for 'about 3 degrees': 212 / 3 = 70.67 divisions per degree", near(212 / 3, 70.67, 0.01))
check("12.21 ether 0.00151 against mercury 0.000179 is 8.4 times (the print: 8 or 9 times)", near(0.00151 / 0.000179, 8.44, 0.01))
check("12.22 the preliminary run: 12 to 15 atmospheres give 11.5 to 14.4 divisions by theory", near(12 * 0.0135 * 71, 11.5, 0.05) and near(15 * 0.0135 * 71, 14.4, 0.05))
check("12.23 the column fell from about 67 to below 61: more than 6 divisions", 67 - 61 == 6)

print("checks: %d" % N)
print("PASS")
