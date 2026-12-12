# code/ch03/ep31_numbers.py -- every printed number of episode 3.1 (Newton 1701, Amontons 1702-1703).
# Run from ROOT:  python -X utf8 code/ch03/ep31_numbers.py      (prints PASS at the end)
# Data are typed inline from EVIDENCE.md REPORT 8.2 (page maps of Newton 1701 pp. 824-829 and of Amontons 1703
# pp. 52-53, 200, 204) and were checked against the page images (archive.org jstor-102813, histoiredelacad03laca).
# Exact arithmetic with fractions.Fraction where the sources print fractions; float only for 2**x, logarithms.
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


# ------------------------------------------------------------------------------------------------
section("A. Dates (Paris = New Style; London = Old Style)")
d_remarques_title = datetime.date(1703, 7, 24)
d_remarques_margin = datetime.date(1703, 8, 4)
d_memoir1702 = datetime.date(1702, 6, 28)
d_memoir1703a = datetime.date(1703, 4, 18)
print("24 July 1703:", d_remarques_title.strftime("%A"), "| 4 August 1703:", d_remarques_margin.strftime("%A"),
      "| 28 June 1702:", d_memoir1702.strftime("%A"), "| 18 April 1703:", d_memoir1703a.strftime("%A"))
check(d_remarques_title.strftime("%A") == "Tuesday", "24 July 1703 was a Tuesday (title: 'Mardi 24 Juillet 1703')")
check(d_remarques_margin.strftime("%A") == "Saturday", "4 August 1703 was a Saturday")
check((d_remarques_margin - d_remarques_title).days == 11, "the two dates are 11 days apart")
check(d_memoir1702.strftime("%A") == "Wednesday", "28 June 1702 was a Wednesday ('Mercredi 28 Juin')")
days_1702_1703a = (d_memoir1703a - d_memoir1702).days
days_1703a_title = (d_remarques_title - d_memoir1703a).days
print("28 June 1702 -> 18 April 1703:", days_1702_1703a, "days; 18 April 1703 -> 24 July 1703:", days_1703a_title, "days")
check(days_1702_1703a == 294 and days_1703a_title == 97, "intervals 294 and 97 days")
check(1740 - 1701 == 39, "Martine 1740 is 39 years after the paper of 1701")
check(1703 - 1701 == 2, "the Remarques are 2 years after the paper (the issue 'mois d'Avril 1701' by Amontons's title)")
# calendar: in 1703 the Julian date is 11 days behind the Gregorian one
check(datetime.date(1703, 7, 24).toordinal() - datetime.date(1703, 7, 13).toordinal() == 11, "11 days between OS and NS in 1703")

# ------------------------------------------------------------------------------------------------
section("B. Newton's table, col. 1 against 12 * 2**(g-1), g = col. 2")
rows = [(F(1), F(12)), (F(5, 4), 14 + F(3, 11)), (F(3, 2), F(17)), (F(7, 4), 20 + F(2, 11)), (F(2), F(24)),
        (F(9, 4), 28 + F(6, 11)), (F(5, 2), F(34)), (F(11, 4), 40 + F(4, 11)), (F(3), F(48)), (F(13, 4), F(57)),
        (F(7, 2), F(68)), (F(15, 4), F(81)), (F(4), F(96)), (F(17, 4), F(114)), (F(9, 2), F(136)), (F(19, 4), F(161)),
        (F(5), F(192))]
check(len(rows) == 17, "17 printed rows from col. 2 = 1 to 5")
check(all(rows[i + 1][0] - rows[i][0] == F(1, 4) for i in range(16)), "col. 2 steps by 1/4")
table = []
for g, a in rows:
    f = 12 * 2 ** (float(g) - 1)
    table.append((g, a, f, float(a) - f))
    print("g=%-5s printed=%-9s formula=%9.4f  printed-formula=%+8.4f" % (g, a, f, float(a) - f))
