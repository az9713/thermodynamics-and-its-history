"""Problems of chapter 13: recompute every number of the solutions (adapted from code/ch12/problems.py).
Run from ROOT: python -X utf8 code/ch13/problems.py [FILE]

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch13/chapter13.md. A date check also asserts the weekday that the problem names. The data are the printed numbers
of the chapter. Prints PASS or the failures.
"""
import datetime
import math
import sys

txt = open(sys.argv[1] if len(sys.argv) > 1 else "ch13/chapter13.md", encoding="utf-8").read()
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


# ---- 13.1 The duty of an engine
ft = 0.3048
a1 = 56e6 / 88 * ft
ck("1a kg m", a1, 1, "193963.6")
ck("1a units", a1 / 1000, 2, "193.96")
ck("1b", 30e6 / 88 * ft, 1, "103909.1")
ck("1c", (195 / (a1 / 1000) - 1) * 100, 2, "0.53")
cs("1d", D(1824, 6, 12).strftime("%A"), "Saturday")

# ---- 13.2 The book and the footnote of p. 54
ck("2a", 383 / 267, 4, "1.4345")
ck("2b", 267 / 383, 5, "0.69713")
ck("2b per cent", (0.700 / (267 / 383) - 1) * 100, 2, "0.41")
ck("2c 1/2", math.log(1 / 2) / math.log(115 / 116), 2, "80.06")
ck("2c 1/14", math.log(1 / 14) / math.log(115 / 116), 2, "304.81")
cs("2d round", f"{383 / 267:.2f}", "1.43")
ck("2d per cent", (1.44 / (383 / 267) - 1) * 100, 2, "0.39")

# ---- 13.3 The five numbers
ck("3a", 372 / 267, 4, "1.3933")
ck("3b 0,611", 0.611 * 1000 / 550, 4, "1.1109")
ck("3b 0,612", 0.612 * 1000 / 550, 4, "1.1127")
ck("3c", 0.254 * 1000 / 207, 4, "1.2271")
ck("3d", 3920 / 195, 2, "20.10")

# ---- 13.4 The days of 1824
cs("4a", f"{days(D(1824, 6, 12), D(1824, 6, 14))} days", "2 days")
cs("4b", f"{days(D(1824, 6, 14), D(1824, 7, 26))} days", "42 days")
cs("4c", f"{days(D(1824, 6, 12), D(1824, 7, 26))} days", "44 days")
cs("4d", f"{D(1824, 7, 26).strftime('%A')} and {D(1824, 7, 28).strftime('%A')}", "Monday and Wednesday")

# ---- 13.5 The notes and the course of Clément
cs("5a", f"{days(D(1824, 12, 6), D(1825, 1, 20))} days", "45 days")
cs("5b", D(1824, 12, 6).strftime("%A"), "Monday")
cs("5c", f"{days(D(1824, 6, 12), D(1832, 8, 24))} days", "2995 days")
cs("5d", D(1832, 8, 24).strftime("%A"), "Friday")

# ---- 13.6 The series of the note of pp. 189 to 190
p, v = 4.0, 2.0
phi = (1 - p ** -0.5) / v
ck("6a", phi, 4, "0.2500")
ck("6b", sum((-1) ** (k + 1) * (0.5 * math.log(p)) ** k / (math.factorial(k) * v) for k in range(1, 13)), 4, "0.2500")
ck("6c", 1 - math.exp(-0.5 * math.log(p)), 4, "0.5000")
Tv, Tp = 2 * p * v, v ** 2                       # T = p v^2
php = 0.5 * p ** -1.5 / v                        # d phi / dp
phv = -(1 - p ** -0.5) / v ** 2                  # d phi / dv
ck("6d", Tv * php - Tp * phv, 4, "1.0000")

# ---- 13.7 The numbers of the memoir
ck("7a", 1.410 * 267, 2, "376.47")
ck("7b", (456.0 / 376.5 - 1) * 100, 1, "21.1")
ck("7c", 1 / 0.00375, 2, "266.67")
ck("7d 1,076", 1 / 1.076, 4, "0.9294")
ck("7d 1,078", 1 / 1.078, 4, "0.9276")

# ---- 13.8 The prints and the readers
a, b = D(1832, 12, 31), D(1858, 3, 22)
wd("8a from", a, "Monday")
wd("8a to", b, "Monday")
cs("8a", f"{days(a, b)} days", "9212 days")
whole = b.year - a.year - ((b.month, b.day) < (a.month, a.day))
rest = days(a.replace(year=a.year + whole), b)
cs("8b", f"{whole} years and {rest} days", "25 years and 81 days")
ck("8c", (1.115 / 1.106 - 1) * 100, 2, "0.81")
cs("8d", f"{days(b, D(1864, 1, 28))} days", "2138 days")

# ---- 13.9 The notes of 1878
ck("9a", 1000 / 2.70, 2, "370.37")
ck("9b", 3500 / 27, 2, "129.63")
ck("9b 1/x", 27 / 3500, 5, "0.00771")
ck("9c", (426.93 - 370.37) / 426.93 * 100, 2, "13.25")
ck("9d", (425 / 370.37 - 1) * 100, 2, "14.75")

print(f"{n[0]} checks of the solutions")
for f in fails:
    print("FAIL:", f)
print("PASS" if not fails else "FAIL")
sys.exit(1 if fails else 0)
