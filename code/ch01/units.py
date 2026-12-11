# code/ch01/units.py -- checks of every unit conversion and every number that
# ch01/CH01-FRAME.md prints. Exact arithmetic with fractions.Fraction.
# Data are typed inline from EVIDENCE.md REPORT 6.1 (sections 5d to 5g) and
# REPORT 6.2 (page maps of Power, Hooke, Mariotte), and agree with the step 6
# scripts in code/ch01/step6-checks/ (cond_check.py, rar_check.py,
# check_power_hooke.py, check_mariotte.py, fire_gain.py).
# Run:  python -X utf8 code/ch01/units.py      (prints PASS at the end)
from fractions import Fraction as F
from math import log

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def mixed(x):
    x = F(x)
    sign = "-" if x < 0 else ""
    x = abs(x)
    w = x.numerator // x.denominator
    r = x - w
    if r == 0:
        return f"{sign}{w}"
    return f"{sign}{w} {r.numerator}/{r.denominator}" if w else f"{sign}{r.numerator}/{r.denominator}"


def p(s):
    """Parse a printed mixed number such as '29 2/16' or '00'."""
    parts = s.split()
    v = F(int(parts[0]))
    if len(parts) > 1:
        v += F(parts[1])
    return v


# ---------------------------------------------------------------------------
print("== 1. Units and notations of the 1660s ==")
# Power's decimal with a bar: 28|4 = 28.4 (REPORT 6.2, flag P-F1).
def bar(s):
    a, b = s.split("|")
    return F(int(a)) + F(int(b), 10 ** len(b))
check(bar("28|4") == F("28.4"), "Power 28|4 = 28.4")
check(bar("50|15") == F("50.15"), "Power 50|15 = 50.15")
check(bar("14|2") == F("14.2") and bar("14|02") == F("14.02"), "Power 14|2, 14|02")
print("Power 28|4 =", float(bar("28|4")), "; 14|2 (text p.128) =", float(bar("14|2")),
      "; 14|02 (table p.129) =", float(bar("14|02")),
      "; difference =", float(bar("14|2") - bar("14|02")), "in")
check(bar("14|2") - bar("14|02") == F("0.18"), "14.2 - 14.02 = 0.18")

# Mariotte: pouce and ligne. p. 50-52: "27 poulces 11 lignes, c'est a dire 335 lignes";
# p. 193: 28 pouces divided into 336 parts of one ligne each.
LIGNES_PER_POUCE = 12
check(27 * LIGNES_PER_POUCE + 11 == 335, "27 pouces 11 lignes = 335 lignes")
check(28 * LIGNES_PER_POUCE == 336, "28 pouces = 336 lignes")
print("Mariotte: 27 pouces 11 lignes = 335 lignes and 28 pouces = 336 lignes give 1 pouce = 12 lignes")

# Boyle: 29 2/16 = 29 1/8 (two printings of one value, Defence p. 60).
check(p("29 2/16") == F(233, 8), "29 2/16 = 29 1/8")
print("Boyle C (condensation) 29 2/16 =", mixed(p("29 2/16")), "=", float(p("29 2/16")))

# Hooke p. 227: "thirty five feet, or seven geometrical paces"; 35000 ft "or seven miles".
ft_per_pace = F(35, 7)
ft_per_mile = F(35000, 7)
check(ft_per_pace == 5, "1 geometrical pace = 5 ft")
check(ft_per_mile / ft_per_pace == 1000, "1 mile = 1000 paces")
print("Hooke: 1 pace =", ft_per_pace, "ft; 1 mile =", ft_per_mile, "ft =", ft_per_mile / ft_per_pace, "paces")

# Boyle 1673, FF Exper. IV (OCR): "four Scruples or eighty Grains" -> 20 grains per scruple.
check(F(80, 4) == 20, "1 scruple = 20 grains")
GR_PER_OZ = 480  # ASSUMPTION: Boyle states no weight system (REPORT 6.1, 5d)
GR_PER_DRACHM = 60  # ASSUMPTION, used only for the coral trial
print("Boyle 1673: 1 scruple = 20 grains (printed, OCR); 1 ounce = 480 grains and 1 drachm = 60 grains (assumed)")

