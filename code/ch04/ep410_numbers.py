# code/ch04/ep410_numbers.py -- every number of ch04/ep410.md (episode 4.10, Southern 1803, letter of 26 Mar. 1814) that is not a printed number of a source.
# Data are typed inline: Southern's table of the second set (Robison, A System of Mechanical Philosophy, ed. Brewster, vol. II, Edinburgh 1822, p. 165,
# page image read for this episode: item 01 leaf 200, `asystemmechanic01wattgoog`, leaf = page + 35), the results of p. 164 and p. 166 (leaves 199, 201),
# the eleven totals of Watt's table of 1781 (the same volume p. 7; column VII, as in code/ch04/units.py section 6), and the saturated-water rows of the
# NIST Chemistry WebBook (accessed 2026-12-11; copied from code/ch04/units.py section 0): columns P psia, v liquid, v vapour (ft3/lbm), h liquid, h vapour (Btu/lbm).
# Exact fractions with fractions.Fraction where the source prints fractions. Run from ROOT:  python -X utf8 code/ch04/ep410_numbers.py    It prints PASS at the end.
import datetime
import math
import statistics
from fractions import Fraction as F

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


def ymd(a, b):
    y, m, d = b.year - a.year, b.month - a.month, b.day - a.day
    if d < 0:
        m -= 1
        d += (b.replace(day=1) - datetime.timedelta(days=1)).day
    if m < 0:
        y -= 1
        m += 12
    return (y, m, d)


NIST = {70: (0.363581, 0.0160518, 866.61, 38.1189, 1092.51), 146: (3.37117, 0.0163219, 106.394, 114.082, 1124.85),
        212: (14.7147, 0.0167148, 26.7702, 180.348, 1151.07), 229: (20.4171, 0.0168374, 19.7065, 197.513, 1157.37),
        270: (41.89, 0.0171701, 10.0551, 239.16, 1171.52), 295: (62.1743, 0.0174, 6.93983, 264.779, 1179.29)}


def hfg(Tf):
    return NIST[Tf][4] - NIST[Tf][3]


INHG_PER_PSI = F(6894757, 1000) / F(338638, 100)      # NIST SP 811 App. B.8, as in units.py

# ---------------------------------------------------------------------------------------------------
section("A. The second set: Southern's table (p. 165) and its raw sums (equations (4.290), (4.291))")
Wc = F(57, 2)                                        # 28 1/2 lb: 28 lb of water and 1/2 lb "in lieu of the vessel" (p. 164, p. 165)
wl = [F("0.878"), F("0.857"), F("0.826")]            # column 7, weight of water gained, lb
t_ = [F(80), F(81) + F(1, 3), F(81)]                 # column 5, temperature at the end
T_ = [F(48), F(48), F(47) + F(3, 4)]                 # column 4, temperature of the cold water
c6 = [F(32), F(33) + F(1, 3), F(33) + F(1, 4)]       # column 6, temperature gained, as read on the image
Ts = [229, 270, 295]                                 # column 8, temperature of the steam
el = [40, 80, 120]                                   # column 9, elasticity in inches of mercury
dur = [F(12) + F(45, 60), F(5) + F(50, 60), F(4)]    # column 2, duration of the experiment: 12'45", 5'50", 4'00" (the page prints 12.45, 5.50, 4.00 with the signs ' and ")
for i in range(3):
    check(t_[i] - T_[i] == c6[i], "row %d: column 6 = column 5 - column 4 (%s)" % (i + 1, c6[i]))
