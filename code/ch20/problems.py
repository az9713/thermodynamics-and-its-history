"""Problems of chapter 20: recompute every number of the solutions (adapted from code/ch19/problems.py).
Run from ROOT: python -X utf8 -I code/ch20/problems.py [FILE]

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch20/chapter20.md. A date check also asserts the weekday that the problem names. The data are the printed numbers
of the chapter. Prints PASS or the failures.
"""
import datetime
import math
import sys

txt = open(sys.argv[1] if len(sys.argv) > 1 else "ch20/chapter20.md", encoding="utf-8").read()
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


def kh(r):
    """K/H = (3/2)(c'/c - 1), Clausius 1857 (20.7)"""
    return 1.5 * (r - 1)


# ---- 20.1
span("1a", D(1857, 1, 5), "Monday", D(1865, 4, 24), "Monday", "3031 days")
span("1b", D(1846, 3, 5), "Thursday", D(1857, 1, 5), "Monday", "3959 days")
ck("1c", 273 + 100, 0, "373")
span("1d", D(1857, 1, 5), "Monday", D(1858, 8, 14), "Saturday", "586 days")

# ---- 20.2
span("2a", D(1820, 5, 23), "Tuesday", D(1821, 3, 21), "Wednesday", "302 days")
ck("2b", 302 / 30.44, 2, "9.92")
span("2c", D(1820, 5, 23), "Tuesday", D(1857, 1, 5), "Monday", "13376 days")
ck("2d", math.sqrt(8 / 11), 5, "0.85280")

# ---- 20.3
span("3a", D(1845, 9, 1), "Monday", D(1846, 3, 5), "Thursday", "185 days")
ck("3b", 2244 / math.sqrt(2), 1, "1586.7")
ck("3c", 485 / 0.3048, 1, "1591.2")
span("3d", D(1821, 3, 21), "Wednesday", D(1845, 9, 1), "Monday", "8930 days")

# ---- 20.4
span("4a", D(1848, 10, 3), "Tuesday", D(1857, 1, 5), "Monday", "3016 days")
ck("4b", 6055 * 0.3048, 2, "1845.56")
ck("4c", 781.45 / 519, 4, "1.5057")
ck("4d", 14.714 * 144 * 7000, 0, "14831712")

# ---- 20.5
span("5a", D(1856, 5, 30), "Friday", D(1857, 1, 5), "Monday", "220 days")
span("5b", D(1856, 5, 30), "Friday", D(1858, 8, 14), "Saturday", "806 days")
ck("5c", math.sqrt(16), 0, "4")
ck("5d", 1 / 6, 4, "0.1667")

# ---- 20.6
p6 = 3 * 9.80896 * 10333 * 0.7733
ck("6a", p6, 2, "235135.75")
ck("6b", math.sqrt(p6), 2, "484.91")
ck("6c", math.sqrt(235130), 2, "484.90")
ck("6d", 1844 / 0.3048, 1, "6049.9")

# ---- 20.7
ck("7a", kh(1.354), 3, "0.531")
ck("7b", kh(1.4254), 4, "0.6381")
ck("7c", kh(1.3492), 4, "0.5238")
ck("7d", kh(5 / 3), 3, "1.000")

# ---- 20.8
span("8a", D(1858, 2, 1), "Monday", D(1858, 8, 14), "Saturday", "194 days")
span("8b", D(1858, 2, 28), "Sunday", D(1858, 8, 14), "Saturday", "167 days")
span("8c", D(1857, 9, 22), "Tuesday", D(1858, 2, 1), "Monday", "132 days")
span("8d", D(1857, 9, 22), "Tuesday", D(1858, 2, 28), "Sunday", "159 days")

# ---- 20.9
ck("9a", 1000 / 16.12, 2, "62.03")
span("9b", D(1858, 3, 12), "Friday", D(1858, 8, 14), "Saturday", "155 days")
span("9c", D(1858, 8, 14), "Saturday", D(1858, 9, 16), "Thursday", "33 days")
ck("9d", math.exp(-1), 4, "0.3679")

print(f"{n[0]} checks")
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("PASS")