exact = [g for g, a in rows if g.denominator == 1]
check(all(a == 12 * 2 ** (int(g) - 1) for g, a in rows if g.denominator == 1), "rows at g = 1,2,3,4,5 are exact: 12, 24, 48, 96, 192")
check(len(exact) == 5, "five exact rows")
ranked = sorted(((abs(d), float(g), float(a)) for g, a, f, d in table), reverse=True)
print("ranking:", [(round(d, 4), a) for d, g, a in ranked[:5]])
check([round(d, 4) for d, g, a in ranked[:4]] == [0.4521, 0.2739, 0.2355, 0.1639] and [a for d, g, a in ranked[:4]] == [161.0, 81.0, 136.0, 114.0],
      "four largest differences: 161 (0.4521), 81 (0.2739), 136 (0.2355), 114 (0.1639)")
check(ranked[0][0] < 0.5, "every row lies within 0.5 of the formula")
check(close(abs(float(rows[1][1]) - 12 * 2 ** 0.25), 0.0022, 0.0002), "row 14 3/11 differs by 0.002")
# the rows at the half steps are 12*sqrt(2)*2**(k): 16.97, 33.94, 67.88, 135.76
check([round(12 * 2 ** (float(g) - 1), 2) for g, a in rows if g.denominator == 2 and g != 1 and g != 2 and g != 3 and g != 4 and g != 5] ==
      [16.97, 33.94, 67.88, 135.76], "half-step rows: 16.97, 33.94, 67.88, 135.76 (printed 17, 34, 68, 136)")
check(2 ** 0.25 > 1.1892 and 2 ** 0.25 < 1.1893, "2**(1/4) = 1.18921")
print("2**(1/4) = %.5f; printed successive ratios of the rows at g = 1, 5/4:" % 2 ** 0.25, float(rows[1][1] / rows[0][1]))
check(close(rows[1][1] / rows[0][1], 1.18939, 0.00001), "14 3/11 / 12 = 1.18939 against 1.18921")

# ------------------------------------------------------------------------------------------------
section("C. Newton's oil thermometer (pp. 827-828): degree = 12 (V - 10000)/256")
def newton_deg(V):
    return F(12) * (F(V) - 10000) / 256

oil = [("body heat (1st degree)", 10256, 12), ("water just beginning to boil", 10705, 33),
       ("water boiling vehemently", 10725, 34), ("tin, begins to set", 11516, 72), ("tin, wholly set", 11496, 70)]
for k, V, pr in oil:
    print("%-30s V=%5d  degree=%8.4f  printed %d  (diff %+.4f)" % (k, V, float(newton_deg(V)), pr, float(newton_deg(V)) - pr))
check(newton_deg(10256) == 12, "body heat 10256 gives exactly 12")
check(newton_deg(10705) == F(2115, 64) and close(newton_deg(10705), 33.05, 0.005), "10705 -> 33 3/64 = 33.05")
check(newton_deg(10725) == F(2175, 64) and close(newton_deg(10725), 33.98, 0.005), "10725 -> 33 63/64 = 33.98")
check(newton_deg(11516) == F(1137, 16) and close(newton_deg(11516), 71.06, 0.005), "11516 -> 71 1/16 = 71.06")
check(newton_deg(11496) == F(561, 8) and close(newton_deg(11496), 70.125, 0.0005), "11496 -> 70 1/8 = 70.125")
half_part = F(1, 2) * 12 / 256
print("method (d): half a part of the oil volume = %.4f degree" % float(half_part))
check(close(half_part, 0.0234, 0.00005), "half a part = 0.0234 degree")
tin_gap = newton_deg(11516) - newton_deg(11496)
check(tin_gap == F(15, 16) and (11516 - 11496) == 20, "two tin readings: 20 parts apart = 0.9375 degree")
check(close(abs(float(newton_deg(11516)) - 72), 0.94, 0.005) and close(abs(float(newton_deg(11496)) - 70), 0.125, 0.0005),
      "tin: 71.06 is 0.94 below the printed 72; 70.125 is 0.125 above the printed 70")
print("ratio of the two (d) bounds: tin gap / half part =", float(tin_gap / half_part))
check(tin_gap / half_part == 40, "the tin gap is 40 half-parts")
# the printed ratios: 40:39, 15:14, 15:13, 23:20 against V/10000
ratios = [("40:39 body", F(40, 39), F(10256, 10000)), ("15:14 boiling (begins)", F(15, 14), F(10705, 10000)),
          ("15:14 boiling (vehement)", F(15, 14), F(10725, 10000)), ("15:13 tin begins to set", F(15, 13), F(11516, 10000)),
          ("23:20 tin wholly set", F(23, 20), F(11496, 10000))]
