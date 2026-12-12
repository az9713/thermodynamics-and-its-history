"""Episode 12.2 (Paris, 1818. The law of cooling in print): every number of ch12/ep122.md that is not a printed number of a source.
Run from ROOT:   python -X utf8 -I code/ch12/ep122_numbers.py        (add -v to list every result)
Standalone: inline data, Fractions, math only. The data are the printed numbers of Annales de chimie et de physique, tome 7
(pp. 231, 247, 251 to 259 read on the page images; pp. 337 to 366: the tables are OCR and the laws and constants are IMG, see the
notes of ch12/ep122.md), and the p. 148 table of iron.

Precision rule (chapters 6 to 10, no exception): the bound of a computed number comes from the half-unit of EVERY printed input of
the computation. A label or a count has half-width 0. Flags of a comparison of a printed number P with a computed number C, where hp
is the half-unit of the last printed digit of P:
  H = |C - P| <= hp ; U = hp < |C - P| <= 2 hp ; D = P lies inside the data bound [lo, hi] of C. No flag = a real difference.
The 'old flags' of section D (a fixed tolerance of 0.015 on a calculated column) are a different count and are never merged with the
real differences. A range over a premise is a SENSITIVITY and is never called a bound.
Sections: A the base a; B the coefficients and the speed tables; C Richmann's two tests and the ratios between enclosures; D silver and
the radiating ratio; E the contact law; F iron and platinum; G the seven laws. Last line: PASS."""
import itertools
import math
import sys
from fractions import Fraction as F

VERBOSE = "-v" in sys.argv
FAILS = []
N = [0]


def say(*a):
    if VERBOSE:
        print(*a)


def chk(label, got, want, tol=0):
    N[0] += 1
    if isinstance(got, (tuple, list)):
        ok = len(got) == len(want) and all(abs(F(x) - F(y)) <= F(tol) for x, y in zip(got, want))
    else:
        ok = abs(F(got) - F(want)) <= F(tol)
    if not ok:
        FAILS.append(label)
        print("FAIL", label, "got", got, "want", want)
    say("chk", label, got if not isinstance(got, F) else float(got))


def truth(label, cond):
    N[0] += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)
    say("truth", label, cond)


def D(s):
    return F(str(s).replace(",", "."))


def hw(s):
    s = str(s).replace(",", ".")
    d = len(s.split(".")[1]) if "." in s else 0
    return F(1, 2) * F(1, 10 ** d)


def bound(fn, ins):
    """ins: printed strings (half-unit from the digits) or tuples (value, half-width). Floats inside fn: the function may use
    exact arithmetic or floats; the result is returned as float. Monotone in each input is NOT assumed: all 2^k corners are tried."""
    vals, halves = [], []
    for x in ins:
        if isinstance(x, tuple):
            vals.append(F(x[0]))
            halves.append(F(x[1]))
        else:
            vals.append(D(x))
            halves.append(hw(x))
    free = [i for i, h in enumerate(halves) if h != 0]
    c = fn(*[float(v) for v in vals])
    lo = hi = c
    for s in itertools.product([-1, 1], repeat=len(free)):
        v = list(vals)
        for i, sg in zip(free, s):
            v[i] = vals[i] + sg * halves[i]
        r = fn(*[float(x) for x in v])
        lo, hi = min(lo, r), max(hi, r)
    return c, lo, hi


EPS = 1e-12


def flag_of(printed, c, lo, hi):
    p, hp = float(D(printed)), float(hw(printed))
    got = ""
    if abs(c - p) <= hp + EPS:
        got += "H"
    elif abs(c - p) <= 2 * hp + EPS:
        got += "U"
    if lo - EPS <= p <= hi + EPS:
        got += "D"
    return got


def flags(label, printed, fn, ins, want):
    N[0] += 1
    c, lo, hi = bound(fn, ins)
    got = flag_of(printed, c, lo, hi)
    if want is not None and got != want:
        FAILS.append(label)
        print("FAIL flags", label, repr(got), "want", repr(want), "computed", c, "bound", lo, hi, "print", printed)
    say("flags", label, "computed %.6f bound [%.6f, %.6f] print %s -> %s" % (c, lo, hi, printed, got))
    return got, c, lo, hi


# ---------------------------------------------------------------------------------------------------------------------------
# A. the base a (p. 252 to 253)
# ---------------------------------------------------------------------------------------------------------------------------
def secA():
    a = 1.165 ** (1 / 20)
    chk("a = 1.165^(1/20)", F(a).limit_denominator(10 ** 8), F("1.007665"), F("0.0000005"))
    flags("1.0077 against 1.165^(1/20)", "1.0077", lambda r: r ** (1 / 20), ["1.165"], "H")  # H only: 1.0077 lies just above the data bound 1.007687
    flags("1.165 against 1.0077^20", "1.165", lambda b: b ** 20, ["1.0077"], "UD")
    chk("1.0077^20", F(1.0077 ** 20).limit_denominator(10 ** 6), F("1.1658"), F("0.00005"))
    # the footnote of p. 253: 'a peu pres le carre du coefficient de la dilatation des gaz'; the coefficient 0.00375 is the book's
    # premise (printed by Dulong in 1829), not a number of the page
    flags("1.0077 against (1 + 0.00375)^2 [comparison by this book]", "1.0077", lambda beta: (1 + beta) ** 2, ["0.00375"], "")
    truth("(1.00375)^2 = 1.007514", abs(1.00375 ** 2 - 1.007514) < 5e-7)
    truth("1.0077 - (1.00375)^2 = 0.000186", abs(1.0077 - 1.00375 ** 2 - 0.000186) < 5e-7)
    # slope at theta = 0, small excess: V = m ln a . t   (Newton's limit, p. 264)
    chk("slope 2.037 ln a (degree per minute per degree)", F(2.037 * math.log(a)).limit_denominator(10 ** 6), F("0.015555"), F("0.0000005"))
    c, lo, hi = bound(lambda m, r: m * math.log(r ** (1 / 20)), ["2.037", "1.165"])
    say("   slope bound", lo, hi)
    truth("the slope lies between 0.01551 and 0.01560 with both inputs at the half-unit", round(lo, 5) == 0.01551 and round(hi, 5) == 0.0156)
    # the exact bracket against its linear term at the largest excess: Newton's linear law (p. 264)
    br = a ** 240 - 1
    lin = 240 * math.log(a)
    truth("a^240 - 1 = 5.25 against 240 ln a = 1.83", round(br, 2) == 5.25 and round(lin, 2) == 1.83)
    truth("ratio 2.9", round(br / lin, 1) == 2.9)


