"""Problems of chapter 7: recompute every number of the solutions (adapted from code/ch06/problems.py).
Run from ROOT: python -X utf8 code/ch07/problems.py

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch07/chapter07.md. Prints PASS or the failures.
"""
import datetime

txt = open("ch07/chapter07.md", encoding="utf-8").read()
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


def ymd(b, d):
    """Age in whole years, months and days from b to d by calendar counting."""
    y = d.year - b.year - ((d.month, d.day) < (b.month, b.day))
    m = (d.month - b.month - (d.day < b.day)) % 12
    anchor = datetime.date(b.year + y + (b.month + m - 1) // 12, (b.month + m - 1) % 12 + 1, b.day)
    return f"{y} y {m} m {(d - anchor).days} d"


D = datetime.date
days = lambda a, b: (b - a).days
OZ, GROS, LIV = 576, 72, 9216          # grains to the once, to the gros, to the livre

# ---- 7.1 dates, the five bottles, the ether
cs("1a days", f"{days(D(1777, 9, 5), D(1783, 6, 18))} days", "2112 days")
cs("1a weekdays", "a " + D(1777, 9, 5).strftime("%A") + " and the second a " + D(1783, 6, 18).strftime("%A"),
   "a Friday and the second a Wednesday")
r = [-2, 2, 3, 4, 4.5]
steps = [r[i + 1] - r[i] for i in range(4)]
if steps != [4, 1, 1, 0.5]:
    fails.append(f"1b differences: {steps}")
n[0] += 1
cs("1b sum", "6\\tfrac12" if sum(steps) == 6.5 else "other", "6\\tfrac12")
ck("1b mean per gros", sum(steps) / 4, 3, "1.625")
for lab, num, exp in (("8", 8, "0.286"), ("10", 10, "0.357"), ("20", 20, "0.714"), ("25", 25, "0.893")):
    ck("1c " + lab + "/28", num / 28, 3, exp)
cs("1d age", ymd(D(1749, 3, 23), D(1777, 9, 5)), "28 y 5 m 13 d")

# ---- 7.2 Crawford, Magellan, Wilcke
cs("2a", f"$1363 \\times 3/47 = {1363 * 3 / 47:g}$", "$1363 \\times 3/47 = 87$")
ck("2b", 87 / 18.6, 4, "4.6774")
ck("2c", 72 * 180 / 100, 1, "129.6")
A, N = 73, 3.5
ck("2d K_W", (A - N) / N, 3, "19.857")
ck("2d derivative", -A / N ** 2, 3, "-5.959")
ck("2d change", A / N ** 2 / 8, 3, "0.745")

# ---- 7.3 Cavendish
cs("3a days", f"{days(D(1783, 5, 1), D(1783, 6, 18))} days", "48 days")
tF = 32 + (-40 - 32) * 180 / (215.3 - 32)
ck("3b t_F", tF, 3, "-38.704")
ck("3b distance", abs(tF - (-38 - 2 / 3)), 3, "0.037")
ck("3c x", 50 * 155 / (1700 - 155), 3, "5.016")
ck("3c x with 55", 55 * 155 / (1700 - 155), 3, "5.518")

# ---- 7.4 the unit of 60 and the sheet iron
v = [58.716, 60, 60.856]
ck("4a mean", sum(v) / 3, 3, "59.857")
ck("4a spread", max(v) - min(v), 2, "2.14")
ck("4a spread per cent", (max(v) - min(v)) / 60 * 100, 1, "3.6")
ice = 17 * OZ + 5 * GROS + 4
cs("4b grains", f"= {ice}$ grains", "= 10156$ grains")
ck("4b livre", ice / LIV, 7, "1.1019965")
ck("4b excess livre", 1.109795 - ice / LIV, 7, "0.0077985")
ck("4b excess grains", (1.109795 - ice / LIV) * LIV, 2, "71.87")
ck("4c c words", ice / LIV * 60 / (71028 / LIV * 78), 6, "0.109989")
ck("4c c decimals", 1.109795 * 60 / (7.7070319 * 78), 7, "0.1107675")
ck("4c difference", 0.110770 - 0.109985, 6, "0.000785")
ck("4c per cent", (0.110770 - 0.109985) / 0.109985 * 100, 2, "0.71")
cs("4c mass", f"{71028 / LIV}", "7.70703125")

# ---- 7.5 the ice as a measure
heat = lambda T: T + T * T / 200
ck("5a 60", heat(60), 0, "78")
ck("5a 30", heat(30), 1, "34.5")
ck("5a ratio", heat(30) / heat(60), 4, "0.4423")
ck("5b 1200", heat(400), 0, "1200")
ck("5b 112", heat(80), 0, "112")
ck("5b ratio", heat(400) / heat(80), 3, "10.714")
ck("5b 750", heat(300), 0, "750")
ck("5b ratio 2", heat(300) / heat(60), 3, "9.615")
# integral of 60(1 + j/10) from 0 to J is 60 (J + J^2/20)
h2 = lambda J: 60 * (J + J * J / 20)
ck("5c one", h2(1), 0, "63")
ck("5c two", h2(2), 0, "132")
ck("5c ratio", h2(2) / h2(1), 4, "2.0952")

# ---- 7.6 Article III
g60 = 1 * LIV + 8 * OZ + 3 * GROS + 60
cs("6a grains", f"{g60}", "14100")
ck("6a livre", g60 / LIV, 5, "1.52995")
ck("6a livre 62", (g60 + 2) / LIV, 5, "1.53016")
cs("6a grains 62", f"{g60 + 2}", "14102")
m, nn, a, b, c, g = 9 / 25, 16 / 25, 1, 0.21689, 0.439116, 1.52995
Dd = m * (a - c) + nn * (b - c)
ck("6b D", Dd, 7, "0.0596936")
ck("6b x", 60 * g / Dd, 2, "1537.80")
ck("6b amplification", c * (m + nn) / Dd, 3, "7.356")
for cc, exp in ((0.85, "400"), (0.90, "600"), (0.95, "1200")):
    ck(f"6c x for c={cc}", 60 / (1 - cc), 0, exp)
tot = 3 * LIV + 2 * OZ + 2 * GROS
cs("6d grains", f"{tot}", "28944")
ck("6d per livre", tot / 3.5, 2, "8269.71")
cs("6d printed", f"{14 * OZ + 2 * GROS + 62}", "8270")

# ---- 7.7 the replies
cs("7a days 28 June", f"{days(D(1783, 6, 18), D(1783, 6, 28))} days", "10 days")
cs("7a days 28 May", f"{days(D(1783, 6, 18), D(1784, 5, 28))} days", "345 days")
cs("7a weekday", D(1784, 5, 28).strftime("%A"), "Friday")
ck("7b 87", 87 / 4.7490, 2, "18.32")
ck("7b 18.6", 18.6 / 1.7900, 2, "10.39")
ck("7c ratio", 4.7490 / 1.7900, 3, "2.653")

# ---- 7.8 the word "calorique"
ck("8a difference", 0.110770 - 0.109985, 6, "0.000785")
ck("8a per cent", (0.110770 - 0.109985) / 0.109985 * 100, 2, "0.71")
cs("8b total", f"{5 + 6 + 17 + 5}", "33")
cs("8c days 1", f"{days(D(1787, 4, 18), D(1787, 5, 2))} days", "14 days")
cs("8c days 2", f"{days(D(1787, 5, 2), D(1789, 2, 4))} days", "644 days")
cs("8c weekdays", "Wednesdays" if D(1787, 4, 18).strftime("%A") == D(1787, 5, 2).strftime("%A") == "Wednesday" else "other", "Wednesdays")

# ---- 7.9 the end
cs("9a days", f"{days(D(1793, 11, 24), D(1794, 5, 8))} days", "165 days")
cs("9a weekdays", D(1793, 11, 24).strftime("%A") + " and 8 May 1794 a " + D(1794, 5, 8).strftime("%A"),
   "Sunday and 8 May 1794 a Thursday")
if 23 + 30 + 31 + 24 != days(D(1793, 8, 8), D(1793, 11, 24)):
    fails.append("9b: the sum of the month parts differs from the day count")
cs("9b text", f"= {days(D(1793, 8, 8), D(1793, 11, 24))}$ days", "= 108$ days")
cs("9c age March", ymd(D(1749, 3, 23), D(1827, 3, 5)), "77 y 11 m 10 d")
cs("9c age May", ymd(D(1749, 3, 23), D(1827, 5, 5)), "78 y 1 m 12 d")
cs("9c interval", f"{days(D(1827, 3, 5), D(1827, 5, 5))} days", "61 days")

if fails:
    print("\n".join(fails))
    print("FAIL")
    raise SystemExit(1)
print(f"{n[0]} checks")
print("PASS")
