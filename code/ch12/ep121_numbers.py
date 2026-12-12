"""Episode 12.1 (Paris, 1815 to 1818. The table that moved, and the prize): every number of ch12/ep121.md that is not a printed
number of a source. Run from ROOT:   python -X utf8 -I code/ch12/ep121_numbers.py        (add -v to list every result)
Standalone: inline data, Fractions, math and SymPy only. The printed data are the ones read from the page images of Annales de chimie
et de physique, tome 7 (pp. 118, 120, 123, 126, 134, 136) and from the German translation of 1894 (p. 38, mark [250]); the Bulletin des
sciences of June 1815 gives the two sentences of section C.

Precision rule (chapters 6 to 10, no exception): the bound of a computed number comes from the half-unit of EVERY printed input of the
computation (derived here from the digits of each input string). A label or a count has half-width 0. Flags of a comparison of a printed
number P with a computed number C, where hp is the half-unit of the last printed digit of P:
  H = |C - P| <= hp        (the print is a rounding of C)
  U = hp < |C - P| <= 2 hp (a near miss: one unit of the last digit at most)
  D = P lies inside the data bound [lo, hi] of C
No flag at all is a real difference. A range over a premise is a SENSITIVITY and is never called a bound.
Sections: A dates, weekdays, intervals, ages; B Tableau 1; C the three printings; D the eight pairs of p. 118; E the hydrostatic
relation of p. 126; F the measurement of p. 134; G Tableau 2; H the hydrogen footnote of pp. 122 to 123. Last line: PASS."""
import itertools
import sys
import calendar
from fractions import Fraction as F
from datetime import date
import sympy as sp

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
    """ins: printed strings (half-unit derived) or tuples (value, half-width). Returns (computed, lo, hi)."""
    vals, halves = [], []
    for x in ins:
        if isinstance(x, tuple):
            vals.append(F(x[0]))
            halves.append(F(x[1]))
        else:
            vals.append(D(x))
            halves.append(hw(x))
    free = [i for i, h in enumerate(halves) if h != 0]
    c = fn(*vals)
    lo = hi = c
    for s in itertools.product([-1, 1], repeat=len(free)):
        v = list(vals)
        for i, sg in zip(free, s):
            v[i] = vals[i] + sg * halves[i]
        r = fn(*v)
        lo, hi = min(lo, r), max(hi, r)
    return c, lo, hi


def flags(label, printed, fn, ins, want):
    """H, U, D flags of a printed number against the value computed from printed inputs; asserted."""
    N[0] += 1
    c, lo, hi = bound(fn, ins)
    p, hp = D(printed), hw(printed)
    got = ""
    if abs(c - p) <= hp:
        got += "H"
    elif abs(c - p) <= 2 * hp:
        got += "U"
    if lo <= p <= hi:
        got += "D"
    if got != want:
        FAILS.append(label)
        print("FAIL flags", label, repr(got), "want", repr(want), "computed", float(c), "bound", float(lo), float(hi), "print", printed)
    say("flags", label, "computed %.5f bound [%.5f, %.5f] print %s -> %s" % (float(c), float(lo), float(hi), printed, got))
    return c, lo, hi


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def add_ym(d, years, months):
    mm = d.month - 1 + months
    y, m = d.year + years + mm // 12, mm % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def ymd(d1, d2):
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    months = 0
    while add_ym(d1, y, months + 1) <= d2:
        months += 1
    return y, months, (d2 - add_ym(d1, y, months)).days


