# code/ch15/ep154_numbers.py -- every number of episode 15.4 (Joule 1845 and 1847) that is not a printed number.
# Sections: A dates; B Phil. Mag. 26 (1845) Table I and Table II, geometry and work (15.181);
# C Tables III to VI and the mean 798; D the letter of 6 Aug. 1845, Phil. Mag. 27 pp. 206 to 207 (15.182, 15.183);
# E Phil. Mag. 31 (1847) pp. 174 to 176 (15.184, 15.185); F units (15.187) and the Oxford figure 775.
# Standalone: data typed inline from the printed pages (images read); fractions, datetime and math.
# Run from the book root:  python -X utf8 -I code/ch15/ep154_numbers.py     (prints PASS at the end)
import math
from datetime import date as D
from fractions import Fraction as F

N = 0


def chk(label, cond):
    global N
    N += 1
    assert cond, "FAILED: " + label


def pct(x, ref):
    return (float(x) / float(ref) - 1.0) * 100.0


def r(x, n):
    return round(float(x), n)


def show(label, x):
    print("  %-66s %s" % (label, x))


WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
days = lambda a, b: (b - a).days
ln = math.log
LN10 = 2.302585          # Joule's constant for log_e / log_10

# ---------------------------------------------------------------- A. dates
for dt, wd in ((D(1845, 8, 6), "Wed"), (D(1847, 7, 23), "Fri"), (D(1845, 9, 17), "Wed"), (D(1842, 5, 31), "Tue")):
    chk("weekday of %s" % dt, WD[dt.weekday()] == wd)
a6, h23, g17, iss = D(1845, 8, 6), D(1847, 7, 23), D(1845, 9, 17), D(1842, 5, 31)
chk("(15.186) 6 Aug. 1845 to 23 July 1847: 716 days", days(a6, h23) == 716)
chk("(15.186) issue to 6 Aug. 1845: 1163 days", days(iss, a6) == 1163)
chk("(15.186) issue to 11 Aug. 1845: 1168 days", days(iss, D(1845, 8, 11)) == 1168)
chk("17 Sept. 1845 to 23 July 1847: 674 days", days(g17, h23) == 674)
chk("issue to 23 July 1847: 1879 days", days(iss, h23) == 1879)
chk("6 Aug. 1845 to 17 Sept. 1845: 42 days", days(a6, g17) == 42)
chk("716 = 42 + 674", 42 + 674 == 716)
print("A. weekdays 4; days 716, 1163, 1168, 674, 1879, 42")