# Hooke p. 227: 30 in x 14000 = 420000 in = 35000 ft.
H0_in = 30 * 14000
check(H0_in == 420000 and F(H0_in, 12) == 35000, "30 in x 14000 = 35000 ft")
print("Hooke: 30 in x 14000 =", H0_in, "in =", F(H0_in, 12), "ft")

# ---------------------------------------------------------------------------
print("\n== 2. Boyle, Defence 1662, p. 60: condensation table ==")
C_cond = p("29 2/16")
cond = [  # AA (quarter-inch spaces), A (inches), B, D printed, E printed
    (48, "12", "00", "29 2/16", "29 2/16"), (46, "11 1/2", "01 7/16", "30 9/16", "30 6/16"),
    (44, "11", "02 13/16", "31 15/16", "31 12/16"), (42, "10 1/2", "04 6/16", "33 8/16", "33 1/7"),
    (40, "10", "06 3/16", "35 5/16", "35"), (38, "9 1/2", "07 14/16", "37", "36 15/19"),
    (36, "9", "10 2/16", "39 4/16", "38 7/8"), (34, "8 1/2", "12 8/16", "41 10/16", "41 2/17"),
    (32, "8", "15 1/16", "44 3/16", "43 11/16"), (30, "7 1/2", "17 15/16", "47 1/16", "46 3/5"),
    (28, "7", "21 3/16", "50 5/16", "50"), (26, "6 1/2", "25 3/16", "54 5/16", "53 10/13"),
    (24, "6", "29 11/16", "58 13/16", "58 2/8"), (23, "5 3/4", "32 3/16", "61 5/16", "60 18/23"),
    (22, "5 1/2", "34 15/16", "64 1/16", "63 6/11"), (21, "5 1/4", "37 15/16", "67 1/16", "66 4/7"),
    (20, "5", "41 9/16", "70 11/16", "70"), (19, "4 3/4", "45", "74 2/16", "73 11/19"),
    (18, "4 1/2", "48 12/16", "77 14/16", "77 2/3"), (17, "4 1/4", "53 11/16", "82 12/16", "82 4/17"),
    (16, "4", "58 2/16", "87 14/16", "87 3/8"), (15, "3 3/4", "63 15/16", "93 1/16", "93 1/5"),
    (14, "3 1/2", "71 5/16", "100 7/16", "99 6/7"), (13, "3 1/4", "78 11/16", "107 13/16", "107 7/13"),
    (12, "3", "88 7/16", "117 9/16", "116 4/8"),
]
check(len(cond) == 25, "25 condensation rows")
n_DBC = n_Eok = 0
res = {}
for AA, A, B, D, E in cond:
    a, b, d, e = p(A), p(B), p(D), p(E)
    check(a * 4 == AA, f"A = AA/4 at AA={AA}")
    if b + C_cond == d:
        n_DBC += 1
    ehat = C_cond * F(48, AA)  # E = C x 48 / AA (V0 = 48 spaces = 12 in)
    if ehat == e:
        n_Eok += 1
    res[AA] = (d, ehat, d - ehat, (d - ehat) / ehat)  # residual with the PRINTED D
check(n_DBC == 23, "D = B + C in 23 of 25 rows")
print("D = B + C holds in", n_DBC, "of 25 rows")
# Fault 1: AA = 42
e42 = C_cond * F(48, 42)
check(e42 == F(33) + F(2, 7), "29 2/16 x 48/42 = 33 2/7")
check(e42 - (F(33) + F(1, 7)) == F(1, 7), "printed 33 1/7 is 1/7 low")
print("AA=42: 29 2/16 x 48/42 =", mixed(e42), "; printed 33 1/7; difference", F(1, 7), "in")
# Fault 2: AA = 17
s17 = p("53 11/16") + C_cond
check(s17 == p("82 13/16") and s17 - p("82 12/16") == F(1, 16), "AA=17 D off by 1/16")
print("AA=17: B + C =", mixed(s17), "; printed D 82 12/16; difference 1/16 in")
# Fault 3: AA = 16
s16 = p("58 2/16") + C_cond
s16b = p("58 12/16") + C_cond
check(s16 == p("87 4/16") and s16b == p("87 14/16"), "AA=16 B 58 2/16 vs 58 12/16")
print("AA=16: printed B 58 2/16 gives B + C =", mixed(s16), "; B = 58 12/16 gives", mixed(s16b), "= printed D")
# E column: exact matches and rounded cells
rounded = [AA for AA, A, B, D, E in cond if C_cond * F(48, AA) != p(E) and AA != 42]
check(sorted(rounded) == sorted([46, 44, 40, 36, 28, 20]), "six rounded E cells")
print("E cells that differ from C x 48/AA: AA = 42 (error) and the rounded cells AA =", sorted(rounded, reverse=True))
# Residuals (printed D minus computed E)
mxAA = max(res, key=lambda k: abs(res[k][2]))
check(mxAA == 12 and res[12][2] == F(17, 16), "largest residual 1 1/16 in at AA = 12")
print("largest |D - E|:", mixed(res[12][2]), "=", float(res[12][2]), "in at AA = 12 (D =", mixed(res[12][0]),
      ", E =", mixed(res[12][1]), ")")
