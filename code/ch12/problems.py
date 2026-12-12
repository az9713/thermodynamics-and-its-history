"""Problems of chapter 12: recompute every number of the solutions (adapted from code/ch10/problems.py).
Run from ROOT: python -X utf8 code/ch12/problems.py

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch12/chapter12.md. A date check also asserts the weekday that the problem names. The data are the printed numbers
of the chapter. Prints PASS or the failures.
"""
import datetime
import math

txt = open("ch12/chapter12.md", encoding="utf-8").read()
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
    """the weekday that a problem names for a date"""
    n[0] += 1
    if date.strftime("%A") != name:
        fails.append(f"{label}: {date} is a {date.strftime('%A')}, the problem says {name}")
    d = date.day
    phrase = f"{name} {d} {date.strftime('%B')} {date.year}"
    if phrase not in prob:
        fails.append(f"{label}: {phrase!r} not in the Problems")


# ---- 12.1 The thermometers and the prize
v100 = 1.3750
ck("1a V=1.2", 100 * (1.2 - 1) / (v100 - 1), 4, "53.3333")
ck("1a V=1.375", 100 * (v100 - 1) / (v100 - 1), 0, "100")
ck("1b 8.23", (8 + 1 / 3 - 8.23) / (8 + 1 / 3) * 100, 2, "1.24")
ck("1b 7.30", (8 + 1 / 3 - 7.30) / (8 + 1 / 3) * 100, 2, "12.40")
wd("1c from", D(1815, 5, 29), "Monday")
wd("1c to", D(1818, 3, 16), "Monday")
cs("1c days", f"{days(D(1815, 5, 29), D(1818, 3, 16))} days", "1022 days")
v = [0, 1.30, 2.95, 4.95, 7.30]
fd = [round(v[i + 1] - v[i], 2) for i in range(4)]
sd = [round(fd[i + 1] - fd[i], 2) for i in range(3)]
cs("1d first", ", ".join(f"{x:.2f}" for x in fd[:3]) + " and " + f"{fd[3]:.2f}", "1.30, 1.65, 2.00 and 2.35")
cs("1d second", ", ".join(f"{x:.2f}" for x in sd[:2]) + " and " + f"{sd[2]:.2f}", "0.35, 0.35 and 0.35")

# ---- 12.2 The law of cooling
ck("2a a", 1.165 ** (1 / 20), 6, "1.007665")
ck("2a 1.0077^20", 1.0077 ** 20, 4, "1.1658")
ck("2b", 2 ** 1.233, 4, "2.3506")
ck("2c air", math.log2(1.366), 4, "0.4500")
ck("2c hydrogen", math.log2(1.301), 4, "0.3796")
ck("2d", 2.374 / 0.416, 4, "5.7067")

# ---- 12.3 Petit's paper
ck("3a work", 1.7 * 10, 0, "17")
ck("3a ratio", 72.2 / 17, 3, "4.247")
ck("3b", 1925 * 0.0375, 4, "72.1875")
ck("3c", 666 / 0.267, 1, "2494.4")


def fw(x, M=1.0, u=1.0):
    return M * u * u - M * x * x - M * (u - x) ** 2


ck("3d 0.4", fw(0.4), 2, "0.48")
ck("3d 0.5", fw(0.5), 2, "0.50")
ck("3d 0.6", fw(0.6), 2, "0.48")
n[0] += 1
if not all(fw(0.5) > fw(0.5 + h) and fw(0.5) > fw(0.5 - h) for h in (0.01, 0.1, 0.3)):
    fails.append("3d: the maximum is not at x = u/2")

# ---- 12.4 The water
xi1 = 100 * (9.052 - 8.051) / 8.051
ck("4a", xi1, 4, "12.4332")
mean3 = (12.434 + 12.601 + 12.418) / 3
ck("4b mean", mean3, 4, "12.4843")
ck("4b difference", 12.488 - mean3, 4, "0.0037")
ck("4c", 100 * 11.06 / 88.94, 5, "12.43535")
ck("4d half of 12.488", 12.488 / 2, 4, "6.2440")
ck("4d half of the mean", mean3 / 2, 4, "6.2422")

