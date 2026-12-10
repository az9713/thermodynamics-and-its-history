"""Episode 17.5: every number that ch17/ep175.md prints.

Inputs: Rankine, Trans. RSE XX (1850), p. 155 (constants of water), p. 175
(k_r = 229 ft, 1/CnM = 153 ft), p. 177 (1/CnM = 153.48 ft = 46.78 m), p. 185
(the two expansions); supplement p. 191-193; letter, Annalen Bd. 81, p. 175;
Clausius 1850, (24.), (33.), Table VI, Table V, (35.); Thomson art. XV,
table of par. 58 (all as the page maps of EVIDENCE.md REPORT 5.1 to 5.3 give them).
Run: python code/ch17/ep175_numbers.py   -> prints the numbers and PASS.
"""
import datetime as dt
import math
from scipy.integrate import quad

checks = []


def check(name, value, target, tol):
    good = abs(value - target) <= tol
    checks.append(good)
    print("  %-60s %11.5f  target %11.5f  %s" % (name, value, target, "ok" if good else "FAIL"))
    return value


def show(name, value):
    print("  %-60s %11.5f" % (name, value))
    return value


print("1. Dates")
d1, d2 = dt.date(1850, 8, 15), dt.date(1850, 9, 14)
check("days from 15 Aug 1850 to 14 Sep 1850", (d2 - d1).days, 30, 0)
check("weekday of 15 Aug 1850 (Thursday = 3)", d1.weekday(), 3, 0)
check("days from 14 Sep 1850 to 15 Oct 1850", (dt.date(1850, 10, 15) - d2).days, 31, 0)
check("days from 30 Nov 1850 to 2 Dec 1850", (dt.date(1850, 12, 2) - dt.date(1850, 11, 30)).days, 2, 0)

print("2. Joule's equivalent in the letter (p. 175) and the supplement (p. 191-193)")
KW = check("772 ft per F x 1.8 = ft per C", 772 * 1.8, 1389.6, 1e-9)
check("1389.6 ft x 0.3048 = m (printed 423,54)", KW * 0.3048, 423.55, 0.005)
kr_air = 238.66
check("k_r(air)/K_W = 238.66/1389.6 (printed 0,1717)", kr_air / KW, 0.1717, 0.0001)
show("238.66/1388.6 (the Annalen misprint)", kr_air / 1388.6)
cp_air = check("0.1717 x 1.4 (printed 0,2404)", 0.1717 * 1.4, 0.2404, 0.00005)
check("0.2669 - 0.2404 (printed 0.0265)", 0.2669 - 0.2404, 0.0265, 1e-9)
check("0.0265/0.2404 (one-ninth: 0.111)", 0.0265 / 0.2404, 0.1102, 0.0001)
KP_st = check("steam K_P = 1389.6 x 0.305 (printed 422,83)", KW * 0.305, 423.83, 0.005)
kr_st = check("k_r(steam) = K_P - 153.48 (printed 269,35)", KP_st - 153.48, 270.35, 0.005)
check("270.35/1389.6 (printed 0,194)", kr_st / KW, 0.1946, 0.0001)
check("1 + N = 423.83/270.35 (printed 1,57)", KP_st / kr_st, 1.568, 0.0005)
check("1252/1389.6 (Thomson: 'etwa 7/8' = 0.875)", 1252 / KW, 0.901, 0.0005)

print("3. Rankine's x = tau dP/(P dtau) for water, p. 155: tau = 274.6 + t")
LN10 = math.log(10)
beta = 10 ** 3.1851091
gamma = 10 ** 5.0827176
bp, gp = beta * LN10, gamma * LN10
C = 274.6


def x_R(tc):
    tau = C + tc
    return bp / tau + 2 * gp / tau ** 2


for tc, xt in [(0, 20.23), (50, 16.15), (100, 13.38), (150, 11.40), (200, 9.90)]:
    check("x at %3d C" % tc, x_R(tc), xt, 0.005)

print("4. h from (17.81) with Rankine's data, and from Clausius (33.)")
sets = {"1850": (229.0, 153.0, 1252.0), "supp": (270.35, 153.48, 1389.6)}


def h_R(tc, which):
    kr, R, J = sets[which]
    return (kr + R * (1 - x_R(tc))) / J


def r24(tc):
    return 606.5 - 0.695 * tc - 0.00002 * tc ** 2 - 0.0000003 * tc ** 3


def h_C(tc, a=273.0):
    return 0.305 - r24(tc) / (a + tc)


tabVI = {0: -1.916, 50: -1.465, 100: -1.133, 150: -0.879, 200: -0.676}
th_col2 = {0: -1.863, 50: -1.479, 100: -1.174, 150: -0.951, 200: -0.780}
for tc in (0, 50, 100, 150, 200):
    show("t=%3d: h Rankine 1850 (229, 153, 1252 ft)" % tc, h_R(tc, "1850"))
    show("t=%3d: h Rankine supplement (270.35, 153.48, 1389.6)" % tc, h_R(tc, "supp"))
    check("t=%3d: h Clausius (33.) against Table VI" % tc, h_C(tc), tabVI[tc], 0.0011)
    show("t=%3d: Thomson par. 58, col. 2 (printed)" % tc, th_col2[tc])
