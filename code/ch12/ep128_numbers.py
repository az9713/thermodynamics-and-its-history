"""ep128_numbers.py: every number printed in episode 12.8 (the commission's text on the steam to 24 atmospheres, Annales tome 43, 1830).
Run from ROOT:  python -X utf8 -I code/ch12/ep128_numbers.py      (add -v to print each value)
Rule of the chapter: the bound of a computed number comes from the half-unit of EVERY printed input, entered as a string exactly as
printed (a decimal comma is read as a decimal point). Flags for a print p against a computed value c with the half-unit hp of p:
  H = |c - p| <= hp ; U = hp < |c - p| <= 2 hp ; D = p inside the data bound of the inputs.
A sensitivity is never called a bound.
Sections: A dates; B the pressure in atmospheres; C the four formulas of p. 108; D the adopted formula; E the pressures of p. 109, the
misprint and Perkins; F Boyle's rule (the series of pp. 88 to 89); G the boiler and the thermometers; H symbolic checks (SymPy).
"""
import sys
import math
import itertools
from fractions import Fraction as F
from datetime import date
import sympy as sp

VERBOSE = "-v" in sys.argv
N = [0]


def say(*a):
    if VERBOSE:
        print(*a)


def truth(label, cond):
    N[0] += 1
    assert cond, "FAIL: " + label


def D(s):
    return F(str(s).replace(",", "."))


def hw(s):
    s = str(s).replace(",", ".")
    d = len(s.split(".")[1]) if "." in s else 0
    return F(1, 2) * F(1, 10 ** d)


def corners(fn, ins):
    """ins: strings (printed, half-unit from the digits) or tuples (value, half-unit)."""
    vals = [D(x) if not isinstance(x, tuple) else F(str(x[0])) for x in ins]
    halves = [hw(x) if not isinstance(x, tuple) else F(str(x[1])) for x in ins]
    free = [i for i, h in enumerate(halves) if h != 0]
    c = fn(*vals)
    lo = hi = c
    for sg in itertools.product([-1, 1], repeat=len(free)):
        v = list(vals)
        for i, s in zip(free, sg):
            v[i] = vals[i] + s * halves[i]
        r = fn(*v)
        lo, hi = min(lo, r), max(hi, r)
    return c, lo, hi


def flags(printed, c, lo, hi):
    p, hp = D(printed), hw(printed)
    g = ""
    if abs(c - p) <= hp:
        g += "H"
    elif abs(c - p) <= 2 * hp:
        g += "U"
    if lo <= p <= hi:
        g += "D"
    return g


def fl(x):
    return float(x)


def days(a, b):
    return (date(*b) - date(*a)).days


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


# the table of p. 108 (IMG), as printed: n, f in metres of mercury, f in atmospheres of 0m,76, observed, cols (1) Tredgold, (2) Roche,
# (3) Coriolis, (4) adopted. Digits as printed (the page prints some of the temperatures with 2 decimals, some with 1, some with 0).
ROWS = [
    ("1", "1,62916", "2,14", "123,7", "123,54", "123,58", "123,45", "122,97"),
    ("3", "2,1816", "2,8705", "133,3", "133,54", "133,43", "133,34", "132,9"),
    ("5", "3,4759", "4,5735", "149,7", "150,39", "150,23", "150,3", "149,77"),
    ("8", "4,9383", "6,4977", "163,4", "164,06", "163,9", "164,1", "163,47"),
    ("9", "5,6054", "7,3755", "168,5", "169,07", "169,09", "169,3", "168,7"),
    ("15", "8,840", "11,632", "188,5", "188,44", "188,63", "189,02", "188,6"),
    ("21", "13,061", "17,185", "206,8", "206,15", "207,04", "207,43", "207,2"),
    ("22", "13,137", "17,285", "207,4", "206,3", "206,94", "207,68", "207,5"),
    ("25", "14,0634", "18,504", "210,5", "209,55", "210,3", "211,06", "210,8"),
    ("28", "16,3816", "21,555", "218,4", "216,29", "218,01", "218,66", "218,5"),
    ("30", "18,1894", "23,934", "224,15", "222,09", "233,4", "224,0", "224,02"),
]


def tred(f):  # col 1: t = 85 (f in cm Hg)^(1/6) - 75
    return 85 * (f * 100) ** (1 / 6) - 75


def roche(f, m=0.1644):  # col 2: t from 100 = 11 (log f - log 760) / (m - 0.03 (log f - log 760)), f in mm Hg
    u = math.log10(f * 1000) - math.log10(760)
    return 100 + 11 * u / (m - 0.03 * u)


def cori(a):  # col 3: t = (2.878 a^(1/5.355) - 1) / 0.01878, a in atmospheres, t from 0
    return (2.878 * a ** (1 / 5.355) - 1) / 0.01878


def adopted(a, c=0.7153):  # col 4: e = (1 + c t)^5, t from 100 in units of 100 degrees
    return 100 + 100 * (a ** 0.2 - 1) / c


def secA():
    truth("Dulong elected Mon. 27 Jan. 1823", wd(1823, 1, 27) == "Monday")
    truth("ordinance Thursday 9 Oct. 1823, 255 days after the election", wd(1823, 10, 9) == "Thursday" and days((1823, 1, 27), (1823, 10, 9)) == 255)
    truth("9 Oct. 1823 to 18 May 1828: 1683 days; 18 May 1828 is a Sunday", days((1823, 10, 9), (1828, 5, 18)) == 1683 and wd(1828, 5, 18) == "Sunday")
    say("A done")


