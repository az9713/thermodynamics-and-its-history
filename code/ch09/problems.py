"""Problems of chapter 9: recompute every number of the solutions (adapted from code/ch08/problems.py).
Run from ROOT: python -X utf8 code/ch09/problems.py

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch09/chapter09.md. The last block recomputes the two bounds that stage W3 changed (the zero of heat and the jump of
50 degrees, from the half units of all printed inputs) and asserts that they stand in N4. Prints PASS or the failures.
"""
import datetime
import itertools
import math
from fractions import Fraction as F

txt = open("ch09/chapter09.md", encoding="utf-8").read()
sol = txt[txt.index("## Solutions"):txt.index("<!-- HAND-WRITTEN END MATTER END -->")]
n4 = txt[txt.index("### N4."):txt.index("### N5.")]
fails = []
n = [0]


def ck(label, value, nd, expect, where=None):
    n[0] += 1
    got = f"{float(value):.{nd}f}"
    if got != expect:
        fails.append(f"{label}: computed {got}, text {expect}")
    if expect not in (where or sol):
        fails.append(f"{label}: {expect!r} not in the {'Solutions' if where is None else 'given text'}")


def cs(label, got, expect):
    n[0] += 1
    if got != expect:
        fails.append(f"{label}: computed {got!r}, text {expect!r}")
    if expect not in sol:
        fails.append(f"{label}: {expect!r} not in the Solutions")


D = datetime.date


def days(a, b):
    return f"{(b - a).days} days"


def corners(fn, centers, halves):
    """smallest and largest value of fn over the corners of the box of half units of ALL its inputs"""
    vals = [fn(*[c + s * h for c, s, h in zip(centers, signs, halves)]) for signs in itertools.product((-1, 1), repeat=len(centers))]
    return min(vals), max(vals)


# ---- 9.1 The paper of 27 June 1800, (9.1) to (9.11)
ck("1a fall", 36.8 - 34.7, 1, "2.1")
ck("1a rise", 38.9 - 36.8, 1, "2.1")
ck("1a swing", 38.9 - 34.7, 1, "4.2")
ck("1b ratio of the variations", 2.8 / 2.2, 3, "1.273")
ck("1b inverse ratio of the diameters", 0.65 / 0.35, 3, "1.857")
ck("1b per cent", (2.8 / 2.2) / (0.65 / 0.35) * 100, 1, "68.5")
tau = 50 * 3.5
ck("1c tau", tau, 0, "175")
ck("1c s_a", tau * math.log(50 / (50 - 2.1)), 2, "7.51")
ck("1d reading after 3 1/2 s", 50 * (1 - math.exp(-3.5 / tau)), 3, "0.990")

# ---- 9.2 The four principles, (9.30) to (9.41)
ck("2a sum of the pressures", 21.2 + 7.8 + 0.5 + 0.5, 1, "30.0")
ck("2b share of oxygen 1801", 7.8 / (21.2 + 7.8), 3, "0.269")
ck("2b share of oxygen 1805", 6.18 / (23.36 + 6.18), 3, "0.209")
ck("2b ratio of the shares", (7.8 / 29.0) / (6.18 / 29.54), 3, "1.286")
lo, hi = corners(lambda a, o: o / (a + o), [21.2, 7.8], [0.05, 0.05])
ck("2c lower end", lo, 4, "0.2672")
ck("2c upper end", hi, 4, "0.2707")
ck("2d p_A", 30 * 1 / (1 + 4), 1, "6.0")
ck("2d p_B", 30 * 4 / (1 + 4), 1, "24.0")

# ---- 9.3 The force of vapour, (9.60) to (9.90)
cs("3a printed range", f"{325 - (-40)} degrees", "365 degrees")
cs("3a by a rule", f"{365 - 180} degrees", "185 degrees")
ck("3a ratio", 365 / 180, 4, "2.0278")
cs("3b measured span", f"{16 * 11.25:.0f} degrees", "180 degrees")
cs("3c flags", f"{17 + 8 + 41 + 0 + 24} flags", "90 flags")
ck("3d expansion on 1000", 325 * 180 / 157, 2, "372.61")

# ---- 9.4 Two readings of the expansion, (9.120) to (9.141)
ck("4a sum", 1321 + 4, 0, "1325")
ck("4a volume for 10:11", 1000 * (11 / 10) ** 3, 0, "1331")
ck("4b zero for the ratio 1.1", 157 / (1.1 - 1) - 23, 0, "1547")
r = (1325 / 1000) ** (1 / 3)
ck("4c ratio", r, 5, "1.09834")
ck("4c zero", 157 / (r - 1) - 23, 1, "1573.4")
ck("4c shift", 157 / (r - 1) - 23 - 1547, 1, "26.4")
ck("4c per cent", (157 / (r - 1) - 23 - 1547) / 1547 * 100, 1, "1.7")
ck("4d 80/213.33", 80 / 213.33, 4, "0.3750")
ck("4d 100/266.66", 100 / 266.66, 4, "0.3750")

# ---- 9.5 The atmosphere and diffusion, (9.190) to (9.201)
ck("5a 21/57", 21 / 57, 4, "0.3684")
ck("5b s at x = 1", 21 / (21 + 36 * 2), 4, "0.2258")
ck("5c residue", 100 + 72 - (21 + 72), 0, "79")
ck("5d specific gravity", 0.21 * 1.127 + 0.79 * 0.966, 5, "0.99981")

# ---- 9.6 The cube rule, (9.230) to (9.250)
for nn, e in ((2, "12.5000"), (3, "3.7037"), (4, "1.5625"), (5, "0.8000")):
    ck(f"6a rule n={nn}", 100 / nn ** 3, 4, e)