mxrel = max(res, key=lambda k: res[k][3])
check(mxrel == 34 and abs(float(res[34][3]) * 100 - 1.234) < 0.001, "largest relative +1.234 % at AA=34")
print("largest relative residual: %+.3f %% at AA = %d" % (float(res[34][3]) * 100, mxrel))
neg = [k for k in res if res[k][2] < 0]
zero = [k for k in res if res[k][2] == 0]
check(neg == [15] and zero == [48], "only AA=15 negative, AA=48 zero")
print("residual negative only at AA = 15 (%+.4f in, %+.3f %%); zero at AA = 48" %
      (float(res[15][2]), float(res[15][3]) * 100))
mn_rel = min(res[k][3] for k in res)
print("relative residual range (printed D): %+.3f %% to %+.3f %%" % (float(mn_rel) * 100, float(res[34][3]) * 100))

# ---------------------------------------------------------------------------
print("\n== 3. Boyle, Defence 1662, p. 64: rarefaction table ==")
C_rar = p("29 3/4")
rar = [  # A (spaces of one inch), B printed (None = not resolved), D printed (None = not resolved)
    (F(1), "0", "29 3/4"), (F(3, 2), None, None), (F(2), "15 3/8", "14 3/8"), (F(3), "20 2/8", "9 4/8"),
    (F(4), "22 5/8", "7 1/8"), (F(5), "24 1/8", "5 5/8"), (F(6), "24 7/8", "4 7/8"), (F(7), "25 4/8", "4 2/8"),
    (F(8), "26", "3 6/8"), (F(9), "26 3/8", "3 3/8"), (F(10), "26 6/8", "3"), (F(12), "27 1/8", "2 5/8"),
    (F(14), None, None), (F(16), None, "2"), (F(18), "27 7/8", "1 7/8"), (F(20), "28", "1 6/8"),
    (F(24), "28 2/8", "1 4/8"), (F(28), "28 3/8", "1 3/8"), (F(32), "28 4/8", "1 2/8"),
]
check(len(rar) == 19, "19 rarefaction rows")
rr = {}
for A, B, D in rar:
    if B is not None and D is not None:
        check(C_rar - p(B) == p(D), f"D = C - B at A={A}")
    if D is not None:
        ehat = C_rar / A
        rr[A] = (p(D) - ehat, (p(D) - ehat) / ehat)
lo = min(rr, key=lambda k: rr[k][1])
hi = max(rr, key=lambda k: rr[k][1])
check(lo == 5 and abs(float(rr[5][1]) * 100 + 5.46) < 0.005, "rarefaction min -5.46 % at A=5")
check(hi == 32 and abs(float(rr[32][1]) * 100 - 34.45) < 0.005, "rarefaction max +34.45 % at A=32")
check(rr[F(2)][0] == F(-1, 2) and rr[F(32)][0] == F(41, 128), "abs residuals -1/2 and +41/128")
print("relative residual from %+.2f %% (A = 5) to %+.2f %% (A = 32); absolute from %s in (A = 2) to %s = %.4f in (A = 32)"
      % (float(rr[5][1]) * 100, float(rr[32][1]) * 100, mixed(rr[F(2)][0]), mixed(rr[F(32)][0]), float(rr[F(32)][0])))
# p. 67: "differ'd not a quarter of an Inch" at four times the extent
E4 = C_rar / 4
check(E4 == p("7 7/16"), "E at A=4 = 7 7/16")
gap4 = p("22 5/8") - (C_rar - E4)
check(C_rar - E4 == p("22 5/16") and gap4 == F(5, 16) and gap4 > F(1, 4), "p.67: 5/16 > 1/4")
print("A=4: C - E =", mixed(C_rar - E4), "; printed B 22 5/8; difference", gap4, "in, more than 1/4 in")

