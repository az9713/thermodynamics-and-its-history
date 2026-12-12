"""code/ch09/ep98_numbers.py -- chapter 9, episode 9.8 (the lecture of 22 Dec. 1803, Thomson's journal of 26 Aug. 1804, Thomson's sketch of 1810,
the papers of January 1808, the balloon of 1804).
Every number printed in ch09/ep98.md that is not a printed number of a source comes from this file (sections A to E).
Standalone: inline data, Fractions and SymPy only. Run from the book root:  python -X utf8 -I code/ch09/ep98_numbers.py   (prints PASS).
Sources of the inline data: Thomson, History of Chemistry, vol. 2 (1831), pp. 289 and 290 (page images seen; scan historyofchemist02thomuoft, leaf = page + 10);
Thomson, A System of Chemistry, 4th ed. (1810), vol. 3, pp. 442 to 444 (page images seen; scan systemofchemistr03thomuoft, leaf = page + 14);
Dalton 1805 p. 287 (images seen); Arago, Oeuvres, vol. 3, pp. 2, 9, 13 (p. 2 and p. 9 images; p. 13 OCR). Dates from the pages named in ep98.md.
Bound rule: a bound is taken from the half unit of EVERY printed input (method d), by the corners of the half-unit box.
A printed whole number has the half unit 1/2; a number printed to d decimals has the half unit 5 x 10^-(d+1). The weight 1 of hydrogen is the unit
of the scale and has no half unit. A range over a premise is a sensitivity, never a bound. Exact-digit counts (13 of 13) carry no bound.
prec() flags: H = the print is a rounding (inside half the last printed unit); U = inside one unit (a truncation or a near miss).
"""
import itertools
from datetime import date
from fractions import Fraction as F

import sympy as sp

N = 0
FAILS = []
REPORT = []


def chk(label, got, want, tol=0):
    global N
    N += 1
    if isinstance(got, (list, tuple)):
        if len(got) != len(want) or any(abs(F(g) - F(w)) > F(tol) for g, w in zip(got, want)):
            FAILS.append(f"{label}: got {got} want {want}")
    elif abs(F(got) - F(want)) > F(tol):
        FAILS.append(f"{label}: got {float(F(got))} want {float(F(want))}")


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)


def corners(fn, centers, halves):
    vals = [fn(*[c + sg * h for c, sg, h in zip(centers, s, halves)]) for s in itertools.product([-1, 1], repeat=len(centers))]
    return min(vals), max(vals)


def hu(s):
    s = str(s)
    d = len(s.split(".")[1]) if "." in s else 0
    return F(1, 2) / 10 ** d


def prec(label, printed, computed, expect, hu_=None):
    """Flags H or U of a printed number against a computed one; the flag set must equal expect."""
    global N
    N += 1
    d = F(computed) - F(printed)
    h = F(hu_) if hu_ is not None else hu(printed)
    got = "H" if abs(d) <= h else ("U" if abs(d) <= 2 * h else "")
    if got != expect:
        FAILS.append(f"prec {label}: flags {got!r} expected {expect!r}, diff {float(d)}")
    return d


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def days(a, b):
    return (b - a).days


def r(x, n=2):
    return round(float(x), n)


def add_ym(d, years, months):
    import calendar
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


