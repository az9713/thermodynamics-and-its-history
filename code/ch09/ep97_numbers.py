"""code/ch09/ep97_numbers.py -- chapter 9, episode 9.7 (the notebook table of 6 Sept. 1803 and the table of p. 287 of the print of 1805).
Every number printed in ch09/ep97.md that is not a printed number of a source comes from this file (sections A to I).
Standalone: inline data, Fractions and SymPy only. Run from the book root:  python -X utf8 -I code/ch09/ep97_numbers.py   (prints PASS).
Sources of the inline data: Dalton, Memoirs of the Literary and Philosophical Society of Manchester, 2nd series, vol. 1 (1805), p. 287 and p. 286
(page images seen; scan memoirsofliterar01lite, leaf = page + 26); the notebook table of 6 Sept. 1803 as printed by Roscoe and Harden (1896) p. 28
and read on Plate 3 (page image seen; some figures under ink spots read with the print); Davy, Researches (1800), table No. II (low-resolution image);
Thomson, A System of Chemistry, 4th ed. (1810), vol. 3, p. 444 (page image seen). Dates from the pages named in ep97.md.
Bound rule: a bound is taken from the half unit of EVERY printed input (method d), by the corners of the half-unit box.
A printed whole number has the half unit 1/2; a number printed to d decimals has the half unit 5 x 10^-(d+1). The weight 1 of hydrogen is the unit
of the scale and has no half unit. A range over a premise is a sensitivity, never a bound. Exact-digit counts (7 of 9, 7 of 12, 11 of 13) are counts of
equalities between printed digits and carry no bound.
prec() flags: H = the print is a rounding (inside half the last printed unit); U = inside one unit (a truncation or a near miss); D = inside the data bound.
"""
import itertools
import sys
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
    """Half unit of a printed number given as a string: 1/2 for a whole number, 5 x 10^-(d+1) for d decimals."""
    s = str(s)
    d = len(s.split(".")[1]) if "." in s else 0
    return F(1, 2) / 10 ** d


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def days(a, b):
    return (b - a).days


def r(x, n=2):
    return round(float(x), n)


def inside(v, lo, hi):
    return lo <= v <= hi


# ---------------------------------------------------------------------------------------------
# A. Dates, weekdays, intervals
# ---------------------------------------------------------------------------------------------
def secA():
    for (y, m, d), w in [((1803, 9, 6), "Tuesday"), ((1803, 10, 21), "Friday"), ((1804, 8, 6), "Monday"), ((1805, 11, 6), "Wednesday"),
                         ((1810, 1, 27), "Saturday")]:
        truth(f"weekday {y}-{m}-{d} = {w}", wd(y, m, d) == w)
    truth("weekday 1802-12-23 = Thursday (Henry's paper read)", wd(1802, 12, 23) == "Thursday")
    chk("23 Dec. 1802 (Henry's reading) to 6 Sept. 1803: 257 days", days(date(1802, 12, 23), date(1803, 9, 6)), 257)
    chk("23 Dec. 1802 (Henry's reading) to 21 Oct. 1803: 302 days", days(date(1802, 12, 23), date(1803, 10, 21)), 302)
    chk("6 Sept. 1803 to the reading of 21 Oct. 1803: 45 days", days(date(1803, 9, 6), date(1803, 10, 21)), 45)
    chk("21 Oct. 1803 to the experiments of 6 Aug. 1804: 290 days", days(date(1803, 10, 21), date(1804, 8, 6)), 290)
    chk("21 Oct. 1803 to the Advertisement of 6 Nov. 1805: 747 days", days(date(1803, 10, 21), date(1805, 11, 6)), 747)
    chk("notebook page of the date (244) to the page of the table (248): 4 pages", 248 - 244, 4)
    chk("the lecture of 27 Jan. 1810 says 1805; the reading was in 1803: 2 years", 1805 - 1803, 2)


# ---------------------------------------------------------------------------------------------
# B. The notebook table of 6 Sept. 1803: 5 simple bodies and 9 compounds
# ---------------------------------------------------------------------------------------------
NBW = {"H": "1", "O": "5.66", "N": "4", "C": "4.5", "S": "17"}
NBU = {"H": F(0), "O": hu("5.66"), "N": hu("4"), "C": hu("4.5"), "S": hu("17")}  # H = 1 is the unit of the scale
NB_ROWS = [("water", "6.66", {"H": 1, "O": 1}), ("ammonia", "5", {"H": 1, "N": 1}), ("nitrous gas", "9.66", {"N": 1, "O": 1}),
           ("nitrous oxide", "13.66", {"N": 2, "O": 1}), ("nitric acid", "15.32", {"N": 1, "O": 2}),
           ("sulphureous acid", "22.66", {"S": 1, "O": 1}), ("sulphuric acid", "28.32", {"S": 1, "O": 2}),
           ("carbonic acid", "15.8", {"C": 1, "O": 2}), ("oxide of carbone", "10.2", {"C": 1, "O": 1})]


