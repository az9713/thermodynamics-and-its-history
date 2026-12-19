"""Problems of chapter 23: recompute every number of the solutions (adapted from code/ch22/problems.py).
Run from ROOT: python -X utf8 -I code/ch23/problems.py [FILE]

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch23/chapter23.md. A date check also asserts the weekday that the problem names. The data are the printed numbers
and dates of the chapter. Prints PASS or the failures.
"""
import datetime
import math
import sys
from fractions import Fraction
from functools import reduce

txt = open(sys.argv[1] if len(sys.argv) > 1 else "ch23/chapter23.md", encoding="utf-8").read()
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


D = datetime.date
Lt = 0.975
span("1(a)", D(1865, 10, 12), "Thursday", D(1866, 5, 31), "Thursday", "231 days")
span("1(b)", D(1865, 10, 12), "Thursday", D(1866, 12, 17), "Monday", "431 days")
ck("1(c)", 3 * math.sqrt(2) / 4, 4, "1.0607")
ck("1(d)", 8 * 140 / 1155, 4, "0.9697")
span("2(a)", D(1865, 10, 12), "Thursday", D(1868, 7, 14), "Tuesday", "1006 days")
d_ = 7.3e-5 / 60            # mm
ck("2(b)", 1 / d_ ** 3 / 1e17, 2, "5.55")
ck("2(c)", 1e18 / (1 / d_ ** 3), 2, "1.80")
ck("2(d)", 1e21 / 8.66e17, 0, "1155")
span("3(a)", D(1868, 7, 14), "Tuesday", D(1870, 3, 31), "Thursday", "625 days")
ck("3(b)", 5.97e21 / 6e21, 4, "0.9950")
span("3(c)", D(1870, 3, 10), "Thursday", D(1870, 3, 31), "Thursday", "21 days")
ck("3(d)", 6e21 / 8.66e17, 0, "6928")
span("4(a)", D(1870, 3, 10), "Thursday", D(1870, 5, 12), "Thursday", "63 days")
ck("4(b)", Lt ** 2 * math.log(10) / math.pi ** 2, 6, "0.221781")
ck("4(c)", math.pi ** 2 * 0.0595 * 1 / Lt ** 2, 4, "0.6177")
ck("4(d)", Lt ** 2 / (math.pi ** 2 * 0.0595), 2, "1.62")
span("5(a)", D(1872, 10, 19), "Saturday", D(1873, 8, 14), "Thursday", "299 days")
ck("5(b)", (19e18) ** (-1 / 3) * 1e8, 2, "37.48")
ck("5(c)", 19e18 / 6.93e18, 2, "2.74")
ck("5(d)", 19e18 * 4.6e-24 / 0.00008954, 4, "0.9761")
span("6(a)", D(1873, 8, 14), "Thursday", D(1873, 9, 22), "Monday", "39 days")
V_ = math.sqrt(3 * 1.01325e6 / 0.00008954) / 100
ck("6(b)", V_, 1, "1842.5")
ck("6(c)", 1859 / V_, 3, "1.009")
ck("6(d)", 1859 / math.sqrt(8.5), 1, "637.6")
ck("7(a)", 1e21 / 8.66e17, 0, "1155")
ck("7(b)", 19e18 / 8.66e17, 1, "21.9")
ck("7(c)", 1e21 / 19e18, 1, "52.6")
ck("7(d)", 6e21 / 19e18, 0, "316")
span("8(a)", D(1865, 10, 12), "Thursday", D(1899, 11, 5), "Sunday", "12442 days")
ck("8(b)", 1e20 / 8.66e17, 1, "115.5")
ck("8(c)", 1e20 / 2.68678e19, 2, "3.72")
span("8(d)", D(1895, 7, 8), "Monday", D(1895, 10, 29), "Tuesday", "113 days")

print(f"{n[0]} checks")
if fails:
    for f in fails:
        print("FAIL:", f)
    print(f"{len(fails)} failures")
    sys.exit(1)
print("PASS")