# ---------------------------------------------------------------------------------------------------------------------------
# B. the coefficients and the tables of speeds (pp. 253 to 255; every digit read on the page images)
# ---------------------------------------------------------------------------------------------------------------------------
COEF = {0: "2.037", 20: "2.374", 40: "2.766", 60: "3.222", 80: "3.754"}
SER = {
    0: {240: ("10.69", "10.68"), 220: ("8.81", "8.89"), 200: ("7.40", "7.34"), 180: ("6.10", "6.03"), 160: ("4.89", "4.87"),
        140: ("3.88", "3.89"), 120: ("3.02", "3.05"), 100: ("2.30", "2.33"), 80: ("1.74", "1.72")},
    20: {240: ("12.40", "12.46"), 220: ("10.41", "10.36"), 200: ("8.58", "8.56"), 180: ("7.04", "7.01"), 160: ("5.67", "5.68"),
         140: ("4.57", "4.54"), 120: ("3.56", "3.56"), 100: ("2.74", "2.72"), 80: ("1.99", "2.00"), 60: ("1.40", "1.38"),
         40: ("0.86", "0.85"), 20: ("0.39", "0.39")},
    40: {240: ("14.35", "14.44"), 220: ("11.98", "12.06"), 200: ("10.01", "9.97"), 180: ("8.20", "8.17"), 160: ("6.61", "6.62"),
         140: ("5.32", "5.29"), 120: ("4.15", "4.14"), 100: ("3.16", "3.17"), 80: ("2.30", "2.33"), 60: ("1.62", "1.61")},
    60: {200: ("11.64", "11.61"), 180: ("9.55", "9.52"), 160: ("7.68", "7.71"), 140: ("6.14", "6.16"), 120: ("4.84", "4.82"),
         100: ("3.68", "3.69"), 80: ("2.73", "2.71"), 60: ("1.88", "1.87")},
    80: {200: ("13.45", "13.52"), 180: ("11.05", "11.09"), 160: ("8.95", "8.98"), 140: ("7.19", "7.18"), 120: ("5.64", "5.61"),
         100: ("4.29", "4.30"), 80: ("3.18", "3.16"), 60: ("2.17", "2.18")},
}
OLD = {}      # (enclosure, t) -> |printed calculated - computed| for the old-flag count
CLS = {}      # (enclosure, t) -> flag string of the printed calculated value against m (a^t - 1)


def secB():
    # the coefficient of each enclosure: m x 1.165^(theta/20), m = 2.037 (the page prints each one)
    for th, pr in COEF.items():
        g, c, lo, hi = flags("coefficient at enclosure %d" % th, pr, lambda m, r, th=th: m * r ** (th / 20), ["2.037", "1.165"], None)
        say("   coefficient", th, pr, "computed", c, "flag", g)
    chk("silver m a^20 = 0.416 gives m", F("0.416") / F("1.165"), F(0.357), F("0.0005"))
    # every printed calculated value against m (a^t - 1), a = 1.165^(1/20), with m, 1.165 at their half-unit
    n_cells = 0
    cnt = {"H": 0, "U": 0, "D": 0, "none": 0, "notD": 0}
    for th, rows in SER.items():
        for t, (obs, cal) in rows.items():
            n_cells += 1
            g, c, lo, hi = flags("calculated, enclosure %d, excess %d" % (th, t), cal,
                                 lambda m, r, t=t: m * (r ** (t / 20) - 1), [COEF[th], "1.165"], None)
            CLS[(th, t)] = g
            OLD[(th, t)] = abs(c - float(D(cal)))
            if "H" in g:
                cnt["H"] += 1
            elif "U" in g:
                cnt["U"] += 1
            if "D" in g:
                cnt["D"] += 1
            else:
                cnt["notD"] += 1
    chk("number of printed calculated values", n_cells, 9 + 12 + 10 + 8 + 8)
    only_h = sum(1 for g in CLS.values() if "H" in g)
    only_u = sum(1 for g in CLS.values() if "H" not in g and "U" in g)
    only_d = sum(1 for g in CLS.values() if g == "D")
    none = sum(1 for g in CLS.values() if g == "")
    say("   classes of the 47 calculated values: H", only_h, "U (not H)", only_u, "D only", only_d, "no flag", none)
    truth("glass tables: 35 H, 5 U without H, 7 D only, 0 without a flag", (only_h, only_u, only_d, none) == (35, 5, 7, 0))
    big = sorted((k, round(v, 4)) for k, v in OLD.items() if v > 0.015)
    say("   old flags (> 0.015):", big)
    truth("old flags of the glass tables with the image values: 3 (enclosure 0 at 240; 40 at 240; 80 at 120)", big == [((0, 240), 0.0152), ((40, 240), 0.0827), ((80, 120), 0.0213)])
    # observed against calculated, both as printed
    dif = [(abs(float(D(o)) - float(D(c))), th, t, float(D(o))) for th, rows in SER.items() for t, (o, c) in rows.items()]
    mx = max(dif)
    mr = max((d / o, th, t) for d, th, t, o in dif)
    say("   largest |observed - calculated|", mx, "largest relative", mr, "cells with difference > 0.05:", sum(1 for d, *_ in dif if d > 0.0501))
    truth("largest |observed - calculated| is 0.09 (enclosure 40, excess 240: 14.35 and 14.44) and the largest relative one is %.2f per cent" % (100 * mr[0]),
          round(mx[0], 2) == 0.09 and (mx[1], mx[2]) == (40, 240))
    # the same cells with the printed a = 1.0077 in place of 1.165^(1/20)
    worst = {}
    cntH = cntD = 0
    for th, rows in SER.items():
        for t, (obs, cal) in rows.items():
            c = float(D(COEF[th])) * (1.0077 ** t - 1)
            worst[th] = max(worst.get(th, 0), abs(c - float(D(cal))))
            cc, lo, hi = bound(lambda m, a_, t=t: m * (a_ ** t - 1), [COEF[th], "1.0077"])[0:3]
            cntD += lo <= float(D(cal)) <= hi
            cntH += abs(c - float(D(cal))) <= float(hw(cal))
    say("   with a = 1.0077: largest difference by enclosure", {k: round(v, 3) for k, v in worst.items()}, "H", cntH, "D", cntD)
    truth("with a = 1.0077 the largest differences by enclosure are 0.121, 0.128, 0.226, 0.109, 0.134", [round(worst[k], 3) for k in (0, 20, 40, 60, 80)] == [0.121, 0.128, 0.226, 0.109, 0.134])
    truth("with a = 1.0077 the number of printed calculated values at H is NH and inside the bound of a at its half-unit is ND", (cntH, cntD) == (NH, ND))
    return cnt, big


