# code/ch05/ep52_numbers.py -- every number printed in episode 5.2 (Cavendish 1766, Parts II and III) that is not a printed number of a source.
# Data are typed inline from EVIDENCE.md REPORT 10.1 (page map pp. 159 to 184; table of all trials, rows 24 to 52) and LEDGER.md (L-C5);
# exact fractions where the source prints fractions. Run from ROOT:  python -X utf8 code/ch05/ep52_numbers.py     (prints PASS at the end)
# Sections: A Tables 1 and 2; B Table 3; C density of fixed air; D weight fractions; E Part III; F the limit of p. 183; G the candle; H dates.
import datetime
import math
from datetime import date
from fractions import Fraction as F

N_CHECKS = 0


FAILS = []


def check(cond, label):
    global N_CHECKS
    if not cond:
        FAILS.append(label)
        print("FAILED: " + label)
    N_CHECKS += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


D = date
OM = 480

# ------------------------------------------------------------------------------------------------ A
section("A. Tables 1 and 2 (5.40), (5.41)")
T1 = [("0.322", "0.374", "0.322", "0.374", "0.626"), ("0.481", "0.485", "0.803", "0.859", "0.141"),
      ("0.082", "0.048", "0.885", "0.907", "0.093"), ("0.145", "0.079", "1.030", "0.986", "0.014")]
T2 = [("0.207", "0.453", "0.207", "0.453", "0.547"), ("0.146", "0.274", "0.353", "0.727", "0.273"),
      ("0.074", "0.103", "0.427", "0.830", "0.170"), ("0.046", "0.030", "0.473", "0.860", "0.140")]


def tab(T):
    return [tuple(F(x) for x in row) for row in T]


def bad(T):
    sw = sa = 0
    out = []
    for i, (we, ae, ww, wa, rem) in enumerate(tab(T)):
        sw += we
        sa += ae
        if sw != ww:
            out.append(("water", i + 1))
        if sa != wa:
            out.append(("air", i + 1))
        if 1 - wa != rem:
            out.append(("rem", i + 1))
    return out


check(bad(T1) == [] and bad(T2) == [], "Tables 1 and 2: 12 sums and 4 remainders each agree")
for name, T in (("Table 1", T1), ("Table 2", T2)):
    print(name, "air/water per row:", [round(float(r[1] / r[0]), 3) for r in tab(T)])
check([round(float(r[1] / r[0]), 2) for r in tab(T1)] == [1.16, 1.01, 0.59, 0.54], "Table 1 ratios 1.16, 1.01, 0.59, 0.54")
check([round(float(r[1] / r[0]), 2) for r in tab(T2)] == [2.19, 1.88, 1.39, 0.65], "Table 2 ratios 2.19, 1.88, 1.39, 0.65")
check(tab(T1)[3][2] == F("1.030") and tab(T1)[3][3] == F("0.986"), "Table 1 ends with 1.030 of water and 0.986 of air")
# the precision statement: 3 or 4 thousandths of the bulk; each printed entry has three decimals
# the first portion of water of Table 1 (0.322) took 0.374 of the air: the relative size of the estimate
print("0.0035 / 0.374 = %.4f ; 0.0035 / 0.048 = %.4f ; 0.0035 / 0.079 = %.4f" % (0.0035 / 0.374, 0.0035 / 0.048, 0.0035 / 0.079))
check(close(0.0035 / 0.048, 0.0729, 5e-5) and close(0.0035 / 0.374, 0.00936, 5e-5), "the relative size of 0.0035 on 0.374 and on 0.048")
# the second portion: the ratio of the ratio of the first to the last row
check(close(F("0.374") / F("0.322") / (F("0.079") / F("0.145")), 2.1319, 5e-4), "Table 1: the first ratio is 2.13 times the last")
check(close(F("0.453") / F("0.207") / (F("0.030") / F("0.046")), 3.3558, 5e-4), "Table 2: the first ratio is 3.36 times the last")
# the thermometers: 55 and 46 degrees

# ------------------------------------------------------------------------------------------------ B
section("B. Table 3 (5.42)")
T3s = [(375, 517, 375, 517, 483), (143, 164, 518, 681, 319), (153, 164, 673, 845, 154), (82, 103, 755, 948, 52)]
T3m = [(391, 473, 391, 473, 527), (143, 133, 534, 606, 394), (284, 115, 818, 811, 189), (194, 80, 1012, 891, 109)]


