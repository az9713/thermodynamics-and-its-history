# code/ch15/ep152_numbers.py -- every number of episode 15.2 (Joule, 1841 and 1843) that is not a printed number.
# Sections: A dates and day counts; B the reductions of the printed experiments of Phil. Mag. 23 pp. 436 to 441;
# C the mean 838, the range, the products; D the law of the heat of a current (Phil. Mag. 19, pp. 261 to 264);
# E the unit conversions and the comparison values.
# Standalone: data typed inline from the printed pages (images read); fractions.Fraction and datetime only.
# Run from the book root:  python -X utf8 -I code/ch15/ep152_numbers.py     (prints PASS at the end)
import math
import statistics
from datetime import date as D
from fractions import Fraction as F

N = 0
OUT = []


def chk(label, cond):
    global N
    N += 1
    assert cond, "FAILED: " + label


def pct(x, ref):
    return (float(x) / float(ref) - 1.0) * 100.0


def r(x, n):
    return round(float(x), n)


WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
days = lambda a, b: (b - a).days

# ---------------------------------------------------------------- A. dates
for dt, wd in ((D(1840, 12, 17), "Thu"), (D(1841, 3, 25), "Thu"), (D(1841, 8, 11), "Wed"), (D(1842, 5, 31), "Tue"),
               (D(1843, 8, 21), "Mon"), (D(1837, 4, 18), "Tue"), (D(1878, 1, 24), "Thu"), (D(1818, 12, 24), "Thu"), (D(1842, 1, 25), "Tue"), (D(1842, 12, 7), "Wed")):
    chk("weekday of %s" % dt, WD[dt.weekday()] == wd)
abstract, issue, cork = D(1840, 12, 17), D(1842, 5, 31), D(1843, 8, 21)
chk("(15.61) abstract to Cork: 977 days", days(abstract, cork) == 977)
chk("(15.61) abstract to the issue of Mayer: 530 days", days(abstract, issue) == 530)
chk("(15.61) issue of Mayer to Cork: 447 days", days(issue, cork) == 447)
chk("530 + 447 = 977", 530 + 447 == 977)
chk("paper of 25 Mar. 1841 to its postscript of 11 Aug. 1841: 139 days", days(D(1841, 3, 25), D(1841, 8, 11)) == 139)
chk("abstract to the dated paper of 25 Mar. 1841: 98 days", days(abstract, D(1841, 3, 25)) == 98)
chk("Dalton's stroke 18 Apr. 1837 to the abstract: 1339 days", days(D(1837, 4, 18), abstract) == 1339)
chk("Joule on the day of Cork: his 24th birthday was 24 Dec. 1842, 240 days after it he is 24 years 240 days old",
    D(1842, 12, 24).year - D(1818, 12, 24).year == 24 and days(D(1842, 12, 24), cork) == 240)
chk("Cork 21 Aug. 1843 to Joule's last determination read 24 Jan. 1878: 12 575 days", days(cork, D(1878, 1, 24)) == 12575)
OUT.append("A. weekdays: 8 checked; days 977, 530, 447, 98, 139, 1339")

# ---------------------------------------------------------------- B. the reductions of Phil. Mag. 23 (1843)
# pounds and ounces to pounds
lb = lambda p, o: F(p) + F(o, 16)