for k, r, v in ratios:
    print("%-28s printed ratio=%.5f  V/10000=%.4f  diff=%+.5f" % (k, float(r), float(v), float(v - r)))
check(close(F(40, 39), 1.02564, 0.000005) and close(F(15, 14), 1.07143, 0.000005) and close(F(15, 13), 1.15385, 0.000005) and F(23, 20) == F("1.15"), "ratios 1.02564, 1.07143, 1.15385, 1.15")
# degrees implied by the printed ratios
imp = {k: newton_deg(10000 * r) for k, r, v in ratios}
for k in imp:
    print("%-28s degree from the printed ratio = %.3f" % (k, float(imp[k])))
check(close(imp["40:39 body"], 12.019, 0.001), "40:39 gives 12.019")
check(close(imp["15:14 boiling (begins)"], 33.48, 0.01), "15:14 gives 33.48")
check(close(imp["15:13 tin begins to set"], 72.115, 0.001), "15:13 gives 72.115 (V = 11538.46)")
check(close(newton_deg(11538), 72.094, 0.001), "V = 11538 gives 72.094")
check(close(imp["23:20 tin wholly set"], 70.3125, 0.0001), "23:20 gives 70.3125")
check(F(10000) * F(15, 13) == F(150000, 13) and close(F(150000, 13), 11538.46, 0.005), "10000 x 15/13 = 11538.46")
check(11538 - 11516 == 22, "the volume of the ratio 15:13 is 22 parts above the printed 11516")
check(close(float(F(22) * 12 / 256), 1.03, 0.005), "22 parts = 1.03 degree")
# boiling mean of the two printed oil volumes
check(close((newton_deg(10705) + newton_deg(10725)) / 2, 33.515, 0.001), "mean of the two boiling readings 33.515")
# air and spirit (p. 828): air expands ten times as much as oil; oil about fifteen times as much as spirit of wine (printed words)
# the row g = 5/2 gives 33.94 for the vehemently boiling water
check(close(12 * 2 ** 1.5, 33.941, 0.001), "12 x 2**(3/2) = 33.941, the formula row of 'boils vehemently'")
check(close(float(newton_deg(10725)) - 12 * 2 ** 1.5, 0.043, 0.001), "oil 33.984 is 0.043 above the row value 33.941")

# ------------------------------------------------------------------------------------------------
section("D. Newton's ratios on p. 827 against col. 1")
claims = [("water boils: 'fere triplo'", F(34), 3), ("tin melts: 'sextuplo'", F(72), 6), ("lead melts: 'octuplo'", F(96), 8),
          ("regulus melts: 'duodecuplo'", F(146), 12), ("kitchen fire: 'sexdecim vel septemdecim'", F(192), 16)]
for k, a, n in claims:
    print("%-45s %s/12 = %.3f  (printed multiple %d)" % (k, a, float(a / 12), n))
check(close(F(34, 12), 2.833, 0.001) and F(72, 12) == 6 and F(96, 12) == 8 and close(F(146, 12), 12.167, 0.001) and F(192, 12) == 16,
      "col. 1 divided by 12: 2.833, 6, 8, 12.167, 16")
check(close(F(200, 12), 16.667, 0.001) and close(F(210, 12), 17.5, 0.001), "small wood fire 200 or 210: 16.67 and 17.5 times 12")

# ------------------------------------------------------------------------------------------------
section("E. The cooling rule in Newton's setting (two anchors, winter air at 0, 1, 2)")
# whole-heat form (p. 827): t = t1 (t2/t1)**s ; excess form (p. 828): t = ta + (t1-ta) ((t2-ta)/(t1-ta))**s
# anchors: tin sets at 72 (s = 0), iron has fallen to body heat 12 (s = 1); s in units of the time between the anchors.
def whole(s, t1=72.0, t2=12.0):
    return t1 * (t2 / t1) ** s


def excess(s, ta, t1=72.0, t2=12.0):
    return ta + (t1 - ta) * ((t2 - ta) / (t1 - ta)) ** s