def sum_box(comp, W, U, printed):
    """Difference d = (sum of a_i * weight_i) - printed, and its corner box with the half units of ALL printed inputs."""
    kinds = list(comp)
    centers = [F(W[k]) for k in kinds] + [F(printed)]
    halves = [U[k] for k in kinds] + [hu(printed)]

    def fn(*v):
        return sum(comp[k] * x for k, x in zip(kinds, v[:-1])) - v[-1]
    d = fn(*centers)
    lo, hi = corners(fn, centers, halves)
    bound = sum(comp[k] * U[k] for k in kinds) + hu(printed)
    # d is linear in every input, so the extremes are at corners and the box is exactly [d - B, d + B]
    truth(f"linear box = d -+ B for {comp} / {printed}", (lo, hi) == (d - bound, d + bound))
    return d, lo, hi, bound


def secB():
    n_exact = 0
    out = []
    for name, p, comp in NB_ROWS:
        d, lo, hi, b = sum_box(comp, NBW, NBU, p)
        if d == 0:
            n_exact += 1
        truth(f"B {name}: zero inside the box", lo <= 0 <= hi)
        out.append((name, float(d), float(b)))
    REPORT.append(("B rows (name, d, bound)", out))
    chk("B 7 of the 9 compounds equal their sum in the printed digits", n_exact, 7)
    dd = {n: sum_box(c, NBW, NBU, p)[0] for n, p, c in NB_ROWS}
    chk("B carbonic acid: 4.5 + 2 x 5.66 = 15.82 against 15.8: +0.02", dd["carbonic acid"], F("0.02"))
    chk("B oxide of carbone: 4.5 + 5.66 = 10.16 against 10.2: -0.04", dd["oxide of carbone"], F("-0.04"))
    bb = {n: sum_box(c, NBW, NBU, p)[3] for n, p, c in NB_ROWS}
    chk("B bound of carbonic acid: 0.05 + 2 x 0.005 + 0.05 = 0.11", bb["carbonic acid"], F("0.11"))
    chk("B bound of oxide of carbone: 0.05 + 0.005 + 0.05 = 0.105", bb["oxide of carbone"], F("0.105"))
    chk("B bound of water: 0.005 + 0.005 = 0.01", bb["water"], F("0.01"))
    chk("B bound of ammonia: 1/2 + 1/2 = 1", bb["ammonia"], F(1))
    chk("B bound of nitrous gas: 1/2 + 0.005 + 0.005 = 0.51", bb["nitrous gas"], F("0.51"))
    chk("B bound of nitrous oxide: 2 x 1/2 + 0.005 + 0.005 = 1.01", bb["nitrous oxide"], F("1.01"))
    chk("B bound of nitric acid: 1/2 + 2 x 0.005 + 0.005 = 0.515", bb["nitric acid"], F("0.515"))
    chk("B bound of sulphureous acid: 1/2 + 0.005 + 0.005 = 0.51", bb["sulphureous acid"], F("0.51"))
    chk("B bound of sulphuric acid: 1/2 + 2 x 0.005 + 0.005 = 0.515", bb["sulphuric acid"], F("0.515"))
    big = sorted(n for n, v in bb.items() if v >= F(1, 2))
    chk("B 6 of the 9 rows carry azote or sulphur and have a bound of 0.5 or more", len(big), 6)
    chk("B the other 3 rows (water, carbonic acid, oxide of carbone) have a bound of 0.105 or less", sum(1 for v in bb.values() if v <= F("0.11")), 3)
    chk("B 5 simple bodies + 9 compounds = 14 entries", len(NBW) + len(NB_ROWS), 14)
    chk("B the sum rule for water and ammonia: 1 + 5.66 = 6.66 and 4 + 1 = 5", (1 + F("5.66"), 4 + 1), (F("6.66"), F(5)))
    # the rule as a SymPy identity: the bound of a sum is the sum of the bounds
    a1, a2, u1, u2, uc = sp.symbols("a1 a2 u1 u2 uc", positive=True)
    p1, p2, pc = sp.symbols("p1 p2 pc")
    Delta = lambda x1, x2, xc: a1 * x1 + a2 * x2 - xc
    ext_hi = sp.simplify(Delta(p1 + u1, p2 + u2, pc - uc) - Delta(p1, p2, pc))
    truth("B SymPy: the upper corner of Delta exceeds Delta by a1 u1 + a2 u2 + uc", sp.simplify(ext_hi - (a1 * u1 + a2 * u2 + uc)) == 0)


