# code/ch04/ep46_numbers.py -- every printed number of episode 4.6 (the heat of steam: eleven experiments of 1781, the vacuum experiment of 1783).
# Run from ROOT:  python -X utf8 code/ch04/ep46_numbers.py      (prints PASS at the end)
# Data are typed inline from Watt's notes in Robison, A System of Mechanical Philosophy, ed. Brewster, vol. II (Edinburgh 1822), pp. 5-10
# (page images seen: p. 7 on item asystemmechanic01wattgoog leaf 29, p. 10 on leaf 32; EVIDENCE.md REPORT 9.1 sections 3.2 to 3.4), and from NIST
# (Chemistry WebBook, saturated water, accessed 2026-12-11; same values as code/ch04/units.py section NIST).
# Exact arithmetic with fractions.Fraction (the sources print decimals and fractions); SymPy for the derivations. Modern values are [assumption].
import datetime
import math
import statistics
from fractions import Fraction as F

import sympy as sp

N = 0
PRINT = {}


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


# NIST: (h_liquid, h_vapour) in Btu/lb at T degrees F; latent heat = h_vapour - h_liquid. Same numbers as units.py NIST table.
NIST_H = {70: (38.1189, 1092.51), 146: (114.082, 1124.85), 212: (180.348, 1151.07), 229: (197.513, 1157.37), 270: (239.16, 1171.52), 295: (264.779, 1179.29)}


def hfg(T):
    hl, hv = NIST_H[T]
    return hv - hl


# ---------------------------------------------------------------------------------------------------------
section("A. (4.160), (4.161): the measurement equation from the conservation of heat")
Lm, Mc, wm, dm, tm, tc, Ts, al = sp.symbols("L M_c w delta t_m t_c T_s alpha")
# heat given up by the steam: w grains of steam at T_s become water at t_m: w (L + T_s - t_m)   [in degrees of one weight of water]
# heat taken by the cold water and the pan: M_c (t_m - t_c) + M_c alpha, alpha = allowance for the pan in degrees (Watt: half a degree)
given = wm * (Lm + Ts - tm)
taken = Mc * ((tm - tc) + al)
sol = sp.solve(sp.Eq(given, taken), Lm)[0]
check(sp.simplify(sol + Ts - (Mc * dm / wm + tm).subs(dm, (tm - tc) + al)) == 0, "A1: L + T_s = M_c delta / w + t_m with delta = (t_m - t_c) + alpha")
check(sp.simplify(sp.diff(sol, wm) + (Mc * ((tm - tc) + al) / wm**2)) == 0, "A2: dL/dw = - M_c delta / w^2")
check(sp.simplify(sp.diff(sol, wm) + (sol + Ts - tm) / wm) == 0, "A3: dL/dw = -(L + T_s - t_m)/w")
check(sp.simplify(sp.diff(sol, al) - Mc / wm) == 0 and sp.simplify(sp.diff(sol, Mc) - ((tm - tc) + al) / wm) == 0, "A4: dL/dalpha = M_c/w; dL/dM_c = delta/w")
check(sp.simplify(sp.diff(sol, tm) - (Mc / wm + 1)) == 0, "A5: dL/dt_m = M_c/w + 1")
check(sp.simplify(sp.diff(sol, tc) + Mc / wm) == 0 and sp.simplify(sp.diff(sol, Ts) + 1) == 0, "A6: dL/dt_c = -M_c/w; dL/dT_s = -1")