# ---------------------------------------------------------------- B. Phil. Mag. 26, Tables I and II
length, section = F("21.654"), F("11.376")      # ft, in^2
chk("B 11,376 x 12 = 136,512 in^3 (one foot of the cylinder)", section * 12 == F("136.512"))
chk("B 21,654 x 12 x 11,376 = 2956,03 in^3 (print 2956)", r(length * 12 * section, 2) == 2956.03)
chk("B 2956 / 136,512 = 21,65", r(F(2956) / (section * 12), 2) == 21.65)
hg = F("30.2")
force_top = F("168.5")
w_hg = force_top / (hg * section)                  # implied lb per in^3 of mercury (not printed)
chk("B implied weight of mercury 168,5/(30,2 x 11,376) = 0,4905 lb per in^3", r(w_hg, 4) == 0.4905)
chk("B 21,654 x 168,5 = 3648,7", r(length * force_top, 1) == 3648.7)
s1 = float(F("3648.7")) * LN10 * math.log10(21.654)
chk("(15.181) work 3648,7 x 2,302585 x log10 21,654 = 11 220,4 (print 11 220,2)", r(s1, 1) == 11220.4)
chk("(15.181) the exact natural log gives the same", abs(3648.7 * ln(21.654) - s1) < 0.01)
chk("(15.181) print 11 220,2 is 0,002 per cent below 11 220,4", abs(pct(11220.2, s1)) < 0.003)
# Layer 2: the work of an isothermal compression, integral of F dx with F x = 3648,7, x from 1 ft to 21,654 ft
n_steps = 200000
a_, b_ = 1.0, 21.654
h_ = (b_ - a_) / n_steps
integral = sum(3648.7 / (a_ + (i + 0.5) * h_) for i in range(n_steps)) * h_
chk("B Layer 2: the integral of 3648,7/x from 1 to 21,654 is 3648,7 ln 21,654 = 11 220,4", abs(integral - 3648.7 * ln(21.654)) < 0.01)
chk("B ln 21,654 = 3,0752", r(ln(21.654), 4) == 3.0752)
atm_share = force_top * (length - 1)
chk("B the atmosphere's share 168,5 x 20,654 = 3480,2", r(atm_share, 1) == 3480.2)
chk("B that share is 31,0 per cent of 11 220,2", r(float(atm_share) / 11220.2 * 100, 1) == 31.0)
chk("(15.181) 11 220,2 / 13,628 = 823,3", r(11220.2 / 13.628, 1) == 823.3)
rule_I = F("0.643") - F("1.2") * F("0.297")
chk("B Table I: 0,643 - 1,2 x 0,297 = 0,2866 (print 0,285)", r(rule_I, 4) == 0.2866)
chk("B Table I: 0,643 - 1,2 x 0,299 = 0,2842", r(F("0.643") - F("1.2") * F("0.299"), 4) == 0.2842)
chk("B Table I: 0,643 - 0,297 = 0,346 (the print's corrected row has 0,344)", F("0.643") - F("0.297") == F("0.346"))
show("0,285 against 0,2866 (per cent)", r(pct(0.285, rule_I), 2))
weq = F("13.628") / F("0.285")
chk("B 13,628/0,285 = 47,82 lb of water equivalent", r(weq, 2) == 47.82)
water = F(45) + F(3, 16)
chk("B 45 lb 3 oz = 45,1875 lb", water == F("45.1875"))
metal = F("20.5") + 6
chk("B metal: 20,5 + 6 = 26,5 lb", metal == F("26.5"))
chk("B the metal's share 47,82 - 45,19 = 2,63 lb of water", r(weq - water, 2) == 2.63)
show("implied mean specific heat of the 26,5 lb of metal", r((weq - water) / metal, 4))
# Table II
chk("B Table II 10,498 x 136,512 = 1433,1 in^3 (print 1433)", r(F("10.498") * 136512 / 1000, 1) == 1433.1)
s2 = 1779.3 * LN10 * math.log10(10.498)
chk("(15.181) rarefaction 1779,3 x 2,302585 x log10 10,498 = 4183,46 (print 4183,46)", r(s2, 2) == 4183.46)
chk("(15.181) the recomputed and the print agree to 0,01", abs(s2 - 4183.46) < 0.01)
chk("B 1779,3/10,498 = 169,49 lb", r(1779.3 / 10.498, 2) == 169.49)
chk("B 169,49 = 30,38 x 11,376 x 0,4905 (the same mercury weight)", abs(30.38 * 11.376 * float(w_hg) - 169.49) < 0.05)
chk("(15.181) 4183,46 / 5,26 = 795,3", r(4183.46 / 5.26, 1) == 795.3)
rule_II = F("0.242") - F("1.2") * F("0.114")
chk("B Table II: 0,242 - 1,2 x 0,114 = 0,1052", r(rule_II, 4) == 0.1052)
chk("B Table II: 0,242 - 0,114 = 0,128 (the print's corrected row)", F("0.242") - F("0.114") == F("0.128"))
chk("B 5,26 / 0,1052 = 50,0 lb of water equivalent (Table I gives 47,82)", r(F("5.26") / rule_II, 1) == 50.0)
show("work of Table I and of Table II (ft lb)", (r(s1, 1), r(s2, 1)))
print("B. geometry, 11 220, 823,3; 4183, 795,3; flags 0,285 and 5,26")

# ---------------------------------------------------------------- C. Tables III to VI, mean 798
chk("C Table III: expansion 0,0062 minus interpolation 0,0068 = -0,0006", F("0.0062") - F("0.0068") == F("-0.0006"))
chk("C Fig. 5 test: the three printed numbers 2,38 + 0,31 - 2,36 = 0,33 (not in one unit of mass)", F("2.38") + F("0.31") - F("2.36") == F("0.33"))
chk("C Table IV: 3352 / 4,085 = 820,6 (print 820)", r(F(3352) / F("4.085"), 1) == 820.6)
weqIV = F("4.085") / F("0.1738")
chk("C Table IV: 4,085 / 0,1738 = 23,50 lb of water equivalent", r(weqIV, 2) == 23.50)
chk("C Table IV: 23,50 - 21,17 = 2,33 lb for the 29 lb of metal", r(weqIV - F("21.17"), 2) == 2.33 and 14 + 8 + 7 == 29)
def work_ft(inches, hgin):                 # inches of an inch-square column of atmosphere at hgin inches of mercury
    return F(inches) / 12 * F(hgin) * w_hg
