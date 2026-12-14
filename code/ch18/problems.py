"""Problems of chapter 18: recompute every number of the solutions (adapted from code/ch16/problems.py).
Run from ROOT: python -X utf8 -I code/ch18/problems.py [FILE]

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch18/chapter18.md. A date check also asserts the weekday that the problem names. The data are the printed numbers
of the chapter. Prints PASS or the failures.
"""
import datetime
import math
import sys

txt = open(sys.argv[1] if len(sys.argv) > 1 else "ch18/chapter18.md", encoding="utf-8").read()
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


E = .003665
a = 1 / E
J = 1390

# ---- 18.1
m1 = D(1851, 12, 15)
span("1a", m1, "Monday", D(1852, 4, 19), "Monday", "126 days")
span("1b", m1, "Monday", D(1852, 12, 11), "Saturday", "362 days")
ck("1c", 1 / E, 3, "272.851")
cs("1d", f"{J * E:.3f} and {4.97 / (J * E):.3f}", "5.094 and 0.976")

# ---- 18.2
m2 = D(1852, 4, 19)
span("2a", m2, "Monday", D(1852, 9, 3), "Friday", "137 days")
span("2b", m2, "Monday", D(1853, 1, 14), "Friday", "270 days")
S, T = 100, 0
R = (T + a) / (S + a)
cs("2c", f"{R:.4f} and {1 - R:.4f}", "0.7318 and 0.2682")
ck("2d", math.sqrt((0 + a) * (100 + a)) - a, 2, "46.10")

# ---- 18.3
m3 = D(1852, 9, 3)
span("3a", D(1852, 7, 13), "Tuesday", m3, "Friday", "52 days")
wd("3b to 1", D(1852, 12, 11), "Saturday")
wd("3b to 2", D(1852, 12, 24), "Friday")
cs("3b", f"{days(m3, D(1852, 12, 11))} days and {days(m3, D(1852, 12, 24))} days", "99 days and 112 days")
span("3c", m3, "Friday", D(1853, 6, 15), "Wednesday", "285 days")
span("3d", m2, "Monday", D(1853, 6, 15), "Wednesday", "422 days")

# ---- 18.4
ck("4a", .1079 / 6.345, 4, "0.0170")
ck("4b", 289.68 - 16, 2, "273.68")
ck("4c", 2117 / 144, 3, "14.701")
ck("4d", 289.68 - 289.33, 2, "0.35")

# ---- 18.5
span("5a", D(1853, 1, 17), "Monday", D(1854, 1, 19), "Thursday", "367 days")
span("5b", D(1854, 1, 19), "Thursday", D(1854, 5, 1), "Monday", "102 days")
ck("5c", 274.6 - 272.5, 1, "2.1")
ck("5d", 1 * (100 - (-272.5)), 1, "372.5")

# ---- 18.6
theta = lambda t: 100 * (math.log(273 + t) - math.log(273)) / (math.log(373) - math.log(273))
cs("6a", f"{theta(50):.3f} and {theta(200):.3f}", "53.886 and 176.101")
ck("6b", theta(100), 3, "100.000")
span("6c", D(1854, 5, 1), "Monday", D(1854, 5, 9), "Tuesday", "8 days")
ck("6d", 274.6 - 273.7, 1, "0.9")

# ---- 18.7
ck("7a", a + 100, 3, "372.851")
q2 = -100 * a / (a + 100)
ck("7b", q2, 2, "-73.18")
ck("7c", round(100 / (a + 100) + q2 / a, 9), 3, "0.000")
ck("7d", 1 / J, 7, "0.0007194")

# ---- 18.8
span("8a", D(1855, 7, 24), "Tuesday", D(1856, 5, 12), "Monday", "293 days")
span("8b", D(1856, 5, 12), "Monday", D(1856, 10, 20), "Monday", "161 days")
span("8c", D(1856, 10, 20), "Monday", D(1856, 11, 16), "Sunday", "27 days")
span("8d", D(1856, 11, 16), "Sunday", D(1862, 1, 27), "Monday", "1898 days")

# ---- 18.9
tt = lambda V: V ** 2 / (math.pi * 400 * (1 / 50) ** 2)
ck("9a", tt(7000) / 1e6, 1, "97.5")
ck("9b", tt(10000) / 1e6, 1, "198.9")
ck("9c", (141 / 137.7 - 1) * 100, 1, "2.4")
span("9d", D(1863, 8, 25), "Tuesday", D(1865, 4, 24), "Monday", "608 days")

# ---- 18.10
m10 = D(1865, 4, 24)
span("10a", m10, "Monday", D(1865, 8, 22), "Tuesday", "120 days")
span("10b", D(1865, 8, 22), "Tuesday", D(1865, 11, 15), "Wednesday", "85 days")
span("10c", m10, "Monday", D(1867, 9, 23), "Monday", "882 days")
span("10d", D(1856, 11, 16), "Sunday", m10, "Monday", "3081 days")

print(f"{n[0]} checks")
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("PASS")
