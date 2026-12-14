"""Problems of chapter 19: recompute every number of the solutions (adapted from code/ch18/problems.py).
Run from ROOT: python -X utf8 -I code/ch19/problems.py [FILE]

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch19/chapter19.md. A date check also asserts the weekday that the problem names. The data are the printed numbers
of the chapter. Prints PASS or the failures.
"""
import datetime
import math
import sys

txt = open(sys.argv[1] if len(sys.argv) > 1 else "ch19/chapter19.md", encoding="utf-8").read()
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


# ---- 19.1
span("1a", D(1850, 2, 4), "Monday", D(1851, 4, 21), "Monday", "441 days")
span("1b", D(1851, 4, 21), "Monday", D(1853, 6, 2), "Thursday", "773 days")
ck("1c", 10000 / 0.00258, 0, "3875969")
ck("1d", 0.4227 / 0.00258, 2, "163.84")

# ---- 19.2
span("2a", D(1853, 6, 9), "Thursday", D(1853, 12, 5), "Monday", "179 days")
span("2b", D(1853, 12, 5), "Monday", D(1854, 1, 19), "Thursday", "45 days")
span("2c", D(1854, 12, 2), "Saturday", D(1854, 12, 5), "Tuesday", "3 days")
span("2d", D(1854, 12, 5), "Tuesday", D(1855, 2, 23), "Friday", "80 days")

# ---- 19.3
span("3a", D(1854, 1, 19), "Thursday", D(1859, 9, 22), "Thursday", "2072 days")
ck("3b", 24.60 / 8.4204, 3, "2.921")
ck("3c", math.log(412.5 / 312.5), 4, "0.2776")
ck("3d", 119669 / 847245, 5, "0.14124")

# ---- 19.4
span("4a", D(1855, 4, 25), "Wednesday", D(1856, 3, 20), "Thursday", "330 days")
m1 = 372.85 / 536.5 * (464.3 / 472.85 + 1.026 * math.log(47285 / 37285))
ck("4b", m1, 5, "0.85182")
ck("4c", 286.38 - 228.3, 2, "58.08")
ck("4d", 127.96 - 106.81, 2, "21.15")

# ---- 19.5
span("5a", D(1856, 3, 20), "Thursday", D(1857, 3, 22), "Sunday", "367 days")
ck("5b", 273 + 150, 0, "423")
ck("5c", 1 / 423.55, 7, "0.0023610")
ck("5d", (423 - 323) / 423, 4, "0.2364")

# ---- 19.6
span("6a", D(1856, 5, 12), "Monday", D(1856, 10, 20), "Monday", "161 days")
span("6b", D(1856, 10, 20), "Monday", D(1856, 11, 16), "Sunday", "27 days")
ck("6c", 1.5 / 1.010, 3, "1.485")
ck("6d", 10333 * 0.2, 1, "2066.6")

# ---- 19.7
span("7a", D(1857, 7, 10), "Friday", D(1857, 10, 28), "Wednesday", "110 days")
span("7b", D(1857, 3, 22), "Sunday", D(1857, 7, 10), "Friday", "110 days")
ck("7c", 1 - 0.85165, 5, "0.14835")
span("7d", D(1857, 7, 13), "Monday", D(1857, 10, 28), "Wednesday", "107 days")

# ---- 19.8
span("8a", D(1855, 11, 7), "Wednesday", D(1855, 12, 10), "Monday", "33 days")
span("8b", D(1857, 5, 1), "Friday", D(1857, 10, 28), "Wednesday", "180 days")
span("8c", D(1858, 3, 31), "Wednesday", D(1858, 4, 14), "Wednesday", "14 days")
span("8d", D(1858, 4, 14), "Wednesday", D(1859, 9, 22), "Thursday", "526 days")

# ---- 19.9
span("9a", D(1858, 3, 31), "Wednesday", D(1859, 9, 22), "Thursday", "540 days")
t0 = 180 / 0.365
ck("9b", t0, 1, "493.2")
ck("9c", 1.365 * t0, 1, "673.2")
ck("9d", t0 - 32, 1, "461.2")

# ---- 19.10
span("10a", D(1859, 9, 22), "Thursday", D(1865, 4, 24), "Monday", "2041 days")
pm = lambda r: 17 / r - 16 * r ** (-17 / 16)
ck("10b", pm(4), 3, "0.582")
ck("10c", pm(2), 3, "0.839")
ck("10d", round((15.1 + 10.95) / 2, 6), 3, "13.025")

print(f"{n[0]} checks")
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("PASS")