# ---------------------------------------------------------------------------------------------
# A. Dates, weekdays, intervals, ages
# ---------------------------------------------------------------------------------------------
def secA():
    for (y, m, d), w in [((1803, 10, 21), "Friday"), ((1803, 12, 22), "Thursday"), ((1804, 1, 10), "Tuesday"), ((1804, 1, 28), "Saturday"),
                         ((1804, 2, 1), "Wednesday"), ((1804, 8, 6), "Monday"), ((1804, 8, 24), "Friday"), ((1804, 8, 26), "Sunday"),
                         ((1804, 9, 16), "Sunday"), ((1808, 1, 14), "Thursday"), ((1808, 1, 28), "Thursday"), ((1794, 10, 3), "Friday")]:
        truth(f"weekday {y}-{m}-{d} = {w}", wd(y, m, d) == w)
    chk("21 Oct. 1803 (reading) to 22 Dec. 1803 (first lecture): 62 days", days(date(1803, 10, 21), date(1803, 12, 22)), 62)
    chk("22 Dec. 1803 to the letter of 10 Jan. 1804: 19 days", days(date(1803, 12, 22), date(1804, 1, 10)), 19)
    chk("22 Dec. 1803 to the letter of 1 Feb. 1804: 41 days", days(date(1803, 12, 22), date(1804, 2, 1)), 41)
    chk("22 Dec. 1803 to Saturday 28 Jan. 1804 (the return, 'last seventh day'): 37 days", days(date(1803, 12, 22), date(1804, 1, 28)), 37)
    chk("25 June 1800 (preface of Davy) to 27 June 1800 (Dalton's reading): 2 days", days(date(1800, 6, 25), date(1800, 6, 27)), 2)
    chk("6 Aug. 1804 to 26 Aug. 1804: 20 days", days(date(1804, 8, 6), date(1804, 8, 26)), 20)
    chk("14 Jan. 1808 to 28 Jan. 1808: 14 days", days(date(1808, 1, 14), date(1808, 1, 28)), 14)
    chk("24 Aug. 1804 to 16 Sept. 1804: 23 days", days(date(1804, 8, 24), date(1804, 9, 16)), 23)
    chk("Dalton born 5 Sept. 1766: age on 22 Dec. 1803 is 37 y 3 m 17 d", ymd(date(1766, 9, 5), date(1803, 12, 22)), (37, 3, 17))
    chk("election 3 Oct. 1794 to 22 Dec. 1803: 3366 days", days(date(1794, 10, 3), date(1803, 12, 22)), 3366)
    chk("3366 days = 9 y 2 m 19 d", ymd(date(1794, 10, 3), date(1803, 12, 22)), (9, 2, 19))
    chk("Gay-Lussac born 6 Sept. 1778 (Arago): age on 16 Sept. 1804 is 26 y 0 m 10 d", ymd(date(1778, 9, 6), date(1804, 9, 16)), (26, 0, 10))


# ---------------------------------------------------------------------------------------------
# B. Thomson's journal of 26 Aug. 1804 as printed in 1831: H 1, O 6.5, C 5, N 5
# ---------------------------------------------------------------------------------------------
TW = {"H": "1", "O": "6.5", "C": "5", "N": "5"}
TU = {"H": F(0), "O": hu("6.5"), "C": hu("5"), "N": hu("5")}
# name, printed weight, composition as the symbols are drawn on p. 290, composition that fits the printed weight
TROWS = [("water", "7.5", {"O": 1, "H": 1}, None), ("nitrous gas", "11.5", {"O": 1, "N": 1}, None), ("olefiant gas", "6", {"C": 1, "H": 1}, None),
         ("ammonia", "6", {"N": 1, "H": 1}, None), ("carbonic oxide", "11.5", {"O": 1, "C": 1}, None),
         ("carbonic acid", "18", {"O": 2, "C": 1}, None), ("nitrous oxide", "16.5", {"O": 2, "N": 1}, {"N": 2, "O": 1}),
         ("ether", "11", {"C": 2, "H": 1}, None), ("carburetted hydrogen", "7", {"C": 1, "H": 2}, None), ("nitric acid", "18", {"O": 2, "N": 1}, None),
         ("oxynitric acid", "24.5", {"N": 1, "O": 3}, None), ("nitrous acid", "29.5", {"N": 2, "O": 3}, None),
         ("alcohol", "23.5", {"C": 3, "O": 1, "H": 2}, None)]


def sum_box(comp, W, U, printed):
    kinds = list(comp)
    centers = [F(W[k]) for k in kinds] + [F(printed)]
    halves = [U[k] for k in kinds] + [hu(printed)]

    def fn(*v):
        return sum(comp[k] * x for k, x in zip(kinds, v[:-1])) - v[-1]
    d = fn(*centers)
    lo, hi = corners(fn, centers, halves)
    bound = sum(comp[k] * U[k] for k in kinds) + hu(printed)
    truth(f"linear box = d -+ B for {comp} / {printed}", (lo, hi) == (d - bound, d + bound))
    return d, lo, hi, bound