# ---------------------------------------------------------------------------------------------
# C. 1803 to 1805
# ---------------------------------------------------------------------------------------------
N1803 = {"oxygen": "5.66", "azot": "4", "carbone": "4.5", "water": "6.66", "ammonia": "5", "nitrous gas": "9.66", "nitrous oxide": "13.66",
         "nitric acid": "15.32", "sulphur": "17", "sulphureous acid": "22.66", "sulphuric acid": "28.32", "carbonic acid": "15.8",
         "gaseous oxide of carbone": "10.2"}
T1805 = [("hydrogen", "1"), ("azot", "4.2"), ("carbone", "4.3"), ("ammonia", "5.2"), ("oxygen", "5.5"), ("water", "6.5"), ("phosphorus", "7.2"),
         ("phosphuretted hydrogen", "8.2"), ("nitrous gas", "9.3"), ("ether", "9.6"), ("gaseous oxide of carbone", "9.8"), ("nitrous oxide", "13.7"),
         ("sulphur", "14.4"), ("nitric acid", "15.2"), ("sulphuretted hydrogen", "15.4"), ("carbonic acid", "15.3"), ("alcohol", "15.1"),
         ("sulphureous acid", "19.9"), ("sulphuric acid", "25.4"), ("carburetted hydrogen from stagnant water", "6.3"), ("olefiant gas", "5.3")]
W05 = {n: F(p) for n, p in T1805}
P05 = dict(T1805)


def secC():
    truth("C the table of 1805 has 21 entries", len(T1805) == 21)
    truth("C 13 of the 14 entries of the notebook have a different print in 1805; hydrogen (the unit) is the fourteenth", len(N1803) == 13)
    ch = {}
    for n, p3 in N1803.items():
        p5 = P05[n]
        d = F(p5) - F(p3)
        b = hu(p5) + hu(p3)
        ch[n] = (d, b)
    want = {"oxygen": "-0.16", "azot": "0.2", "carbone": "-0.2", "water": "-0.16", "ammonia": "0.2", "nitrous gas": "-0.36", "nitrous oxide": "0.04",
            "nitric acid": "-0.12", "sulphur": "-2.6", "sulphureous acid": "-2.76", "sulphuric acid": "-2.92", "carbonic acid": "-0.5",
            "gaseous oxide of carbone": "-0.4"}
    truth("C the 13 changes in the printed digits", all(ch[k][0] == F(v) for k, v in want.items()))
    # corners check of the half-width
    for n, p3 in N1803.items():
        lo, hi = corners(lambda x, y: x - y, [F(P05[n]), F(p3)], [hu(P05[n]), hu(p3)])
        truth(f"C box of {n}", (lo, hi) == (ch[n][0] - ch[n][1], ch[n][0] + ch[n][1]))
    out = sorted(n for n, (d, b) in ch.items() if not (abs(d) <= b))
    inn = sorted(n for n, (d, b) in ch.items() if abs(d) <= b)
    REPORT.append(("C change excluded from zero", out))
    REPORT.append(("C change includes zero", inn))
    chk("C 10 of 13 changes lie outside zero with the half units of both prints", len(out), 10)
    truth("C the 3 that include zero are azot, ammonia and nitrous oxide", inn == ["ammonia", "azot", "nitrous oxide"])
    chk("C bound of the change of azot: 1/2 + 0.05 = 0.55", ch["azot"][1], F("0.55"))
    chk("C bound of the change of oxygen: 0.005 + 0.05 = 0.055", ch["oxygen"][1], F("0.055"))
    chk("C bound of the change of sulphur: 1/2 + 0.05 = 0.55", ch["sulphur"][1], F("0.55"))
    chk("C bound of the change of sulphuric acid: 0.005 + 0.05 = 0.055", ch["sulphuric acid"][1], F("0.055"))
    chk("C bound of the change of carbonic acid: 0.05 + 0.05 = 0.1", ch["carbonic acid"][1], F("0.1"))
    big = sorted(n for n, (d, b) in ch.items() if abs(d) > F("0.5"))
    truth("C the three sulphur entries change by more than 0.5 in the printed digits; the other ten by 0.5 or less", big == ["sulphur", "sulphureous acid", "sulphuric acid"])
    chk("C the other ten move by 0.5 or less: the largest is carbonic acid, 0.5", max(abs(ch[n][0]) for n in ch if n not in big), F("0.5"))
    chk("C the three sulphur entries fall by 2.6, 2.76, 2.92", [-ch[n][0] for n in big], [F("2.6"), F("2.76"), F("2.92")])
    # the three sulphur entries lie outside zero with their own bounds
    truth("C each sulphur entry's fall exceeds its own bound (0.55, 0.055, 0.055)", all(abs(ch[n][0]) > ch[n][1] for n in big))
    # sulphur 17 -> 14.4 as a per cent
    pct = lambda a, b: 100 * (a - b) / a
    chk("C sulphur 17 to 14.4: 15.29 per cent", pct(F(17), F("14.4")), F(2600, 17) / 10 * 1, F(1, 1000))
    lo, hi = corners(pct, [F(17), F("14.4")], [hu("17"), hu("14.4")])
    REPORT.append(("C sulphur fall per cent box", (float(lo), float(hi))))
    chk("C sulphur fall per cent, lower corner 12.42", lo, F(100) * (F(33, 2) - F("14.45")) / F(33, 2), 0)
    chk("C sulphur fall per cent, upper corner 18.00", hi, F(100) * (F(35, 2) - F("14.35")) / F(35, 2), 0)
    truth("C 15.3 per cent printed; box 12.4 to 18.0", (r(lo, 1), r(hi, 1), r(pct(F(17), F("14.4")), 1)) == (12.4, 18.0, 15.3))