# ---------------------------------------------------------------------------------------------------------------------------
# A. dates, weekdays, intervals, ages
# ---------------------------------------------------------------------------------------------------------------------------
def secA():
    for (y, m, d), w in {(1815, 5, 29): "Monday", (1818, 3, 2): "Monday", (1818, 3, 16): "Monday", (1818, 2, 21): "Saturday",
                         (1811, 1, 7): "Monday", (1818, 7, 27): "Monday", (1819, 4, 12): "Monday", (1823, 4, 1): "Tuesday",
                         (1821, 2, 15): "Thursday", (1818, 2, 23): "Monday"}.items():
        truth("weekday %04d-%02d-%02d" % (y, m, d), wd(y, m, d) == w)
    for a, b, n in [((1815, 5, 29), (1818, 3, 2), 1008), ((1818, 3, 2), (1818, 3, 16), 14), ((1815, 5, 29), (1818, 3, 16), 1022),
                    ((1818, 2, 21), (1818, 3, 16), 23), ((1818, 2, 23), (1818, 3, 16), 21), ((1818, 3, 16), (1819, 4, 12), 392),
                    ((1811, 1, 7), (1818, 3, 16), 2625), ((1818, 3, 16), (1818, 7, 27), 133)]:
        chk("days %s to %s" % (a, b), (date(*b) - date(*a)).days, n)
    # join 0 (the last paragraph of chapter 11): April 1823 back to Monday 29 May 1815; the cahier of Annales 85 dated Sunday 31 Jan. 1813
    chk("29 May 1815 to Tuesday 1 April 1823 (the example day of chapter 11)", (date(1823, 4, 1) - date(1815, 5, 29)).days, 2864)
    chk("7 January 1811 to 29 May 1815", (date(1815, 5, 29) - date(1811, 1, 7)).days, 1603)
    chk("7 January 1811 to Sunday 31 January 1813", (date(1813, 1, 31) - date(1811, 1, 7)).days, 755)
    chk("31 January 1813 to 29 May 1815", (date(1815, 5, 29) - date(1813, 1, 31)).days, 848)
    truth("31 January 1813 is a Sunday", wd(1813, 1, 31) == "Sunday")
    chk("observed 340.889 minus Laplace's 337.715 (chapter 11)", D("340.889") - D("337.715"), D("3.174"))
    # ages: Petit born Sunday 2 Oct. 1791 (Biot, p. 327); Dulong "au commencement de 1785" (Arago): the day is not printed;
    # 12 or 13 Feb. 1785 comes from a later source (SEC) and is a sensitivity only
    truth("Petit born on a Sunday", wd(1791, 10, 2) == "Sunday")
    chk("Petit on 29 May 1815", ymd(date(1791, 10, 2), date(1815, 5, 29)), (23, 7, 27))
    chk("Petit on 16 March 1818", ymd(date(1791, 10, 2), date(1818, 3, 16)), (26, 5, 14))
    chk("Dulong (12 Feb. 1785, SEC) on 16 March 1818", ymd(date(1785, 2, 12), date(1818, 3, 16)), (33, 1, 4))
    chk("Dulong (13 Feb. 1785, SEC) on 16 March 1818", ymd(date(1785, 2, 13), date(1818, 3, 16)), (33, 1, 3))
    # the year of the title page against the months of the numbers: 1817 on the title page, February to April 1818 in the cahiers
    truth("title page 1817 is one year before the cahiers of 1818", 1818 - 1817 == 1)


# ---------------------------------------------------------------------------------------------------------------------------
# B. Tableau 1 (p. 120): the air reading from the volume of one mass of air
# ---------------------------------------------------------------------------------------------------------------------------
T1 = [(-36, "0.8650", "-36"), (0, "1.0000", "0"), (100, "1.3750", "100"), (150, "1.5576", "148.70"), (200, "1.7389", "197.05"),
      (250, "1.9189", "245.05"), (300, "2.0976", "292.70"), (360, "2.3125", "350.00")]
T1FLAG = {-36: "HD", 0: "HD", 100: "HD", 150: "UD", 200: "UD", 250: "UD", 300: "UD", 360: "HD"}
AIR = {}   # mercury reading -> (computed air reading, lo, hi) by the book's relation


