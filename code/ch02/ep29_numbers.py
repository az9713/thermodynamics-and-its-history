# code/ch02/ep29_numbers.py -- every printed number of ch02/ep29.md (episode 2.9).
# Exact arithmetic with fractions.Fraction; float only for pi and the modern steam value.
# Data typed inline:
#   Desaguliers 1744 vol. II p. 482 (Newcomen's rule, Griff), p. 468, pp. 533-534
#   (Beighton's steam experiment; page images leaves 676, 677 read by the ep29 writer),
#   p. 535 (Beighton's table of 1717; page image leaf 678 read by the ep29 writer:
#   the last two columns are headed "Hog. Gal.", hogsheads and gallons);
#   Belidor 1739 tome II art. 1314-1322 (page images leaves 412-414 read by the ep29 writer).
# Every value that ch02/CH02-FRAME.md fixes and this episode reuses is asserted again here.
# Run from ROOT:  python -X utf8 code/ch02/ep29_numbers.py     (prints PASS at the end)
from fractions import Fraction as F
from math import pi, sqrt

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


PI7 = F(22, 7)
ALE = F(282)              # cubic inches in an ale gallon (p. 535)
PINT = F("38.2")          # ale pint as printed (p. 536)
GAL_LB = 10 + F(3, 16)    # 10 lb 3 oz (ounce reading of the sign)
GAL_LB_DR = 10 + F(3, 256)  # 10 lb 3 dr (dram reading)

# ---------------------------------------------------------------- A. Newcomen's rule (2.181), (2.182)
print("== A. Newcomen's rule, p. 482 ==")


def rule(d, hundred):
    q, rho = divmod(d * d, 10)
    return F(hundred * q + 10 * rho, d * d)


check(rule(22, 112) == F(5416, 484), "22 in: 5416/484")
print("N(22) =", F(5416, 484), "=", round(float(rule(22, 112)), 2), "lb a round inch")
check(all(rule(d, 100) == 10 for d in range(1, 200)), "100-lb hundred: 10 for every d")
check(all(rule(d, 112) == F(56, 5) - F(6, 5) * ((d * d) % 10) / (d * d) for d in range(1, 200)), "N = 11.2 - 1.2 rho/d^2")
ok11 = [d for d in range(1, 200) if rule(d, 112) > 11]
check(all(d in ok11 for d in range(8, 200)), "N > 11 for every d >= 8")
small = {d: round(float(rule(d, 112)), 3) for d in range(1, 8)}
print("N(d) for d = 1..7:", small)
per_sq = float(rule(22, 112)) * 4 / pi
check(close(per_sq, 14.25, 0.005), "11.19 a round inch = 14.25 a square inch")
modern_sq = 14.735     # 30 in of mercury on a square inch (units.py section 0)
modern_round = modern_sq * pi / 4
check(close(modern_round, 11.573, 0.001), "30 in Hg = 11.573 lb a round inch")
check(close(1 - float(rule(22, 112)) / modern_round, 0.033, 0.001), "rule 3.3 % below 30 in Hg")
check(close(F(5800, 484), 11.98, 0.005), "p. 468: 11.98")
check(48 * 120 + 40 == 5800 and rule(22, 120) == F(5800, 484), "a hundred of 120 lb gives exactly 5800 at 22 in")
check(all(rule(d, 120) == 12 - F(2) * ((d * d) % 10) / (d * d) for d in range(1, 200)), "c = 120: N = 12 - 2 rho/d^2")
check(all(11 < rule(d, 120) <= 12 for d in range(4, 200)), "c = 120: 11 < N <= 12 for d >= 4")
check(all(rule(d, 120) < 12 for d in range(1, 200) if (d * d) % 10), "c = 120: N < 12 unless the last figure is 0")
check(close(F(5800, 484) * 4 / F(pi), 15.26, 0.01), "11.98 a round inch = 15.26 a square inch")
print("square inch:", round(per_sq, 2), "; modern 30 in Hg:", modern_sq, "sq,", round(modern_round, 3), "round; p. 468:", round(5800 / 484, 2), round(5800 / 484 * 4 / pi, 2))