x_raw = [((Wc + w) * t - Wc * T) / w for w, t, T in zip(wl, t_, T_)]
print("raw sums:", [round(float(v), 2) for v in x_raw])
printed_raw = [1119, 1190, 1228]
check(all(abs(float(x) - p) < 0.35 for x, p in zip(x_raw, printed_raw)), "(4.291) the raw sums agree with the printed 1119, 1190, 1228 within 0.35 degree")
check([round(float(x)) for x in x_raw] == printed_raw, "(4.291) rounded to a whole degree they are the printed 1119, 1190, 1228")
# the reading of the third row of column 4 and 6 is fixed by the printed sum: 47 3/4 and 33 1/4, not 47 1/4 and 33 3/4
x3_alt = ((Wc + wl[2]) * t_[2] - Wc * (F(47) + F(1, 4))) / wl[2]
print("third raw sum with 47 1/4:", float(x3_alt))
check(abs(float(x3_alt) - 1228) > 10, "the reading 47 1/4 for the third cold water gives %.1f, not the printed 1228: the reading is 47 3/4" % float(x3_alt))
# the sums minus the heat of the steam give the printed latent heats
for s, T, l in zip(printed_raw, Ts, (890, 920, 933)):
    check(s - T == l, "(4.293) %d - %d = %d" % (s, T, l))
raw_L = [float(x) - T for x, T in zip(x_raw, Ts)]
print("latent heat from the raw sums:", [round(v, 1) for v in raw_L])

# ---------------------------------------------------------------------------------------------------
section("B. The allowance for the heat lost by the vessel (equation (4.292)) and the corrected columns")
add = [F(13, 8), F(2, 3), F(1, 2)]                   # printed: 1 5/8, 2/3, 1/2 (p. 165)
c5c = [F(81) + F(5, 8), F(82), F(81) + F(1, 2)]      # printed: 81 5/8, 82, 81 1/2 (columns V corrected, p. 165)
c6c = [F(33) + F(5, 8), F(34), F(33) + F(3, 4)]      # printed: 33 5/8, 34, 33 3/4
for i in range(3):
    check(t_[i] + add[i] == c5c[i] and c6[i] + add[i] == c6c[i], "row %d: the printed additions %s carry column V and column VI to the printed corrected columns" % (i + 1, add[i]))
corr = [a * (Wc + w) / w for a, w in zip(add, wl)]
x_cor = [x + c for x, c in zip(x_raw, corr)]
print("a (W + w) / w:", [round(float(c), 2) for c in corr])
print("corrected sums from the printed additions:", [round(float(x), 2) for x in x_cor])
printed_cor = [1171, 1212, 1245]
diff_cor = [float(x) - p for x, p in zip(x_cor, printed_cor)]
print("computed minus printed corrected sums:", [round(d, 2) for d in diff_cor])
check(close(corr[0], 54.4, 0.05) and close(corr[1], 22.84, 0.05) and close(corr[2], 17.75, 0.05), "(4.292) corrections of the sums: 54.4, 22.84, 17.75")
check(all(d > 0 for d in diff_cor) and close(diff_cor[0], 2.1, 0.05) and close(diff_cor[1], 0.7, 0.05) and close(diff_cor[2], 1.0, 0.05), "(4.292) the printed additions give sums 2.1, 0.7 and 1.0 above the printed corrected sums 1171, 1212, 1245")
# the additions that the printed corrected sums imply (the frame's 1.55, 0.64, 0.48 use the printed raw sums)
imp_printed_raw = [float((pc - pr) * w / (Wc + w)) for pc, pr, w in zip(printed_cor, printed_raw, wl)]
imp_comp_raw = [float((pc - x) * w / (Wc + w)) for pc, x, w in zip(printed_cor, x_raw, wl)]
print("implied additions, from the printed raw sums:", [round(v, 3) for v in imp_printed_raw], "from the computed raw sums:", [round(v, 3) for v in imp_comp_raw])
check(close(imp_printed_raw[0], 1.554, 0.002) and close(imp_printed_raw[1], 0.642, 0.002) and close(imp_printed_raw[2], 0.479, 0.002), "the frame's implied additions 1.55, 0.64, 0.48 (printed raw sums)")
check(close(imp_comp_raw[0], 1.563, 0.002) and close(imp_comp_raw[1], 0.645, 0.002) and close(imp_comp_raw[2], 0.473, 0.002), "implied additions from the computed raw sums: 1.563, 0.645, 0.473")
# duration / 8 minutes (Southern: "it would therefore probably lose 1 degree in 8 minutes ... the loss would be nearly proportional to the duration")
a_dur = [d / 8 for d in dur]
print("duration / 8 minutes:", [round(float(v), 4) for v in a_dur], "printed additions:", [round(float(v), 4) for v in add])
check([round(float(v), 3) for v in a_dur] == [1.594, 0.729, 0.5], "duration / 8 minutes: 1.594, 0.729, 0.500")
check([round(float(a - p), 3) for a, p in zip(a_dur, add)] == [-0.031, 0.062, 0.0], "duration / 8 minutes minus the printed additions: -0.031, +0.062, 0.000 (the printed value minus the quotient is +0.031, -0.062, 0.000)")
check(add[0] > a_dur[0] and add[1] < a_dur[1] and add[2] == a_dur[2], "printed additions against duration / 8: larger, smaller, equal")
# Newton's law of cooling for the three candidate readings of the unread fraction after '10' (1 degree in 10 1/4, 10 1/3 or 10 1/2 minutes at 60 F; 1 degree in 5 at 80 F)
for cand in (F(1, 4), F(1, 3), F(1, 2)):
    r80, r60 = F(1, 5), 1 / (10 + cand)
    tha = (60 * r80 - 80 * r60) / (r80 - r60)
    r65 = r80 * (65 - tha) / (80 - tha)
    print("fraction %s: air heat %.2f, rate at 65 F %.4f degree a minute = 1 degree in %.2f minutes" % (cand, float(tha), float(r65), float(1 / r65)))
    check(7.9 < float(1 / r65) < 8.4, "Newton's law with 10 %s minutes gives 1 degree in %.2f minutes at 65 F: about 8 minutes, as printed" % (cand, float(1 / r65)))