def secB():
    for tm, V, ta in T1:
        # the relation of this book: the air reading is proportional to the increase of volume, 100 at the volume of the row 100
        c, lo, hi = flags("T1 air reading at mercury %d" % tm, ta, lambda v, v100: 100 * (v - 1) / (v100 - 1), [V, "1.3750"], T1FLAG[tm])
        AIR[tm] = (c, lo, hi)
        say("   row", tm, "computed", float(c), "print", ta, "print minus computed", float(D(ta) - c))
    # the pattern of the four middle rows: the print is above the computed value
    truth("print minus computed at 150, 200, 250, 300 is positive: 0.0067, 0.0100, 0.0100, 0.0067",
          [round(float(D(ta) - AIR[tm][0]), 4) for tm, V, ta in T1 if tm in (150, 200, 250, 300)] == [0.0067, 0.01, 0.01, 0.0067])
    # the width of the data bound of one air reading (half-units of V and of V(100))
    for tm in (150, 200, 250, 300):
        c, lo, hi = AIR[tm]
        say("   bound width at", tm, float(lo), float(hi), float(hi - c))
    # the table has a row at 100 and at 0 only between -36 and 150: no printed row between 0 and 100
    truth("no row of Tableau 1 between 0 and 100", not any(0 < tm < 100 for tm, _, _ in T1))
    truth("the span of the comparison below 100 is 136 degrees, as 'plus de 130 degres' (p. 118)", 100 - (-36) == 136 and 136 > 130)
    # the span of the table in the mercury scale: the memoir says about 400 degrees
    truth("span of Tableau 1: 360 - (-36) = 396, 'environ 400'", 360 - (-36) == 396)


