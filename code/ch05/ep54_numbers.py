# code/ch05/ep54_numbers.py -- every number printed in ch05/ep54.md (episode 5.4, the sealed tin retort, Mem. 1774 pp. 351-367).
# Data are typed inline from the page images of the memoir (Histoire de l'Academie royale des sciences, annee 1774,
# Memoires pp. 351 to 367; leaf = page + 176) and of Rozier's Journal, Dec. 1774, pp. 448 to 453 (leaf = page + 38).
# Notation of the memoir: "onces . gros . grains", for example "13. 1. 68,87". Decimal comma in the source; decimal point here.
# Exact arithmetic with fractions.Fraction; float only for square roots (marked).
# Run from ROOT:  python -X utf8 code/ch05/ep54_numbers.py      (prints PASS at the end)
import datetime
import math
from datetime import date
from fractions import Fraction as F

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def age(b, d):
    y, m, dd = d.year - b.year, d.month - b.month, d.day - b.day
    if dd < 0:
        m -= 1
        dd += (d.replace(day=1) - datetime.timedelta(days=1)).day
    if m < 0:
        y -= 1
        m += 12
    return y, m, dd


def wd(d):
    return d.strftime("%A")


D = date
GROS, ONCE, LIVRE = 72, 576, 9216


def w(oz, gros, gr):
    """a weight 'oz. gros. gr' of the memoir in grains (poids de marc, 72 grains to the gros, 576 to the once)"""
    return oz * ONCE + gros * GROS + F(str(gr))


# ---------------------------------------------------------------- 1. (5.103) the units, tested by the printed carries
check(w(13, 1, "68.75") + w(13, 1, "69.00") == w(26, 3, "65.75"), "p. 355: 13.1.68,75 + 13.1.69,00 = 26.3.65,75 needs 72 grains to the gros")
check(w(7, 6, "37.50") + w(7, 6, "37.25") == w(15, 5, "2.75"), "p. 359: 7.6.37,50 + 7.6.37,25 = 15.5.2,75")
check(w(20, 6, "61.50") + w(20, 6, "62.12") == w(41, 5, "51.62"), "p. 362: 20.6.61,50 + 20.6.62,12 = 41.5.51,62")


def w60(oz, gros, gr):
    return oz * 8 * 60 + gros * 60 + F(str(gr))


check(w60(13, 1, "68.75") + w60(13, 1, "69.00") != w60(26, 3, "65.75"), "with 60 grains to the gros the sum of p. 355 does not close")
check(w(13, 1, "68.75") + w(13, 1, "69.00") == 2 * w(13, 1, "68.875"), "the half of 26.3.65,75 is 13.1.68,875, printed 68,87 (p. 355)")
check(ONCE == 8 * GROS and LIVRE == 16 * ONCE, "1 once = 8 gros = 576 grains; 1 livre = 16 onces = 9216 grains [assumption]")