wIV = work_ft(2723, "30.13")
chk("C Table IV: 2723 in x 30,13 in Hg x 0,4905/12 = 3353 ft lb (print 3352)", r(wIV, 0) == 3353)
chk("C Table IV: the print's 3352 implies 0,4903 lb per in^3 of mercury; Table I gives 0,4905",
    r(F(3352) / (F(2723, 12) * F("30.13")), 4) == 0.4903)
wV, wVI = work_ft(1248, "30.22"), work_ft(1238, "30.20")
show("work of V and VI (ft lb)", (r(wV, 1), r(wVI, 1)))
eqV = wV / (F(814) * F("0.081"))
eqVI = wVI / (F(760) * F("0.0855"))
show("water equivalent implied by 814 and by 760 (lb)", (r(eqV, 2), r(eqVI, 2)))
chk("C Table V: the equivalent implied by 814 is within 1 per cent of 23,50", abs(pct(eqV, weqIV)) < 1.0)
chk("C Table VI: the equivalent implied by 760 is within 1 per cent of 23,50", abs(pct(eqVI, weqIV)) < 1.0)
chk("C (820 + 814 + 760)/3 = 798", F(820 + 814 + 760, 3) == 798)
chk("C 814 against 760: +7,1 per cent", r(pct(814, 760), 1) == 7.1)
chk("C the range 760 to 820 is 60, 7,5 per cent of 798", 820 - 760 == 60 and r(60 / 798 * 100, 1) == 7.5)
chk("C (823 + 795 + 774)/3 = 797,3", r(F(823 + 795 + 774, 3), 1) == 797.3)
print("C. Tables III to VI; 798")

# ---------------------------------------------------------------- D. the letter of 6 Aug. 1845
chk("(15.182) (774 + 890)/2 = 832", F(774 + 890, 2) == 832)
chk("(15.182) (823 + 795 + 832)/3 = 816,67 (print 817)", r(F(823 + 795 + 832, 3), 2) == 816.67 and round(816.67) == 817)
chk("D with 838 in place of 823 the mean of the three is 821,67, not 817", r(F(838 + 795 + 832, 3), 2) == 821.67)
chk("(15.182) 480 + 28 = 508 and 508 x 817 = 415 036", 480 + 28 == 508 and 508 * 817 == 415036)
chk("D 160 / 817 = 0,196 (print: one-fifth of a degree)", r(F(160, 817), 3) == 0.196)
chk("D 116 / 832 = 13,9 per cent (the spread of 774 to 890)", 890 - 774 == 116 and r(116 / 832 * 100, 1) == 13.9)
chk("(15.183) 890 against 817: +8,9 per cent", r(pct(890, 817), 1) == 8.9)
chk("(15.183) 890 against 781,5: +13,9 per cent", r(pct(890, 781.5), 1) == 13.9)
chk("(15.183) 890 / 760 = 1,171", r(F(890, 760), 3) == 1.171)
chk("(15.183) 890 against 772,55: +15,2 per cent", r(pct(890, 772.55), 1) == 15.2)
chk("(15.183) 760 against 772,55: -1,6 per cent", r(pct(760, 772.55), 1) == -1.6)
chk("D the paddle experiment: 2 x 4 lb x 36 ft x 16 descents = 4608 ft lb", 2 * 4 * 36 * 16 == 4608)
chk("D 4608 / 890 = 5,18 lb degrees", r(F(4608, 890), 2) == 5.18)
chk("D 12 yards = 36 ft", 12 * 3 == 36)
chk("D Joule's 1/480 per deg F is 1/266,7 per deg C", r(F(4800, 18), 1) == 266.7)
chk("D Mayer's 1/274 per deg C is 1/493,2 per deg F", r(F(274) * F(18, 10), 1) == 493.2)
chk("D Holtzmann's 0,003668 is 1/272,6 per deg C and 1/490,7 per deg F", r(1 / F("0.003668"), 1) == 272.6 and r(1 / F("0.003668") * F(18, 10), 1) == 490.7)
chk("D Joule's 480 is 2,7 per cent below Mayer's 493,2 in the same scale", r(pct(480, F(274) * F(18, 10)), 1) == -2.7)
print("D. letter: 832, 816,67, 821,67, 415 036; 890 comparisons; 4608/890")