def secB():
    out = {"H": 0, "U": 0, "D": 0, "none": 0}
    res = {}
    for n, f, a, o, t1, t2, t3, t4 in ROWS:
        c, lo, hi = corners(lambda x: x / F("0.76"), [f])
        g = flags(a, c, lo, hi)
        res[n] = (fl(c), fl(lo), fl(hi), g)
        say("B atm", n, fl(c), fl(lo), fl(hi), "print", a, g)
    truth("rows 1, 25, 28: H only (the print is within its own half-unit of the computed value; the data bound of the digits of f does not contain the print)", [res[n][3] for n in ("1", "25", "28")] == ["H", "H", "H"])
    truth("rows 3, 9, 15: H and D", all(res[n][3] == "HD" for n in ("3", "9", "15")))
    truth("rows 5, 8, 21, 22: U and D", all(res[n][3] == "UD" for n in ("5", "8", "21", "22")))
    truth("row 30: U only; the print 23,934 lies above the data bound 23.93335 to 23.93349", res["30"][3] == "U" and res["30"][2] < 23.934 and abs(res["30"][1] - 23.93335) < 1e-5 and abs(res["30"][2] - 23.93349) < 1e-5)
    truth("row 30: 18,1894 / 0,76 = 23.93342; the print is 0.00058 above it", abs(res["30"][0] - 23.93342) < 1e-5 and abs(23.934 - res["30"][0] - 0.00058) < 1e-5)
    truth("row 1: 1,62916 / 0,76 = 2.1436 and the print is 2,14 (H)", abs(res["1"][0] - 2.14363) < 1e-5)
    ratios = {}
    for n, f, a_, o, t1, t2, t3, t4 in ROWS:
        c = corners(lambda x: x / F("0.76"), [f])[0]
        ratios[n] = abs(c - D(a_)) / hw(a_)
    say("B |print - computed| in half-units:", {n: round(float(r), 2) for n, r in ratios.items()})
    truth("no printed atmosphere differs from f / 0.76 by more than 1.27 half-units of its own last digit (row 8: 1.26; row 30: 1.16); rows 5, 8, 21, 22 print below the computed value, row 30 above it",
          abs(float(max(ratios.values())) - 1.26) < 0.01 and max(ratios, key=ratios.get) == "8")
    dif = {n: abs(corners(lambda x: x / F("0.76"), [f])[0] - D(a_)) for n, f, a_, o, t1, t2, t3, t4 in ROWS}
    truth("difference of the print from f / 0.76: row 1 0.0036 atm (printed to 2 decimals); rows 3 to 30 at most 0.000579 atm (row 30), that is 0.44 mm of mercury",
          abs(float(dif["1"]) - 0.003632) < 1e-6 and max(float(v) for n, v in dif.items() if n != "1") < 0.00058 and abs(float(dif["30"]) - 0.000579) < 1e-6 and abs(float(dif["30"]) * 0.76 * 1000 - 0.44) < 0.005)
    return res


def secC():
    big = []
    for n, f, a, o, t1, t2, t3, t4 in ROWS:
        ff, aa = float(D(f)), float(D(a))
        d1, d2, d3, d4 = tred(ff) - float(D(t1)), roche(ff) - float(D(t2)), cori(aa) - float(D(t3)), adopted(aa) - float(D(t4))
        say("C row", n, "computed minus printed: col1 %.3f col2 %.3f col3 %.3f col4 %.3f" % (d1, d2, d3, d4))
        for tag, d in (("1", d1), ("2", d2), ("3", d3), ("4", d4)):
            if abs(d) > 0.2:
                big.append((n, tag, round(d, 3)))
    say("C beyond 0.2 degree:", big)
    truth("the reconstructed forms reproduce 44 printed numbers; three of them differ by more than 0.2 degree: row 28 col 1 (0.55), row 21 col 2 (-0.35), row 30 col 2 (-10.10)",
          big == [("21", "2", -0.347), ("28", "1", 0.55), ("30", "2", -10.104)] or (len(big) == 3 and {(n, t) for n, t, d in big} == {("21", "2"), ("28", "1"), ("30", "2")}))
    allc = sorted(abs(d) for d in [tred(float(D(f))) - float(D(t1)) for n, f, a, o, t1, t2, t3, t4 in ROWS] + [roche(float(D(f))) - float(D(t2)) for n, f, a, o, t1, t2, t3, t4 in ROWS] + [cori(float(D(a))) - float(D(t3)) for n, f, a, o, t1, t2, t3, t4 in ROWS] + [adopted(float(D(a))) - float(D(t4)) for n, f, a, o, t1, t2, t3, t4 in ROWS])
    truth("44 comparisons; the cut at 0.2 degree lies in an empty interval: the largest difference below it is 0.123 and the next above it is 0.347", len(allc) == 44 and abs(allc[40] - 0.123) < 5e-4 and abs(allc[41] - 0.347) < 5e-4 and sum(x > 0.2 for x in allc) == 3)
    r1 = float(D("123,7")) - roche(1.62916)
    r30 = float(D("224,15")) - roche(18.1894)
    truth("text of p. 105: the form of Roche with m = 0,1644 is 'en erreur que d'un degré à 24 atmosphères et d'un dixième seulement vers 2 atmosphères'; observed minus the form: 0.12 at row 1 (2.14 atm), 0.85 at row 30 (23.934 atm)", abs(r1 - 0.122) < 5e-3 and abs(r30 - 0.854) < 5e-3)
    # the misprint
    truth("row 30 col 2: the form gives 223.296 where 233,4 is printed: 10.10 apart; 223,4 would be 0.10 from the form", abs(roche(18.1894) - 223.296) < 1e-3 and abs(233.4 - roche(18.1894) - 10.104) < 1e-3 and abs(223.4 - roche(18.1894) - 0.104) < 1e-3)
    # Roche m = 0,1644: the footnote of p. 105 gives the mean from "sept observations choisies dans l'intervalle de 1 à 24 atmosphères"
    # with m = 0,1644 the form of col 2 reproduces 9 of the 11 rows to 0.12 degree:
    r2 = [abs(roche(float(D(f))) - float(D(t2))) for n, f, a, o, t1, t2, t3, t4 in ROWS if n != "30"]
    truth("col 2 without row 30: the largest difference of the reconstruction is 0.35 (row 21); 9 of 10 rows within 0.12", abs(max(r2) - 0.347) < 1e-3 and sum(x <= 0.12 for x in r2) == 9)
    say("C done")