# ---------------------------------------------------------------- 2. Experiment 1 (retort of about 43 pouces cubes; journal of 14 Feb. 1774; pp. 354-359)
tin = w(8, 0, 0)
retort1 = w(5, 2, "2.50")
O1_1 = w(13, 2, "2.50")                      # open, before the fire (p. 354)
check(tin + retort1 == O1_1, "p. 354: tin 8.0.0,00 + retort 5.2.2,50 = 13.2.2,50")
W1_1 = w(13, 1, "68.87")                      # sealed before the fire (p. 356)
W2_1 = w(13, 1, "68.60")                      # sealed after the fire, before cooling was complete (p. 357)
O2_1 = w(13, 2, "5.63")                       # after opening (p. 358)
E1 = O1_1 - W1_1
check(E1 == F("5.63"), "p. 356: air driven out by the heat, 0.0.5,63")
u1 = W2_1 - W1_1
check(u1 == F("-0.27"), "p. 357: 'Difference en moins 0,27': W2 - W1 = -0.27")
check(O2_1 - O1_1 == F("3.13"), "p. 358: gain on opening 3,13")
check(O2_1 - W2_1 == F("9.03"), "gain of the sealed vessel on opening, from the sealed-after weight: 9.03")
check(F("3.13") + E1 + F("0.27") == F("9.03"), "(5.105) identity: 9.03 = 3.13 + 5.63 + 0.27")
calx1 = w(0, 1, "37.75")
tin_left1 = w(7, 6, "37.37")
check(tin_left1 + calx1 == w(8, 0, "3.12") and tin_left1 + calx1 - tin == F("3.12"), "p. 359: 7.6.37,37 + 0.1.37,75 = 8.0.3,12; gain 3,12")
dm1 = F("3.12")
check(retort1 + tin_left1 + calx1 == w(13, 2, "5.62") and w(13, 2, "5.62") - O1_1 == dm1, "p. 359 'Preuve': 5.2.2,50 + 7.6.37,37 + 0.1.37,75 = 13.2.5,62; gain 3,12")
check(dm1 - (O2_1 - O1_1) == F("-0.01"), "3,12 is 0,01 below the gain on opening 3,13")
# the printed means are the means of the two pans, to the last digit (ties in both directions)
pans = [("p.355 sealed before, 1st", w(13, 1, "67.0"), w(13, 1, "70.50"), w(13, 1, "68.75")),
        ("p.355 sealed before, 2nd (3 days later)", w(13, 1, "68.00"), w(13, 1, "70.00"), w(13, 1, "69.00")),
        ("p.357 sealed after", w(13, 1, "66.90"), w(13, 1, "70.30"), w(13, 1, "68.60")),
        ("p.358 after opening", w(13, 2, "6.75"), w(13, 2, "4.50"), w(13, 2, "5.63")),
        ("p.359 tin, 1st", w(7, 6, "37.75"), w(7, 6, "37.25"), w(7, 6, "37.50")),
        ("p.359 tin, 2nd", w(7, 6, "37.50"), w(7, 6, "37.00"), w(7, 6, "37.25")),
        ("p.360 retort and tin, open", w(20, 6, "56.00"), w(20, 6, "47.50"), w(20, 6, "51.75")),
        ("p.360 sealed before", w(20, 6, "16.50"), w(20, 6, "17.25"), w(20, 6, "16.88")),
        ("p.361 sealed, hot", w(20, 6, "16.25"), w(20, 6, "15.50"), w(20, 6, "15.88")),
        ("p.361 sealed, next day", w(20, 6, "19.50"), w(20, 6, "17.50"), w(20, 6, "18.50")),
        ("p.362 after opening, 1st", w(20, 6, "62.00"), w(20, 6, "61.00"), w(20, 6, "61.50")),
        ("p.362 after opening, 2nd (next day)", w(20, 6, "63.00"), w(20, 6, "61.25"), w(20, 6, "62.12")),
        ("p.363 fragments of the retort", w(12, 6, "49.75"), w(12, 6, "53.50"), w(12, 6, "51.62"))]
check(len(pans) == 13, "13 printed pairs of pan weighings")
check(all(abs((x + y) / 2 - m) <= F(5, 1000) for _, x, y, m in pans), "each printed mean is the mean of its two pans to within half a unit of the last printed digit")
ties = [(nm, (x + y) / 2, m) for nm, x, y, m in pans if (x + y) / 2 != m]
for nm, ex, m in ties:
    print("   tie: %-40s mean of pans %s grains, printed %s" % (nm, float(ex), float(m)))
check(len(ties) == 5 and sum(1 for _, ex, m in ties if m > ex) == 3, "five of the 13 printed means are ties at the third decimal: three rounded up (5,63; 16,88; 15,88), two down (62,12; 51,62); the mean of the two means 68.875 is printed 68,87 (down)")
check(W2_1 - W1_1 == F("-0.27") and w(13, 1, "68.875") - W2_1 == F("0.275"), "with the unrounded sealed-before weight 68.875 the difference is -0.275")

