"""code/ch16/ep163_numbers.py: every number of episode 16.3 that is not a printed number of a source.
Run from the book root:  python -X utf8 -I code/ch16/ep163_numbers.py     (prints PASS and the number of checks on the last line)

Sections (the text cites them as <!-- code: code/ch16/ep163_numbers.py §X -->):
  A  days between the documents (counted by this book), with the weekday of each date
  B  the ages on 2 January 1849 (days and complete years) and the father's age on 12 January 1849
  C  the father's last days: 7 January 1849 (the "Sunday night" of the letter) and 12 January 1849
  D  the abstract of 2 January 1849 against Table I of the Account (data: step6-checks/account/table1.csv)
  E  the issue of part V of the Transactions: the dates printed in the part
Labels: PRINT = a number printed in a source; BOOK = computed here from printed inputs.
"""
import csv
import datetime as dt
import os
from fractions import Fraction as F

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


def years(a, b):
    """complete years from a to b"""
    n = b.year - a.year
    if (b.month, b.day) < (a.month, a.day):
        n -= 1
    return n


# ------------------------------------------------------------------ A
print("== A. days between the documents")
meet = d(1848, 6, 5)          # the meeting at Cambridge (Phil. Mag. 33 note: "Proceedings for June 5, 1848")
read = d(1849, 1, 2)          # "Read January 2, 1849" (Trans. RSE 16 p. 541; Proc. RSE 2 p. 198)
joule = d(1848, 12, 9)        # Joule's letter to Thomson (told in chapter 17)
death = d(1849, 1, 12)        # the father's death (Thompson p. 209)
fowey = d(1849, 4, 30)        # "Read April 30, 1849" (Trans. RSE 16 p. 564, the Appendix)
mar19 = d(1849, 3, 19)        # "Read March 19, 1849" (Trans. RSE 16 p. 581, the next article)
paris = d(1850, 1, 21)        # the paper of 21 January 1850 (chapter 17's first date)
n1878 = d(1878, 11, 30)       # the letter of H. Carnot (chapter 15)
n1881a = d(1881, 11, 4)       # the note of p. 106 of the reprint
n1881b = d(1881, 11, 5)       # the note of p. 100 of the reprint
for nm, x, w in [("5 June 1848", meet, "Mon"), ("2 January 1849", read, "Tue"), ("9 December 1848", joule, "Sat"),
                 ("12 January 1849", death, "Fri"), ("30 April 1849", fowey, "Mon"), ("19 March 1849", mar19, "Mon"),
                 ("21 January 1850", paris, "Mon"), ("30 November 1878", n1878, "Sat"),
                 ("4 November 1881", n1881a, "Fri"), ("5 November 1881", n1881b, "Sat")]:
    check("A0 weekday of %s is %s" % (nm, w), wd(x) == w)
check("A1 5 June 1848 to 2 January 1849 is 211 days", (read - meet).days == 211)
check("A2 9 December 1848 to 2 January 1849 is 24 days", (read - joule).days == 24)
check("A3 2 January to 12 January 1849 is 10 days", (death - read).days == 10)
check("A4 2 January 1849 to 21 January 1850 is 384 days", (paris - read).days == 384)
check("A5 30 November 1878 to 5 November 1881 is 1 071 days", (n1881b - n1878).days == 1071)
check("A6 2 January 1849 to 5 November 1881 is 11 995 days", (n1881b - read).days == 11995)
check("A7 4 November to 5 November 1881 is 1 day", (n1881b - n1881a).days == 1)
check("A8 2 January to 30 April 1849 is 118 days", (fowey - read).days == 118)
check("A9 2 January to 19 March 1849 is 76 days; 19 March to 30 April 42 days", (mar19 - read).days == 76 and (fowey - mar19).days == 42)
check("A10 211 days is 30 weeks and 1 day", divmod(211, 7) == (30, 1))
check("A11 a gap of 'a few months' before a date: 211 days is 6.9 months of 30.44 days", near(211 / 30.44, 6.93, 0.01))
# the paper of the Phil. Mag. is dated by the number of October 1848: 1 October 1848 is a Sunday (BOOK: the print has no day)
check("A12 1 October 1848 is a Sunday; 1 October 1848 to 2 January 1849 is 93 days", wd(d(1848, 10, 1)) == "Sun" and (read - d(1848, 10, 1)).days == 93)
check("A13 31 October 1848 to 2 January 1849 is 63 days (the longest gap from the number of October 1848)", (read - d(1848, 10, 31)).days == 63)
print("5 June 1848 to 2 Jan. 1849: %d days; 2 Jan. 1849 to 30 Apr. 1849: %d; to 19 Mar. 1849: %d" % ((read - meet).days, (fowey - read).days, (mar19 - read).days))

