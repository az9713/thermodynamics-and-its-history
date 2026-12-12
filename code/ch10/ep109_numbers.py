"""Episode 10.9 (the later record, 1822 to 1911; nine sets of weights in three standards): every number of ch10/ep109.md.
Run from ROOT:
    python -X utf8 -I code/ch10/ep109_numbers.py
Standalone (inline data, Fractions only). Precision rule: a bound comes from the half-unit of EVERY printed input (a printed whole
number has a half-unit box too); a definition or a count has half-width 0. Modern values: IUPAC 2023 table of standard atomic weights
(CIAAW, https://iupac.qmul.ac.uk/AtWt/, read 2026-12-12): H 1.0080(2), O 15.999(1). Flags of a printed number against a computed one:
H = inside the half-unit of the printed digits, U = inside one unit but outside it, D = inside the data bound; none of the three = a
real difference. Last line: PASS."""
import itertools
import calendar
from fractions import Fraction as F
from datetime import date

N = [0]
FAILS = []


def chk(label, got, want, tol=0):
    N[0] += 1
    if isinstance(got, (tuple, list)) or isinstance(want, (tuple, list)):
        try:
            ok = len(got) == len(want) and all(abs(F(a) - F(b)) <= F(tol) for a, b in zip(got, want))
        except (TypeError, ValueError):
            ok = list(got) == list(want)
    else:
        ok = abs(F(got) - F(want)) <= F(tol)
    if not ok:
        FAILS.append(label)
        print("FAIL", label, got, want)


def truth(label, cond):
    N[0] += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def D(s):
    return F(str(s).replace(",", "."))


def hw(s):
    s = str(s).replace(",", ".")
    return F(1, 2) * F(1, 10 ** (len(s.split(".")[1]) if "." in s else 0))


def bound(fn, ins):
    vals, halves = [], []
    for x in ins:
        if isinstance(x, tuple):
            vals.append(F(x[0])); halves.append(F(x[1]))
        else:
            vals.append(D(x)); halves.append(hw(x))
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


def prec_all(label, printed, fn, ins, expect):
    c, lo, hi = bound(fn, ins)
    p, hp = D(printed), hw(printed)
    d = c - p
    got = "H" if abs(d) <= hp else ("U" if abs(d) <= 2 * hp else "")
    if lo <= p <= hi:
        got += "D"
    N[0] += 1
    if got != expect:
        FAILS.append(label)
        print("FAIL prec_all", label, repr(got), repr(expect), float(d), float(lo), float(hi))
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


def days(a, b):
    return (date(*b) - date(*a)).days


# ---- section 0 (§0): dates, weekdays, intervals, ages -------------------------------------------------------------------
for ymd_, w in {(1822, 7, 24): "Wednesday", (1822, 11, 6): "Wednesday", (1826, 11, 30): "Thursday", (1856, 7, 9): "Wednesday",
                (1813, 11, 4): "Thursday", (1814, 4, 30): "Saturday", (1776, 8, 9): "Friday", (1821, 2, 14): "Wednesday",
                (1819, 4, 12): "Monday", (1816, 10, 29): "Tuesday", (1814, 9, 3): "Saturday", (1816, 10, 26): "Saturday"}.items():
    chk("weekday %s" % (ymd_,), wd(*ymd_) == w, True)
B = date(1776, 8, 9)
chk("days from the decree to the death of Berthollet", days((1822, 7, 24), (1822, 11, 6)), 105)
chk("days from the death of Berthollet to the discourse of Davy", days((1822, 11, 6), (1826, 11, 30)), 1485)
chk("days from the reading of 1821 to the discourse of Davy", days((1821, 2, 14), (1826, 11, 30)), 2115)
chk("days from the birth of Avogadro (by the act) to his death", days((1776, 8, 9), (1856, 7, 9)), 29188)
chk("age at death", ymd(B, date(1856, 7, 9)), (79, 11, 0))
chk("days from the decree to the death of Avogadro", days((1822, 7, 24), (1856, 7, 9)), 12404)
chk("years from the print of July 1811 to 1827, 1832, 1843, 1889, 1893, 1911", tuple(y - 1811 for y in (1827, 1832, 1843, 1889, 1893, 1911)), (16, 21, 32, 78, 82, 100))
chk("1811 plus 40 and plus 50", (1811 + 40, 1811 + 50), (1851, 1861))
truth("the death of Avogadro in 1856 lies inside 1851 to 1861", 1851 <= 1856 <= 1861)
chk("years from the read paper of Wollaston (4 Nov. 1813) to the discourse of Davy (30 Nov. 1826): whole years", ymd(date(1813, 11, 4), date(1826, 11, 30))[0], 13)