corr_dur = [a * (Wc + w) / w for a, w in zip(a_dur, wl)]
x_cor_dur = [x + c for x, c in zip(x_raw, corr_dur)]
print("corrected sums with duration / 8:", [round(float(v), 2) for v in x_cor_dur])
check(close(x_cor_dur[0], 1172.05, 0.05) and close(x_cor_dur[1], 1214.83, 0.05) and close(x_cor_dur[2], 1246.0, 0.05), "corrected sums with the additions duration / 8: 1172.05, 1214.83, 1246.0")

# ---------------------------------------------------------------------------------------------------
section("C. The latent heats (equation (4.293)) and the range (equation (4.294))")
for s, T, l in zip((1171, 1212, 1245), Ts, (942, 942, 950)):
    check(s - T == l, "(4.293) %d - %d = %d" % (s, T, l))
for s, T, l in zip((1157, 1244, 1256), Ts, (928, 974, 961)):
    check(s - T == l, "(4.293) first set %d - %d = %d" % (s, T, l))
L_cor = [float(x) - T for x, T in zip(x_cor, Ts)]
print("latent heat from the printed raw sums plus the printed additions:", [round(v, 1) for v in L_cor])
check([round(v) for v in L_cor] == [944, 943, 951], "latent heats from the printed additions: 944, 943, 951 (printed 942, 942, 950)")
check(max(942, 942, 950) - min(942, 942, 950) == 8 and max(928, 974, 961) - min(928, 974, 961) == 46, "(4.294) ranges 8 and 46")
check(1245 - 1171 == 74 and 295 - 229 == 66, "(4.294) range of the corrected sums 74 against 66 of the temperatures")
mean_S2 = F(942 + 942 + 950, 3)
print("mean of the second set:", float(mean_S2))
check(close(mean_S2, 944.67, 0.005), "mean of 942, 942, 950 is 944.67")
# slope of the line through the end points and the least-squares slope
sl_end = F(950 - 942, 295 - 229)
Tm = F(sum(Ts), 3)
Lm = mean_S2
sxx = sum((F(T) - Tm) ** 2 for T in Ts)
sxy = sum((F(T) - Tm) * (F(l) - Lm) for T, l in zip(Ts, (942, 942, 950)))
print("slope through the end points %.3f, least squares %.3f per degree" % (float(sl_end), float(sxy / sxx)))
check(close(sl_end, 0.1212, 0.0005) and close(sxy / sxx, 0.1093, 0.0005), "slopes of Southern's corrected values: +0.121 (end points), +0.109 (least squares) per degree F")

