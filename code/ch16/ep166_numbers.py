"""code/ch16/ep166_numbers.py: every number of episode 16.6 that is not a printed number of a source.
Run from the book root:  python -X utf8 -I code/ch16/ep166_numbers.py     (prints PASS and the number of checks on the last line)

Sections (the text cites them as <!-- code: code/ch16/ep166_numbers.py §X -->):
  A  days and weekdays (counted by this book)
  B  the notes of March 1851: 1390, .1820, .2713, 253, 377.1, 57.5 and 67.1 per cent
  C  the note of 1881 on the scale: the formula against Table II (SymPy)
  D  the density of steam: 1/1693.5, 1/1696, 1.69076, .036869 pound per cubic foot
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


T1 = {int(r["n"]): F(r["mu"]) for r in csv.DictReader(open(os.path.join(ACC, "table1.csv")))}
T2 = {int(r["n"]): F(r["value"]) for r in csv.DictReader(open(os.path.join(ACC, "table2.csv")))}
check("T0 the two tables have 231 rows each", len(T1) == 231 and len(T2) == 231)

# ------------------------------------------------------------------ A
print("== A. days and weekdays")
scale = d(1848, 6, 5)
read = d(1849, 1, 2)
test = d(1850, 1, 21)
m14, m15, m17 = d(1851, 3, 14), d(1851, 3, 15), d(1851, 3, 17)
n4, n5 = d(1881, 11, 4), d(1881, 11, 5)
carnot_letter = d(1878, 11, 30)
birth, death = d(1824, 6, 26), d(1907, 12, 17)
check("A1 weekdays: 5 Jun 1848 Mon, 2 Jan 1849 Tue, 21 Jan 1850 Mon, 14 Mar 1851 Fri, 15 Mar 1851 Sat, 17 Mar 1851 Mon",
      [wd(x) for x in (scale, read, test, m14, m15, m17)] == ["Mon", "Tue", "Mon", "Fri", "Sat", "Mon"])
check("A2 21 Jan 1850 to 17 Mar 1851 is 420 days (60 weeks exactly)", (m17 - test).days == 420 and divmod(420, 7) == (60, 0))
check("A3 14 to 15 Mar 1851 is 1 day; 15 to 17 Mar 1851 is 2 days", (m15 - m14).days == 1 and (m17 - m15).days == 2)
check("A4 weekdays: 4 Nov 1881 Fri, 5 Nov 1881 Sat, 30 Nov 1878 Sat, 10 Feb 1881 Thu", [wd(x) for x in (n4, n5, carnot_letter, d(1881, 2, 10))] == ["Fri", "Sat", "Sat", "Thu"])
check("A5 5 Jun 1848 to 4 Nov 1881 is 12 205 days; 4 to 5 Nov 1881 is 1", (n4 - scale).days == 12205 and (n5 - n4).days == 1)
check("A6 30 Nov 1878 to 5 Nov 1881 is 1 071 days", (n5 - carnot_letter).days == 1071)
check("A7 2 Jan 1849 to 5 Nov 1881 is 11 995 days: 32 years 10 months 3 days", (n5 - read).days == 11995 and ymd(read, n5) == (32, 10, 3))
check("A8 5 Jun 1848 to 5 Nov 1881 is 33 years 5 months; 2 Jan 1849 to 15 Mar 1851 is 2 years 2 months 13 days",
      ymd(scale, n5) == (33, 5, 0) and ymd(read, m15) == (2, 2, 13))
check("A9 15 Mar 1851 to 5 Nov 1881 is 30 years 7 months 21 days", ymd(m15, n5) == (30, 7, 21))
check("A9b 5 Jun 1848 to 31 Dec 1848 is 209 days (a few months later, the end of the year 1848)", (d(1848, 12, 31) - scale).days == 209)
check("A10 10 Feb 1881 to 5 Nov 1881 is 268 days", (n5 - d(1881, 2, 10)).days == 268)
check("A11 weekdays: 10 Nov 1866 Sat; 23 Feb 1892 Tue and 25 Feb 1892 Thu (the year is the sheet of chapter 17, not the page); 17 Dec 1907 Tue",
      [wd(x) for x in (d(1866, 11, 10), d(1892, 2, 23), d(1892, 2, 25), death)] == ["Sat", "Tue", "Thu", "Tue"])
check("A12 26 Jun 1824 to 17 Dec 1907 is 30 488 days (83 years 5 months 21 days)", (death - birth).days == 30488 and ymd(birth, death) == (83, 5, 21))
check("A13 the other years of 23 Feb that fall on Tuesday near 1892: 1892 only in 1890 to 1894 (1890 Sun, 1891 Mon, 1893 Thu, 1894 Fri)",
      [wd(d(y, 2, 23)) for y in (1890, 1891, 1892, 1893, 1894)] == ["Sun", "Mon", "Tue", "Thu", "Fri"])

# ------------------------------------------------------------------ B
print("== B. the notes of 14 and 15 March 1851 (reprint pp. 148 and 155)")
check("B1 772 x 1.8 = 1389.6, and 1390 is that rounded to ten", F(772) * F("1.8") == F("1389.6") and round(1389.6, -1) == 1390)
check("B2 253 / 1390 = .1820 and 377.1 / 1390 = .2713", near(253 / 1390, 0.1820, 5e-5) and near(377.1 / 1390, 0.2713, 5e-5))
check("B3 .1820 x 1390 = 252.98 and .2713 x 1390 = 377.11: both print as 253 and 377.1", near(0.1820 * 1390, 252.98, 0.005) and near(0.2713 * 1390, 377.107, 0.005))
check("B4 253 / 440 = 57.5 per cent; 253 / 377 = 67.1 per cent; 57.5 x 440 / 377 = 67.1", near(253 / 440 * 100, 57.5, 0.01) and near(253 / 377 * 100, 67.1, 0.05) and near(57.5 * 440 / 377, 67.1, 0.05))
check("B5 253 / 377.1 = 67.09 per cent; 283 / 439 = 64.5 per cent (the Proceedings)", near(253 / 377.1 * 100, 67.09, 0.01) and near(283 / 439 * 100, 64.46, 0.01))
duty = float(T2[140] - T2[30])
check("B6 the duty of the Account from 30 to 140 is II(140) - II(30) = 439.923 (the print: 440)", near(duty, 439.923, 0.0015))
check("B7 440 / 1390 = .3165 and 439.923 / 1390 = .3165; .2713 / .3165 = .857: the new duty is 14.3 per cent below 440",
      near(440 / 1390, 0.3165, 5e-5) and near(duty / 1390, 0.3165, 5e-5) and near(0.2713 / (440 / 1390), 0.857, 5e-4) and near(pct(377.1, 440), -14.3, 0.05))
check("B8 the work of 1390 foot-pounds for each thermic unit is Joule's 772 per degree F: 772 x 1.8 = 1389.6 (the note says 'most probable')", near(772 * 1.8, 1389.6, 1e-9))
check("B9 the first printing's 440 is 1.0 per cent above II(100) = 435.7 and 1390 is 3.2 times 440", near(pct(440, float(T2[100])), 0.99, 0.02) and near(1390 / 440, 3.159, 5e-4))

check("B10 p. 148: 820, 814, 760 x 1.8 = 1476, 1465.2, 1368 (print: 1476, 1465, 1368)", near(820 * 1.8, 1476, 1e-9) and near(814 * 1.8, 1465.2, 1e-9) and near(760 * 1.8, 1368, 1e-9))
check("B11 1390 is 0.8 per cent above 1379 and 1.5 per cent above 1369 (the limits the Account expected); 772 is 1.6 per cent above 760",
      near(pct(1390, 1379), 0.80, 0.01) and near(pct(1390, 1369), 1.53, 0.01) and near(pct(772, 760), 1.58, 0.01))
check("B12 p. 155: 1 / 5.49 = .18215 and 1390 / 5.49 = 253.2; 1 / .1820 = 5.495", near(1 / 5.49, 0.18215, 5e-6) and near(1390 / 5.49, 253.2, 0.05) and near(1 / 0.1820, 5.495, 5e-4))
check("B13 .2713 of the heat taken in is turned into work in the note, and .7287 is not: 1 - .2713 = .7287", near(1 - 0.2713, 0.7287, 1e-12))
J_mod = 778.17 * 1.8                      # MODERN, a value of this book (as in episode 16.4)
d_mod = J_mod * (1 - 303.15 / 413.15)     # MODERN: a perfect engine between 140 and 30 degrees centigrade
check("B14 MODERN: J = 1400.7 and the perfect-engine duty between 140 and 30 degrees is 372.9 foot-pounds (episode 16.4)", near(J_mod, 1400.7, 0.05) and near(d_mod, 372.9, 0.05))
check("B15 MODERN: 377.1 is 1.1 per cent above 372.9; 253 is 67.8 per cent of 372.9; 440 is 18.0 per cent above 372.9; 1390 is 0.8 per cent below 1400.7",
      near(pct(377.1, d_mod), 1.13, 0.02) and near(253 / d_mod * 100, 67.8, 0.05) and near(pct(440, d_mod), 18.0, 0.05) and near(pct(1390, J_mod), -0.76, 0.01))

# ------------------------------------------------------------------ C
print("== C. the note of 1881 on the scale (reprint p. 106)")
II100 = float(T2[100])
s_, t_ = sp.symbols("s t", positive=True)
theta = 100 * (sp.log(s_) - sp.log(273)) / (sp.log(373) - sp.log(273))
check("C1 the formula gives 0 at s = 273 and 100 at s = 373", sp.simplify(theta.subs(s_, 273)) == 0 and sp.simplify(theta.subs(s_, 373) - 100) == 0)
check("C2 the base of the logarithm does not matter", sp.simplify(sp.log(373, 10) - sp.log(273, 10) - (sp.log(373) - sp.log(273)) / sp.log(10)) == 0)
dth = sp.diff(theta, s_)
sl0, sl100 = float(dth.subs(s_, 273)), float(dth.subs(s_, 373))
check("C3 the formula's degree: d theta / d s is 1.1736 at 0 degree and 0.8590 at 100 degrees (s = 273 + t)", near(sl0, 1.17364, 5e-5) and near(sl100, 0.85899, 5e-5))
mu0 = float((3 * T1[1] - T1[2]) / 2)
mu100 = float((T1[100] + T1[101]) / 2)
w = II100 / 100
check("C4 Table II: a degree of the air-thermometer is mu / w = 1.140 degrees of the scale of 1848 at 0 and 0.880 at 100", near(mu0 / w, 1.140, 5e-4) and near(mu100 / w, 0.880, 5e-4))
check("C5 the two slopes differ by +2.95 per cent (written 2.9) at 0 degree and -2.4 per cent at 100 degrees (formula against Table II)", near(pct(sl0, mu0 / w), 2.95, 0.01) and near(pct(sl100, mu100 / w), -2.4, 0.1))
rows = {}
for tt in (50, 100, 150, 200, 230):
    Ttab = 100 * float(T2[tt]) / II100
    Tfor = 100 * math.log((273 + tt) / 273) / math.log(373 / 273)
    rows[tt] = (Ttab, Tfor, Ttab - Tfor)
    print("  t = %3d  from Table II %.3f  formula %.3f  difference %+.3f" % (tt, Ttab, Tfor, Ttab - Tfor))
check("C6 differences (Table II minus formula) are -0.595 at 50, 0.000 at 100, +1.570 at 150, +4.340 at 200, +6.601 at 230",
      near(rows[50][2], -0.595, 5e-4) and near(rows[100][2], 0.0, 5e-4) and near(rows[150][2], 1.570, 5e-4) and near(rows[200][2], 4.340, 5e-4) and near(rows[230][2], 6.601, 5e-4))
check("C7 at 230 degrees Table II gives 202.4 and the formula 195.8", near(rows[230][0], 202.4, 0.05) and near(rows[230][1], 195.8, 0.05))
check("C8 the formula with 273.15 in place of 273 changes 100(ln 323/273)/ln(373/273) by less than 0.01",
      near(100 * math.log(323.15 / 273.15) / math.log(373.15 / 273.15), 100 * math.log(323 / 273) / math.log(373 / 273), 0.01))
check("C9 mu (1 + t/273) rises 5.4 per cent from 0 to 100 degrees in Table I: the form c / (1 + t/273) is not Table I",
      near(pct(mu100 * (1 + 100 / 273), mu0), 5.4, 0.1))

# ------------------------------------------------------------------ D
print("== D. the density of steam: the footnote of p. 136")
lb, ft = 0.45359237, 0.3048
kg_m3 = 0.036869 * lb / ft ** 3
check("D1 .036869 pound per cubic foot is .59059 kilogram per cubic metre, and 1 kilogram occupies 1.6932 cubic metres", near(kg_m3, 0.59059, 5e-5) and near(1 / kg_m3, 1.6932, 5e-4))
check("D2 the note's 1.69076 is 0.14 per cent below 1.6932", near(pct(1.69076, 1 / kg_m3), -0.14, 0.01))
check("D3 62.43 / 1693.5 = .036864; .036869 x 1693.5 = 62.438 pounds for one cubic foot of water: 0.012 per cent above 62.43", near(62.43 / 1693.5, 0.036864, 5e-7) and near(0.036869 * 1693.5, 62.438, 0.001) and near(pct(62.438, 62.43), 0.012, 0.002))
check("D4 1/1696 against 1/1693.5: 62.43 / 1696 = .036810, and 1693.5 is 0.15 per cent below 1696", near(62.43 / 1696, 0.036810, 5e-7) and near(pct(1693.5, 1696), -0.147, 0.005))
check("D5 a density ratio of 1/1693.5 of water at 1000 kg per cubic metre is a volume of 1.6935 cubic metres for each kilogram; 1.69076 is 0.16 per cent below it",
      near(1693.5 / 1000, 1.6935, 1e-12) and near(pct(1.69076, 1.6935), -0.162, 0.005))
check("D6 the three numbers 1693.5, 1696 and 1690.76 (if 1.69076 is read as a ratio 1/1690.76) lie in a band of 0.3 per cent", near(pct(1696, 1690.76), 0.31, 0.01))

print("checks: %d" % N)
print("PASS")
