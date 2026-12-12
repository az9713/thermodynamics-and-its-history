# code/ch03/ep36_numbers.py -- every number printed in ch03/ep36.md (Black 1756, Cullen 1756, dates of the Black-Cullen documents).
# Weights are typed from the page images of Black 1756 pp. 172-179, 194-195 (essaysobservatio00phil, leaf = page + 22).
# Units: 1 oz = 8 dr = 480 gr; 1 dr = 3 scr = 60 gr; 1 scr = 20 gr  [assumption: the paper does not define them; the sums of p. 177 close].
# Run from ROOT:  python -X utf8 code/ch03/ep36_numbers.py     (prints PASS)
import datetime
from fractions import Fraction as F

N = 0


def check(c, label):
    global N
    assert c, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def gr(oz=0, dr=0, scr=0, g=0):
    return ((oz * 8 + dr) * 3 + scr) * 20 + g


pt = lambda x: float(x) * 100          # fraction to percent points
section = lambda t: print("\n== " + t + " ==")

section("§U Units")
check(gr(oz=1) == 480 and gr(dr=1) == 60 and gr(scr=1) == 20, "1 oz = 480 gr, 1 dr = 60 gr, 1 scr = 20 gr")
check(gr(oz=2, dr=2) == 1080 and gr(oz=2, dr=4, g=15) == 1215 and gr(dr=2, scr=2, g=3) == 163, "p. 177: 1080, 1215, 163 gr")
check(1080 + 163 - 1215 == 28 == gr(scr=1, g=8), "p. 177: 1080 + 163 - 1215 = 28 gr = 1 scr 8 gr")
# the weights of the fixed alkaline salt and the magnesia are in the same units as the flask: 2 dr = 120 gr
check(gr(dr=2) == 120, "2 dr = 120 gr")

section("§F The fire (pp. 172-176)")
W = {}
W["1 oz"] = (gr(oz=1), gr(dr=3, scr=1))                    # p. 172: 3 dr 1 scr
W["3 oz"] = (gr(oz=3), gr(oz=1, dr=3, g=30))               # p. 174: 1 oz 3 dr 30 gr
W["2 dr"] = (gr(dr=2), gr(scr=2, g=12))                    # p. 175: 2 scr 12 gr
for k, (w0, w1) in W.items():
    print("%s: %d gr -> %d gr; lost %d gr = %s = %.2f percent" % (k, w0, w1, w0 - w1, F(w0 - w1, w0), pt(F(w0 - w1, w0))))
check(W["1 oz"] == (480, 200) and F(480 - 200, 480) == F(7, 12), "1 oz: 480 -> 200 gr; lost 280 gr = 7/12")
check(W["3 oz"] == (1440, 690) and F(1440 - 690, 1440) == F(25, 48) and 1440 - 690 == 750, "3 oz: 1440 -> 690 gr; lost 750 gr = 25/48")
check(W["2 dr"] == (120, 52) and F(120 - 52, 120) == F(17, 30) and 120 - 52 == 68, "2 dr: 120 -> 52 gr; lost 68 gr = 17/30")
check(F(25, 48) > F(1, 2) and round(pt(F(25, 48)), 2) == 52.08 and round(pt(F(17, 30)), 2) == 56.67 and round(pt(F(7, 12)), 2) == 58.33, "25/48 > 1/2; 52.08, 56.67, 58.33 percent")
# p. 173: 1 dr of the calcined magnesia digested with 1 oz of water gained 10 gr (no effervescence)
check(gr(dr=1) == 60, "1 dr = 60 gr")
# distillation of 3 oz: 5 dr of a whitish water
check(gr(dr=5) == 300 and F(300, 1440) == F(5, 24) and round(pt(F(300, 1440)), 1) == 20.8, "distillate 5 dr = 300 gr = 5/24 = 20.8 percent of 3 oz")
check(750 - 300 == 450 and F(450, 1440) == F(5, 16) and F(450, 300) == F(3, 2), "the rest of the loss: 450 gr = 5/16 of the sample; 3/2 of the water")
# recovery (p. 176)
rec = gr(dr=1, g=50)
check(rec == 110 and 120 - rec == 10, "p. 176: 1 dr 50 gr = 110 gr; 10 gr short of 120")
check(rec - 52 == 58 and 120 - 52 == 68 and F(58, 68) == F(29, 34) and round(float(F(58, 68)), 3) == 0.853, "p. 176: the gain 58 gr is 29/34 = 0.853 of the loss 68 gr")