# ---------------------------------------------------------------------------------------------
# D. The table of 1805: order of print
# ---------------------------------------------------------------------------------------------
def secD():
    seq = [F(p) for _, p in T1805]
    truth("D the order of print is 1, 4.2, 4.3, 5.2, 5.5, 6.5, 7.2, 8.2, 9.3, 9.6, 9.8, 13.7, 14.4, 15.2, 15.4, 15.3, 15.1, 19.9, 25.4, 6.3, 5.3",
          seq == [F(x) for x in "1 4.2 4.3 5.2 5.5 6.5 7.2 8.2 9.3 9.6 9.8 13.7 14.4 15.2 15.4 15.3 15.1 19.9 25.4 6.3 5.3".split()])
    falls = [(T1805[i][0], T1805[i + 1][0]) for i in range(20) if seq[i + 1] < seq[i]]
    chk("D 4 adjacent falls in the order of print", len(falls), 4)
    truth("D the falls: sulphuretted hydrogen to carbonic acid, carbonic acid to alcohol, sulphuric acid to carburetted hydrogen, carburetted hydrogen to olefiant gas",
          falls == [("sulphuretted hydrogen", "carbonic acid"), ("carbonic acid", "alcohol"), ("sulphuric acid", "carburetted hydrogen from stagnant water"),
                    ("carburetted hydrogen from stagnant water", "olefiant gas")])
    truth("D the first 19 entries end at 25.4, the largest of the table", seq[18] == max(seq) == F("25.4"))
    truth("D from 15.2 the next three entries 15.4, 15.3, 15.1 fall in print order and are all above 15.1", seq[13:17] == [F("15.2"), F("15.4"), F("15.3"), F("15.1")])
    truth("D 6.3 and 5.3 follow 25.4", seq[19:] == [F("6.3"), F("5.3")])
    chk("D the table has 21 entries", len(seq), 21)


# ---------------------------------------------------------------------------------------------
# E. The sum test with compositions that the paper of 1805 does not print
# ---------------------------------------------------------------------------------------------
U05 = {n: hu(p) for n, p in T1805}
U05["hydrogen"] = F(0)  # the unit of the scale
COMP08 = [("ammonia", {"azot": 1, "hydrogen": 1}), ("water", {"hydrogen": 1, "oxygen": 1}), ("nitrous gas", {"azot": 1, "oxygen": 1}),
          ("gaseous oxide of carbone", {"carbone": 1, "oxygen": 1}), ("nitrous oxide", {"azot": 2, "oxygen": 1}), ("nitric acid", {"azot": 1, "oxygen": 2}),
          ("sulphuretted hydrogen", {"sulphur": 1, "hydrogen": 3}), ("carbonic acid", {"carbone": 1, "oxygen": 2}), ("alcohol", {"carbone": 3, "hydrogen": 1}),
          ("sulphuric acid", {"sulphur": 1, "oxygen": 3}), ("carburetted hydrogen from stagnant water", {"carbone": 1, "hydrogen": 2}),
          ("olefiant gas", {"carbone": 1, "hydrogen": 1})]