# --- B1. the first experiment, pp. 436 to 437: printed 896
i1 = (F(983, 902) ** 2) * F("1.56")
chk("B1 (983/902)^2 x 1.56 = 1.85 (printed 1 deg.85)", r(i1, 2) == 1.85)
chk("B1 1.85 x 1.13 = 2.09 (printed 2 deg.09)", r(F("1.85") * F("1.13"), 2) == 2.09)
chk("B1 2.09 + 0.33 + 0.04 = 2.46 (printed)", F("2.09") + F("0.33") + F("0.04") == F("2.46"))
cap1 = F("0.300") + F("0.610") + F("0.204")
chk("B1 capacity 0.300 + 0.610 + 0.204 = 1.114 (printed)", cap1 == F("1.114"))
chk("B1 weights 1.65 + 0.61 + 1.67 = 3.93 (printed)", F("1.65") + F("0.61") + F("1.67") == F("3.93"))
chk("B1 2.46 x 1.114 = 2.74 (printed 2 deg.74)", r(F("2.46") * cap1, 2) == 2.74)
w1 = 2 * lb(2, 6)
chk("B1 weight: the difference 2 lb 6 oz in each scale, two scales: 4 lb 12 oz = 4.75 lb", w1 == lb(4, 12) == F("4.75"))
chk("B1 5 lb 3 oz less 2 lb 13 oz = 2 lb 6 oz (printed difference)", lb(5, 3) - lb(2, 13) == lb(2, 6))
e1 = w1 * 517 / F("2.74")
chk("B1 4.75 lb x 517 ft / 2.74 = 896.3 (printed 896)", r(e1, 1) == 896.3 and round(float(e1)) == 896)
e1_unrounded = w1 * 517 / ((i1 * F("1.13") + F("0.33") + F("0.04")) * cap1)
chk("B1 the same chain without rounding of the intermediates: 894.8 (-0.16 per cent from 896.3)",
    r(e1_unrounded, 1) == 894.8 and r(pct(e1_unrounded, e1), 2) == -0.16)

# --- B2. the experiment of p. 437 to 438: printed 910 ("4 deg 54'")
a2 = (F("1.955") / F("1.845")) ** 2 * F("5.88")
chk("B2 (1.955/1.845)^2 x 5.88 = 6.6 (printed 6 deg.6)", r(a2, 1) == 6.6)
chk("B2 6.6 x 1.303 + 0.18 + 0.12 = 8.9 (printed 8 deg.9)", r(F("6.6") * F("1.303") + F("0.18") + F("0.12"), 1) == 8.9)
chk("B2 (6.602 x 1.303 + 0.30) x 1.114 = 9.92 (printed 9 deg.92); from the printed 8.9 it is 9.91 (rounding of the print)", r((a2 * F("1.303") + F("0.30")) * F("1.114"), 2) == 9.92 and r(F("8.9") * F("1.114"), 2) == 9.91)
b2 = (F("1.483") / F("2.145")) ** 2 * F("5.88") * F("1.303") * F("1.114")
chk("B2 (1.483/2.145)^2 x 5.88 x 1.303 x 1.114 = 4.08 (printed 4 deg.08)", r(b2, 2) == 4.08)
chk("B2 (1.955/1.483) x 4.08 = 5.38 (printed 5 deg.38)", r(F("1.955") / F("1.483") * F("4.08"), 2) == 5.38)
chk("B2 9.92 - 5.38 = 4.54 degrees", F("9.92") - F("5.38") == F("4.54"))
chk("B2 the print has '4 deg 54'': 54 minutes are 0.9 degree, so 4.9 degrees; the subtraction gives 4.54 (flag)", F("4.54") != F("4.9"))
w2 = 2 * lb(3, 12)
chk("B2 weight: 3 lb 12 oz in each of two scales = 7 lb 8 oz = 7.5 lb; 6 lb 4 oz less 2 lb 8 oz = 3 lb 12 oz", w2 == lb(7, 8) and lb(6, 4) - lb(2, 8) == lb(3, 12))
e2 = w2 * 551 / F("4.54")
chk("B2 7.5 lb x 551 ft / 4.54 = 910.2 (printed 910)", r(e2, 1) == 910.2 and round(float(e2)) == 910)
e2_wrong = w2 * 551 / F("4.9")
chk("B2 with 4.9 degrees (the print read as decimal): 843.4, not the printed 910", r(e2_wrong, 1) == 843.4)