# ---------------------------------------------------------------- B. Griff (2.183)
print("\n== B. Griff, p. 482 ==")
check(27 + 9 == 36 and 36 - 4 == 32 and F(32, 48) == F(2, 3), "32/48 = 2/3")
check(F(2, 3) < F(3, 4), "band 2/3 to 3/4")
check(F(150, 900) == F(1, 6), "150/900 = 1/6")
w_stroke = 32 * 112 * 6
check(w_stroke == 21504 and F(w_stroke, 2) == 10752, "21 504 lb-ft a stroke; 10 752 lb-ft a second on the rising stroke")
check(w_stroke * 16 == 344064, "x 16 strokes = 344 064 lb-ft a minute (2.239)")
print("work a stroke", w_stroke, "lb-ft; rising stroke", w_stroke // 2, "lb-ft/s")

# ---------------------------------------------------------------- C. Beighton's steam (2.184), (2.185)
print("\n== C. Beighton's steam, pp. 533-534 ==")
n, Vc, pints = 16, 113, 5
check(Vc * n == 1808, "113 x 16 = 1808")
per_pint = F(1808) / PINT
check(close(per_pint, 47.33, 0.005), "1808/38.2 = 47.33 gallons")
check(close(F("47.3") * ALE, 13338.6, 0.05), "47.3 x 282 = 13 338.6")
check(close(per_pint * ALE, 13347.0, 0.05), "unrounded 47.330 x 282 = 13 347.0")
beta = F(1808) * ALE / (pints * PINT)
check(close(beta, 2669.4, 0.05), "beta on five pints = 2669.4")
check(per_pint * ALE / beta == 5, "the printed proportion is exactly 5 times beta")
check(close(F(13338) / beta, 4.997, 0.0005), "13 338 / 2669.4 = 4.997")
beta8 = F(1808) * ALE / (pints * ALE / 8)
check(beta8 == F(14464, 5), "with the pint 282/8: 2892.8")
lo, hi = F(1808) * ALE / (F(11, 2) * PINT), F(1808) * ALE / (F(9, 2) * PINT)
check(close(lo, 2426.7, 0.05) and close(hi, 2966.0, 0.05), "4 1/2 to 5 1/2 pints: 2426.7 to 2966.0")
print("beta:", round(float(beta), 1), "; printed 13338 =", round(13338 / float(beta), 3), "x beta; range", round(float(lo), 1), "to", round(float(hi), 1), "; pint 35.25:", float(beta8))
# The pressure: 1 lb on a square inch above the outside air
a_oz, a_dr = 14 + F(13, 16), 14 + F(13, 256)
check(close(1 / a_oz, 0.06751, 0.00001) and close(1 / a_dr, 0.07117, 0.00001), "1/14.8125 and 1/14.0508")
check(close(F(1, 15), 0.06667, 0.00001), "printed 1/15")
check(1 / a_oz < F(1, 10) and 1 / a_dr < F(1, 10), "inside Desaguliers's tenth (Belidor art. 1316)")
print("excess pressure: 1/", float(a_oz), "=", round(float(1 / a_oz), 5), "air (ounce); 1/", round(float(a_dr), 4), "(dram); printed 1/15 =", round(1 / 15, 5))
# Modern bound (assumption: IAPWS-IF97, saturated vapour at 100 C, v_g = 1.6718 m3/kg; water 999.972 kg/m3)
beta_mod = 1.6718 * 999.972
check(close(beta_mod, 1671.8, 0.05), "modern ratio at 1 atm 1671.8 (1.6718 x 999.972 = 1671.75)")
# review A, N8: v_g at 101.325 kPa is 1.6729 m3/kg (IAPWS-IF97, 99.97 C); the bound moves by 0.063 %, under 0.1 %
check(abs(1.6729 * 999.972 / 1671.8 - 1) < 0.001, "v_g 1.6729 at 101.325 kPa changes the bound by < 0.1 %")
# (2.184a) round-inch reading of Beighton's "superficial Inch" (review A, B10 (b)): 14.8125 x 4/pi lb on a square inch
sq = 14.8125 * 4 / pi
check(close(sq, 18.86, 0.005), "14.8125 x 4/pi = 18.86 lb on a square inch")
hg_in = sq * 0.45359237 * 9.80665 / 0.0254**2 / (13595.1 * 9.80665) / 0.0254
check(close(hg_in, 38.40, 0.005), "18.86 lb a square inch = 38.40 inches of mercury (13595.1 kg/m3)")
check(float(lo) > beta_mod, "the whole range 2426.7-2966.0 lies above 1672")
feed = 1808 * 282 / beta_mod / 38.2
check(close(feed, 7.98, 0.01), "feed needed at 1672: 7.98 pints")
check(close(beta / F(beta_mod), 1.597, 0.001), "2669.4 / 1671.8 = 1.597")
print("modern bound", round(beta_mod, 1), "; feed for it", round(feed, 2), "pints; ratio", round(float(beta) / beta_mod, 3))
check(close(F(14000) / 16, 875, 0), "Belidor art. 1317: 14000 / 16 = 875")

# ---------------------------------------------------------------- D. The sign after 3 and 13 (2.186)
print("\n== D. Ounce or dram ==")
check(close(GAL_LB, 10.1875, 0) and close(GAL_LB_DR, 10.0117, 0.0001), "10 lb 3 oz / 3 dr")

# ---------------------------------------------------------------- E. Beighton's table (2.187), page image leaf 678
print("\n== E. Beighton's table, p. 535 ==")
# bore: (gal a yard, gal a 6-ft stroke, lb a yard, gal a minute, (hhd, gal) a minute, (hhd, gal) an hour)
T = {
    F(12): ("14.4", "28.8", "146", "462", (7, 21), (440, 0)),
    F(11): ("12.13", "24", "123.5", "338", (6, 20), (369, 33)),
    F(10): ("10.02", "20.04", "102", "320", (5, 5), (304, 48)),
    F(9): ("8.12", "16.2", "82.7", "259.8", (4, 7), (247, 7)),
    F(17, 2): ("7.26", "14.5", "73.9", "232.3", (3, 43), (221, 15)),
    F(8): ("6.41", "12.8", "65.3", "205.2", (3, 16), (195, 22)),
    F(31, 4): ("6.01", "12.2", "61.2", "192.3", (3, 2), (182, 13)),
    F(15, 2): ("5.66", "11.3", "57.6", "181.1", (2, 55), (172, 30)),
    F(7): ("4.91", "9.8", "50.0", "157.1", (2, 31), (149, 40)),
    F(13, 2): ("4.23", "8.4", "43.0", "135.3", (2, 9), (128, 54)),
    F(6): ("3.61", "7.2", "36.7", "115.5", (1, 52), (110, 1)),
    F(11, 2): ("3.13", "6.2", "31.8", "99.2", (1, 36), (94, 30)),
    F(5): ("2.51", "5.0", "25.5", "80.3", (1, 7), (66, 61)),
    F(9, 2): ("2.02", "2.4", "20.5", "64.6", (1, 1), (60, 60)),
    F(4): ("1.6", "3.2", "16.2", "51.2", (0, 51), (48, 51)),
}
check(len(T) == 15, "15 rows")


def gy(d):   # gallons a yard of bore, exact formula with float pi
    return pi / 4 * float(d) ** 2 * 36 / 282


def hg(g):   # gallons -> (hogsheads, gallons) at 63 gallons
    return int(g // 63), g - 63 * int(g // 63)


# 1. Gallons a yard against the formula
dev = {float(d): round(float(F(r[0])) - gy(d), 3) for d, r in T.items()}
check(all(abs(v) < 0.04 for d, v in dev.items() if d != 5.5), "gal a yard within 0.04 of pi/4 d^2 36/282 in 14 rows")
check(close(gy(F(11, 2)), 3.033, 0.0005) and close(F("3.13") / F(gy(F(11, 2))), 1.032, 0.001), "5 1/2 in: printed 3 13 against 3.033 (3.2 % high)")
check(close(2 * F("3.13"), 6.26, 0) and close(32 * F("3.1"), 99.2, 0), "5 1/2 row: 6.2 and 99.2 follow from 3.13 (3.1)")
check(close(32 * gy(F(11, 2)), 97.1, 0.05), "5 1/2 row from the bore: 97.1 gal a minute")
check(rule(6, 112) == 11 and rule(7, 112) < 11, "N(6) = 11 exactly; N(7) < 11")
# 2. Pound column = printed gal a yard x weight of a gallon, cut (not rounded) to the printed digit
def cut(x, digits):
    k = 10 ** digits
    return int(x * k) / k
digits = {d: (len(r[2].split(".")[1]) if "." in r[2] else 0) for d, r in T.items()}
oz_hits = [float(d) for d, r in T.items() if close(cut(float(F(r[0]) * GAL_LB), digits[d]), float(F(r[2])), 1e-9)]
dr_hits = [float(d) for d, r in T.items() if close(cut(float(F(r[0]) * GAL_LB_DR), digits[d]), float(F(r[2])), 1e-9)]
check(len(oz_hits) == 14 and 4.0 not in oz_hits, "ounce reading reproduces 14 of 15 pound cells (not the 4-inch row)")
check(len(dr_hits) == 0, "dram reading reproduces none (cut)")
dr_round = [float(d) for d, r in T.items() if close(round(float(F(r[0]) * GAL_LB_DR), digits[d]), float(F(r[2])), 1e-9)]
check(len(dr_round) == 0, "dram reading reproduces none (rounded)")
print("pound column: ounce reading fits", len(oz_hits), "rows; dram reading", len(dr_hits), "; 4-inch: 1.6 x 10.1875 =", float(F("1.6") * GAL_LB), "printed 16.2")
# 3. The per-minute "Hog. Gal." column against the printed gallons a minute
pm = {}
for d, r in T.items():
    g = int(r[4][0]) * 63 + r[4][1]
    pm[float(d)] = (g, float(F(r[3])))
bad_pm = [d for d, (g, p) in pm.items() if abs(g - p) > 1]
print("per-minute cells off by more than 1 gal:", {d: pm[d] for d in bad_pm})
check(bad_pm == [11.0, 7.75, 5.0], "per-minute Hog. Gal. within 1 gallon of gal a minute in 12 rows; not 11, 7 3/4, 5 in")
check(pm[11.0][0] == 398 and pm[5.0][0] == 70, "11 in: 6.20 = 398 gal; 5 in: 1.7 = 70 gal")
check(hg(80) == (1, 17), "80 gal = 1 hhd 17 gal")
# 4. The hour column, in gallons, against 60 x the printed gallons a minute
ph = {}
for d, r in T.items():
    g = r[5][0] * 63 + r[5][1]
    ph[float(d)] = (g, 60 * float(F(r[3])))
within = [d for d, (g, p) in ph.items() if abs(g - p) <= 6]
check(sorted(within) == sorted([12.0, 10.0, 8.5, 8.0, 7.5, 7.0, 6.5, 6.0, 5.5, 4.0]), "hour cell within 6 gal of 60 x gal a minute in 10 rows")
check(ph[11.0][0] == 23280 and 23280 == 388 * 60, "11 in: 369 hhd 33 gal = 23 280 = 388 x 60")
check(ph[5.0][0] == 4219 and close(F(4219, 60), 70.32, 0.005), "5 in: 66 hhd 61 gal = 4219 gal = 70.3 x 60, from the 1.7 cell")
check(ph[4.5][0] == 3840 and 3840 == 64 * 60, "4 1/2 in: 60 hhd 60 gal = 64 x 60, from the 1.1 cell")
check(ph[9.0][0] == 15568 and hg(F("259.8") * 60) == (247, F("27")), "9 in: printed 247.7; 259.8 x 60 = 247 hhd 27 gal")
check(ph[7.75][0] == 11479 and hg(F("192.3") * 60) == (183, F("9")), "7 3/4 in: printed 182.13; 192.3 x 60 = 183 hhd 9 gal")
check(ph[7.0][0] == 9427 and F("157.1") * 60 == 9426, "7 in: 149 hhd 40 gal = 9427 against 9426")
check(ph[12.0][0] == 27720 == 462 * 60, "12 in: 440 hhd = 27 720 = 462 x 60")
for d, (g, p) in sorted(ph.items(), reverse=True):
    print(f"  bore {d}: hour cell {g} gal; 60 x gal/min {p:.0f}; per-minute cell {pm[d][0]} gal; gal/min {pm[d][1]}")
# 5. The four rows recomputed from the bore (frame (2.187))
for d, exp in ((F(12), (14.438, 28.88, 147.1, 462.0, (440, 0.9))), (F(7), (4.913, 9.83, 50.1, 157.2, (149, 45.8))),
               (F(11), (12.132, 24.26, 123.6, 388.2, (369, 46.2))), (F(9, 2), (2.030, 4.06, 20.7, 65.0, (61, 55.2)))):
    g = gy(d)
    row = (g, 2 * g, g * float(GAL_LB), 32 * g, hg(32 * g * 60))
    print(f"  bore {float(d)} computed: {row[0]:.3f} gal/yd, {row[1]:.2f} gal/stroke, {row[2]:.1f} lb/yd, {row[3]:.1f} gal/min, {row[4][0]} hhd {row[4][1]:.1f} gal an hour")
    check(close(row[0], exp[0], 0.001) and close(row[1], exp[1], 0.005) and close(row[2], exp[2], 0.05)
          and close(row[3], exp[3], 0.05) and row[4][0] == exp[4][0] and close(row[4][1], exp[4][1], 0.05), f"row {float(d)}")
check(close(2 * F("2.02"), 4.04, 0), "4 1/2 in: 2 x 2.02 = 4.04 against printed 2,4")
check(close(16 * F("28.8"), 460.8, 0), "12 in: 28.8 x 16 = 460.8, printed 462 = 32 x 14.438")
# 6. The worked example (2.188)
load = F(50) * 90
psi27 = float(load) / (pi / 4 * 27 ** 2)
d8 = sqrt(4 * float(load) / (8 * pi))
check(load == 4500 and close(psi27, 7.86, 0.005) and close(d8, 26.76, 0.005), "4500 lb; 7.86 lb a square inch; 26.76 in")
check(close(F(4500, 729), 6.17, 0.005), "4500/729 = 6.17 lb a round inch")
check(F("61.2") * 50 == 3060, "7 3/4 row x 50 yd = 3060 (p. 467: 3000)")
print("worked example: 4500 lb on 27 in:", round(psi27, 2), "lb/sq in,", round(4500 / 729, 2), "lb/round in; 8 lb/sq in ->", round(d8, 2), "in")

# ---------------------------------------------------------------- F. Belidor (2.190)-(2.201)
print("\n== F. Belidor, art. 1314-1322 ==")
area = PI7 / 4 * F(30, 12) ** 2
check(area == F(275, 56) == 4 + F(51, 56), "4 51/56 square pieds")
lam = area * 2205
check(lam == F(86625, 8) and lam == 10828 + F(1, 8), "10 828 1/8 livres")
pump = PI7 / 4 * F(7, 12) ** 2 * 276 * 70
bache = PI7 / 4 * F(6, 12) ** 2 * 36 * 70
check(close(pump, 5165.4, 0.05) and bache == 495 and bache * F(3, 5) == 297, "5165.4; 495; 297")
check(5165 + 297 == 5462 and 5462 + 4000 == 9462 and 5165 + 4000 == 9165, "9462 against 9165")
check(10828 - 9165 == 1663 and 10828 - 9462 == 1366, "1663; 1366")
check(close(F(10828, 9165), 1.1815, 0.0001) and close(F(10828, 9462), 1.1444, 0.0001), "1.18; 1.14")
need = F(10828) * F(5, 6)
check(close(need, 9023.3, 0.05), "largest resistance at 6 : 5 = 9023.3")
check(close(9165 - need, 141.7, 0.05) and close(9462 - need, 438.7, 0.05), "9165 is 141.7 too much; 9462 is 438.7")
check(close(F(9462, 9165), 1.0324, 0.0001), "9462/9165 = 1.032")
check(F(168, 48) == F(7, 2), "168/48 = 3.5")
check(close(F(2205) / (70 * F(28, 12)), 13.5, 0), "sigma = 13.5")
col = PI7 / 4 * F(7, 12) ** 2 * 90 * 60 / 8
check(close(col, 180.47, 0.01), "15 toises of 7 pouces a minute = 180.5 muids an hour (muid = 8 cubic pieds)")
check(close(F(155) / col, 0.8589, 0.0001), "155 / 180.5 = 0.859")
check(close(F(25 * 15 * 60, 288), 78.1, 0.05), "25 pintes x 15 x 60 / 288 = 78.1")
check(155 * 24 == 3720 and F(3720, 2) == 1860, "3720 a day; 1860 per muid of coal")
check(F(3720, F(5, 2)) == 1488 and F(3720, F(3, 2)) == 2480, "coal 2 +- 1/2: 1488 to 2480")
lo_h, hi_h = F(155) * F(29, 2) / 15, F(155) * F(31, 2) / 15
check(close(lo_h, 149.83, 0.005) and close(hi_h, 160.17, 0.005), "15 +- 1/2 strokes: 149.8 to 160.2 muids an hour")
work_day = 3720 * 8 * 70 * 276
check(work_day == 574963200, "574 963 200 livre-pied a day")
check(close(F(1, 15), 0.0667, 0.0001) and F(1, 15) < F(1, 10), "Beighton's 1/15 lies inside the tenth")
print("area", area, "; load", float(lam), "; 9165 / 9462; 6:5 needs <=", round(float(need), 1), "; column", round(float(col), 1), "muids/h; 15+-1/2 strokes:", round(float(lo_h), 1), "to", round(float(hi_h), 1))

# ---------------------------------------------------------------- G. York Buildings (hand-on)
check(close(1 + 1 / a_oz, 1.0675, 0.0001), "Griff steam = 1.0675 airs")
check(close(8 / (1 + 1 / a_oz), 7.49, 0.005) and close(10 / (1 + 1 / a_oz), 9.37, 0.005), "8 and 10 airs = 7.49 and 9.37 times Griff steam")
print("York Buildings 8 to 10 airs against Griff", round(float(1 + 1 / a_oz), 4), "airs")

# ---------------------------------------------------------------- H. Numbers of the prose
check(rule(7, 112) == F(538, 49), "N(7) = 538/49")
check(close(F(5800, 5416), 1.0709, 0.0001), "5800 is 7.1 % above 5416")
check(16 * 113 * 282 == 509856 and 5 * PINT == 191, "509 856 / 191")
check(close(F(13338) / lo, 5.496, 0.001) and close(F(13338) / hi, 4.497, 0.001), "13 338 is 4.5 to 5.5 times the interval")
check(close(F(14000, 13338), 1.0496, 0.0001), "14 000 is 5 % above 13 338")
check(close(pi / 4 * 27 ** 2, 572.6, 0.05), "27-inch piston: 572.6 square inches")
check(close(F(8) / a_oz, 0.54, 0.005), "8 lb = 0.54 of 14.8125")
print("prose numbers checked")

print(f"\nPASS ({N} checks)")