# ---------------------------------------------------------------------------------------------------
section("D. Sensitivities and the uncertainty (equation (4.294), method (d))")
res = []
for i in range(3):
    w = wl[i]
    dt = (Wc + w) / w            # dx/dt
    dT = Wc / w                  # -dx/dT
    dw = (x_raw[i] - t_[i]) / w  # -dx/dw
    res.append((float(dt), float(dT), float(dw)))
    print("row %d: dx/dt = %.2f, dx/dT = -%.2f, dx/dw = -%.0f per lb" % (i + 1, float(dt), float(dT), float(dw)))
check(close(res[0][0], 33.46, 0.01) and close(res[1][0], 34.26, 0.01) and close(res[2][0], 35.50, 0.01), "dx/dt = 33.46, 34.26, 35.50")
check(close(res[0][1], 32.46, 0.01) and close(res[1][1], 33.25, 0.01) and close(res[2][1], 34.50, 0.01), "dx/dT = -32.46, -33.25, -34.50")
for tol, lab in ((F(1, 8), "1/8"), (F(1, 2), "1/2")):
    lin = [float(tol) * (r[0] + r[1]) for r in res]
    rss = [float(tol) * math.hypot(r[0], r[1]) for r in res]
    print("reading uncertainty %s degree on t and T: sum bound %s ; root-sum-square %s" % (lab, [round(v, 1) for v in lin], [round(v, 1) for v in rss]))
tol = F(1, 8)
rss18 = [float(tol) * math.hypot(r[0], r[1]) for r in res]
rss12 = [4 * v for v in rss18]
check(all(5.7 < v < 6.3 for v in rss18) and all(22 < v < 25 for v in rss12), "root-sum-square bound of the sum: about 6 for 1/8 degree, about 24 for 1/2 degree")
# the weighing: w is printed to a thousandth of a pound, bound 0.0005 lb
bw = [float(F(5, 10000)) * r[2] for r in res]
print("weighing bound (0.0005 lb):", [round(v, 2) for v in bw])
check(all(0.55 < v < 0.7 for v in bw), "the weighing bound is 0.59 to 0.69 degree: small against the readings")
# the thermometer readings dominate; the range of the sums 74 against 66 (8) against the bounds
check(8 < 2 * 5.9 * 1.2, "the excess 8 of the range of L over the range of T is inside twice the 1/8-degree bound (about 12)")
# the third row: the reading 47 3/4 or 47 1/4 changes the sum by
check(close(float(Wc * F(1, 2) / wl[2]), 17.25, 0.01), "a half degree of the cold water changes the third sum by 17.25 degrees")