section("§A The Florentine flask and the acid (pp. 177-179)")
# p. 177: 2 dr of a pure fixed alkaline salt, 1 oz of water, flask: 2 oz 2 dr; acid added 2 dr 2 scr 3 gr; after 2 oz 4 dr 15 gr
check(F(28, 120) == F(7, 30) and round(pt(F(28, 120)), 2) == 23.33, "alkali: 28/120 = 7/30 = 23.33 percent of the salt")
# p. 178: magnesia 2 dr; acid 4 dr 1 scr 7 gr; lost 1 scr 16 gr. Calcined (2 scr 12 gr): acid 4 dr 1 scr 2 gr; no loss
a_unc, a_cal = gr(dr=4, scr=1, g=7), gr(dr=4, scr=1, g=2)
check((a_unc, a_cal) == (267, 262) and gr(scr=1, g=16) == 36, "p. 178: 267 gr and 262 gr of acid; the loss 36 gr")
check(F(36, 120) == F(3, 10) and F(68 - 36, 120) == F(4, 15) and 68 - 36 == 32, "3/10; fire minus acid = 32 gr = 4/15")
print("262/267 = %.4f; difference %d gr = %.2f percent of 267" % (262 / 267, 267 - 262, pt(F(5, 267))))
check(round(262 / 267, 3) == 0.981 and 267 - 262 == 5, "262/267 = 0.981; 5 gr less acid")
# chalk (p. 194): 2 dr chalk, spirit of salt 7 dr 1 gr; lost 2 scr 8 gr; quick-lime (p. 195): 2 scr 12 gr lost in the fire; acid 6 dr 2 scr 14 gr; no loss
ch_a, ql_a = gr(dr=7, g=1), gr(dr=6, scr=2, g=14)
check((ch_a, ql_a) == (421, 414) and gr(scr=2, g=8) == 48 and F(48, 120) == F(2, 5), "chalk: 421 gr of acid; lost 48 gr = 2/5")
check(gr(scr=2, g=12) == 52 and F(52, 120) == F(13, 30) and 120 - 52 == 68 == gr(dr=1, g=8), "quick-lime: lost 52 gr = 13/30; weighs 1 dr 8 gr = 68 gr")
print("414/421 = %.4f; difference %d gr" % (414 / 421, 421 - 414))
check(round(414 / 421, 3) == 0.983 and 421 - 414 == 7, "414/421 = 0.983; 7 gr less acid")
check(F(52, 120) < F(1, 2) and round(pt(F(13, 30)), 2) == 43.33 and round(pt(F(2, 5)), 2) == 40.0, "13/30 = 43.33 percent; 2/5 = 40 percent")

section("§D Method (d): bound of each fraction")
# the initial weight is a portion taken (nominal, exact [assumption]); the final weight has half of its last printed unit as bound
bounds = {"1 oz": F(10, 480), "3 oz": F(1, 2) / 1440, "2 dr": F(1, 2) / 120}
for k, b in bounds.items():
    w0, w1 = W[k]
    L = F(w0 - w1, w0)
    print("%s: loss %.2f percent, bound +- %.2f points: %.2f to %.2f" % (k, pt(L), pt(b), pt(L - b), pt(L + b)))
check(round(pt(bounds["1 oz"]), 2) == 2.08 and round(pt(bounds["3 oz"]), 2) == 0.03 and round(pt(bounds["2 dr"]), 2) == 0.42, "bounds 2.08, 0.03, 0.42 points")