COMP13 = [("ammonia", {"azot": 1, "hydrogen": 1}), ("water", {"hydrogen": 1, "oxygen": 1}), ("phosphuretted hydrogen", {"phosphorus": 1, "hydrogen": 1}),
          ("nitrous gas", {"azot": 1, "oxygen": 1}), ("gaseous oxide of carbone", {"carbone": 1, "oxygen": 1}), ("nitrous oxide", {"azot": 2, "oxygen": 1}),
          ("sulphuretted hydrogen", {"sulphur": 1, "hydrogen": 1}), ("nitric acid", {"azot": 1, "oxygen": 2}), ("carbonic acid", {"carbone": 1, "oxygen": 2}),
          ("sulphureous acid", {"sulphur": 1, "oxygen": 1}), ("sulphuric acid", {"sulphur": 1, "oxygen": 2}), ("olefiant gas", {"carbone": 1, "hydrogen": 1}),
          ("carburetted hydrogen from stagnant water", {"carbone": 1, "hydrogen": 2})]


def test(comps):
    res = {}
    for n, comp in comps:
        d, lo, hi, b = sum_box(comp, P05, U05, P05[n])
        res[n] = (d, lo, hi, b)
    return res


def secE():
    r12 = test(COMP08)
    ex12 = sorted(n for n, v in r12.items() if v[0] == 0)
    chk("E with the compositions of 1808: 7 of 12 equal their sum in the printed digits", len(ex12), 7)
    differ = {n: float(v[0]) for n, v in r12.items() if v[0] != 0}
    truth("E the 5 that differ: nitrous gas +0.4, nitrous oxide +0.2, sulphuretted hydrogen +2.0, alcohol -1.2, sulphuric acid +5.5",
          differ == {"nitrous gas": 0.4, "nitrous oxide": 0.2, "sulphuretted hydrogen": 2.0, "alcohol": -1.2, "sulphuric acid": 5.5})
    in12 = sorted(n for n, v in r12.items() if v[1] <= 0 <= v[2])
    out12 = sorted(n for n, v in r12.items() if not (v[1] <= 0 <= v[2]))
    REPORT.append(("E 12: zero inside the box", in12))
    REPORT.append(("E 12: zero outside the box", out12))
    chk("E 12-set: zero lies inside the box of 8 of the 12 (the 7 exact and nitrous oxide, at the corner)", len(in12), 8)
    truth("E 12-set: zero is outside the box of nitrous gas, sulphuretted hydrogen, alcohol, sulphuric acid", out12 == ["alcohol", "nitrous gas", "sulphuretted hydrogen", "sulphuric acid"])
    ng, no = r12["nitrous gas"], r12["nitrous oxide"]
    chk("E nitrous gas: d = 0.4, bound 3 x 0.05 = 0.15, box 0.25 to 0.55", (ng[0], ng[3], ng[1], ng[2]), (F("0.4"), F("0.15"), F("0.25"), F("0.55")))
    chk("E nitrous oxide: d = 0.2, bound 4 x 0.05 = 0.20, box 0.00 to 0.40 (zero at the lower corner)", (no[0], no[3], no[1], no[2]), (F("0.2"), F("0.2"), F(0), F("0.4")))
    r13 = test(COMP13)
    ex13 = sorted(n for n, v in r13.items() if v[0] == 0)
    chk("E with sulphur on 1:1 and 1:2: 11 of 13 equal their sum in the printed digits", len(ex13), 11)
    truth("E the 2 that differ are nitrous gas (+0.4) and nitrous oxide (+0.2)",
          sorted(n for n, v in r13.items() if v[0] != 0) == ["nitrous gas", "nitrous oxide"])
    out13 = sorted(n for n, v in r13.items() if not (v[1] <= 0 <= v[2]))
    truth("E 13-set: zero is outside the box of nitrous gas only", out13 == ["nitrous gas"])
    # review A B3: the second set leaves out alcohol (3 carbone + hydrogen, no sulphur, difference -1.2 as in the first set)
    alc = [c for c in COMP08 if c[0] == "alcohol"]
    chk("E the second set has 13 entries and no alcohol (12 + 2 phosphuretted hydrogen and sulphureous acid, minus alcohol)", (len(COMP13), "alcohol" in [n for n, _ in COMP13]), (13, False))
    r14 = test(COMP13 + alc)
    chk("E with alcohol put back: 14 entries, 11 equal their sum", (len(r14), sorted(n for n, v in r14.items() if v[0] == 0).__len__()), (14, 11))
    truth("E with alcohol: the 3 that differ are nitrous gas (+0.4), nitrous oxide (+0.2) and alcohol (-1.2)",
          {n: float(v[0]) for n, v in r14.items() if v[0] != 0} == {"nitrous gas": 0.4, "nitrous oxide": 0.2, "alcohol": -1.2})
    truth("E alcohol differs by the same -1.2 in the 12-set and in the 14-set", r12["alcohol"][0] == r14["alcohol"][0] == F("-1.2"))
    # the same sum for the matched entries, written with the bounds of the printed inputs
    chk("E the 21 entries are 6 simple, 12 matched and 3 unmatched", 6 + 12 + 3, 21)
    unmatched = sorted(set(n for n, _ in T1805) - set(n for n, _ in COMP08)
                       - {"hydrogen", "azot", "carbone", "oxygen", "phosphorus", "sulphur"})
    truth("E the 3 unmatched: ether, phosphuretted hydrogen, sulphureous acid", unmatched == ["ether", "phosphuretted hydrogen", "sulphureous acid"])
    # the two numbers of the nitrous pair (9.295): ratio with its box
    pct = lambda a, b, c: 100 * (a + b - c) / c
    lo, hi = corners(pct, [F("4.2"), F("5.5"), F("9.3")], [hu("4.2"), hu("5.5"), hu("9.3")])
    chk("E nitrous gas 0.4 is 4.30 per cent of 9.3", pct(F("4.2"), F("5.5"), F("9.3")), F(400, 93), 0)
    REPORT.append(("E nitrous gas excess per cent box", (float(lo), float(hi))))
    truth("E nitrous gas excess per cent: 4.3, box 2.7 to 5.9", (r(pct(F("4.2"), F("5.5"), F("9.3")), 1), r(lo, 1), r(hi, 1)) == (4.3, 2.7, 5.9))