def bad3(T):
    sw = sa = 0
    out = []
    for i, (we, ae, ww, wa, rem) in enumerate(T):
        sw += we
        sa += ae
        if sw != ww:
            out.append(("whole water", i + 1, sw, ww))
        if sa != wa:
            out.append(("whole air", i + 1, sa, wa))
        if 1000 - wa != rem:
            out.append(("remaining", i + 1, 1000 - wa, rem))
    return out


bs, bm = bad3(T3s), bad3(T3m)
print("sugar:", bs)
print("marble:", bm)
check(bs == [("whole water", 3, 671, 673), ("remaining", 3, 155, 154), ("whole water", 4, 753, 755)], "sugar block: 671 and 753 against 673 and 755; remaining 155 against 154")
check(bm == [("whole air", 3, 721, 811), ("whole air", 4, 801, 891)], "marble block: 721 and 801 against 811 and 891")
check(811 - 721 == 90 and 891 - 801 == 90, "both marble entries are 90 above the sums")
check(721 - 473 - 133 == 115 and 811 - 473 - 133 == 205, "the third 'each time' entry would be 205 for 811, and is 115 for 721")
check(287 - 52 == 235 and 194 - 109 == 85, "air remitted: 235 and 85 per 1000")

# ------------------------------------------------------------------------------------------------ C
section("C. The density of fixed air (5.43), (5.44), and the air of the sugar (5.53)")


def bl(V, d, db):
    wa = F(V) / d
    wg = wa - db
    return wa, wg, F(V) / wg, wa / wg


wa, wg, N, Nc = bl(100 * OM, F(800), F(-34))
check(wa == 60 and wg == 94 and close(N, 510.64, 0.005) and close(1 / Nc, 1.5667, 5e-5), "fixed air: w_a 60, w_g 94, N 510.64, 1/N_c 1.5667")
check(close(F(800, 511), 1.5656, 5e-5), "800/511 = 1.5656")
check(close(F(563, 511), 1.1018, 5e-5), "563/511 = 1.102")
M_AIR, M_CO2 = F("28.9647"), F("44.01")
check(close(M_CO2 / M_AIR, 1.5194, 5e-5) and close(F(94, 60) / (M_CO2 / M_AIR), 1.0313, 5e-4), "modern 1.519; Cavendish is 1.031 times it [assumption]")
check(close(F(94, 60) - M_CO2 / M_AIR, 0.0473, 5e-4), "difference 0.047")
# sugar air
d62 = F(800) * F(119, 4) / F(59, 2) * (1 + F(12, 500))
wa_s, wg_s, N_s, Nc_s = bl(102 * OM, d62, F(-233, 8))
print("sugar air: d_a = %.2f  w_a = %.3f  w_g = %.3f  N = %.2f  1/N_c = %.4f" % (float(d62), float(wa_s), float(wg_s), float(N_s), float(1 / Nc_s)))
check(102 * OM == 48960 and close(d62, 826.1424, 5e-4), "102 ounce measures = 48 960 gm; d_a = 826.14")
check(close(wa_s, 59.2634, 5e-4) and close(wg_s, 88.3884, 5e-4) and close(N_s, 553.92, 0.005), "sugar air 59.263 + 29.125 = 88.388; N = 553.92")
check(close(1 / Nc_s, 1.4915, 5e-5), "1/N_c = 1.4915 at d_a = 826.14")
check(close(F(554, 511), 1.0841, 5e-5) and close(F(554, 563), 0.9840, 5e-5), "554 against 511 and against 563")
# sensitivity (5.6): one grain of Delta_b moves N by 1/w_g
check(close(1 / F(94), 0.010638, 5e-7), "one grain of Delta_b moves N by 1/94 = 1.06 per cent")
check(close(F("94") / 60 * 800, 1253.33, 0.005), "94/60 x 800 = 1253.3: N is 800 over 1.5667 = 510.6")

