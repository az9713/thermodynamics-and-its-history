"""Episode 10.1 (chapter 10): numbers of ch10/ep101.md (the chapter head and the section 10.1).
Run from ROOT:  python -X utf8 code/ch10/ep101_numbers.py   (add -v to list every printed-against-computed comparison)
Sections: A dates, weekdays, intervals, ages; B the paper of 1805 (residues, chains, bounds under two models of the charges);
C the 16 pairs of the memoir; D the densities (p. 252) and compositions (p. 253) recomputed; E Davy's weights as volumes;
F the sulphurous chain; G the abstract; H the sums of the printed pairs.
Exactness model, stated once for the whole file:
 - a factor or a count inside a formula (the 3 and the 2 of (3 x muriatic + oxygen) / 2; the volumes 100, 50, 200, 300 of a combining
   ratio that the memoir states as a ratio) is a statement of the memoir and is taken as exact when the question is whether a printed
   number follows from other printed numbers;
 - every printed decimal, and every printed whole number that is a measured quantity (138 of Klaproth, 92), has the half-unit of its
   last printed digit;
 - the charges of 1805 (100 of oxygen, 300 of hydrogen) are given both ways: as definitions of the unit (half-width 0) and as printed
   whole numbers (half-unit 0.5). Both bounds are printed."""
import sys
from datetime import date
from fractions import Fraction as F

from ep10_lib import (chk, truth, prec_all, bound, wd, days, ymd, D, hw, finish, NOTES)

VERBOSE = "-v" in sys.argv