# ---------------------------------------------------------------------------
print("\n== 3b. Bounds of Part 2.5 for Boyle's two tables (worst case, linear) ==")
# |delta r| <= dh + |1 - V0/V| dp0 + phat (dV0/V0 + dV/V),  r = p - phat, phat = p0 V0 / V
# (assembly 2026-12-11: the coefficient of dp0 is |1 - V0/V|, not V0/V, because p0 enters both p and phat;
#  see ch01/ASSEMBLY.md, conflict (a))
# Condensation, method (c): half a quarter-inch division = 1/8 in on h, V, V0 (V in inches).
#   p0 = 29 2/16 printed in sixteenths: method (d), 1/32 in.
# Rarefaction, method (c): half an eighth = 1/16 in on h, V, V0.  p0 = 29 3/4 printed in quarters: (d), 1/8 in.
def bound(ph, V, V0, dh, dV, dp0):
    return dh + abs(1 - F(V0) / V) * dp0 + ph * (dV / V0 + dV / V)
inside_c, out_c = [], []
for AA, A, B, D, E in cond:
    d, ehat, r, eps = res[AA]
    bd = bound(ehat, p(A), 12, F(1, 8), F(1, 8), F(1, 32))
    (inside_c if abs(r) <= bd else out_c).append(AA)
b12 = bound(res[12][1], F(3), 12, F(1, 8), F(1, 8), F(1, 32))
check(out_c == [] and abs(float(b12) - 6.29) < 0.005, "condensation: all 25 residuals inside the bound")
print("condensation: all %d residuals inside the bound; at AA = 12 the bound is %.2f in against r = 1.0625 in"
      % (len(inside_c), float(b12)))
inside_r, out_r = [], []
for A in sorted(rr):
    ehat = C_rar / A
    bd = bound(ehat, A, 1, F(1, 16), F(1, 16), F(1, 8))
    (inside_r if abs(rr[A][0]) <= bd else out_r).append(A)
check(F(1, 16) / 1 == F(1, 16), "rarefaction: dV0/V0 = 1/16 = 6.25 %")
print("rarefaction: dV0/V0 = 1/16 = 6.25 %%; residual outside the bound at A = %s; inside at A = %s"
      % ([str(a) for a in out_r], [str(a) for a in inside_r]))
check([int(a) for a in out_r] == [28, 32] and len(inside_r) == 15, "rarefaction rows outside the bound")

# ---------------------------------------------------------------------------
print("\n== 4. Power 1664, pp. 126-129 ==")
runs = [  # label, AE, AD, BD, p0 at sealing, p0 where read (Exp. 9 values carried by inference)
    ("Exp.10 top, long tube", "50|15", "84|75", "11|26", "27|4", "27|4"),
    ("Exp.10 Barlow, long tube", "50|15", "83|8", "11|78", "28|4", "28|4"),
    ("Exp.11 top, lesser tube", "9|0", "17|8", "13|86", "27|4", "27|4"),
    ("Exp.11 Barlow, mountain air", "9|0", "17|35", "14|31", "27|4", "28|4"),
    ("Exp.11 Barlow, valley air, table 14|02", "9|0", "17|58", "14|02", "28|4", "28|4"),
]
alt = ("Exp.11 Barlow, valley air, text 14|2", "9|0", "17|58", "14|2", "28|4", "28|4")
expect = [-0.45, -2.21, -2.27, -0.87, -1.10]
devs = []
for (lab, AE, AD, BD, ps, pr), ex in zip(runs + [alt], expect + [-2.33]):
    AE, AD, BD, ps, pr = map(bar, (AE, AD, BD, ps, pr))
    pred = AE * ps / (pr - BD)          # AE . p_seal = AD . (p_read - BD)
    dev = (AD - pred) / pred * 100
    devs.append(float(dev))
    check(abs(float(dev) - ex) < 0.005, lab)
    check(AD < pred, "measured below prediction: " + lab)
    imp = AD * BD / (AD - AE)
    print("%-40s predicted AD %.2f, printed %.2f, deviation %+.2f %%; implied barometer %.2f"
          % (lab, float(pred), float(AD), float(dev), float(imp)))
