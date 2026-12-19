"""Problems of chapter 24: recompute every number of the solutions (adapted from code/ch23/problems.py).
Run from ROOT: python -X utf8 -I code/ch24/problems.py [FILE]

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch24/chapter24.md. A date check also asserts the weekday that the problem names. The data are the printed numbers
and dates of the chapter. Prints PASS or the failures.
"""
import datetime
import math
import sys
from fractions import Fraction
from functools import reduce

txt = open(sys.argv[1] if len(sys.argv) > 1 else "ch24/chapter24.md", encoding="utf-8").read()
sol = txt[txt.index("## Solutions"):txt.index("<!-- HAND-WRITTEN END MATTER END -->")]
prob = txt[txt.index("## Problems"):txt.index("## Solutions")]
fails = []
n = [0]


def ck(label, value, nd, expect):
    n[0] += 1
    got = f"{float(value):.{nd}f}"
    if got != expect:
        fails.append(f"{label}: computed {got}, text {expect}")
    if expect not in sol:
        fails.append(f"{label}: {expect!r} not in the Solutions")


def cs(label, got, expect):
    n[0] += 1
    if got != expect:
        fails.append(f"{label}: computed {got!r}, text {expect!r}")
    if expect not in sol:
        fails.append(f"{label}: {expect!r} not in the Solutions")


D = datetime.date


def days(a, b):
    return (b - a).days


def wd(label, date, name):
    """the weekday of a date, and the phrase 'Weekday d Month year' in the Problems"""
    n[0] += 1
    if date.strftime("%A") != name:
        fails.append(f"{label}: {date} is a {date.strftime('%A')}, the text says {name}")
    phrase = f"{name} {date.day} {date.strftime('%B')} {date.year}"
    if phrase not in prob:
        fails.append(f"{label}: {phrase!r} not in the Problems")


def span(label, d1, n1, d2, n2, expect):
    """two dates with their weekdays and the days between them, as 'N days'"""
    wd(label + " from", d1, n1)
    wd(label + " to", d2, n2)
    cs(label, f"{days(d1, d2)} days", expect)

from fractions import Fraction as Fr
import mpmath
L = math.log