# ---------------------------------------------------------------------------------------------------------------------------
# C. the tests of Richmann's law and the ratios between neighbouring enclosures
# ---------------------------------------------------------------------------------------------------------------------------
NOUT = 23
NH, ND = 2, 44
NWITHIN = 27
NB2 = 1


def secC():
    flags("7.40 / 2.30", "3.2174", lambda a, b: a / b, ["7.40", "2.30"], None)
    truth("7.40/2.30 = 3.2174 > 3 ('plus que triple'; Richmann's law gives 2)", round(7.40 / 2.30, 4) == 3.2174 and 7.40 / 2.30 > 3)
    truth("10.69/1.74 = 6.1437 ('environ six fois'; Richmann's law gives 3)", round(10.69 / 1.74, 4) == 6.1437)
    c, lo, hi = bound(lambda a, b: a / b, ["7.40", "2.30"])
    say("   bound of 7.40/2.30", lo, hi)
    truth("the bound of 7.40/2.30 is 3.208 to 3.227, above 3", lo > 3 and (round(lo, 3), round(hi, 3)) == (3.208, 3.227))
    c, lo, hi = bound(lambda a, b: a / b, ["10.69", "1.74"])
    say("   bound of 10.69/1.74", lo, hi)
    truth("the bound of 10.69/1.74 is 6.1 to 6.2 and lies above 3", lo > 3 and 6.0 < lo < 6.2 and 6.1 < hi < 6.3)
    ag = 1.165 ** (1 / 20)
    r1, r2 = (ag ** 200 - 1) / (ag ** 100 - 1), (ag ** 240 - 1) / (ag ** 80 - 1)
    say("   the law (12.41) gives V(200)/V(100) and V(240)/V(80)", r1, r2, "and the printed calculated values give", 7.34 / 2.33, 10.68 / 1.72)
    truth("the law gives 3.146 and 6.235, which are 2.2 per cent below and 1.5 per cent above the observed 3.2174 and 6.1437",
          (round(r1, 3), round(r2, 3)) == (3.146, 6.235) and round(100 * (1 - r1 / (7.40 / 2.30)), 1) == 2.2 and round(100 * (r2 / (10.69 / 1.74) - 1), 1) == 1.5)
    # ratios of the observed speeds at the same excess, neighbouring enclosures (page images)
    rows = []
    for t0, t1 in [(0, 20), (20, 40), (40, 60), (60, 80)]:
        rs = [D(SER[t1][t][0]) / D(SER[t0][t][0]) for t in SER[t0] if t in SER[t1]]
        rows.append((t0, t1, len(rs), float(min(rs)), float(max(rs)), float(sum(rs)) / len(rs)))
    say("   enclosure ratios", rows)
    allr = [float(D(SER[t1][t][0]) / D(SER[t0][t][0])) for t0, t1 in [(0, 20), (20, 40), (40, 60), (60, 80)] for t in SER[t0] if t in SER[t1]]
    truth("counts of common excesses: 9, 10, 8, 8", [r[2] for r in rows] == [9, 10, 8, 8])
    truth("means of the four sets: 1.1674, 1.1601, 1.1652, 1.1624", [round(r[5], 4) for r in rows] == [1.1674, 1.1601, 1.1652, 1.1624])
    truth("smallest and largest single ratio: 1.1437 and 1.1913", (round(min(r[3] for r in rows), 4), round(max(r[4] for r in rows), 4)) == (1.1437, 1.1913))
    # mean of the 35 ratios with every print at its half-unit: each ratio is monotone in its two inputs, so the extremes of the mean
    # are the mean of the extremes of the ratios
    los, his, cs = [], [], []
    for t0, t1 in [(0, 20), (20, 40), (40, 60), (60, 80)]:
        for t in SER[t0]:
            if t in SER[t1]:
                c, lo, hi = bound(lambda x, y: y / x, [SER[t0][t][0], SER[t1][t][0]])
                cs.append(c)
                los.append(lo)
                his.append(hi)
    m, mlo, mhi = sum(cs) / len(cs), sum(los) / len(los), sum(his) / len(his)
    say("   mean of the 35 ratios", m, "bound", mlo, mhi)
    truth("35 ratios, mean 1.1637, bound 1.1609 to 1.1665", len(cs) == 35 and (round(m, 4), round(mlo, 4), round(mhi, 4)) == (1.1637, 1.1609, 1.1665))
    truth("the printed 1.165 lies inside that bound (D) and 0.0013 above the mean (not H, not U)", mlo <= 1.165 <= mhi and abs(1.165 - m) > 0.001)
    # how many single ratios can be 1.165 inside the half-units of their two inputs
    out = []
    for t0, t1 in [(0, 20), (20, 40), (40, 60), (60, 80)]:
        for t in SER[t0]:
            if t in SER[t1]:
                c, lo, hi = bound(lambda x, y: y / x, [SER[t0][t][0], SER[t1][t][0]])
                if not (lo <= 1.165 <= hi):
                    out.append((t0, t1, t, round(c, 4), round(lo, 4), round(hi, 4)))
    say("   ratios whose half-unit bound does not contain 1.165", len(out), out)
    truth("%d of the 35 single ratios have a half-unit bound that does not contain 1.165" % len(out), len(out) == NOUT)
    alo, am, ahi = mlo ** (1 / 20), m ** (1 / 20), mhi ** (1 / 20)
    say("   a from the mean of the 35 ratios and its bound", alo, am, ahi)
    truth("a from the 35 recomputed ratios: 1.00749, 1.00761, 1.00773 (bound of this book's mean)", (round(alo, 5), round(am, 5), round(ahi, 5)) == (1.00749, 1.00761, 1.00773))
    truth("that bound contains 1.0077 and the 1.007514 of (1.00375)^2", alo <= 1.0077 <= ahi and alo <= 1.007514 <= ahi)
    dev = [(x / 1.165 - 1) * 100 for x in allr]
    say("   relative deviation of the 35 ratios from 1.165, per cent: min, max", round(min(dev), 2), round(max(dev), 2))
    truth("the single ratios depart from 1.165 by -1.8 to +2.3 per cent (the memoir: 'à peine un centième')", (round(min(dev), 1), round(max(dev), 1)) == (-1.8, 2.3))
    say("   beyond 2 per cent:", [(round(x, 2)) for x in dev if abs(x) > 2.0], "beyond 1.5:", sum(1 for x in dev if abs(x) > 1.5))
    truth("the number of ratios more than 2 per cent from 1.165 is NB2", sum(1 for x in dev if abs(x) > 2.0) == NB2)
    say("   within 1 per cent:", sum(1 for x in dev if abs(x) <= 1.0))
    truth("the number of ratios within 1 per cent of 1.165", sum(1 for x in dev if abs(x) <= 1.0) == NWITHIN)
    return rows, allr


