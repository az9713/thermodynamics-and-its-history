"""Problems of chapter 16: recompute every number of the solutions (adapted from code/ch15/problems.py).
Run from ROOT: python -X utf8 -I code/ch16/problems.py [FILE]

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch16/chapter16.md. A date check also asserts the weekday that the problem names. The data are the printed numbers
of the chapter. Prints PASS or the failures.
"""
import datetime
import math
import sys

txt = open(sys.argv[1] if len(sys.argv) > 1 else "ch16/chapter16.md", encoding="utf-8").read()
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


def wd(label, date, name, named=True):
    """the weekday of a date, and (when the problem names it) the phrase 'Weekday d Month year' in the Problems"""
    n[0] += 1
    if date.strftime("%A") != name:
        fails.append(f"{label}: {date} is a {date.strftime('%A')}, the text says {name}")
    if named:
        phrase = f"{name} {date.day} {date.strftime('%B')} {date.year}"
        if phrase not in prob:
            fails.append(f"{label}: {phrase!r} not in the Problems")


# ---- 16.1 The definition of 1848
a, b = D(1848, 6, 5), D(1878, 11, 30)
wd("1a from", a, "Monday")
wd("1a to", b, "Saturday")
cs("1a", f"{days(a, b)} days", "11135 days")
c = D(1824, 6, 26)
wd("1b", c, "Saturday")
cs("1b", f"{days(c, a)} days", "8745 days")
theta = lambda t: 100 * (math.log(273 + t) - math.log(273)) / (math.log(373) - math.log(273))
ck("1c at 50", theta(50), 3, "53.886")
ck("1c at 200", theta(200), 3, "176.101")
ck("1d", 135.7 * 3.2808, 2, "445.20")

# ---- 16.2 The Note of p. 317
ck("2a", 79 * 135.7, 1, "10720.3")
ck("2b", 10700 * 3.2808, 1, "35104.6")
ck("2c", 33000 / 35100, 3, "0.940")
ck("2d mkg", 435.695 / 3.2808, 2, "132.80")
ck("2d per cent", (435.695 / 3.2808 / 135.7 - 1) * 100, 2, "-2.14")

# ---- 16.3 Gordon's copy and the reading of the Account
a, b = D(1848, 6, 5), D(1849, 1, 2)
wd("3a to", b, "Tuesday")
cs("3a", f"{days(a, b)} days", "211 days")
w_, j_ = D(1824, 6, 26), D(1822, 2, 16)
wd("3b w", w_, "Saturday")
wd("3b j", j_, "Saturday")
cs("3b", f"{days(w_, b)} days and {days(j_, b)} days; {days(j_, w_)} days", "8956 days and 9817 days; 861 days")
e = D(1849, 4, 30)
wd("3c to", e, "Monday", named=True)
cs("3c", f"{days(b, e)} days", "118 days")
f_ = D(1881, 11, 5)
wd("3d to", f_, "Saturday")
cs("3d", f"{days(b, f_)} days", "11995 days")

# ---- 16.4 Tables I and II of the Account
ck("4a", (3 * 4.960 - 4.946) / 2, 3, "4.967")
cs("4b", f"{253 / 440 * 100:.1f} per cent and {253 / 377 * 100:.1f} per cent", "57.5 per cent and 67.1 per cent")
cs("4c", f"{3.2808 / 4.510:.4f} and {3.2808 / 3.449:.4f}", "0.7275 and 0.9512")
ck("4d", (440 / 372.9 - 1) * 100, 1, "18.0")

# ---- 16.5 The two brothers and the freezing point
ck("5a", .087 / (4925 * 4.97) * 2120, 6, "0.007535")
ck("5b", 760 * 2.7896, 3, "2120.096")
cs("5c", f"{7.5 / 71:.4f} and {16.5 / 71:.4f}", "0.1056 and 0.2324")
g = D(1850, 1, 21)
wd("5d to", g, "Monday")
cs("5d", f"{days(b, g)} days", "384 days")

# ---- 16.6 The notes of 1851 and 1881
ck("6a", 772 * 1.8, 1, "1389.6")
cs("6b", f"{253 / 1390:.4f} and {377.1 / 1390:.4f}", "0.1820 and 0.2713")
h = D(1851, 3, 15)
wd("6c from", h, "Saturday")
cs("6c", f"{days(h, f_)} days", "11193 days")
i = D(1881, 11, 4)
wd("6d to", i, "Friday")
cs("6d", f"{days(a, i)} days", "12205 days")

print(f"{n[0]} checks")
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("PASS")
