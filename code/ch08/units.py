"""Chapter 8 (Rumford: heat without limit): checks of the frame, CH08-FRAME.md. Run from ROOT:
    python -X utf8 -I code/ch08/units.py          (add -v to list every printed-against-computed flag)
Standalone: inline data, Fractions and SymPy only. Every number of the frame that is not a printed number of a source
comes from this file; a difference between a printed number and a computed number is asserted at its size.
Last line: PASS.
Precision rule (lesson of chapters 6 and 7): a bound comes from the printed precision of the coarsest raw datum behind a
number, not from the digits of a derived number. prec() compares a printed number with a computed one in three ways:
 H = inside the half-unit of the printed digits (the print is a rounding of the computed value),
 U = inside one unit but outside the half-unit (the print is a truncation, or a near miss),
 D = inside the data bound (the raw data, each at the half-unit of its printed digit, allow the difference).
The script fails if a flag set changes. A range over a premise (mu, one or two horses, 15.2 or 15.625, an assumed
constant) is a SENSITIVITY: it is computed and asserted but is never called a bound.
Sections: 0 units, scales, weekdays, Republican dates, intervals, ages; 1..9 the episodes 8.1 to 8.9."""
import itertools
import math
import sys
from fractions import Fraction as F
from datetime import date, timedelta
import sympy as sp

N_CHECKS = 0
NOTES = []
FAILS = []
VERBOSE = "-v" in sys.argv


def chk(label, got, want, tol=0):
    """exact (tol = 0) or tolerance check"""
    global N_CHECKS
    N_CHECKS += 1
    ok = abs(F(got) - F(want)) <= F(tol)
    if not ok:
        FAILS.append(label)
        print("FAIL", label, "got", float(F(got)), "want", float(F(want)))


def truth(label, cond):
    global N_CHECKS
    N_CHECKS += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def decimals(s):
    s = str(s)
    return len(s.split(".")[1]) if "." in s else 0


def prec(label, printed, computed, expect, data=None, hu=None):
    """printed: the number as printed (decimal string or Fraction). computed: the number computed from the printed data.
    expect: the set of flags that must hold, a string made of H, U, D (empty = none). data = data bound (half-width)."""
    global N_CHECKS
    N_CHECKS += 1
    p = F(printed)
    hu = F(hu) if hu is not None else F(1, 2) * F(1, 10 ** decimals(printed))
    d = F(computed) - p
    got = ""
    if abs(d) <= hu:
        got += "H"
    elif abs(d) <= 2 * hu:
        got += "U"
    if data is not None and abs(d) <= F(data):
        got += "D"
    if got != expect:
        FAILS.append(label)
        print("FAIL prec", label, "flags", repr(got), "expected", repr(expect), "diff", float(d))
    NOTES.append((label, str(printed), float(computed), float(d), got))
    return d


def diff(label, printed, computed, size, tol):
    """DIFF: computed - printed must equal size within tol"""
    global N_CHECKS
    N_CHECKS += 1
    d = F(computed) - F(printed)
    if abs(d - F(size)) > F(tol):
        FAILS.append(label)
        print("FAIL diff", label, "got", float(d), "want", float(F(size)))
    return d


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def add_ym(d, years, months):
    import calendar
    mm = d.month - 1 + months
    y, m = d.year + years + mm // 12, mm % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def ymd(d1, d2):
    """years, months, days from d1 to d2 by calendar counting"""
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    months = 0
    while add_ym(d1, y, months + 1) <= d2:
        months += 1
    return y, months, (d2 - add_ym(d1, y, months)).days


def days(d1, d2):
    return (d2 - d1).days


def corners(fn, centers, halves):
    """worst-case range of fn over the corners of the half-unit box of its raw data (a data bound)"""
    vals = []
    for s in itertools.product([-1, 1], repeat=len(centers)):
        vals.append(fn(*[c + sg * h for c, sg, h in zip(centers, s, halves)]))
    return min(vals), max(vals)


# units of the time and modern references (the book's [assumption]s; none is printed in the papers)
GR_AV_LB = 7000                # grains in the pound avoirdupois (modern definition)
GR_TROY_LB = 5760              # grains in the pound Troy
GR_TROY_OZ = 480
GR_AV_OZ = F(7000, 16)         # 437.5
WINE_GAL_IN3 = 231             # cubic inches in the wine gallon
LB_WATER_FT3 = F("62.4")       # lb of water in one cubic foot (modern, near 60 F)
HP_FTLB = 33000                # Watt's horse, foot-pounds a minute, as Joule prints it
MODERN_J = 778                 # foot-pounds per lb-degree F, modern reference (not in any paper of the chapter)
JOULE_772 = 772                # Joule's own value, Phil. Trans. 140 (1850) p. 62

# Republican calendar: first day of each year (an I to an XIV) and the twelve months of 30 days
RSTART = {1: date(1792, 9, 22), 2: date(1793, 9, 22), 3: date(1794, 9, 22), 4: date(1795, 9, 23), 5: date(1796, 9, 22),
          6: date(1797, 9, 22), 7: date(1798, 9, 22), 8: date(1799, 9, 23), 9: date(1800, 9, 23), 10: date(1801, 9, 23),
          11: date(1802, 9, 23), 12: date(1803, 9, 24), 13: date(1804, 9, 23), 14: date(1805, 9, 23)}
RMONTHS = ["vendemiaire", "brumaire", "frimaire", "nivose", "pluviose", "ventose", "germinal", "floreal", "prairial",
           "messidor", "thermidor", "fructidor"]


def rep(day, month, year):
    return RSTART[year] + timedelta(days=RMONTHS.index(month) * 30 + day - 1)


