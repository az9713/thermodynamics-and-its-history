"""Problems of chapter 15: recompute every number of the solutions (adapted from code/ch14/problems.py).
Run from ROOT: python -X utf8 -I code/ch15/problems.py [FILE]

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch15/chapter15.md. A date check also asserts the weekday that the problem names. The data are the printed numbers
of the chapter. Prints PASS or the failures.
"""
import datetime
import sys

txt = open(sys.argv[1] if len(sys.argv) > 1 else "ch15/chapter15.md", encoding="utf-8").read()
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


# ---- 15.1 Mayer 1842
ck("1a above 365", (436.08 / 365 - 1) * 100, 2, "19.47")
ck("1a above 425", (436.08 / 425 - 1) * 100, 2, "2.61")
E = 1033 * (1 / 274) / (0.0013 * 0.267 * (1 - 1 / 1.421)) / 100
ck("1b", E, 3, "366.612")
a, b = D(1842, 5, 31), D(1878, 11, 30)
wd("1c from", a, "Tuesday")
wd("1c to", b, "Saturday")
cs("1c", f"{days(a, b)} days", "13332 days")
c = D(1814, 11, 25)
wd("1d", c, "Friday")
cs("1d", f"{days(c, a)} days", "10049 days")

# ---- 15.2 Joule 1843
ck("2a", 838 * 0.54864, 2, "459.76")
ck("2b", (838 * 0.54864 / 426.935 - 1) * 100, 2, "7.69")
a, b, c = D(1840, 12, 17), D(1842, 5, 31), D(1843, 8, 21)
wd("2c a", a, "Thursday")
wd("2c c", c, "Monday")
cs("2c", f"{days(a, c)} days, {days(a, b)} and {days(b, c)} days", "977 days, 530 and 447 days")
ck("2d range", 1040 - 587, 0, "453")
ck("2d per cent", (1040 - 587) / 838 * 100, 0, "54")

# ---- 15.3 Mayer 1845 and Holtzmann
ck("3a", (1.421 / 1.415 - 1) * 100, 2, "0.42")
ck("3b", 7955 * 0.003668 / 0.078, 2, "374.09")
ck("3c", (374 / 367 - 1) * 100, 1, "1.9")
a, b = D(1843, 8, 21), D(1845, 9, 17)
wd("3d from", a, "Monday")
wd("3d to", b, "Wednesday")
cs("3d", f"{days(a, b)} days", "758 days")

# ---- 15.4 Joule 1845 to 1847
ck("4a", 6080.4 / 7.7747, 2, "782.08")
ck("4b", (781.5 + 782.1) / 2, 1, "781.8")
ck("4c", 775 * 0.54864, 2, "425.20")
a, b = D(1845, 8, 6), D(1847, 7, 23)
wd("4d from", a, "Wednesday")
wd("4d to", b, "Friday")
cs("4d", f"{days(a, b)} days", "716 days")

# ---- 15.5 Helmholtz 1847
ck("5a", (0.9807 / 0.904 - 1) * 100, 1, "8.5")
ck("5b", 374 / 452, 3, "0.827")
ck("5c mean", (481 + 464 + 479) / 3, 2, "474.67")
ck("5c ratio", 374 / ((481 + 464 + 479) / 3), 3, "0.788")
cs("5d", f"{days(D(1842, 5, 31), D(1847, 7, 23))} days", "1879 days")

# ---- 15.6 Joule 1850
ck("6a", 772.692 * 0.54864, 2, "423.93")
ck("6b", (772.692 * 0.54864 / 426.935 - 1) * 100, 2, "-0.70")
ck("6c", 772 * 0.54864, 2, "423.55")
a = D(1849, 6, 4)
wd("6d", a, "Monday")
cs("6d", f"{days(D(1847, 7, 23), a)} days, {days(a, D(1849, 6, 6))} days and {days(a, D(1849, 6, 21))} days", "682 days, 2 days and 17 days")

# ---- 15.7 The Comptes rendus
a, b = D(1848, 10, 16), D(1849, 6, 6)
wd("7a from", a, "Monday")
wd("7a to", b, "Wednesday")
cs("7a", f"{days(a, b)} days", "233 days")
a, b = D(1849, 11, 12), D(1855, 2, 5)
wd("7b from", a, "Monday")
wd("7b to", b, "Monday")
cs("7b", f"{days(a, b)} days", "1911 days")
ck("7c above 367", (423.5 / 367 - 1) * 100, 2, "15.40")
ck("7c above 365", (423.5 / 365 - 1) * 100, 2, "16.03")
ck("7d", 367 / 423.5 * 100, 1, "86.7")

# ---- 15.8 Side by side
ck("8a", 1000 / 2.70, 2, "370.37")
ck("8b", (425 / 423.85 - 1) * 100, 2, "0.27")
a, b = D(1814, 11, 25), D(1878, 3, 20)
wd("8c to", b, "Wednesday")
cs("8c", f"{days(a, b)} days", "23126 days")
w, x = [9188, 504.76, 12097.7], [773.136, 766.97, 773.99]
ck("8d", sum(p * q for p, q in zip(w, x)) / sum(w), 3, "773.467")
a = D(1848, 6, 5)
wd("8e from", a, "Monday")
cs("8e", f"{days(a, D(1878, 11, 30))} days", "11135 days")

print(f"{n[0]} checks")
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("PASS")