# ---------------------------------------------------------------------------------------------------------------------------
# C. the three printings of the difference, mercury reading minus air reading
# ---------------------------------------------------------------------------------------------------------------------------
def secC():
    prints1818 = {150: "148.70", 200: "197.05", 250: "245.05", 300: "292.70", 360: "350.00"}
    d1818 = {k: F(k) - D(v) for k, v in prints1818.items()}
    chk("differences of the 1818 columns", [d1818[k] for k in (150, 200, 250, 300, 360)], [F("1.30"), F("2.95"), F("4.95"), F("7.30"), F("10.00")])
    # the bound of each difference: the mercury reading is a label (half-width 0); the air reading is a print with half-unit 0.005
    for k, v in prints1818.items():
        c, lo, hi = bound(lambda a, k=k: F(k) - a, [v])
        say("   1818 difference at", k, float(c), "bound", float(lo), float(hi))
        chk("half-width of a printed difference at %d" % k, (hi - lo) / 2, F(1, 200))
    # the same difference from the volumes through the relation of section B (all printed inputs at their half-unit)
    for k in (150, 200, 250, 300):
        V = dict((a, b) for a, b, _ in T1)[k]
        c, lo, hi = bound(lambda v, v100, k=k: F(k) - 100 * (v - 1) / (v100 - 1), [V, "1.3750"])
        say("   difference from the volumes at", k, float(c), "bound", float(lo), float(hi))
    # 1815 (Bulletin, p. 110): 300 - 8 1/3 ; 1816 (translation p. 38, mark [250]): rows with the difference printed
    chk("1815: air reading at mercury 300", F(300) - F(25, 3), F(875, 3))
    truth("875/3 is 291.67 to two decimals", round(float(F(875, 3)), 2) == 291.67)
    p1816 = {150: ("148.70", "1.30"), 200: ("187.05", "2.95"), 250: ("244.17", "5.83"), 300: ("291.77", "8.23")}
    bad = [k for k, (a, d) in p1816.items() if F(k) - D(a) != D(d)]
    truth("1816: only the row 200 has an air print that disagrees with its printed difference", bad == [200])
    chk("1816: the air reading that the difference 2.95 needs at mercury 200", F(200) - D("2.95"), D("197.05"))
    chk("1816: the print 187.05 is lower than that by", D("197.05") - D("187.05"), 10)
    chk("1816: the print 187.05 gives a difference of", F(200) - D("187.05"), D("12.95"))
    chk("1816 and 1818 agree at 150 (air print)", D("148.70") - D("148.70"), 0)
    chk("1816 and 1818 agree at 200 once 197.05 is read", D("197.05") - D("197.05"), 0)
    # the revisions
    chk("revision of the difference at 300, 1815 to 1816", F(25, 3) - D("8.23"), F(31, 300))
    truth("31/300 = 0.10333", round(float(F(31, 300)), 5) == 0.10333)
    chk("revision at 300, 1816 to 1818", D("8.23") - D("7.30"), D("0.93"))
    chk("revision at 300, 1815 to 1818", F(25, 3) - D("7.30"), F(31, 30))
    truth("31/30 = 1.03333", round(float(F(31, 30)), 5) == 1.03333)
    chk("revision at 250, 1816 to 1818", D("5.83") - D("4.95"), D("0.88"))
    chk("0.93 over the half-width 0.01 of a difference of two printed differences", D("0.93") / D("0.01"), 93)
    chk("0.88 over the same half-width", D("0.88") / D("0.01"), 88)
    chk("revision 0.93 as a per cent of the 1818 difference 7.30 (2 decimals)", round(float(D("0.93") / D("7.30") * 100), 2), F("12.74"), F("0.0001"))
    chk("revision 0.88 as a per cent of the 1818 difference 4.95 (2 decimals)", round(float(D("0.88") / D("4.95") * 100), 2), F("17.78"), F("0.0001"))
    chk("half-unit of a reading rounded to the nearest third of a degree", F(1, 6), F("0.1667"), F("0.0001"))
    truth("8.23 lies inside 8 1/3 plus or minus 1/6 (a sensitivity, not a bound)", abs(F(25, 3) - D("8.23")) <= F(1, 6))
    chk("air reading for mercury 300, 1818 minus 1816", D("292.70") - D("291.77"), D("0.93"))
    chk("air reading for mercury 250, 1818 minus 1816", D("245.05") - D("244.17"), D("0.88"))
    # a pattern of the 1818 column (comparison by this book): the differences at 100, 150, 200, 250, 300 are 0, 1.30, 2.95, 4.95, 7.30;
    # the first differences (50 degrees apart) are 1.30, 1.65, 2.00, 2.35 and the second differences are 0.35 each
    dl = [F(0), D("1.30"), D("2.95"), D("4.95"), D("7.30")]
    fd = [dl[i + 1] - dl[i] for i in range(4)]
    sd = [fd[i + 1] - fd[i] for i in range(3)]
    chk("first differences of delta at 50-degree steps", fd, [D("1.30"), D("1.65"), D("2.00"), D("2.35")])
    chk("second differences of delta", sd, [D("0.35")] * 3)
    for k, (i0, nm) in enumerate(((0, "100-150-200"), (1, "150-200-250"), (2, "200-250-300"))):
        ins = [x for x in ("0", "1.30", "2.95", "4.95", "7.30")][i0:i0 + 3]
        c, lo, hi = bound(lambda x, y, z: z - 2 * y + x, [(0, 0) if v == "0" else v for v in ins])
        say("   second difference", nm, float(c), float(lo), float(hi))
        truth("0.35 lies in the data bound of the second difference %s" % nm, lo <= D("0.35") <= hi)
    # delta = 0.00007 u^2 + 0.0225 u, u = t_Hg - 100: exact at 150, 200, 250, 300; at 360 it gives 10.582 against the print 10.00
    qa, qb = D("0.00007"), D("0.0225")
    for tm, want in ((150, "1.30"), (200, "2.95"), (250, "4.95"), (300, "7.30")):
        chk("quadratic delta at %d" % tm, qa * (tm - 100) ** 2 + qb * (tm - 100), D(want))
    chk("quadratic delta at 360", qa * 260 ** 2 + qb * 260, D("10.582"))
    chk("the print 10.00 below the quadratic at 360 by", qa * 260 ** 2 + qb * 260 - D("10.00"), D("0.582"))
    # the 1816 column does not follow the same quadratic at 250
    chk("1816 delta at 250 minus the quadratic", D("5.83") - (qa * 150 ** 2 + qb * 150), D("0.88"))
    # the second sentence of the Bulletin: air 300 = mercury 310; the first: mercury 300 = air 291.67
    chk("Bulletin: the mercury interval 300 to 310 against the air interval", F(310 - 300) / (F(300) - F(875, 3)), F(6, 5))
    truth("Bulletin slope 1.2 mercury degrees per air degree", F(10) / (F(300) - F(875, 3)) == F(6, 5))
    slope = (F(360) - F(300)) / (D("350.00") - D("292.70"))
    truth("1818 slope between mercury 300 and 360 is 1.0471", round(float(slope), 4) == 1.0471)
    slope2 = (F(300) - F(250)) / (D("292.70") - D("245.05"))
    truth("1818 slope between mercury 250 and 300 is 1.0493", round(float(slope2), 4) == 1.0493)
    interp = 300 + (F(300) - D("292.70")) / (D("350.00") - D("292.70")) * 60
    chk("mercury reading at air 300 by interpolation between the rows 300 and 360 of 1818", interp, D("307.64"), D("0.005"))
    truth("p. 137 prints 307.64: interpolation 307.6440", round(float(interp), 4) == 307.644)
    chk("the Bulletin's 310 minus the interpolation", F(310) - interp, F(236, 100), D("0.005"))
    airat310 = D("292.70") + F(10) * (D("350.00") - D("292.70")) / 60
    chk("air reading for mercury 310 by the same interpolation", airat310, D("302.25"), D("0.005"))
    # exact: 300 + 7.3 * 60 / 57.3 = 300 + 438/57.3
    chk("exact interpolation as a fraction", interp, F(300) + F(73, 10) * 60 / F("57.30"))
    # flag of the printed 307.64 against the interpolation, all inputs at their half-unit
    flags("p. 137 mercury reading at air 300", "307.64", lambda a300, a360: 300 + (300 - a300) / (a360 - a300) * 60, ["292.70", "350.00"], "HD")