ck("6b 79/64", 79 / 64, 4, "1.2344")
ck("6b 21/27", 21 / 27, 4, "0.7778")
ck("6b sum", 79 / 64 + 21 / 27, 4, "2.0122")
ck("6c share", 100 * (21 / 27) / (79 / 64 + 21 / 27), 2, "38.65")
ck("6d oxygen", (3.7 - 100 / 27) / (100 / 27) * 100, 1, "-0.1")
ck("6d azotic gas", (1.53 - 100 / 64) / (100 / 64) * 100, 1, "-2.1")
ck("6d hydrogenous gas", (1.61 - 100 / 64) / (100 / 64) * 100, 1, "3.0")

# ---- 9.7 The table of 1805, (9.290) to (9.303)
Q = lambda a, o, na, no: 100 * na * a / (na * a + no * o)
ck("7a nitrous gas", Q(4.2, 5.5, 1, 1), 2, "43.30")
ck("7a nitrous oxide", Q(4.2, 5.5, 2, 1), 2, "60.43")
ck("7a nitric acid", Q(4.2, 5.5, 1, 2), 2, "27.63")
ck("7a difference, nitrous gas", 44.05 - Q(4.2, 5.5, 1, 1), 2, "0.75")
ck("7a difference, nitrous oxide", 63.30 - Q(4.2, 5.5, 2, 1), 2, "2.87")
ck("7a difference, nitric acid", 29.50 - Q(4.2, 5.5, 1, 2), 2, "1.87")
lo, hi = corners(lambda a, o: Q(a, o, 1, 1), [4.2, 5.5], [0.05, 0.05])
ck("7b lower end", lo, 2, "42.78")
ck("7b upper end", hi, 2, "43.81")
ck("7c weights 5 and 6, nitrous gas", Q(5, 6, 1, 1), 2, "45.45")
ck("7d 4.2 + 5.5", 4.2 + 5.5, 1, "9.7")
ck("7d 2 x 4.2 + 5.5", 2 * 4.2 + 5.5, 1, "13.9")

# ---- 9.8 Thomson's journal and sketch, (9.340) to (9.344)
cs("8a to 10 Jan.", days(D(1803, 12, 22), D(1804, 1, 10)), "19 days")
cs("8a to 1 Feb.", days(D(1803, 12, 22), D(1804, 2, 1)), "41 days")
cs("8a weekday 22 Dec.", D(1803, 12, 22).strftime("%A"), "Thursday")
cs("8a weekday 10 Jan.", D(1804, 1, 10).strftime("%A"), "Tuesday")
cs("8b first ascent to the second", days(D(1804, 8, 24), D(1804, 9, 16)), "23 days")
cs("8b weekday 24 Aug.", D(1804, 8, 24).strftime("%A"), "Friday")
cs("8b weekday 26 Aug.", D(1804, 8, 26).strftime("%A"), "Sunday")
ck("8c 2 azote + oxygen", 2 * 5 + 6.5, 1, "16.5")
ck("8c bound", 2 * 0.5 + 0.05 + 0.05, 1, "1.1")
ck("8c azote + 2 oxygen", 5 + 2 * 6.5, 1, "18.0")
ck("8c residual as drawn", 5 + 2 * 6.5 - 16.5, 1, "1.5")
ck("8c bound as drawn", 0.5 + 2 * 0.05 + 0.05, 2, "0.65")

# ---- 9.9 The plate of 1808, (9.370) to (9.376)
ck("9a sugar", 16 + 19, 0, "35")
ck("9a nitrate of ammonia", 19 + 6 + 8, 0, "33")
ck("9a acetous acid", 2 * 5 + 2 * 8, 0, "26")
ck("9b rho of oxygen", 7 / 5.5, 4, "1.2727")
ck("9b lower end", 6.5 / 5.55, 3, "1.171")
ck("9b upper end", 7.5 / 5.45, 3, "1.376")
ck("9c oxygen in soda", 7 / 28 * 100, 1, "25.0")
ck("9c oxygen in potash", 7 / 42 * 100, 2, "16.67")
ck("9c soda, lower end", 6.5 / (28 + 0.5) * 100, 2, "22.81")
ck("9c soda, upper end", 7.5 / (28 - 0.5) * 100, 2, "27.27")
ck("9c potash, lower end", 6.5 / (42 + 0.5) * 100, 2, "15.29")
ck("9c potash, upper end", 7.5 / (42 - 0.5) * 100, 2, "18.07")
cs("9d days from the Advertisement", days(D(1805, 11, 6), D(1808, 12, 31)), "1151 days")

# ---- the two bounds that stage W3 changed, from the half units of all printed inputs (N4)
zex = lambda v0, v1, g, t1, t2: (t2 - t1 * ((v1 + g) / v0) ** (1 / 3)) / (((v1 + g) / v0) ** (1 / 3) - 1) + 32
lo, hi = corners(zex, [1000.0, 1321.0, 4.0, 55.0, 212.0], [0.5] * 5)
ck("N4 zero of heat, lower end", lo, 1, "1555.4", n4)
ck("N4 zero of heat, upper end", hi, 1, "1591.6", n4)
ck("N4 zero of heat, distance of 1547", lo - 1547, 1, "8.4", n4)
lo, hi = corners(lambda tf, d6, d, a, b: (tf * d6) * math.log(d / (d - (a - b))), [3.5, 50.0, 50.0, 36.8, 34.7], [0.25, 0.5, 0.5, 0.05, 0.05])
ck("N4 jump, lower end", lo, 2, "6.50", n4)
ck("N4 jump, upper end", hi, 2, "8.61", n4)

print(f"{n[0]} checks")
for f in fails:
    print("FAIL:", f)
print("PASS" if not fails else "FAIL")
raise SystemExit(1 if fails else 0)
