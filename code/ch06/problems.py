"""Problems of chapter 6: recompute every number of the solutions (adapted from code/ch05/problems.py).
Run from ROOT: python -X utf8 code/ch06/problems.py

Each check computes a value from the data of the problem, formats it to the stated number of decimals, compares it
with the string that stands in the text of the solution, and asserts that the string stands in the Solutions of
ch06/chapter06.md. Prints PASS or the failures.
"""
import datetime
from fractions import Fraction as F

txt = open("ch06/chapter06.md", encoding="utf-8").read()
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


def ogg(g, nd=0):
    """grains -> 'o g gr' of the Traite: 576 grains to the once, 72 to the gros."""
    o, r = divmod(g, 576)
    gr, r = divmod(r, 72)
    return f"{int(o)} o {int(gr)} g {r:.{nd}f} gr"


D = datetime.date

# ---- 6.1 Warltire's flask and Cavendish's globe (6.2) to (6.5), (6.7)
for name, gpo, exp in (("avoirdupois", 437.5, "3.27"), ("troy", 480, "2.98")):
    ck("1a " + name, 2 / (14 * gpo) * 1e4, 2, exp)
ck("1b volume of three pints", 3 * 28.875 * 2.54 ** 3, 1, "1419.5")
dV = 2 * 64.79891 / 1.204
ck("1b dV", dV, 1, "107.6")
ck("1b dV %", dV / (3 * 28.875 * 2.54 ** 3) * 100, 1, "7.6")
ck("1c bound", 0.2 / 24000 * 1e6, 2, "8.33")
ck("1c ratio", (2 / 6125) / (0.2 / 24000), 1, "39.2")

# ---- 6.2 Watt's arithmetic (6.43), (6.45), (6.48)
ck("2a ratio", 2 / 9.6, 4, "0.2083")
ck("2a ounce", 576 / 4.8, 0, "120")
ck("2a share", 5 / 29 * 100, 2, "17.24")
ck("2b ice 1", 68.634 * 135, 3, "9265.590")
ck("2b ice 2", 29.547 * 135, 3, "3988.845")
ck("2c x", 120 * 1395 / 352, 2, "475.57")
ck("2c nitre", 10 * 60 / 105, 2, "5.71")
ck("2c air", 50 * 480 / 700, 2, "34.29")
cs("2d days", f"{(D(1784, 4, 22) - D(1783, 4, 26)).days} days", "362 days")
cs("2d weekday", D(1783, 4, 26).strftime("%A"), "Saturday")

# ---- 6.3 Lavoisier's water of 24 June 1783 (6.71), (6.74), (6.75)
cs("3a grains", f"{5 * 72} grains", "360 grains")
rho_v, rho_i, V_v, V_i = 0.47317, 0.037449, 12, 22.924345
th_o = V_v * rho_v / (V_v * rho_v + V_i * rho_i)
th_h = 1 - th_o
ck("3b theta_o", th_o, 8, "0.86866223")
ck("3b theta_h", th_h, 8, "0.13133777")
ck("3b diff", (th_o - 0.86866273) * 1e7, 1, "-5.0")
cs("3c oxygen", ogg(th_o * 9216, 1), "13 o 7 g 13.6 gr")
cs("3c hydrogen", ogg(th_h * 9216, 1), "2 o 0 g 58.4 gr")
ck("3c grains", th_o * 9216, 1, "8005.6")
cs("3d days", f"{(D(1784, 1, 15) - D(1783, 6, 24)).days} days", "205 days")

# ---- 6.4 Monge's run (6.100) to (6.112)
tot = 442.03 + 1786.53
ck("4a total", tot, 2, "2228.56")
ck("4a share", 442.03 / tot * 100, 1, "19.8")
ck("4a ratio", 1786.53 / 442.03, 2, "4.04")
ck("4b corrected", tot * 323 / 329, 2, "2187.92")
ck("4b diff", tot * 323 / 329 - 2187.56, 2, "0.36")
ck("4c percent", 98.55 / 2187.56 * 100, 2, "4.51")
ck("4c bound", 98.55 / 0.005, 0, "19710")
ck("4d pinte", 1728 / 35.865, 2, "48.18")

# ---- 6.5 Cavendish's table of 1784 (6.130) to (6.135)
rows = [(1.241, .686, 1.555), (1.055, .642, 1.413), (.706, .647, 1.059), (.423, .612, .811), (.331, .476, .855), (.206, .294, .912)]
ck("5a residual", max(abs(1 + q - d - r) for q, d, r in rows), 3, "0.000")
ck("5b ratio 1", .423 / (5 / 24), 3, "2.030")
ck("5b ratio 2", .423 / (.612 - .423), 3, "2.238")
ck("5b one fifth", .2 - (.612 - .423), 3, "0.011")
ck("5c upper", 4.8 * 30 / 29, 4, "4.9655")
ck("5c reverse", 5 * 29 / 30, 4, "4.8333")
ck("5c 16/17", 16 / 17, 4, "0.9412")
ck("5c four fifths", .811 - 4 / 5, 3, "0.011")