# ---------------------------------------------------------------------------------------------
# F. What each entry allows: combinations of at most 4 simple units that equal a printed weight in its digits
# ---------------------------------------------------------------------------------------------
SIMPLE = ["hydrogen", "azot", "carbone", "oxygen", "phosphorus", "sulphur"]


def secF():
    hits = {}
    for n, p in T1805:
        if n in SIMPLE:
            continue
        h = []
        for counts in itertools.product(range(0, 4), repeat=6):
            if sum(counts) == 0 or sum(counts) > 4:
                continue
            if sum(W05[k] * c for k, c in zip(SIMPLE, counts)) == W05[n]:
                h.append(counts)
        hits[n] = h

    def show(c):
        return " + ".join((f"{v} " if v > 1 else "") + k for k, v in zip(SIMPLE, c) if v)
    REPORT.append(("F hits", {n: [show(c) for c in h] for n, h in hits.items() if h}))
    truth("F nitrous gas 9.3 has no combination of 4 or fewer simple units", hits["nitrous gas"] == [])
    truth("F ammonia 5.2 is azot + hydrogen only", [show(c) for c in hits["ammonia"]] == ["hydrogen + azot"])
    truth("F water 6.5 is hydrogen + oxygen only", [show(c) for c in hits["water"]] == ["hydrogen + oxygen"])
    truth("F nitric acid 15.2 is azot + 2 oxygen only", [show(c) for c in hits["nitric acid"]] == ["azot + 2 oxygen"])
    chk("F sulphureous acid 19.9 has 3 combinations", len(hits["sulphureous acid"]), 3)
    chk("F sulphuric acid 25.4 has 2 combinations", len(hits["sulphuric acid"]), 2)
    truth("F sulphur + oxygen is one of the three for sulphureous acid and sulphur + 2 oxygen one of the two for sulphuric acid",
          any(show(c) == "oxygen + sulphur" for c in hits["sulphureous acid"]) and any(show(c) == "2 oxygen + sulphur" for c in hits["sulphuric acid"]))
    chk("F nitrous oxide 13.7 has 2 combinations", len(hits["nitrous oxide"]), 2)
    truth("F neither combination of nitrous oxide is 2 azot + oxygen", (0, 2, 0, 1, 0, 0) not in hits["nitrous oxide"])
    chk("F ether 9.6 = hydrogen + 2 carbone: 1 + 8.6", 1 + 2 * W05["carbone"], W05["ether"])
    chk("F phosphuretted hydrogen 8.2 = hydrogen + phosphorus: 1 + 7.2", 1 + W05["phosphorus"], W05["phosphuretted hydrogen"])


# ---------------------------------------------------------------------------------------------
# G. Nitrous pair, in the Davy comparison below (H)
# H. Davy's shares of nitrogen by weight against the weights of two tables, and the notebook of 22 Dec. 1803
# ---------------------------------------------------------------------------------------------
DAVY = {"nitrous gas": "44.05", "nitrous oxide": "63.30", "nitric acid": "29.50"}
COMPN = {"nitrous gas": (1, 1), "nitrous oxide": (2, 1), "nitric acid": (1, 2)}


def share(nn, no):
    return lambda a, o: 100 * nn * a / (nn * a + no * o)