# ------------------------------------------------------------------------------------------------ D
section("D. Weight fractions (5.45) to (5.51)")
marble_G = F(251, 2) + F(7, 4)
check(marble_G == F(509, 4), "125 1/2 + 1 3/4 = 127 1/4")
chi_m = marble_G / F(623, 2)
check(close(chi_m, 0.40851, 5e-6), "127.25 / 311.5 = 0.40851")
exc = F(2700) * (F(1, 511) - F(1, 800))
check(close(exc, 1.9088, 5e-5), "2700 (1/511 - 1/800) = 1.9088")
chi_m2 = (F(251, 2) + exc) / F(623, 2)
check(close(chi_m2, 0.40902, 5e-6), "with the computed excess: 0.40902")
print("marble: %.5f ; %.5f ; printed 0.407 and 0.408 ; mean 0.4075" % (float(chi_m), float(chi_m2)))
check(close(chi_m - F("0.407"), 0.00151, 5e-6) and close(chi_m - F("0.408"), 0.00051, 5e-6), "0.4085 is 1.5 and 0.5 per 1000 above 0.407 and 0.408")
check(close(chi_m2 - F("0.408"), 0.00102, 5e-6), "with the computed excess 1.0 per 1000 above 0.408")
# marble: sd of the two printed fractions
sdm = math.sqrt(((0.407 - 0.4075) ** 2 + (0.408 - 0.4075) ** 2) / 1)
check(close(sdm, 0.000707, 5e-7), "SD of 0.407 and 0.408 is 0.00071")
# the effect of 1 3/4 against 1.909 on the fraction
check(close((exc - F(7, 4)) / F(623, 2), 0.000510, 5e-7), "1.909 against 1 3/4 moves the fraction by 0.00051")
# moisture
exc_c = F(1160) * (F(1, 511) - F(1, 800))
check(close(exc_c, 0.8201, 5e-5) and F(7, 4) - F(3, 4) == 1 and close(F(7, 4) - exc_c, 0.9299, 5e-5), "cylinder: excess 0.820; moisture 0.930 (printed 1)")
check(close(F(1) / marble_G, 0.0078585, 5e-8), "1/127.25")
check(close(F(1, 125), 0.008, 1e-12) and close(F(1, 127), 0.0078740, 5e-8), "1/125 and 1/127")
check(close(F(1, 127) / F(1, 125) - 1, -0.0157, 5e-5), "the two readings of the denominator differ by 1.6 per cent")
# sal ammoniac
check(close(F(134, 254), 0.52756, 5e-6) and F(528 + 538, 2) == 533 and F(1680 + 1643, 2) == F(3323, 2), "sal ammoniac 0.5276; 533; 1661.5")
check(close(F(1661) * F("0.533"), 885.313, 5e-4) and close(F(885) / F("407.5"), 2.1718, 5e-5) and close(F(1661) * F("0.533") / F("407.5"), 2.1725, 5e-5), "885.3; 885/407.5 = 2.1718; exact product 2.1725")
check(close(F("0.533") * 1661 / 1000, 0.8853, 5e-5), "1661 grains of the salt hold 885.3 grains of air against marble's 407.5 per 1000")
# pearl ashes
check(close(F("8.5") * F("0.4075"), 3.4638, 5e-5) and F(90) + F(7, 2) == F(187, 2) and close(F(187, 2) / F("328.25"), 0.28484, 5e-6), "pearl ashes: 3.46; 93.5; 0.28484")
check(close(F("0.2855") * 1558 / F("407.5"), 1.0916, 5e-5), "pearl ashes against marble: 1.0916")
check(close(F("90") + F("8.5") * F("0.4075"), 93.46375, 5e-5) and close(F("93.46375") / F("328.25"), 0.28473, 5e-6), "with 3.46 in place of 3 1/2: 93.46 and 0.28474")
# crystals
check(close(F("0.423") * 2035 / F("407.5"), 2.1124, 5e-5), "crystals: 2.1124 (printed 211)")
# the four against marble in one line
print("air per unit of acid against marble: sal ammoniac 2.17, pearl ashes 1.09, crystals 2.11")
# excess weight
check(close(F(2700) * (F(1, 511) - F(1, 800)) - F(7, 4), 0.1588, 5e-5), "1.909 less 1 3/4 = 0.159 grain")
# summary: 4 fractions
print("fractions: marble %.4f (0.407, 0.408), sal ammoniac %.4f (0.528, 0.538), pearl ashes %.4f (0.284, 0.287), crystals 0.423" % (float(chi_m), 134 / 254, 93.5 / 328.25))
check(close(F("0.287") - F("0.284"), 0.003, 1e-12) and close(F("0.538") - F("0.528"), 0.010, 1e-12), "differences of the printed pairs: 0.003 and 0.010")
check(close(F(2700) / 480, 5.625, 1e-12) and close(F(1160) / 480, 2.4167, 5e-5), "2700 gm = 5.6 ounce measures; 1160 gm = 2.4")