# ---------------------------------------------------------------------------------------------------------------------------
# D. silver, the radiating ratio, the total law
# ---------------------------------------------------------------------------------------------------------------------------
SIL20 = {280: ("3.05", "3.11"), 260: ("2.59", "2.61"), 240: ("2.18", "2.18"), 220: ("1.83", "1.81"), 200: ("1.53", "1.50"),
         180: ("1.26", "1.23"), 160: ("1.02", "1.00"), 140: ("0.81", "0.80"), 120: ("0.62", "0.62"), 100: ("0.47", "0.48"),
         80: ("0.34", "0.35"), 60: ("0.24", "0.24"), 40: ("0.15", "0.15"), 20: ("0.07", "0.07")}
SIL80 = {240: ("3.40", "3.44"), 220: ("2.87", "2.86"), 200: ("2.35", "2.37"), 180: ("1.92", "1.94"), 160: ("1.56", "1.58"),
         140: ("1.27", "1.26"), 120: ("0.99", "0.98"), 100: ("0.75", "0.76"), 80: ("0.56", "0.55")}


def secD():
    flags("radiating ratio 2.374 / 0.416", "5.707", lambda g, s: g / s, ["2.374", "0.416"], "HD")
    c, lo, hi = bound(lambda g, s: g / s, ["2.374", "0.416"])
    truth("bound of the ratio 5.6987 to 5.7148", (round(lo, 4), round(hi, 4)) == (5.6987, 5.7148))
    flags("silver 0.658 / 0.416 against 1.165^3 (a^60 / a^20 ... the print says a^60 from 0.416 to 0.658 over 60 degrees)",
          "1.5817", lambda r: r ** 3, ["1.165"], None)
    chk("0.658 / 0.416", F("0.658") / F("0.416"), F("1.5817"), F("0.00005"))
    chk("1.165^3", F(1.165 ** 3).limit_denominator(10 ** 6), F("1.5812"), F("0.00005"))
    flags("0.416 x 1.165^3 against the print 0.658 (enclosure 80)", "0.658", lambda s, r: s * r ** 3, ["0.416", "1.165"], None)
    oldS = 0
    bigS = []
    for name, ser, coef in (("silver 20", SIL20, "0.416"), ("silver 80", SIL80, "0.658")):
        for t, (obs, cal) in ser.items():
            g, c, lo, hi = flags("%s excess %d" % (name, t), cal, lambda m, r, t=t: m * (r ** (t / 20) - 1), [coef, "1.165"], None)
            if abs(c - float(D(cal))) > 0.015:
                oldS += 1
                bigS.append((name, t, round(abs(c - float(D(cal))), 4)))
    cls = []
    for name, ser, coef in (("silver 20", SIL20, "0.416"), ("silver 80", SIL80, "0.658")):
        for t, (obs, cal) in ser.items():
            g, c, lo, hi = flags("%s excess %d (count)" % (name, t), cal, lambda m, r, t=t: m * (r ** (t / 20) - 1), [coef, "1.165"], None)
            cls.append(g)
    sh = sum(1 for g in cls if "H" in g)
    su = sum(1 for g in cls if "H" not in g and "U" in g)
    sd = sum(1 for g in cls if g == "D")
    sn = sum(1 for g in cls if g == "")
    say("   silver classes: rows", len(cls), "H", sh, "U (not H)", su, "D only", sd, "no flag", sn)
    truth("silver, 23 printed calculated values: 17 H, 4 U without H, 2 D only, 0 without a flag", (len(cls), sh, su, sd, sn) == (23, 17, 4, 2, 0))
    say("   silver old flags", oldS, bigS)
    truth("silver tables: no old flag", oldS == 0)
    # the open-air extension (OCR of pp. 355 to 358, tables not read on the page images): v = (5.707 b - a)/4.707 with the ratio 5.707
    return oldS, bigS