def secH():
    # q = 100 a_N P_N / (a_N P_N + a_O P_O) is increasing in P_N and decreasing in P_O, so its extremes over the box are at two corners
    aN, aO, PN, PO = sp.symbols("aN aO PN PO", positive=True)
    q = 100 * aN * PN / (aN * PN + aO * PO)
    truth("H SymPy: dq/dPN = 100 aN aO PO / (aN PN + aO PO)^2 > 0", sp.simplify(sp.diff(q, PN) - 100 * aN * aO * PO / (aN * PN + aO * PO) ** 2) == 0)
    truth("H SymPy: dq/dPO = -100 aN aO PN / (aN PN + aO PO)^2 < 0", sp.simplify(sp.diff(q, PO) + 100 * aN * aO * PN / (aN * PN + aO * PO) ** 2) == 0)
    box1805, boxTh = {}, {}
    for g, (nn, no) in COMPN.items():
        f = share(nn, no)
        c = f(F("4.2"), F("5.5"))
        lo, hi = corners(f, [F("4.2"), F("5.5")], [hu("4.2"), hu("5.5")])
        box1805[g] = (c, lo, hi)
        cT = f(F(5), F(6))
        loT, hiT = corners(f, [F(5), F(6)], [hu("5"), hu("6")])
        boxTh[g] = (cT, loT, hiT)
    want = {"nitrous gas": ("43.30", "42.78", "43.81"), "nitrous oxide": ("60.43", "59.93", "60.93"), "nitric acid": ("27.63", "27.21", "28.05")}
    for g, (c, lo, hi) in box1805.items():
        truth(f"H 1805 share of {g}: {r(c)} box {r(lo)} to {r(hi)}", (r(c), r(lo), r(hi)) == tuple(float(x) for x in want[g]))
        dv = F(DAVY[g])
        dlo, dhi = dv - hu(DAVY[g]), dv + hu(DAVY[g])
        truth(f"H Davy's {g} {DAVY[g]} (+-0.005) lies outside the 1805 box", dhi < lo or dlo > hi)
        REPORT.append((f"H gap {g}", (float(c - dv), float(dlo - hi))))
    chk("H 1805 shares against Davy (centre): -0.75, -2.87, -1.87",
        [round(float(box1805[g][0] - F(DAVY[g])), 2) for g in COMPN], [-0.75, -2.87, -1.87], F(1, 1000) * 0)
    wantT = {"nitrous gas": ("45.45", "40.91", "50.00"), "nitrous oxide": ("62.50", "58.06", "66.67"), "nitric acid": ("29.41", "25.71", "33.33")}
    for g, (c, lo, hi) in boxTh.items():
        truth(f"H Thomson's weights (N 5, O 6): share of {g}: {r(c)} box {r(lo)} to {r(hi)}", (r(c), r(lo), r(hi)) == tuple(float(x) for x in wantT[g]))
        dv = F(DAVY[g])
        truth(f"H Davy's {g} lies inside the box of the weights 5 and 6", lo <= dv <= hi)
    chk("H Thomson's weights against Davy (centre): +1.40, -0.80, -0.09",
        [round(float(boxTh[g][0] - F(DAVY[g])), 2) for g in COMPN], [1.40, -0.80, -0.09])
    truth("H the widths of the three boxes of the weights 5 and 6 are 9.1, 8.6 and 7.6 points", sorted(r(boxTh[g][2] - boxTh[g][1], 1) for g in COMPN) == [7.6, 8.6, 9.1])
    # gaps of the 1805 box from Davy's print
    chk("H the gaps from the lower end of Davy's range to the upper corner of the 1805 box: 0.23, 2.36, 1.44",
        [r(F(DAVY[g]) - hu(DAVY[g]) - box1805[g][2], 2) for g in COMPN], [0.23, 2.36, 1.44], F(1, 10 ** 9))
    # the notebook of 22 Dec. 1803: shares printed 42.1, 62, 26.7; weights taken: azote 4 (print of 6 Sept.), oxygen 5.5 (print of 1805)
    PR = {"nitrous gas": "42.1", "nitrous oxide": "62", "nitric acid": "26.7"}
    out = {}
    for g, (nn, no) in COMPN.items():
        f = share(nn, no)
        c = f(F(4), F("5.5"))
        lo, hi = corners(f, [F(4), F("5.5")], [hu("4"), hu("5.5")])
        p = F(PR[g])
        plo, phi = p - hu(PR[g]), p + hu(PR[g])
        out[g] = (c, lo, hi, p)
        truth(f"H 22 Dec. 1803, {g}: print {PR[g]} lies inside the box {r(lo)} to {r(hi)}", lo <= p <= hi)
        truth(f"H 22 Dec. 1803, {g}: the print's own box meets the computed box", not (phi < lo or plo > hi))
    truth("H 22 Dec. 1803 centre values 42.11, 59.26, 26.67", [r(out[g][0]) for g in COMPN] == [42.11, 59.26, 26.67])
    truth("H 22 Dec. 1803 boxes: 38.67 to 45.23; 55.78 to 62.28; 23.97 to 29.22",
          [(r(out[g][1]), r(out[g][2])) for g in COMPN] == [(38.67, 45.23), (55.78, 62.28), (23.97, 29.22)])
    prec_ok = lambda g, tol: abs(out[g][0] - out[g][3]) <= tol
    truth("H nitrous gas 42.1 and nitric acid 26.7 are inside half the last printed unit (0.05) of the centre values; nitrous oxide 62 is not (2.74 from 59.26)",
          prec_ok("nitrous gas", F("0.05")) and prec_ok("nitric acid", F("0.05")) and not prec_ok("nitrous oxide", F(1, 2)) and r(out["nitrous oxide"][3] - out["nitrous oxide"][0]) == 2.74)
    truth("H the prints 42.1 and 26.7 are 0.005 and 0.033 from the centre values", [r(abs(out[g][0] - out[g][3]), 3) for g in ("nitrous gas", "nitric acid")] == [0.005, 0.033])
    chk("H the print 62 is 0.28 below the upper corner 62.28", r(out["nitrous oxide"][2] - out["nitrous oxide"][3], 2), 0.28)
    # the azote weight that reproduces the print 42.1 with oxygen 5.5, and 62 for nitrous oxide
    wN = sp.symbols("wN", positive=True)
    sol = sp.solve(sp.Eq(100 * wN / (wN + sp.Rational(11, 2)), sp.Rational(421, 10)), wN)
    truth("H SymPy: share 42.1 with oxygen 5.5 needs azote 3.9991", len(sol) == 1 and round(float(sol[0]), 4) == 3.9991)
    sol2 = sp.solve(sp.Eq(100 * 2 * wN / (2 * wN + sp.Rational(11, 2)), 62), wN)
    truth("H SymPy: share 62 for nitrous oxide with oxygen 5.5 needs azote 4.4868", len(sol2) == 1 and round(float(sol2[0]), 4) == 4.4868)
    truth("H the azote 4.4868 lies inside the half unit box of the whole number 4 (3.5 to 4.5), 0.0132 below the upper end", 3.5 <= float(sol2[0]) <= 4.5 and round(4.5 - float(sol2[0]), 4) == 0.0132)