# ---------------------------------------------------------------------------------------------------------------------------
# D. the eight pairs of p. 118
# ---------------------------------------------------------------------------------------------------------------------------
HG = ["-36.29", "-34.72", "-33.31", "-32.27", "-31.63", "-31.26", "-30.46", "-29.68"]
AI = ["-36.18", "-34.84", "-33.40", "-32.13", "-31.54", "-31.04", "-30.59", "-29.64"]


def secD():
    mm = sum(D(x) for x in HG) / 8
    am = sum(D(x) for x in AI) / 8
    chk("mean of the mercury readings, exact", mm, F(-12981, 400))
    chk("mean of the air readings, exact", am, D("-32.42"))
    flags("p118 mean mercury", "-32.452", lambda *xs: sum(xs) / 8, HG, "HD")
    flags("p118 mean air", "-32.420", lambda *xs: sum(xs) / 8, AI, "HD")
    dif = [D(x) - D(y) for x, y in zip(HG, AI)]
    chk("the eight differences", dif, [D("-0.11"), D("0.12"), D("0.09"), D("-0.14"), D("-0.09"), D("-0.22"), D("0.13"), D("-0.04")])
    truth("five differences are negative, three positive", sum(1 for x in dif if x < 0) == 5 and sum(1 for x in dif if x > 0) == 3)
    chk("mean difference, exact", sum(dif) / 8, F(-13, 400))
    chk("mean difference as a decimal", sum(dif) / 8, D("-0.0325"))
    chk("the two printed means differ by", D("-32.452") - D("-32.420"), D("-0.032"))
    chk("the largest negative and positive differences", [min(dif), max(dif)], [D("-0.22"), D("0.13")])
    # the half-unit of each print is 0.005, so each difference has a data bound of 0.01 on each side
    c, lo, hi = bound(lambda a, b: a - b, [HG[5], AI[5]])
    chk("data bound of one difference, half-width", (hi - lo) / 2, D("0.01"))
    c, lo, hi = bound(lambda *xs: sum(xs[:8]) / 8 - sum(xs[8:]) / 8, HG + AI)
    chk("data bound of the mean difference, half-width", (hi - lo) / 2, D("0.01"))
    truth("the mean difference -0.0325 is outside its data bound (3.25 times 0.01)", abs(sum(dif) / 8) > D("0.01"))
    # mean and spread of the differences (population sums, no modern constant)
    mean = sum(dif) / 8
    ss = sum((x - mean) ** 2 for x in dif)
    say("   sum of squares", float(ss), "sample variance", float(ss / 7))
    sd = float(ss / 7) ** 0.5
    truth("sample standard deviation of the eight differences is 0.1313", round(sd, 4) == 0.1313)
    # the eight mercury readings lie between -36.29 and -29.68: both columns are far from the label -32
    chk("range of the eight mercury readings", D("-29.68") - D("-36.29"), D("6.61"))
    chk("mean difference over the largest single difference (0.0325 / 0.22), 2 decimals", round(float(abs(sum(dif) / 8) / D("0.22")), 2), F("0.15"), F("0.0001"))
    truth("the eight readings lie between -36.29 and -29.68", min(D(x) for x in HG) == D("-36.29") and max(D(x) for x in HG) == D("-29.68"))


