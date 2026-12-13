"""Problems of chapter 11: recompute every number of the solutions (adapted from code/ch12/problems.py).
Run from ROOT: python -X utf8 code/ch11/problems.py

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch11/chapter11.md. A date check also asserts the weekday that the problem names. The data are the printed numbers
of the chapter. Prints PASS or the failures.
"""
import datetime
import math

txt = open("ch11/chapter11.md", encoding="utf-8").read()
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
    phrase = f"{name} {date.day} {date.strftime('%B')} {date.year}"
    if phrase not in prob:
        fails.append(f"{label}: {phrase!r} not in the Problems")


# ---- 11.1 The two flasks
ck("1a air", 0.61 - 0.58, 2, "0.03")
ck("1a hydrogen", 0.92 - 0.77, 2, "0.15")
ck("1b ratio", 5.0 / 0.61, 3, "8.197")
ck("1b inverse", 0.61 / 5.0, 4, "0.1220")
ck("1b one eighth", 1 / 8, 4, "0.1250")
wd("1c from", D(1806, 9, 15), "Monday")
wd("1c to", D(1816, 10, 29), "Tuesday")
cs("1c days", f"{days(D(1806, 9, 15), D(1816, 10, 29))} days", "3697 days")
ck("1d", 0.77 / 0.58, 3, "1.328")

# ---- 11.2 Newton and the Academie
ck("2a 1687", 850 * (13 + 2 / 3), 2, "11616.67")
ck("2a 1726", 870 * (13 + 2 / 3), 0, "11890")
ck("2b", 2 * math.pi * 29725, 2, "186767.68")
ck("2c", 11756 / 68, 2, "172.88")
ck("2d", 1142 / 979, 4, "1.1665")

# ---- 11.3 Biot and Poisson
ck("3a", (1038 / 915) ** 2 - 1, 4, "0.2869")
ck("3b sum", 1 + 0.4254, 4, "1.4254")
ck("3b root", math.sqrt(1.4254), 4, "1.1939")
wd("3c from", D(1802, 8, 19), "Thursday")
wd("3c to", D(1806, 9, 15), "Monday")
cs("3c days", f"{days(D(1802, 8, 19), D(1806, 9, 15))} days", "1488 days")
ck("3d inverse", 1 / 116, 6, "0.008621")
ck("3d heating", 115.99 / 116, 4, "0.9999")

# ---- 11.4 The prize
ck("4a", 1.0058 / 0.7405, 4, "1.3583")
ck("4b", (1.3583 - 1) / (1.2396 - 1), 4, "1.4954")
ck("4c mean", (0.2498 + 0.2813 + 0.2697) / 3, 4, "0.2669")
ck("4c spread", (0.2813 / 0.2498 - 1) * 100, 2, "12.61")
wd("4d from", D(1811, 1, 7), "Monday")
wd("4d to", D(1812, 1, 20), "Monday")
cs("4d days", f"{days(D(1811, 1, 7), D(1812, 1, 20))} days", "378 days")

# ---- 11.5 Laplace in 1816
ck("5a", (345.35 / 282.42) ** 2, 4, "1.4953")
v15 = 282.42 * math.sqrt(1.5)
ck("5b value", v15, 3, "345.892")
ck("5b gap", v15 - 345.35, 2, "0.54")
wd("5c from", D(1816, 11, 25), "Monday")
wd("5c to", D(1816, 12, 23), "Monday")
cs("5c days", f"{days(D(1816, 11, 25), D(1816, 12, 23))} days", "28 days")
ck("5d first", (337.18 - 282.42) / 282.42 * 100, 2, "19.39")
ck("5d second", (337.18 - 282.42) / 337.18 * 100, 2, "16.24")

# ---- 11.6 Clement and Desormes
P0, d1, d2 = 766.5, 13.81, 3.611
ck("6a P1", P0 - d1, 2, "752.69")
ck("6a P2", P0 - d2, 3, "762.889")
ck("6b", d1 / (d1 - d2), 4, "1.3541")
ck("6c", 28.40 * (P0 - d1) / P0, 3, "27.888")
ck("6d", math.log(P0 / (P0 - d1)) / math.log((P0 - d2) / (P0 - d1)), 4, "1.3509")

# ---- 11.7 The Bureau des longitudes
ck("7a", 9549.6 / 54.6, 3, "174.901")
wd("7b from", D(1822, 6, 21), "Friday")
wd("7b to", D(1823, 4, 1), "Tuesday")
cs("7b days", f"{days(D(1822, 6, 21), D(1823, 4, 1))} days", "284 days")
ck("7c", 287.59 * math.sqrt(1.3748), 4, "337.2046")
ck("7d width", 1.3748 / 136, 4, "0.0101")
ck("7d low", 1.3748 - 1.3748 / 136, 4, "1.3647")
ck("7d high", 1.3748 + 1.3748 / 136, 4, "1.3849")

# ---- 11.8 The sheet of April 1823
ck("8a gap", 340.889 - 337.715, 3, "3.174")
ck("8a per cent", (340.889 - 337.715) / 340.889 * 100, 2, "0.93")
wd("8b from", D(1815, 5, 29), "Monday")
wd("8b to", D(1823, 4, 1), "Tuesday")
cs("8b days", f"{days(D(1815, 5, 29), D(1823, 4, 1))} days", "2864 days")
ck("8c", math.sqrt(1.3492 * 8327.66 * 9.8087), 3, "331.975")
ck("8d", (340.89 - 331.97) / 3.174, 2, "2.81")

# ---- the problems and the solutions are paired
for i in range(1, 9):
    n[0] += 1
    if f"**Problem 11.{i}.**" not in prob or f"**Solution 11.{i}.**" not in sol:
        fails.append(f"problem or solution 11.{i} is missing")

print(f"{n[0]} checks")
for f in fails:
    print("FAIL:", f)
print("PASS" if not fails else "FAIL")
raise SystemExit(1 if fails else 0)