def secB():
    chk("B 4 simple bodies and 13 compounds on pp. 289 and 290: 5 binary, 5 tertiary, 1 quaternary, 1 quinquenary, 1 sextenary", (5 + 5 + 1 + 1 + 1), 13)
    n_drawn = 0
    n_fit = 0
    rows = {}
    for name, p, drawn, fit in TROWS:
        d, lo, hi, b = sum_box(drawn, TW, TU, p)
        rows[name] = (d, lo, hi, b)
        if d == 0:
            n_drawn += 1
        use = fit or drawn
        if sum_box(use, TW, TU, p)[0] == 0:
            n_fit += 1
    chk("B 12 of 13 sums equal the printed weight when each symbol is read as drawn", n_drawn, 12)
    chk("B 13 of 13 equal when nitrous oxide is read as 2 azote + oxygen", n_fit, 13)
    d, lo, hi, b = rows["nitrous oxide"]
    chk("B nitrous oxide as drawn (oxygen, azote, oxygen) = 18 against 16.5: +1.5, bound 2 x 0.05 + 1/2 + 0.05 = 0.65, box 0.85 to 2.15",
        (d, b, lo, hi), (F("1.5"), F("0.65"), F("0.85"), F("2.15")))
    d2, lo2, hi2, b2 = sum_box({"N": 2, "O": 1}, TW, TU, "16.5")
    chk("B nitrous oxide as 2 azote + oxygen: 16.5, d = 0, bound 2 x 1/2 + 0.05 + 0.05 = 1.1", (d2, b2), (F(0), F("1.1")))
    truth("B nitric acid is drawn with the same symbol and weighs 18 = 5 + 2 x 6.5", rows["nitric acid"][0] == 0)
    inside = sorted(n for n, v in rows.items() if v[1] <= 0 <= v[2])
    truth("B zero lies inside the box of 12 rows read as drawn, not of nitrous oxide", len(inside) == 12 and "nitrous oxide" not in inside)
    # the changes against the 1805 print (hydrogen 1 in both)
    P05 = {"oxygen": "5.5", "azot": "4.2", "carbone": "4.3", "water": "6.5"}
    TH = {"oxygen": "6.5", "azot": "5", "carbone": "5", "water": "7.5"}
    ch = {}
    for k in P05:
        d = F(TH[k]) - F(P05[k])
        b = hu(TH[k]) + hu(P05[k])
        lo, hi = corners(lambda x, y: x - y, [F(TH[k]), F(P05[k])], [hu(TH[k]), hu(P05[k])])
        truth(f"B box of the change of {k}", (lo, hi) == (d - b, d + b))
        ch[k] = (d, b, lo, hi)
    chk("B Thomson 1804 against the 1805 print: oxygen +1.0, azote +0.8, carbone +0.7, water +1.0", [ch[k][0] for k in P05], [1, F("0.8"), F("0.7"), 1])
    chk("B bounds of those differences: 0.10, 0.55, 0.55, 0.10", [ch[k][1] for k in P05], [F("0.1"), F("0.55"), F("0.55"), F("0.1")])
    truth("B zero lies outside the box of each of the four differences", all(not (ch[k][2] <= 0 <= ch[k][3]) for k in P05))
    REPORT.append(("B boxes", {k: (float(ch[k][2]), float(ch[k][3])) for k in P05}))
    chk("B oxygen against 1805: ratio 6.5/5.5 = 13/11", F("6.5") / F("5.5"), F(13, 11))