# ---------------------------------------------------------------------------------------------------
section("E. The two rules: Watt's L + T = C and Southern's L = K (equation (4.299); the chapter table (4.176) to (4.182) is episode 4.6)")
col7 = [F("1159.5"), F("1136.9"), F("1149.1"), F("1175.6"), F(1158), F("1177.3"), F(1155), F("1150.5"), F("1166.5"), F("1165.66"), F(1134)]
CW = sum(col7) / 11
check(close(CW, 1157.0964, 1e-4), "(4.176) C_W = mean of the eleven totals = 1157.10")
KS = F("945.3")
Lw = lambda T: float(CW) - T
print("Watt's rule at 229, 270, 295:", [round(Lw(T), 1) for T in Ts])
check([round(Lw(T), 1) for T in Ts] == [928.1, 887.1, 862.1], "(4.177) Watt's rule: 928.1, 887.1, 862.1")
S2v = {229: 942, 270: 942, 295: 950}
check([round(Lw(T) - S2v[T], 1) for T in Ts] == [-13.9, -54.9, -87.9] and [round(float(KS) - S2v[T], 1) for T in Ts] == [3.3, 3.3, -4.7], "(4.178) residuals: Watt's -13.9, -54.9, -87.9; Southern's +3.3, +3.3, -4.7")
Tstar = float(CW - KS)
print("T* = C_W - K_S =", Tstar)
check(close(Tstar, 211.80, 0.005), "the two rules agree at T* = 1157.10 - 945.3 = 211.80 F")
check(all(close(Lw(T) - float(KS), Tstar - T, 1e-9) for T in Ts), "difference of the two predictions = T* - T")
check([round(Lw(T) - float(KS), 1) for T in Ts] == [-17.2, -58.2, -83.2], "Watt's rule minus Southern's rule at 229, 270, 295: -17.2, -58.2, -83.2")
nist_L = {T: hfg(T) for T in NIST}
print("NIST latent heat:", {T: round(v, 1) for T, v in nist_L.items()})
check([round(nist_L[T], 1) for T in Ts] == [959.9, 932.4, 914.5] and round(nist_L[212], 1) == 970.7, "NIST L at 229, 270, 295 and 212 F: 959.9, 932.4, 914.5, 970.7 [NIST]")
check([round(S2v[T] / nist_L[T], 3) for T in Ts] == [0.981, 1.01, 1.039], "Southern's corrected values against NIST: 0.981, 1.010, 1.039")
check([round(Lw(T) / nist_L[T], 3) for T in Ts] == [0.967, 0.951, 0.943] and [round(float(KS) / nist_L[T], 3) for T in Ts] == [0.985, 1.014, 1.034], "(4.179) Watt's rule 0.967, 0.951, 0.943; Southern's 0.985, 1.014, 1.034 of NIST")
slope_modern = (nist_L[295] - nist_L[212]) / (295 - 212)
print("modern slope 212 to 295:", slope_modern, " 229 to 295:", (nist_L[295] - nist_L[229]) / 66)
check(close(slope_modern, -0.677, 0.001), "the modern slope dL/dT between 212 and 295 F is -0.68 per degree [NIST]")
sum_mod = [nist_L[T] + T for T in (212, 295)]
check(close(sum_mod[0], 1182.7, 0.05) and close(sum_mod[1], 1209.5, 0.05) and close((sum_mod[1] - sum_mod[0]) / 83, 0.32, 0.005), "the modern sum L + T: 1182.7 at 212, 1209.5 at 295: +0.32 per degree [NIST]")
gap_end = (S2v[295] - S2v[229]) - (nist_L[295] - nist_L[229])
print("Southern's rise 229 to 295 minus the modern rise:", gap_end)
check(close(gap_end, 53.35, 0.01), "Southern's end-to-end difference (+8) against the modern (-45.35): 53.35 degrees apart")
check(gap_end > 2 * 5.9 * 1.0 and gap_end > 2 * 24, "the gap of 53.35 exceeds twice the root-sum-square bound of the readings, for 1/8 degree (about 12) and for 1/2 degree (about 48)")
# elasticities printed against NIST saturation pressure at the printed temperatures (inches of mercury)
rat_p = [el[i] / (NIST[Ts[i]][0] * float(INHG_PER_PSI)) for i in range(3)]
print("printed elasticity / NIST pressure at 229, 270, 295 F:", [round(v, 3) for v in rat_p])
check([round(v, 3) for v in rat_p] == [0.962, 0.938, 0.948], "elasticities 40, 80, 120 inches against NIST at 229, 270, 295 F: 0.962, 0.938, 0.948 [comparison by this book]")
# the sum L + T of Southern against NIST
sS = [1171, 1212, 1245]
print("Southern's sums against NIST L + T:", [round(sS[i] / (nist_L[Ts[i]] + Ts[i]), 3) for i in range(3)])
check([round(sS[i] / (nist_L[Ts[i]] + Ts[i]), 3) for i in range(3)] == [0.985, 1.008, 1.029], "Southern's corrected sums against NIST L + T: 0.985, 1.008, 1.029")