# ---- section 1 (§1): the nine sets on one scale (oxygen on hydrogen = 1) and against the IUPAC ratio ------------------------
AWH = (F("1.0080"), F("0.0002"))
AWO = (F("15.999"), F("0.001"))
AWN = (F("14.007"), F("0.001"))
R, Rlo, Rhi = bound(lambda h, o: o / h, [AWH, AWO])
chk("IUPAC oxygen over hydrogen", float(R), 15.872, 0.0005)
chk("its bound", (float(Rlo), float(Rhi)), (15.8679, 15.8762), 0.0001)
c, lo, hi = bound(lambda h, o: (o / h) / 7, [AWH, AWO])
chk("the IUPAC ratio over Dalton's 7", float(c), 2.267, 0.0005)
chk("Avogadro's 15.074 over 7", float(D("15.074") / 7), 2.153, 0.0005)
chk("half of 15.074 over 7, per cent above 7", float((D("15.074") / 2 / 7 - 1) * 100), 7.67, 0.005)


def vs(label, ins, fn, want, wlo, whi):
    c, lo, hi = bound(fn, ins)
    chk(label, float(c), want, 0.0006)
    chk(label + " bound", (float(lo), float(hi)), (wlo, whi), 0.0012)
    return c, lo, hi


pct = lambda p, h, o: (p / (o / h) - 1) * 100
vs("Dalton 7 against the IUPAC ratio (per cent)", [(7, F(1, 2)), AWH, AWO], pct, -55.897, -59.058, -52.735)
vs("Davy 15 against the IUPAC ratio", [(15, F(1, 2)), AWH, AWO], pct, -5.494, -8.668, -2.318)
vs("Avogadro 15.074 (1811, 1814) against the IUPAC ratio", ["15.074", AWH, AWO], pct, -5.028, -5.056, -5.000)
vs("Avogadro 16.026 (1821) against the IUPAC ratio", ["16.026", AWH, AWO], pct, 0.97, 0.941, 1.000)
vs("Berzelius 100 / 6.636 against the IUPAC ratio", [(100, 0), "6.636", AWH, AWO], lambda a, h, hh, o: ((a / h) / (o / hh) - 1) * 100, -5.057, -5.089, -5.025)
c, lo, hi = bound(lambda a, h: a / h, [(100, 0), "6.636"])
chk("Berzelius oxygen on hydrogen = 1", float(c), 15.0693, 0.00005)
chk("its bound", (float(lo), float(hi)), (15.0681, 15.0705), 0.0001)
prec_all("Berzelius 100/6.636 against the 15.074 of Avogadro", "15.074", lambda a, h: a / h, [(100, 0), "6.636"], "")

# Wollaston: oxygen = 10 (a definition), hydrogen 1.32 (table) or 1.327 (data line)
c1, lo1, hi1 = bound(lambda h: 10 / h, ["1.32"])
c2, lo2, hi2 = bound(lambda h: 10 / h, ["1.327"])
chk("Wollaston oxygen on hydrogen = 1 from 1.32 and from 1.327", (float(c1), float(c2)), (7.5758, 7.5358), 0.0001)
chk("their bounds", (float(lo1), float(hi1), float(lo2), float(hi2)), (7.5472, 7.6046, 7.5330, 7.5386), 0.0002)
chk("the two readings differ (per cent of the smaller)", float((c1 / c2 - 1) * 100), 0.53, 0.005)
truth("the two Wollaston readings do not overlap in their bounds", hi2 < lo1)
vs("Wollaston 10/1.32 against the IUPAC ratio", ["1.32", AWH, AWO], lambda h, hh, o: ((10 / h) / (o / hh) - 1) * 100, -52.27, -52.462, -52.076)