# --- B2b. where the 2.145 of p. 438 comes from (Table II, p. 351, series 10: current 1.845, corrected heat 5.88, column 7 gives 4.351)
chk("B2b (1.845/2.145)^2 x 5.88 = 4.350, and Table II column 7 prints 4.351 for series 10", r((F("1.845") / F("2.145")) ** 2 * F("5.88"), 3) == 4.350)
chk("B2b the ratio 5.88 / 4.351 = 1.3514 (Joule's factor 4/3 = 1.3333 for current flowing during 3/4 of a revolution)", r(F("5.88") / F("4.351"), 4) == 1.3514 and r(F(4, 3), 4) == 1.3333)
chk("B2b 1.845 x sqrt(5.88/4.351) = 2.1448, which the print gives as 2.145", r(1.845 * math.sqrt(5.88 / 4.351), 4) == 2.1448)
chk("B2b 1.845 x sqrt(4/3) = 2.1304; 2.145 is 0.68 per cent above it", r(1.845 * math.sqrt(4 / 3), 4) == 2.1304 and r(pct(2.145, 1.845 * math.sqrt(4 / 3)), 2) == 0.68)
chk("B2b 4/3 is 1.3 per cent below 5.88/4.351", r(pct(F(4, 3), F("5.88") / F("4.351")), 1) == -1.3)
chk("B2b 2.145 differs from 2.1448 by less than 0.01 per cent", abs(pct(F("2.145"), 2.1448)) < 0.01)
# --- B2c. the steady-current model (Layer 2 of the reduction): I = (eps + e)/R, chemical heat eps*I, circuit heat I^2 R
eps, R, e_ = F(3, 2), F(1), F(1, 2)
I_, I0 = (eps + e_) / R, eps / R
chk("B2c identity: I^2 R - eps I = e I (exact, sample values eps 3/2, R 1, e 1/2)", I_ ** 2 * R - eps * I_ == e_ * I_)
chk("B2c identity: the chemical heat of Joule, (I/I0) x I0^2 R, equals eps I", (I_ / I0) * I0 ** 2 * R == eps * I_)
chk("B2c with the printed 4.08 and the currents 1.955 and 1.483: (1.955/1.483)^2 = 1.738; 4.08 x 1.738 = 7.09; 7.09 - 5.38 = 1.71",
    r((F("1.955") / F("1.483")) ** 2, 3) == 1.738 and r(F("4.08") * (F("1.955") / F("1.483")) ** 2, 2) == 7.09 and r(F("4.08") * (F("1.955") / F("1.483")) ** 2 - F("5.38"), 2) == 1.71)
chk("B2c the printed excess 4.54 is 2.65 times the steady-model excess 1.71", r(F("4.54") / F("1.71"), 2) == 2.65)
chk("B2c the printed circuit heat 9.92 is 1.40 times the steady-model circuit heat 7.09", r(F("9.92") / F("7.09"), 2) == 1.40)
# --- B3. the experiment of p. 438: printed 1026 (the engine)
a3 = (F(630, 543) ** 2) * F("0.50") * F("1.303")
chk("B3 (630/543)^2 x 0.50 x 1.303 = 0.877 (printed 0 deg.877)", r(a3, 3) == 0.877)
chk("B3 (0.877 + 0.012 + 0.18) x 1.114 = 1.191 (printed 1 deg.191)", r((F("0.877") + F("0.012") + F("0.18")) * F("1.114"), 3) == 1.191)
b3 = (F("1.538") / F("2.145")) ** 2 * F("5.88") * F("1.303") * F("1.114")
chk("B3 (1.538/2.145)^2 x 5.88 x 1.303 x 1.114 = 4.388; the print gives 4 deg.38 (the third figure is cut, not rounded)", r(b3, 3) == 4.388)
chk("B3 (0.63/1.538) x 4.38 = 1.794 (printed 1 deg.794)", r(F("0.63") / F("1.538") * F("4.38"), 3) == 1.794)
chk("B3 1.794 - 1.191 = 0.603 (printed 0 deg.603)", F("1.794") - F("1.191") == F("0.603"))
w3 = 2 * lb(1, 2)
chk("B3 weight: 1 lb 2 oz in each of two scales = 2 lb 4 oz = 2.25 lb (printed)", w3 == lb(2, 4) == F("2.25"))
e3 = w3 * 275 / F("0.603")
chk("B3 2.25 lb x 275 ft / 0.603 = 1026.1 (printed 1026)", r(e3, 1) == 1026.1 and round(float(e3)) == 1026)