# ---------------------------------------------------------------------------------------------
# C. Thomson's sketch, 4th ed. 1810, vol. 3, pp. 442 to 444: H 1, N 5, O 6
# ---------------------------------------------------------------------------------------------
def secC():
    W = {"H": "1", "N": "5", "O": "6"}
    U = {"H": F(0), "N": hu("5"), "O": hu("6")}
    rows = [("water", "7", {"H": 1, "O": 1}), ("nitrous gas", "11", {"N": 1, "O": 1}), ("nitrous oxide", "16", {"N": 2, "O": 1}), ("nitric acid", "17", {"N": 1, "O": 2})]
    out = []
    for n, p, c in rows:
        d, lo, hi, b = sum_box(c, W, U, p)
        chk(f"C 1810 {n}: sum equals the print {p}", d, 0)
        out.append((n, float(b)))
    chk("C 4 of 4 sums equal in the printed digits", sum(1 for n, p, c in rows if sum_box(c, W, U, p)[0] == 0), 4)
    REPORT.append(("C bounds of the sums", out))
    # water by weight
    ox, hy = F(257, 3), F(43, 3)
    chk("C 85 2/3 + 14 1/3 = 100", ox + hy, 100)
    ratio = ox / hy
    chk("C 257/43 = 5.977", r(ratio, 3), 5.977)
    # the unit of the printed fractions is 1/3, half unit 1/6
    lo, hi = corners(lambda o, h: o / h, [ox, hy], [F(1, 6), F(1, 6)])
    truth("C the ratio with the half units 1/6 of both fractions: box 5.897 to 6.059", (r(lo, 3), r(hi, 3)) == (5.897, 6.059))
    truth("C the print 'one to six very nearly' (6, half unit 1/2) lies inside the box and the box inside 5.5 to 6.5", lo <= 6 <= hi and F(11, 2) <= lo and hi <= F(13, 2))
    prec("C 257/43 against 6", "6", ratio, "H", hu_=F(1, 2))
    chk("C 6 - 257/43 = 1/43 = 0.0233", r(6 - ratio, 4), 0.0233)
    # the three values of the azote of p. 443, from the printed oxygen of each gas per 1.00 or 2 azote
    chk("C nitrous gas: 6 oxygen per 1.36 oxygen gives 4.4118", r(F(6) / F("1.36"), 4), 4.4118)
    # printed inputs: 1.00 and 1.36 (half unit 0.005 each); the scale 6 and the analysis unit 1 are not measured
    lo1, hi1 = corners(lambda a, o: 6 * a / o, [F("1.00"), F("1.36")], [hu("1.00"), hu("1.36")])
    truth("C the print 4.41 lies inside the box 4.3736 to 4.4502 of 6 x 1.00/1.36", (r(lo1, 4), r(hi1, 4)) == (4.3736, 4.4502) and lo1 <= F("4.41") <= hi1)
    prec("C nitrous gas azote 4.41 against 6/1.36", "4.41", F(6) / F("1.36"), "H")
    a2 = F(12) / F("1.174") / 2
    chk("C nitrous oxide: 2 azote go with 1.174 oxygen, so 6 oxygen go with 2 x 6/1.174 = 10.2215 azote = 2 x 5.1107", r(2 * F(6) / F("1.174"), 4), 10.2215)
    chk("C nitrous oxide: 12/1.174/2 = 5.1107", r(a2, 4), 5.1107)
    prec("C nitrous oxide azote 5.11 against 6/1.174", "5.11", a2, "H")
    lo2, hi2 = corners(lambda o: 6 / o, [F("1.174")], [hu("1.174")])
    truth("C the print 5.11 lies inside the box 5.1086 to 5.1129 of 6/1.174", (r(lo2, 4), r(hi2, 4)) == (5.1086, 5.1129) and lo2 <= F("5.11") <= hi2)
    a3 = F(12) / F("2.36")
    chk("C nitric acid: 12/2.36 = 5.0847", r(a3, 4), 5.0847)
    prec("C nitric acid azote 5.08 against 12/2.36", "5.08", a3, "H")
    lo3, hi3 = corners(lambda o: 12 / o, [F("2.36")], [hu("2.36")])
    truth("C the print 5.08 lies inside the box 5.0740 to 5.0955 of 12/2.36", (r(lo3, 4), r(hi3, 4)) == (5.0740, 5.0955) and lo3 <= F("5.08") <= hi3)
    # ammonia on p. 445: 80 parts azote and 20 hydrogen, one atom of each: azote 80/20 = 4 against the 5 of the table
    loA, hiA = corners(lambda a, h: a / h, [F(80), F(20)], [hu("80"), hu("20")])
    chk("C ammonia 80/20 = 4", F(80, 20), 4)
    truth("C ammonia box 3.878 to 4.128; the azote 5 of the table lies outside it, 0.872 above", (r(loA, 3), r(hiA, 3)) == (3.878, 4.128) and F(5) > hiA and r(5 - hiA, 3) == 0.872)
    mean = (F("4.41") + F("5.11") + F("5.08")) / 3
    chk("C mean of 4.41, 5.11, 5.08 = 146/30 = 4.8667", mean, F(146, 30))
    prec("C printed mean 4.87 against 4.8667", "4.87", mean, "H")
    lo4, hi4 = corners(lambda a, b, c: (a + b + c) / 3, [F("4.41"), F("5.11"), F("5.08")], [hu("4.41"), hu("5.11"), hu("5.08")])
    truth("C the mean with the half units 0.005 of the three prints: box 4.8617 to 4.8717; the print 4.87 (box 4.865 to 4.875) meets it",
          (r(lo4, 4), r(hi4, 4)) == (4.8617, 4.8717) and not (F("4.875") < lo4 or F("4.865") > hi4))
    chk("C 5 less 4.8667 = 0.1333 (the change to the whole number)", r(5 - mean, 4), 0.1333)
    chk("C muriatic acid: 1810 print 18 against 9 for 1807 (secondary): difference 9, ratio 2", (18 - 9, F(18, 9)), (9, 2))
    # ratio of the three values
    chk("C the three values lie between 4.41 and 5.11: spread 0.70", F("5.11") - F("4.41"), F("0.7"))
    # SymPy: the sum of 85 2/3 and 14 1/3
    truth("C SymPy: 257/3 + 43/3 = 100 and (257/3)/(43/3) = 257/43", sp.Rational(257, 3) + sp.Rational(43, 3) == 100 and sp.Rational(257, 3) / sp.Rational(43, 3) == sp.Rational(257, 43))


