"""Problems of chapter 5: recompute every number of the solutions (adapted from code/ch04/problems.py).
Run from ROOT: python -X utf8 code/ch05/problems.py

Each check computes a value from the data of the problem, rounds it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch05/chapter05.md. Prints PASS or the failures.
"""
import datetime
import math
from fractions import Fraction as F

txt = open("ch05/chapter05.md", encoding="utf-8").read()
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


# ---- 5.1 the bladder (5.2), (5.3)
V = 80 * 480
N = {}
for db in (F(81, 2), F(41), F(83, 2)):
    N[db] = F(V) / (F(V, 800) - db)
ck("1a N 40.5", N[F(81, 2)], 1, "5120.0")
ck("1a N 41", N[F(41)], 2, "5485.71")
ck("1a N 41.5", N[F(83, 2)], 2, "5907.69")
ck("1a Nc 40.5", N[F(81, 2)] / 800, 3, "6.400")
ck("1a Nc 41", N[F(41)] / 800, 3, "6.857")
ck("1a Nc 41.5", N[F(83, 2)] / 800, 3, "7.385")
ck("1a % down", (N[F(81, 2)] / N[F(41)] - 1) * 100, 2, "-6.67")
ck("1a % up", (N[F(83, 2)] / N[F(41)] - 1) * 100, 2, "7.69")
wg = F(V) / F(841153, 100)
ck("1b wg", wg, 3, "4.565")
ck("1b da", F(V) / (wg + 41), 2, "842.75")

# ---- 5.2 fixed air (5.43)
V2 = 100 * 480
for da, s in ((800, ""), (850, "")):
    wa = F(V2, da)
    wg2 = wa + 34
    if da == 800:
        ck("2a wg 800", wg2, 0, "94")
        ck("2a N 800", F(V2) / wg2, 2, "510.64")
        ck("2a 1/Nc 800", wg2 / wa, 4, "1.5667")
        N800 = F(V2) / wg2
    else:
        ck("2a wg 850", wg2, 3, "90.471")
        ck("2a N 850", F(V2) / wg2, 2, "530.56")
        N850 = F(V2) / wg2
ck("2a ratio", N850 / N800, 3, "1.039")
mod = 44.01 / 28.9647
ck("2b modern", mod, 3, "1.519")
ck("2b ratio", (94 / 60) / mod, 3, "1.031")
ck("2b diff", 94 / 60 - mod, 3, "0.047")

# ---- 5.3 marble (5.45), (5.50)
ell, Ve, Nf, da, m0 = F(251, 2), 2700, 511, 800, F(623, 2)
exc = Ve * (F(1, Nf) - F(1, da))
ck("3a excess", exc, 3, "1.909")
ck("3a G", ell + exc, 3, "127.409")
ck("3a chi", (ell + exc) / m0, 5, "0.40902")
ck("3b chi printed excess", (ell + F(7, 4)) / m0, 4, "0.4085")
ck("3b diff", (ell + exc) / m0 - F(407, 1000), 5, "0.00202")
ck("3c Ve", F(7, 4) / (F(1, Nf) - F(1, da)), 0, "2475")

# ---- 5.4 absorbed air (5.70), (5.71), (5.79)
Vabs = math.pi * 4.8 ** 2 * (2.5 / 12) / 4
ck("4a Vabs", Vabs, 3, "3.770")
ck("4a diff", Vabs - 3.75, 3, "0.020")
ck("4a frac printed", 3.75 / 75, 2, "0.05")
ck("4a frac computed", Vabs / 75, 4, "0.0503")
ck("4b weight", 3.75 * 0.48, 1, "1.8")
ck("4b ratio", F(5, 2) / (F(15, 4) * F(12, 25)), 3, "1.389")
ck("4c lo", (2.5 - 0.25) / (3.75 + 0.125), 4, "0.5806")
ck("4c hi", (2.5 + 0.25) / (3.75 - 0.125), 4, "0.7586")
ck("4c mid", F(5, 2) / F(15, 4), 3, "0.667")

# ---- 5.5 the first retort (5.104) to (5.107)
once, gros = 576, 72
O1 = 13 * once + 2 * gros + F(250, 100)
W1 = 13 * once + 1 * gros + F(6887, 100)
W2 = 13 * once + 1 * gros + F(6860, 100)
O2 = 13 * once + 2 * gros + F(563, 100)
dm = F(312, 100)
E, u = O1 - W1, W2 - W1
ck("5a E", E, 2, "5.63")
ck("5a u", u, 2, "-0.27")
ck("5a a", dm - u, 2, "3.39")
ck("5b O2-O1", O2 - O1, 2, "3.13")
ck("5b O2-W2", O2 - W2, 2, "9.03")
ck("5c fire", E, 2, "5.63")
ck("5c fix", E + dm, 2, "8.75")
ck("5c d fix", (O2 - W2) - (E + dm), 2, "0.28")
ck("5c d fire", (O2 - W2) - E, 2, "3.40")

# ---- 5.6 scatter (5.112)
pairs = [(F(6875, 100), F(6900, 100)), (F(3750, 100), F(3725, 100)), (F(6150, 100), F(6212, 100))]
s2 = sum((x - y) ** 2 / 2 for x, y in pairs) / 3
sw = math.sqrt(float(s2))
ck("6 s2", s2, 4, "0.0849")
ck("6 sw", sw, 4, "0.2914")
se1, se2 = math.sqrt(1.5) * sw, math.sqrt(2) * sw
ck("6 SE1", se1, 3, "0.357")
ck("6 SE2", se2, 3, "0.412")
ck("6 z0", 0.27 / se1, 2, "0.76")
ck("6 zfire", 3.39 / se1, 1, "9.5")
ck("6 ci", 3.182 * se1, 2, "1.14")
ck("6 ci lo", -0.27 - 3.182 * se1, 2, "-1.41")
ck("6 ci hi", -0.27 + 3.182 * se1, 2, "0.87")

# ---- 5.7 nitrous test (5.140), (5.141)
z0, z1, q = F(9, 2), F(7, 2), F(1, 4)
ck("7a phi", (z0 - z1) / z0, 4, "0.2222")
ck("7b min", (z0 - z1 - 2 * q) / (z0 - q), 4, "0.1176")
ck("7b max", (z0 - z1 + 2 * q) / (z0 + q), 4, "0.3158")
assert (z0 - z1 - 2 * q) / (z0 - q) < F(1, 5) < F(1, 4) < (z0 - z1 + 2 * q) / (z0 + q)
ck("7c dz1", 1 / z0, 4, "0.2222")
ck("7c dz0", z1 / z0 ** 2, 4, "0.1728")
ck("7c ratio", (1 / z0) / (z1 / z0 ** 2), 3, "1.286")

# ---- 5.8 dates (5.211)
d1, d2, d3 = datetime.date(1774, 9, 30), datetime.date(1777, 7, 13), datetime.date(1778, 8, 8)
ck("8a days", (d2 - d1).days, 0, "1017")
assert d1.strftime("%A") == "Friday" and d2.strftime("%A") == "Sunday" and d3.strftime("%A") == "Saturday"
ck("8b days", (d3 - d1).days, 0, "1408")

print(f"{n[0]} checks")
if fails:
    print("FAIL")
    for f in fails:
        print(" ", f)
else:
    print("PASS")
raise SystemExit(1 if fails else 0)
