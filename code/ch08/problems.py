"""Problems of chapter 8: recompute every number of the solutions (adapted from code/ch06/problems.py).
Run from ROOT: python -X utf8 code/ch08/problems.py

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch08/chapter08.md. Prints PASS or the failures.
"""
import datetime
import math

txt = open("ch08/chapter08.md", encoding="utf-8").read()
sol = txt[txt.index("## Solutions"):txt.index("<!-- HAND-WRITTEN END MATTER END -->")]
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
    return f"{(b - a).days} days"


# ---- 8.1 The dates of 8.1, (8.3) and (8.4)
cs("1a days", days(D(1794, 5, 8), D(1796, 7, 12)), "796 days")
cs("1a weekday", D(1796, 7, 12).strftime("%A"), "Tuesday")
cs("1b days to the paper", days(D(1796, 7, 12), D(1797, 5, 4)), "296 days")
cs("1b weekday", D(1797, 5, 4).strftime("%A"), "Thursday")
cs("1b days to the reading of 1798", days(D(1797, 5, 4), D(1798, 1, 25)), "266 days")
cs("1b weekday 1798", D(1798, 1, 25).strftime("%A"), "Thursday")
cs("1c days", days(D(1796, 7, 12), D(1802, 11, 11)), "2312 days")
cs("1 sum", f"{796 + 296} days", "1092 days")

# ---- 8.2 The mixture, the cylinder, the heat, the wax: (8.30) to (8.38)
Mw, tw, Ms, ts, tf = 4590, 59.5, 1016.125, 210, 63
ck("2a c", Mw * (tf - tw) / (Ms * (ts - tf)), 6, "0.107551")
V = math.pi / 4 * (7.75 ** 2 * 9.8 - 3.7 ** 2 * 7.2)
ck("2b V", V, 2, "384.88")
ck("2b difference", 385.75 - V, 2, "0.87")
ck("2c Q1", 113.13 * 0.1100 * 70, 3, "871.101")
ck("2c Xi", 15.2 + 10.37 + 1.01, 2, "26.58")
ck("2c Q", 26.58 * 180, 1, "4784.4")
cs("2d troy 31", f"{31 * 5760 + 7 * 480} grains", "181920 grains")
cs("2d troy 37", f"{37 * 5760 + 7 * 480} grains", "216480 grains")
ck("2d product", 181920 * 2.1, 0, "382032")
ck("2d per grain", 181920 * 2.1 / 26, 2, "14693.54")
ck("2d ice-cold water", 181920 * 2.1 / 26 / 180, 4, "81.6308")

# ---- 8.3 A conserved content (8.102)
ck("3a rate", 4784.4 / 150, 3, "31.896")
ck("3b two runs", 2 * 4784.4, 1, "9568.8")
ck("3c three runs", 3 * 871.101, 1, "2613.3")

# ---- 8.4 The weight of heat (8.140), (8.141), (8.143), (8.146)
ck("4a Fordyce", 2150 + 31 / 32, 5, "2150.96875")
ck("4a 1 in", 16 * (2150 + 31 / 32), 1, "34415.5")
ck("4b gain", 4811.23 / 35904, 6, "0.134003")
ck("4c ratio 1/700000", 0.134003 / (4811.23 / 700000), 1, "19.5")
ck("4c ratio one millionth", 0.134003 / (4811.23 * 1e-6), 1, "27.9")
ck("4d kappa", 1e-6 / 140 * 1e9, 3, "7.143")
ck("4d kappa 1/700000", 1 / 700000 / 140 * 1e8, 4, "1.0204")

# ---- 8.5 Davy's block and dates (8.201), (8.205)
ck("5a block", 6 * 2 * 2 / 3, 0, "8")
cs("5b days to 1 April", days(D(1798, 1, 25), D(1798, 4, 1)), "66 days")
cs("5b days to 30 April", days(D(1798, 1, 25), D(1798, 4, 30)), "95 days")
cs("5c weekday", D(1778, 12, 17).strftime("%A"), "Thursday")

# ---- 8.6 The engagement (8.230) to (8.233)
cs("6a days", days(D(1801, 2, 16), D(1801, 4, 25)), "68 days")
cs("6a weekday 16 Feb", D(1801, 2, 16).strftime("%A"), "Monday")
cs("6a weekday 25 Apr", D(1801, 4, 25).strftime("%A"), "Saturday")
ck("6b guineas", 100 * 21 / 20, 0, "105")
ck("6c sum", 6379 + 11047 + 3474 + 2999, 0, "23899")
ck("6c 1800 against 1799", 11047 - 6379, 0, "4668")
ck("6c per cent", (11047 - 6379) / 6379 * 100, 1, "73.2")
ck("6c 1801 against 1800", 3474 - 11047, 0, "-7573")
ck("6c per cent 1801", (3474 - 11047) / 11047 * 100, 1, "-68.6")

# ---- 8.7 The rule of the logarithms, the budget (8.263), (8.265)
dl = math.log10(94.75) - math.log10(90.25)
ck("7a log difference", dl, 7, "0.0211320")
m = 900 / dl
ck("7a m", m, 1, "42589.4")
ck("7b seconds", m * (math.log10(94.75) - math.log10(94)), 1, "147.0")
ck("7c ratio", 55 / 36.5, 3, "1.507")
ck("7d budget", 5885 * 55.5 / 45.5, 1, "7178.4")
ck("7d 1 to 27", 9597 / 357, 2, "26.88")

# ---- 8.8 The marriage (8.330), (8.331)
cs("8a weekday 24 Oct", D(1805, 10, 24).strftime("%A"), "Thursday")
cs("8a weekday 22 Oct", D(1805, 10, 22).strftime("%A"), "Tuesday")
cs("8b days from 24 Oct", days(D(1805, 10, 24), D(1809, 6, 30)), "1345 days")
cs("8b days from 22 Oct", days(D(1805, 10, 22), D(1809, 6, 30)), "1347 days")
cs("8c days to the death of Rumford", days(D(1805, 10, 24), D(1814, 8, 21)), "3223 days")
ck("8c years between the deaths", (D(1836, 2, 10) - D(1814, 8, 21)).days / 365.2425, 2, "21.47")

# ---- 8.9 Joule's 1034 (8.360) to (8.368)
ck("9a work", 33000 * 150, 0, "4950000")
ck("9a heat", 26.58 * 180, 1, "4784.4")
ck("9a quotient", 4950000 / (26.58 * 180), 4, "1034.6125")
ck("9b 27.00", 4950000 / (27.00 * 180), 2, "1018.52")
ck("9c two horses", 2 * 4950000 / (26.58 * 180), 2, "2069.22")
ck("9d ratio to 772", 4950000 / (26.58 * 180) / 772, 3, "1.340")

print(f"{n[0]} checks")
for f in fails:
    print("FAIL:", f)
print("PASS" if not fails else "FAIL")
raise SystemExit(1 if fails else 0)