# ---------------------------------------------------------------------------------------------------
section("F. Dates and ages")
b = datetime.date
check(b(1814, 3, 26).strftime("%A") == "Saturday", "(4.298) 26 Mar. 1814 was a Saturday")
check(b(1782, 7, 3).strftime("%A") == "Wednesday", "3 July 1782 was a Wednesday")
check(ymd(b(1782, 7, 3), b(1814, 3, 26)) == (31, 8, 23), "3 July 1782 to 26 Mar. 1814: 31 years 8 months 23 days")
check((b(1814, 5, 1) - b(1814, 3, 26)).days == 36 and (b(1814, 5, 31) - b(1814, 3, 26)).days == 66, "26 Mar. 1814 to May 1814 (day not printed): 36 to 66 days")
check(ymd(b(1814, 3, 26), b(1815, 7, 28)) == (1, 4, 2), "26 Mar. 1814 to 28 July 1815: 1 year 4 months 2 days")
check(1814 - 1803 == 11 and 1814 - 1797 == 17 and 1814 - 1798 == 16, "the letter of 1814 is 11 years after the experiments of 1803, 17 and 16 after those of 1797 and 1798")
check(1803 - 1781 == 22 and 1782 - 1758 == 24 and 1793 - 1758 == 35 and 1796 - 1758 == 38 and 1814 - 1758 == 56, "Southern (born about 1758) was about 24 in 1782, 35 in 1793, 38 in 1796, 56 in 1814; the experiments of 1803 are 22 years after Watt's of 1781")
check(ymd(b(1782, 6, 1), b(1810, 10, 1)) == (28, 4, 0), "June 1782 (day not printed; 1 June taken) to 1 Oct. 1810: 28 years 4 months")
check(ymd(b(1796, 3, 14), b(1814, 3, 26)) == (18, 0, 12), "14 Mar. 1796 (the unopened letter) to 26 Mar. 1814: 18 years 0 months 12 days")
check(ymd(b(1793, 6, 22), b(1814, 3, 26)) == (20, 9, 4), "the trial of Bull (22 June 1793, Southern a witness) to the letter: 20 years 9 months 4 days")