# ------------------------------------------------------------------------------------------------ A. dates
def sec_a():
    WD = {(1805, 1, 21): "Monday", (1805, 10, 28): "Monday", (1807, 7, 9): "Thursday", (1808, 12, 31): "Saturday",
          (1809, 2, 27): "Monday", (1809, 6, 7): "Wednesday", (1809, 11, 13): "Monday", (1822, 7, 8): "Monday",
          (1766, 9, 5): "Friday", (1778, 9, 6): "Sunday", (1778, 12, 6): "Sunday", (1769, 9, 14): "Thursday"}
    for (y, m, d), w in WD.items():
        chk("A weekday %d-%d-%d" % (y, m, d), wd(y, m, d) == w, True)
    an13 = date(1804, 9, 23)
    p1 = date.fromordinal(an13.toordinal() + 4 * 30)
    chk("A 1 pluviose an XIII (4 months of 30 days after 1 vendemiaire) = 21 Jan. 1805", p1 == date(1805, 1, 21), True)
    chk("A 120 days", days(an13, p1), 120)
    IV = [((1805, 1, 21), (1808, 12, 31), 1440), ((1805, 1, 21), (1805, 10, 28), 280), ((1807, 7, 9), (1808, 12, 31), 541),
          ((1807, 7, 9), (1809, 6, 7), 699), ((1808, 12, 31), (1809, 6, 7), 158), ((1808, 12, 31), (1809, 2, 27), 58),
          ((1809, 2, 27), (1809, 6, 7), 100), ((1808, 12, 31), (1809, 11, 13), 317), ((1808, 12, 31), (1822, 7, 8), 4937)]
    for a, b, n in IV:
        chk("A days %s to %s" % (a, b), days(date(*a), date(*b)), n)
    AGES = [("Gay-Lussac Sept.", (1778, 9, 6), (1805, 1, 21), (26, 4, 15)), ("Gay-Lussac Dec.", (1778, 12, 6), (1805, 1, 21), (26, 1, 15)),
            ("Gay-Lussac Sept.", (1778, 9, 6), (1808, 12, 31), (30, 3, 25)), ("Gay-Lussac Dec.", (1778, 12, 6), (1808, 12, 31), (30, 0, 25)),
            ("Humboldt", (1769, 9, 14), (1805, 1, 21), (35, 4, 7)), ("Dalton", (1766, 9, 5), (1808, 12, 31), (42, 3, 26)),
            ("Dalton older than Gay-Lussac (Sept.)", (1766, 9, 5), (1778, 9, 6), (12, 0, 1))]
    for who, b, e, w in AGES:
        chk("A age %s" % who, ymd(date(*b), date(*e)), w)
    chk("A abstract of March 1809 after 31 Dec. 1808 (days, range)",
        (days(date(1808, 12, 31), date(1809, 3, 1)), days(date(1808, 12, 31), date(1809, 3, 31))), (60, 90))
    truth("A 31 Dec. 1809 lies after March 1809", date(1809, 12, 31) > date(1809, 3, 31))
    chk("A the sitting of Monday 8 July 1822 is 4937 days = 13 y 6 m 8 d after the Saturday", ymd(date(1808, 12, 31), date(1822, 7, 8)), (13, 6, 8))
    chk("A 4937 days as weeks", F(4937, 7), F(4937, 7))
    chk("A 4937 = 705 weeks + 2 days", (4937 // 7, 4937 % 7), (705, 2))


# ------------------------------------------------------------------------------------------------ B. the paper of 1805
RES1 = ["100.8", "101.4", "100.5", "101.0", "101.0", "101.7", "102.0", "101.5", "102.0", "102.0", "101.0", "101.5"]
RES2 = ["101.5", "101.3", "102.2", "102.0", "102.0", "102.0", "101.0", "101.0", "101.5", "102.3", "102.0", "102.0"]


def sec_b():
    mean = lambda *r: sum(r) / len(r)
    chk("B sum of the 12 residues of the first set", sum(D(x) for x in RES1), F("1216.4"))
    c, lo, hi = prec_all("B mean of the 12 residues (printed 101.3)", "101.3", mean, RES1, "U")
    chk("B mean", c, F("1216.4") / 12)
    chk("B mean to four places", float(c), 101.3667, 0.00005)
    chk("B bound of the mean", (float(lo), float(hi)), (101.3167, 101.4167), 0.00005)
    truth("B the print 101.3 lies below the bound by 0.0167", abs(float(lo) - 101.3 - 0.0167) < 0.0001)
    chk("B spread of the 12 residues (largest minus smallest)", max(D(x) for x in RES1) - min(D(x) for x in RES1), F("1.5"))
    # hydrogen for 100 of pure oxygen: 400 - mean - 100 (the page prints 98.7 for 198.7)
    need = lambda *r: 300 - mean(*r)
    c, lo, hi = prec_all("B hydrogen for 100 pure oxygen (page 98.7 = 198.7 less 100)", "198.7", need, RES1, "U")
    chk("B need", float(c), 198.6333, 0.00005)
    chk("B need bound (charges as definitions)", (float(lo), float(hi)), (198.5833, 198.6833), 0.00005)
    truth("B 198.7 less 100 is the printed 98.7", F("198.7") - 100 == F("98.7"))
    # the same with the hydrogen charge 300 as a printed whole number (half-unit 0.5)
    c, lo, hi = bound(lambda h0, *r: h0 - mean(*r), ["300"] + RES1)
    chk("B need bound (hydrogen charge 300 +- 0.5)", (float(lo), float(hi)), (198.0833, 199.1833), 0.00005)
    truth("B the print 198.7 lies inside the bound with the charge boxed", lo <= F("198.7") <= hi)
    # the printed chain: 199.1 and 0.004, or 199.1 and 99.6
    c, lo, hi = prec_all("B 199.1 = 400 - 101.3 - 99.6 (printed inputs)", "199.1", lambda m, o: 400 - m - o, ["101.3", "99.6"], "HD")
    chk("B 400 - 101.3 - 99.6", c, F("199.1"))
    c, lo, hi = prec_all("B 199.1 / (1 - 0.004) against the print 199.89", "199.89", lambda h, a: h / (1 - a), ["199.1", "0.004"], "UD")
    chk("B 199.1 / 0.996", float(c), 199.8996, 0.00005)
    chk("B bound of the printed chain", (float(lo), float(hi)), (199.7490, 200.0502), 0.001)
    truth("B 200 lies inside the bound of the printed chain", lo <= 200 <= hi)
    c2, lo2, hi2 = bound(lambda h, o: 100 * h / o, ["199.1", "99.6"])
    chk("B the same bound from 199.1 and 99.6 (each at its half-unit)", (float(lo2), float(hi2)), (float(lo), float(hi)), 0.0001)
    # the chain from the 12 raw residues and the impurity 0.004
    def chain(a, *r):
        o = 100 * (1 - a)
        return (400 - mean(*r) - o) / o * 100
    c3, lo3, hi3 = bound(chain, ["0.004"] + RES1)
    chk("B chain from the raw residues, centre", float(c3), 199.8327, 0.00005)
    chk("B chain from the raw residues, bound (charges as definitions)", (float(lo3), float(hi3)), (199.6320, 200.0335), 0.0002)
    truth("B 200 and 199.89 lie inside it", lo3 <= 200 <= hi3 and lo3 <= F("199.89") <= hi3)

    def chain2(o0, h0, a, *r):
        o = o0 * (1 - a)
        return (o0 + h0 - mean(*r) - o) / o * 100
    c4, lo4, hi4 = bound(chain2, ["100", "300", "0.004"] + RES1)
    chk("B chain, charges 100 and 300 as printed whole numbers: centre", float(c4), 199.8327, 0.00005)
    chk("B chain, charges boxed: bound", (round(float(lo4), 3), round(float(hi4), 3)), (198.141, 201.541), 0.002)
    truth("B 200 lies inside the bound with the charges boxed", lo4 <= 200 <= hi4)
    chk("B 199.89 below 200 (per cent)", float((200 - F("199.89")) / 200 * 100), 0.055, 0.0005)
    # deviation of 200 from the chains, in per cent of 200
    chk("B 199.8996 below 200 (per cent)", float((200 - F("199.1") / F("0.996")) / 200 * 100), 0.0502, 0.00005)
    chk("B 205 above 200 (per cent), Fourcroy, Vauquelin and Seguin", float(F(205 - 200, 200) * 100), 2.5)
    # second set
    chk("B sum of the 12 residues of the second set", sum(D(x) for x in RES2), F("1220.8"))
    c, lo, hi = prec_all("B mean of the second set (printed 101.7)", "101.7", mean, RES2, "HD")
    chk("B second-set mean", float(c), 101.7333, 0.00005)
    prec_all("B absorption 400 - 101.7 (printed 298.3)", "298.3", lambda m: 400 - m, ["101.7"], "HD")
    prec_all("B oxygen needed for 200 hydrogen, 298.3 - 200 (printed 98.3)", "98.3", lambda a: a - 200, ["298.3"], "HD")
    c, lo, hi = prec_all("B hydrogen in the absorption if 2 : 1 (2/3 of 298.3; printed 198.8)", "198.8", lambda a: a * 2 / 3, ["298.3"], "U")
    chk("B 298.3 x 2/3", float(c), 198.8667, 0.00005)
    chk("B the printed 0.006 is 1.2 / 200 with 1.2 = 200 - 198.8", (F("200") - F("198.8")) / 200, F("0.006"))
    chk("B with 198.8667 the share is", float((200 - F("298.3") * 2 / 3) / 200), 0.005667, 0.000005)
    # weights of water
    chk("B 85.662 + 14.338", F("85.662") + F("14.338"), 100)
    chk("B 87.41 + 12.59", F("87.41") + F("12.59"), 100)
    chk("B O : H by weight 85.662 : 14.338", float(F("85.662") / F("14.338")), 5.974, 0.0005)
    chk("B O : H by weight 87.41 : 12.59", float(F("87.41") / F("12.59")), 6.943, 0.0005)
    chk("B rise of the oxygen share (points)", F("87.41") - F("85.662"), F("1.748"))
    chk("B rise of the oxygen share (per cent of 85.662)", float((F("87.41") - F("85.662")) / F("85.662") * 100), 2.04, 0.005)
    chk("B Reaumur 14 degrees in Celsius (x 1.25)", F(14) * F(5, 4), F("17.5"))


# ------------------------------------------------------------------------------------------------ C. the 16 pairs
def sec_c():
    rows = [  # no, first, second (as printed), whole-number ratio printed, deviation printed, nearest simple ratio
        (1, "100", "100", True, False, (1, 1)), (2, "100", "100", True, False, (1, 1)), (3, "100", "200", True, False, (2, 1)),
        (4, "100", "300", True, False, (3, 1)), (5, "100", "50", True, False, (1, 2)), (6, "100", "50", True, False, (1, 2)),
        (7, "100", "49.5", False, True, (1, 2)), (8, "100", "108.9", False, True, (1, 1)), (9, "100", "204.7", False, True, (2, 1)),
        (10, "100", "100", True, False, (1, 1)), (11, "100", "200", True, False, (2, 1)), (12, "300", "100", True, False, (1, 3)),
        (12, "300.0", "103.2", False, True, (1, 3)), (13, "100", "200", True, False, (2, 1)), (14, "100", "93", False, True, (1, 1)),
        (15, "100", "97.5", False, True, (1, 1)), (16, "100", "250", False, False, None)]
    nos = {r[0] for r in rows}
    chk("C pairs", len(nos), 16)
    whole = {r[0] for r in rows if r[3]}
    dev = {r[0] for r in rows if r[4]}
    neither = nos - whole - dev
    chk("C whole-number ratios (rows 1 to 6 and 10 to 13)", sorted(whole), [1, 2, 3, 4, 5, 6, 10, 11, 12, 13])
    chk("C printed deviations (rows 7, 8, 9, 12, 14, 15)", sorted(dev), [7, 8, 9, 12, 14, 15])
    chk("C in both lists", sorted(whole & dev), [12])
    chk("C in neither list", sorted(neither), [16])
    chk("C 10 + 6 - 1 + 1 = 16", len(whole) + len(dev) - len(whole & dev) + len(neither), 16)
    out = {}
    for no, a, b, w, dv, simple in rows:
        if not dv:
            continue
        ra = D(b) / D(a)
        s = F(*simple)
        dpc = (ra / s - 1) * 100
        lo_r = (D(b) - hw(b)) / (D(a) + hw(a))
        hi_r = (D(b) + hw(b)) / (D(a) - hw(a))
        out[no] = (float(dpc), lo_r <= s <= hi_r, float(lo_r), float(hi_r))
    chk("C row 7 deviation", out[7][0], -1.0, 0.005)
    chk("C row 8 deviation", out[8][0], 8.9, 0.005)
    chk("C row 9 deviation", out[9][0], 2.35, 0.005)
    chk("C row 12 deviation", out[12][0], 3.2, 0.005)
    chk("C row 14 deviation", out[14][0], -7.0, 0.005)
    chk("C row 15 deviation", out[15][0], -2.5, 0.005)
    chk("C no simple ratio inside the box of its two printed numbers", [k for k, v in out.items() if v[1]], [])
    # row 12 in the same units as the others: 300 gas muriatique : 103.2 oxygen, ratio of oxygen to acid
    chk("C row 12 ratio 103.2 / 300", float(F("103.2") / 300), 0.344, 0.0005)
    chk("C row 16: 2.5 above 2 (per cent) and below 3 (per cent)", (float((F(5, 2) / 2 - 1) * 100), float((F(5, 2) / 3 - 1) * 100)),
        (25.0, -16.6667), 0.0001)
    # the pairs with a printed number against the author's own words: sizes of the deviations used in the text
    chk("C the author's 93 : 100 trial and Davy's 108.9 : 100", (float(F("93") / 100 - 1) * 100, float(F("108.9") / 100 - 1) * 100), (-7.0, 8.9), 0.0001)


# ------------------------------------------------------------------------------------------------ D. densities and compositions
O_, N_, H_ = "1.10359", "0.96913", "0.07321"


def sec_d():
    prec_all("D N2O density = azote + oxygen / 2 (printed 1,52092)", "1.52092", lambda n, o: n + o / 2, [N_, O_], "HD")
    prec_all("D nitrous gas density = (azote + oxygen) / 2 (printed 1,03636)", "1.03636", lambda n, o: (n + o) / 2, [N_, O_], "HD")
    prec_all("D ammonia density = (3 hydrogen + azote) / 2 (printed 0,59438)", "0.59438", lambda h, n: (3 * h + n) / 2, [H_, N_], "HD")
    prec_all("D steam density = hydrogen + oxygen / 2 (printed 0,625)", "0.625", lambda h, o: h + o / 2, [H_, O_], "HD")
    prec_all("D oxymuriatic gas = (3 muriatic + oxygen) / 2 (printed 2,468)", "2.468", lambda hcl, o: (3 * hcl + o) / 2, ["1.278", O_], "U")
    c, lo, hi = bound(lambda hcl, o: (3 * hcl + o) / 2, ["1.278", O_])
    chk("D oxymuriatic bound", (float(lo), float(hi)), (2.46805, 2.46955), 0.00001)
    prec_all("D carbonic oxide = carbonic acid - oxygen / 2 (printed 0,96782)", "0.96782", lambda c2, o: c2 - o / 2, ["1.5196", O_], "D")
    prec_all("D the same against the text's 0,9678", "0.9678", lambda c2, o: c2 - o / 2, ["1.5196", O_], "HD")
    chk("D Cruickshanks 0,9569 against 0,96782 (per cent)", float((F("0.9569") / F("0.96782") - 1) * 100), -1.13, 0.005)
    chk("D nitrous gas measured 1,038 against 1,03636 (per cent)", float((F("1.038") / F("1.03636") - 1) * 100), 0.16, 0.005)
    chk("D ammonia 0,59669 against 0,59438 (per cent)", float((F("0.59669") / F("0.59438") - 1) * 100), 0.39, 0.005)
    chk("D oxymuriatic 2,470 against 2,468 (per cent)", float((F("2.470") / F("2.468") - 1) * 100), 0.08, 0.005)
    chk("D Davy's N2O 1,61414 against 1,52092 (per cent)", float((F("1.61414") / F("1.52092") - 1) * 100), 6.13, 0.005)
    chk("D Trales 10 : 14,5", float(F(10) / F("14.5")), 0.68966, 0.00001)
    chk("D 12 cubed", 12 ** 3, 1728)
    chk("D 1488 / 1700,6 and 14 / 16", (float(F("1488") / F("1700.6")), 14 / 16), (0.87499, 0.875), 0.00002)
    chk("D 1488 x 10 / 14 and 1700,6 x 10 / 16", (float(F("1488") * 10 / 14), float(F("1700.6") * 10 / 16)), (1062.857, 1062.875), 0.001)
    pct = lambda a, b: 100 * a / (a + b)
    prec_all("D N2O: azote in 100 azote + 50 oxygen (printed 63,72)", "63.72", lambda n, o: pct(n, o / 2), [N_, O_], "H")
    prec_all("D nitrous gas: azote in 100 + 100 (printed 46,757)", "46.757", lambda n, o: pct(n, o), [N_, O_], "U")
    prec_all("D nitric acid: azote in 100 azote + 200 oxygen (printed 30,512)", "30.512", lambda n, o: pct(n, 2 * o), [N_, O_], "U")
    prec_all("D nitrous acid gas: azote in 150 + 250 (printed 34,507)", "34.507", lambda n, o: pct(150 * n, 250 * o), [N_, O_], "U")
    prec_all("D ammonia: azote in 100 azote + 300 hydrogen (printed 81,525)", "81.525", lambda n, h: pct(n, 3 * h), [N_, H_], "UD")
    c, lo, hi = prec_all("D water: oxygen in 100 hydrogen + 50 oxygen (printed 86,733)", "86.733", lambda h, o: pct(o / 2, h), [H_, O_], "")
    chk("D water, oxygen per cent from the densities", float(c), 88.286, 0.001)
    chk("D water, bound", (round(float(lo), 3), round(float(hi), 3)), (88.286, 88.286), 0.01)
    chk("D water O : H from the densities", float((F(O_) / 2) / F(H_)), 7.5372, 0.0001)
    chk("D water O : H of the table 86,733 : 13,267", float(F("86.733") / F("13.267")), 6.5375, 0.0001)
    prec_all("D carbonic acid: oxygen per cent (printed 72,624)", "72.624", lambda co2, o: 100 * o / co2, ["1.5196", O_], "HD")
    prec_all("D carbonic oxide: oxygen per cent (printed 57,01)", "57.01", lambda co, o: 100 * (o / 2) / co, ["0.96782", O_], "H")
    prec_all("D SO3: oxygen share 138 / 238 (printed 57,984; 138 a printed whole number, half-unit 0.5)", "57.984", lambda o: 100 * o / (100 + o), ["138"], "UD")
    prec_all("D SO2: oxygen share 92 / 192 (printed 47,917; 92 a printed whole number)", "47.917", lambda o: 100 * o / (100 + o), ["92"], "HD")
    prec_all("D oxymuriatic: oxygen per cent with muriatic gas uncorrected (printed 22,35)", "22.35",
             lambda hcl, o: 100 * o / (3 * hcl + o), ["1.278", O_], "HD")
    chk("D sensitivity: oxygen per cent with the muriatic gas at 3/4", float(100 * F(O_) / (3 * F(3, 4) * F("1.278") + F(O_))), 27.73, 0.005)
    prec_all("D oxymuriatic acid by weight 77,08 + 22,92", "100", lambda a, b: a + b, ["77.08", "22.92"], "HD")


# ------------------------------------------------------------------------------------------------ E. Davy's weights as volumes
def sec_e():
    conv = lambda wn, wo, o, n: 100 * (wo / o) / (wn / n)
    c, lo, hi = prec_all("E nitrous gas, Davy 44.05 : 55.95, p. 252 densities (printed 108,9)", "108.9", conv, ["44.05", "55.95", O_, N_], "")
    chk("E converted", float(c), 111.539, 0.001)
    chk("E bound", (float(lo), float(hi)), (111.5157, 111.5632), 0.001)
    truth("E 108.9 lies below the bound", F("108.9") < lo)
    prec_all("E N2O, Davy 63.30 : 36.70 (printed 49,5)", "49.5", conv, ["63.30", "36.70", O_, N_], "")
    prec_all("E nitric acid, Davy 29.50 : 70.50 (printed 204,7)", "204.7", conv, ["29.50", "70.50", O_, N_], "")
    chk("E converted N2O and nitric acid", (float(conv(D("63.30"), D("36.70"), D(O_), D(N_))), float(conv(D("29.50"), D("70.50"), D(O_), D(N_)))),
        (50.91, 209.87), 0.005)
    chk("E density ratio oxygen / azote of p. 252", float(F(O_) / F(N_)), 1.1387, 0.0001)
    chk("E density ratio that 108,9 needs", float((D("55.95") / D("44.05")) * 100 / D("108.9")), 1.1664, 0.0001)
    prec_all("E oxymuriatic: 22,92 : 77,08 with 300 muriatic (printed 103,2)", "103.2",
             lambda ow, aw, o, hcl: (ow / o) / (aw / hcl) * 300, ["22.92", "77.08", O_, "1.278"], "")
    chk("E sensitivity: 103.2 with the muriatic gas at 3/4", float((D("22.92") / D(O_)) / (D("77.08") / (F(3, 4) * D("1.278"))) * 300), 77.48, 0.01)
    chk("E deviations from the memoir's own simple ratios: 49.5, 108.9, 204.7, 103.2 against 50, 100, 200, 100 (3 : 1 scale)",
        (float(F("49.5") / 50 - 1) * 100, float(F("108.9") / 100 - 1) * 100, float(F("204.7") / 200 - 1) * 100), (-1.0, 8.9, 2.35), 0.0001)
    for pair in (("38.35", "61.65"), ("43.98", "56.02"), ("28.19", "71.81"), ("63.30", "36.70"), ("44.05", "55.95"), ("29.50", "70.50"),
                 ("22.92", "77.08"), ("73.34", "26.66")):
        chk("E sum of %s + %s" % pair, D(pair[0]) + D(pair[1]), 100)


# ------------------------------------------------------------------------------------------------ F. the sulphurous chain
def sec_f():
    prec_all("F 2 x 2,265 + 1,10359 (printed 5,63359)", "5.63359", lambda s2, o: 2 * s2 + o, ["2.265", O_], "HD")
    c, lo, hi = prec_all("F oxygen per 100 sulphur, 100 x oxygen / (2,265 - oxygen) (printed 95,02)", "95.02",
                         lambda s2, o: 100 * o / (s2 - o), ["2.265", O_], "HD")
    chk("F computed", float(c), 95.0216, 0.0001)
    chk("F density of the acid if sulphur : oxygen = 100 : 92", float(F(O_) * (1 + F(100, 92))), 2.30314, 0.000005)
    chk("F 138 x 2/3 and 114 x 2/3", (F(138) * 2 / 3, F(114) * 2 / 3), (92, 76))
    chk("F 138 x 2/3 with 138 at its half-unit", (float(F("137.5") * 2 / 3), float(F("138.5") * 2 / 3)), (91.6667, 92.3333), 0.0001)
    chk("F SO3 of Klaproth: 238 and 100 / 138", float(100 / F(138)), 0.72464, 0.00001)


# ------------------------------------------------------------------------------------------------ G. the abstract
def sec_g():
    chk("G 1 / 0,9569 and 1 / 0,9678 (the Bulletin prints 1 : 1,054 and 1 : 1,045)", (float(1 / F("0.9569")), float(1 / F("0.9678"))), (1.045, 1.033), 0.0005)
    chk("G the Bulletin's 2,480 against the memoir's 2,468: difference and per cent", (float(F("2.480") - F("2.468")), float((F("2.480") / F("2.468") - 1) * 100)), (0.012, 0.4862), 0.0001)
    chk("G Cruickshanks' 1 : 1,045 is 1 / 0,9569", float(1 / F("0.9569")), 1.045, 0.0005)
    chk("G the widths of the two bounds of 10.1 (item 10.2) and their ratio", (0.4015, 3.4, 3.4 / 0.4015), (float(F("200.0335") - F("199.6320")), float(F("201.541") - F("198.141")), 8.468), 0.01)
    chk("G the second row of Table 10.3: 2,468 is 0.00005 below the bound's lower end 2.46805", float(F("2.46805") - F("2.468")), 0.00005, 1e-9)
    chk("G the water by weight: distance of 88.286 from 86.733 (points)", float(F("88.2865") - F("86.733")), 1.5535, 0.0001)
    chk("G oxymuriatic 103.30: bound", tuple(round(float(x), 3) for x in bound(lambda ow, aw, o, hcl: (ow / o) / (aw / hcl) * 300, ["22.92", "77.08", O_, "1.278"])[1:]), (103.234, 103.374), 0.002)
    chk("G sulphurous chain bound 94.98 to 95.06", tuple(round(float(x), 2) for x in bound(lambda s2, o: 100 * o / (s2 - o), ["2.265", O_])[1:]), (94.98, 95.06), 0.005)
    chk("G 2.30314 against Kirwan's 2.265 (per cent)", float((F("2.30314") / F("2.265") - 1) * 100), 1.68, 0.005)
    chk("G the cinnabar trial 93 of sulphurous gas from 100 of oxygen is 7 per cent below 100", float(F(93, 100) - 1), -0.07, 1e-9)
    chk("G Chenevix 77.5 + 22.5", F("77.5") + F("22.5"), 100)
    chk("G the Bulletin's 100 muriatic : 49.5 oxygen gives muriatic per oxygen 2.02; the memoir's 300 : 100 gives 3",
        (float(F(100) / F("49.5")), float(F(300, 100))), (2.0202, 3.0), 0.0001)


def main():
    sec_a(); sec_b(); sec_c(); sec_d(); sec_e(); sec_f(); sec_g()
    if VERBOSE:
        for n in NOTES:
            print(n)
    finish("ep101_numbers")


main()