# ------------------------------------------------------------------------------------------------ E
section("E. Part III (5.53) to (5.56)")
check(close(F(931) * (1 - F("0.228")), 718.732, 5e-4), "931 x 0.772 = 718.73")
check(close(F(931) * (1 - F("0.232")), 715.008, 5e-4), "931 x 0.768 = 715.01")
check(close(F(412, 715), 0.57622, 5e-6) and close(F(412) / F("718.732"), 0.57323, 5e-6), "412/715 = 0.5762; 412/718.73 = 0.5732")
check(close(F(931) * F(13, 2), 6051.5, 1e-9), "6 1/2 times 931 grains of water = 6051.5 grains")
check(F(931) + F("6051.5") + 100 == F("7082.5"), "sugar, water and yeast: 7082.5 grains")
check(close(F(412) / F("7082.5"), 0.058172, 5e-7), "the loss is 5.82 per cent of the charge")
check(close(F(412, 931), 0.44253, 5e-6), "412/931 = 0.4425 of the moist sugar")
# G with the correction (5.8) at d_a = 800 and N = 554
G_s = F(412) + F(1920) * (F(1, 554) - F(1, 800))
check(close(G_s, 413.0657, 5e-4) and close((G_s - 412) / 412, 0.0025868, 5e-7), "G = 413.07; 0.26 per cent above 412")
G_s2 = F(412) + F(1920) * (F(1, 554) - 1 / d62)
print("G with d_a = 800: %.3f ; with d_a = 826.14: %.3f" % (float(G_s), float(G_s2)))
check(close(G_s2, 413.1417, 5e-4) and close((G_s2 - 412) / 412, 0.0027712, 5e-7), "G = 413.14 with d_a = 826.14; 0.28 per cent above 412")
# apple juice
check(close(F(7060, 7), 1008.571, 5e-4) and close(F(384, 1009), 0.38057, 5e-6) and close(F(384) / F("1008.571"), 0.38074, 5e-6), "apple juice: 1008.57; 0.3806; 0.3807")
# gravy
check(6280 - 1100 == 5180 and close(F(5180, 1100), 4.7091, 5e-5), "6280 - 1100 = 5180; 5180/1100 = 4.709")
check(close(F(109) * F("4.7") / F("5.7"), 89.877, 5e-4) and close(F(297) * F("4.7") / F("5.7"), 244.895, 5e-4) and close(F(5500) * F("4.7") / F("5.7"), 4535.088, 5e-3), "gravy mixtures 89.88, 244.89, 4535.09")
check(109 + 301 == 410 and 297 + 113 == 410, "both phials hold 410 grain measures")
check(close(F(4540, 7840), 0.57908, 5e-6) and close(F(4540, 800), 5.675, 5e-4), "4540/7840 = 0.579; 4540/800 = 5.675")
exp_gut = F(5500, 800) - (F(4540, 7840) + F(960, 800))
print("expected gain of the gut for the zinc air: %.4f ; printed 4 3/4 ; difference %.4f ; %.2f per cent" % (float(exp_gut), float(exp_gut - F(19, 4)), float(100 * (exp_gut - F(19, 4)) / exp_gut)))
check(close(exp_gut, 5.0959, 5e-5) and close(exp_gut - F(19, 4), 0.3459, 5e-5) and close((exp_gut - F(19, 4)) / exp_gut, 0.06788, 5e-5), "expected gain 5.096; 0.346 above the printed 4 3/4; 6.8 per cent")
# the gravy air in the gut: at the same density as the zinc air the gain would be the same (4.75); printed 4 1/2:
check(close(F(19, 4) - F(9, 2), 0.25, 1e-12) and close(F(1, 4) / F(19, 4), 0.05263, 5e-6), "4 3/4 - 4 1/2 = 1/4 grain = 5.3 per cent of 4 3/4")
# the weight of the inflammable air of the gravy by the volumes: 5180 gm at 7840
w_inf = F(5180, 7840)
w_inf8 = F(5180, 8760)
print("weight of 5180 gm at 7840: %.4f ; at 8760: %.4f" % (float(w_inf), float(w_inf8)))
check(close(w_inf, 0.66071, 5e-6) and close(w_inf8, 0.59132, 5e-6), "5180/7840 = 0.661; 5180/8760 = 0.591")
check(5500 - 960 == 4540 and 4540 + 960 == 5500, "5500 = 4540 + 960")

# ------------------------------------------------------------------------------------------------ F
section("F. The limit of p. 183 (5.57)")
check(F(23, 2) - 1 == F(21, 2), "11 1/2 - 1 = 10 1/2")
check(close(F(23, 2) - w_inf, 10.8393, 5e-5), "11.5 less 0.661 = 10.839")
check(close(F(23, 2) / 7640, 0.0015052, 5e-7) and close(F(21, 2) / F(23, 2), 0.91304, 5e-6), "11.5/7640 = 0.15 per cent; 10.5 is 91.3 per cent of the loss")
check(close(F(23, 2) / 163, 0.070552, 5e-6), "the loss is 7.06 per cent of the solid matter")
check(close(F(100, 1920), 0.052083, 5e-7), "raw meat: 100 grains of 1920 = 5.2 per cent")
check(close(F(23, 2) / w_inf, 17.4, 0.05), "the loss is 17.4 times the weight of the inflammable air by the volume")