# ---------------------------------------------------------------------------------------------
# I. Five weights of oxygen
# ---------------------------------------------------------------------------------------------
def secI():
    vals = [("6 Sept. 1803 (notebook)", "5.66"), ("26 Aug. 1804 (Thomson's journal)", "6.5"), ("1805 print", "5.5"),
            ("Thomson 1810 and the paper read 14 Jan. 1808", "6"), ("Dalton 1808", "7")]
    chk("I five values of the weight of oxygen", [F(v) for _, v in vals], [F("5.66"), F("6.5"), F("5.5"), F(6), F(7)])
    chk("I lowest 5.5 and highest 7: ratio 14/11 = 1.2727", F(7) / F("5.5"), F(14, 11))
    chk("I the spread 1.5 is 3/11 of 5.5 = 27.27 per cent", (F(7) - F("5.5")) / F("5.5"), F(3, 11))
    lo, hi = corners(lambda a, b: a / b, [F(7), F("5.5")], [hu("7"), hu("5.5")])
    truth("I the ratio 7 / 5.5 with the half units 1/2 and 0.05: box 1.171 to 1.376", (r(lo, 3), r(hi, 3)) == (1.171, 1.376))
    lo2, hi2 = corners(lambda a, b: 100 * (a - b) / b, [F(7), F("5.5")], [hu("7"), hu("5.5")])
    truth("I the spread as per cent of 5.5: 27.3, box 17.1 to 37.6", (r(F(3, 11) * 100, 1), r(lo2, 1), r(hi2, 1)) == (27.3, 17.1, 37.6))
    vv = [F(v) for _, v in vals]
    truth("I the values by date are not monotonic: 5.66, 6.5, 5.5, 6, 7", any(vv[i + 1] < vv[i] for i in range(4)))
    chk("I the fall from 6.5 (Aug. 1804) to 5.5 (print of 1805) is 1.0", vv[1] - vv[2], 1)


def main():
    for f in (secA, secB, secC, secD, secE, secF, secH, secI):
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