# ---------------------------------------------------------------- E. Phil. Mag. 31 (1847)
chk("E 29 lb x 2 = 58 lb = 406 000 grains", 58 * 7000 == 406000)
net = 406000 - 3150
chk("E 406 000 - 3150 = 402 850 grains", net == 402850)
force = F(net) * F("1265.13") / (7000 * 12)
chk("(15.184) 402 850 grs through 1265,13 in = 6067,35 ft lb (print 6067,3)", r(force, 2) == 6067.35)
chk("E 5,25 ft x 20 = 105 ft = 1260 in (print mean 1265,13 in)", F("5.25") * 20 * 12 == 1260)
chk("E capacity 77 617 + 2319 + 1056 + 363 = 81 355 grains", 77617 + 2319 + 1056 + 363 == 81355)
heat = F("0.6680") * 81355 / 7000
chk("(15.184) heat 0,6680 x 81 355/7000 = 7,7636", r(heat, 4) == 7.7636)
chk("(15.184) 6067,3 / 7,7636 = 781,5 (781,506)", r(F("6067.3") / F("7.7636"), 3) == 781.506)
chk("E 0,6841 - 0,0163 = 0,6678 (print 0,6680)", F("0.6841") - F("0.0163") == F("0.6678"))
chk("E with 0,6678 the water value is 781,7", r(force / (F("0.6678") * 81355 / 7000), 1) == 781.7)
chk("E sperm oil: 1,5537 - 0,0366 = 1,5171 (print 1,5138)", F("1.5537") - F("0.0366") == F("1.5171"))
chk("E oil capacity 70 273 x 0,45838 + 2319 + 1056 + 363 = 35 950 (print 35 951)",
    r(F(70273) * F("0.45838") + 2319 + 1056 + 363, 0) == 35950)
heat_oil = F("1.5138") * 35951 / 7000
chk("E oil heat 1,5138 x 35 951/7000 = 7,7747", r(heat_oil, 4) == 7.7747)
chk("E oil 6080,4 / 7,7747 = 782,1 (782,08)", r(F("6080.4") / heat_oil, 2) == 782.08)
chk("E with 1,5171 the oil value is 780,4", r(F("6080.4") / (F("1.5171") * 35951 / 7000), 1) == 780.4)
chk("E the mean of 781,5 and 782,1 is 781,8 (print)", r(F("781.5") + F("782.1"), 1) / 2 == 781.8)
chk("(15.185) 781,506 against 772,55: +1,16 per cent", r(pct(781.506, 772.55), 2) == 1.16)
chk("(15.185) 782,1 against 772,55: +1,24 per cent", r(pct(782.1, 772.55), 2) == 1.24)
chk("E 781,8 against 772,55: +1,20 per cent", r(pct(781.8, 772.55), 2) == 1.20)
# the Oxford figure 775: the friction of both pulleys taken for each weight
oxford = F(406000 - 2 * 3150) * F("1265.13") / (7000 * 12) / heat
chk("E Oxford: 406 000 - 2 x 3150 = 399 700 grains gives 775,4", r(oxford, 1) == 775.4)
chk("E 775 against 781,5: -0,83 per cent", r(pct(775, 781.5), 2) == -0.83)
chk("E 787,6 (reported for 1845 and 1847 in the paper of 1850) against 781,8: +0,74 per cent", r(pct(787.6, 781.8), 2) == 0.74)
print("E. 1847: 6067,35; 7,7636; 781,506; oil 782,07; mean 781,8; Oxford 775,4")

# ---------------------------------------------------------------- F. units
FAC = F(3048, 10000) * F(18, 10)
chk("F factor 0,3048 x 1,8 = 0,54864", FAC == F("0.54864"))
Jit = F(41868, 10) / F("9.80665")
chk("(15.187) 798 x 0,54864 = 437,81", r(798 * FAC, 2) == 437.81)
chk("(15.187) 437,81 against 426,935: +2,55 per cent", r(pct(798 * FAC, Jit), 2) == 2.55)
tab = {}
for v in (760, 774, 775, 781.5, 781.8, 782.1, 795, 798, 814, 817, 820, 823, 890):
    tab[v] = float(F(str(v)) * FAC)
    show("%s ft lb -> kgf m/kg/C ; against 426,935 (per cent)" % v, (r(tab[v], 2), r(pct(tab[v], Jit), 2)))
chk("F 775 -> 425,20", r(tab[775], 2) == 425.20)
chk("F 817 -> 448,24", r(tab[817], 2) == 448.24)
chk("F 890 -> 488,29", r(tab[890], 2) == 488.29)
print("F. units")
print("checks:", N)
print("PASS")