print("table p.129 has 5 runs; deviations %+.2f %% to %+.2f %%; with the text reading 14|2: %+.2f %%"
      % (max(devs[:5]), min(devs[:5]), devs[5]))
check(abs(max(devs[:5]) + 0.45) < 0.005 and abs(min(devs[:5]) + 2.27) < 0.005, "Power range over 5 table runs")
# Gap (REPORT 6.2, p. 127): Power does not say whether Exp. 10 at Barlow used new air.
# Other reading: the hilltop air (sealed at 27|4) carried down and read at 28|4.
pred_alt = bar("50|15") * bar("27|4") / (bar("28|4") - bar("11|78"))
dev_alt = (bar("83|8") - pred_alt) / pred_alt * 100
check(abs(float(dev_alt) - 1.36) < 0.005 and bar("83|8") > pred_alt, "Exp.10 Barlow with hilltop air: +1.36 %")
print("Exp.10 Barlow if the hilltop air was kept (sealed 27|4, read 28|4): predicted AD %.2f, deviation %+.2f %%"
      % (float(pred_alt), float(dev_alt)))

# ---------------------------------------------------------------------------
print("\n== 5. Hooke, Micrographia 1665, pp. 222-226 ==")
h224 = [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 25, 26, F(105, 4), F(53, 2), F(107, 4), 27]
v224 = [F(1), 1 + F(1, 16), 1 + F(1, 7), 1 + F(2, 9), 1 + F(1, 3), 1 + F(1, 2), 1 + F(2, 3), 1 + F(5, 6),
        2 + F(2, 27), 2 + F(4, 9), F(3), 3 + F(7, 9), 5 + F(7, 18), 6 + F(2, 3), 8 + F(1, 2), 9 + F(1, 2),
        10 + F(3, 4), F(13), 15 + F(1, 2)]
s224 = [30, 28, 26, 24, 22, 20, 18, 16, 14, 12, 10, 8, 6, 5, 4, F(15, 4), F(7, 2), F(13, 4), 3]
check(len(h224) == len(v224) == len(s224) == 19, "19 rows p.224")
for h, s in zip(h224, s224):
    check(30 - F(h) == F(s), "col 4 = 30 - col 1")
prod = [F(s) * v for s, v in zip(s224, v224)]
low = [x for h, x in zip(h224, prod) if F(h) <= 22]
high = [x for h, x in zip(h224, prod) if F(h) >= 24]
check(abs(float(min(low)) - 29.04) < 0.005 and abs(float(max(low)) - 30.22) < 0.005, "p.224 products h<=22")
check(abs(float(min(high)) - 32.33) < 0.005 and float(max(high)) == 46.5, "p.224 products h>=24")
print("p.224: p.V for h <= 22 in: %.2f to %.2f; for h = 24 to 27 in (p <= 6 in): %.2f to %.2f"
      % (float(min(low)), float(max(low)), float(min(high)), float(max(high))))
print("        excess of p.V over 30 for p <= 6 in: %.1f %% to %.1f %%"
      % ((float(min(high)) / 30 - 1) * 100, (float(max(high)) / 30 - 1) * 100))

rows226 = [  # V, sign, col3 (corrected where misprinted), col4 printed, col5 printed
    (12, +1, F(29), F(58), F(58)), (13, +1, 24 + F(11, 16), 53 + F(11, 16), 53 + F(7, 13)),
    (14, +1, 20 + F(3, 16), 49 + F(3, 16), 49 + F(5, 7)), (16, +1, F(14), F(43), 43 + F(1, 2)),
    (18, +1, 9 + F(1, 8), 38 + F(1, 8), 38 + F(2, 3)), (20, +1, 5 + F(3, 16), 34 + F(3, 16), 34 + F(4, 5)),
    (24, 0, F(0), F(29), F(29)), (48, -1, 14 + F(5, 8), 14 + F(3, 8), 14 + F(1, 2)),
    (96, -1, 22 + F(1, 8), 6 + F(7, 8), 7 + F(2, 8)), (192, -1, 25 + F(5, 8), 3 + F(3, 8), 3 + F(5, 8)),
    (384, -1, 27 + F(2, 8), 1 + F(6, 8), 1 + F(7, 16)), (576, -1, 27 + F(7, 8), 1 + F(1, 8), 1 + F(5, 24)),
    (768, -1, 28 + F(1, 8), F(7, 8), F(29, 32)), (960, -1, 28 + F(3, 8), F(5, 8), F(29, 40)),
    (1152, -1, 28 + F(7, 16), F(9, 16), F(10, 16)),
]
check(len(rows226) == 15, "15 rows p.226")
ratios = []
mism = []
for V, sg, m, c4, c5 in rows226:
    check(29 + sg * m == c4, f"col4 = 29 +- col3 at V={V}")
    hyp = F(29 * 24, V)
    if hyp != c5:
        mism.append(V)
    ratios.append(c4 / hyp)
