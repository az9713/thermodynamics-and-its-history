"""Problems of chapter 22: recompute every number of the solutions (adapted from code/ch20/problems.py).
Run from ROOT: python -X utf8 -I code/ch22/problems.py [FILE]

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch22/chapter22.md. A date check also asserts the weekday that the problem names. The data are the printed numbers
and dates of the chapter. Prints PASS or the failures.
"""
import datetime
import math
import sys
from fractions import Fraction
from functools import reduce

txt = open(sys.argv[1] if len(sys.argv) > 1 else "ch22/chapter22.md", encoding="utf-8").read()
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
span("1(a)", D(1859, 9, 21), "Wednesday", D(1860, 9, 3), "Monday", "348 days")
span("1(b)", D(1859, 5, 30), "Monday", D(1859, 9, 21), "Wednesday", "114 days")
span("1(c)", D(1858, 3, 12), "Friday", D(1859, 9, 21), "Wednesday", "558 days")
ck("1(d)", 2 * math.sqrt(2) * 930 / math.sqrt(math.pi), 2, "1484.07")
span("2(a)", D(1859, 9, 21), "Wednesday", D(1860, 4, 25), "Wednesday", "217 days")
ck("2(b)", 3 * math.sqrt(2) / 4, 4, "1.0607")
span("2(c)", D(1860, 4, 25), "Wednesday", D(1860, 9, 3), "Monday", "131 days")
span("2(d)", D(1860, 4, 25), "Wednesday", D(1862, 4, 21), "Monday", "726 days")
ck("3(a)", 2 / (3 * (1.408 - 1)), 4, "1.6340")
ck("3(b)", 1 + 2 / (3 * 2), 4, "1.3333")
ck("3(c)", 2 / (3 * (1.409 - 1)), 4, "1.6300")
ck("3(d)", 1.409 / 1.408, 4, "1.0007")
ck("4(a)", (1505 * 12) / (3 * 0.116 ** 2), 0, "447384")
ck("4(b)", 1505 * 12 * 447000, 0, "8072820000")
ck("4(c)", 1505 / 1484.07, 4, "1.0141")
ck("4(d)", (1484.07 * 12) / (3 * 0.116 ** 2), 0, "441162")
span("5(a)", D(1860, 1, 1), "Sunday", D(1866, 2, 8), "Thursday", "2230 days")
ck("5(b)", 477360000 / 0.0936, 0, "5100000000")
ck("5(c)", 0.007802 * 12, 6, "0.093624")
ck("5(d)", 5100000000 / 5099100000, 5, "1.00018")
ck("6(a)", (math.pi / 2) * 5.28 ** 4, 2, "1220.83")
ck("6(b)", 1112.8 / ((math.pi / 2) * 5.28 ** 4), 4, "0.9115")
ck("6(c)", (185 + 461) / (51 + 461), 5, "1.26172")
span("6(d)", D(1865, 11, 23), "Thursday", D(1866, 2, 8), "Thursday", "77 days")
span("7(a)", D(1862, 4, 21), "Monday", D(1866, 5, 31), "Thursday", "1501 days")
ck("7(b)", (14 / 3600) / (11 / 4000000), 1, "1414.1")
ck("7(c)", 11 * 3600 / 4000000, 4, "0.0099")
ck("7(d)", (1 / 400000) / (1 / 447000), 4, "1.1175")
span("8(a)", D(1866, 5, 16), "Wednesday", D(1866, 5, 31), "Thursday", "15 days")
s_ = 1.0025
ck("8(b)", (2 * s_ + 3) / (2 * s_ - 1), 2, "4.98")
ck("8(c)", (5 + 3) / (2 * (5 - 1)), 0, "1")
ck("8(d)", (3 + 3) / (2 * (3 - 1)), 1, "1.5")
span("9(a)", D(1866, 12, 17), "Monday", D(1867, 3, 7), "Thursday", "80 days")
span("9(b)", D(1866, 5, 31), "Thursday", D(1866, 12, 17), "Monday", "200 days")
g_over_R = 32.174 / (918.6 ** 2 / 274.6) * 3280.84
ck("9(c)", g_over_R, 2, "34.35")
beta_ = (2 / 3) / (1.409 - 1)
ck("9(d)", 2 / (3 * beta_ + 2) * g_over_R, 2, "9.97")

print(f"{n[0]} checks")
if fails:
    for f in fails:
        print("FAIL:", f)
    print(f"{len(fails)} failures")
    sys.exit(1)
print("PASS")
