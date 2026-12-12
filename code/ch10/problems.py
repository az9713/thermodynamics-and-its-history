"""Problems of chapter 10: recompute every number of the solutions (adapted from code/ch09/problems.py).
Run from ROOT: python -X utf8 code/ch10/problems.py

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch10/chapter10.md. The data are the printed numbers of the chapter and the four IUPAC values of its head
(H 1.0080, N 14.007, O 15.999). The table of 23 forms of Ampere is inline (problem 10.6). Prints PASS or the failures.
"""
import datetime
from fractions import Fraction as F

txt = open("ch10/chapter10.md", encoding="utf-8").read()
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
n4 = txt[txt.index("### N4."):txt.index("### N5.")]


def wd(label, date, expect, phrase):
    """the weekday of a date, and the phrase of the problem that names it"""
    n[0] += 1
    got = date.strftime("%A")
    if got != expect:
        fails.append(f"{label}: computed {got}, text {expect}")
    if phrase not in txt:
        fails.append(f"{label}: {phrase!r} not in the chapter")


def days(a, b):
    return f"{(b - a).days} days"


H, N, O = 1.0080, 14.007, 15.999
RATIO = O / H

# ---- 10.1 The paper of 1805 and the memoir of 1808
res = [100.8, 101.4, 100.5, 101.0, 101.0, 101.7, 102.0, 101.5, 102.0, 102.0, 101.0, 101.5]
ck("1a sum", sum(res), 1, "1216.4")
ck("1a mean", sum(res) / 12, 4, "101.3667")
ck("1a difference", sum(res) / 12 - 101.3, 4, "0.0667")
ck("1b oxygen consumed", 100 * (1 - 0.004), 1, "99.6")
ck("1b chain", 199.1 / (1 - 0.004), 4, "199.8996")
ck("1b rounded", 199.1 / (1 - 0.004), 2, "199.90")
ck("1c conversion", 100 * (55.95 / 1.10359) / (44.05 / 0.96913), 2, "111.54")
ck("1c density ratio", 1.10359 / 0.96913, 4, "1.1387")
cs("1d days", days(D(1805, 1, 21), D(1808, 12, 31)), "1440 days")
wd("1d weekday 21 Jan. 1805", D(1805, 1, 21), "Monday", "Monday 21 Jan. 1805")
wd("1d weekday 31 Dec. 1808", D(1808, 12, 31), "Saturday", "Saturday 31 Dec. 1808")
assert "Monday 21 Jan. 1805 to Saturday 31 Dec. 1808" in txt

# ---- 10.2 The society at Arcueil
cs("2a preface to the reading", days(D(1807, 7, 9), D(1808, 12, 31)), "541 days")
cs("2a reading to the list", days(D(1808, 12, 31), D(1809, 6, 7)), "158 days")
cs("2a reading to Thomson", days(D(1808, 12, 31), D(1809, 11, 13)), "317 days")
cs("2a Thomson to Dalton", days(D(1809, 11, 13), D(1809, 12, 11)), "28 days")
cs("2b names of 1817", f"{10 - 3 + 5} names", "12 names")
ck("2c meetings in 365 days", 365 / 15, 2, "24.33")
ck("2c meetings in 541 days", 541 / 15, 2, "36.07")

# ---- 10.3 Dalton's answer
ck("3a oxygen in 100 nitrous gas", 100 * 75 / 120, 1, "62.5")
ck("3b lower end", 100 * 75 / 120.5, 2, "62.24")
ck("3b upper end", 100 * 75 / 119.5, 2, "62.76")
ck("3c 112 over 108.9", (112 / 108.9 - 1) * 100, 2, "2.85")
ck("3d 1.97 below 2", (2 - 1.97) / 2 * 100, 1, "1.5")
ck("3d 199.89 below 200", (200 - 199.89) / 200 * 100, 3, "0.055")
ck("3d ratio", ((2 - 1.97) / 2) / ((200 - 199.89) / 200), 1, "27.3")

# ---- 10.4 The essay of 1811
ck("4a oxygen", 1.10359 / 0.07321, 4, "15.0743")
ck("4b azote", 0.96913 / 0.07321, 4, "13.2377")
ck("4c ratio", (1.10359 / 0.07321) / (0.96913 / 0.07321), 4, "1.1387")
ck("4d difference", 1.10359 / 0.07321 - 15.074, 4, "0.0003")

# ---- 10.5 The division and the modern table
ck("5a water", 15.074 / 2 + 1, 3, "8.537")
ck("5b ammonia, 13 + 3", (13.238 + 3) / 2, 3, "8.119")
ck("5b ammonia, 13 + 5", (13.238 + 5) / 2, 3, "9.119")
ck("5c oxygen", RATIO, 3, "15.872")
ck("5c azote", N / H, 3, "13.896")
ck("5d delta oxygen", 100 * (15.074 / RATIO - 1), 2, "-5.03")
ck("5d delta azote", 100 * (13.238 / (N / H) - 1), 2, "-4.73")