# ---------------------------------------------------------------------------------------------------------------------------
# E. the hydrostatic relation of p. 126, in symbols
# ---------------------------------------------------------------------------------------------------------------------------
def secE():
    h, hp, d, dp, v, vp, m, t0, t1 = sp.symbols("h hprime d dprime v vprime m t0 t1", positive=True)
    # printed: h d = h' d'  (equal pressures); d = m / v, d' = m / v' (one mass); printed result v' = v h'/h
    sol_vp = sp.solve(sp.Eq(h * (m / v), hp * (m / vp)), vp)[0]
    truth("SymPy: h d = h' d' with d = m/v and d' = m/v' gives v' = v h'/h", sp.simplify(sol_vp - v * hp / h) == 0)
    coef = (vp - v) / (v * (t1 - t0))
    got = sp.simplify(coef.subs(vp, v * hp / h) - (hp - h) / (h * (t1 - t0)))
    truth("SymPy: (v'-v)/(v (t'-t)) = (h'-h)/(h (t'-t))", got == 0)
    # the printed measurement of p. 134 uses t = 0 and t' = 100 and the heights h = r - (r-h), h' = r - (r-h')
    r, a, b = sp.symbols("r a b", positive=True)       # r the height of the mark, a = r-h, b = r-h'
    hh, hhp = r - a, r - b
    truth("SymPy: h' - h = a - b for h = r - a, h' = r - b", sp.simplify((hhp - hh) - (a - b)) == 0)