# ---------------------------------------------------------------- 3. Experiment 2 (retort of about 250 pouces cubes; pp. 360-364)
retort2 = w(12, 6, "51.75")
O1_2 = w(20, 6, "51.75")
check(tin + retort2 == O1_2, "p. 360: retort 12.6.51,75 + tin 8.0.0 = 20.6.51,75")
W1_2 = w(20, 6, "16.88")
W2_hot = w(20, 6, "15.88")
W2_next = w(20, 6, "18.50")
O2_2 = w(20, 6, "61.81")
E2 = O1_2 - W1_2
check(E2 == F("34.87"), "p. 360: difference caused by the air leaving, 34,87")
check(W2_hot - W1_2 == F("-1.00") and W2_next - W1_2 == F("1.62"), "pp. 361: apparent decrease 1,00 (hot); apparent increase 1,62 (next day)")
check(W2_next - W2_hot == F("2.62"), "the same retort hot and next day differs by 2.62 grains")
check(O2_2 - O1_2 == F("10.06"), "p. 362: gain on opening 10,06 (mean of two double weighings 61,50 and 62,12 is 20.6.61,81)")
check((F("61.50") + F("62.12")) / 2 == F("61.81"), "(61,50 + 62,12)/2 = 61,81")
calx2, tin2 = w(2, 7, "2.75"), w(5, 1, "7.25")
check(calx2 + tin2 == w(8, 0, "10.00"), "p. 363: calx 2.7.2,75 + tin 5.1.7,25 = 8.0.10,00")
dm2 = F("10.00")
frag_after = w(12, 6, "51.62")
check(retort2 - frag_after == F("0.13"), "p. 363: fragments weigh 12.6.51,62 against 12.6.51,75 before, 0,13 less (printed 'tres-exactement')")
check(frag_after + calx2 + tin2 == w(20, 6, "61.62") and w(20, 6, "61.62") - O1_2 == F("9.87"), "p. 364 'Preuve': total 20.6.61,62; gain 9,87")
check(dm2 - (retort2 - frag_after) == F("9.87"), "9,87 = 10,00 - 0,13")
check(abs(F("10.06") - dm2) == F("0.06") and abs(F("10.06") - F("9.87")) == F("0.19"), "the three printed gains 10,06, 10,00, 9,87 differ from 10,06 by 0,06 and 0,19")
check((8 * 60 + 45) - (6 * 60 + 15) == 150 and (7 * 60 + 15) - (6 * 60 + 45) == 30, "p. 360-361: heated from 6.15 to 8.45 (150 minutes); tin molten between 6.45 and 7.15")

# ---------------------------------------------------------------- 4. the air in the retorts (pp. 356, 359, 364)
RHO = F("0.48")                                # p. 364, grain per pouce cube; no temperature or pressure printed
check(43 * RHO == F("20.64") and 250 * RHO == 120, "43 x 0.48 = 20.64 ('environ 21'); 250 x 0.48 = 120")
check(120 - F("34.87") == F("85.13"), "p. 364: 120 - 34,87 = 85,13")
check(F(21) - F("5.63") == F("15.37") and F(21) - F(17, 3) == F(46, 3) and 43 * RHO - F("5.63") == F("15.01"),
      "p. 359: 21 - 5 2/3 = 15 1/3 (printed '15 grains 1/3'); 21 - 5.63 = 15.37; 20.64 - 5.63 = 15.01")
check(close(F("5.63") / RHO, 11.729, 0.001) and close(12 * RHO, 5.76, 1e-9), "p. 356: 5,63 grains is 11.73 pouces cubes at 0,48 (printed 'a peu pres douze'; 12 x 0.48 = 5.76)")
check(close(F(12, 43), 0.27907, 1e-5) and close(F(2, 7), 0.28571, 1e-5) and close(F("5.63") / F("20.64"), 0.27277, 1e-5),
      "fraction driven out in Exp. 1: 12/43 = 0.279; 2/7 = 0.286 (printed); 5.63/20.64 = 0.273")
check(close(F("34.87") / 120, 0.29058, 1e-5), "Exp. 2: 34.87/120 = 0.2906 of the air driven out")
f1 = [dm1 / F(46, 3), dm1 / F("15.01"), dm1 / F("15.37")]
check(close(f1[0], 0.2035, 1e-4) and close(f1[1], 0.2079, 1e-4) and close(f1[2], 0.2030, 1e-4), "(5.110) Exp. 1: f = 0.2035 (15 1/3), 0.2079 (15.01), 0.2030 (15.37); printed 'un cinquieme environ'")
f2 = [dm2 / F("85.13"), F("9.87") / F("85.13"), F("10.06") / F("85.13")]
check(close(f2[0], 0.11747, 1e-5) and close(f2[1], 0.11594, 1e-5) and close(f2[2], 0.11817, 1e-5), "Exp. 2: f = 0.1175 (10,00), 0.1159 (9,87), 0.1182 (10,06)")
check(all(F(1, 9) < x < F(1, 8) for x in f2), "Exp. 2: every f lies between 1/9 and 1/8 ('entre un huitieme & un neuvieme')")

