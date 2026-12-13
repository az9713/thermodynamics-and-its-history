"""Problems of chapter 14: recompute every number of the solutions (adapted from code/ch13/problems.py).
Run from ROOT: python -X utf8 -I code/ch14/problems.py [FILE]

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch14/chapter14.md. A date check also asserts the weekday that the problem names. The data are the printed numbers
of the chapter. Prints PASS or the failures.
"""
import datetime
import math
import sys

txt = open(sys.argv[1] if len(sys.argv) > 1 else "ch14/chapter14.md", encoding="utf-8").read()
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


# ---- 14.1 The coefficient and the election
R100 = 1.3665
alpha = (R100 - 1) / 100
ck("1a alpha", alpha, 6, "0.003665")
ck("1a 1/alpha", 1 / alpha, 3, "272.851")
ck("1b", (0.375 / 0.3665 - 1) * 100, 2, "2.32")
a, b = D(1840, 7, 6), D(1878, 11, 30)
wd("1c from", a, "Monday")
wd("1c to", b, "Saturday")
cs("1c", f"{days(a, b)} days", "14026 days")
c = D(1840, 12, 11)
wd("1d", c, "Friday")
cs("1d", f"{days(a, c)} days", "158 days")

# ---- 14.2 The five series of air
ck("2a", 1.36706 - 1.36623, 5, "0.00083")
ck("2b", (0.003670 / 0.003665 - 1) * 100, 2, "0.14")
a, b, c = D(1841, 4, 12), D(1841, 11, 25), D(1841, 12, 13)
wd("2c a", a, "Monday")
wd("2c b", b, "Thursday")
wd("2c c", c, "Monday")
cs("2c", f"{days(a, b)} and {days(b, c)} days", "227 and 18 days")
ck("2d", ((11 / 30) / 0.3665 - 1) * 100, 3, "0.045")

# ---- 14.3 The litre, the mercury and the thermometers
ck("3a", 1 / (0.018153 / 100), 0, "5509")
ck("3b", 1.097625 / 0.003665, 3, "299.488")
ck("3c", (1.293205 / 1.2931878 - 1) * 1e6, 1, "13.3")
ck("3d", (299.488 / 292.70 - 1) * 100, 2, "2.32")

# ---- 14.4 The laboratory
ck("4a", 28 * 760, 0, "21280")
ck("4b", 20926.40 / 760, 3, "27.535")
a, b = D(1839, 5, 18), D(1847, 12, 20)
cs("4c", f"{days(a, b)} days", "3138 days")
wd("4d", D(1844, 4, 1), "Monday")

# ---- 14.5 The total heat and the heat of water
ck("5a", 606.5 + 0.305 * 100, 1, "637.0")
Q100 = 100 + 0.00002 * 100 ** 2 + 0.0000003 * 100 ** 3
ck("5b", Q100, 1, "100.5")
ck("5c", 606.5 + 0.305 * 100 - Q100, 1, "536.5")
a, b = D(1845, 12, 15), D(1853, 4, 18)
wd("5d from", a, "Monday")
wd("5d to", b, "Monday")
cs("5d", f"{days(a, b)} days", "2681 days")

# ---- 14.6 The pressure of saturated steam
ck("6a", 19097.04 / 760, 3, "25.128")
ck("6b", 760 / 29.1, 3, "26.117")
ck("6c", (27.189 / (760 / 29.1) - 1) * 100, 2, "4.11")
ck("6d", (272.851 - 267) / 272.851 * 100, 2, "2.14")

# ---- 14.7 Mariotte's law
mu, z = 4.63e-6, 25.0
closed = mu / 2 * (z - 1.52) * z * 1000
opened = mu / 2 * z * z * 1000
ck("7a", closed, 4, "1.3589")
ck("7b open", opened, 4, "1.4469")
ck("7b difference", opened - closed, 4, "0.0880")
ck("7c", 1 / (1 + 0.00122), 5, "0.99878")
a, b = D(1845, 12, 15), D(1846, 11, 2)
wd("7d from", a, "Monday")
wd("7d to", b, "Monday")
cs("7d", f"{days(a, b)} days", "322 days")

# ---- 14.8 The heat of engines and the specific heat of air
a, b = D(1853, 4, 18), D(1858, 4, 19)
wd("8a from", a, "Monday")
wd("8a to", b, "Monday")
cs("8a", f"{days(a, b)} days", "1827 days")
ck("8b", (0.2669 / 0.2375 - 1) * 100, 2, "12.38")
ck("8c", (1 - 0.2296 / 0.2375) * 100, 2, "3.33")
ck("8d", (0.2377 / 0.2375 - 1) * 100, 3, "0.084")

# ---- 14.9 The speed of sound and the mechanical equivalent of heat
ck("9a", (330.6 / 279.955) ** 2, 5, "1.39453")
ck("9b", (436.08 / 426.93 - 1) * 100, 2, "2.14")
ck("9c Joule", (436.08 / 425 - 1) * 100, 2, "2.61")
ck("9c Mayer", (436.08 / 365 - 1) * 100, 2, "19.47")
a, b = D(1878, 1, 19), D(1878, 11, 30)
wd("9d from", a, "Saturday")
wd("9d to", b, "Saturday")
cs("9d", f"{days(a, b)} days", "315 days")

# ---- 14.10 The days and the stories
a, b = D(1871, 1, 19), D(1878, 1, 19)
wd("10a from", a, "Thursday")
wd("10a to", b, "Saturday")
cs("10a", f"{days(a, b)} days", "2557 days")
cs("10b", f"{days(D(1810, 7, 21), b)} days and {b.year - 1810 - ((b.month, b.day) < (7, 21))} years", "24654 days and 67 years")
wd("10c", D(1878, 1, 22), "Tuesday")
cs("10c", f"{days(b, D(1878, 1, 22))} days", "3 days")
wd("10d", D(1881, 3, 14), "Monday")
cs("10d", f"{days(b, D(1881, 3, 14))} days", "1150 days")

print(f"{n[0]} checks of the solutions")
for f in fails:
    print("FAIL:", f)
print("PASS" if not fails else "FAIL")
sys.exit(1 if fails else 0)