def secD():
    # the adopted formula against col 4: the printed atmospheres and the printed coefficient 0,7153, each at its half-unit (corners)
    cnt = {}
    rows = {}
    for n, f, a, o, t1, t2, t3, t4 in ROWS:
        c, lo, hi = corners(lambda at, cc: 100 + 100 * (float(at) ** 0.2 - 1) / float(cc), [a, "0,7153"])
        g = flags(t4, c, lo, hi)
        d = c - float(D(t4))
        cnt[g] = cnt.get(g, 0) + 1
        rows[n] = (round(c, 3), round(d, 3), g, round(lo, 3), round(hi, 3))
        say("D adopted col 4 row", n, rows[n], "print", t4)
    say("D flags", cnt)
    truth("col 4 against the printed formula (atmospheres and 0,7153 at their half-units): H for rows 9, 15, 25; HD for row 30; U for rows 3, 8, 21, 28; UD for row 1; no flag for rows 5 and 22",
          {n: r[2] for n, r in rows.items()} == {"1": "UD", "3": "U", "5": "", "8": "U", "9": "H", "15": "H", "21": "U", "22": "", "25": "H", "28": "U", "30": "HD"})
    truth("col 4 row 5: bound 149.674 to 149.682 against the print 149,77 (computed 149.678, 0.092 below the print): a real difference", rows["5"][2] == "" and abs(rows["5"][1] + 0.092) < 1e-3 and rows["5"][3] == 149.674 and rows["5"][4] == 149.682)
    truth("col 4 row 22: bound 207.388 to 207.406 against the print 207,5 (computed 207.397, 0.103 below the print): a real difference", rows["22"][2] == "" and abs(rows["22"][1] + 0.103) < 1e-3 and rows["22"][3] == 207.388 and rows["22"][4] == 207.406)
    truth("no single coefficient fits col 4 to better than 0.103 degree: at 0,7153 the largest |computed - printed| is 0.103 (row 22), at 0,7150 it is 0.106, at 0,7147 it is 0.156",
          all(abs(max(abs(adopted(float(D(a)), cc_) - float(D(t4))) for n, f, a, o, t1, t2, t3, t4 in ROWS) - m_) < 1e-3 for cc_, m_ in ((0.7153, 0.103), (0.7150, 0.106), (0.7147, 0.156))))
    # the highest term and the coefficient
    a = 23.934
    c15 = (a ** 0.2 - 1) / ((224.15 - 100) / 100)
    c02 = (a ** 0.2 - 1) / ((224.02 - 100) / 100)
    say("D coefficient from 224.15:", c15, "from 224.02:", c02)
    truth("the coefficient fixed by the pair (23.934 atm, 224.15 degrees) is 0.71457; the printed 0,7153 is the one that the pair (23.934, 224.02) gives, 0.71532", abs(c15 - 0.71457) < 1e-5 and abs(c02 - 0.71532) < 1e-5)
    truth("with 0,7153 the formula gives 224.02 at 23.934 (print 224,02, flag H) and 0.13 below the observed 224,15", abs(adopted(23.934) - 224.0227) < 1e-3 and abs(224.15 - adopted(23.934) - 0.1273) < 1e-3)
    cc = lambda at, t_: (at ** 0.2 - 1) / ((t_ - 100) / 100)
    truth("the pair (24 atm, 224,15) gives c = 0.71540, 0.00010 above the print 0,7153 (2 half-units of the print); the pair (23.934, 224,15) gives 0.71457, 0.00073 below it",
          abs(cc(24, 224.15) - 0.71540) < 1e-5 and abs(cc(24, 224.15) - 0.7153 - 0.00010) < 1e-5 and abs(0.7153 - cc(23.934, 224.15) - 0.00073) < 1e-5)
    truth("the pair (24, 224,2) of the text of p. 106 gives c = 0.71512; the pair (24, 224.17) gives 0.71529", abs(cc(24, 224.2) - 0.71512) < 1e-5 and abs(cc(24, 224.17) - 0.71529) < 1e-5)
    truth("with the coefficient at the two ends of its half-unit (0.71525 to 0.71535) the formula gives, at 24 atm, 224.160 to 224.177 and, at 23.934 atm, 224.014 to 224.032",
          abs(adopted(24, 0.71535) - 224.1595) < 1e-3 and abs(adopted(24, 0.71525) - 224.1769) < 1e-3 and abs(adopted(23.934, 0.71535) - 224.0142) < 1e-3 and abs(adopted(23.934, 0.71525) - 224.0315) < 1e-3)
    # half-unit of the coefficient: effect on the temperature at the top
    dt = adopted(23.934, 0.71535) - adopted(23.934, 0.71525)
    truth("the half-unit of the coefficient (0.00005) changes the top temperature by 0.009 degree", abs(abs(dt) - 0.0173) < 5e-4 or abs(abs(dt) / 2 - 0.0087) < 5e-4)
    # observed minus adopted
    od = {n: float(D(o)) - float(D(t4)) for n, f, a_, o, t1, t2, t3, t4 in ROWS}
    truth("observed minus adopted: 0.73 (row 1), 0.40 (row 3), -0.07, -0.07, -0.20, -0.10, -0.40 (row 21), -0.10, -0.30, -0.10, 0.13",
          [round(od[n], 2) for n in od] == [0.73, 0.4, -0.07, -0.07, -0.2, -0.1, -0.4, -0.1, -0.3, -0.1, 0.13])
    ab = {n: abs(v) for n, v in od.items()}
    say("D largest |observed minus adopted| outside row 1:", max(v for n, v in ab.items() if n != "1"))
    truth("outside row 1 the largest |observed - adopted| is 0.40 (rows 3 and 21); outside rows 1 and 3 it is 0.40 (row 21)",
          abs(max(v for n, v in ab.items() if n != "1") - 0.4) < 1e-9 and abs(max(v for n, v in ab.items() if n not in ("1", "3")) - 0.4) < 1e-9)
    near = [n for n, v in ab.items() if n not in ("1", "3") and v <= 0.13 + 1e-9]
    truth("outside rows 1 and 3, six of the nine rows differ by 0.13 or less (rows 5, 8, 15, 22, 28, 30); rows 9, 21, 25 differ by 0.2, 0.4, 0.3", near == ["5", "8", "15", "22", "28", "30"])
    truth("0.73 is 1.8 times the 0.4 of the text", abs(0.73 / 0.4 - 1.825) < 1e-3)
    # which formula is closest to the observation from 4.5 atmospheres up (rows 5 to 30), the text of p. 108 to 109
    closest = {}
    for n, f, a_, o, t1, t2, t3, t4 in ROWS:
        if float(D(a_)) < 4.5:
            continue
        diffs = {"1": abs(float(D(o)) - float(D(t1))), "2": abs(float(D(o)) - float(D(t2))), "3": abs(float(D(o)) - float(D(t3))), "4": abs(float(D(o)) - float(D(t4)))}
        closest[n] = min(diffs, key=diffs.get)
        say("D closest at row", n, closest[n], {k: round(v, 2) for k, v in diffs.items()})
    # the largest |observed - column| from row 5 up, the misprint of row 30 col 2 replaced by 223,4; and the rank of col 4 in rows 15, 21, 25
    sub = [r for r in ROWS if float(D(r[2])) >= 4.5]
    mxc = []
    for k in (4, 5, 6, 7):
        vals = []
        for r in sub:
            pv = "223,4" if (k == 5 and r[0] == "30") else r[k]
            vals.append(abs(float(D(r[3])) - float(D(pv))))
        mxc.append(round(max(vals), 2))
    say("D largest |observed - column| from row 5 up (cols 1 to 4):", mxc)
    truth("from row 5 up the largest |observed - column| is 2.11 (col 1, row 28), 0.75 (col 2, row 30, with 223,4 for the misprint), 0.80 (col 3, row 9) and 0.40 (col 4, row 21)", mxc == [2.11, 0.75, 0.8, 0.4])
    second = []
    for r in sub:
        if r[0] in ("15", "21", "25"):
            dd = sorted((abs(float(D(r[3])) - float(D(r[k]))), k) for k in (4, 5, 6, 7))
            second.append(dd[1][1] == 7)
    truth("in rows 15, 21 and 25, where col 4 is not the closest, it is the second closest", second == [True, True, True])
    nrows = len(closest)
    n4 = sum(1 for v in closest.values() if v == "4")
    truth("from row 5 up (9 rows) the adopted column is the closest to the observation in %d rows" % n4, nrows == 9)
    say("D adopted closest in", n4, "of", nrows)
    truth("col 4 is the closest in exactly 6 rows: 5, 8, 9, 22, 28, 30", n4 == 6 and [n for n, v in closest.items() if v == "4"] == ["5", "8", "9", "22", "28", "30"])
    return n4