# ------------------------------------------------------------------------------------------------ G
section("G. The candle (5.52)")

check(close(F(6, 55), 0.109091, 5e-7) and F(55, 6) == F(9) + F(1, 6), "6/55 = 0.1091 = 1/(9 1/6)")
check(close(F(80 - 51, 1), 29, 1e-12) and close(F(51 - 23, 1), 28, 1e-12) and close(F(23 - 11, 1), 12, 1e-12), "the time falls by 29, 28 and 12 seconds in the three steps")
check(close(F(1, 20), 0.05, 1e-12) and close(F(3, 40), 0.075, 1e-12) and close(F(1, 10), 0.1, 1e-12), "fractions 0.05, 0.075, 0.10")
check(close(F(1, 20) * 190, 9.5, 1e-12) and close(F(1, 10) * 190, 19.0, 1e-12) and close(F(6, 55) * 190, 20.727, 5e-4), "fixed air in the receiver: 9.5, 19.0, 20.73 ounce measures")
check(close(F(1, 9) * 100, 11.11, 5e-3), "near 1/9 of the bulk is 11.1 per cent")
# air from sugar candle: 15 s at 1/10 against 72 s with common air; 11 s against 80 s for fixed air from marble
check(close(F(15, 72), 0.20833, 5e-6) and close(F(11, 80), 0.1375, 5e-6), "15/72 = 0.208 (sugar air); 11/80 = 0.1375 (marble air)")

# ------------------------------------------------------------------------------------------------ H
section("H. Dates")
b = D(1731, 10, 10)


def age(b_, d_):
    y = d_.year - b_.year
    m = d_.month - b_.month
    dd = d_.day - b_.day
    if dd < 0:
        m -= 1
        dd += (d_.replace(day=1) - datetime.timedelta(days=1)).day
    if m < 0:
        y -= 1
        m += 12
    return y, m, dd


check(age(b, D(1766, 11, 6)) == (35, 0, 27) and age(b, D(1766, 11, 13)) == (35, 1, 3), "ages at 6 and 13 Nov 1766")
check(D(1766, 11, 6).strftime("%A") == "Thursday" and D(1766, 11, 13).strftime("%A") == "Thursday", "both Thursdays")
check(1766 - 1756 == 10, "Black's treatise of 1756 (not dated on p. 141) is ten years before the paper")
check((D(1766, 11, 13) - D(1766, 5, 29)).days == 168, "29 May to 13 Nov. 1766 = 168 days")
check(1774 - 1766 == 8, "eight years from the paper to the Opuscules")

# ------------------------------------------------------------------------------------------------ I
section("I. Numbers of the prose")
check(close(F(0.0035) / F("0.048"), 0.0729, 5e-5) and close(F(0.0035) / F("0.079"), 0.0443, 5e-5), "bound 0.0035 on 0.048 is 7.3 per cent; on 0.079 it is 4.4 per cent")
check(close(F("90") + F("8.5") * F("0.4075"), 93.4638, 5e-4) and close((90 + F("8.5") * F("0.4075")) / F("328.25"), 0.28473, 5e-6), "pearl ashes: 8.5 x 0.4075 = 3.46; air 93.46; chi 0.2847")
check(close(F(60, 94), 0.6383, 5e-5), "N_c of fixed air 60/94 = 0.638")
wg850 = F(48000, 850) + 34
check(close(F(48000) / wg850, 530.559, 5e-3) and close((F(48000) / wg850) / N, 1.0390, 5e-4), "d_a = 850: N = 530.55 (530.56 exact); factor 1.039 over 510.64")
check(close(F("1.75") / (F(1, 511) - F(1, 800)), 2475.4, 0.1), "the printed 1 3/4 corresponds to an empty space of 2475 gm at N = 511")
check(close(F(23, 2) - F(2700, 1) * 0 - F("0.6607"), 10.8393, 5e-5), "11.5 - 0.6607 = 10.84")
check(close(F("125.5") + F("1.75"), 127.25, 1e-12), "125.5 + 1.75 = 127.25")

assert not FAILS, FAILS
print("\nep52_numbers.py: %d checks" % N_CHECKS)
print("PASS")