check(whole(0) == 72 and abs(whole(1) - 12) < 1e-12, "whole form hits both anchors")
check(abs(excess(0, 2) - 72) < 1e-12 and abs(excess(1, 2) - 12) < 1e-12, "excess form hits both anchors")
check(abs(excess(0.37, 0) - whole(0.37)) < 1e-12, "with the air at the zero the two forms are the same function")
for ta in (1, 2):
    for s in (0.25, 0.5, 0.75):
        print("t_a=%d s=%.2f whole=%.3f excess=%.3f diff=%+.3f" % (ta, s, whole(s), excess(s, ta), excess(s, ta) - whole(s)))
# largest difference inside the anchors, t_a = 2
import numpy as np
ss = np.linspace(0, 1, 100001)
d2 = excess(ss, 2) - whole(ss)
imax = int(np.argmax(np.abs(d2)))
print("inside the anchors, t_a = 2: largest |difference| = %.3f at s = %.3f (degree %.2f)" % (abs(d2[imax]), ss[imax], whole(ss[imax])))
check(close(abs(d2[imax]), 1.032, 0.002) and close(whole(ss[imax]), 38.28, 0.02), "largest difference inside the anchors (t_a = 2): 1.03, at the degree 38.3 (the excess form is lower)")
d1 = excess(ss, 1) - whole(ss)
print("inside the anchors, t_a = 1: largest |difference| = %.3f" % float(np.max(np.abs(d1))))
check(close(float(np.max(np.abs(d1))), 0.491, 0.002), "t_a = 1: 0.49")
# outside the anchors (the rows above 72, where Newton needed the iron): the degree at which the whole form gives a row
def s_whole(t):  # s at which the whole form has the degree t
    return math.log(t / 72.0) / math.log(12.0 / 72.0)

for row in (96, 136, 161, 192):
    s = s_whole(row)
    print("row %3d: s = %+.4f whole=%.2f excess(t_a=2)=%.2f diff=%+.2f (%.1f %%) excess(t_a=1)=%.2f" % (row, s, whole(s), excess(s, 2), excess(s, 2) - whole(s), 100 * (excess(s, 2) / whole(s) - 1), excess(s, 1)))
s192 = s_whole(192)
check(close(s192, -0.5474, 0.0001), "s at the row 192 is -0.5474 (iron hotter than the tin point)")
check(close(excess(s192, 2), 205.10, 0.01) and close(excess(s192, 2) - 192, 13.10, 0.01), "excess form, t_a = 2, at s = -0.5474: 205.10, 13.10 above 192")
check(close(100 * (excess(s192, 2) / 192 - 1), 6.82, 0.01), "6.8 percent")
check(close(excess(s_whole(96), 2) - 96, 1.672, 0.001), "row 96: +1.67")
check(close(excess(s_whole(96), 1) - 96, 0.783, 0.001), "row 96, t_a = 1: +0.78")
check(close(excess(s192, 1) - 192, 6.055, 0.001), "row 192, t_a = 1: +6.06")
check(close(excess(s_whole(136), 2) - 136, 5.658, 0.001) and close(excess(s_whole(161), 2) - 161, 8.749, 0.001), "rows 136 and 161: +5.66, +8.75")
# half-life reading of col. 2: g = 5 - tau/T where T is the half-life and tau is time from the iron at 192
check(abs((1 + math.log2(72 / 12)) - 3.585) < 0.001, "g at the tin point 72: 3.585")
check(abs((5 - (1 + math.log2(72 / 12))) - 1.415) < 0.001, "iron at 192 reaches 72 after 1.415 half-lives")
check(abs((5 - 4) - 1) < 1e-12 and abs((5 - 2.5) - 2.5) < 1e-12, "iron reaches 96 after 1 half-life and 34 after 2.5 half-lives")
check(2 ** 4 == 16 and 192 / 12 == 16, "192 is 16 times body heat: four half-lives")