# --- B4. Table IV, pp. 440 to 441: printed 742 and 860
rows = [(lb(4, 4), lb(2, 5), lb(1, 15)), (lb(4, 4), lb(2, 3), lb(2, 1)), (lb(4, 2), lb(2, 0), lb(2, 2)),
        (lb(5, 0), lb(2, 10), lb(2, 6)), (lb(4, 0), lb(2, 0), lb(2, 0)), (lb(3, 14), lb(2, 8), lb(1, 6)), (lb(3, 0), lb(2, 0), lb(1, 0))]
chk("B4 Table IV: in every row the difference is the first weight less the second", all(a - b == c for a, b, c in rows))
m5 = sum(c for _, _, c in rows[:5]) / 5
m2 = sum(c for _, _, c in rows[5:]) / 2
chk("B4 mean difference of the first five rows: 2.1 lb (printed 2.1)", m5 == F("2.1"))
chk("B4 mean difference of the last two rows: 1.1875 lb (printed 1.19)", m2 == F(19, 16) and r(m2, 2) == 1.19)
h5 = (F("10.82") / F("10.93")) ** 2 * F("2.73")
chk("B4 (10.82/10.93)^2 x 2.73 = 2.675 (printed 2 deg.675)", r(h5, 3) == 2.675)
cap4 = F("0.205") + F("0.687") + F("0.202")
chk("B4 capacity 0.205 + 0.687 + 0.202 = 1.094 (printed)", cap4 == F("1.094"))
chk("B4 weights 1.125 + 0.687 + 1.688 = 3.500 (printed)", F("1.125") + F("0.687") + F("1.688") == F("3.5"))
chk("B4 1.094 x 2.675 = 2.926 (printed 2 deg.926)", r(cap4 * F("2.675"), 3) == 2.926)
e4 = F("4.2") * 517 / F("2.926")
chk("B4 4.2 lb x 517 ft / 2.926 = 742.1 (printed 742)", r(e4, 1) == 742.1 and round(float(e4)) == 742)
# the last two rows: heat by the same rule, the fall is not printed
h2 = (F("7.91") / F("10.93")) ** 2 * F("2.73") * cap4
chk("B4 last two rows: (7.91/10.93)^2 x 2.73 x 1.094 = 1.564 degrees (the book's step; not printed)", r(h2, 3) == 1.564)
fall_needed = F(860) * h2 / (2 * F("1.19"))
chk("B4 the fall that gives 860: 860 x 1.564 / 2.38 = 565 ft (not printed)", round(float(fall_needed)) == 565)
e5_at_517 = 2 * F("1.19") * 517 / h2
chk("B4 with the fall 517 ft of the first five rows: 786.6, not 860", r(e5_at_517, 1) == 786.6)
chk("B4 786.6 is 8.5 per cent below 860", r(pct(e5_at_517, 860), 1) == -8.5)
chk("B4 565 ft is 9.3 per cent above 517 ft", r(pct(565, 517), 1) == 9.3)
b3_chain = F("0.63") / F("1.538") * b3 - (a3 + F("0.012") + F("0.18")) * F("1.114")
chk("B3 the chain without rounding of the intermediates: 0.607 degree and 1020.1 (-0.59 per cent from 1026.1)", r(b3_chain, 3) == 0.607 and r(w3 * 275 / b3_chain, 1) == 1020.1 and r(pct(w3 * 275 / b3_chain, e3), 2) == -0.59)
OUT.append("B. reductions: 896.3, 910.2, 1026.1, 742.1; 860 needs 565 ft (517 ft gives 786.6); 4.9 deg gives 843.4")