def secE():
    ps = [F(1) + F(i, 2) for i in range(15)] + list(range(9, 25)) + [25, 30, 35, 40, 45, 50]
    truth("1 to 8 by half atmospheres: 15; 9 to 24 by one: 16; 25 to 50 by 5: 6; total 37 (38 if 8 is counted twice)", len(ps) == 37 and ps[14] == 8)
    truth("the formula at 1 atm gives 100.00 and at 50 atm 265.91", adopted(1) == 100 and abs(adopted(50) - 265.9058) < 1e-3)
    truth("at 24 atmospheres (where the observation stops) the formula gives 224.17", abs(adopted(24) - 224.1682) < 1e-3)
    truth("Perkins: the formula at 215 degrees gives (1 + 0,7153 x 1,15)^5 = 20.11 atmospheres, against 35 told", abs((1 + 0.7153 * 1.15) ** 5 - 20.11) < 0.01)
    truth("Perkins: 35 atmospheres gives 244.86 degrees by the formula, 29.86 above 215; the text says 'ou de 30° sur la température'", abs(adopted(35) - 244.858) < 1e-3 and abs(adopted(35) - 215 - 29.858) < 1e-3)
    truth("20 atmospheres by the formula: 214.7 degrees; 35 against 20 is a difference of 15 atmospheres", abs(adopted(20) - 214.716) < 1e-3 and 35 - 20 == 15)
    # temperature gap above 8 atmospheres: the tables of 1823 end at 8 atmospheres; the formula at 8 atmospheres
    truth("the adopted formula at 8 atmospheres gives 172.1 degrees", abs(adopted(8) - 172.098) < 1e-3)
    # extrapolation to 50 atmospheres inside the family e = (1 + c t)^5: the coefficient that each row would give alone
    T50 = {}
    for n, f, a_, o, t1, t2, t3, t4 in ROWS:
        aa, to = float(D(a_)), float(D(o))
        cn = (aa ** 0.2 - 1) / ((to - 100) / 100)
        T50[n] = (cn, adopted(50, cn))
        say("E coefficient of row", n, round(cn, 5), "T(50)", round(T50[n][1], 2))
    allv = [v[1] for v in T50.values()]
    rest = [v[1] for n, v in T50.items() if n not in ("1", "3")]
    truth("coefficient from row 30 alone: 0.71457 (the observed 224,15); T(50) = 266.08, 0.17 above the 265.91 of the adopted coefficient", abs(T50["30"][0] - 0.71457) < 1e-5 and abs(T50["30"][1] - 266.08) < 0.005 and abs(T50["30"][1] - 265.906 - 0.17) < 0.01)
    truth("T(50) from the coefficient of each of the 11 rows alone: 265.43 (row 21) to 271.13 (row 1), a range of 5.70 degrees", abs(min(allv) - 265.43) < 0.005 and abs(max(allv) - 271.13) < 0.005 and abs(max(allv) - min(allv) - 5.70) < 0.01)
    truth("without rows 1 and 3 (the rows that the text calls the worst fitted) the 9 values of T(50) lie between 265.43 and 266.08, a range of 0.65 degree, under one degree", len(rest) == 9 and abs(min(rest) - 265.43) < 0.005 and abs(max(rest) - 266.08) < 0.005 and max(rest) - min(rest) < 1)
    truth("row 1 alone gives c = 0.69345 and T(50) = 271.13, 5.22 above 265.91; row 3 alone gives 0.70506 and 268.31", abs(T50["1"][0] - 0.69345) < 1e-5 and abs(T50["3"][1] - 268.31) < 0.005 and abs(T50["1"][1] - 265.906 - 5.22) < 0.01)
    c_lo = 100 * (50 ** 0.2 - 1) / (adopted(50) - 100 + 1)
    c_hi = 100 * (50 ** 0.2 - 1) / (adopted(50) - 100 - 1)
    truth("for T(50) to stay within 1 degree of 265.91 the coefficient must lie between 0.71101 and 0.71964; the coefficients of rows 5 to 30 (0.71457 to 0.71738) do, those of rows 1 (0.69345) and 3 (0.70506) do not",
          abs(c_lo - 0.71101) < 1e-5 and abs(c_hi - 0.71964) < 1e-5 and all(c_lo < T50[n][0] < c_hi for n in ("5", "8", "9", "15", "21", "22", "25", "28", "30")) and not any(c_lo < T50[n][0] < c_hi for n in ("1", "3")))
    truth("a relative change of 0.1 per cent in the coefficient moves T(50) by 0.17 degree (T(50) - 100 = 165.91)", abs((adopted(50) - 100) * 0.001 - 0.1659) < 1e-3)
    truth("Arzberger: at 222 degrees the formula gives 23.03 atmospheres (the text: 'a3 atmosphères'); the temperature that he gave to about 20 atmospheres is 222", abs((1 + 0.7153 * 1.22) ** 5 - 23.03) < 0.005)
    # the other formulas at 50 atmospheres (f in metres of mercury = 0.76 a)
    v50 = {"adopted": adopted(50), "Roche": roche(50 * 0.76), "Coriolis": cori(50), "Tredgold": tred(50 * 0.76)}
    say("E at 50 atm:", {k: round(v, 2) for k, v in v50.items()})
    truth("at 50 atmospheres: adopted 265.91, Roche 264.76, Coriolis 264.92, Tredgold 260.78; the three others are 1.15, 0.99 and 5.13 below the adopted",
          abs(v50["adopted"] - 265.91) < 0.005 and abs(v50["Roche"] - 264.76) < 0.005 and abs(v50["Coriolis"] - 264.92) < 0.005 and abs(v50["Tredgold"] - 260.78) < 0.005
          and abs(v50["adopted"] - v50["Roche"] - 1.15) < 0.01 and abs(v50["adopted"] - v50["Coriolis"] - 0.99) < 0.01 and abs(v50["adopted"] - v50["Tredgold"] - 5.13) < 0.01)
    truth("at 24 atmospheres the Coriolis form gives 224.17 (as the adopted), Roche 223.44, Tredgold 222.11; at 1 atmosphere Tredgold gives 99.94 and the others 100.00",
          abs(cori(24) - 224.17) < 0.005 and abs(roche(24 * 0.76) - 223.44) < 0.005 and abs(tred(24 * 0.76) - 222.11) < 0.005 and abs(tred(0.76) - 99.94) < 0.005 and abs(roche(0.76) - 100) < 1e-9 and abs(cori(1) - 100) < 1e-9)
    truth("Perkins: linear interpolation between rows 25 and 28 of the table at 215 degrees gives 20.24 atmospheres (the text: 'seulement de 20')", abs(18.504 + (215 - 210.5) / (218.4 - 210.5) * (21.555 - 18.504) - 20.24) < 0.005)
    truth("Arzberger: 20 atmospheres is 214.72 degrees by the formula; his 222 degrees is 7.28 above it", abs(adopted(20) - 214.716) < 1e-3 and abs(222 - adopted(20) - 7.28) < 0.005)
    say("E done")


