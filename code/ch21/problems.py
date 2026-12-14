"""Problems of chapter 21: recompute every number of the solutions (adapted from code/ch20/problems.py).
Run from ROOT: python -X utf8 -I code/ch21/problems.py [FILE]

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch21/chapter21.md. A date check also asserts the weekday that the problem names. The data are the printed numbers
and dates of the chapter. Prints PASS or the failures.
"""
import datetime
import math
import sys
from fractions import Fraction
from functools import reduce

txt = open(sys.argv[1] if len(sys.argv) > 1 else "ch21/chapter21.md", encoding="utf-8").read()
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
    """the weekday of a date, and the phrase 'Weekday d Month year' in the Problems"""
    n[0] += 1
    if date.strftime("%A") != name:
        fails.append(f"{label}: {date} is a {date.strftime('%A')}, the text says {name}")
    phrase = f"{name} {date.day} {date.strftime('%B')} {date.year}"
    if phrase not in prob:
        fails.append(f"{label}: {phrase!r} not in the Problems")


def span(label, d1, n1, d2, n2, expect):
    """two dates with their weekdays and the days between them, as 'N days'"""
    wd(label + " from", d1, n1)
    wd(label + " to", d2, n2)
    cs(label, f"{days(d1, d2)} days", expect)


def common_measure(xs):
    """the greatest common measure of positive rationals (Lemma L of section 21.3): gcd of the numerators over a common denominator"""
    fr = [Fraction(x).limit_denominator(1000) for x in xs]
    den = reduce(lambda a, b: a * b // math.gcd(a, b), (f.denominator for f in fr))
    g = reduce(math.gcd, (int(f * den) for f in fr))
    return Fraction(g, den)


# ---- 21.1
span("1a", D(1858, 3, 12), "Friday", D(1858, 8, 14), "Saturday", "155 days")
span("1b", D(1858, 3, 12), "Friday", D(1858, 9, 18), "Saturday", "190 days")
span("1c", D(1857, 1, 5), "Monday", D(1858, 3, 12), "Friday", "431 days")
span("1d", D(1857, 9, 22), "Tuesday", D(1858, 3, 12), "Friday", "171 days")

# ---- 21.2
ck("2a", 14.438 * 2, 3, "28.876")
ck("2b", 124 / 32, 3, "3.875")
ck("2c", 18 / 2, 0, "9")
span("2d", D(1819, 4, 12), "Monday", D(1858, 3, 12), "Friday", "14214 days")

# ---- 21.3
ck("3a", float(common_measure([35.5, 71, 106.5, 142, 213])), 1, "35.5")
ck("3b", 200 + 35.5, 1, "235.5")
ck("3c", 200 / 200, 0, "1")
ck("3d", 71 / 35.5, 0, "2")

# ---- 21.4
ck("4a", 7.23682 / 5.9871, 4, "1.2087")
R_CAL = 8.314462618 / 4.184            # molar gas constant in cal/(mol K), thermochemical calorie of 4.184 J
ck("4b", 3 * R_CAL, 4, "5.9616")
ck("4c", 6.87324 / 5.99445, 4, "1.1466")
ck("4d", 7.23682 / (3 * R_CAL), 4, "1.2139")

# ---- 21.5
span("5a", D(1840, 7, 13), "Monday", D(1841, 4, 1), "Thursday", "262 days")
span("5b", D(1840, 4, 13), "Monday", D(1840, 4, 20), "Monday", "7 days")
ck("5c", 887 / 1330, 3, "0.667")
span("5d", D(1840, 4, 20), "Monday", D(1841, 1, 11), "Monday", "266 days")

# ---- 21.6
span("6a", D(1858, 3, 12), "Friday", D(1858, 3, 16), "Tuesday", "4 days")
span("6b", D(1857, 8, 15), "Saturday", D(1858, 3, 16), "Tuesday", "213 days")
cs("6c", str(2 * 5 + 2), "12")
cs("6d", str(7 ** (7 - 2)), "16807")

# ---- 21.7
span("7a", D(1858, 3, 12), "Friday", D(1858, 6, 14), "Monday", "94 days")
span("7b", D(1858, 6, 14), "Monday", D(1858, 8, 30), "Monday", "77 days")
cs("7c", str(12 + 4 * 8), "44")
cs("7d", f"{4 * 3 - 2 * 1} and {4 * 3 + 2 * 1}", "10 and 14")

# ---- 21.8
span("8a", D(1860, 6, 15), "Friday", D(1860, 9, 3), "Monday", "80 days")
span("8b", D(1860, 6, 16), "Saturday", D(1860, 9, 3), "Monday", "79 days")
span("8c", D(1860, 9, 5), "Wednesday", D(1861, 1, 12), "Saturday", "129 days")
ck("8d", 150 / 120, 2, "1.25")

# ---- 21.9
span("9a", D(1826, 7, 13), "Thursday", D(1860, 9, 3), "Monday", "12471 days")
span("9b", D(1865, 4, 8), "Saturday", D(1865, 7, 18), "Tuesday", "101 days")
span("9c", D(1860, 9, 3), "Monday", D(1864, 1, 4), "Monday", "1218 days")
ck("9d", 28.943 / 28.876, 4, "1.0023")

print(f"{n[0]} checks")
for f in fails:
    print("FAIL:", f)
print("PASS" if not fails else "FAIL")
sys.exit(1 if fails else 0)