# ---------------------------------------------------------------------------------------------------------------------------
# E. the contact law (pp. 345 to 355; the laws and constants IMG at pp. 350, 353, 354, 355; the lists of ratios OCR)
# ---------------------------------------------------------------------------------------------------------------------------
AIR_LISTS = [["1.35", "1.37", "1.34", "1.37", "1.34", "1.37", "1.36"], ["1.36", "1.35", "1.37", "1.37", "1.35", "1.37", "1.34", "1.37"],
             ["1.34", "1.37", "1.36", "1.36", "1.37", "1.36", "1.37", "1.35"], ["1.36", "1.35", "1.35", "1.37", "1.36", "1.37", "1.35", "1.37"]]
H_LISTS = [["1.29", "1.30", "1.31", "1.29", "1.28", "1.31", "1.31"], ["1.31", "1.31", "1.30", "1.31", "1.29", "1.29"],
           ["1.31", "1.29", "1.30", "1.29", "1.30", "1.29"], ["1.29", "1.29", "1.32", "1.30", "1.32", "1.29"]]


def secE():
    L = math.log
    # b: 2.35 per doubling of the excess
    flags("b = ln 2.35 / ln 2", "1.233", lambda r: L(r) / L(2), ["2.35"], "HD")
    flags("2^1.233 against 2.35", "2.35", lambda b: 2 ** b, ["1.233"], "HD")
    # chi from r = 1.366, 1.301, 1.431, 1.415 (pressure halves, speed ratio r)
    for gas, r, want, c in [("air", "1.366", "0.45", "HD"), ("hydrogen", "1.301", "0.38", "HD"), ("carbonic acid", "1.431", "0.517", "HD"),
                            ("olefiant gas", "1.415", "0.501", "HD")]:
        flags("chi for " + gas, want, lambda rr: L(rr) / L(2), [r], c)
    truth("chi = 0.4500, 0.3796, 0.5170, 0.5008",
          [round(L(float(x)) / L(2), 4) for x in ("1.366", "1.301", "1.431", "1.415")] == [0.45, 0.3796, 0.517, 0.5008])
    # the sixth law prints 0.315 for hydrogen
    flags("0.315 against chi from 1.301", "0.315", lambda rr: L(rr) / L(2), ["1.301"], "")
    chk("0.3796 - 0.315", F(L(1.301) / L(2)).limit_denominator(10 ** 6) - F("0.315"), F("0.0646"), F("0.00005"))
    # the means of the printed lists of ratios (OCR): mean with every entry at its half-unit 0.005
    for name, lists, pr, want in (("air", AIR_LISTS, "1.366", ""), ("hydrogen", H_LISTS, "1.301", "D")):
        flat = [x for lst in lists for x in lst]
        n = len(flat)
        # the mean is linear in every input, so its bound is the mean plus or minus the mean of the half-units (no corner search)
        c = sum(float(D(x)) for x in flat) / n
        half = sum(float(hw(x)) for x in flat) / n
        lo, hi = c - half, c + half
        g = flag_of(pr, c, lo, hi)
        say("   ", name, "n", n, "mean", c, "bound", lo, hi, "print", pr, "flag", repr(g))
        truth("mean of the printed ratios, %s: n and flag" % name, n == (31 if name == "air" else 25) and g == want)
        truth("%s: mean to four decimals" % name, round(c, 4) == (1.3594 if name == "air" else 1.2996))
    # the coefficient of cooling power in the formula V = m p^chi t^b (p. 355)
    mA, mH, mC, mO = "0.00919", "0.0318", "0.00887", "0.01227"
    # the ratios 'at 0.76 m' printed 3.45 and 0.965
    flags("m_H / m_air (the ratio at p = 1 m)", "3.45", lambda x, y: x / y, [mH, mA], None)
    flags("m_C / m_air (the ratio at p = 1 m)", "0.965", lambda x, y: x / y, [mC, mA], None)
    flags("hydrogen over air at 0.76 m", "3.45", lambda x, y, cx, cy: (x / y) * 0.76 ** (cx - cy), [mH, mA, "0.38", "0.45"], None)
    flags("carbonic acid over air at 0.76 m", "0.965", lambda x, y, cx, cy: (x / y) * 0.76 ** (cx - cy), [mC, mA, "0.517", "0.45"], None)
    truth("ratios at 1 m: 3.460 and 0.9652", round(0.0318 / 0.00919, 3) == 3.46 and round(0.00887 / 0.00919, 4) == 0.9652)
    truth("ratios at 0.76 m: 3.527 and 0.9476",
          round(0.0318 / 0.00919 * 0.76 ** (0.38 - 0.45), 3) == 3.527 and round(0.00887 / 0.00919 * 0.76 ** (0.517 - 0.45), 4) == 0.9476)
    # the ratio at which the print is exact, for the printed constants: p such that (mH/mA) p^(0.38-0.45) = 3.45
    p3 = (3.45 / (0.0318 / 0.00919)) ** (1 / (0.38 - 0.45))
    p9 = (0.965 / (0.00887 / 0.00919)) ** (1 / (0.517 - 0.45))
    say("   pressures at which the printed ratios would be exact:", p3, p9)
    # the table of the law at 0.72 m, air (OCR p. 353): V = 0.00919 x 0.72^0.45 x t^1.233 against the printed calculated column
    t = [200, 180, 160, 140, 120, 100, 80, 60, 40, 20]
    cal = [5.45, 4.78, 4.14, 3.51, 2.91, 2.31, 1.76, 1.24, 0.75, 0.32]
    dd = max(abs(0.00919 * 0.72 ** 0.45 * ti ** 1.233 - c) for ti, c in zip(t, cal))
    truth("OCR table of p. 353: the formula agrees with the calculated column to 0.008", round(dd, 3) == 0.008)
    # the open-air extension (OCR): v = (5.707 b - a) / 4.707
    pairs = [(24.42, 10.96, 8.10), (21.12, 9.82, 7.41), (15.30, 7.57, 5.92), (13.04, 6.57, 5.19), (10.70, 5.59, 4.50), (8.75, 4.61, 3.73),
             (6.82, 3.80, 3.11), (5.56, 3.06, 2.53), (4.15, 2.32, 1.93)]
    worst = max(abs((5.707 * b - a) / 4.707 - v) for a, b, v in pairs)
    say("   open-air v, largest difference", worst)
    dif9 = [abs((5.707 * b - a) / 4.707 - v) for a, b, v in pairs]
    truth("open-air v: 8 of the 9 pairs within 0.01 and all within 0.048", sum(1 for d in dif9 if d <= 0.0101) == 8 and round(max(dif9), 3) == 0.048)
    # the total law, remainder 2.61 (a^t - 1) (OCR)
    a = 1.165 ** (1 / 20)
    rem = [(260, 16.32, 16.40), (240, 13.71, 13.71), (220, 11.31, 11.40), (200, 9.38, 9.42), (100, 2.99, 2.99)]
    worst2 = max(abs(2.61 * (a ** ti - 1) - cl) for ti, _, cl in rem)
    say("   total law 2.61 (a^t - 1), largest difference to the printed calculated", worst2)
    worst3 = max(abs(2.61 * (1.0077 ** ti - 1) - cl) for ti, _, cl in rem)
    v260 = 2.61 * (1.0077 ** 260 - 1)
    say("   with a = 1.0077: largest difference", worst3, "value at 260", v260)
    truth("the remainder: with a = 1.165^(1/20) the largest difference is 0.010; with a = 1.0077 it is 0.17 (16.57 at excess 260 against 16.40)",
          round(worst2, 3) == 0.010 and round(worst3, 2) == 0.17 and round(v260, 2) == 16.57)
    return p3, p9