# Boyle series III (p. 89, IMG): p in cm of mercury, V observed, V calculated (the reference row has no calculated volume)
B3 = [("76", "501,3", None), ("361,248", "105,247", "105,47"), ("375,718", "101,216", "101,412"), ("381,228", "99,692", "99,946"), ("462,518", "82,286", "82,380"),
      ("500,078", "76,095", "76,198"), ("573,738", "66,216", "66,417"), ("859,624", "44,308", "44,325"), ("999,236", "37,851", "38,132"), ("1262,000", "30,119", "30,192"),
      ("1324,506", "28,664", "28,770"), ("1466,736", "25,885", "25,978"), ("1653,49", "22,968", "23,044"), ("1658,44", "22,879", "22,972"), ("1843,85", "20,547", "20,665"),
      ("2023,666", "18,833", "18,872"), ("2049,868", "18,525", "18,588")]


def secF():
    truth("17 rows in the III series, 16 with a calculated volume", len(B3) == 17 and sum(1 for r in B3 if r[2]) == 16)
    truth("rows of the three series: 10 + 15 + 17 = 42; rows with a calculated volume: 9 + 14 + 16 = 39 (the three reference rows have none)", 10 + 15 + 17 == 42 and 9 + 14 + 16 == 39 and 42 - 3 == 39)
    pv = [(float(D(p)) * float(D(v)), p) for p, v, c in B3]
    mn, mx = min(pv), max(pv)
    say("F pV min", mn, "max", mx, "ratio", mx[0] / mn[0])
    truth("pV: minimum 37822.08 at p = 999.236, maximum 38111.70 at p = 2023.666, ratio 1.00766", mn[1] == "999,236" and mx[1] == "2023,666" and abs(mn[0] - 37822.0818) < 1e-3 and abs(mx[0] - 38111.7018) < 1e-3 and abs(mx[0] / mn[0] - 1.007657) < 1e-6)
    truth("the largest pV (2023.666) is 0.034 per cent above the reference pV = 76 x 501.3 = 38098.8, the smallest (999.236) 0.73 per cent below it",
          abs(mx[0] / 38098.8 - 1 - 0.000339) < 1e-5 and abs(1 - mn[0] / 38098.8 - 0.007262) < 1e-5)
    truth("the last pressure is 2049.868 cm of mercury = 26.97 atmospheres of 76 cm (the printed '27')", abs(2049.868 / 76 - 26.9720) < 1e-3)
    # the printed calculated volumes against K / p: K_i = p_i x V_calc,i from the print, with the half-unit of V_calc (0.0005) times p
    Ks = []
    for p, v, c in B3[1:]:
        K = float(D(p)) * float(D(c))
        Ks.append((K, p, float(D(p)) * 0.0005))
        say("F K = p x V_calc", p, round(K, 2), "rounding of the print +-", round(float(D(p)) * 0.0005, 2))
    good = [(K, p, r) for K, p, r in Ks if p != "2023,666"]
    kmin, kmax = min(k for k, p, r in good), max(k for k, p, r in good)
    say("F K range", kmin, kmax, "spread", kmax - kmin, "per cent", (kmax - kmin) / kmin * 100)
    truth("p x V_calc is not one constant: it runs from 38097.68 (p = 1658,44) to 38106.04 (p = 1324,506), a spread of 8.36 (0.022 per cent), which is more than the 2.05 that the rounding of the print allows",
          abs(kmin - 38097.68) < 0.01 and abs(kmax - 38106.04) < 0.01 and kmax - kmin > 2 * max(r for k, p, r in good))
    truth("the row p = 2023,666 has p x V_calc = 38190.6, which is 0.22 per cent above 38106.04; with 18,8266 (the Boyle value from 501,3 at 76) the row is in line", [k for k, p, r in Ks if p == "2023,666"][0] > 38190 and abs(501.3 * 76 / 2023.666 - 18.8266) < 1e-4)
    truth("38190.62 is 0.222 per cent above 38106.04", abs((38190.62 / 38106.04 - 1) * 100 - 0.222) < 5e-4)
    truth("76 x 501,3 = 38098.8, which lies inside the range of p x V_calc of the other rows (38097.68 to 38106.04)", kmin <= 76 * 501.3 <= kmax)
    truth("row 2023,666: the observed volume 18,833 is 0.0064 above 501.3 x 76 / 2023.666 = 18.8266; the print 18,872 is 0.24 per cent above that", abs(18.833 - 18.8266 - 0.0064) < 1e-4 and abs(18.872 / 18.8266 - 1 - 0.00241) < 1e-4)
    # observed against calculated volume: relative departure
    dev = [(p, (float(D(v)) - float(D(c))) / float(D(c)) * 100) for p, v, c in B3[1:]]
    say("F departures per cent", [(p, round(d, 3)) for p, d in dev])
    mxd = max(dev, key=lambda x: abs(x[1]))
    truth("the largest departure of the observed from the printed calculated volume is 0.737 per cent at p = 999,236 (37.851 against 38.132)", mxd[0] == "999,236" and abs(abs(mxd[1]) - 0.7369) < 1e-3)
    truth("all 16 departures are below 1/100 (1 per cent)", all(abs(d) < 1.0 for p, d in dev))
    n05 = sum(1 for p, d in dev if abs(d) <= 0.5)
    say("F within 1/200:", n05, "of 16")
    truth("14 of the 16 departures are within 0.5 per cent; the other two are 0.571 (p = 1843,85) and 0.737 (p = 999,236)", n05 == 14 and sorted(round(abs(d), 3) for p, d in dev)[-2:] == [0.571, 0.737])
    # sign and trend of the departures (series III only; the text of p. 91 speaks of the three series together)
    truth("all 16 departures of V observed from V calculated have one sign (the observed volume is the smaller)", all(d < 0 for p, d in dev))
    pf = [(float(D(p)), d) for p, d in dev]
    lo = [d for p, d in pf if p < 600]
    hi = [d for p, d in pf if p > 1200]
    truth("mean departure: -0.202 per cent for the 6 rows below 600 cm Hg, -0.352 per cent for the 8 rows above 1200 cm Hg", len(lo) == 6 and len(hi) == 8 and abs(sum(lo) / 6 + 0.2018) < 5e-4 and abs(sum(hi) / 8 + 0.3524) < 5e-4)
    mp = sum(p for p, d in pf) / 16
    md = sum(d for p, d in pf) / 16
    slope = sum((p - mp) * (d - md) for p, d in pf) / sum((p - mp) ** 2 for p, d in pf)
    truth("mean departure of the 16 rows -0.300 per cent; least-squares slope -0.114 per cent per 1000 cm Hg (-0.123 without p = 999,236)", abs(md + 0.3003) < 5e-4 and abs(slope * 1000 + 0.1140) < 5e-4)
    # the row p = 2023,666 with its last two digits exchanged (18,827 for the print 18,872)
    truth("2023.666 x 18.827 = 38099.56 lies inside the range of p x V_calc of the other rows (38097.68 to 38106.04); 18,872 with two digits exchanged is 18,827", 38097.68 <= 2023.666 * 18.827 <= 38106.04 and "".join(sorted("18872")) == "".join(sorted("18827")))
    dev2 = [(p, (float(D(v)) - float(D("18,827" if p == "2023,666" else c))) / float(D("18,827" if p == "2023,666" else c)) * 100) for p, v, c in B3[1:]]
    pf2 = [(float(D(p)), d) for p, d in dev2]
    md2 = sum(d for p, d in pf2) / 16
    slope2 = sum((p - mp) * (d - md2) for p, d in pf2) / sum((p - mp) ** 2 for p, d in pf2)
    truth("with 18,827 for that print: the departure of the row is +0.032 per cent, 15 of the 16 departures are negative, the mean is -0.285 per cent, the slope -0.077 per cent per 1000 cm Hg, and the mean of the 8 rows above 1200 cm Hg is -0.323 per cent",
          abs(dict(dev2)["2023,666"] - 0.032) < 5e-4 and sum(d < 0 for p, d in dev2) == 15 and abs(md2 + 0.2854) < 5e-4 and abs(slope2 * 1000 + 0.0767) < 5e-4 and abs(sum(d for p, d in pf2 if p > 1200) / 8 + 0.3226) < 5e-4)
    nn = [abs(d) for p, d in dev if abs(d) < 0.1]
    say("F nearly zero (below 0.1 per cent):", len(nn))
    truth("exactly one departure is below 0.1 per cent (0.038 at p = 859,624)", len(nn) == 1)

    def slope_se(rows):
        n_ = len(rows)
        mp_ = sum(p for p, d in rows) / n_
        md_ = sum(d for p, d in rows) / n_
        sxx = sum((p - mp_) ** 2 for p, d in rows)
        b = sum((p - mp_) * (d - md_) for p, d in rows) / sxx
        rss = sum((d - md_ - b * (p - mp_)) ** 2 for p, d in rows)
        sres = math.sqrt(rss / (n_ - 2))
        return b * 1000, sres / math.sqrt(sxx) * 1000, sres
    b1, se1, r1_ = slope_se(pf)
    b2, se2, r2_ = slope_se(pf2)
    say("F slope and standard error:", b1, se1, r1_, b2, se2, r2_)
    truth("slope per 1000 cm Hg: -0.114 with standard error 0.068 (1.7 standard errors; residual scatter 0.163 per cent) as printed; -0.077 with standard error 0.079 (1.0; scatter 0.191) with 18,827",
          abs(b1 + 0.114) < 5e-4 and abs(se1 - 0.0676) < 5e-4 and abs(r1_ - 0.1634) < 5e-4 and abs(b2 + 0.0767) < 5e-4 and abs(se2 - 0.0793) < 5e-4 and abs(r2_ - 0.1914) < 5e-4)
    # the 'ramenés à la même température': series III temperature 13 degrees; no correction is recomputed
    # the manometer: 13 tubes of 2 m = 26 m = 34.2 atmospheres of 0,76 m; the last pressure of series III, 20.50 m
    truth("13 tubes of 2 m make 26 m, which is 34.2 atmospheres of 0,76 m; the highest pressure of series III is 20.50 m", abs(26 / 0.76 - 34.21) < 0.01 and abs(2049.868 / 100 - 20.499) < 1e-3)
    truth("1/100 of the volume at 27 atmospheres is 0.19 cm3 of 18.5; the printed volumes of the last row differ by 0.063 (0.34 per cent)", abs((18.588 - 18.525) / 18.588 * 100 - 0.339) < 1e-3)
    truth("the highest steam pressure, 18.1894 m (23.934 atm), is below the highest pressure of the calibration series, 20.4987 m (2049.868 cm Hg)", 18.1894 < 2049.868 / 100)
    say("F done")