# ------------------------------------------------------------------ B
print("== B. the ages on 2 January 1849")
born = {"James Thomson (the son)": (d(1822, 2, 16), 9817, 26), "William Thomson": (d(1824, 6, 26), 8956, 24),
        "Lewis Gordon": (d(1815, 3, 6), 12356, 33), "G. G. Stokes": (d(1819, 8, 13), 10735, 29)}
for nm, (b, days_, yrs) in born.items():
    print("  %-24s born %s (%s): %d days, %d complete years" % (nm, b, wd(b), (read - b).days, years(b, read)))
    check("B1 age of %s in days" % nm, (read - b).days == days_)
    check("B2 age of %s in complete years" % nm, years(b, read) == yrs)
check("B3 William is 2 years and 131 days younger than James (BOOK)", (d(1824, 6, 26) - d(1822, 2, 16)).days == 861)
father = d(1786, 11, 13)
check("B4 the father, 13 November 1786 to 12 January 1849: 22 705 days", (death - father).days == 22705)
check("B5 that is 62 complete years (Larmor: 'aged 62')", years(father, death) == 62)
check("B6 and 62 years and 60 days", (death - d(1848, 11, 13)).days == 60)
check("B7 13 November 1786 is a Monday", wd(father) == "Mon")
check("B8 22 705 days is 62.16 years of 365.25 days", near(22705 / 365.25, 62.16, 0.005))

# ------------------------------------------------------------------ C
print("== C. the last days of the father")
sun = d(1849, 1, 7)
check("C1 7 January 1849 is a Sunday: the 'Sunday night' of the letter of 12 January is 7 January", wd(sun) == "Sun")
check("C2 the Sunday before 12 January 1849 is 7 January; 2 January to 7 January is 5 days; 7 January to 12 January is 5 days", (sun - read).days == 5 and (death - sun).days == 5)
check("C3 the next Sunday, 14 January, is after the death", wd(d(1849, 1, 14)) == "Sun" and d(1849, 1, 14) > death)
check("C4 12 January 1849 to 21 January 1850 is 374 days", (paris - death).days == 374)

# ------------------------------------------------------------------ D
print("== D. the abstract (Proc. RSE 2 p. 203, IMG) against Table I")
T1 = {int(r["n"]): F(r["mu"]) for r in csv.DictReader(open(os.path.join(ACC, "table1.csv")))}
check("D0 Table I has 231 rows; 4.960 at row 1 and 3.134 at row 231", len(T1) == 231 and T1[1] == F("4.960") and T1[231] == F("3.134"))
ab = [(1, 5.12), (20, 4.85), (40, 4.57), (60, 4.31), (80, 4.09), (100, 3.90), (120, 3.73), (140, 3.60), (160, 3.48), (180, 3.37), (200, 3.30), (220, 3.23), (230, 3.19)]
rat = [(n, pct(v, float(T1[n]))) for n, v in ab]
for n, r in rat:
    print("  row %3d  abstract %.2f  Table I %.3f  %+.2f per cent" % (n, dict(ab)[n], float(T1[n]), r))
check("D1 the abstract is above Table I in 13 of 13 rows", all(r > 0 for _, r in rat) and len(rat) == 13)
check("D2 by 1.0 to 3.2 per cent", near(min(r for _, r in rat), 1.0, 0.1) and near(max(r for _, r in rat), 3.2, 0.1))
check("D3 row 1: 5.12 against 4.960 is +3.23 per cent", near(pct(5.12, 4.960), 3.23, 0.01))
check("D4 row 230: 3.19 against Table I", near(float(T1[230]), 3.137, 0.0005) and near(pct(3.19, float(T1[230])), 1.69, 0.01))
sums20 = [(1, 20, 99.8), (21, 40, 94.2), (41, 60, 88.8), (61, 80, 83.9), (81, 100, 79.7)]
sT = [float(sum(T1[i] for i in range(a, b + 1))) for a, b, _ in sums20]
check("D5 sums of 20 rows of Table I: 96.66, 91.57, 86.75, 82.30, 78.42", [round(x, 2) for x in sT] == [96.66, 91.57, 86.75, 82.30, 78.42])
check("D6 the abstract's sums exceed them by 3.14, 2.63, 2.05, 1.60, 1.28", [round(v - s, 2) for (_, _, v), s in zip(sums20, sT)] == [3.14, 2.63, 2.05, 1.60, 1.28])
check("D7 the five abstract sums add to 446.4 and the five Table I sums to 435.70", near(sum(v for _, _, v in sums20), 446.4, 1e-9) and near(sum(sT), 435.70, 0.005))
check("D8 the abstract's example, boiler 120 and condenser 40: 88.8 + 83.9 + 79.7 + 76.2 = 328.6", near(88.8 + 83.9 + 79.7 + 76.2, 328.6, 1e-9))
T2 = {int(r["n"]): F(r["value"]) for r in csv.DictReader(open(os.path.join(ACC, "table2.csv")))}
check("D9 II(120) - II(40) of the Account is 322.55 and 328.6 is 1.88 per cent above it", near(float(T2[120] - T2[40]), 322.55, 0.01) and near(pct(328.6, float(T2[120] - T2[40])), 1.88, 0.01))
check("D10 the first hundred rows of Table I sum to II(100) = 435.695; the abstract's 446.4 is 2.46 per cent above", T2[100] == F("435.695") and near(pct(446.4, 435.695), 2.46, 0.01))
check("D11 in metre-kilogrammes 446.4 / 3.2808 = 136.06 and 435.695 / 3.2808 = 132.80", near(446.4 / 3.2808, 136.06, 0.005) and near(435.695 / 3.2808, 132.80, 0.005))