check("h Rankine 1850 at 100", h_R(100, "1850"), -1.330, 0.0005)
check("h Rankine supplement at 100", h_R(100, "supp"), -1.173, 0.0005)

print("5. The two terms at 100 C")
show("c_p of Rankine (supplement) = 423.83/1389.6", KP_st / KW)
AR_x = check("A R x, supplement: 153.48 x 13.38/1389.6", 153.48 * x_R(100) / KW, 1.478, 0.0005)
rT = check("r/T, Clausius: r(100)/373", r24(100) / 373, 1.4383, 0.0001)
check("ratio A R x / (r/T)", AR_x / rT, 1.028, 0.0005)
check("Clausius Table V: 0,645/0,622", 0.645 / 0.622, 1.037, 0.0005)
Jft = check("J* = R x (a+t)/r, ft (R = 153.48 ft, a = 274.6)", 153.48 * x_R(100) * (C + 100) / r24(100), 1434.3, 0.05)
check("J* in m (x 0.3048)", Jft * 0.3048, 437.17, 0.01)
Jft2 = check("J* with a = 273 in r/T: R x / (r/373), ft", 153.48 * x_R(100) / rT, 1428.2, 0.05)
check("J* with a = 273, m", Jft2 * 0.3048, 435.30, 0.01)
check("Clausius 257 x 1,699 = 437 (17.73)", 257 * 1.699, 436.6, 0.05)

print("6. Size of A sigma dp/dt at 100 C (sigma = 0,001 m^3)")
p100 = 10333.0
dpdt = check("dp/dt = p x / tau (kg/m^2 per C)", p100 * x_R(100) / (C + 100), 369.1, 0.1)
check("A sigma dp/dt with 1/A = 423.55", 0.001 * dpdt / 423.55, 0.00087, 0.00001)

print("7. Liquefaction, [p177-a]: ln m = int_{tau2}^{tau1} K_S/L dtau")


def one_minus_m(t1, t2, which, kr_override=None):
    kr, R, J = sets[which]
    if kr_override is not None:
        kr = kr_override

    def f(tc):
        KS = kr + R * (1 - x_R(tc))
        L = J * (606.5 - 0.695 * tc)
        return KS / L
    val, _ = quad(f, t2, t1)
    return 1 - math.exp(val)


check("1850, 144.1 -> 81.7 (printed .14)", one_minus_m(144.1, 81.7, "1850"), 0.1388, 0.0005)
check("1850, 170.9 -> 100 (printed .148)", one_minus_m(170.9, 100, "1850"), 0.1477, 0.0005)
check("supplement, 144.1 -> 81.7", one_minus_m(144.1, 81.7, "supp"), 0.123, 0.0005)
check("supplement, 170.9 -> 100", one_minus_m(170.9, 100, "supp"), 0.131, 0.0005)
show("supplement with the printed 269.35, 144.1 -> 81.7", one_minus_m(144.1, 81.7, "supp", 269.35))
show("supplement with the printed 269.35, 170.9 -> 100", one_minus_m(170.9, 100, "supp", 269.35))

print("8. Differences printed in the text")
check("|h(1850) - h(Clausius)| at 100", h_C(100) - h_R(100, "1850"), 0.197, 0.0005)
check("|h(letter) - h(Clausius)| at 100", h_C(100) - h_R(100, "supp"), 0.040, 0.0005)
check("1 - m: 1850 minus supplement, first example", one_minus_m(144.1, 81.7, "1850") - one_minus_m(144.1, 81.7, "supp"), 0.0155, 0.0005)
check("1 - m: 1850 minus supplement, second example", one_minus_m(170.9, 100, "1850") - one_minus_m(170.9, 100, "supp"), 0.0167, 0.0005)
check("A sigma dp/dt as a fraction of 0,305 (per cent)", 100 * 0.001 * dpdt / 423.55 / 0.305, 0.285, 0.001)
check("J* (m) minus the printed 437", Jft * 0.3048 - 437, 0.17, 0.005)

print("9. Word count of ch17/ep175.md (notes, comments and mathematics not counted)")
import re, os
here = os.path.dirname(os.path.abspath(__file__))
txt = open(os.path.join(here, "..", "..", "ch17", "ep175.md"), encoding="utf-8").read()
body = txt.split("<!-- Notes of episode 17.5 -->")[0]
body = re.sub(r"<!--.*?-->", " ", body, flags=re.S)
body = re.sub(r"\$\$.*?\$\$", " ", body, flags=re.S)
body = re.sub(r"\$[^$]*\$", " ", body)
body = re.sub(r"\[\^175-\d+\]", " ", body)
words = re.findall(r"[A-Za-z\u00c0-\u017f][A-Za-z\u00c0-\u017f'\-]*", body)
show("words in the episode body", len(words))

print()
print("PASS" if all(checks) else "FAIL")
assert all(checks)