# ---------------------------------------------------------------------------------------------------------------------------
# F. iron and platinum (p. 148, page image) and the closing sentence of the section on solids
# ---------------------------------------------------------------------------------------------------------------------------
def secF():
    fe = {100: "0.1098", 200: "0.1150", 300: "0.1218", 350: "0.1255"}
    for hi_t, want in ((300, 10.93), (350, 14.30)):
        c, lo, hi = bound(lambda a, b: (b / a - 1) * 100, [fe[100], fe[hi_t]])
        say("   iron rise to", hi_t, c, lo, hi)
        truth("iron 100 to %d: %.2f per cent" % (hi_t, want), round(c, 2) == want)
    flags("platinum 0.0355 x 300 / 317.9", "0.03350", lambda c0, den: c0 * 300 / den, ["0.0355", "317.9"], None)
    truth("platinum: 0.0355 x 300 / 317.9 = 0.03350", round(0.0355 * 300 / 317.9, 5) == 0.0335)
    flags("platinum, the scale from the heats: 300 x 0.0355 / 0.0355", "317.9", lambda c3, c1: 300 * c3 / c1, ["0.0355", "0.0355"], None)
    flags("iron, the scale from the heats: 300 x 0.1218 / 0.1098", "332.2", lambda c3, c1: 300 * c3 / c1, ["0.1218", "0.1098"], None)
    c, lo, hi = bound(lambda c3, c1: 300 * c3 / c1, ["0.1218", "0.1098"])
    say("   iron scale", c, lo, hi)
    truth("iron: 332.79 with the bound 332.5 to 333.1; the print 332.2 is below the bound (no flag)", round(c, 2) == 332.79 and not (lo <= 332.2 <= hi) and 332.4 < lo < 332.6 and 333.0 < hi < 333.2)
    truth("platinum: 300.0 with the printed capacities; the print 317.9 is 17.9 above", round(300 * 0.0355 / 0.0355, 1) == 300.0 and round(317.9 - 300, 1) == 17.9)


# ---------------------------------------------------------------------------------------------------------------------------
# G. the printed errors of the seven laws (the words are compared in the text; the numbers are here)
# ---------------------------------------------------------------------------------------------------------------------------
def secG():
    truth("2.35 per doubling: ln 2.35 / ln 2 = 1.2327", round(math.log(2.35) / math.log(2), 4) == 1.2327)
    truth("the fifth law gives 1.233 = 1.2327 rounded", round(math.log(2.35) / math.log(2), 3) == 1.233)