# ---- 12.5 The table of p. 403
pt = 0.0314 * 11.16
ck("5a product", pt, 6, "0.350424")
ck("5a per cent", (0.3740 - pt) / pt * 100, 2, "6.73")
su = 0.1880 * 2.011
ck("5b product", su, 6, "0.378068")
ck("5b per cent", (su - 0.3752846) / 0.3752846 * 100, 2, "0.74")
wd("5c from", D(1818, 3, 16), "Monday")
wd("5c to", D(1819, 4, 12), "Monday")
cs("5c days", f"{days(D(1818, 3, 16), D(1819, 4, 12))} days", "392 days")
K, P1, P2 = 1.2, 0.30, 0.40
ck("5d f1", K / P1, 4, "4.0000")
ck("5d f2", K / P2, 4, "3.0000")
ck("5d ratio", (K / P1) / (K / P2), 4, "1.3333")
n[0] += 1
if abs((K / P1) / (K / P2) - P2 / P1) > 1e-12:
    fails.append("5d: f1/f2 is not P2/P1")

# ---- 12.6 The weights and Petit's death
ck("6a", 11.16 / 12.15226, 4, "0.9183")
ck("6b", 1.5057 / 0.3782, 4, "3.9812")
wd("6c a", D(1819, 4, 12), "Monday")
wd("6c b", D(1820, 6, 21), "Wednesday")
wd("6c c", D(1823, 1, 27), "Monday")
cs("6c first", f"{days(D(1819, 4, 12), D(1820, 6, 21))} days", "436 days")
cs("6c second", f"{days(D(1820, 6, 21), D(1823, 1, 27))} days", "950 days")
cs("6d", f"{6 ** 13}", "13060694016")

# ---- 12.7 Dulong's pipe
ck("7a", (333.0 / 279.29) ** 2, 4, "1.4216")
ck("7b 1/beta", 1 / 0.00375, 2, "266.67")
ck("7b compression", 0.421 * (1 / 0.00375) / 267, 4, "0.4205")
wd("7c from", D(1823, 10, 9), "Thursday")
cs("7c days", f"{days(D(1823, 10, 9), D(1828, 5, 18))} days", "1683 days")
cs("7c weekday", f"18 May 1828 is a {D(1828, 5, 18).strftime('%A')}", "18 May 1828 is a Sunday")
ck("7d", 0.421 / 0.337, 4, "1.2493")

# ---- 12.8 The steam and Boyle's rule
ck("8a", 18.1894 / 0.76, 4, "23.9334")
b = 501.3 * 76 / 2023.666
ck("8b value", b, 4, "18.8266")
ck("8b difference", 18.872 - b, 4, "0.0454")
wd("8c from", D(1823, 1, 27), "Monday")
wd("8c to", D(1823, 10, 9), "Thursday")
cs("8c days", f"{days(D(1823, 1, 27), D(1823, 10, 9))} days", "255 days")
tau = (50 ** (1 / 5) - 1) / 0.7153
ck("8d tau", tau, 4, "1.6591")
ck("8d temperature", 100 + 100 * tau, 2, "265.91")
n[0] += 1
if abs((1 + 0.7153 * tau) ** 5 - 50) > 1e-9:
    fails.append("8d: (1 + 0.7153 tau)^5 is not 50")

# ---- 12.9 The last years of Dulong
wd("9a funeral", D(1838, 7, 20), "Friday")
wd("9a second", D(1838, 9, 17), "Monday")
wd("9a third", D(1838, 12, 3), "Monday")
cs("9a first", f"{days(D(1838, 7, 20), D(1838, 9, 17))} days", "59 days")
cs("9a second days", f"{days(D(1838, 7, 20), D(1838, 12, 3))} days", "136 days")
ns = D(1838, 10, 12) + datetime.timedelta(days=12)
cs("9b", f"{ns.day} {ns.strftime('%B')} {ns.year}", "24 October 1838")
ck("9c", 3130.33 / 3106.64, 4, "1.0076")
k = math.log(1.165) / 20
ck("9d k", k, 6, "0.007636")
ck("9d ratio", 2 * k * 3 / 3, 4, "0.0153")

# ---- the problems and the solutions are paired
for i in range(1, 10):
    n[0] += 1
    if f"**Problem 12.{i}.**" not in prob or f"**Solution 12.{i}.**" not in sol:
        fails.append(f"problem or solution 12.{i} is missing")

print(f"{n[0]} checks")
for f in fails:
    print("FAIL:", f)
print("PASS" if not fails else "FAIL")
raise SystemExit(1 if fails else 0)