# ---------------------------------------------------------------- C. the mean, the range, the products
vals = [896, 1001, 1040, 910, 1026, 587] + [742] * 5 + [860] * 2
chk("C thirteen experiments, sum 10890", len(vals) == 13 and sum(vals) == 10890)
chk("C (15.62) 10890/13 = 837.69 (printed 838; -0.04 per cent)", r(F(10890, 13), 2) == 837.69 and r(pct(F(10890, 13), 838), 2) == -0.04)
chk("C five rows weighted 742 and two rows 860: the weights 5 and 2 are the counts of Table IV", len(rows[:5]) == 5 and len(rows[5:]) == 2)
chk("C (15.63) unweighted mean of the eight distinct numbers: 882.75", r(F(896 + 1001 + 1040 + 910 + 1026 + 587 + 742 + 860, 8), 2) == 882.75)
chk("C 882.75 is 5.3 per cent above 838", r(pct(F("882.75"), 838), 1) == 5.3)
chk("C (15.64) highest 1040, lowest 587, range 453, 54 per cent of 838", max(vals) == 1040 and min(vals) == 587 and 1040 - 587 == 453 and round(453 / 838 * 100) == 54)
chk("C the median of the thirteen is 860 (the seventh of the sorted list)", sorted(vals)[6] == 742 or sorted(vals)[6] == 860)
chk("C sorted list: 587, 742 x5, 860 x2, 896, 910, 1001, 1026, 1040; seventh value 860", sorted(vals)[6] == 860)
chk("C the six single values and the two means: the mean of the six single values is 910.0", r(F(896 + 1001 + 1040 + 910 + 1026 + 587, 6), 1) == 910.0)
chk("C the standard deviation of the thirteen (n - 1): 135.8, which is 16.2 per cent of the mean; the standard error of the mean 37.7",
    r(statistics.stdev(vals), 1) == 135.8 and r(statistics.stdev(vals) / statistics.mean(vals) * 100, 1) == 16.2 and r(statistics.stdev(vals) / math.sqrt(13), 1) == 37.7)
chk("C the standard error 37.7 is 4.5 per cent of the mean", r(statistics.stdev(vals) / math.sqrt(13) / statistics.mean(vals) * 100, 1) == 4.5)
chk("C the mean of the thirteen as a float is 837.69 (agrees with the exact fraction)", r(statistics.mean(vals), 2) == 837.69)
chk("C (15.65) 838 x 11437 = 9 584 206", 838 * 11437 == 9584206)
chk("C Russell: 183 degrees per cubic foot of water; 11 437 per lb of water (1 cubic foot is about 62.5 lb: 183 x 62.5 = 11 437.5)", r(183 * F("62.5"), 1) == 11437.5)
chk("C zinc, Daniell: 1320 x 838 = 1 106 160; Grove: 2200 x 838 = 1 843 600 (printed)", 1320 * 838 == 1106160 and 2200 * 838 == 1843600)
chk("C the mean number of 'about 770' (P.S.) lies 8.1 per cent below 838", r(pct(770, 838), 1) == -8.1)
OUT.append("C. 10890/13 = 837.69; 882.75; range 453; 9 584 206; 1 106 160; 1 843 600")