# ---- 6.6 the letters (6.170), (6.171)
cs("6a 155", f"{(D(1784, 4, 29) - D(1783, 11, 26)).days} days", "155 days")
cs("6a 156", f"{(D(1784, 4, 30) - D(1783, 11, 26)).days} days", "156 days")
cs("6a 211", f"{(D(1784, 11, 26) - D(1784, 4, 29)).days} days", "211 days")
cs("6b 160", f"{(D(1783, 12, 1) - D(1783, 6, 24)).days} days", "160 days")
cs("6b 172", f"{(D(1783, 12, 13) - D(1783, 6, 24)).days} days", "172 days")
cs("6c 789", f"{(D(1786, 6, 27) - D(1784, 4, 29)).days} days", "789 days")
cs("6d weekdays", ", ".join(D(*d).strftime("%A") for d in ((1783, 11, 26), (1783, 12, 1), (1783, 12, 13))), "Wednesday, Monday, Saturday")

# ---- 6.7 Meusnier and Lavoisier (6.190) to (6.207)
d1, d2 = 3 * 576 + 72, 576 + 7 * 72
cs("7a d1", f"{d1} grains", "1800 grains")
cs("7a d2", f"{d2} grains", "1080 grains")
ck("7a sixth 1", d1 / 6, 0, "300")
ck("7a sixth 2", d2 / 6, 0, "180")
cs("7b tube 1", ogg(5 * d1 / 6), "2 o 4 g 60 gr")
cs("7b tube 2", ogg(5 * d2 / 6), "1 o 4 g 36 gr")
ck("7b grains 1", 5 * d1 / 6, 0, "1500")
ck("7b grains 2", 5 * d2 / 6, 0, "900")
ck("7c 198/1559", 198 / 1559, 4, "0.1270")
ck("7c 1/7", 1 / 7, 4, "0.1429")
ck("7c gap", 1 / 7 - 198 / 1559, 4, "0.0159")
cs("7d 302", f"{(D(1784, 4, 21) - D(1783, 6, 24)).days} days", "302 days")
cs("7d 316", f"{(D(1784, 5, 5) - D(1783, 6, 24)).days} days", "316 days")
cs("7d weekdays", f"{D(1784, 4, 21).strftime('%A')} and {D(1784, 5, 5).strftime('%A')}", "Wednesday and Wednesday")

# ---- 6.8 Cavendish 1785 (6.221), (6.223), (6.224), (6.228)
cs("8a ratio", str(F(28, 5) / F(12, 5)), "7/3")
ck("8a decimal", F(28, 5) / F(12, 5), 3, "2.333")
ck("8b lees", 1.4 / 0.1, 1, "14.0")
ck("8b percent", 0.05 / 1.4 * 100, 1, "3.6")
ck("8c bubble", 1 / 120 * 100, 3, "0.833")
cs("8d 65", f"{(D(1785, 8, 6) - D(1785, 6, 2)).days} days", "65 days")
cs("8d 110", f"{(D(1785, 11, 24) - D(1785, 8, 6)).days} days", "110 days")
cs("8d weekdays", f"{D(1785, 8, 6).strftime('%A')} and {D(1785, 7, 31).strftime('%A')}", "Saturday and Sunday")

# ---- 6.9 the Traite (6.254) to (6.271)
cs("9a grains", f"{510 * 9216:,}".replace(",", " "), "4 700 160")
ck("9b gain", 20073.30 + 72, 2, "20145.30")
ck("9b loss", 19963.36 + 181.94, 2, "20145.30")
bound = 2 * .5 + 2 * .005 + 6 * .5
ck("9c bound", bound, 2, "4.01")
ck("9c oxygen", 19963.36 / bound, 0, "4978")
ck("9c hydrogen", 20073.30 / bound, 0, "5006")
ck("9c percent", 19963.36 / (510 * 9216) * 100, 2, "0.42")
cs("9d water", f"{16026 // 9216} l {ogg(16026 % 9216)}", "1 l 11 o 6 g 42 gr")

print(f"{n[0]} checks")
if fails:
    print("FAIL")
    for f in fails:
        print(" ", f)
else:
    print("PASS")
raise SystemExit(1 if fails else 0)