# ---------------------------------------------------------------------------------------------------------------------------
# F. the measurement of p. 134 at 100 degrees
# ---------------------------------------------------------------------------------------------------------------------------
def secF():
    r, a, b = D("0.58250"), D("0.03855"), D("0.02875")
    h, hp = r - a, r - b
    chk("h = r - (r - h)", h, D("0.54395"))
    chk("h' = r - (r - h')", hp, D("0.55375"))
    chk("h' - h", hp - h, D("0.00980"))
    coef = (hp - h) / (h * 100)
    den = 1 / coef
    truth("the denominator is 5550.51 (the memoir prints 5550)", round(float(den), 2) == 5550.51)
    chk("denominator as an exact fraction: 100 h / (h'-h)", den, 100 * D("0.54395") / D("0.00980"))
    # data bound from the half-unit of the three printed lengths (0.000005 m each)
    c, lo, hi = bound(lambda r_, a_, b_: 100 * (r_ - a_) / (a_ - b_), ["0.58250", "0.03855", "0.02875"])
    say("   denominator", float(c), "bound", float(lo), float(hi))
    truth("data bound of the denominator: 5544.8 to 5556.3", (round(float(lo), 1), round(float(hi), 1)) == (5544.8, 5556.3))
    truth("the printed 5550 lies in the data bound", lo <= 5550 <= hi)
    truth("flag U (outside the half-unit 0.5 of the integer print, inside one unit)", 0.5 < abs(den - 5550) <= 1)
    flags("p134 denominator of the mean coefficient", "5550", lambda r_, a_, b_: 100 * (r_ - a_) / (a_ - b_), ["0.58250", "0.03855", "0.02875"], "UD")
    # the authors: an error of 2 or 3 tenths of a millimetre on r gives 2 or 3 units on the denominator
    for mm_, want in ((F(2, 10), 2.04), (F(3, 10), 3.06)):
        dr = mm_ / 1000
        dn = 100 * dr / (a - b)
        say("   error on r of", float(mm_), "mm changes the denominator by", float(dn))
        truth("error of %s mm on r: change of the denominator %.2f" % (mm_, want), round(float(dn), 2) == want)
    # sensitivity: a vernier reading of 1/50 mm on each of the two heights (the memoir, p. 132); NOT a bound of the printed value,
    # because the memoir's 5550 is the mean of many measures (footnote p. 136: extreme values 5547 and 5552 at 100 degrees)
    c, lo, hi = bound(lambda r_, a_, b_: 100 * (r_ - a_) / (a_ - b_), [(F("0.58250"), 0), (F("0.03855"), F(1, 50000)), (F("0.02875"), F(1, 50000))])
    say("   sensitivity, one reading of 1/50 mm on each of the two heights:", float(lo), float(hi))
    truth("sensitivity: denominator 5527.7 to 5573.5 if the two readings carry 0.02 mm", (round(float(lo), 1), round(float(hi), 1)) == (5527.7, 5573.5))
    # the mean coefficient as a number per degree
    truth("mean coefficient = 0.00018016 per degree", round(float(coef), 8) == 0.00018016)
    # the note added at p. 154: Lavoisier and Laplace, 1/5412 as printed before, 1/5522 after the correction (one digit damaged on the
    # scan, read 5522 by this book), against the memoir's 1/5550
    chk("5550 - 5522", 5550 - 5522, 28)
    chk("5550 - 5412", 5550 - 5412, 138)
    chk("28 as a per cent of 5550 (2 decimals)", round(28 / 5550 * 100, 2), F("0.50"), F("0.0001"))
    chk("138 as a per cent of 5550 (2 decimals)", round(138 / 5550 * 100, 2), F("2.49"), F("0.0001"))
    # sensitivity of the denominator to r: dN/dr = 100 / (h' - h)
    chk("change of the denominator per 0.1 mm of r", F(100) / D("0.00980") * F(1, 10000), F("1.0204"), F("0.0001"))
    truth("the spread of the footnote extremes at 100 degrees (5) is smaller than the sensitivity +-23 of one pair of readings",
          5 < 23)
    # the maximum and minimum values of the footnote at 100 degrees, as denominators
    chk("spread of the denominators at 100 degrees", 5552 - 5547, 5)
    truth("the mean 5550 lies between 5547 and 5552", 5547 <= 5550 <= 5552)