check(mism == [384, 1152], "col5 = 29.24/V except rows 384 and 1152")
check(F(29 * 24, 384) == 1 + F(13, 16) and (1 + F(13, 16)) - (1 + F(7, 16)) == F(3, 8), "row 384: 1 13/16 vs 1 7/16")
check(F(29 * 24, 1152) == F(29, 48), "row 1152: 29/48")
check(F(29, 32) == (7 + F(1, 4)) / 8 and F(29, 40) == (5 + F(4, 5)) / 8, "rows 768, 960 readings")
print("p.226: col 5 = 29 x 24 / V in 13 of 15 rows; row 384 printed 1 7/16 against 1 13/16 (3/8 low);"
      " row 1152 printed 10/16 against 29/48 = %.4f" % float(F(29, 48)))
print("        rows 768 and 960 read as (7 1/4)/8 = 29/32 and (5 4/5)/8 = 29/40")
check(abs(float(min(ratios)) - 0.862) < 0.0005 and abs(float(max(ratios)) - 1.003) < 0.0005, "p.226 ratio range")
print("        observed / (29 x 24 / V): %.3f (V = 960) to %.3f (V = 13)" % (float(min(ratios)), float(max(ratios))))
check(F(1152, 24) == 48, "1152/24 = 48")
print("        1152 / 24 =", F(1152, 24))
# p. 225: text 5 2/16 and 34 2/16 against table 5 3/16 and 34 3/16
check(29 + 5 + F(2, 16) == 34 + F(2, 16) and 29 + 5 + F(3, 16) == 34 + F(3, 16), "Hooke p.225 vs p.226")
check(F(29 * 24, 20) == 34 + F(4, 5), "hypothesis at V=20 is 34 4/5")
print("p.225 text: 29 + 5 2/16 = 34 2/16; p.226 table: 29 + 5 3/16 = 34 3/16; hypothesis 29 x 24/20 =", mixed(F(29 * 24, 20)))
# p. 225 siphon: half the volume at 29 in with an atmosphere of 29 in
check(29 + 29 == 2 * 29, "siphon: 29 + 29 = 2 x 29")
print("siphon p.225: air 6 7/8 in, halved under 29 in of mercury: p = 29 + 29 = 58 = 2 x 29")

# ---------------------------------------------------------------------------
print("\n== 6. Hooke's atmosphere, pp. 227-228 ==")
N = 1000
ell = lambda n: F(35 * N, N - n)
printed = {1: 35 + F(35, 999), 2: 35 + F(70, 998), 3: 35 + F(105, 997), 4: 35 + F(140, 996)}
for n, v in printed.items():
    check(ell(n) == v, f"ell_{n}")
    check((N - n) * ell(n) == 35000, f"P_n ell_n = 35000 at n={n}")
print("ell_n = 35 x 1000/(1000 - n): n = 1..4 give 35 35/999, 35 70/998, 35 105/997, 35 140/996 (exact)")
Hsum = sum(F(1, k) for k in range(1, N))  # H_999
Z999 = 35000 * Hsum
print("sum of the 999 finite slices = 35000 x H_999 = %.0f ft (H_999 = %.6f)" % (float(Z999), float(Hsum)))
check(261900 < float(Z999) < 262000, "35000 H_999 about 261,9xx ft")
Zhalf = 35000 * sum(F(1, N - n) for n in range(1, 501))
z_cont = 35000 * log(2)
print("height where Hooke's pressure falls to 500: %.0f ft; continuous model 35000 ln 2 = %.0f ft"
      % (float(Zhalf), z_cont))