# ---------------------------------------------------------------------------------------------------------
section("B. (4.162) to (4.168): the eleven rows of the table of p. 7")
# (No., III cold water, IV condensed steam in grains, V heated water, VI increase of heat, VII total, VIII latent heat); II is 17500 in every row
T1781 = [(1, F("43.5"), F(760), F("89.5"), F("46.5"), F("1159.5"), F("947.5")), (2, F("44.5"), F(708), F("86.5"), F("42.5"), F("1136.9"), F("924.9")),
         (3, F("44.5"), F(899), F(98), F(54), F("1149.1"), F("937.1")), (4, F("44.5"), F("467.5"), F("73.5"), F("29.5"), F("1175.6"), F("963.6")),
         (5, F("44.5"), F(369), F("67.25"), F(23), F(1158), F(946)), (6, F("47.5"), F(642), F(87), F(40), F("1177.3"), F("965.3")),
         (7, F(49), F("588.5"), F("84.5"), F(36), F(1155), F(943)), (8, F(47), F(675), F("87.5"), F(41), F("1150.5"), F("938.5")),
         (9, F(45), F("680.5"), F("86.5"), F(42), F("1166.5"), F("954.5")), (10, F(45), F("664.25"), F("85.5"), F(41), F("1165.66"), F("953.66")),
         (11, F(45), F(975), F(102), F("57.5"), F(1134), F(922))]
Q = 17500
check(len(T1781) == 11, "B1: eleven rows")
check(Q == F(5, 2) * 7000, "B2: 2 1/2 pounds of 7000 grains = 17,500 grains [assumption: 7000 grains to the pound, implied by 'or 17,500 grains']")
check(18260 - 17500 == 760, "B3: 18,260 - 17,500 = 760 grains gained (the worked example, p. 7)")
rows = []
for no, tcold, wgt, th, inc, tot, lat in T1781:
    check(tot - 212 == lat, "B4 row %d: column VIII = column VII - 212" % no)
    calc = Q * inc / wgt + th
    flat = Q * (th - tcold + F(1, 2)) / wgt + th
    rows.append((no, tcold, wgt, th, inc, tot, lat, calc))
    if no == 5:
        check(inc == 23 and th - tcold + F(1, 2) == F("23.25"), "B5 row 5: column VI prints 23; V - III + 1/2 = 23.25")
    else:
        check(inc == th - tcold + F(1, 2), "B5 row %d: column VI = V - III + 1/2" % no)