# ------------------------------------------------------------------ section 0
def sec0():
    chk("0 avoirdupois ounce = 437.5 grains", GR_AV_OZ, F("437.5"))
    chk("0 31 lb 7 oz Troy = 181920 grains", 31 * GR_TROY_LB + 7 * GR_TROY_OZ, 181920)
    chk("0 37 lb 7 oz Troy = 216480 grains", 37 * GR_TROY_LB + 7 * GR_TROY_OZ, 216480)
    chk("0 Troy lb = 12 Troy oz", 12 * GR_TROY_OZ, GR_TROY_LB)
    chk("0 100 guineas = 105 pounds (21 shillings against 20)", 100 * F(21, 20), 105)
    chk("0 boiling minus freezing (Fahrenheit) = 180", 212 - 32, 180)
    chk("0 Munich boiling point 210 minus 60 = 150 degrees", 210 - 60, 150)
    chk("0 150/180 = 5/6 of the way from ice-cold to boiling", F(150, 180), F(5, 6))
    chk("0 33000 foot-pounds a minute for 150 minutes", HP_FTLB * 150, 4950000)
    # 18.77 lb of water in wine gallons ("or 2 1/4 wine gallons", p. 91)
    gal = F("18.77") / LB_WATER_FT3 * 1728 / WINE_GAL_IN3
    prec("0 18.77 lb of water in wine gallons against 2 1/4", F(9, 4), gal, "H", hu=F(1, 8))
    # weekdays (proleptic Gregorian; Britain, France and Bavaria Gregorian in these years)
    W = [((1753, 3, 26), "Monday"), ((1778, 12, 17), "Thursday"), ((1785, 4, 28), "Thursday"), ((1794, 5, 8), "Thursday"),
         ((1796, 7, 12), "Tuesday"), ((1796, 7, 18), "Monday"), ((1797, 5, 4), "Thursday"), ((1798, 1, 25), "Thursday"),
         ((1798, 9, 14), "Friday"), ((1798, 9, 21), "Friday"), ((1798, 10, 1), "Monday"), ((1798, 10, 2), "Tuesday"),
         ((1799, 3, 7), "Thursday"), ((1799, 3, 9), "Saturday"), ((1799, 3, 23), "Saturday"), ((1799, 5, 2), "Thursday"),
         ((1799, 12, 23), "Monday"), ((1800, 6, 25), "Wednesday"), ((1801, 1, 5), "Monday"), ((1801, 1, 31), "Saturday"),
         ((1801, 2, 16), "Monday"), ((1801, 3, 8), "Sunday"), ((1801, 3, 11), "Wednesday"), ((1801, 3, 16), "Monday"),
         ((1801, 4, 25), "Saturday"), ((1801, 6, 1), "Monday"), ((1801, 6, 15), "Monday"), ((1801, 7, 6), "Monday"),
         ((1802, 4, 26), "Monday"), ((1802, 5, 9), "Sunday"), ((1802, 11, 11), "Thursday"), ((1803, 3, 11), "Friday"),
         ((1803, 12, 15), "Thursday"), ((1803, 12, 23), "Friday"), ((1804, 2, 2), "Thursday"), ((1804, 2, 3), "Friday"),
         ((1804, 3, 20), "Tuesday"), ((1804, 5, 20), "Sunday"), ((1804, 6, 2), "Saturday"), ((1804, 6, 6), "Wednesday"),
         ((1804, 6, 26), "Tuesday"), ((1805, 10, 22), "Tuesday"), ((1805, 10, 24), "Thursday"), ((1812, 4, 10), "Friday"),
         ((1812, 4, 11), "Saturday"), ((1814, 8, 21), "Sunday"), ((1829, 5, 29), "Friday")]
    for (y, m, d), w in W:
        truth(f"0 weekday {y}-{m}-{d} = {w}", wd(y, m, d) == w)
    # the Royal Society met on Thursdays: every reading date of the chapter
    for y, m, d in [(1785, 4, 28), (1797, 5, 4), (1798, 1, 25), (1799, 5, 2), (1803, 12, 15), (1804, 2, 2), (1802, 11, 11)]:
        truth(f"0 {y}-{m}-{d} is a Thursday", date(y, m, d).weekday() == 3)
    # Republican dates
    truth("0 1 vendemiaire an XII = 24 Sept 1803", rep(1, "vendemiaire", 12) == date(1803, 9, 24))
    truth("0 1 vendemiaire an XIV = 23 Sept 1805", rep(1, "vendemiaire", 14) == date(1805, 9, 23))
    truth("0 9 messidor an XII = 28 June 1804", rep(9, "messidor", 12) == date(1804, 6, 28))
    truth("0 6 messidor an XII = 25 June 1804", rep(6, "messidor", 12) == date(1804, 6, 25))
    truth("0 7 messidor an XII = 26 June 1804", rep(7, "messidor", 12) == date(1804, 6, 26))
    truth("0 10 messidor an XII = 29 June 1804", rep(10, "messidor", 12) == date(1804, 6, 29))
    chk("0 28 June 1804 against the 26 June printed: 2 days", days(date(1804, 6, 26), rep(9, "messidor", 12)), 2)
    chk("0 28 June 1804 against the 29 June printed: -1 day", days(date(1804, 6, 29), rep(9, "messidor", 12)), -1)
    for dd, mm, g in [(28, "ventose", date(1804, 3, 19)), (5, "germinal", date(1804, 3, 26)), (19, "germinal", date(1804, 4, 9)),
                      (10, "floreal", date(1804, 4, 30)), (17, "floreal", date(1804, 5, 7))]:
        truth(f"0 {dd} {mm} an XII = {g}", rep(dd, mm, 12) == g and g.weekday() == 0)
    truth("0 2 brumaire an XIV = 24 Oct 1805", rep(2, "brumaire", 14) == date(1805, 10, 24))
    truth("0 30 vendemiaire an XIV = 22 Oct 1805", rep(30, "vendemiaire", 14) == date(1805, 10, 22))
    truth("0 30 messidor an IV = 18 July 1796", rep(30, "messidor", 4) == date(1796, 7, 18))
    truth("0 22 fructidor an XIII = 9 Sept 1805", rep(22, "fructidor", 13) == date(1805, 9, 9))
    chk("0 an XII has 365 days (an XII begins 24 Sept 1803, an XIII 23 Sept 1804)", days(RSTART[12], RSTART[13]), 365)
    # intervals used in more than one episode
    chk("0 8 May 1794 to 12 July 1796", days(date(1794, 5, 8), date(1796, 7, 12)), 796)
    chk("0 8 May 1794 to 4 May 1797", days(date(1794, 5, 8), date(1797, 5, 4)), 1092)
    chk("0 12 July 1796 to 4 May 1797", days(date(1796, 7, 12), date(1797, 5, 4)), 296)
    chk("0 4 May 1797 to 25 Jan 1798", days(date(1797, 5, 4), date(1798, 1, 25)), 266)
    chk("0 25 Jan 1798 to 2 May 1799", days(date(1798, 1, 25), date(1799, 5, 2)), 462)
    chk("0 2 Feb 1804 to 7 Feb 1804 (the contract)", days(date(1804, 2, 2), date(1804, 2, 7)), 5)
    chk("0 9 May 1802 to 2 Feb 1804", days(date(1802, 5, 9), date(1804, 2, 2)), 634)
    # ages (usual birth dates, OCR; one year of Rumford: the usual record, not re-opened)
    truth("0 Rumford on 21 Aug 1814 = 61 y 4 m 26 d", ymd(date(1753, 3, 26), date(1814, 8, 21)) == (61, 4, 26))
    chk("0 Rumford at death in years (days / 365.25)", F(days(date(1753, 3, 26), date(1814, 8, 21))) / F("365.25"), F("61.40"), F("0.005"))
    truth("0 Rumford on 25 Jan 1798 = 44 y 9 m 30 d", ymd(date(1753, 3, 26), date(1798, 1, 25)) == (44, 9, 30))
    truth("0 Davy on 25 Jan 1798 = 19 y 1 m 8 d", ymd(date(1778, 12, 17), date(1798, 1, 25)) == (19, 1, 8))
    truth("0 Davy on 1 Oct 1798 = 19 y 9 m 14 d", ymd(date(1778, 12, 17), date(1798, 10, 1)) == (19, 9, 14))
    truth("0 Davy on 29 May 1829 = 50 y 5 m 12 d", ymd(date(1778, 12, 17), date(1829, 5, 29)) == (50, 5, 12))
    chk("0 Davy at death in years (18425 days / 365.25 = 50.44)", F(days(date(1778, 12, 17), date(1829, 5, 29))) / F("365.25"), F("50.44"), F("0.005"))
    truth("0 Marie-Anne on 10 Feb 1836 = 78 y 0 m 21 d", ymd(date(1758, 1, 20), date(1836, 2, 10)) == (78, 0, 21))
    truth("0 Marie-Anne on 16 Dec 1771 = 13 y 10 m 26 d", ymd(date(1758, 1, 20), date(1771, 12, 16)) == (13, 10, 26))
    truth("0 Marie-Anne on 19 Jan 1804 = 45 y 11 m 30 d", ymd(date(1758, 1, 20), date(1804, 1, 19)) == (45, 11, 30))
    truth("0 Marie-Anne on 22 Jan 1804 = 46 y 0 m 2 d", ymd(date(1758, 1, 20), date(1804, 1, 22)) == (46, 0, 2))
    truth("0 Marie-Anne on 24 Oct 1805 = 47 y 9 m 4 d", ymd(date(1758, 1, 20), date(1805, 10, 24)) == (47, 9, 4))
    truth("0 Rumford on 24 Oct 1805 = 52 y 6 m 28 d", ymd(date(1753, 3, 26), date(1805, 10, 24)) == (52, 6, 28))


# ------------------------------------------------------------------ section 1: 8.1
def sec1():
    chk("1 8 May 1794 to 12 July 1796 = 796 days", days(date(1794, 5, 8), date(1796, 7, 12)), 796)
    truth("1 8 May 1794 to 12 July 1796 = 2 y 2 m 4 d", ymd(date(1794, 5, 8), date(1796, 7, 12)) == (2, 2, 4))
    truth("1 8 May 1794 to 4 May 1797 = 2 y 11 m 26 d", ymd(date(1794, 5, 8), date(1797, 5, 4)) == (2, 11, 26))
    chk("1 12 July 1796 to 18 July 1796 = 6 days (30 messidor an IV)", days(date(1796, 7, 12), date(1796, 7, 18)), 6)
    chk("1 12 July 1796 to 11 Nov 1802 (the first medals)", days(date(1796, 7, 12), date(1802, 11, 11)), 2312)
    truth("1 12 July 1796 to 11 Nov 1802 = 6 y 3 m 30 d", ymd(date(1796, 7, 12), date(1802, 11, 11)) == (6, 3, 30))
    chk("1 Lavoisier's first marriage to Marie-Anne to 8 May 1794 (days)", days(date(1771, 12, 16), date(1794, 5, 8)), 8179)
    # Traite 1789 to the paper of 1797: years only
    chk("1 Traite 1789 to the paper of 1797: 8 years", 1797 - 1789, 8)
    chk("1 33 simple substances (chapter 7): 5 + 6 + 17 + 5", 5 + 6 + 17 + 5, 33)
    chk("1 pounds: the stock 1000 pounds, one die 105 pounds", F(105, 1000), F("0.105"))