# ------------------------------------------------------------------ E
print("== E. the issue of part V of the Transactions")
check("E1 the Appendix of p. 564 is dated 30 April 1849, 42 days after 19 March 1849 (the date of the article of p. 581)", (fowey - mar19).days == 42)
check("E2 part V has text read on 30 April 1849, so it was not issued before 30 April 1849 (BOOK, the record has no date of issue)", fowey > mar19 > read)
check("E3 30 April 1849 to 21 January 1850 is 266 days", (paris - fowey).days == 266)

# ------------------------------------------------------------------ F
print("== F. SymPy: the bookkeeping of the proof of sec. 29 (two layers) and the exact differential")
import sympy as sp

# Layer 1 (the print, heat conserved): engine X takes H from A and gives H to B, work Mx.
# The reverse engine R takes H from B and gives H to A, and takes work M. Count each body's gain of heat.
H, Mx, M = sp.symbols("H M_X M", positive=True)
gain_A = -H + H          # X takes H from A; R gives H to A
gain_B = H - H           # X gives H to B; R takes H from B
net_work = Mx - M
check("F1 Layer 1: body A gains nothing and body B gains nothing; the work left is M_X - M", gain_A == 0 and gain_B == 0 and net_work == Mx - M)
# Layer 2 (first law): X takes Q1 from the hot body, gives Q1 - Wx to the cold body, work Wx.
# R reversed gives Q1 to the hot body, takes Q1 - Wr from the cold body, takes work Wr.
Q1, Wx, Wr = sp.symbols("Q1 W_X W_R", positive=True)
hot = -Q1 + Q1
cold = (Q1 - Wx) - (Q1 - Wr)
work = Wx - Wr
check("F2 Layer 2: the hot body gains 0; the cold body gains W_R - W_X; the work left is W_X - W_R", hot == 0 and sp.simplify(cold - (Wr - Wx)) == 0 and work == Wx - Wr)
check("F3 Layer 2: the first law holds for the whole: heat taken from the cold body = work left", sp.simplify(-cold - work) == 0)
check("F4 Layer 2: the efficiencies W/Q1 compare as W_X, W_R for the same Q1", sp.simplify(Wx / Q1 - Wr / Q1 - work / Q1) == 0)
# the exact differential: dQ = M dv + N dt is exact iff dM/dt = dN/dv (on a simply connected region)
v, t, v0, v1, t0, t1 = sp.symbols("v t v0 v1 t0 t1", positive=True)
f = sp.Function("f")(v, t)
Mf, Nf = sp.diff(f, v), sp.diff(f, t)
check("F5 if the heat content is a function f(v,t) then dM/dt = dN/dv", sp.simplify(sp.diff(Mf, t) - sp.diff(Nf, v)) == 0)
# the loop v0,t0 -> v1,t0 -> v1,t1 -> v0,t1 -> v0,t0 with M = t, N = 0 (dQ = t dv, not exact)
loop = sp.integrate(t0, (v, v0, v1)) + 0 + sp.integrate(t1, (v, v1, v0)) + 0
check("F6 the form t dv is not exact: its integral round a rectangle is (t0 - t1)(v1 - v0)", sp.simplify(loop - (t0 - t1) * (v1 - v0)) == 0)
check("F7 and (dM/dt - dN/dv) x area = 1 x (t1 - t0)(v1 - v0): Green's theorem, with the sign of the loop", sp.simplify(-(sp.diff(t, t) - sp.diff(0, v)) * (t1 - t0) * (v1 - v0) - loop) == 0)
# the ideal gas in energy units: M = p = R T / v (isothermal: heat taken = work done), N = C (constant)
Rg, Tg, Cg, vg = sp.symbols("R T C v", positive=True)
Mg, Ng = Rg * Tg / vg, Cg
check("F8 ideal gas, heat in energy units: dM/dT - dN/dv = R/v, not 0: M dv + N dT is not exact", sp.simplify(sp.diff(Mg, Tg) - sp.diff(Ng, vg) - Rg / vg) == 0)
check("F9 with the work taken off, (M - p) dv + N dT has dM'/dT - dN/dv = 0", sp.simplify(sp.diff(Mg - Rg * Tg / vg, Tg) - sp.diff(Ng, vg)) == 0)

print("checks: %d" % N)
print("PASS")