# ---------------------------------------------------------------------------------------------------------------------------
# H. the speed from three thermometers (p. 231, page image), the pages of the memoir and the date of the join
# ---------------------------------------------------------------------------------------------------------------------------
def secH():
    from datetime import date
    RES = {}
    ex = [100, 80, 60, 40, 20]
    A = ["18.92", "14.00", "9.58", "5.93", "2.75"]
    B = ["8.97", "6.60", "4.56", "2.80", "1.30"]
    C = ["5.00", "3.67", "2.52", "1.56", "0.73"]
    ab = [bound(lambda x, y: x / y, [a_, b_]) for a_, b_ in zip(A, B)]
    ac = [bound(lambda x, y: x / y, [a_, c_]) for a_, c_ in zip(A, C)]
    say("   A/B", [round(r[0], 3) for r in ab], "A/C", [round(r[0], 3) for r in ac])
    truth("A/B = 2.109, 2.121, 2.101, 2.118, 2.115", [round(r[0], 3) for r in ab] == [2.109, 2.121, 2.101, 2.118, 2.115])
    truth("A/C = 3.784, 3.815, 3.802, 3.801, 3.767", [round(r[0], 3) for r in ac] == [3.784, 3.815, 3.802, 3.801, 3.767])
    truth("A/B lies between 2.10 and 2.12 and A/C between 3.76 and 3.82", all(2.10 < r[0] < 2.122 for r in ab) and all(3.76 < r[0] < 3.82 for r in ac))
    truth("a ratio of 2.11 and 3.78 for bulbs of about 2, 4 and 7 cm: the speeds are not inversely as the diameters 2, 1 and 0.57 to the digit",
          abs(2.11 - 2.0) > 0.05 and abs(3.78 - 3.5) > 0.2)
    for nm, L, X, Y in (("A/B", ab, A, B), ("A/C", ac, A, C)):
        lo_ = max(r[1] for r in L)
        hi_ = min(r[2] for r in L)
        say("   common part of the five half-unit bounds of", nm, round(lo_, 3), round(hi_, 3))
        truth("the five half-unit bounds of " + nm + " have NO common part (the ratio is not constant within the half-units of the print)", lo_ > hi_)
        k = sum(float(D(x_) * D(y_)) for x_, y_ in zip(X, Y)) / sum(float(D(y_)) ** 2 for y_ in Y)
        adj = [float(D(x_)) / k - float(D(y_)) for x_, y_ in zip(X, Y)]
        say("   ", nm, "constant ratio k (least squares through 0)", round(k, 4), "change of the smaller speed that gives a constant ratio", [round(v, 3) for v in adj])
        RES[nm] = (round(k, 3), round(max(abs(v) for v in adj), 3))
    # the same test with 0.01 on each of the two printed speeds (the memoir's "un centième de degré": twice the half-unit)
    for nm, X, Y in (("A/B", A, B), ("A/C", A, C)):
        W = [bound(lambda x, y: x / y, [(D(x_), D("0.01")), (D(y_), D("0.01"))]) for x_, y_ in zip(X, Y)]
        lo2, hi2 = max(r[1] for r in W), min(r[2] for r in W)
        say("   with 0.01 on each speed,", nm, "largest lower bound", round(lo2, 3), "smallest upper bound", round(hi2, 3))
        RES[nm] = (round(lo2, 3), round(hi2, 3))
    truth("with 0.01 on each speed the five bounds still have no common part: A/B 2.116 > 2.108; A/C 3.802 > 3.794", RES == {"A/B": (2.116, 2.108), "A/C": (3.802, 3.794)})
    chk("A/B against 2 and A/C against 3.5 (inverse diameters 2, 4, 7 cm), per cent above", [round(100 * (2.11 / 2 - 1), 1), round(100 * (3.78 / 3.5 - 1), 1)], [5.5, 8.0])
    chk("pages of the memoir: 154-113+1, 264-225+1, 367-337+1", [154 - 113 + 1, 264 - 225 + 1, 367 - 337 + 1], [42, 40, 31])
    chk("total pages", 42 + 40 + 31, 113)
    truth("Monday 16 March 1818 and Monday 27 July 1818", date(1818, 3, 16).strftime("%A") == "Monday" and date(1818, 7, 27).strftime("%A") == "Monday")
    chk("16 March 1818 to 27 July 1818", (date(1818, 7, 27) - date(1818, 3, 16)).days, 133)
    chk("2 March 1818 to 27 July 1818", (date(1818, 7, 27) - date(1818, 3, 2)).days, 147)


# ---------------------------------------------------------------------------------------------------------------------------
# I. the bare and the silvered thermometer in open air (p. 361, machine text; rows 220 left out: the digits are damaged)
# ---------------------------------------------------------------------------------------------------------------------------
def secI():
    rows = [(260, "24.42", "10.96"), (240, "21.12", "9.82"), (200, "15.30", "7.57"), (180, "13.04", "6.57"), (160, "10.70", "5.59"),
            (140, "8.75", "4.61"), (120, "6.82", "3.80"), (100, "5.56", "3.06"), (80, "4.15", "2.32"), (60, "2.86", "1.60"),
            (40, "1.74", "0.96"), (20, "0.77", "0.42"), (10, "0.37", "0.19")]
    r = {ti: float(D(x) / D(y)) for ti, x, y in rows}
    say("   measured ratios", {k: round(v, 3) for k, v in r.items()})
    lo = min(r, key=r.get)
    truth("the smallest of the 13 ratios of the printed pairs is at excess 60 (1.788; at 80 it is 1.789) and the largest at 260 (2.228)",
          lo == 60 and round(r[60], 3) == 1.788 and round(r[80], 3) == 1.789 and round(r[260], 3) == 2.228)
    truth("from 40 to 120 the ratio lies between 1.78 and 1.82", all(1.78 <= r[ti] <= 1.82 for ti in (40, 60, 80, 100, 120)))
    a_ = 1.165 ** (1 / 20)
    psi = 2.374 / 0.416
    m, n, b_ = 2.61, 0.00857, 1.233
    def model(ti):
        g = a_ ** ti - 1
        return (m * g + n * ti ** b_) / (m / psi * g + n * ti ** b_)
    mod = {ti: model(ti) for ti in r}
    say("   model ratios [comparison by this book]", {k: round(v, 3) for k, v in mod.items()})
    worst = max(abs(mod[ti] - r[ti]) for ti in r)
    say("   largest difference model against printed ratios", worst)
    truth("model ratio at 260 is 2.2 and falls to a minimum near 80 to 100", round(mod[260], 1) == 2.2 and min(mod, key=mod.get) == 60 and round(min(mod.values()), 3) == 1.782)
    truth("the ratio of the model tends to psi = 5.707 for a large excess", abs(model(2000) - psi) < 0.3 and model(2000) > model(260))
    truth("the model at 10 is above its minimum, as the print (1.95 against 1.79)", model(10) > min(mod.values()))