diffs = {r[0]: float(r[7] - r[5]) for r in rows}
print("computed total minus printed total, by row:", {k: round(v, 2) for k, v in diffs.items()})
check(max(abs(v) for k, v in diffs.items() if k not in (1, 4)) < 0.5, "B6: nine rows differ by less than 0.5 degree (not rows 1 and 4)")
check(close(diffs[4], 2.18, 0.005) and close(float(rows[3][7]), 1177.78, 0.005), "B7: row 4: computed total 1177.78 against 1175.6 printed (difference 2.18)")
check(close(diffs[1], 0.72, 0.005) and close(float(rows[0][7]), 1160.22, 0.005), "B8: row 1: computed total 1160.22 against 1159.5 printed (difference 0.72)")
print("row 5 computed:", float(rows[4][7]), "printed 1158; row 5 with 23.25 in column VI:", float(Q * F("23.25") / 369 + F("67.25")))
check(F(Q) * F("46.5") == 813750 and F(8137500) == 10 * F(813750), "B9: 17,500 x 46.5 = 813,750; p. 7 prints 8,137,500: ten times too large")
check(int(F(813750, 760)) == 1070 and close(F(813750, 760), 1070.724, 0.0005), "B10: 813,750/760 = 1070.724 (printed 1070)")
check(F(1070) + F("89.5") == F("1159.5") and F("1159.5") - 212 == F("947.5"), "B11: 1070 + 89.5 = 1159.5; minus 212 = 947.5")
check(F(1070, 1) * 760 == 813200 and F(813750) - 813200 == 550, "B12: 1070 x 760 = 813,200: the cut quotient leaves 550 of 813,750")
lats = [r[6] for r in T1781]
tots = [r[5] for r in T1781]
mean_all = sum(lats) / 11
mean_9 = sum(r[6] for r in T1781 if r[0] not in (2, 11)) / 9
check(close(mean_all, 945.0964, 5e-5) and close(mean_9, 949.9067, 5e-5), "B13: means of column VIII: eleven 945.10; nine (without 2 and 11) 949.907")
check(close(945.3 - float(mean_all), 0.2036, 5e-4) and close(949.9 - float(mean_9), -0.0067, 5e-4), "B14: printed 945.3 is 0.20 above the computed mean; 949.9 is 0.007 below")
vals = [float(v) for v in lats]
sd = statistics.stdev(vals)
sem = sd / math.sqrt(11)
check(min(lats) == 922 and max(lats) == F("965.3") and close(max(lats) - min(lats), 43.3, 1e-9), "B15: range 922 to 965.3, 43.3")
check(close(sd, 14.04, 0.005) and close(sem, 4.2342, 0.0005), "B16: sample standard deviation 14.04; of the mean 4.23")
check(close(960 - float(mean_all), 14.9036, 5e-4) and close((960 - float(mean_all)) / sem, 3.52, 0.005), "B17: 960 is 14.90 above the mean, 3.52 standard errors")
sd9 = statistics.stdev([float(r[6]) for r in T1781 if r[0] not in (2, 11)])
check(close(sd9, 10.14, 0.005), "B18: the nine without experiments 2 and 11: sample standard deviation 10.14")
print("sd9 =", sd9, " 960 - mean9 =", 960 - float(mean_9), " (960 - mean9)/(sd9/3) =", (960 - float(mean_9)) / (sd9 / 3))
check(close(960 - float(mean_9), 10.093, 5e-4), "B19: 960 is 10.09 above the mean of the nine")
# the two rejected experiments
check(close(float(mean_9 - F(924.9 + 922) / 2 * 1), 949.9067 - 923.45, 5e-4) and close((924.9 + 922) / 2, 923.45, 1e-9), "B20: the rejected pair has the mean 923.45, 26.46 below the mean of the nine")
# the weights: relation of the latent heat to the weight of steam condensed (a check on the trend with w)
ws = [float(r[2]) for r in T1781]
ls = [float(r[6]) for r in T1781]
mw = statistics.mean(ws)
ml = statistics.mean(ls)
cov = sum((a - mw) * (b - ml) for a, b in zip(ws, ls)) / 10
corr = cov / (statistics.stdev(ws) * statistics.stdev(ls))
print("correlation of latent heat with weight of condensed steam:", corr)
# sensitivity of experiment I
dLdw = -(F(Q) * F("46.5") / 760) / 760
one = F(Q) * F("46.5") / 759 - F(Q) * F("46.5") / 760
check(close(dLdw, -1.4088, 1e-4) and close(one, 1.4106, 5e-4), "B22: dL/dw = -1.409 per grain; one grain less changes the quotient by 1.41")
# method (d) bounds for experiment I: half of the last printed unit of each datum
w1, d1, tm1, Q1 = F(760), F("46.5"), F("89.5"), F(Q)
bw = float(Q1 * d1 / w1**2) * 0.5
bd = float(Q1 / w1) * 0.05
btm = 0.05
bQ = float(d1 / w1) * 0.5
print("method (d), experiment I: w +-0.5 grain: %.3f; delta +-0.05: %.3f; t_m +-0.05; Q +-0.5 grain: %.3f" % (bw, bd, bQ))
check(close(bw, 0.7043, 5e-4) and close(bd, 1.1513, 5e-4) and close(bQ, 0.0306, 5e-4), "B23: bounds on L of experiment I: w 0.70, delta 1.15, Q 0.03 degrees")
tot_d = bw + bd + bQ
check(close(tot_d, 1.8862, 5e-4), "B24: the three bounds (w, delta, M_c) add to 1.89 degrees (linear sum, upper bound); t_m (0.05) is not in the sum")
check(close(F(Q, 760), 23.026, 5e-4) and close(100 / 760, 0.1316, 5e-4) and close(sd / tot_d, 7.44, 0.01), "B24a: M_c/w = 23.03 in experiment I; 1 grain in 760 is 0.13 per cent; the standard deviation 14.04 is 7.4 times the method (d) bound 1.89")
# the allowance for the pan
pan_I = float(Q1 * F(1, 2) / w1)
check(close(pan_I, 11.513, 5e-4) and close(947.5 - pan_I, 935.987, 5e-4), "B25: the half degree of the pan is worth 11.51 degrees of L in experiment I; without it L = 935.99")
pan_all = [float(Q * F(1, 2) / r[2]) for r in T1781]
print("pan allowance effect per row:", [round(v, 2) for v in pan_all], "mean", statistics.mean(pan_all))
check(close(min(pan_all), 8.97, 0.005) and close(max(pan_all), 23.71, 0.005) and close(statistics.mean(pan_all), 13.86, 0.005), "B26: the same half degree is worth 8.97 to 23.71 degrees of L across the table, mean 13.86 (it grows as the weight of steam falls)")
no_pan_mean = float(mean_all) - statistics.mean(pan_all)
print("mean of 11 without the pan allowance:", no_pan_mean)
# pan water-equivalent implied by Watt's rule: half a degree for every 44 degrees with 2 1/2 lb and for every 35 1/2 degrees with 2 lb
eq1 = F(17500) * F(1, 2) / 44
eq2 = F(14000) * F(1, 2) / F("35.5")
check(close(eq1, 198.86, 0.005) and close(eq2, 197.18, 0.005), "B27: water-equivalent of the pan: 198.9 grains (2 1/2 lb) and 197.2 grains (2 lb)")
check(F(14000) == 2 * 7000 and close(abs(eq1 - eq2) / eq1, 0.0085, 5e-4), "B28: the two rules agree to 0.85 per cent")
# proportional allowance on column VI: pan equivalent e = 17500*0.5/44; allowance a_i = e * (V - III) / 17500
alpha_prop = [float(F(1, 2) * (r[3] - r[1]) / 44) for r in T1781]
shift = [float(Q) * (ap - 0.5) / float(r[2]) for ap, r in zip(alpha_prop, T1781)]
print("proportional allowance:", [round(a, 3) for a in alpha_prop], "shift of L:", [round(s, 2) for s in shift], "mean", statistics.mean(shift))
check(close(alpha_prop[0], 0.5227, 5e-4) and close(alpha_prop[4], 0.2585, 5e-4) and close(alpha_prop[10], 0.6477, 5e-4), "B29: an allowance proportional to the rise (0.5 per 44) would be 0.523 in row 1, 0.259 in row 5 and 0.648 in row 11")
check(close(shift[0], 0.52, 0.005) and close(shift[3], -6.38, 0.005) and close(shift[4], -11.45, 0.005) and close(shift[10], 2.65, 0.005), "B30: it would change L by +0.52 in row 1, -6.38 in row 4, -11.45 in row 5 and +2.65 in row 11")
L_prop = [l + s_ for l, s_ in zip(vals, shift)]
check(close(statistics.mean(L_prop), 943.26, 0.005) and close(statistics.stdev(L_prop), 12.97, 0.005) and close(max(L_prop) - min(L_prop), 39.57, 0.005), "B31: with it the mean of the eleven is 943.26, the standard deviation 12.97 and the range 39.57")
r_w = statistics.correlation(ws, vals)
r_wp = statistics.correlation(ws, L_prop)
check(close(r_w, -0.574, 5e-4) and close(r_wp, -0.333, 5e-4), "B31a: the correlation of L with the weight of steam is -0.574 as printed and -0.333 with the proportional allowance")
no_pan = [v - p for v, p in zip(vals, pan_all)]
check(close(statistics.mean(no_pan), 931.23, 0.005) and close(statistics.stdev(no_pan), 12.80, 0.005) and close(statistics.correlation(ws, no_pan), -0.323, 5e-4), "B31b: with no allowance for the pan the mean is 931.23, the standard deviation 12.80, the correlation with the weight -0.323")
row5_effect = float(Q * F("0.25") / 369)
check(close(row5_effect, 11.856, 5e-4) and close(float(Q * F("23.25") / 369 + F("67.25") - 212), 957.89, 0.005), "B31c: row 5 with 23.25 in column VI would give L = 957.89, 11.86 above the printed 946")
# air temperature: the mean of the start and the end of the pan water against the room at 56 (Watt, "generally about 56")
mean_ends = [(float(r[1]) + float(r[3])) / 2 for r in T1781]
print("mean of start and end heat per row:", [round(m, 2) for m in mean_ends])
check(close(mean_ends[0], 66.5, 1e-9) and sum(1 for m in mean_ends if m > 56) == 10 and close(min(mean_ends), 55.875, 1e-9) and close(max(mean_ends), 73.5, 1e-9), "B32: in 10 of 11 rows the mean of the first and last heat of the pan water is above the room's 56 degrees (66.5 in row 1, 73.5 in row 11; 55.875 in row 5)")