check(abs(float(Zhalf) - 24277) < 1 and abs(z_cont - 24260) < 1, "half-pressure heights")
# growth of 35000 H_{N-1} with N (slices of 35000/N ft at the ground): H_{N-1} > ln N, no bound
GAMMA = 0.5772156649
prev = 0.0
for NN in (1000, 10 ** 6):
    HN = sum(1.0 / k for k in range(1, NN))
    check(HN > log(NN) and abs(HN - (log(NN - 1) + GAMMA)) < 1e-3, f"H_(N-1) ~ ln N + gamma, N={NN}")
    check(35000 * HN > prev, "sum grows with N")
    prev = 35000 * HN
    print("  N = %d slices: sum of the N - 1 finite slices = %.0f ft (35000 ln N = %.0f ft)"
          % (NN, 35000 * HN, 35000 * log(NN)))

# ---------------------------------------------------------------------------
print("\n== 7. Mariotte 1679 ==")
P0 = 28
# tests with Hubin, pp. 22-25
check(F(25, 2) * P0 / (P0 - 14) == 25, "test 1: 12 1/2 -> 25 at h = 14")
check(F(55, 2) + F(25, 2) == 40 and 40 - 1 == 14 + 25, "test 1 tube: 27 1/2 + 12 1/2 = 40; 39 = 14 + 25")
check(F(24) * P0 / (P0 - 7) == 32 and 32 + 7 + 1 == 40, "test 2: 24 -> 32 at h = 7; 32 + 7 + 1 = 40")
print("test 1: 12 1/2 x 28/(28 - 14) = 25; test 2: 24 x 28/(28 - 7) = 32 (32 + 7 + 1 = 40)")
# bent tube, pp. 29-33
for m, V in ((14, 8), (28, 6), (56, 4), (84, 3)):
    check(F(P0 + m, P0) == F(12, V), f"bent tube m={m}")
check(4 + 14 == 18, "18 pouces above the tube of communication")
print("bent tube: (28 + m)/28 = 12/V for (m, V) = (14, 8), (28, 6), (56, 4), (84, 3); 4 + 14 = 18")
# Problem I, pp. 34-37
check(F(32) * (P0 - 4) / P0 == 27 + F(3, 7), "Problem I case 1: 27 3/7")
check(F(16) * (P0 - 7) / P0 == 12, "Problem I case 2: 12")
print("Problem I: 32 x 24/28 =", mixed(F(32) * 24 / 28), "; 16 x 21/28 =", F(16) * 21 / 28)
# Problem II, pp. 37-42: (9 + A)/9 = 28/(28 - (15 - A))  ->  A^2 + 22A = 135
import sympy as sp
A = sp.symbols("A")
eq1 = sp.expand((9 + A) * (13 + A) - 9 * 28)
eq2 = sp.expand((9 + A) * (15 - A) - 28 * A)
check(sp.simplify(eq1 - (A**2 + 22 * A - 135)) == 0, "rule gives A^2 + 22A - 135")
check(sp.simplify(eq2 + (A**2 + 22 * A - 135)) == 0, "conversion de raison gives same equation")
roots = sorted(sp.solve(A**2 + 22 * A - 135, A))
check(roots == [-27, 5], "roots -27 and 5")
check(11**2 + 135 == 256 and 16 - 11 == 5 and 15 - 5 == 10, "completing the square")
print("Problem II: A^2 + 22A = 135; 11^2 + 135 = 256 = 16^2; A = 16 - 11 = 5; mercury 15 - 5 = 10; other root -27")
# Problem III, pp. 43-45
check(F(P0) * 10 / 9 == 31 + F(1, 9), "Problem III 31 1/9")
check(31 + F(1, 9) - P0 == 3 + F(1, 9) and 3 + F(1, 9) + 1 == 4 + F(1, 9), "Problem III 3 1/9 and 4 1/9")
print("Problem III: 28 x 10/9 =", mixed(F(28) * 10 / 9), "; excess 3 1/9; immersion 4 1/9")
# diving bell, pp. 45-47: 30 pieds of salt water for the atmosphere; at 30 pieds depth
check(F(30, 30 + 30) == F(1, 2), "diving bell half volume")
print("diving bell: 30/(30 + 30) = 1/2 (pieds of salt water against pieds of depth: no pied-pouce factor used)")
# bottle under the pump, pp. 47-52
check(F(1005) * F(1, 3) == 335, "1005 x 1/3 = 335 lignes")
check(111 + F(2, 3) + F(1, 3) == 112, "111 2/3 + 1/3 = 112")
check(F(112) / (111 + F(2, 3)) == F(336, 335), "112 : 111 2/3 = 336 : 335")
print("bottle: 1005 x 1/3 = 335 lignes = 27 pouces 11 lignes; 112 : 111 2/3 = 336 : 335")