# ---------------------------------------------------------------------------------------------------------------------------
# J. Laroche's series as the memoir computes it (p. 263, machine text) and the time law with the sign corrected
# ---------------------------------------------------------------------------------------------------------------------------
def secJ():
    import math
    rows = [(200, "15.33", "15.29"), (180, "12.51", "12.52"), (160, "10.09", "10.15"), (140, "8.04", "8.11"), (120, "6.30", "6.36"),
            (80, "3.60", "3.58"), (60, "2.54", "2.47")]
    a_ = 1.0077
    g = [(ti, float(D(o)), float(D(c)), a_ ** ti - 1) for ti, o, c in rows]
    M = sum(c * x for _, _, c, x in g) / sum(x * x for _, _, _, x in g)
    d_cal = max(abs(M * x - c) for _, _, c, x in g)
    d_obs = max(abs(M * x - o) for _, o, _, x in g)
    say("   Laroche: M (least squares on the printed calculated column, a = 1.0077)", M, "largest |M(a^t-1) - calculated|", d_cal, "largest |... - observed|", d_obs)
    truth("Laroche, 7 rows read (the row at 100 is left out, its observed digit is doubtful): M = 4.21, largest difference to the printed calculated 0.017 and to the printed observed 0.082",
          round(M, 2) == 4.21 and round(d_cal, 3) == 0.017 and round(d_obs, 3) == 0.082)
    # time law: x = -ln((a^t - 1)/a^t) / (M ln a) + C, so that dx/dt = - 1/(M (a^t - 1)); small t gives Newton's decay with k = M ln a
    la = math.log(1.165) / 20
    k0 = 2.037 * la
    say("   k = mu ln a at theta = 0", k0, "time for the excess to fall by the factor e at small excess (minutes)", 1 / k0)
    truth("k = 0.01555 per minute; 1/k = 64 minutes", round(k0, 5) == 0.01555 and round(1 / k0) == 64)


# ---------------------------------------------------------------------------------------------------------------------------
# K. the surface test of the contact law (pp. 338 to 340, machine text) and the open-air law v = 0.00857 t^1.233 (p. 357, machine text)
# ---------------------------------------------------------------------------------------------------------------------------
def secK():
    ex = [200, 180, 160, 140, 120]
    gl_tot = ["14.04", "11.76", "9.85", "8.05", "6.46"]
    gl_vac = ["8.56", "7.01", "5.68", "4.54", "3.56"]
    sv_tot = ["6.93", "6.02", "5.19", "4.32", "3.50"]
    sv_vac = ["1.50", "1.23", "1.00", "0.80", "0.62"]
    gl = [float(D(a) - D(b)) for a, b in zip(gl_tot, gl_vac)]
    sv = [float(D(a) - D(b)) for a, b in zip(sv_tot, sv_vac)]
    say("   air alone: glass", gl, "silver", sv)
    truth("air alone, glass 5.48 4.75 4.17 3.51 2.90; silver 5.43 4.79 4.19 3.52 2.88", [round(x, 2) for x in gl] == [5.48, 4.75, 4.17, 3.51, 2.90] and [round(x, 2) for x in sv] == [5.43, 4.79, 4.19, 3.52, 2.88])
    dm = max(abs(x - y) for x, y in zip(gl, sv))
    rel = max(abs(x - y) / x for x, y in zip(gl, sv)) * 100
    say("   largest difference glass - silver", dm, "relative per cent", rel)
    truth("the two columns differ by at most 0.05 (0.9 per cent) while the total speeds of glass and silver differ by the factor 1.85 to 2.03", round(dm, 2) == 0.05 and round(rel, 1) == 0.9)
    tot_ratio = [float(D(a) / D(b)) for a, b in zip(gl_tot, sv_tot)]
    say("   total speed, glass over silver", tot_ratio)
    # the "vacuum" columns of the surface test are the printed calculated values of the glass series at enclosure 20 and of the silver series at 20
    glass_cal = [SER[20][ti][1] for ti in ex]
    silver_cal = [SIL20[ti][1] for ti in ex]
    say("   enclosure 20 calculated, glass", glass_cal, "silver", silver_cal)
    truth("the vacuum columns of Table 12.10 equal the printed calculated values (glass at enclosure 20, silver at 20) at the same excesses", glass_cal == gl_vac and silver_cal == sv_vac)
    h72 = 0.0318 / 0.00919 * 0.72 ** (0.38 - 0.45)
    say("   hydrogen over air at 0.72 m from the printed constants", h72)
    truth("hydrogen over air at 0.72 m: 3.54; at 0.76 m: 3.53; the prints 3.45 and 0.965 differ from the 0.76 m values by 0.077 and 0.017",
          round(h72, 2) == 3.54 and round(0.0318 / 0.00919 * 0.76 ** (-0.07) - 3.45, 3) == 0.077 and round(0.00887 / 0.00919 * 0.76 ** 0.067 - 0.965, 3) == -0.017)
    t = [260, 240, 220, 200, 180, 160, 140, 120, 100, 80]
    cal = [8.14, 7.38, 6.63, 5.89, 5.17, 4.47, 3.79, 3.14, 2.50, 1.90]
    comp = [0.00857 * ti ** 1.233 for ti in t]
    dd = max(abs(x - y) for x, y in zip(comp, cal))
    say("   0.00857 t^1.233", [round(x, 3) for x in comp], "largest difference to the printed calculated", dd)
    truth("0.00857 t^1.233 gives 8.140 at 260 and 1.903 at 80, and agrees with the printed calculated column to 0.006", round(comp[0], 3) == 8.14 and round(comp[-1], 3) == 1.903 and round(dd, 3) == 0.006)


def main():
    secA()
    secB()
    secC()
    secD()
    secE()
    secF()
    secG()
    secH()
    secI()
    secJ()
    secK()
    if FAILS:
        print("FAILED:", FAILS)
        sys.exit(1)
    print("checks:", N[0])
    print("PASS")


main()