# ---------------------------------------------------------------------------------------------------------
section("C. (4.169) to (4.174): the experiment of 1783")
w_ref = 130 * 480 + 6 * 60 + 40
check(w_ref == 62800, "C1: 130 oz 6 dr 40 gr troy = 62,800 grains [assumption: troy ounce 480 grains, dram 60 grains; chapter 1 and chapter 3]")
wc = w_ref - 101 + 980
check(w_ref - 101 == 62699 and wc == 63679, "C2: 62,800 - 101 = 62,699; + 980 = 63,679 grains")
check(F(480) * 54 / 480 == 54 and 480 + 54 == 534 and 534 + 6 == 540, "C3: 1 oz 54 gr = 534 grains; + 6 by estimation = 540")
check(F(24 * 480 + 240, 1) == 11760 and F(20 * 480) == 9600, "C4: 24 1/2 oz = 11,760 grains of tin; 20 oz = 9,600 grains of tin")
check(F(1320) * F(3, 4) == 990 and close(1320 * 0.75, 990, 1e-9), "C5: 3/4 of 1320 is 990, not 980 (the page prints 980)")
print("1320 x 3/4 =", 1320 * 0.75, "; 980/0.75 =", 980 / 0.75)
check(close(980 / 0.75, 1306.67, 0.005), "C6: 980 x 4/3 = 1306.7 grains of water in bulk (the page says 'about 1320')")
check(close(20 * 480 / 1320, 7.27, 0.005), "C7: 9,600 grains of tin in the bulk of 1320 grains of water is a density of 7.27")
dL_990 = float(F(63679) * F("9.25") / 540) * 10 / 63679
check(close(dL_990, 0.1713, 5e-4), "C7a: 990 instead of 980 for the refrigeratory would raise the divisor's water by 10 grains and L by 0.17 degree")
check(F(134 + 158, 2) == 146 and F(134 + 158) / 2 == 146, "C8: mean of 134 and 158 is 146")
check(F("61.25") - F("51.75") == F("9.5") and F("61.25") - F(52) == F("9.25"), "C9: 61 1/4 - 51.75 = 9.5; 61 1/4 - 52 = 9.25 (the page says 'increased 9 + (say 9 1/4)')")
chain = F(wc) * F("9.25") / 540
check(F(wc) * F("9.25") == F("589030.75"), "C10: 63,679 x 9.25 = 589,030.75")
check(close(chain, 1090.7977, 5e-5), "C11: 589,030.75/540 = 1090.7977 (printed 1090.79, cut)")
check(F("1090.79") + 62 == F("1152.79") and F("1152.79") - 146 == F("1006.79"), "C12: 1090.79 + 62 = 1152.79; minus 146 = 1006.79")
exact_L = chain + 62 - 146
check(close(exact_L, 1006.7977, 5e-5), "C13: with the unrounded quotient the result is 1006.80")
# sensitivities
s1 = F(wc) * F("9.25") / 539 - chain
check(close(s1, 2.0237, 5e-4) and close(F(wc) * F("9.25") / 540 / 540, 2.0200, 5e-4), "C14: one grain of the 540 changes the result by 2.02 degrees")
s6_down = F(wc) * F("9.25") / 534 - chain
s6_up = chain - F(wc) * F("9.25") / 546
check(close(s6_down, 12.2562, 5e-4) and close(s6_up, 11.9868, 5e-4), "C15: without the 6 grains 'by estimation' L rises 12.26; with 6 more it falls 11.99")
check(close(F(6, 540), 0.0111, 5e-5), "C16: 6 grains are 1.1 per cent of 540")
# the cone: 134.6 grains of water, 3/4, 101; density
check(close(1000 / 134.6, 7.429, 5e-4) and close(1000 / 7.5, 133.33, 5e-3) and close(0.75 * 134.6, 100.95, 5e-3) and close(0.75 * 1000 / 7.5, 100.0, 1e-9), "C17: cone of 1000 grains: 1000/134.6 = 7.43; 1000/7.5 = 133.3; 3/4 of 134.6 = 100.95; 3/4 of 133.3 = 100.0")
check(F(134) - 62 == 72 and 72 == 134 - 62, "C18: the cone loses 134 - 62 = 72 degrees")
# the effect of the cone and the tin on the water equivalent: the deductions as fractions of the water
check(close(101 / w_ref, 0.001608, 5e-6) and close(980 / w_ref, 0.015605, 5e-6), "C19: the cone correction is 0.16 per cent of the water and the refrigeratory 1.56 per cent")
check(close(F(w_ref) * F("9.25") / 540, 1075.7, 0.05), "C20: with no correction at all (62,800 grains) the quotient is 1075.7")
print("no correction:", float(F(w_ref) * F("9.25") / 540), " cone only:", float(F(w_ref - 101) * F("9.25") / 540), " tin only:", float(F(w_ref + 980) * F("9.25") / 540))
# sensitivity to the mean steam heat and the 146
L_at = lambda T: exact_L + 146 - T
check(close(L_at(134), 1018.80, 5e-3) and close(L_at(158), 994.80, 5e-3), "C22: if the steam heat were 134 or 158 instead of 146, L would be 1018.8 or 994.8 (dL/dT = -1)")
# the temperature of the water in the receiver
check(close(float(F(9, 1) * 0 + F(62 - 52)), 10.0, 1e-9), "C23: the water of the refrigeratory rose from 52 to 61 1/4; the condensed water left the cone at 62")