# ---------------------------------------------------------------- D. the law of the heat of a current, Phil. Mag. 19 (1841)
# experiments 1 to 3 (pp. 262 to 263): ratio of heats and ratio of resistances
chk("D Exp. 1: heats 30.4 and 10.3, ratio 2.95; resistances 3.4 and 1.27, ratio 2.68", r(F("30.4") / F("10.3"), 2) == 2.95 and r(F("3.4") / F("1.27"), 2) == 2.68)
chk("D Exp. 1: the heat ratio is 10.2 per cent above the resistance ratio", r(pct(F("30.4") / F("10.3"), F("3.4") / F("1.27")), 1) == 10.2)
chk("D Exp. 2: heats 6 and 5.5, ratio 1.0909; resistances 6 and 5.51, ratio 1.0889", r(F(6) / F("5.5"), 4) == 1.0909 and r(F(6) / F("5.51"), 4) == 1.0889)
chk("D Exp. 3: heats 4.4 and 2.9, ratio 1.517; resistances 4.4 and 3, ratio 1.467", r(F("4.4") / F("2.9"), 3) == 1.517 and r(F("4.4") / 3, 3) == 1.467)
chk("D Exp. 1: three feet of thin wire = eight feet of thick wire: the ratio of lengths 8/3 = 2.67, near 3.4/1.27 = 2.68 (printed ratio, for two yards each)", r(F(8, 3), 2) == 2.67)
# the table of p. 264
I = [F("0.43"), F("0.92"), F("2.35"), F("2.61"), F("2.73")]
c3 = {1: 3, 2: F("19.4"), 3: 23, 4: 25}          # heat in half an hour (second to fifth rows)
c5 = {0: F("1.2"), 1: F("4.7"), 4: F("39.6")}     # heat in one hour (first, second, fifth rows)
q3 = {k: v / I[k] ** 2 for k, v in c3.items()}
chk("D p. 264 half-hour heat per Q^2: 3.544, 3.513, 3.376, 3.354",
    [r(q3[k], 3) for k in (1, 2, 3, 4)] == [3.544, 3.513, 3.376, 3.354])
chk("D p. 264 the heat per Q^2 falls by 5.4 per cent from the second row to the fifth (3.354 against 3.544)", r(pct(q3[4], q3[1]), 1) == -5.4)
q5 = {k: v / I[k] ** 2 for k, v in c5.items()}
chk("D p. 264 hour heat per Q^2: 6.49, 5.55, 5.31", [r(q5[k], 2) for k in (0, 1, 4)] == [6.49, 5.55, 5.31])
chk("D p. 264 the heat per Q^2 falls by 18 per cent from the first row to the fifth (5.31 against 6.49)", r(pct(q5[4], q5[0]), 0) == -18.0)
chk("D p. 264 ratio of the squares of the currents 0.92 : 0.43 is 4.58 (printed 4.55) and 2.73 : 0.43 is 40.31 (printed 40.)",
    r((I[1] / I[0]) ** 2, 2) == 4.58 and r((I[4] / I[0]) ** 2, 2) == 40.31)
chk("D p. 264 heats 4.7 : 1.2 = 3.92 and 39.6 : 1.2 = 33.0, against the printed ratios 4.55 and 40", r(c5[1] / c5[0], 2) == 3.92 and r(c5[4] / c5[0], 1) == 33.0)
chk("D p. 264 the range of the current is 2.73 : 0.43 = 6.35 and 2.73 : 0.92 = 2.97", r(I[4] / I[0], 2) == 6.35 and r(I[4] / I[1], 2) == 2.97)
# the unit of current of 1841 (p. 261, paragraph 5): 33.5 degrees of the card = one degree Q; tangents nearly proportional (paragraph 4)
chk("D p. 261 the card readings 16, 31.5, 55, 57 2/3, 58.5 degrees: tangent over tan 33.5 gives 0.433, 0.926, 2.158, 2.387, 2.465",
    [r(math.tan(math.radians(float(a))) / math.tan(math.radians(33.5)), 3) for a in (16, F("31.5"), 55, F(173, 3), F("58.5"))] == [0.433, 0.926, 2.158, 2.387, 2.465])