# ---- 10.6 Ampere's letter: the 23 forms (tetrahedra, octahedra) of the table of the section
forms = [(1, 0), (0, 1), (2, 0), (0, 2), (2, 1), (1, 1), (2, 2), (0, 3), (2, 3), (4, 0), (5, 0), (6, 0), (6, 1), (8, 0),
         (8, 1), (6, 2), (6, 3), (8, 0), (8, 2), (8, 3), (0, 4), (0, 5), (0, 7)]
assert len(forms) == 23
vert = [4 * a + 6 * b for a, b in forms]
assert vert == [4, 6, 8, 12, 14, 10, 20, 18, 26, 16, 20, 24, 30, 32, 38, 36, 42, 32, 44, 50, 24, 30, 42]   # the Vertices column
cs("6a vertices", f"{4 * 2 + 6 * 2}, {4 * 8 + 6 * 3} and {4 * 0 + 6 * 7} vertices", "20, 50 and 42 vertices")
absent = [v for v in range(4, 51, 2) if v not in vert]
cs("6b absent", ", ".join(map(str, absent[:-1])) + " and " + str(absent[-1]), "22, 28, 34, 40, 46 and 48")
cs("6b count of numbers", f"{len(set(vert))} numbers", "18 numbers")
cs("6c days", days(D(1813, 11, 23), D(1814, 3, 11)), "108 days")
wd("6c weekday 23 Nov. 1813", D(1813, 11, 23), "Tuesday", "Tuesday 23 Nov. 1813")
wd("6c weekday 11 Mar. 1814", D(1814, 3, 11), "Friday", "Friday 11 Mar. 1814")
ck("6d potash", 100 + 19.945, 3, "119.945")
ck("6d quarter", (100 + 19.945) / 4, 5, "29.98625")
ck("6d excess", (30.139 / ((100 + 19.945) / 4) - 1) * 100, 2, "0.51")
ck("6d potash water by 17/15", 19.945 * F(4, 3) * F(17, 15), 3, "30.139")

# ---- 10.7 The second memoir and Berzelius
ck("7a factor", 100 / 15.074, 4, "6.6339")
ck("7b hydrogen", 6.636 / (100 / 15.074), 5, "1.00031")
cs("7c days", days(D(1813, 9, 30), D(1813, 11, 23)), "54 days")
wd("7c weekday 30 Sept. 1813", D(1813, 9, 30), "Thursday", "Thursday 30 Sept. 1813")
cs("7d days", days(D(1814, 10, 8), D(1821, 2, 14)), "2321 days")
wd("7d weekday 8 Oct. 1814", D(1814, 10, 8), "Saturday", "Saturday 8 Oct. 1814")

# ---- 10.8 The third memoir and the decree
ck("8a oxygen on hydrogen", 1 / 0.0624, 3, "16.026")
ck("8b azote", 0.878161 * 16.026, 4, "14.0734")
ck("8b difference", 14.0734 - 13.9733, 4, "0.1001")
ck("8b per cent", (14.0734 - 13.9733) / 14.0734 * 100, 2, "0.71")
cs("8c to the decree", days(D(1821, 2, 14), D(1822, 7, 24)), "525 days")
cs("8c to the death", days(D(1822, 7, 24), D(1822, 11, 6)), "105 days")
wd("8c weekday 24 July 1822", D(1822, 7, 24), "Wednesday", "Wednesday 24 July 1822")
wd("8c weekday 6 Nov. 1822", D(1822, 11, 6), "Wednesday", "Wednesday 6 Nov. 1822")
wd("8c weekday 14 Feb. 1821", D(1821, 2, 14), "Wednesday", "Wednesday 14 Feb. 1821")

# ---- the bounds of N4 for 15.074, 13.238 and 8.537, from the half-unit of every input (corners of the box)
import itertools


def corners(fn, centers, halves):
    vals = [fn(*[c + s * h for c, s, h in zip(centers, signs, halves)]) for signs in itertools.product((-1, 1), repeat=len(centers))]
    return min(vals), max(vals)


def bound(label, fn, centers, halves, lo_s, hi_s, nd):
    lo, hi = corners(fn, centers, halves)
    for v, e in ((lo, lo_s), (hi, hi_s)):
        n[0] += 1
        if f"{v:.{nd}f}" != e:
            fails.append(f"{label}: computed {v:.{nd}f}, text {e}")
        if e not in n4:
            fails.append(f"{label}: {e!r} not in N4")


bound("N4 m_oxygen", lambda a, b: a / b, [1.10359, 0.07321], [5e-6, 5e-6], "15.0732", "15.0754", 4)
bound("N4 m_azote", lambda a, b: a / b, [0.96913, 0.07321], [5e-6, 5e-6], "13.2367", "13.2386", 4)
bound("N4 water", lambda m: m / 2 + 1, [15.074], [5e-4], "8.53675", "8.53725", 5)

# ---- 10.9 The nine sets
ck("9a Dalton", -100 * (7 / RATIO - 1), 1, "55.9")
ck("9a Davy", -100 * (15 / RATIO - 1), 2, "5.49")
ck("9a Avogadro 1821", 100 * (16.026 / RATIO - 1), 2, "0.97")
ck("9b ratio", RATIO / 7, 3, "2.267")

print(f"{n[0]} checks")
for f in fails:
    print("FAIL:", f)
print("PASS" if not fails else "FAIL")
raise SystemExit(1 if fails else 0)