# ---------------------------------------------------------------- 5. what (1.104) gives from the weighings
a1 = dm1 - u1
check(a1 == F("3.39"), "(5.107) Exp. 1: a = 3.12 - (-0.27) = 3.39")
check(F("3.13") + F("0.27") == F("3.40"), "with the opening gain 3,13: a = 3.40")
check(abs(u1 - 0) == F("0.27") and abs(u1 - dm1) == F("3.39"), "u is 0.27 from the 'fixation' value 0 and 3.39 from the 'fire matter' value 3.12")
check(close(a1 / F(46, 3), 0.22109, 1e-5), "a / (15 1/3) = 0.221 against the printed 0.2035 (which uses the gain of the metal)")
check(O2_1 - W2_1 - E1 == a1 + F("0.01"), "opening gain minus the air driven out = 3.40 (the same weighings, 0.01 from 3.39)")
for lbl, u2 in (("hot", F("-1.00")), ("next day", F("1.62"))):
    a2 = dm2 - u2
    print("Exp. 2 %s: u = %s, a = %s, a/85.13 = %.4f" % (lbl, u2, a2, float(a2 / F("85.13"))))
check(dm2 + 1 == F("11.00") and dm2 - F("1.62") == F("8.38"), "Exp. 2: a = 11.00 (hot) or 8.38 (next day)")
check(close(F("11.00") / F("85.13"), 0.12922, 1e-5) and close(F("8.38") / F("85.13"), 0.09844, 1e-5), "a/85.13 = 0.1292 (hot) and 0.0984 (next day): the first above 1/8, the second below 1/9")
check(F("11.00") / F("85.13") > F(1, 8) and F("8.38") / F("85.13") < F(1, 9), "both lie outside 'between 1/8 and 1/9'")
check(close(F("10.06") / F("1.62"), 6.21, 0.01) and close(F("3.13") / F("0.27"), 11.59, 0.01), "opening gain over the sealed change: 6.2 (Exp. 2, next day) and 11.6 (Exp. 1)")
# the predictions of the memoir (pp. 352-353) as values of u, and the opening gain each predicts (derived in ep54_sympy.py)
pred_fire_u, pred_fix_u = dm1, F(0)
check(pred_fire_u == F("3.12") and pred_fix_u == 0, "predicted u: 3.12 (fire matter through the glass) and 0 (fixation of enclosed air) for Exp. 1")
check(E1 + pred_fire_u - pred_fire_u == F("5.63") and E1 + dm1 == F("8.75"), "predicted opening gain from the sealed-after weight: 5.63 (fire matter) and 8.75 (fixation)")
check(F("9.03") - F("8.75") == F("0.28") and F("9.03") - F("5.63") == F("3.40"), "observed 9.03 is 0.28 above the fixation value and 3.40 above the fire-matter value")

# ---------------------------------------------------------------- 6. the scatter of the double weighing, method (b)
repeats = [(F("68.75"), F("69.00")), (F("37.50"), F("37.25")), (F("61.50"), F("62.12"))]      # pp. 355, 359, 362
var_dw = sum((x - y) ** 2 / 2 for x, y in repeats) / 3
sd_dw = math.sqrt(float(var_dw))
se_u1 = math.sqrt(float(var_dw) * F(3, 2))
se_u2 = math.sqrt(2 * float(var_dw))
check(close(var_dw, 0.0849, 5e-5), "pooled variance of one double weighing 0.0849 grain squared")
check(close(sd_dw, 0.2914, 1e-4), "(5.112) s_w = 0.2914 grain")
check(close(se_u1, 0.3569, 5e-4) and close(se_u2, 0.4121, 5e-4), "SE(u) = 0.357 (Exp. 1: W1 a mean of two double weighings) and 0.412 (Exp. 2)")
check(close(0.27 / se_u1, 0.757, 0.002) and close((3.12 + 0.27) / se_u1, 9.50, 0.02), "Exp. 1: u lies 0.76 SE from 0 and 9.5 SE from 3.12")
check(close(1.00 / se_u2, 2.43, 0.01) and close(1.62 / se_u2, 3.93, 0.01), "Exp. 2: -1.00 and +1.62 lie 2.43 and 3.93 SE from 0")
check(close((10.00 - 1.62) / se_u2, 20.3, 0.1) and close((10.00 + 1.00) / se_u2, 26.7, 0.1), "Exp. 2: 8.38 and 11.00 below the fire-matter value 10.00 by 20.3 and 26.7 SE")
check(close(2.62 / se_u2, 6.36, 0.01), "Exp. 2: hot against next day, 2.62 grains, is 6.4 SE")
T3 = 3.182446                                                           # Student's t, 0.975 quantile, 3 degrees of freedom [constant]
try:
    from scipy import stats
    check(close(stats.t.ppf(0.975, 3), T3, 1e-5), "t(0.975; 3 d.f.) = 3.1824")