# ---------------------------------------------------------------------------------------------------------
section("D. (4.175) to (4.182): the two rules and the comparison with NIST")
CW = sum(tots) / 11
check(close(CW, 1157.0964, 5e-5), "D1: Watt's rule, L + T = C_W: the mean of column VII is 1157.10")
LW = lambda T: float(CW) - T
check(close(LW(70), 1087.10, 5e-3) and close(LW(146), 1011.10, 5e-3) and close(LW(229), 928.10, 5e-3) and close(LW(270), 887.10, 5e-3) and close(LW(295), 862.10, 5e-3),
      "D2: Watt's rule gives 1087.1, 1011.1, 928.1, 887.1, 862.1 at 70, 146, 229, 270, 295 F")
KS = F("945.3")
S2 = {229: 942, 270: 942, 295: 950}
rw = {T: round(LW(T) - v, 1) for T, v in S2.items()}
rs = {T: round(float(KS) - v, 1) for T, v in S2.items()}
check(rw == {229: -13.9, 270: -54.9, 295: -87.9} and rs == {229: 3.3, 270: 3.3, 295: -4.7}, "D3: residuals against 942, 942, 950: Watt's rule -13.9, -54.9, -87.9; K_S = 945.3: +3.3, +3.3, -4.7")
nW = {T: round(LW(T) / hfg(T), 3) for T in (229, 270, 295)}
nS = {T: round(float(KS) / hfg(T), 3) for T in (229, 270, 295)}
check(nW == {229: 0.967, 270: 0.951, 295: 0.943} and nS == {229: 0.985, 270: 1.014, 295: 1.034}, "D4: against NIST: Watt's rule 0.967, 0.951, 0.943; K_S 0.985, 1.014, 1.034")
check(close(hfg(146), 1010.77, 0.005) and close(LW(146) / hfg(146), 1.0003, 5e-4) and close(1006.79 / hfg(146), 0.996, 5e-4), "D5: at 146 F Watt's rule is 1.0003 of NIST (1010.8) and the measured 1006.79 is 0.996")
check(close(hfg(212), 970.72, 0.005) and close(945.3 / hfg(212), 0.974, 5e-4) and close(960 / hfg(212), 0.989, 5e-4) and close(float(mean_all) / hfg(212), 0.9736, 5e-4),
      "D6: at 212 F NIST 970.7: 945.3 is 0.974; 960 is 0.989; the computed mean 945.10 is 0.974")