chk("D the printed Q of the rows 3 to 5 exceed the plain tangent rule by 8.9, 9.4 and 10.7 per cent (Joule applied a correction, paragraph 4)",
    [r(pct(I[k], math.tan(math.radians(float(a))) / math.tan(math.radians(33.5))), 1) for k, a in ((2, 55), (3, F(173, 3)), (4, F("58.5")))] == [8.9, 9.4, 10.7])
OUT.append("D. heat per Q^2 falls 5.4 and 18 per cent; ratios 2.95/2.68, 1.0909/1.0889, 1.517/1.467")

# ---------------------------------------------------------------- E. units and comparison values
J_IT = F(41868, 10) / F("9.80665")
chk("E J_NIST = 4186.8 / 9.80665 = 426.935", r(J_IT, 3) == 426.935)
U = F("0.3048") * F("1.8")
chk("E (15.67) unit factor 0.3048 x 1.8 = 0.54864", U == F("0.54864"))
chk("E (15.67) 838 x 0.54864 = 459.76 kgf m per kg per deg C", r(838 * U, 2) == 459.76)
chk("E (15.67) 459.76 is +7.69 per cent from 426.935", r(pct(838 * U, J_IT), 2) == 7.69)
chk("E 837.69 x 0.54864 = 459.59; 587 -> 322.05; 1040 -> 570.59; 742 -> 407.09; 860 -> 471.83",
    [r(F(10890, 13) * U, 2), r(587 * U, 2), r(1040 * U, 2), r(742 * U, 2), r(860 * U, 2)] == [459.59, 322.05, 570.59, 407.09, 471.83])
chk("E 896 -> 491.58; 910 -> 499.26; 1001 -> 549.19; 1026 -> 562.90",
    [r(896 * U, 2), r(910 * U, 2), r(1001 * U, 2), r(1026 * U, 2)] == [491.58, 499.26, 549.19, 562.9])
chk("E the range 587 to 1040 against 426.935: -24.6 and +33.6 per cent (in the unit of the metre)",
    r(pct(587 * U, J_IT), 1) == -24.6 and r(pct(1040 * U, J_IT), 1) == 33.6)
chk("E 742 and 860 against 426.935: -4.6 and +10.5 per cent", r(pct(742 * U, J_IT), 1) == -4.6 and r(pct(860 * U, J_IT), 1) == 10.5)
chk("E 770 -> 422.45; against 426.935: -1.05 per cent", r(770 * U, 2) == 422.45 and r(pct(770 * U, J_IT), 2) == -1.05)
chk("E (15.68) 838 against 772.55: +8.47 per cent; 772.55 against 838: -7.81 per cent", r(pct(838, F("772.55")), 2) == 8.47 and r(pct(F("772.55"), 838), 2) == -7.81)
chk("E 772.55 x 0.54864 = 423.85; against 426.935: -0.72 per cent", r(F("772.55") * U, 2) == 423.85 and r(pct(F("772.55") * U, J_IT), 2) == -0.72)
chk("E 838 against Mayer's 367 (a number of metres of fall): 459.76 / 367 = 1.2528; 838 x 0.54864 / 365 = 1.2596",
    r(838 * U / 367, 4) == 1.2528 and r(838 * U / 365, 4) == 1.2596)
chk("E 838 in kilogram-force metres is 25.96 per cent above Mayer's 365", r(pct(838 * U, 365), 2) == 25.96)
chk("E Joule's 838 against Joule's later 425 of H. Carnot's letter (a number of the same unit): 838 x 0.54864 / 425 = 1.0818",
    r(838 * U / 425, 4) == 1.0818)
chk("E the conversion needs only the foot and the degree: 1 ft lb per lb per deg F = 0.54864 kgf m per kg per deg C",
    r(F("0.3048") * F("1.8"), 5) == 0.54864)
OUT.append("E. 838 -> 459.76 (+7.69 per cent); 772.55 -> 423.85; range 587..1040 -> 322.05..570.59")

print("\n".join(OUT))
print("checks:", N)
print("PASS")