# ------------------------------------------------------------------------------------------------
section("F. Amontons 1703: the air thermometer in pouces and lignes")
h_boil, h_frz = F(73), F(103, 2)
check(h_frz / h_boil == F(103, 146) and close(F(103, 146), 0.7055, 0.00005), "51 1/2 : 73 = 103 : 146 = 0.7055")
check(h_boil / h_frz == F(146, 103) and close(h_boil / h_frz, 1.4175, 0.00005), "73 / 51 1/2 = 1.4175")
interval = h_boil - h_frz
check(interval == F(43, 2), "the interval freezing to boiling is 21 1/2 pouces")
lignes = interval * 12
check(lignes == 258, "21 pouces 6 lignes = 258 lignes")
per_deg = lignes / F(69, 2)
check(per_deg == F(172, 23) and divmod(172, 23) == (7, 11), "258 / 34 1/2 = 7 11/23 lignes")
print("lignes per Newton degree = %.4f" % float(per_deg))
two = 51 * 12 + 6 + 2 * per_deg
check(divmod(two, 12) == (52, 8 + F(22, 23)), "winter air up to 2 Newton degrees: 52 pouces 8 22/23 lignes")
# conversion of Newton's body heat, wax and boiling to pouces by the linear rule of p. 200
def to_pouces(t_newton):
    return h_frz + F(t_newton) * per_deg / 12

for t, lab in ((12, "body heat"), (24, "wax melts"), (F(69, 2), "boiling water")):
    print("Newton %-6s %-14s = %.3f pouces" % (t, lab, float(to_pouces(t))))
check(close(to_pouces(12), 58.978, 0.001) and close(to_pouces(24), 66.457, 0.001) and to_pouces(F(69, 2)) == 73, "58.978, 66.457, 73 pouces")
print("Amontons p. 204 prints 59 1/2, 66 2/3 and 73 (read on the page image at 3-fold enlargement)")
check(close(F(119, 2) - to_pouces(12), 0.522, 0.001) and close(F(200, 3) - to_pouces(24), 0.210, 0.001), "printed 59 1/2 and 66 2/3 exceed the linear conversion by 0.52 and 0.21 pouce")
check(close(F(73) / F(119, 2), 1.2269, 0.0001) and close(F(69, 2) / 12, 2.875, 0.0001), "73/59 1/2 = 1.227 against Newton's 34 1/2 / 12 = 2.875")
check(close(F(200, 3) / F(119, 2), 1.1204, 0.0001) and F(24, 12) == 2, "66 2/3 / 59 1/2 = 1.120 against Newton's 24/12 = 2")
# the same ratios when Newton's degrees are counted from the zero of the spring
zero_dist_newton = F(103, 43) * F(69, 2)  # 82.64 Newton degrees
check(close(zero_dist_newton, 82.64, 0.01), "zero of the spring is 82.64 Newton degrees below freezing")
check(close((F(69, 2) + zero_dist_newton) / (12 + zero_dist_newton), 1.2377, 0.0001), "(34.5 + 82.64)/(12 + 82.64) = 1.2377")