# ------------------------------------------------------------------ section 2: 8.2 the paper of 1798
def sec2():
    # the unit of heat: lb-degree F = heat that raises 1 lb of water by 1 F; Xi_180 = Q/180 in lb of ice-cold water
    Q, M, c, dt = sp.symbols("Q M c dt", positive=True)
    truth("2 definition Q = M c dt, Xi = Q/180: Xi = M c dt/180", sp.simplify((M * c * dt) / 180 - sp.Rational(1, 180) * M * c * dt) == 0)
    # p. 82 footnote: chips against slips, plain mixture
    mw, tw, ms, ts, tf = F(4590), F(119, 2), F(1016) + F(1, 8), F(210), F(63)

    def cmix(mw_, tw_, ms_, ts_, tf_):
        return mw_ * (tf_ - tw_) / (ms_ * (ts_ - tf_))
    # sympy: solve  ms c (ts - tf) = mw (tf - tw)  for c
    cs, MW, TW, MS, TS, TF = sp.symbols("cs MW TW MS TS TF", positive=True)
    sol = sp.solve(sp.Eq(MS * cs * (TS - TF), MW * (TF - TW)), cs)[0]
    truth("2 mixing equation solved for c (sympy)", sp.simplify(sol - MW * (TF - TW) / (MS * (TS - TF))) == 0)
    cp = cmix(mw, tw, ms, ts, tf)
    chk("2 c by the plain mixture = 0.107551 (exact fraction 16065/149370.375)", cp, F(16065) / F("149370.375"))
    chk("2 c plain value to 6 places", cp, F("0.107551"), F("1e-6"))
    lo, hi = corners(cmix, [mw, tw, ms, ts, tf], [F(1, 2), F(1, 4), F(1, 16), F(1, 2), F(1, 2)])
    chk("2 data bound on c: lowest corner 0.0839", lo, F("0.0839"), F("5e-5"))
    chk("2 data bound on c: highest corner 0.1315", hi, F("0.1315"), F("5e-5"))
    half = (hi - lo) / 2
    chk("2 data half-width of c = 0.0238 (22 per cent of c)", half, F("0.0238"), F("5e-5"))
    prec("2 0.1100 (Crawford's rule, p. 82 fn) against the plain mixture", "0.1100", cp, "D", data=half)
    chk("2 the rise of the mixture is 63 - 59 1/2 = 3 1/2 degrees: the coarsest datum", tf - tw, F(7, 2))
    chk("2 half-unit of that rise = 1/2 + 1/4 = 3/4 degree = 21 per cent of 3 1/2", (F(1, 2) + F(1, 4)) / (tf - tw), F(3, 14))
    diff("2 DIFF plain mixture minus printed 0.1100 = -0.00245", "0.1100", cp, F("-0.002449"), F("1e-6"))
    # the cylinder: volume of the cylinder without the neck, printed 385 3/4
    V = math.pi * (7.75 / 2) ** 2 * 9.8 - math.pi * (3.7 / 2) ** 2 * 7.2
    chk("2 volume from the printed diameters and lengths 384.88 cubic inches", F(V), F("384.88"), F("0.005"))
    Vl, Vh = corners(lambda d, L, b, l: F(math.pi * float(d) ** 2 / 4 * float(L) - math.pi * float(b) ** 2 / 4 * float(l)),
                     [F("7.75"), F("9.8"), F("3.7"), F("7.2")], [F(1, 8), F("0.05"), F("0.05"), F("0.05")])
    prec("2 385 3/4 cubic inches against 384.88", F("385.75"), F(V), "D", data=(Vh - Vl) / 2, hu=F(1, 8))
    chk("2 data half-width of the volume = 19.9 cubic inches (the diameter 7 3/4 to the eighth)", (Vh - Vl) / 2, F("19.9"), F("0.1"))
    chk("2 geometry: 9.8 - 7.2 = 2.6 inches of bottom (p. 83)", F("9.8") - F("7.2"), F("2.6"))
    chk("2 32 turns a minute x 30 minutes = 960", 32 * 30, 960)
    # Experiment 1 heat
    M1, c1, dT1 = F("113.13"), F("0.1100"), F(70)
    Q1 = M1 * c1 * dT1
    chk("2 Q1 = 113.13 x 0.1100 x 70 = 871.101 lb-degrees (cylinder alone, a lower bound for the heat generated)", Q1, F("871.101"))
    chk("2 Q1/180 = 4.83945 lb of ice-cold water ('near 5 lb')", Q1 / 180, F("4.83945"))
    chk("2 '6 1/2 lb of ice' needs 134.0155 degrees per lb of ice (not printed)", Q1 / F(13, 2), F("134.0155"), F("5e-4"))
    chk("2 heat of Exp. 1 a minute (cylinder alone) = 29.04 lb-degrees", Q1 / 30, F("29.0367"), F("5e-4"))
    # the dust
    ratio = M1 * GR_AV_LB / 837
    prec("2 1/948 against 946.129 (113.13 x 7000/837)", "948", ratio, "", data=ratio * (F(1, 2) / 837 + F("0.005") / M1))
    chk("2 data half-width of the ratio 946.1 = 0.607 (837 to the grain, 113.13 to 0.01 lb)", ratio * (F(1, 2) / 837 + F("0.005") / M1), F("0.607"), F("0.001"))
    chk("2 grains per lb that reproduce 948: 7013.84 (a [comparison by this book], not a datum)", F(948) * 837 / M1, F("7013.84"), F("0.005"))
    chk("2 948 x 70 = 66360 (printed)", 948 * 70, 66360)
    chk("2 946.129 x 70 = 66229.0", ratio * 70, F("66229.03"), F("0.005"))
    # the cooling table of p. 86
    tab = [(0, 130), (4, 126), (5, 125), (7, 123), (12, 120), (14, 119), (16, 118), (20, 116), (24, 115), (28, 114), (31, 113),
           (34, 112), (F(75, 2), 111), (41, 110)]
    chk("2 the cooling table has 13 readings after the start", len(tab) - 1, 13)
    chk("2 130 to 110 in 41 minutes: a fall of 20 degrees", tab[0][1] - tab[-1][1], 20)
    rates = [F(a[1] - b[1]) / (b[0] - a[0]) for a, b in zip(tab, tab[1:])]
    chk("2 first rate 1.0 degree a minute", rates[0], 1)
    chk("2 last rate 2/7 = 0.2857 degree a minute", rates[-1], F(2, 7))
    chk("2 mean rate 20/41 = 0.4878", F(20, 41), F("0.4878"), F("5e-5"))
    # a loss estimate by Newton's law (the book's [assumption]; Rumford's paper of 1804 says the law is not exact)
    k = F(1) / (130 + 126 - 2 * 60) * 2   # rate 1.0 deg/min at the mean excess (130+126)/2 - 60 = 68 deg
    chk("2 k of Newton's law from the first 4 minutes = 1/68 a minute", k, F(1, 68))
    mean_excess = F(130 - 60, 2)          # linear heating from 60 to 130
    loss_deg = k * mean_excess * 30
    chk("2 loss in cylinder-degrees over 30 minutes = 15.44", loss_deg, F("15.4412"), F("5e-4"))
    Qloss = M1 * c1 * loss_deg
    chk("2 loss in lb-degrees = 192.1 (sensitivity, not a bound)", Qloss, F("192.1"), F("0.1"))
    chk("2 loss as a share of Q1 = 22.1 per cent (sensitivity)", Qloss / Q1, F("0.2205"), F("0.001"))
    # Experiment 3
    prec("2 row 1 of p. 93: 15.2 against 18 3/4 x 150/180 = 15.625", "15.2", F(75, 4) * 150 / 180, "")
    prec("2 row 1: 15.2 against 18.77 x 150/180 = 15.642", "15.2", F("18.77") * 150 / 180, "")
    prec("2 row 2: 10.37 against 113.13 x 0.11 x 150/180", "10.37", M1 * c1 * 150 / 180, "H")
    prec("2 row 3: 1.01 against 1.21 x 150/180", "1.01", F("1.21") * 150 / 180, "H")
    chk("2 total of the printed rows 15.2 + 10.37 + 1.01 = 26.58", F("15.2") + F("10.37") + F("1.01"), F("26.58"))
    chk("2 total with 15.625: 15.625 + 10.37 + 1.01 = 27.005 (printed rows)", F("15.625") + F("10.37") + F("1.01"), F("27.005"))
    chk("2 total computed in full: 27.00358", F(75, 4) * 150 / 180 + M1 * c1 * 150 / 180 + F("1.21") * 150 / 180, F("27.00358"), F("5e-6"))
    diff("2 DIFF 27.005 minus 26.58 = 0.425 lb", "26.58", F("27.005"), F("0.425"), F("1e-9"))
    chk("2 the heat count of Exp. 3: 26.58 x 180 = 4784.4 lb-degrees", F("26.58") * 180, F("4784.4"))
    chk("2 with 27.005: 4860.9 lb-degrees", F("27.005") * 180, F("4860.9"))
    chk("2 rate of Exp. 3 = 4784.4/150 = 31.896 lb-degrees a minute", F("4784.4") / 150, F("31.896"))
    chk("2 iron part reckoned at 1.21 lb of water: 1.21 x 150 = 181.5", F("1.21") * 150, F("181.5"))
    chk("2 the Exp. 3 readings: 60 to 210 in 150 minutes = 1.0 degree a minute", F(210 - 60, 150), 1)
    pts = [(0, 60), (60, 107), (90, 142), (120, 178), (140, 200), (150, 210)]
    rr = [F(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(pts, pts[1:])]
    chk("2 mean rate 0 to 60 min = 47/60 = 0.7833", rr[0], F(47, 60))
    chk("2 mean rate 60 to 90 min = 35/30 = 1.1667", rr[1], F(35, 30))
    chk("2 mean rate 90 to 120 min = 36/30 = 1.2", rr[2], F(36, 30))
    chk("2 mean rate 120 to 140 min = 22/20 = 1.1", rr[3], F(22, 20))
    chk("2 mean rate 140 to 150 min = 1.0", rr[4], 1)
    # the wax chain
    chk("2 Crawford as quoted: 181920 x 2 1/10 = 382032", 181920 * F(21, 10), 382032)
    chk("2 382032/26 = 14693 7/13 = 14693 14/26", F(382032, 26), F(14693) + F(14, 26))
    prec("2 81.631 against (14693 14/26)/180", "81.631", (F(14693) + F(14, 26)) / 180, "H")
    prec("2 81.631 against 14693/180 (the fraction dropped)", "81.631", F(14693, 180), "")
    chk("2 26.58 lb x 7000 = 186060 grains", F("26.58") * GR_AV_LB, 186060)
    prec("2 188060 grains (printed) against 26.58 x 7000", "188060", F("26.58") * GR_AV_LB, "", data=F("0.005") * GR_AV_LB)
    chk("2 data half-width of 186060 from 26.58 to 0.01 lb = 35 grains", F("0.005") * GR_AV_LB, 35)
    prec("2 2303.8 grains of wax against 188060/81.631", "2303.8", F(188060) / F("81.631"), "H")
    prec("2 2303.8 against 186060/81.631 = 2279.28", "2303.8", F(186060) / F("81.631"), "")
    prec("2 4 8/10 oz Troy against 2303.8/480", F("4.8"), F("2303.8") / GR_TROY_OZ, "H", hu=F("0.05"))
    chk("2 49 grains in 30 minutes x 5 = 245 grains in 150 minutes", 49 * 5, 245)
    chk("2 nine candles burn 2205 grains", 9 * 245, 2205)
    chk("2 candles needed 2303.8/245 = 9.403", F("2303.8") / 245, F("9.4033"), F("5e-5"))
    chk("2 2303.8 against 2205: ratio 1.0448", F("2303.8") / 2205, F("1.0448"), F("5e-5"))
    # the second dust figure and the rate
    prec("2 8 2/3 oz Troy against 4145/480", F(26, 3), F(4145, 480), "H", hu=F(1, 6))
    prec("2 824 grains a half hour against 4145/5", "824", F(4145, 5), "")
    chk("2 4145/5 = 829", F(4145, 5), 829)
    prec("2 5.31 lb a half hour against 26.58/5 = 5.316", "5.31", F("26.58") / 5, "U")
    chk("2 dust per half hour: Exp. 1 837 against Exp. 3 829 (ratio 1.0097)", F(837, 829), F("1.00965"), F("5e-5"))
    # the work and heat reconstruction (the printed numbers fix the ratio only up to mu_f and r_e)
    Wmu = F(960) * 2 * sp.Rational(10000) * sp.Rational(7, 8) / 12
    expr = sp.Rational(960) * 2 * sp.pi * 10000 * sp.Rational(7, 8) / 12
    truth("2 work per unit mu_f = 1.4e6 pi foot-pounds (sympy)", sp.simplify(expr - 1400000 * sp.pi) == 0)
    Wf = float(expr)
    chk("2 work per unit mu_f = 4.398e6 foot-pounds (r_e = 0.875 in, N = 10000 lb, 960 turns)", F(Wf), F("4398229.7"), F("0.1"))
    chk("2 ratio per mu_f = 5049.05 foot-pounds per lb-degree (Q1 = 871.101)", F(Wf) / Q1, F("5049.05"), F("0.01"))
    chk("2 mu_f that makes the ratio 778 = 0.154 (modern constant; sensitivity)", F(MODERN_J) / (F(Wf) / Q1), F("0.15409"), F("5e-5"))
    chk("2 sensitivity r_e = 1.75 in (the end of the borer): the ratio doubles to 10098.09", 2 * F(Wf) / Q1, F("10098.09"), F("0.01"))
    chk("2 sensitivity: 1.75/0.875 = 2", F("1.75") / F("0.875"), 2)
    truth("2 the 3 1/2 inch borer in the 3.7 inch bore: half-length 1.75 < 1.85 inches", F("3.5") / 2 < F("3.7") / 2)


# ------------------------------------------------------------------ section 3: 8.3 the argument by elimination
def sec3():
    # Layer 2: one run bounds a conserved content from below, it does not show an infinite content
    Qrun = F("26.58") * 180
    chk("3 Q delivered by the run of Exp. 3 = 4784.4 lb-degrees", Qrun, F("4784.4"))
    F0, Qd = sp.symbols("F0 Qd", positive=True)
    # the dust as the source: heat per lb of dust, and in degrees of the dust itself
    dust1 = F(837, GR_AV_LB)
    Q1 = F("871.101")
    chk("3 heat per lb of dust, Exp. 1: 871.101/(837/7000) = 7285.1 lb-degrees per lb", Q1 / dust1, F("7285.19"), F("0.005"))
    chk("3 in degrees of the metal itself (/0.1100) = 66228.9", Q1 / dust1 / F("0.1100"), F("66229.03"), F("0.2"))
    dust3 = F(4145, GR_AV_LB)
    chk("3 heat per lb of dust, Exp. 3: 4784.4/(4145/7000) = 8079.81", F("4784.4") / dust3, F("8079.81"), F("0.005"))
    chk("3 in degrees of the metal itself: 73452", F("4784.4") / dust3 / F("0.1100"), F("73452"), F("5"))
    chk("3 Exp. 3 against Exp. 1 in degrees of the dust: ratio 1.109", F("73452") / F("66229.03"), F("1.1091"), F("5e-4"))
    chk("3 rate of Exp. 3 against Exp. 1 (31.896 against 29.037): 1.0985", F("31.896") / F("29.0367"), F("1.0985"), F("5e-4"))
    # time: 2 h 30 min against 30 min
    chk("3 150 minutes against 30 minutes = 5", F(150, 30), 5)
    # the four alternatives not excluded: sizes where the print gives them
    chk("3 piston and collars: the heat of Exp. 3 per revolution = 4784.4/(32 x 150) = 0.9968 lb-degrees", F("4784.4") / (32 * 150), F("0.99675"), F("5e-5"))
    chk("3 the water mass: 18.77 lb x 150 degrees = 2815.5 lb-degrees (the heat in the water alone)", F("18.77") * 150, F("2815.5"))
    chk("3 share of the water in the heat count: 2815.5/4784.4 = 58.8 per cent", F("2815.5") / F("4784.4"), F("0.5885"), F("5e-4"))


# ------------------------------------------------------------------ section 4: 8.4 the paper of 1799
def sec4():
    chk("4 4107.86 + 703.37 = 4811.23", F("4107.86") + F("703.37"), F("4811.23"))
    gain = F("4811.23") / 35904
    prec("4 134/1000 grain against 4811.23/35904", "0.134", gain, "H")
    chk("4 gain = 0.134003 grain", gain, F("0.134003"), F("5e-7"))
    chk("4 the gain as a share of the water alone: 1/30655", F("4107.86") / gain, F("30655"), F("1"))
    chk("4 4811.23/0.134 = 35904.7 (the denominator that 134/1000 gives)", F("4811.23") / F("0.134"), F("35904.7"), F("0.05"))
    chk("4 700000/35904 = 19.50", F(700000, 35904), F("19.4964"), F("5e-5"))
    chk("4 1000000/35904 = 27.85", F(1000000, 35904), F("27.8520"), F("5e-5"))
    # the claimed limits in grains on three bases (the base is not named at the place of the claim)
    for lab, wgt, a700, a1m, r700, r1m in [("4811.23 (the first run, bottle and water)", F("4811.23"), "0.0068732", "0.0048112", "19.50", "27.85"),
                                           ("4012.46 (the water of the third experiment, p. 186)", F("4012.46"), "0.0057321", "0.0040125", "23.38", "33.40"),
                                           ("4214.28 (the water of the final experiment, p. 188)", F("4214.28"), "0.0060204", "0.0042143", "22.26", "31.80")]:
        chk(f"4 base {lab}: 1/700000 = {a700} grain", wgt / 700000, F(a700), F("5e-8"))
        chk(f"4 base {lab}: one millionth = {a1m} grain", wgt / 1000000, F(a1m), F("5e-8"))
        chk(f"4 base {lab}: gain/limit(1/700000) = {r700}", gain / (wgt / 700000), F(r700), F("0.005"))
        chk(f"4 base {lab}: gain/limit(1e-6) = {r1m}", gain / (wgt / 1000000), F(r1m), F("0.005"))
    chk("4 one millionth of 4214.28 grains = 0.004214, against the half-unit 0.005 of the printed weights: ratio 0.843",
        (F("4214.28") / 1000000) / F("0.005"), F("0.8429"), F("5e-4"))
    chk("4 1/700000 against one millionth: 1.4286", F(1000000, 700000), F("1.428571"), F("1e-6"))
    # heat and weight, in grain-degrees (the unit cancels: a grain of water through one degree of Fahrenheit)
    # [reconstruction by this book]: the latent heat 140 degrees (p. 192) is taken for every grain of water that freezes
    Qa = F("4214.28") * 140
    chk("4 heat of freezing the water of bottle A: 4214.28 x 140 = 589999.2 grain-degrees", Qa, F("589999.2"))
    chk("4 the gold step: 4214.28 x (1/20) x 2800 = the same", F("4214.28") / 20 * 2800, Qa)
    lim_m, lim_t = F(1, 1000000) / 140, F(1, 700000) / 140
    chk("4 limit on the weight of heat, one millionth: 7.143e-9 grain per grain-degree", lim_m, F("7.142857e-9"), F("5e-15"))
    chk("4 limit on the weight of heat, 1/700000: 1.0204e-8 grain per grain-degree", lim_t, F("1.020408e-8"), F("5e-14"))
    chk("4 the limit does not depend on the weight of water (it cancels)", (F("4214.28") / 1000000) / Qa, lim_m)
    chk("4 one millionth per lb-degree avoirdupois (x 7000) = 5.0e-5 grain", lim_m * GR_AV_LB, F(1, 20000))
    first = gain / (F("4107.86") * 140)
    chk("4 the first run's gain per grain-degree of the water 4107.86: 2.330e-7 grain", first, F("2.3301e-7"), F("5e-11"))
    chk("4 first run against the limit of one millionth: 32.6", first / lim_m, F("32.62"), F("0.01"))
    chk("4 first run against the limit 1/700000: 22.8", first / lim_t, F("22.83"), F("0.01"))
    # the arithmetic of the latent heat
    chk("4 (32 + 140) = 172", 32 + 140, 172)
    chk("4 212 - 172 = 40 (the reprint prints 172 and 40)", 212 - 172, 40)
    chk("4 212 - 162 = 50", 212 - 162, 50)
    chk("4 222 - 162 = 60: the printed 60 needs a boiling point of 222", 222 - 162, 60)
    chk("4 162 - 32 = 130 (arithmetic only)", 162 - 32, 130)
    chk("4 1000 : 50 = 20", F(1000, 50), 20)
    chk("4 140 x 20 = 2800", 140 * 20, 2800)
    chk("4 32 + 2800 = 2832", 32 + 2800, 2832)
    chk("4 33/1000 (mercury against water, latent heat)", F(33, 1000), F("0.033"))
    # the gold weight in ounces
    prec("4 9 3/4 oz against 4214 grains in ounces avoirdupois (9.632)", F("9.75"), F(4214) / GR_AV_OZ, "H", hu=F(1, 8))
    prec("4 9 3/4 oz against 4214 grains in ounces Troy (8.779)", F("9.75"), F(4214) / GR_TROY_OZ, "", hu=F(1, 8))
    chk("4 9 3/4 oz avoirdupois = 4265.6 grains", F("9.75") * GR_AV_OZ, F("4265.625"))
    prec("4 4214 against 4214.28", "4214", F("4214.28"), "H", hu=F(1, 2))
    # Fordyce 1785
    W = F(2150) + F(31, 32)
    chk("4 Fordyce: the filled globe 2150 31/32 = 2150.96875 grains", W, F("2150.96875"))
    chk("4 Fordyce: 1/1600 grain a division (printed)", F(1, 1600), F("0.000625"))
    after = F(3, 16) + F(4, 1600) - (F(1, 8) + F(5, 1600))
    chk("4 Fordyce: 3/16 + 4 div - (1/8 + 5 div) = 1/16 - 1 div", after, F(1, 16) - F(1, 1600))
    chk("4 Fordyce: 1/16 grain is 1/34415.5 of the globe", W * 16, F("34415.5"))
    chk("4 Fordyce 1/34416 against Rumford 1/35904: ratio of denominators 0.9585", (W * 16) / 35904, F("0.95856"), F("5e-5"))
    chk("4 Fordyce: 3/16 grain is 1/11471.8 of the globe", W / F(3, 16), F("11471.83"), F("0.01"))
    chk("4 Fordyce: 1/28000 of the globe = 0.0768 grain", W / 28000, F("0.076820"), F("5e-6"))
    chk("4 Fordyce: 1/28000 of the globe against the gain 1/16 grain: ratio 1.229", (W / 28000) / F(1, 16), F("1.2291"), F("5e-4"))
    chk("4 Fordyce: one second in 28000 = 3.086 seconds a day", F(86400, 28000), F("3.0857"), F("5e-5"))
    chk("4 Fordyce: his division 1/1600 grain on a load of 4 to 5 ounces: 1 part in 2.8e6 to 3.5e6 (avoirdupois ounces)",
        F(4) * GR_AV_OZ * 1600, F("2800000"))
    chk("4 28 Apr 1785 to 2 May 1799 (days)", days(date(1785, 4, 28), date(1799, 5, 2)), 5117)
    truth("4 28 Apr 1785 to 2 May 1799 = 14 y 0 m 4 d", ymd(date(1785, 4, 28), date(1799, 5, 2)) == (14, 0, 4))
    chk("4 winter 1787 to 1799: 12 years (years only)", 1799 - 1787, 12)


# ------------------------------------------------------------------ section 5: 8.5 Davy
def sec5():
    chk("5 a block 6 x 2 x 2/3 = 8 cubic inches", F(6) * 2 * F(2, 3), 8)
    chk("5 two blocks = 16 cubic inches", 2 * 8, 16)
    chk("5 35 - 29 = 6 degrees of a scale that is not named", 35 - 29, 6)
    chk("5 if Fahrenheit: 32 - 29 = 3 degrees below", 32 - 29, 3)
    chk("5 if Fahrenheit: 35 - 32 = 3 degrees above", 35 - 32, 3)
    chk("5 Exp. III: 33 - 32 = 1 degree", 33 - 32, 1)
    # the heat that Exp. II needs, as a reconstruction (ice density 0.917 of water: modern [assumption])
    m_ice = 16 * F("0.917") * LB_WATER_FT3 / 1728
    chk("5 mass of the two blocks = 0.5298 lb ([assumption]: density 0.917, water 62.4 lb in the cubic foot)", m_ice, F("0.5298"), F("5e-5"))
    Qm = 140 * m_ice
    chk("5 heat to melt it, 140 lb-degrees per lb (Rumford 1799 p. 192): 74.17 lb-degrees (if all of the ice melted)", Qm, F("74.17"), F("0.01"))
    chk("5 in foot-pounds at Joule's 772 (chapter 15): 57,260", Qm * JOULE_772, F("57260"), F("5"))
    chk("5 in minutes of one horse (33000 foot-pounds a minute): 1.735", Qm * JOULE_772 / HP_FTLB, F("1.735"), F("0.001"))
    chk("5 sensitivity: with the modern 778 instead of 772: 57,700", Qm * MODERN_J, F("57700"), F("10"))
    # Exp. III
    Q3 = F(1, 2) * F("0.11") * 1
    chk("5 Exp. III: half a pound of metal x 1 degree x c = 0.055 lb-degrees (c = 0.11 of 1798, used for scale only)", Q3, F("0.055"))
    chk("5 in foot-pounds at 772: 42.5", Q3 * JOULE_772, F("42.46"), F("0.01"))
    chk("5 18 grains of wax in pounds avoirdupois = 0.002571 lb", F(18, GR_AV_LB), F("0.0025714"), F("5e-8"))
    # dates and months
    m = 8 + 12 * 1799 - 20
    chk("5 Aug 1799 minus 20 months = Dec 1797", (m - 1) // 12 * 100 + (m - 1) % 12 + 1, 179712)
    chk("5 Dec 1797 plus 4 months = April 1798", (12 + 4 - 1) % 12 + 1, 4)
    chk("5 25 Jan 1798 to 1 April 1798 = 66 days", days(date(1798, 1, 25), date(1798, 4, 1)), 66)
    chk("5 25 Jan 1798 to 30 April 1798 = 95 days", days(date(1798, 1, 25), date(1798, 4, 30)), 95)
    chk("5 25 Jan 1798 to 2 Oct 1798 = 250 days", days(date(1798, 1, 25), date(1798, 10, 2)), 250)
    truth("5 Davy is under 20 on 1 Oct 1798 (Beddoes: 'under twenty')", ymd(date(1778, 12, 17), date(1798, 10, 1))[0] < 20)
    # the two statements of John Davy: 20 months before Aug 1799 is Dec 1797; 'early 1799' minus 20 months
    for mon, want in [(1, 5), (3, 7)]:
        mm = mon + 12 * 1799 - 20
        chk(f"5 month {mon} of 1799 minus 20 months = month {want} of 1797", (mm - 1) % 12 + 1, want)
    chk("5 Dec 1797 plus 20 months = Aug 1799", (12 + 20 - 1) % 12 + 1, 8)
    chk("5 1799 to 1836 = 37 years", 1836 - 1799, 37)
    chk("5 1799 to 1839 = 40 years", 1839 - 1799, 40)
    chk("5 Researches 25 June 1800 to Aug 1799 note-book: 10 months (months only)", (1800 * 12 + 6) - (1799 * 12 + 8), 10)


# ------------------------------------------------------------------ section 6: 8.6 the Royal Institution
def sec6():
    chk("6 31 Jan 1801 to 16 Feb 1801 = 16 days", days(date(1801, 1, 31), date(1801, 2, 16)), 16)
    chk("6 5 Jan 1801 to 16 Feb 1801 = 42 days", days(date(1801, 1, 5), date(1801, 2, 16)), 42)
    chk("6 16 Feb 1801 to 11 Mar 1801 = 23 days", days(date(1801, 2, 16), date(1801, 3, 11)), 23)
    chk("6 11 Mar 1801 to 25 Apr 1801 = 45 days", days(date(1801, 3, 11), date(1801, 4, 25)), 45)
    chk("6 45 days = 6.43 weeks", F(45, 7), F("6.4286"), F("5e-5"))
    chk("6 16 Feb 1801 to 9 May 1802 = 447 days", days(date(1801, 2, 16), date(1802, 5, 9)), 447)
    chk("6 7 Mar 1799 to 23 Mar 1799 = 16 days", days(date(1799, 3, 7), date(1799, 3, 23)), 16)
    chk("6 23 Mar 1799 to 9 May 1802 = 1142 days", days(date(1799, 3, 23), date(1802, 5, 9)), 1142)
    chk("6 23 Dec 1799 to 15 June 1801 = 539 days (Garnett)", days(date(1799, 12, 23), date(1801, 6, 15)), 539)
    chk("6 14 Sept 1799 to 3 Feb 1800 = 142 days (Rumford absent)", days(date(1799, 9, 14), date(1800, 2, 3)), 142)
    chk("6 26 Apr 1802 to 3 May 1802 = 7 days", days(date(1802, 4, 26), date(1802, 5, 3)), 7)
    chk("6 3 May 1802 to 9 May 1802 = 6 days", days(date(1802, 5, 3), date(1802, 5, 9)), 6)
    truth("6 Davy on 16 Feb 1801 = 22 y 1 m 30 d", ymd(date(1778, 12, 17), date(1801, 2, 16)) == (22, 1, 30))
    truth("6 Davy on 25 Apr 1801 = 22 y 4 m 8 d", ymd(date(1778, 12, 17), date(1801, 4, 25)) == (22, 4, 8))
    truth("6 Rumford on 16 Feb 1801 = 47 y 10 m 21 d", ymd(date(1753, 3, 26), date(1801, 2, 16)) == (47, 10, 21))
    # money: 100 pounds against 100 guineas, and the prospects
    chk("6 100 guineas = 105 pounds", 100 * F(21, 20), 105)
    chk("6 105 against 100: 5 per cent", F(105 - 100, 100), F("0.05"))
    chk("6 the prospect 300 pounds against 100: 3 times", F(300, 100), 3)
    chk("6 Davy's 'at least 500l.' against 100l.: 5 times", F(500, 100), 5)
    chk("6 500 minus 300 = 200 pounds (Davy's figure against Rumford's letter)", 500 - 300, 200)
    inc = {1799: 6379, 1800: 11047, 1801: 3474, 1802: 2999}
    chk("6 income of the four years: 23,899 pounds", sum(inc.values()), 23899)
    chk("6 1800 against 1799: +4668 (73.2 per cent)", inc[1800] - inc[1799], 4668)
    chk("6 1800 against 1799 in per cent", F(inc[1800] - inc[1799], inc[1799]), F("0.7318"), F("5e-5"))
    chk("6 1801 against 1800: -7573", inc[1801] - inc[1800], -7573)
    chk("6 1801 against 1800 in per cent: -68.55", F(inc[1801] - inc[1800], inc[1800]), F("-0.6855"), F("5e-5"))
    chk("6 1802 against 1801: -475 (-13.67 per cent)", inc[1802] - inc[1801], -475)


# ------------------------------------------------------------------ section 7: 8.7 the paper of 1804
def sec7():
    chk("7 register: No. 1 94 degrees at 11 h 30, 84 at 12 h 25: 55 minutes", (12 * 60 + 25) - (11 * 60 + 30), 55)
    chk("7 register: No. 2 94 degrees at 11 h 2 1/2, 84 at 11 h 39: 36 1/2 minutes", F(11 * 60 + 39) - (F(11 * 60) + F(5, 2)), F(73, 2))
    chk("7 55/36.5 = 1.5068", F(55) / F("36.5"), F("1.50685"), F("5e-5"))
    t1l, t1h = corners(lambda a, b: b - a, [F(11 * 60 + 30), F(12 * 60 + 25)], [F(1, 2), F(1, 2)])
    chk("7 the 55 minutes: lowest corner 54", t1l, 54)
    chk("7 the 55 minutes: highest corner 56", t1h, 56)
    t2l, t2h = corners(lambda a, b: b - a, [F(11 * 60) + F(5, 2), F(11 * 60 + 39)], [F(1, 4), F(1, 2)])
    chk("7 the 36 1/2 minutes: lowest corner 35.75", t2l, F("35.75"))
    chk("7 the 36 1/2 minutes: highest corner 37.25", t2h, F("37.25"))
    rl, rh = t1l / t2h, t1h / t2l
    chk("7 data range of the ratio 55/36.5: lowest 1.4497", rl, F("1.44966"), F("5e-5"))
    chk("7 data range of the ratio 55/36.5: highest 1.5664", rh, F("1.56643"), F("5e-5"))
    chk("7 the experiment lasted 26 hours (printed): 10 h 10 to 12 h 26 next day = 26 h 16 min", ((24 + 12) * 60 + 26) - (10 * 60 + 10), 26 * 60 + 16)
    # the logarithm example of p. 88
    l1, l2 = math.log10(94.75), math.log10(90.25)
    prec("7 log 94 3/4 = 1.9765792", "1.9765792", F(l1), "H")
    prec("7 log 90 1/4 = 1.9554472", "1.9554472", F(l2), "H")
    prec("7 difference 0.0211320", "0.0211320", F(l1 - l2), "H")
    chk("7 m = 900/0.0211320 = 42589.4", F(900) / F("0.0211320"), F("42589.4"), F("0.05"))
    prec("7 m = 42590 (printed) against 900/0.0211320", "42590", F(900) / F("0.0211320"), "U", hu=F(1, 2))
    chk("7 data bound of m from the half-unit of 0.0211320: 0.1008", F(900) / F("0.0211320") ** 2 * F("5e-8"), F("0.1008"), F("5e-4"))
    prec("7 log 94 = 1.9731279", "1.9731279", F(math.log10(94)), "H")
    prec("7 log 94.75 - log 94 = 0.0034513", "0.0034513", F(math.log10(94.75) - math.log10(94)), "U")
    prec("7 147 seconds = 42590 x 0.0034513", "147", F(42590) * F("0.0034513"), "H")
    chk("7 147 seconds = 2 minutes 27 seconds", 2 * 60 + 27, 147)
    chk("7 8 min 55 s after 11 h 30 is 11 h 38 min 55 s: 5 seconds before 11 h 39", (11 * 3600 + 39 * 60) - (11 * 3600 + 30 * 60 + 8 * 60 + 55), 5)
    # the budget of pp. 98 to 101 (parts of 10000)
    v99 = F(5885) * F("55.5") / F("45.5")
    prec("7 p. 99: 7015 against 5885 x 55 1/2 / 45 1/2 = 7178.4", "7015", v99, "",
         data=F(5885) * F("0.5") / 5885 * 0 + corners(lambda a, b, c: F(a) * b / c, [F(5885), F("55.5"), F("45.5")], [F(1, 2), F(1, 4), F(1, 4)])[1] - v99)
    chk("7 p. 99: 5885 x 55.5/45.5 = 7178.4", v99, F("7178.4"), F("0.05"))
    lo99, hi99 = corners(lambda a, b, c: F(a) * b / c, [F(5885), F("55.5"), F("45.5")], [F(1, 2), F(1, 4), F(1, 4)])
    chk("7 p. 99 data half-width = 72.4 parts (the times in halves of a minute)", (hi99 - lo99) / 2, F("72.4"), F("0.1"))
    chk("7 p. 99: the printed 7015 is 163.4 below the computed value (2.3 per cent)", v99 - 7015, F("163.4"), F("0.05"))
    chk("7 p. 99: 10000 - 7015 = 2985", 10000 - 7015, 2985)
    prec("7 p. 100: 1942 against 2985 x 36 1/8 / 55 1/2 = 1942.9", "1942", F(2985) * F("36.125") / F("55.5"), "U", hu=F(1, 2))
    prec("7 p. 100: 63 3/4 against 8058 x 55 1/2 / 7015", F("63.75"), F(8058) * F("55.5") / 7015, "H", hu=F(1, 8))
    prec("7 p. 100: 66 1/4 against 8373 x 55 1/2 / 7015", F("66.25"), F(8373) * F("55.5") / 7015, "H", hu=F(1, 8))
    prec("7 p. 100: 5654 against 36 1/8 / 63 3/4 x 10000 = 5666.7", "5654", F("36.125") / F("63.75") * 10000, "")
    prec("7 p. 100: 4566 against 30 1/4 / 66 1/4 x 10000", "4566", F("30.25") / F("66.25") * 10000, "H", hu=F(1, 2))
    chk("7 p. 100: 10000 - 1942 = 8058", 10000 - 1942, 8058)
    chk("7 p. 100: 10000 - 1627 = 8373", 10000 - 1627, 8373)
    # the surfaces of p. 97 (OCR figures) and of p. 140
    s_side = F("4.03") * F("3.14159") * F("3.96")
    prec("7 p. 97: sides 50.136 against 4.03 x 3.14159 x 3.96", "50.136", s_side, "H")
    prec("7 p. 97: neck 10.051 against 0.8 x 3.14159 x 4", "10.051", F("0.8") * F("3.14159") * 4, "")
    chk("7 p. 97: the four surfaces 50.136 + 12.755 + 12.253 + 10.051 = 85.195 (printed)", F("50.136") + F("12.755") + F("12.253") + F("10.051"), F("85.195"))
    prec("7 p. 140: 12.4263 against 4 x 3.14159", "12.4263", 4 * F("3.14159"), "")
    chk("7 p. 140: 4 x 3.14159 = 12.56636", 4 * F("3.14159"), F("12.56636"))
    prec("7 p. 140: 74.5581/12.4263 = 6", "6", F("74.5581") / F("12.4263"), "H", hu=F(1, 2))
    chk("7 p. 140: 74.5581/12.4263 = 6.00000", F("74.5581") / F("12.4263"), 6, F("5e-5"))
    chk("7 p. 140: the closed cylinder 4 in by 4 in has 24 pi = 75.398 square inches", F(24 * math.pi), F("75.398"), F("5e-4"))
    chk("7 p. 140: 75.398 against 74.5581: 0.84 square inch (1.1 per cent)", F("75.398") - F("74.5581"), F("0.8399"), F("5e-4"))
    chk("7 p. 140: 23.5 minutes / 3 = 7 min 50 s", F("23.5") / 3, F(7) + F(50, 60))
    chk("7 p. 141: 6 x 7 min 50 s = 47 minutes", 6 * (F(7) + F(50, 60)), 47)
    prec("7 p. 141: 8404 against 39 1/2 / 47 x 10000 = 8404.26", "8404", F("39.5") / 47 * 10000, "H")
    prec("7 p. 141: 1396 against 10000 - 8404 = 1596", "1396", 10000 - 8404, "")
    diff("7 DIFF 10000 - 8404 minus 1396 = 200", "1396", 10000 - 8404, 200, 0)
    prec("7 p. 141: 1175 against 1396 x 33 1/4 / 39 1/2 = 1175.1", "1175", F(1396) * F("33.25") / F("39.5"), "H")
    chk("7 with 1596: 1596 x 33.25/39.5 = 1343.5", F(1596) * F("33.25") / F("39.5"), F("1343.5"), F("0.05"))
    chk("7 p. 142: 10000 - 1175 = 8825", 10000 - 1175, 8825)
    ratio142 = F(8825, 8404) * F("39.5") / F("33.25")
    chk("7 p. 142: compound ratio 1.2475 against '5 to 4' = 1.25", ratio142, F("1.2475"), F("5e-5"))
    chk("7 p. 142: 10000/8025 = 1.2461", F(10000, 8025), F("1.2461"), F("5e-5"))
    chk("7 p. 139: 33 min 15 s = 1995 s", 33 * 60 + 15, 1995)
    chk("7 p. 139: 39 min 30 s = 2370 s", 39 * 60 + 30, 2370)
    prec("7 p. 139: 0.84177 against 1995/2370", "0.84177", F(1995, 2370), "H")
    # the air share p. 145 to 146
    chk("7 p. 145: 10000 - 1081 = 8919 (the first printing prints 9199)", 10000 - 1081, 8919)
    chk("7 p. 145: 10000 - 1046 = 8954 (printed 9954)", 10000 - 1046, 8954)
    diff("7 DIFF 9954 printed minus 10000 - 1046 = 1000", 10000 - 1046, 9954, 1000, 0)
    diff("7 DIFF 9919 (next line) minus 10000 - 1081 = 1000", 10000 - 1081, 9919, 1000, 0)
    chk("7 arithmetic only: 10000 - 81 = 9919", 10000 - 81, 9919)
    chk("7 arithmetic only: 10000 - 46 = 9954", 10000 - 46, 9954)
    v9597 = F(9919) * F("37.25") / F("38.5")
    prec("7 p. 145: 9597 against 9919 x 37.25/38.5", "9597", v9597, "H")
    chk("7 9919 x 37.25/38.5 = 9597.0", v9597, F("9597.0"), F("0.05"))
    chk("7 p. 146: 9954 - 9597 = 357", 9954 - 9597, 357)
    r27 = F(9597) / 357
    prec("7 p. 146: '1 to 27' against 9597/357 = 26.88", "27", r27, "H", hu=F(1, 2))
    # data bound on 357 from the quarter-minute times 37.25 and 38.5 (half-unit 1/8 minute) and the whole parts
    d9597 = corners(lambda a, b: F(9919) * a / b, [F("37.25"), F("38.5")], [F(1, 8), F(1, 8)])
    half9597 = (d9597[1] - d9597[0]) / 2
    chk("7 half-width of 9597 from the two times = 63.4 parts", half9597, F("63.4"), F("0.1"))
    lo, hi = (9597 - half9597) / (357 + half9597 + F(1, 2)), (9597 + half9597) / (357 - half9597 - F(1, 2))
    chk("7 data range of '1 to 27': lowest 22.6", lo, F("22.6"), F("0.1"))
    chk("7 data range of '1 to 27': highest 33.0", hi, F("33.0"), F("0.1"))
    chk("7 the difference 357 has a data half-width of 63.9 parts: 17.9 per cent of 357", (half9597 + F(1, 2)) / 357, F("0.1789"), F("5e-4"))
    chk("7 p. 162: 18 squared over 9 squared = 4", F(18 ** 2, 9 ** 2), 4)
    # dates of 1804
    chk("7 22 Jan 1804 to 2 Feb 1804 = 11 days (Rumford to Sarah, then the reading)", days(date(1804, 1, 22), date(1804, 2, 2)), 11)
    chk("7 2 Feb 1804 to 7 Feb 1804 = 5 days", days(date(1804, 2, 2), date(1804, 2, 7)), 5)
    chk("7 15 Dec 1803 to 2 Feb 1804 = 49 days", days(date(1803, 12, 15), date(1804, 2, 2)), 49)
    chk("7 23 Dec 1803 to 2 Feb 1804 = 41 days", days(date(1803, 12, 23), date(1804, 2, 2)), 41)
    chk("7 11 Mar 1803 to 2 Feb 1804 = 328 days", days(date(1803, 3, 11), date(1804, 2, 2)), 328)
    chk("7 20 March to 20 May 1804 = 61 days", days(date(1804, 3, 20), date(1804, 5, 20)), 61)
    chk("7 2 Feb to 3 Feb 1804 = 1 day", days(date(1804, 2, 2), date(1804, 2, 3)), 1)
    chk("7 2 June to 6 June 1804 = 4 days (the print puts 6 June before 2 June)", days(date(1804, 6, 2), date(1804, 6, 6)), 4)
    chk("7 2 Feb 1804 to 28 June 1804 (the Moniteur by computation) = 147 days", days(date(1804, 2, 2), date(1804, 6, 28)), 147)
    chk("7 20 March 1804 to the reading of 2 Feb 1804: Leslie's dedication is 47 days after the reading", days(date(1804, 2, 2), date(1804, 3, 20)), 47)
    chk("7 the 'Reflections' of 26 June 1804 (the contents) to 6 June: 20 days", days(date(1804, 6, 6), date(1804, 6, 26)), 20)
    chk("7 the Edinburgh Review of July 1804 against the reading: 5 months (months only)", 7 - 2, 5)
    # the sphere: 1 to 4 (18 and 9 inches)
    chk("7 the 1804 paper has 106 pages (pp. 77 to 182)", 182 - 77 + 1, 106)
    chk("7 the 1798 paper has 23 pages (pp. 80 to 102)", 102 - 80 + 1, 23)
    chk("7 the 1799 paper has 16 pages (pp. 179 to 194)", 194 - 179 + 1, 16)


# ------------------------------------------------------------------ section 8: 8.8 the marriage
def sec8():
    chk("8 24 Oct 1805 to 30 June 1809 = 1345 days", days(date(1805, 10, 24), date(1809, 6, 30)), 1345)
    chk("8 the same in years = 3.68", F(1345) / F("365.25"), F("3.6824"), F("5e-5"))
    chk("8 24 Oct 1805 to 15 Jan 1806 = 83 days (the letter of 15 Jan. 1806)", days(date(1805, 10, 24), date(1806, 1, 15)), 83)
    chk("8 24 Oct 1805 to 20 Dec 1805 = 57 days", days(date(1805, 10, 24), date(1805, 12, 20)), 57)
    chk("8 24 Oct 1805 to 12 Apr 1808 = 901 days", days(date(1805, 10, 24), date(1808, 4, 12)), 901)
    chk("8 24 Apr 1809 to 24 Oct 1809 = 183 days", days(date(1809, 4, 24), date(1809, 10, 24)), 183)
    chk("8 24 Apr 1809 to 30 June 1809 = 67 days", days(date(1809, 4, 24), date(1809, 6, 30)), 67)
    chk("8 30 June 1809 to 24 Oct 1809 = 116 days (3.8 months)", days(date(1809, 6, 30), date(1809, 10, 24)), 116)
    chk("8 the four anniversaries: 24 Oct 1805 to 24 Oct 1809 = 4 years (1461 days)", days(date(1805, 10, 24), date(1809, 10, 24)), 1461)
    chk("8 24 Oct 1805 to 21 Aug 1814 = 3223 days", days(date(1805, 10, 24), date(1814, 8, 21)), 3223)
    truth("8 24 Oct 1805 to 21 Aug 1814 = 8 y 9 m 28 d", ymd(date(1805, 10, 24), date(1814, 8, 21)) == (8, 9, 28))
    chk("8 21 Aug 1814 to 10 Feb 1836 in years = 21.47", F(days(date(1814, 8, 21), date(1836, 2, 10))) / F("365.25"), F("21.47"), F("0.005"))
    chk("8 30 June 1809 to 10 Feb 1836 in years = 26.61", F(days(date(1809, 6, 30), date(1836, 2, 10))) / F("365.25"), F("26.61"), F("0.005"))
    truth("8 30 June 1809 to 10 Feb 1836 = 26 y 7 m 11 d", ymd(date(1809, 6, 30), date(1836, 2, 10)) == (26, 7, 11))
    truth("8 16 Dec 1771 to 8 May 1794 = 22 y 4 m 22 d (the first marriage)", ymd(date(1771, 12, 16), date(1794, 5, 8)) == (22, 4, 22))
    truth("8 8 May 1794 to 24 Oct 1805 = 11 y 5 m 16 d (the widowhood)", ymd(date(1794, 5, 8), date(1805, 10, 24)) == (11, 5, 16))
    chk("8 an XII ran 24 Sept 1803 to 22 Sept 1804 (365 days)", days(RSTART[12], RSTART[13]), 365)
    chk("8 22 Oct against 24 Oct 1805: 2 days", days(date(1805, 10, 22), date(1805, 10, 24)), 2)
    chk("8 the contract of 7 Feb 1804 to the marriage: 625 days", days(date(1804, 2, 7), date(1805, 10, 24)), 625)
    chk("8 Rumford's letter to Sarah 22 Jan 1804 to the contract 7 Feb 1804: 16 days", days(date(1804, 1, 22), date(1804, 2, 7)), 16)
    chk("8 Rumford is 1761 days (4.82 years) older than Marie-Anne", days(date(1753, 3, 26), date(1758, 1, 20)), 1761)


# ------------------------------------------------------------------ section 9: 8.9 the later readers
def sec9():
    W = sp.Rational(33000) * 150
    truth("9 33000 x 150 = 4,950,000 (sympy)", W == 4950000)
    v = sp.Rational(4950000) / (sp.Rational(2658, 100) * 180)
    truth("9 4,950,000 / (26.58 x 180) = 1375000/1329 (sympy)", v == sp.Rational(1375000, 1329))
    jv = F(1375000, 1329)
    chk("9 Joule's quotient = 1034.6125", jv, F("1034.6125"), F("5e-5"))
    prec("9 Joule prints 1034 against 1034.6125", "1034", jv, "U", hu=F(1, 2))
    chk("9 with 27.00: 1018.52", F(4950000) / (F("27.00") * 180), F("1018.5185"), F("5e-5"))
    chk("9 with 27.005 (15.625 + 10.37 + 1.01): 1018.33", F(4950000) / (F("27.005") * 180), F("1018.3299"), F("5e-5"))
    chk("9 with two horses at 33000 each: 2069.22", 2 * jv, F("2069.2250"), F("5e-5"))
    chk("9 1034.6125/772 = 1.3402", jv / JOULE_772, F("1.3402"), F("5e-5"))
    chk("9 1034.6125 - 772 = 262.6 (34 per cent of 772)", jv - JOULE_772, F("262.6125"), F("5e-5"))
    chk("9 Joule against the modern 778: 1034.6125/778 = 1.330", jv / MODERN_J, F("1.3298"), F("5e-5"))
    chk("9 33000 x 150 = 4950000 (the numerator of 1034)", 33000 * 150, 4950000)
    chk("9 26.58 x 180 = 4784.4 (the denominator of 1034)", F("26.58") * 180, F("4784.4"))
    chk("9 Davy's Elements 1812 against the essay of 1799: 13 years", 1812 - 1799, 13)
    chk("9 Syllabus 1802 to Elements 1812: 10 years", 1812 - 1802, 10)
    chk("9 the Memoirs 1836 to Davy's death 1829: 7 years", 1836 - 1829, 7)
    chk("9 Rumford's death 1814 to the Complete Works 1870: 56 years", 1870 - 1814, 56)
    chk("9 the first printing of 1798 to Joule 1850: 52 years", 1850 - 1798, 52)
    chk("9 Phil. Trans. 140: pp. 61 to 82 (22 pages)", 82 - 61 + 1, 22)
    chk("9 Researches 25 June 1800 to Syllabus 1802: 2 years (years only)", 1802 - 1800, 2)


def main():
    for f in (sec0, sec1, sec2, sec3, sec4, sec5, sec6, sec7, sec8, sec9):
        f()
    if VERBOSE:
        for lab, printed, comp, d, flags in NOTES:
            print(f"{lab:90s} printed {printed:>10s} computed {comp:>14.6f} diff {d:+.6f} flags {flags or '-'}")
    print(N_CHECKS, "checks")
    if FAILS:
        print("FAILED:", len(FAILS))
        sys.exit(1)
    print("PASS")


main()