section("§M Modern comparison [assumption: IUPAC atomic weights Mg 24.305, Ca 40.078, C 12.011, O 15.999, H 1.008, K 39.0983]")
MG, CC, OO, HH, CA, KK = F("24.305"), F("12.011"), F("15.999"), F("1.008"), F("40.078"), F("39.0983")
CO2, H2O, MGO = CC + 2 * OO, 2 * HH + OO, MG + OO
MGCO3, CACO3, K2CO3 = MG + CC + 3 * OO, CA + CC + 3 * OO, 2 * KK + CC + 3 * OO
Mh = lambda nw: 4 * MGCO3 + (MG + 2 * (OO + HH)) + nw * H2O      # 4 MgCO3 . Mg(OH)2 . nw H2O
loss_h = lambda nw: 1 - 5 * MGO / Mh(nw)
print("M(MgCO3) = %.3f; M(CO2) = %.3f; M(4MgCO3.Mg(OH)2.4H2O) = %.2f; with 5H2O = %.2f" % (MGCO3, CO2, Mh(4), Mh(5)))
check(close(MGCO3, 84.313, 0.001) and close(CO2, 44.009, 0.001) and close(H2O, 18.015, 0.001), "M(MgCO3) 84.313; CO2 44.009; H2O 18.015")
check(round(pt(CO2 / MGCO3), 2) == 52.20 and round(pt(loss_h(4)), 2) == 56.91 and round(pt(loss_h(5)), 2) == 58.50, "52.20, 56.91, 58.50 percent")
check(round(pt(4 * CO2 / Mh(4)), 2) == 37.64 and round(pt(5 * H2O / Mh(4)), 2) == 19.26, "tetrahydrate: CO2 37.64, water 19.26 percent")
check(round(pt(4 * CO2 / Mh(5)), 2) == 36.25 and round(pt(6 * H2O / Mh(5)), 2) == 22.26, "pentahydrate: CO2 36.25, water 22.26 percent")
check(round(pt(CO2 / CACO3), 2) == 43.97, "CaCO3: CO2 43.97 percent")
d = lambda a, b: round(pt(a - b), 2)
check(d(F(25, 48), CO2 / MGCO3) == -0.11 and d(F(17, 30), loss_h(4)) == -0.24 and d(F(7, 12), loss_h(5)) == -0.17, "-0.11, -0.24, -0.17")
check(d(F(7, 12), loss_h(4)) == 1.43 and d(F(17, 30), loss_h(5)) == -1.84 and d(F(25, 48), loss_h(4)) == -4.82, "+1.43, -1.84, -4.82")
check(round(pt(F(13, 30) - CO2 / CACO3), 2) == -0.64, "chalk in the fire: 43.33 against 43.97: -0.64 point")
# which modern values lie inside the bound of each fire experiment
cand = {"MgCO3": CO2 / MGCO3, "tetrahydrate": loss_h(4), "pentahydrate": loss_h(5)}
inside = {k: [n for n, v in cand.items() if abs(F(W[k][0] - W[k][1], W[k][0]) - v) <= bounds[k]] for k in W}
print("inside the bound:", inside)
check(inside == {"1 oz": ["tetrahydrate", "pentahydrate"], "3 oz": [], "2 dr": ["tetrahydrate"]}, "1 oz: tetra and penta; 3 oz: none; 2 dr: tetra only")
check(d(F(25, 48), CO2 / MGCO3) == -0.11 and abs(F(25, 48) - CO2 / MGCO3) > bounds["3 oz"], "the 3 oz loss is 0.11 point from MgCO3: more than its bound 0.03 point (and the run was incomplete, p. 174)")
# grams in 120 gr (2 dr) of magnesia, per formula
g120 = lambda x: float(120 * x)
print("in 120 gr: tetra CO2 %.1f gr, water %.1f gr, loss %.1f gr; penta CO2 %.1f, water %.1f, loss %.1f; MgCO3 loss %.1f" % (
    g120(4 * CO2 / Mh(4)), g120(5 * H2O / Mh(4)), g120(loss_h(4)), g120(4 * CO2 / Mh(5)), g120(6 * H2O / Mh(5)), g120(loss_h(5)), g120(CO2 / MGCO3)))
check(round(g120(4 * CO2 / Mh(4)), 1) == 45.2 and round(g120(5 * H2O / Mh(4)), 1) == 23.1 and round(g120(loss_h(4)), 1) == 68.3, "tetra: CO2 45.2, water 23.1, loss 68.3 gr")
check(round(pt(F(30, 100)), 0) == 30 and round(pt(4 * CO2 / Mh(4)) - 30, 2) == 7.64 and round(float(120 * (4 * CO2 / Mh(4)) - 36), 1) == 9.2, "acid: Black 30 percent against 37.64; 7.64 points; 9.2 gr of 120")
# the alkali: if the salt were K2CO3 [assumption]
print("K2CO3: M = %.3f; CO2 %.2f percent; of 120 gr: %.1f gr; found 28 gr = %.1f percent of that" % (K2CO3, pt(CO2 / K2CO3), g120(CO2 / K2CO3), 100 * 28 / g120(CO2 / K2CO3)))
check(round(pt(CO2 / K2CO3), 2) == 31.84 and round(g120(CO2 / K2CO3), 1) == 38.2 and round(100 * 28 / g120(CO2 / K2CO3), 1) == 73.3, "K2CO3: CO2 31.84 percent; 38.2 gr of 120; 28 gr is 73.3 percent of it")