# zero of the spring
zero_int = h_frz / interval
check(zero_int == F(103, 43) and close(zero_int, 2.3953, 0.00005), "zero lies 103/43 = 2.3953 intervals below freezing")
zero_F, zero_C = zero_int * 180, zero_int * 100
print("zero: %.2f Newton, %.2f Fahrenheit, %.2f Celsius degrees below freezing" % (float(zero_dist_newton), float(zero_F), float(zero_C)))
check(close(zero_F, 431.16, 0.005) and close(zero_C, 239.53, 0.005), "431.16 F and 239.53 C below freezing")
check(close(zero_C / F("273.15"), 0.8769, 0.0005), "239.53/273.15 = 0.877")
check(close(zero_F - 0, 431.16, 0.005) and close(32 - zero_F, -399.16, 0.005), "on the Fahrenheit scale the zero is at -399.16")
# bound: half a pouce on each of the two readings (method (d))
lo = F(51) / (F(147, 2) - 51)      # h_frz low, h_boil high
hi = F(52) / (F(145, 2) - 52)      # h_frz high, h_boil low
print("zero range with +-1/2 pouce on each reading: %.4f to %.4f intervals = %.1f to %.1f F-degrees" % (float(lo), float(hi), float(lo * 180), float(hi * 180)))
check(close(lo, 2.2667, 0.0001) and close(hi, 2.5366, 0.0001), "2.267 to 2.537 intervals")
check(close(lo * 180, 408.0, 0.05) and close(hi * 180, 456.59, 0.05), "408.0 to 456.6 Fahrenheit degrees")
modern_int = F("273.15") / 100
check(modern_int == F("2.7315") and modern_int > hi, "the modern 2.7315 intervals lie above the upper bound 2.537")
check(close(F("373.15") / F("273.15"), 1.36610, 0.00001), "modern pressure ratio steam point/ice point at fixed volume (ideal gas): 1.3661")
check(close(h_boil / h_frz / (F("373.15") / F("273.15")), 1.0376, 0.0001), "Amontons's 1.4175 is 1.0376 times the modern 1.3661")
print("Amontons ratio %.4f ; modern %.4f ; quotient %.4f" % (float(h_boil / h_frz), 373.15 / 273.15, float(h_boil / h_frz) / (373.15 / 273.15)))
# 1702 items (OCR): temperate 54, 73 - 19, 'environ le tiers'
check(73 - 19 == 54 and F(54) * F(4, 3) == 72 and close(F(73, 54), 1.3519, 0.0001), "73 - 19 = 54; 54 x 4/3 = 72; 73/54 = 1.3519")
check(F(54) - F(103, 2) == F(5, 2) and close(F(5, 2) / interval, 0.1163, 0.0001), "tempere (54) is 2 1/2 pouces above freezing: 0.116 of the interval")
check(73 - 21 == 52, "1702 ice water: 73 - 21 = 52 pouces (OCR) against 51 1/2 in 1703")
# the figure of p. 53: degrees of heat 49 to 59 and of cold 24 to 14 are complements to 73
check(49 + 24 == 73 and 59 + 14 == 73 and 51 + 22 == 73, "complements to 73 on the figure of p. 53")

# Newton's winter air row in Amontons's pouces: 0 to 2 Newton degrees
check(close(to_pouces(2) - h_frz, 1.2464, 0.001) and close(to_pouces(4) - h_frz, 2.493, 0.001), "2 Newton degrees = 1.246 pouce; 4 = 2.493 pouces")


# ---- extra checks for the text (section G): the ideal-gas expectation for Amontons's points; table of the air degrees 0 to 6
section("G. Amontons against the ideal gas at fixed volume; the air degree of Newton's table, 0 to 6")
check(close(51.5 * 373.15 / 273.15, 70.35, 0.01), "ideal gas: 51 1/2 pouces at the ice point gives 70.35 pouces at the steam point")
check(close(73 - 51.5 * 373.15 / 273.15, 2.65, 0.01), "Amontons's 73 is 2.65 pouces above 70.35 (5.3 times the (d) bound of 1/2)")
check(close(73 * 273.15 / 373.15, 53.44, 0.01) and close(53.44 - 51.5, 1.94, 0.01), "ideal gas: 73 at the steam point gives 53.44 at the ice point, 1.94 above 51 1/2")
check(close(F(19, 54), 0.3519, 0.0001) and close(F(1, 3), 0.3333, 0.0001), "19/54 = 0.3519 against 'environ le tiers'")
check(F(103, 2) * 12 == 618 and F(618) / per_deg == F(618 * 23, 172) and close(F(618 * 23, 172), 82.64, 0.01), "618 lignes / 7 11/23 lignes = 82.64 Newton degrees: the zero by Amontons's own printed constants")
check(close(F(5, 2) * 12, 30, 1e-9) and F(54) * 12 - F(103, 2) * 12 == 30, "54 pouces is 30 lignes above 51 1/2")
print("rows above the tin point, the excess form against the whole form, air degree t_a = 1, 2, 4, 6 (same times):")
for ta_ in (1, 2, 4, 6):
    line = []
    for row in (96, 136, 161, 192):
        sr = s_whole(row)
        line.append("%d: %.2f (%+.2f)" % (row, excess(sr, ta_), excess(sr, ta_) - row))
    print("t_a = %d  " % ta_ + "   ".join(line))
check(close(excess(s_whole(192), 4) - 192, 31.42, 0.01) and close(excess(s_whole(192), 6) - 192, 59.25, 0.01) and close(100 * 59.25 / 192, 30.86, 0.01), "row 192: +31.42 at t_a = 4 and +59.25 (30.9 percent) at t_a = 6")