def secG():
    # the boiler test: the valve was loaded for 60 atmospheres; the thermometer read 240 degrees (OCR "2:4o°"); the formula gives for 240 degrees
    e240 = (1 + 0.7153 * 1.40) ** 5
    say("G pressure at 240 degrees:", e240)
    truth("at 240 degrees the formula gives 32.1 atmospheres, 0.54 of 60 ('la moitié environ')", abs(e240 - 32.114) < 0.005 and abs(e240 / 60 - 0.5352) < 0.0005)
    truth("the largest observation, 23.934 atmospheres, is 40 per cent of the 60 for which the valve was loaded", abs(23.934 / 60 - 0.399) < 1e-3)
    # the reduction to the air thermometer, p. 106 (OCR): 224.2 mercury becomes 220.33 on the air thermometer: 3.87 degrees
    truth("224,2 on the mercury thermometer reduces to 220,33 on the air thermometer: 3.87 degrees apart; the last row prints 224,15 (0.05 below 224,2)", abs(224.2 - 220.33 - 3.87) < 1e-9 and abs(224.2 - 224.15 - 0.05) < 1e-9)
    # the formula of de Berlin: 214,37 at 24 atmospheres against 220,33 on the air thermometer, about 6 degrees
    truth("p. 106: 220,33 - 214,37 = 5.96 degrees ('6° environ')", abs(220.33 - 214.37 - 5.96) < 1e-9)
    # the largest disagreement of the two thermometers: 0,7 (p. 99 to 100, OCR)
    truth("the two thermometers differ by 0.7 degree at most, which is 0.5 per cent of the 123,7 of row 1", abs(0.7 / 123.7 * 100 - 0.566) < 1e-3)
    # the lid: orifice 17 cm, "près de 20,000 kilogrammes"; one atmosphere of 0m,76 of mercury is 1.0332 kg per cm2 (this book's conversion)
    area = math.pi * 8.5 ** 2
    truth("orifice of 17 cm: area 226.98 cm2; 60 atmospheres on it is 14,071 kg and 24 atmospheres is 5,629 kg; 20,000 kg is 88.1 kg/cm2, that is 85.3 atmospheres",
          abs(area - 226.98) < 0.01 and abs(60 * 1.0332 * area - 14071) < 5 and abs(24 * 1.0332 * area - 5629) < 5 and abs(20000 / area - 88.11) < 0.01 and abs(20000 / area / 1.0332 - 85.28) < 0.01)
    # the formula of de Berlin (note 3 of p. 106, OCR): log10 e = 23.945371 t / (800 + 3 t) - 2.2960383, e in metres of mercury, t from 0 on the air thermometer
    db = lambda t_: 10 ** (23.945371 * t_ / (800 + 3 * t_) - 2.2960383)
    truth("de Berlin: e at 100 degrees is 0.760 m; at 214.37 degrees e = 18.24 m (24 atmospheres of 0.76 m)", abs(db(100) - 0.76) < 1e-6 and abs(db(214.37) - 18.24) < 0.005)
    inv_ = lambda t_: (1 + 0.7153 * (t_ - 100) / 100) ** 5 * 0.76
    truth("at 220 degrees on the air thermometer de Berlin gives 20.52 m; the adopted formula at the mercury reading 223.87 (220 + 3.87) gives 18.14 m, an excess of 2.38 m; with 220 read as mercury it is 16.84 m and 3.67 m",
          abs(db(220) - 20.52) < 0.005 and abs(inv_(223.87) - 18.137) < 0.005 and abs(db(220) - inv_(223.87) - 2.38) < 0.005 and abs(inv_(220) - 16.845) < 0.005 and abs(db(220) - inv_(220) - 3.67) < 0.005)
    say("G done")