section("§S Method (d): printed losses and sums")
check(F(1, 2) * 2 == 1 and 267 - 262 > 1, "acid 267 against 262: difference 5 gr exceeds the bound +-1 gr of the two weights")
r_lo, r_hi = F(2615, 10) / F(2675, 10), F(2625, 10) / F(2665, 10)
check(round(float(r_lo), 4) == 0.9776 and round(float(r_hi), 4) == 0.9850, "262/267 lies between 0.9776 and 0.9850")
check(round(float(F(4145, 10) / F(4215, 10)), 3) == 0.983 and 421 - 414 > 1, "chalk: 414/421: difference 7 gr exceeds +-1 gr")
check(F(10) - F(1, 2) == F(19, 2), "recovery: the 10 gr shortfall exceeds the (d) bound 1/2 gr of the 110 gr by 9.5 gr")
check(1080 + 163 == 1243 and F(10, 120) == F(1, 12) and round(10 / 68, 3) == 0.147 and round(pt(F(1, 12)), 1) == 8.3, "flask: 1243 gr before; 10 gr is 1/12 = 8.3 percent of 120 and 0.147 of 68")
# strict (d) on the flask total printed in drams
check(gr(dr=1) / 2 == 30, "strict (d): '2 oz 2 dr' has the dram as its last printed unit: +-30 gr")

section("§C Cullen (pp. 145-156)")
check(44 - 32 >= 12 and 50 - 20 >= 30, "44 to below 32: fall of at least 12; 50 to below 20: at least 30")
check(F(87, 2) - 32 == F(23, 2) and F(99, 2) - 20 == F(59, 2), "method (d): at least 11.5 and 29.5")

