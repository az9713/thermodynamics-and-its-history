# code/ch03/ep39_numbers.py -- every printed number of episode 3.9 (the Enquiry 1770, Wilcke 1772, Cavendish).
# Run from ROOT:  python -X utf8 code/ch03/ep39_numbers.py      (prints PASS at the end)
# Data are typed inline from: An Enquiry into the General Effects of Heat (London 1770) pp. 42-43 and 48-49 (page images);
# Wilcke, Abhandlungen der Koenigl. Schwedischen Akademie der Wissenschaften auf das Jahr 1772, transl. Kaestner (1776),
# vol. 34, pp. 93-104 (page images; fractions marked with doubt in EVIDENCE.md are kept and named below);
# Cavendish, Scientific Papers vol. 2 (1921) pp. 327-348 and Phil. Trans. 73 (1783) pp. 312-313.
# Modern values are [assumption] and labelled. Derivations are checked in code/ch03/ep39_sympy.py.
import datetime
import math
from fractions import Fraction as F

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


# modern heat of fusion in Fahrenheit degrees per unit mass of water: 333.55 kJ/kg, 4.1855 kJ/(kg K), 9/5 F per K [assumption]
L_MOD = F("333.55") / F("4.1855") * F(9, 5)
check(close(L_MOD, 143.44, 0.01), "modern L_f = 143.4 F-degrees")