except ImportError:
    print("scipy not available: the constant t(0.975; 3) = 3.1824 is typed")
half1 = T3 * se_u1
check(close(half1, 1.1359, 1e-3) and close(-0.27 - half1, -1.406, 2e-3) and close(-0.27 + half1, 0.866, 2e-3),
      "Exp. 1: 95 per cent interval for u from the three repeats (t, 3 d.f.): -0.27 +- 1.14, that is -1.41 to 0.87")
check((-0.27 - half1) < 0 < (-0.27 + half1) and not ((-0.27 - half1) < 3.12 < (-0.27 + half1)), "the interval holds 0 and does not hold 3.12")

# ---------------------------------------------------------------- 7. the pan differences
diffs = [x - y for _, x, y, _ in pans]
check(min(abs(d) for d in diffs) == F("0.50") and max(abs(d) for d in diffs) == F("8.50"), "(5.113) |pan difference| from 0.50 to 8.50 grains over the 13 pairs")
check(sum(1 for d in diffs if d < 0) == 5 and sum(1 for d in diffs if d > 0) == 8, "the signed difference (pan N.1 minus pan N.2) is negative in 5 pairs and positive in 8")
check(all(abs(d) > F("0.27") for d in diffs), "every |pan difference| exceeds the sealed change 0,27")
rms = math.sqrt(float(sum(d * d for d in diffs) / 13))
check(close(rms, 3.1485, 1e-3) and close(rms / sd_dw, 10.80, 0.05), "RMS of the 13 pan differences 3.15 grains, 10.8 times s_w")
rep_signs = [(diffs[0], diffs[1]), (diffs[4], diffs[5]), (diffs[10], diffs[11])]
check(all((a < 0) == (b < 0) for a, b in rep_signs), "in each of the three repeated loads the two pan differences have the same sign")
# second-order bound of the double weighing under a pure arm inequality (derived in ep54_sympy.py): m - sqrt(m^2 - (d/2)^2) = d^2/(8m) to first order
errs = []
for _, x, y, m in pans:
    mean = (x + y) / 2
    d = x - y
    errs.append(float(mean) - math.sqrt(float(mean) ** 2 - float(d / 2) ** 2))
check(max(errs) < 8e-4 and close(max(errs), 7.5e-4, 5e-5), "under an arm inequality the mean of two pans is above the true load by at most 0.00075 grain (13 pairs)")
big = [x for _, x, y, m in pans if abs(x - y) == F("8.50")][0]
check(big == w(20, 6, "56.00"), "the largest pan difference is the pair of p. 360 (56,00 and 47,50)")