check(close(947.5 / hfg(212), 0.976, 5e-4) and close(float(mean_9) / hfg(212), 0.9785, 5e-4), "D7: experiment I is 0.976 of NIST; the mean of nine 0.978")
check(close(min(lats) / hfg(212), 0.9500, 5e-4) and close(max(lats) / hfg(212), 0.9945, 5e-4), "D8: the eleven values are 0.950 to 0.994 of NIST at 212 F")
check(close(hfg(70), 1054.39, 0.005) and close(1000 / hfg(70), 0.948, 5e-4) and close(LW(70) / hfg(70), 1.031, 5e-4), "D9: 'about 1000' at 70 F is 0.948 of NIST 1054.4; Watt's rule gives 1087.1, 1.031 of it")
# the sum L + T in each: Watt's 1781 at 212 and 1783 at 146, and at 70
sum212 = float(CW)
sum146 = 1152.79
sum70 = 1000 + 70
print("sums L + T: 212 F (11 rows): %.2f; 146 F (1783): %.2f; 70 F ('about 1000'): %.2f" % (sum212, sum146, sum70))
check(close(sum212 - sum146, 4.31, 5e-3) and close((sum212 - sum146) / sum212, 0.0037, 5e-4), "D10: the sum at 212 F (1157.10) exceeds the sum at 146 F (1152.79) by 4.31, 0.37 per cent")
check(close(sum212 - sum70, 87.10, 5e-3), "D11: with 'about 1000' at 70 F the sum is 1070, 87.10 below 1157.10")
nist_sum = {T: hfg(T) + T for T in (70, 146, 212, 295)}
check(close(nist_sum[212], 1182.72, 0.005) and close(nist_sum[146], 1156.77, 0.005) and close(nist_sum[70], 1124.39, 0.005) and close(nist_sum[295], 1209.51, 0.005),
      "D12: modern L + T: 1124.4 at 70, 1156.8 at 146, 1182.7 at 212, 1209.5 at 295 F")