def secH():
    # SymPy: the adopted formula and its inverse; the solution for the coefficient from the highest term
    e, t, c, u = sp.symbols("e t c u", positive=True)
    # e = u^5 with u = 1 + c t > 0 has the one positive root u = e^(1/5); then t = (u - 1)/c and c = (u - 1)/t
    usol = sp.solve(sp.Eq(e, u ** 5), u)
    truth("H1: e = u^5 has one positive root u = e^(1/5)", usol == [e ** sp.Rational(1, 5)])
    tsol = sp.solve(sp.Eq(1 + c * t, usol[0]), t)
    truth("H1: 1 + c t = e^(1/5) gives t = (e^(1/5) - 1)/c", len(tsol) == 1 and sp.simplify(tsol[0] - (e ** sp.Rational(1, 5) - 1) / c) == 0)
    csol = sp.solve(sp.Eq(1 + c * t, usol[0]), c)
    truth("H1: and c = (e^(1/5) - 1)/t", len(csol) == 1 and sp.simplify(csol[0] - (e ** sp.Rational(1, 5) - 1) / t) == 0)
    # the slope: d e / d t at t = 0 is 5 c; at the top
    de = sp.diff((1 + c * t) ** 5, t)
    truth("H2: de/dt = 5 c (1 + c t)^4", sp.simplify(de - 5 * c * (1 + c * t) ** 4) == 0)
    # the effect of an error in the coefficient on the pressure at the top: d e / d c = 5 t (1 + c t)^4
    dec = sp.diff((1 + c * t) ** 5, c)
    truth("H2: de/dc = 5 t (1 + c t)^4", sp.simplify(dec - 5 * t * (1 + c * t) ** 4) == 0)
    val = float(dec.subs({c: sp.Rational(7153, 10000), t: sp.Rational(124020, 100000)}))
    truth("H2: a change of 0.0001 in c changes the pressure at the top (t = 1.2402) by %.3f atmosphere" % (val * 1e-4), abs(val * 1e-4 - 0.007864) < 1e-5)
    # Boyle: p V = constant, so V = K / p and the relative departure of V equals the relative departure of pV from K
    p, V, K, dV = sp.symbols("p V K dV", positive=True)
    rel = sp.simplify(((K / p + dV) - K / p) / (K / p) - dV * p / K)
    truth("H3: for V = K/p + dV the relative departure of V is dV p / K", rel == 0)
    Tc = 100 + 100 * (e ** sp.Rational(1, 5) - 1) / c
    truth("H4: dT/dc = -(T - 100)/c for T = 100 + 100 (e^(1/5) - 1)/c", sp.simplify(sp.diff(Tc, c) + (Tc - 100) / c) == 0)
    say("H done")


def main():
    secA()
    secB()
    secC()
    secD()
    secE()
    secF()
    secG()
    secH()
    print("ep128_numbers.py: %d checks" % N[0])
    print("PASS")


if __name__ == "__main__":
    main()