# ---------------------------------------------------------------- 8. the balance (Rozier Dec. 1774 p. 450; Mem. 1774 pp. 354-355)
check(close(F(1, 3 * LIVRE), 3.617e-5, 1e-8) and close(F(1, 4 * LIVRE), 2.713e-5, 1e-8), "1 grain on 3 or 4 livres: 3.6e-5 or 2.7e-5 of the load [assumption: livre = 16 onces]")
check(close(O1_1 / LIVRE, 0.8284, 5e-4) and close(O1_2 / LIVRE, 1.3025, 5e-4), "loads of the open retorts: 0.83 and 1.30 livres")
check(close(F("0.27") / W1_1, 3.539e-5, 1e-8), "0,27 grain on the sealed weight of Exp. 1 is 3.5e-5 of the load")
check(8 * LIVRE // ONCE == 128 and 10 * LIVRE // ONCE == 160, "the balance carries 'huit & dix livres' (p. 355): 8 to 10 livres = 128 to 160 onces")

# ---------------------------------------------------------------- 9. buoyancy of the displaced air (p. 362; the bound is this book's)
check(43 * RHO / 100 == F("0.2064") and 250 * RHO / 100 == F("1.2"), "1 per cent of the air displaced: 0.206 grain (43 pouces cubes) and 1.20 grains (250)")
check(close(F("0.27") / (43 * RHO / 100), 1.308, 1e-3) and close(F("1.00") / (250 * RHO / 100), 0.8333, 1e-3) and close(F("1.62") / (250 * RHO / 100), 1.35, 1e-3),
      "the sealed changes are 1.31 per cent (0,27), 0.83 per cent (-1,00) and 1.35 per cent (+1,62) of the air displaced at the capacity")
check(close(F("2.62") / RHO, 5.4583, 1e-3) and close(F("2.62") / RHO / 250 * 100, 2.1833, 1e-3), "2.62 grains = 5.458 pouces cubes of air = 2.18 per cent of 250 pouces cubes")
RHO_MODERN = 0.4828                                                      # [assumption] dry air at 0 C, grain of the poids de marc and pouce du roi: units.py section 0
check(close(float(RHO) / RHO_MODERN, 0.994, 5e-4), "0,48 is 0.994 times 0.4828 grain per pouce cube (dry air at 0 C) [assumption: units.py section 0]")

# ---------------------------------------------------------------- 10. Boyle, Beccaria, Rozier: the comparison with Boyle (1.100) and the dates
tin8 = 8 * ONCE
g1, g2 = dm1 / tin8, dm2 / tin8
check(close(g1 * 100, 0.06771, 1e-5) and close(g2 * 100, 0.21701, 1e-5), "Lavoisier's gain / tin: 0.0677 per cent (Exp. 1) and 0.2170 per cent (Exp. 2)")
B_LO = F("0.00469")
check(close(B_LO / g2, 2.161, 1e-3) and close(B_LO / g1, 6.927, 1e-3), "Boyle's lowest sealed gain 0.469 per cent is 2.16 times Exp. 2 and 6.93 times Exp. 1")
check(close(g2 / g1, 3.205, 1e-3) and close(dm2 / dm1, 3.205, 1e-3), "Exp. 2 gain is 3.21 times Exp. 1 gain; capacities 250/43 = 5.81")
check(close(F(250, 43), 5.8140, 1e-3), "250/43 = 5.81")
check(close(dm2 / dm1 / (F(250, 43)), 0.5513, 1e-3), "gain ratio over capacity ratio 0.55")
check(close(F("85.13") / F("15.33"), 5.55, 0.01), "air left: 85.13 / 15.33 = 5.55")

check(age(D(1731, 10, 10), D(1774, 11, 12)) == (43, 1, 2), "Cavendish at 12 Nov 1774: 43 y 1 m 2 d")
check(age(D(1743, 8, 26), D(1774, 11, 12)) == (31, 2, 17), "Lavoisier at 12 Nov 1774: 31 y 2 m 17 d")
check(wd(D(1774, 11, 12)) == "Saturday" and wd(D(1774, 11, 11)) == "Friday", "12 Nov 1774 a Saturday; 11 Nov a Friday")
check(wd(D(1774, 2, 14)) == "Monday" and wd(D(1774, 4, 14)) == "Thursday" and wd(D(1774, 12, 12)) == "Monday" and wd(D(1777, 5, 10)) == "Saturday", "14 Feb 1774 Monday; 14 Apr 1774 Thursday; 12 Dec 1774 Monday; 10 May 1777 Saturday")
check((D(1774, 11, 12) - D(1774, 2, 14)).days == 271, "14 Feb to 12 Nov 1774: 271 days")
check((D(1774, 4, 14) - D(1774, 2, 14)).days == 59 and (D(1774, 11, 12) - D(1774, 4, 14)).days == 212, "14 Feb to 14 Apr: 59 days; 14 Apr to 12 Nov: 212 days")
check((D(1774, 12, 12) - D(1774, 11, 12)).days == 30, "12 Nov to 12 Dec 1774: 30 days")
check((D(1777, 5, 10) - D(1774, 11, 12)).days == 910, "12 Nov 1774 to 10 May 1777: 910 days")
check((D(1774, 2, 14) - D(1773, 12, 8)).days == 68, "8 Dec 1773 (commissioners' certificate) to 14 Feb 1774: 68 days")


def easter(y):
    a = y % 19
    b, c = divmod(y, 100)
    dd, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - dd - g + 15) % 30
    i, k = divmod(c, 4)
    l_ = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l_) // 451
    month, day = divmod(h + l_ - 7 * m + 114, 31)
    return date(y, month, day + 1)


check(easter(1774) == D(1774, 4, 3), "Easter 1774 = 3 April 1774")

print("PASS ep54_numbers.py: %d checks" % N)
print("PASS")