# ---- section H: bounds with the last printed unit of each number; modern melting points; radiation against convection
section("H. Narrower (d) bound for the zero; the table against modern melting points; the cooling law of a glowing iron")
lo2 = F(205, 4) / (F(147, 2) - F(205, 4))      # 51 1/4 and 73 1/2
hi2 = F(207, 4) / (F(145, 2) - F(207, 4))      # 51 3/4 and 72 1/2
print("zero with +-1/4 pouce on 51 1/2 and +-1/2 pouce on 73: %.4f to %.4f intervals = %.1f to %.1f F-degrees" % (float(lo2), float(hi2), float(lo2 * 180), float(hi2 * 180)))
check(close(lo2, 2.3034, 0.0001) and close(hi2, 2.4940, 0.0001) and close(lo2 * 180, 414.6, 0.05) and close(hi2 * 180, 448.9, 0.05), "narrower bound: 2.303 to 2.494 intervals = 414.6 to 448.9 F-degrees")
check(F("2.7315") > hi2, "the modern 2.7315 lies above the narrower bound too")
# Newton's degree against Celsius if the scale is linear through 0 (snow) and the boiling reading 33.984 (100 C)
per_N = 100 / float(newton_deg(10725))
print("Celsius degrees per Newton degree if 0 -> 0 C and 33.984 -> 100 C: %.4f" % per_N)
check(close(per_N, 2.9425, 0.0002), "2.9425 C per Newton degree")
modern = [("tin", 72, 231.93), ("bismuth", 81, 271.4), ("lead", 96, 327.46)]   # [assumption: CRC Handbook melting points, C]
for nm, nd, mc in modern:
    lin = nd * per_N
    print("%-8s Newton %3d -> %.1f C (linear in the oil); modern melting point %.2f C; ratio %.3f; difference %.1f C" % (nm, nd, lin, mc, lin / mc, lin - mc))
check(close(72 * per_N, 211.9, 0.2) and close(81 * per_N, 238.3, 0.2) and close(96 * per_N, 282.5, 0.2), "linear Celsius values 211.9, 238.3, 282.5")
check(close(72 * per_N / 231.93, 0.9136, 0.001) and close(81 * per_N / 271.4, 0.878, 0.001) and close(96 * per_N / 327.46, 0.8626, 0.001), "table over modern: 0.914, 0.878, 0.863")
check(close(231.93 / per_N, 78.82, 0.05) and close(271.4 / per_N, 92.23, 0.05) and close(327.46 / per_N, 111.28, 0.05), "modern melting points on Newton's linear scale: 78.8, 92.2, 111.3")
check(close(float(newton_deg(11516)), 71.06, 0.01) and close(78.82 - float(newton_deg(11516)), 7.76, 0.02), "the oil's own tin reading 71.06 is 7.8 degrees below 78.8")
# radiation against convection for a glowing iron  [assumption: emissivity 0.8, h = 50 W/(m2 K) in a wind, air 300 K, sigma = 5.670374e-8]
sig, eps_, hconv, Ta_ = 5.670374e-8, 0.8, 50.0, 300.0
for T_ in (400, 600, 800, 1000, 1200):
    qr, qc = eps_ * sig * (T_ ** 4 - Ta_ ** 4), hconv * (T_ - Ta_)
    print("T = %4d K: radiation %.0f W/m2, convection %.0f W/m2, ratio %.2f" % (T_, qr, qc, qr / qc))
def ratio_rc(T_):
    return eps_ * sig * (T_ ** 4 - Ta_ ** 4) / (hconv * (T_ - Ta_))
check(close(ratio_rc(400), 0.16, 0.005) and close(ratio_rc(600), 0.37, 0.005) and close(ratio_rc(800), 0.73, 0.005) and close(ratio_rc(1000), 1.29, 0.005) and close(ratio_rc(1200), 2.08, 0.005), "radiation over convection: 0.16, 0.37, 0.73, 1.29, 2.08 at 400, 600, 800, 1000, 1200 K")

print("\nep31_numbers: %d checks" % N)
print("PASS")