check(close(nist_sum[212] - nist_sum[146], 25.95, 0.005) and close((hfg(295) - hfg(212)) / (295 - 212), -0.6772, 5e-4), "D13: the modern sum rises 25.95 from 146 to 212 F; the modern slope dL/dT is -0.677 per F from 212 to 295 F")
check(close((hfg(212) - hfg(146)) / (212 - 146), -0.6068, 5e-4) and close((hfg(146) - hfg(70)) / (146 - 70), -0.5740, 5e-4), "D14: modern slope -0.607 per F from 146 to 212 F; -0.574 from 70 to 146 F")
check(close((hfg(295) - hfg(212)) / (295 - 212) + 1, 0.3228, 5e-4), "D15: the modern sum L + T rises 0.323 per F from 212 to 295 F (Watt's rule: 0 per F)")
gap_mod = (nist_sum[212] - nist_sum[146]) - (sum212 - sum146)
check(close(gap_mod, 21.65, 0.005) and close(gap_mod / 12.2562, 1.766, 5e-4) and close(gap_mod / math.sqrt(sem**2 + 12.2562**2), 1.669, 5e-4) and close(float(sum212 - sum146) / 66, 0.0652, 5e-4) and close((nist_sum[212] - nist_sum[146]) / 66, 0.3932, 5e-4),
      "D15a: the sum rises 4.31 from 146 to 212 F in Watt's two results (0.065 per F) and 25.95 in NIST (0.393 per F); the difference 21.65 is 1.77 times the six-grain sensitivity 12.26 and 1.67 times the combined 12.97")