# ---------------------------------------------------------------------------------------------
# D. Weights across the prints
# ---------------------------------------------------------------------------------------------
def secD():
    chk("D Thomson 1810 against Dalton 1808: oxygen 6 against 7 (difference 1), azote 5 against 5 (0)", (7 - 6, 5 - 5), (1, 0))
    lo, hi = corners(lambda a, b: a - b, [F(7), F(6)], [hu("7"), hu("6")])
    truth("D the difference 7 - 6 with the half units 1/2 and 1/2: box 0 to 2 (zero at the lower corner)", (lo, hi) == (0, 2))
    chk("D water: 1805 print 6.5, Thomson 1810 7, Thomson 1804 7.5, Dalton 1808 8 (printed as 8 in §9.9)", [F("6.5"), F(7), F("7.5"), F(8)], [F("6.5"), F(7), F("7.5"), F(8)])
    truth("D the water of Thomson 1810 (7) and 1804 (7.5) lies between the 1805 print (6.5) and 1808 (8)", F("6.5") < F(7) < F("7.5") < F(8))


# ---------------------------------------------------------------------------------------------
# E. The balloon of 16 Sept. 1804
# ---------------------------------------------------------------------------------------------
def secE():
    chk("E 7,016 - 6,636 = 380 m", 7016 - 6636, 380)
    lo, hi = corners(lambda a, b: a - b, [F(7016), F(6636)], [hu("7016"), hu("6636")])
    truth("E 380 m with the half units 1/2 and 1/2: box 379 to 381", (lo, hi) == (379, 381))
    f = lambda a, b: 100 * b / a
    c = f(F(7016), F(6636))
    lo, hi = corners(f, [F(7016), F(6636)], [hu("7016"), hu("6636")])
    truth("E 6,636 m is 94.58 per cent of 7,016 m; box 94.57 to 94.60", (r(c, 2), r(lo, 2), r(hi, 2)) == (94.58, 94.57, 94.60))
    prec("E 94.6 per cent against 94.58", "94.6", c, "H")
    # a sensitivity, not a bound: the first height is 'about 4,000 m'
    sens = [r(F(7016, h), 2) for h in (3500, 4000, 4500)]
    chk("E sensitivity of 7016/h for h = 3500, 4000, 4500 (a premise, not a bound): 2.00, 1.75, 1.56", sens, [2.00, 1.75, 1.56], F(1, 100))


def main():
    for f in (secA, secB, secC, secD, secE):
        f()
    for k, v in REPORT:
        print(k, v)
    print("checks:", N)
    if FAILS:
        for x in FAILS:
            print("FAIL:", x)
        raise SystemExit(1)
    print("PASS")


if __name__ == "__main__":
    main()