# 24.1
span("1(a)", D(1867, 12, 11), "Wednesday", D(1873, 9, 22), "Monday", "2112 days")
span("1(b)", D(1867, 12, 11), "Wednesday", D(1868, 10, 8), "Thursday", "302 days")
cs("1(b) 366", f"{days(D(1867,12,11), D(1868,12,11))} days", "366 days")
cs("1(b) 64", f"{days(D(1868,10,8), D(1868,12,11))} days", "64 days")
cs("1(a) 1827", f"{days(D(1867,12,11), D(1872,12,11))} days", "1827 days")
cs("1(a) 285", f"{days(D(1872,12,11), D(1873,9,22))} days", "285 days")
cs("1(c) A", str(Fr(5 + 6, 2)), "11/2")
cs("1(c) B", str(Fr(1 + 2, 2)), "3/2")
cs("1(c) rise", f"the difference of the means rises from {Fr(2+6,2)-Fr(1+5,2)} to {Fr(5+6,2)-Fr(1+2,2)}", "the difference of the means rises from 1 to 4")
# 24.2
span("2(a)", D(1868, 10, 8), "Thursday", D(1871, 4, 13), "Thursday", "917 days")
wd("2(b) born", D(1844, 2, 20), "Tuesday")
cs("2(b) age", f"24 years and {days(D(1868, 2, 20), D(1868, 10, 8))} days", "24 years and 231 days")
cs("2(c)", str(12 * 13 * 14 // 6), "364")
cs("2(c) binom", str(math.comb(14, 3)), "364")
h = Fr(1, 4)
ck("2(d) b", 2 * h, 4, "0.5000")
ck("2(d) mean", 1 / h, 4, "4.0000")
# 24.3
span("3(a)", D(1869, 6, 17), "Thursday", D(1871, 4, 13), "Thursday", "665 days")
span("3(b)", D(1866, 2, 8), "Thursday", D(1871, 5, 16), "Tuesday", "1923 days")
hc = 1.5 * 0.7
ck("3(c) e-", math.exp(-hc), 6, "0.349938")
ck("3(c) e+", math.exp(hc), 6, "2.857651")
lam = 10**6
ck("3(c) bracket", (1 - hc / lam)**lam, 6, "0.349938")
ck("3(d)", (math.asin(0.5) - math.asin(0.2)) / math.pi, 4, "0.1026")
ck("3(d) asin", math.asin(0.2), 6, "0.201358")
# 24.4
span("4(a)", D(1871, 4, 13), "Thursday", D(1871, 5, 16), "Tuesday", "33 days")
span("4(b)", D(1870, 11, 7), "Monday", D(1871, 5, 16), "Tuesday", "190 days")
span("4(c)", D(1871, 5, 16), "Tuesday", D(1872, 10, 10), "Thursday", "513 days")
wd("4(c) split", D(1871, 11, 1), "Wednesday")
cs("4(c) split", f"{days(D(1871,5,16), D(1871,11,1))} + {days(D(1871,11,1), D(1872,10,10))}", "169 + 344")
cs("4(d)", f"{230 - 211 + 1} pages and {274 - 265 + 1} pages", "20 pages and 10 pages")
# 24.5
span("5(a)", D(1871, 4, 13), "Thursday", D(1872, 10, 10), "Thursday", "546 days")
cs("5(a) 1463", f"{days(D(1868, 10, 8), D(1872, 10, 10))} days", "1463 days")
cs("5(b)", str(len(range(-3, 4))**2), "49")
f1, f2, f3 = 0.5, 0.3, 0.2
br = -L(f1) + 2 * L(f2) - L(f3)
ck("5(c) bracket", br, 6, "-0.105361")
ck("5(c) n", f1 * f3 - f2**2, 2, "0.01")
ck("5(c)", (f1 * f3 - f2**2) * br, 6, "-0.001054")
ck("5(d)", (0.05 - 0.15) * br, 6, "0.010536")
# 24.6
mg = lambda g: (1 + 2 * g + 3 * g * g) / (1 + g + g * g)
ck("6(a) 0.5", mg(0.5), 4, "1.5714")
ck("6(a) 1", mg(1), 4, "2.0000")
ck("6(a) 2", mg(2), 4, "2.4286")
ck("6(b)", mg(0.47996), 4, "1.5500")
ck("6(c)", sum(x * L(x) for x in (0.7, 0.05, 0.25)), 5, "-0.74603")
Es = lambda T, V, m=1: -L(V * (4 * math.pi * T / (3 * m))**1.5) - 1.5
ck("6(d) T1", Es(1, 1), 5, "-3.64862")
ck("6(d) T2", Es(2, 1), 5, "-4.68834")
ck("6(d) V2", Es(1, 2), 5, "-4.34177")
# 24.7
C, hh = 1.7, 0.9
a = 0.5 * math.sqrt(math.pi / hh**3) * C
ck("7(a) a", a, 6, "1.764534")
ck("7(a) limit", -a * (1.5 - L(C)), 6, "-1.710490")
ck("7(b)", 1.5 * a / hh, 6, "2.940890")
ck("7(c) 2^1.5", 2**1.5, 2, "2.83")
ck("7(c) zeta", mpmath.zeta(-0.5), 4, "-0.2079")
u = (0.1, 0.9, 0.9)
ck("7(d) s1", sum(math.sqrt(k) * u[k - 1] for k in (1, 2, 3)), 6, "2.931638")
ck("7(d) s2", sum(k * math.sqrt(k) * u[k - 1] for k in (1, 2, 3)), 6, "7.322122")
# 24.8
span("8(a)", D(1867, 12, 11), "Wednesday", D(1874, 4, 9), "Thursday", "2311 days")
cs("8(a) parts", f"{days(D(1867,12,11), D(1873,9,22))} + {days(D(1873,9,22), D(1873,9,25))} + {days(D(1873,9,25), D(1874,4,9))}", "2112 + 3 + 196")
span("8(b)", D(1867, 12, 11), "Wednesday", D(1873, 12, 1), "Monday", "2182 days")
span("8(c)", D(1873, 8, 30), "Saturday", D(1873, 9, 22), "Monday", "23 days")
cs("8(c) weeks", "%d weeks and %d days" % divmod(days(D(1873, 8, 30), D(1873, 9, 22)), 7), "3 weeks and 2 days")
cs("8(d)", f"{(90 - 1) * 8 + 1}", "713")
cs("8(d) 89x8", f"{89 * 8 + 1}", "713")

print(f"{n[0]} checks")
if fails:
    for f in fails:
        print("FAIL:", f)
    print(f"{len(fails)} failures")
    sys.exit(1)
print("PASS")