section("§T Dates")
wd = lambda y, m, dd: datetime.date(y, m, dd).strftime("%A")
check(wd(1755, 6, 5) == "Thursday" and wd(1755, 5, 1) == "Thursday", "5 June 1755 and 1 May 1755 were Thursdays")
check((datetime.date(1755, 6, 5) - datetime.date(1755, 5, 1)).days == 35, "1 May to 5 June 1755: 35 days")
check(wd(1755, 11, 19) == "Wednesday" and wd(1755, 11, 21) == "Friday" and wd(1755, 11, 22) == "Saturday", "19 Nov 1755 Wednesday; 21 Nov Friday; 22 Nov Saturday")
check((datetime.date(1755, 11, 22) - datetime.date(1755, 11, 19)).days == 3 and (datetime.date(1755, 11, 21) - datetime.date(1755, 11, 19)).days == 2, "19 to 21 Nov: 2 days; to 22 Nov: 3 days")
check((datetime.date(1754, 6, 18) - datetime.date(1754, 6, 11)).days == 7 and wd(1754, 6, 11) == "Tuesday" and wd(1754, 6, 18) == "Tuesday", "11 June 1754 (title leaf) and 18 June 1754: both Tuesdays, 7 days apart")
check(1746 - 1728 == 18 and 1740 - 1728 == 12 and 1754 - 1728 == 26 and 1756 - 1728 == 28 and 1799 - 1728 == 71, "Black's age in 1746: 18; 1740: 12; 1754: 26; 1756: 28; 1799: 71")
check(1756 - 1751 == 5 and 1754 - 1746 == 8, "Black MD 1754, eight years after Glasgow 1746")
check(1780 - 1757 == 23, "1757 to 1780: 23 years")
# extra checks for ep36.md
check(F(10, 60) == F(1, 6) and round(pt(F(1, 6)), 1) == 16.7, "p. 173: 1 dr gains 10 gr in water: 1/6 = 16.7 percent")
check(F(450, 1440) == F(5, 16) and round(pt(F(450, 1440)), 2) == 31.25, "3 oz: the gas part 450 gr = 5/16 = 31.25 percent of the sample")
check(round(pt(F(2, 5) - CO2 / CACO3), 2) == -3.97, "chalk in the acid: 40.00 against 43.97: -3.97 points")
check(round(float(4 * CO2 / Mh(4)) * 120, 1) == 45.2 and round(float(120 * (1 - 4 * CO2 / Mh(4) - 5 * H2O / Mh(4)) ), 1) == 51.7, "tetrahydrate: 120 gr holds 45.2 gr CO2, 23.1 gr water; 51.7 gr remain as MgO")
check(round(float(5 * MGO / Mh(4)) * 120, 1) == 51.7, "5 MgO is 51.7 gr of 120 gr (Black: 52 gr)")
check(wd(1754, 1, 3) == "Thursday" and wd(1754, 6, 13) == "Thursday" and wd(1751, 12, 9) == "Thursday" and wd(1780, 3, 15) == "Wednesday", "3 Jan 1754, 13 June 1754, 9 Dec 1751: Thursdays; 15 Mar 1780: Wednesday")
check((datetime.date(1754, 6, 18) - datetime.date(1754, 6, 13)).days == 5, "'Thursday last' before Tuesday 18 June 1754 is 13 June, 5 days earlier")
check(1755 - 1710 == 45 and 1754 - 1728 - 1 == 25 and 1754 - 1728 == 26, "Cullen 45 in 1755; Black 25 or 26 in 1754")
check((datetime.date(1755, 11, 19) - datetime.date(1755, 6, 5)).days == 167 and (datetime.date(1756, 1, 1) - datetime.date(1755, 11, 22)).days == 40, "5 June to 19 Nov 1755: 167 days; 22 Nov 1755 to 1 Jan 1756: 40 days")
check((datetime.date(1755, 11, 19) - datetime.date(1754, 6, 18)).days == 519, "18 June 1754 to 19 Nov 1755: 519 days")
check(F(300, 750) == F(2, 5) and 750 - 300 == 450 and F(450, 750) == F(3, 5), "3 oz: water is 2/5 of the lost weight, the gas part 3/5")
# ratios of the acid taken by the calcined and the uncalcined substance; modern expectation 1 (same moles of Mg or Ca)
r1, r2 = F(262, 267), F(414, 421)
b1, b2 = F(1, 2) / 262 + F(1, 2) / 267, F(1, 2) / 414 + F(1, 2) / 421
print("acid ratios: %.4f (%.2f percent below 1), (d) bound %.4f; %.4f (%.2f percent below 1), (d) bound %.4f" % (r1, pt(1 - r1), b1, r2, pt(1 - r2), b2))
check(round(pt(1 - r1), 2) == 1.87 and round(pt(1 - r2), 2) == 1.66 and round(float(b1), 4) == 0.0038 and round(float(b2), 4) == 0.0024 and (1 - r1) > b1 and (1 - r2) > b2, "ratios 1.87 and 1.66 percent below 1; bounds 0.0038 and 0.0024 are smaller")
check(abs(round(pt(F(13, 30) - CO2 / CACO3), 2)) == 0.64 and 0.64 > pt(F(1, 2) / 120), "chalk in the fire: 0.64 point exceeds the (d) bound 0.42 point")
check(abs(68.3 - 68) <= 0.5 and round(70.2 - 68, 1) == 2.2, "tetrahydrate loss 68.3 gr is within 0.5 gr of 68; the pentahydrate 70.2 gr is 2.2 gr away")
check(round(float(4 * CO2 / Mh(4)) * 120 - 36, 1) == 9.2 and round(float(5 * H2O / Mh(4)) * 120, 1) == 23.1 and round(float(5 * H2O / Mh(4)) * 120 - 32, 1) == -8.9, "acid loss 9.2 gr below the modern CO2; fire minus acid 32 gr is 8.9 gr above the modern water 23.1")
check(68 - 36 == 32 and F(32, 120) == F(4, 15) and round(pt(F(4, 15)), 1) == 26.7 and round(pt(F(4, 15) - F(5, 24)), 1) == 5.8, "3.124: fire loss minus acid loss 32 gr = 4/15 = 26.7 percent; 5.8 points above the distilled water 5/24")
print("\nep36_numbers.py: %d checks" % N)
print("PASS")