# ---------------------------------------------------------------------------------------------------------------------------
# G. Tableau 2 and the scale of uniform dilatation of mercury
# ---------------------------------------------------------------------------------------------------------------------------
def secG():
    # the relation of this book: the reading of a thermometer whose indication is proportional to the increase of volume of mercury,
    # with 100 at 100: the volume increase at air temperature t is t / N(t) (relative to the volume at 0), so reading = 5550 t / N(t)
    t, Nt, N100 = sp.symbols("t N N100", positive=True)
    Vinc = lambda tt, nn: tt / nn
    reading = 100 * Vinc(t, Nt) / Vinc(100, N100)
    truth("SymPy: 100 (t/N) / (100/N100) = N100 t / N", sp.simplify(reading - N100 * t / Nt) == 0)
    for tt, NN, pr, w in [(100, "5550", "100", "HD"), (200, "5425", "204.61", "HD"), (300, "5300", "314.15", "HD")]:
        flags("T2 uniform temperature at air %d" % tt, pr, lambda n100, n, tt=tt: tt * n100 / n, ["5550", NN], w)
    chk("200 x 5550 / 5425", F(200) * 5550 / 5425, F(222000, 1085))
    truth("204.608 and 314.151", round(float(F(200) * 5550 / 5425), 3) == 204.608 and round(float(F(300) * 5550 / 5300), 3) == 314.151)
    # the extremes of the footnote (p. 136): maximum and minimum of the coefficient, as denominators
    EXT = {100: (5547, 5552, 5550), 200: (5419, 5431, 5425), 300: (5289, 5309, 5300)}
    for tt, (lo_, hi_, mean) in EXT.items():
        truth("the mean denominator lies between the extremes at %d" % tt, lo_ <= mean <= hi_)
    sp_ = {tt: round(float(F(hi_ - lo_, mean) * 100), 2) for tt, (lo_, hi_, mean) in EXT.items()}
    truth("spread of the extremes as a percentage of the mean: 0.09, 0.22, 0.38", sp_ == {100: 0.09, 200: 0.22, 300: 0.38})
    # reading of the uniform scale at the extremes of the denominator (a spread of repeated measures, not a bound)
    for tt in (200, 300):
        lo_, hi_, mean = EXT[tt]
        a1, a2 = tt * F(5550) / hi_, tt * F(5550) / lo_
        say("   uniform reading at air", tt, "with the extreme denominators:", float(a1), float(a2))
    r300 = (300 * F(5550) / 5309, 300 * F(5550) / 5289)
    truth("uniform reading at air 300 with the extreme denominators: 313.6 to 314.8",
          (round(float(r300[0]), 1), round(float(r300[1]), 1)) == (313.6, 314.8))
    # p. 137: the uniform scale reads 314.15, the ordinary mercury thermometer 307.64, when the air thermometer reads 300
    chk("margins of hydrogen 2.1003 to the air extremes, in half-units 0.00005", [(D("2.1027") - D("2.1003")) / D("0.00005"), (D("2.1003") - D("2.0948")) / D("0.00005")], [48, 110])
    chk("314.15 minus 307.64", D("314.15") - D("307.64"), D("6.51"))
    # the difference of the two readings is not one measurement: 307.64 is the interpolation of section C, 314.15 a computed scale
    c, lo, hi = bound(lambda a, b: a - b, ["314.15", "307.64"])
    chk("data bound of 6.51, half-width", (hi - lo) / 2, D("0.01"))
    truth("the extremes at 300 move the uniform reading by 0.6, about a tenth of 6.51", abs(float(r300[1]) - 314.151) < 0.7 and abs(float(r300[0]) - 314.151) < 0.7)


# ---------------------------------------------------------------------------------------------------------------------------
# H. the hydrogen footnote of pp. 122 to 123
# ---------------------------------------------------------------------------------------------------------------------------
def secH():
    H2, lo, hi, tab = D("2.1003"), D("2.0948"), D("2.1027"), D("2.0976")
    truth("hydrogen 2.1003 lies between the printed air extremes 2.0948 and 2.1027", lo <= H2 <= hi)
    truth("the air volume of Tableau 1 at mercury 300 (2.0976) lies between the same extremes", lo <= tab <= hi)
    chk("width of the extremes", hi - lo, D("0.0079"))
    truth("0.0079 is 0.38 per cent of 2.0976", round(float((hi - lo) / tab * 100), 2) == 0.38)
    chk("hydrogen minus the Tableau 1 value", H2 - tab, D("0.0027"))
    chk("upper extreme minus hydrogen", hi - H2, D("0.0024"))
    chk("hydrogen minus lower extreme", H2 - lo, D("0.0055"))
    truth("hydrogen is 0.13 per cent above the Tableau 1 value", round(float((H2 - tab) / tab * 100), 2) == 0.13)


def main():
    secA()
    secB()
    secC()
    secD()
    secE()
    secF()
    secG()
    secH()
    if FAILS:
        print("FAILED:", FAILS)
        sys.exit(1)
    print("checks:", N[0])
    print("PASS")


main()