# ---------------------------------------------------------------------------
print("\n== 8. Boyle 1673, gains of weight (480 grains to the ounce ASSUMED) ==")
OZ = GR_PER_OZ
trials = [  # label, start (grains), gain (grains), sealed, metal
    ("FF I tin", 8 * OZ, F(18), False, True),   # "eight Ounces (Troy weight)", read on the image (ep16)
    ("FF II tin", 8 * OZ + 18 - 3, F(9), False, True),
    ("FF IV tin", 8 * OZ, F(23), True, True),
    ("FF V tin", 2 * OZ, F(12), True, True),
    ("FF VI zinc", 1 * OZ, F(-5), False, True),  # a LOSS: "five Grains ... wanting of an Ounce" (p. 48, image; ep16)
    ("FF VII lead", 4 * OZ, F(13), True, True),
    ("FF VIII coral", 2 * GR_PER_DRACHM, F(7, 2), True, False),
    ("PG I tin", 2 * OZ, F(9, 2), True, True),
    ("PG I repeat tin", 2 * OZ, F(23, 2), True, True),
    ("PG II tin", 1 * OZ, F(9, 2), True, True),  # weighed 4 1/2 gr; "about half a grain more" of dust is an estimate (p. 64)
    ("PG III lead", 1 * OZ, F(6), True, True),
]
check(len(trials) == 11 and sum(1 for x in trials if x[2] > 0) == 10 and sum(1 for x in trials if x[2] < 0) == 1,
      "11 weighed trials: 10 gains and 1 loss (FF VI)")
check(8 * OZ + 18 - 3 + 9 == 8 * OZ + 24, "8 oz + 18 - 3 + 9 = 8 oz 24 gr")
g = {}
for lab, m0, dm, sealed, metal in trials:
    g[lab] = (dm / m0, sealed, metal)
    print("  %-26s %5d gr  %6s gr  %+.3f %%  %s" % (lab, m0, mixed(dm), float(dm / m0) * 100, "sealed" if sealed else "open"))
allm = [v[0] for v in g.values() if v[2] and v[0] > 0]   # metal trials with a gain
sealm = [v[0] for v in g.values() if v[2] and v[1]]
check(abs(float(min(allm)) * 100 - 0.233) < 0.0005 and float(max(allm)) * 100 == 1.25, "all metals 0.233 to 1.25")
check(abs(float(min(sealm)) * 100 - 0.469) < 0.0005 and float(max(sealm)) * 100 == 1.25, "sealed metals 0.469 to 1.25")
check(g["FF V tin"][0] == F(1, 80), "FF V = 1/80")
print("all metal trials with a gain: %.3f %% (FF II, open vial) to %.2f %%; sealed metal trials: %.3f %% to %.2f %%"
      % (float(min(allm)) * 100, float(max(allm)) * 100, float(min(sealm)) * 100, float(max(sealm)) * 100))

print("\n== 9. Age checks of the life dates (logic of step6-checks/age_check.py) ==")
def age(b, d):
    y, m, dd = d[0] - b[0], d[1] - b[1], d[2] - b[2]
    if dd < 0:
        m -= 1
        dd += {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}[(d[1] - 2) % 12 + 1]
    if m < 0:
        y -= 1
        m += 12
    return y, m, dd
ab = age((1627, 1, 25), (1691, 12, 30))   # Boyle: "1626/7" read as 1627; Birch: "aged 64"
ah = age((1635, 7, 18), (1703, 3, 3))     # Hooke: 3 March 1702/3; Waller: 67 years 7 months 13 days
check(ab[0] == 64, "Boyle aged 64")
check(ah == (67, 7, 13), "Hooke 67 y 7 m 13 d")
print("Boyle 25 Jan 1627 to 30 Dec 1691: %d y %d m %d d (Birch: aged 64)" % ab)
print("Hooke 18 Jul 1635 to 3 Mar 1703: %d y %d m %d d (Waller: 67 years 7 months 13 days)" % ah)

print("\n%d checks" % N_CHECKS)
print("PASS")