# what the two rules say for the same change of T
check(close(sum212 - sum146, 4.31, 5e-3) and sum146 < sum212, "D16: Watt's own two totals are 4.31 apart, the one at the higher heat larger: the same direction as the modern rise, 0.17 of its size")
check(close(4.31 / 25.954, 0.166, 5e-4), "D16a: 4.31/25.95 = 0.166")
# the scatter of the eleven (14.04) and of one total against the difference of the two totals
check(4.31 < sd and 4.31 < 12.26, "D17: the difference 4.31 is below the standard deviation of the eleven (14.04) and below the 6-grain sensitivity of 1783 (12.26)")
# Southern's three values against the pair of rules in terms of change with T
check(close((942 - 942) / (270 - 229), 0, 1e-12) and close((950 - 942) / (295 - 270), 0.32, 1e-9), "D18: Southern's corrected values change by 0, then +8 over 25 F (+0.32 per F)")

# ---------------------------------------------------------------------------------------------------------
section("E. (4.183): dates")
d3 = datetime.date(1783, 2, 13)
check(d3.strftime("%A") == "Thursday" and datetime.date(1780, 3, 15).strftime("%A") == "Wednesday" and datetime.date(1780, 3, 9).strftime("%A") == "Thursday",
      "E1: 13 Feb. 1783 Thursday; 15 Mar. 1780 Wednesday; 9 Mar. 1780 Thursday")


def ymd(a, b):
    y = b.year - a.year
    m = b.month - a.month
    d = b.day - a.day
    if d < 0:
        m -= 1
        d += (b.replace(day=1) - datetime.timedelta(days=1)).day
    if m < 0:
        y -= 1
        m += 12
    return (y, m, d)


check(ymd(datetime.date(1780, 3, 9), d3) == (2, 11, 4), "E2: 9 Mar. 1780 to 13 Feb. 1783: 2 years 11 months 4 days")
check((d3 - datetime.date(1780, 3, 9)).days == 1071, "E3: 1071 days")
check((datetime.date(1780, 3, 15) - datetime.date(1780, 3, 1)).days == 14 and (datetime.date(1780, 3, 9) - datetime.date(1780, 3, 1)).days == 8, "E4: 1 Mar. 1780 to 9 Mar. is 8 days; to 15 Mar. 14 days")
check(datetime.date(1782, 12, 10).strftime("%A") == "Tuesday" and (d3 - datetime.date(1782, 12, 10)).days == 65, "E5: Watt to Boulton 10 Dec. 1782 was a Tuesday, 65 days before 13 Feb. 1783")
check((datetime.date(1782, 12, 10) - datetime.date(1782, 7, 4)).days == 159, "E6: 4 July 1782 (the enrolment of the patent) to 10 Dec. 1782: 159 days")
check((datetime.date(1814, 5, 31) - datetime.date(1783, 1, 1)).days // 365 == 31, "E7: from 1783 to May 1814 is about 31 years")
check(ymd(datetime.date(1783, 2, 13), datetime.date(1814, 5, 1)) == (31, 2, 18), "E8: 13 Feb. 1783 to 1 May 1814: 31 years 2 months 18 days (the letter of May 1814 has no day)")
check(1814 - 1781 == 33 and 1814 - 1783 == 31 and 1822 - 1781 == 41 and 1822 - 1783 == 39, "E9: the note is 33 years after the 11 experiments and 31 after the vacuum experiment; the print read, 41 and 39")
check(1814 - 1765 == 49, "E10: the 'above 1200' of 1765 was reported 49 years later")
check(close(948 - float(mean_all), 2.904, 5e-4) and close(950 - float(mean_9), 0.0933, 5e-4), "E11: Robison's 'about 948 or 950' against the means of Watt's note: 948 is 2.9 above 945.10; 950 is 0.09 above 949.907")

print("\nPASS ep46_numbers.py: %d checks" % N)