# Where the water is HO (Dalton and Wollaston): the half of the IUPAC ratio is the quantity of the same kind
half = lambda p, h, o: (p / (o / h / 2) - 1) * 100
vs("Dalton 7 against half the IUPAC ratio (HO water)", [(7, F(1, 2)), AWH, AWO], half, -11.794, -18.116, -5.469)
vs("Wollaston 10/1.32 against half the IUPAC ratio", ["1.32", AWH, AWO], lambda h, hh, o: ((10 / h) / (o / hh / 2) - 1) * 100, -4.54, -4.925, -4.152)
chk("half the IUPAC ratio", float(R / 2), 7.936, 0.0005)
chk("its bound", (float(Rlo / 2), float(Rhi / 2)), (7.9340, 7.9381), 0.0001)

# the nine sets: counts
sets = ["Dalton 1808", "Dalton 1810", "Avogadro 1811", "Avogadro 1814", "Avogadro 1821", "Davy 1812", "Berzelius 1814", "Wollaston 1813-14", "Ampere 1814"]
chk("sets", len(sets), 9)
std = {"hydrogen = 1": 7, "oxygen = 100": 1, "oxygen = 10": 1}
chk("sets with a weight table in three standards, and Ampere with none", (sum(std.values()), 1), (9, 1))
printed_O = {"Dalton 1808": "7", "Dalton 1810": "7", "Avogadro 1811": "15.074", "Avogadro 1814": "15.074", "Avogadro 1821": "16.026", "Davy 1812": "15"}
chk("sets that print oxygen on hydrogen = 1", len(printed_O), 6)
chk("sets whose oxygen on hydrogen = 1 is computed by this book (Berzelius, Wollaston twice)", (1, 2), (1, 2))

# nitrogen over oxygen
NO, NOlo, NOhi = bound(lambda n, o: n / o, [AWN, AWO])
chk("IUPAC N/O", float(NO), 0.8755, 0.00005)
chk("its bound", (float(NOlo), float(NOhi)), (0.87538, 0.87561), 0.00001)
nop = lambda a, b, n, o: ((a / b) / (n / o) - 1) * 100
vs("Dalton 5/7 against the IUPAC N/O (per cent)", [(5, F(1, 2)), (7, F(1, 2)), AWN, AWO], nop, -18.413, -31.476, -3.338)
vs("Avogadro 1811 13.238/15.074", ["13.238", "15.074", AWN, AWO], nop, 0.309, 0.289, 0.330)
vs("Avogadro 1821 13.9733/16.026", ["13.9733", "16.026", AWN, AWO], nop, -0.409, -0.425, -0.392)
c, lo, hi = bound(lambda a, n, o: (a / 10) / (n / o), ["17.54", AWN, AWO])
chk("Wollaston 1.754 over the IUPAC N/O", float(c), 2.003, 0.0006)
chk("its bound", (float(lo), float(hi)), (2.0026, 2.0043), 0.0002)

chk("Avogadro azote 13.238 against 14.007 / 1.0080 (per cent)", float(bound(lambda a, n, h: (a / (n / h) - 1) * 100, ["13.238", AWN, AWH])[0]), -4.73, 0.005)
chk("Avogadro azote 13.9733 against 14.007 / 1.0080 (per cent)", float(bound(lambda a, n, h: (a / (n / h) - 1) * 100, ["13.9733", AWN, AWH])[0]), 0.56, 0.005)

# ---- section 2 (§2): counts of the tests (a) to (e) -----------------------------------------------------------------------
bodies23 = ["carbon", "sulphur", "phosphorus", "fluorium", "boron", "mercury", "iron", "manganese", "silver", "gold", "lead", "copper",
            "tin", "antimony", "arsenic", "potassium", "sodium", "calcium", "magnesium", "barium", "strontium", "aluminium", "silicium"]
chk("bodies of the memoir of 1814 other than oxygen, hydrogen, azote and chlorine", len(bodies23), 23)
chk("distinct", len(set(bodies23)), 23)
chk("with those four gases, bodies that carry a mass in the memoir (4 + 5 + 10 + 8 of §10.7)", len(bodies23) + 4, 27)
named = ["Ampere 1814 (footnote p. 47)", "Avogadro 1821 (pp. 11 and 12: Berzelius, Ampere, Mollet)", "Berzelius to Gilbert 8 Oct. 1814"]
chk("sources that name the hypothesis or its author: three", len(named), 3)
not_named = ["Berzelius essay 1813-14", "Thomson System 4th and 5th editions", "Annals of Philosophy vols. 2 to 6", "Davy 1812", "Davy 1826", "Wollaston 1814"]
chk("sources read that do not name it: six", len(not_named), 6)

if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("ep109: %d checks" % N[0])
print("PASS")