# ------------------------------------------------------------------------------------------------
section("A. The Enquiry 1770 (3.200, 3.201)")
rate, half_hours = 7, 23                       # p. 42 "about 7 degrees of heat every half hour"; "23 half hours"
check(half_hours * rate == 161 and F(23, 2) == F("11.5"), "A1: 23 x 7 = 161; 23 half-hours = 11 1/2 hours")
check(161 - 8 == 153, "A2: 161 - 8 = 153 (the Enquiry subtracts nothing)")
lo, hi = F("6.5") * 23, F("7.5") * 23           # method (d) on the rate only
print("ice, method (d) on the rate 7 (6.5 to 7.5) x 23: %.1f to %.1f; printed 'upwards of 140'" % (lo, hi))
check(lo == F("149.5") and hi == F("172.5") and 140 < lo, "A3: 149.5 to 172.5; 140 lies below the range")
check(F(140) / 161 == F(20, 23) and close(F(140) / 161, 0.8696, 0.0001), "A4: 140/161 = 0.870")
check(close(F(161) / L_MOD, 1.1225, 0.001) and close(F(140) / L_MOD, 0.976, 0.001), "A5: 161/143.4 = 1.12; 140/143.4 = 0.976")
# steam: water at 54, boiling in 4 min (rose 158), wholly gone at 20 min: 5 x 158
check(54 + 158 == 212 and 5 * 158 == 790, "A6: 54 + 158 = 212; 5 x 158 = 790")
check(close(F(790) / 810, 0.9753, 0.0001), "A7: 790/810 = 0.975")
smin, smax = F(158) * F(39, 2) / F(9, 2), F(158) * F(41, 2) / F(7, 2)   # method (d): each whole minute +-1/2 on tau_1 = 4 and tau_total = 20
print("steam, method (d) on 4 and 20 minutes: %.1f to %.1f" % (smin, smax))
check(close(smin, 684.67, 0.01) and close(smax, 925.43, 0.01), "A8: 684.7 to 925.4")
check(close(F(790) / 810 - 1, -0.0247, 0.0001), "A9: 790 is 2.5 percent below 810")
# the two readings of "in 20 minutes, 5 times 158" (the print does not say whether the 20 minutes start at the boil)
check(5 * 158 == 790 and 158 * 20 // 4 == 790, "A10: reading (i): 20 minutes of boiling after the 4: 158 x 20/4 = 790")
check(158 * (20 - 4) // 4 == 632 and 790 - 158 == 632, "A10b: reading (ii): 20 minutes from the start, 16 of boiling: 158 x 16/4 = 632 = 790 - 158")
check(close(F(632) / 810, 0.7802, 0.0001) and close(F(790) / 810, 0.9753, 0.0001), "A10c: 632/810 = 0.780; 790/810 = 0.975")
# measurement equation (repair A-B6): tau_tot counted from the start; L_s = (212 - t0)(tau_tot - tau_1)/tau_1; heat from the start = (212 - t0) tau_tot/tau_1
check(158 * (24) // 4 == 948 and 948 - 158 == 790, "A10d: reading (i): tau_2 = 20 from the boil, tau_tot = 24: heat from the start 158 x 24/4 = 948 = 790 + 158")
check(F(158) * (24 - 4) / 4 == 790 and F(158) * 20 / 4 - F(158) * 16 / 4 == 158, "A10e: L_s = 158 x (tau_tot - tau_1)/tau_1: 790 for tau_tot = 24, 632 for tau_tot = 20")

# ------------------------------------------------------------------------------------------------
section("B. Wilcke (3.202 to 3.209, 3.215 to 3.217)")
rule = lambda m, nn, cc: F(m * cc - 72 * nn, m + nn)
check(rule(1, 1, 98) == 13 and rule(3, 1, 40) == 12, "B1: p. 102 (98-72)/2 = 13; (3 x 40 - 72)/4 = 12")
check(F(98, 2) == 49 and F(49) - F(27, 2) == F(71, 2), "B2: p. 95 example: 98 gives 49; 49 - 13 1/2 = 35 1/2")
check(F(68, 2) == 34, "B3: p. 94: equal parts at 68 and 0 give 34")
# p. 94: the same weight of snow at 68: rule with U = 72 gives (68 - 72)/2 = -2 < 0, so ice remains
check(rule(1, 1, 68) == -2, "B4: p. 94: equal snow and water at 68 give -2 by the rule, so the snow is not all melted")
# the 1:1 table (p. 95-96): A, B(found), rule value (A-72)/2, residual
t11 = [(F(98), F(27, 2)), (F(89), F(15, 2)), (F(163, 2), F(11, 2)), (F(84), F(6)), (F(78), F(3)), (F(77), F(2)), (F(75), F(1)), (F(70), F(0))]
res = []
for A, B in t11:
    r_ = rule(1, 1, A)
    if r_ > 0:
        res.append(B - r_)
    print("  1:1 A=%s found=%s rule=%s" % (A, B, r_))
check(len(res) == 7, "B5: 7 rows of table 1:1 have a positive rule value (the row at 70 gives -1; found 0: snow left)")
check(rule(1, 1, 70) == -1, "B5b: at 70 the rule gives -1")
print("1:1 residuals (found - rule):", [str(r_) for r_ in res], " max |res| =", max(abs(r_) for r_ in res))
check(max(abs(r_) for r_ in res) == 1 and res == [F(1, 2), F(-1), F(3, 4), F(0), F(0), F(-1, 2), F(-1, 2)], "B6: residuals 1/2, -1, 3/4, 0, 0, -1/2, -1/2; max 1")
# the six tables: the D column (fall) against 72/(k+1)
tables = {
    1: ([F(71, 2), 37, F(141, 4), 36, 36, F(73, 2), F(73, 2)], F(36) + F(3, 28)),
    2: ([F(73, 3), F(24) + F(7, 12), F(73, 3), 24, 24, F(25) + F(1, 6), 24, F(47, 2), 23, F(47, 2)], F(24) + F(1, 40)),
    3: ([F(35, 2), F(73, 4), F(69, 4), 18, 18, F(75, 4), F(71, 4), 18, 18, F(71, 4)], F(18)),
    4: ([F(15) + F(1, 10), F(14) + F(1, 5), F(14) + F(2, 5), F(15) + F(2, 5), 14, F(13) + F(2, 5), 15, 14, F(14) + F(2, 5), F(13) + F(4, 5), F(14) + F(1, 10), F(14) + F(3, 5), F(27, 2)], F(14) + F(3, 10)),
    5: ([F(13) + F(2, 3), F(12) + F(2, 3), F(12) + F(1, 6), F(12) + F(1, 6), F(11) + F(2, 3), 12, F(11) + F(2, 3), F(11) + F(1, 6)], F(12) + F(1, 8)),
    6: ([F(13) + F(1, 14), F(11) + F(3, 14), 11, F(10) + F(2, 7), F(10) + F(2, 7), F(9) + F(4, 7), F(10) + F(2, 7), F(10) + F(5, 14), F(10) + F(1, 14)], F(10) + F(3, 8)),
}
nrows = {k_: len(v[0]) for k_, v in tables.items()}
check(nrows == {1: 7, 2: 10, 3: 10, 4: 13, 5: 8, 6: 9} and sum(nrows.values()) == 57, "B7: 7, 10, 10, 13, 8, 9 rows; 57 in all")
maxdev = {}
agree = []
for k_, (vals, pm) in tables.items():
    mean_v = sum(vals) / len(vals)
    maxdev[k_] = max(abs(v - F(72, k_ + 1)) for v in vals)
    print("  %d:1  rows %2d  72/(k+1) = %.4f  printed mean %.4f  mean of D %.4f  max |D - 72/(k+1)| = %.4f" % (k_, len(vals), 72 / (k_ + 1), float(pm), float(mean_v), float(maxdev[k_])))
    if abs(float(mean_v - pm)) < 0.0005:
        agree.append(k_)
check(agree == [1, 4], "B8: printed Mittel equals the mean of the D column only for 1:1 and 4:1 (to 0.0005)")
devs = [(abs(v - F(72, k_ + 1)), k_, v) for k_, (vals_, pm_) in tables.items() for v in vals_]
over2 = [(float(d), k_, float(v)) for d, k_, v in devs if d > 2]
over1 = [d for d, _, _ in devs if d > 1]
print("rows with |D - 72/(k+1)| > 2:", over2, "; rows with > 1:", len(over1), "of", len(devs))
check(len(devs) == 57 and len(over2) == 1 and over2[0][1] == 6 and close(over2[0][0], 2.7857, 0.0001), "B9: of 57 rows one deviates from 72/(k+1) by more than 2: 6:1, D = 13 1/14, 2.79")
check(len(over1) == 3 and sorted(k_ for d, k_, v in devs if d > 1) == [2, 5, 6], "B9b: three rows deviate by more than 1 (2:1, 5:1, 6:1)")
print("largest |D - 72/(k+1)| over the 57 rows: %.4f" % float(max(maxdev.values())))
# the units column, p. 100: unit = (printed mean) x (k+1)
Bk = {k_: tables[k_][1] for k_ in tables}
Dk = {k_: Bk[k_] * (k_ + 1) for k_ in Bk}
check([Dk[i] for i in range(1, 7)] == [F(1011, 14), F(2883, 40), 72, F(143, 2), F(291, 4), F(581, 8)], "B10: units 72 3/14, 72 3/40, 72, 71 1/2, 72 3/4, 72 5/8")
mean_u = sum(Dk.values()) / 6
sd_u = math.sqrt(sum((float(v) - float(mean_u)) ** 2 for v in Dk.values()) / 5)
se_u = sd_u / math.sqrt(6)
print("units: mean %.3f  sample sd %.3f  standard error %.3f  min %.3f  max %.3f" % (float(mean_u), sd_u, se_u, float(min(Dk.values())), float(max(Dk.values()))))
check(close(mean_u, 72.194, 0.001) and close(sd_u, 0.4543, 0.001) and close(se_u, 0.1855, 0.001), "B11: mean 72.194; sd 0.454; standard error 0.185")
check(min(Dk.values()) == F(143, 2) and max(Dk.values()) == F(291, 4), "B12: smallest 71 1/2 (4:1), largest 72 3/4 (5:1)")
check(F(5, 4) == max(Dk.values()) - min(Dk.values()), "B13: range 1 1/4")
# units from the means of the typed columns (repair A-N2): unit = (k+1) x mean of the D column
Dk_typed = {k_: (k_ + 1) * sum(tables[k_][0]) / len(tables[k_][0]) for k_ in tables}
print("units from the typed columns:", {k_: round(float(v), 3) for k_, v in Dk_typed.items()})
mean_t = sum(Dk_typed.values()) / 6
sd_t = math.sqrt(sum((float(v) - float(mean_t)) ** 2 for v in Dk_typed.values()) / 5)
se_t = sd_t / math.sqrt(6)
print("typed units: mean %.3f sd %.3f se %.3f; (mean - 72)/se = %.2f" % (float(mean_t), sd_t, se_t, (float(mean_t) - 72) / se_t))
check([round(float(Dk_typed[i]), 3) for i in range(1, 7)] == [72.214, 72.125, 71.7, 71.5, 72.875, 74.778], "B10b: units from the typed columns 72.214, 72.125, 71.7, 71.5, 72.875, 74.778")
check(close(mean_t, 72.532, 0.001) and close(sd_t, 1.199, 0.001) and close(se_t, 0.489, 0.001) and round((float(mean_t) - 72) / se_t, 2) == 1.09, "B10c: typed units: mean 72.532, sd 1.199, se 0.489; 72 lies 1.09 se below")
check(close(F(7) * sum(tables[6][0]) / 9, 74.778, 0.001), "B10d: 7 x 10.683 = 74.78 (6:1 table)")
check(mean_u > F(72) + F(1, 6), "B14: mean 72.194 exceeds the printed '72 1/6 +' = 72.167")
check(close(F(72) + F(1, 6), 72.1667, 0.0001), "B14b: 72 1/6 = 72.167")
# error carried to the unit (method (a)): dU = (k+1) dx for snow = 1
print("p. 94 'selten bis 2 Grade': error in the unit for one reading, 2 x (k+1), k = 1..6:", [2 * (k_ + 1) for k_ in range(1, 7)])
check([2 * (k_ + 1) for k_ in range(1, 7)] == [4, 6, 8, 10, 12, 14], "B15: 4, 6, 8, 10, 12, 14")
# p. 100: the unit 72, 73, 74 and Fahrenheit
check([F(u) * F(9, 5) for u in (72, 73, 74)] == [F("129.6"), F("131.4"), F("133.2")], "B16: 72, 73, 74 Swedish = 129.6, 131.4, 133.2 F-degrees (9/5)")
# p. 98 (8:1 to 14:1)
p98 = {8: (78, 61, F(208, 3), F(25, 3)), 9: (61, 47, F(549, 10), F(79, 10)), 10: (47, 36, F(470, 11), F(74, 11)), 11: (36, F(53, 2), 33, F(13, 2)),
       12: (F(53, 2), F(37, 2), F(24) + F(6, 13), F(5) + F(25, 26)), 13: (F(37, 2), 12, F(17) + F(1, 7), F(5) + F(1, 7)), 14: (12, F(20, 3), F(56, 5), F(68, 15))}
bad = [k_ for k_, (A, B, Cp, Dp) in p98.items() if F(A) * k_ / (k_ + 1) != Cp]
check(bad == [13], "B17: printed C = A k/(k+1) in every row except 13:1")
check(all(Cp - B == Dp for (A, B, Cp, Dp) in p98.values()), "B18: D = C - B in every row as printed")
check(F(37, 2) * 13 / 14 == F(481, 28) and F(481, 28) == F(17) + F(5, 28), "B19: 18 1/2 x 13/14 = 17 5/28")
check(F(17) + F(1, 7) == F(120, 7) and F(481, 28) - F(120, 7) == F(1, 28), "B20: printed 17 1/7 differs by 1/28")
print("p. 98, 13:1: computed %.4f printed %.4f (difference %.4f)" % (481 / 28, 120 / 7, 1 / 28))
check(F(56, 5) - F(20, 3) == F(68, 15) and F(68, 15) == F(4) + F(8, 15), "B21: 11 1/5 - 6 2/3 = 4 8/15")
check(F(32 * 78 - 4 * 72, 36) == F(184, 3), "B22: (32 x 78 - 4 x 72)/36 = 61 1/3")
check(F(78 * 8, 9) == F(208, 3), "B22b: 78 x 8/9 = 69 1/3")
# p. 102 rows
rows102 = [(3, 2, 67, F(57, 5)), (3, 2, 86, F(114, 5)), (4, 3, F(359, 4), F(143, 7)), (7, 4, 72, F(216, 11)), (F(83, 2), 32, 88, F(2696, 147))]
check([rule(m_, n_, c_) for m_, n_, c_, _ in rows102] == [p_ for _, _, _, p_ in rows102], "B23: the rule reproduces the five rows of p. 102 exactly as fractions")
check(close(F(2696, 147), 18.340, 0.001) and F(18) + F(1, 3) != F(2696, 147) and close(F(55, 3), 18.333, 0.001), "B24: 41 1/2 : 32 at 88: 18.340 against the printed 18 1/3 = 18.333")
print("p. 102: 57/5 =", float(F(57, 5)), " 114/5 =", float(F(114, 5)), " 143/7 =", float(F(143, 7)), " 216/11 =", float(F(216, 11)), " 2696/147 =", float(F(2696, 147)))
check(float(F(143, 7)) > 20.4 and F(143, 7) == F(20) + F(3, 7), "B25: 143/7 = 20 3/7 = 20.43")
# series and the boiling bound
check([F(72, m_) for m_ in range(1, 10)] == [72, 36, 24, 18, F(72, 5), 12, F(72, 7), 9, 8] and F(100, 72) == 1 + F(7, 18), "B26: 72/m; 100/72 = 1 7/18")
check(close(F(25, 18), 1.3889, 0.0001), "B26b: 1 7/18 = 1.389")
# Kastner
check(F(72) * F(9, 5) == F("129.6") and F("129.6") + 32 == F("161.6") and F(72) * F(3, 2) == 108 and 150 - 108 == 42, "B27: 129.6; 161.6; 108; 150 - 108 = 42")
print("Wilcke / Black: 129.6/143 = %.4f; 129.6/139.5 = %.4f; 129.6/modern 143.44 = %.4f; Cavendish 130/140 = %.4f" % (129.6 / 143, 129.6 / 139.5, 129.6 / float(L_MOD), 130 / 140))
check(close(F("129.6") / 143, 0.9063, 0.0001) and close(F("129.6") / F("139.5"), 0.9290, 0.0001) and close(F("129.6") / L_MOD, 0.9035, 0.0005) and close(F(130) / 140, 0.9286, 0.0001), "B28: 0.906, 0.929, 0.904, 0.929")
check(close(F(130) - F("129.6"), 0.4, 1e-9) and close(F("129.6") / 130, 0.99692, 0.00001), "B29: 130 - 129.6 = 0.4; 129.6/130 = 0.997")

# ------------------------------------------------------------------------------------------------
section("C. Cavendish (3.210 to 3.214)")
mix = lambda mh, th, mc, tc: (mh * th + mc * tc) / (mh + mc)
check(F("383.8") - F("249.8") == 134, "C1: hot water 134 oz")
check(close(mix(F(134), F("194.6"), F("249.8") + F("4.5"), F(49)), 99.25, 0.005), "C2: Exp. 1: 99.25")
check(close(mix(F(134), F("194.6"), F("249.8"), F(49)), 99.84, 0.01), "C3: Exp. 1 without the pan 99.84")
pan_eff = mix(F(134), F("194.6"), F("249.8"), F(49)) - mix(F(134), F("194.6"), F("249.8") + F("4.5"), F(49))
print("pan effect on Exp. 1: %.4f degree" % float(pan_eff))
check(close(pan_eff, 0.6, 0.03) and 3 < F(2) / pan_eff < 3.8, "C3b: the pan moves Exp. 1 by 0.6 degree; Wilcke's 'selten bis 2 Grade' is about 3 times that (3.4)")
check(close(mix(F("387.2") - F("196.7"), F("190.8"), F("196.7") + F("4.5"), F("48.3")), 117.60, 0.005), "C4: Exp. 2 117.60")
check(close(mix(F("392.9") - F("131.5"), F("201.8"), F("131.5") + F("4.5"), F("47.9")), 149.13, 0.005), "C5: Exp. 3 149.13")
mh4 = F("394.5") - 195
check(close(mix(mh4 + F("4.5"), F("198.5"), F(195), F("45.5")), 123.73, 0.005), "C6: Exp. 4: pan on the hot side 123.73")
check(close(mix(mh4, F("198.5"), F(195) + F("4.5"), F("45.5")), 122.0, 0.005), "C7: Exp. 4: pan on the cold side 122.0")
# Exp. 1 allowance: 38.35 oz tin = 4.5 oz water (p. 329-330)
check(close(F("31.25") + F("2.3") + F("9.6") / 2, 38.35, 0.005) and close(F("33.55") + F("9.6") / 2, 38.35, 0.005), "C7b: 31.25 + 2.3 + 9.6/2 = 38.35")
obs = [F("99.2"), F("117.2"), F("149.2"), F("123.5")]       # observed (corrected) mixture, MS pp. 329-331
prt = [F("99.2"), F("117.6"), F("149.1"), F("123.7")]       # Cavendish's computed value, same pages
dif = [o - c_ for o, c_ in zip(obs, prt)]
check(dif == [0, F("-0.4"), F("0.1"), F("-0.2")] and max(abs(v) for v in dif) / F("0.05") == 8, "C7c: observed - computed: 0, -0.4, +0.1, -0.2; the largest is 8 times 0.05 (last printed digit, method (d))")
check(close(F("33.55") / F("38.35") , 0.8749, 0.0001) and close(F("38.35") / F("4.5"), 8.522, 0.001), "C7d: 38.35 oz of tin = 4.5 oz of water: 8.52 oz of tin per oz of water-equivalent")
print("Exps. 1 to 4 against the printed 99.2, 117.6, 149.1, 123.7: differences %.2f %.2f %.2f %.2f" % (99.25 - 99.2, 117.60 - 117.6, 149.13 - 149.1, 123.73 - 123.7))


def troy(oz, dwt, gr):
    return F(oz) + F(dwt, 20) + F(gr, 480)


r1 = troy(171, 12, 0) / troy(5, 15, 21)
r2 = F("120.212") / F("3.871")
r3 = F("125.18") / F("4.115")
check(close(r1, 29.618, 0.001) and close(r2, 31.05, 0.005) and close(r3, 30.42, 0.005), "C8: 29.618 (printed 29.61), 31.05, 30.42")
mean3 = (F("29.61") + F("31.05") + F("30.42")) / 3
print("capacities: %.3f %.3f %.3f  mean %.3f  printed 30.1  heating 171.6/5.7 = %.3f" % (float(r1), float(r2), float(r3), float(mean3), 171.6 / 5.7))
check(close(mean3, 30.36, 0.005) and mean3 != F("30.1") and close(F("171.6") / F("5.7"), 30.1053, 0.0001), "C9: mean 30.36; printed 30.1; heating 30.11")
sp3 = [F("29.61"), F("31.05"), F("30.42")]
check(close(max(sp3) - min(sp3), 1.44, 1e-9) and close((max(sp3) - min(sp3)) / mean3, 0.0474, 0.0005), "C9b: range of the three 1.44 = 4.7 percent of the mean")
check(close(1 / F("30.1"), 0.033223, 0.000001), "C10: 1/30.1 = 0.03322")
C_HG, CW = F("0.1395"), F("4.1855")      # [assumption] mercury 0.1395 kJ/(kg K), water 4.1855
check(close(C_HG / CW, 0.033330, 0.00001) and close((1 / F("30.1")) / (C_HG / CW), 0.9967, 0.0005), "C11: modern 0.03333; 1/30.1 is 0.997 of it")
sp_ = [F("23.43"), F("21.65"), F("22.82"), F("22.77")]
check(close(sum(sp_) / 4, 22.6675, 0.0001) and close(F("30.1") / F("22.7"), 1.326, 0.0005), "C12: mean of four 22.667 (printed 22.7); 30.1/22.7 = 1.326")
check(close((max(sp_) - min(sp_)) / (sum(sp_) / 4), 0.0785, 0.0005), "C12b: range 21.65 to 23.43 = 7.9 percent of the mean")
check(close(F(170) / L_MOD, 1.185, 0.001) and close(F(150) / L_MOD, 1.0458, 0.001) and 170 - 150 == 20, "C13: 170 and 150 against 143.4: 1.19 and 1.05; differ by 20")
check(close(F(170) / 150, 1.1333, 0.0001), "C13b: 170/150 = 1.13")
check(datetime.date(1783, 5, 1).strftime("%A") == "Thursday", "C14: 1 May 1783 was a Thursday")

# ------------------------------------------------------------------------------------------------
section("D. The ten values of the heat that melts ice (Part 1 table) (3.218)")
# value (F-degrees per unit mass of water), document, reading used
vals = [("Cavendish 1783, 'Mr. WILKE'", F(130)), ("Robison preface p. xxxvi 'somewhat more than 140'", F(140)), ("Robison preface pp. xxxvii-xxxviii", F(145)),
        ("Lectures p. 122 '139 or 140'", F("139.5")), ("Lectures pp. 124-125", F(143)), ("Lectures p. 125", F(144)), ("Enquiry p. 42 'upwards of 140'", F(140)),
        ("Cavendish MS p. 348 'about 170'", F(170)), ("Cavendish 1783 p. 312 'somewhat more than 150'", F(150)), ("Wilcke 1776 p. 101 (Kaestner) 72 Swedish", F("129.6"))]
check(len(vals) == 10, "D1: ten rows")
docs = {"Cavendish 1783", "Robison preface", "Lectures", "Enquiry", "Cavendish MS", "Wilcke 1776"}
check(len(docs) == 6, "D2: six documents hold the ten rows (Cavendish 1783 two rows, Robison preface two, Lectures three)")
lo_v, hi_v = min(v for _, v in vals), max(v for _, v in vals)
check(lo_v == F("129.6") and hi_v == 170 and close(hi_v / lo_v, 1.3117, 0.0001), "D3: 129.6 to 170; ratio 1.31")
for name, v in vals:
    print("  %-52s %7.1f   / 143.44 = %.3f" % (name, float(v), float(v / L_MOD)))
inrange = [v for _, v in vals if close(v / L_MOD, 1, 0.05)]
check(len(inrange) == 7 and sorted(float(v) for v in inrange) == [139.5, 140, 140, 143, 144, 145, 150], "D4: seven of the ten values lie within 5 percent of 143.44: 139.5, 140, 140, 143, 144, 145, 150")
check(sorted(float(v) for _, v in vals) == [129.6, 130, 139.5, 140, 140, 143, 144, 145, 150, 170], "D5: sorted values")
check(1803 - 1770 == 33, "D6: 1770 to 1803: 33 years")
check(close(F(143) / F("139.5"), 1.0251, 0.0001), "D7: 143/139.5 = 1.025")
check(close(F(2) / F("0.1855"), 10.78, 0.05) and close(F(2) / F("0.4543"), 4.40, 0.02), "D8: the span 72 to 74 is 10.8 standard errors and 4.4 standard deviations of the six units")
print("\nPASS (%d checks)" % N)