# ---------------------------------------------------------------------------------------------------
section("G. Further numbers of the text (equations (4.300) to (4.309))")
print("corrected sums from the printed additions, 4 decimals:", [round(float(v), 4) for v in x_cor])
check([int(math.floor(float(v))) for v in x_cor] == [1173, 1212, 1245], "cut and not rounded, the corrected sums from the printed additions are 1173, 1212, 1245 (printed 1171, 1212, 1245): rows 2 and 3 agree, row 1 is 2 above")
check(close(F(1, 2) / F("3.77"), 0.1326, 0.00005), "(4.300) the vessel: 0.5 lb of water-equivalent for 3.77 lb of tinned iron is 0.1326 of the capacity of water, weight for weight")
da = [0.1 * float(r[0]) for r in res]
check([round(v, 2) for v in da] == [3.35, 3.43, 3.55], "(4.301) 0.1 degree of allowance changes the sum by 3.35, 3.43, 3.55")
b18 = [float(F(1, 8)) * math.hypot(r[0], r[1]) for r in res]
b12 = [4 * v for v in b18]
bd18, bd12 = math.hypot(b18[0], b18[2]), math.hypot(b12[0], b12[2])
print("bound of the difference of the end values: 1/8 degree %.2f, 1/2 degree %.2f; gap %.2f: ratios %.2f and %.2f" % (bd18, bd12, gap_end, gap_end / bd18, gap_end / bd12))
check(close(bd18, 8.50, 0.01) and close(bd12, 34.00, 0.02) and close(gap_end / bd18, 6.28, 0.01) and close(gap_end / bd12, 1.57, 0.01), "(4.302) the gap 53.35 is 6.3 times the bound of a difference of two end values at 1/8 degree (8.50) and 1.57 times it at 1/2 degree (34.00)")
resW = [-13.9, -54.9, -87.9]
print("Watt's residuals over the bounds, 1/8 degree:", [round(abs(r) / b, 1) for r, b in zip(resW, b18)], "1/2 degree:", [round(abs(r) / b, 1) for r, b in zip(resW, b12)])
check([round(abs(r) / b, 1) for r, b in zip(resW, b18)] == [2.4, 9.2, 14.2] and [round(abs(r) / b, 1) for r, b in zip(resW, b12)] == [0.6, 2.3, 3.6], "(4.302) Watt's residuals over the root-sum-square bounds: 2.4, 9.2, 14.2 (1/8 degree); 0.6, 2.3, 3.6 (1/2 degree)")
mean_S = float(mean_S2)
res_own = [S2v[T] - mean_S for T in Ts]
print("Southern's values minus their own mean:", [round(v, 2) for v in res_own])
check([round(v, 2) for v in res_own] == [-2.67, -2.67, 5.33], "(4.303) residuals of 942, 942, 950 about their own mean 944.67: -2.67, -2.67, +5.33")
check(close(F(928 + 974 + 961, 3), 954.33, 0.005), "(4.304) mean of the first set 928, 974, 961: 954.33")
check(close(F(928 + 974 + 961, 3) - mean_S2, 9.67, 0.005), "(4.304) the mean of the first set is 9.67 above the mean of the second")
check(F(5, 8) + 1 == F(13, 8) and F(2, 3) < F(3, 4), "(4.305) 1 5/8 = 1.625")
# the vessel's loss in the three experiments in degrees of the water over the experiment, by the printed rule (1 degree in 8 minutes at about 65 F)
check(float(dur[0]) == 12.75 and float(dur[1]) == 5.0 + 50 / 60 and float(dur[2]) == 4.0, "durations 12.75, 5.8333, 4.0 minutes")
check(F(12, 1) + F(45, 60) == F(51, 4), "12'45\" = 12.75 minutes")
# the share of the corrected sum that the allowance is
share = [float(c / x) for c, x in zip(corr, x_cor)]
print("allowance as a share of the corrected sum:", [round(s, 4) for s in share])
check([round(s, 3) for s in share] == [0.046, 0.019, 0.014], "(4.305) the allowance is 4.6, 1.9 and 1.4 per cent of the corrected sums")
meanT = [(T_[i] + t_[i]) / 2 for i in range(3)]
print("mean of the water's heat at start and end:", [float(v) for v in meanT])
check([float(v) for v in meanT] == [64.0, 64.0 + 2 / 3, 64.375], "(4.305) mean heat of the water over the three experiments: 64.00, 64.67, 64.38 (Southern: 'about 65')")
ratio_tw = [b / w_ for b, w_ in zip(b18, bw)]
print("thermometer bound over weighing bound:", [round(v, 1) for v in ratio_tw])
check(all(8.9 < v < 9.9 for v in ratio_tw), "(4.294) the thermometer bound (1/8 degree) is 9.0 to 9.8 times the weighing bound")
check(abs(b18[0] - 5.8) < 0.05 and abs(b18[2] - 6.2) < 0.05, "(4.294) bounds 5.8 and 6.2 for rows 1 and 3")
print("\nPASS (%d checks)" % N_CHECKS)
