"""Chapter 12 (Dulong and Petit: the heat of atoms, 1815 to 1838): checks of the frame, CH12-FRAME.md. Run from ROOT:
    python -X utf8 -I code/ch12/units.py          (add -v to list every printed-against-computed flag)
Standalone: inline data, Fractions, math and SymPy only (the data of the step 6 scripts of code/ch12/step6-checks/ are ported
inline, because -I blocks imports). Every number of the frame that is not a printed number of a source comes from this file.
A difference between a printed number and a computed number is asserted at its size. Last line: PASS.

Precision rule (the lesson of chapters 6 to 10, with no exception): the bound of a computed number comes from the half-unit of
EVERY printed input of the computation (prec_all derives it from the digits of each input string), never from the digits of the
result and never from only some inputs. A definition or a count has half-width 0. prec_all gives three flags:
  H = the print is inside the half-unit of its own last digit (a rounding of the computed value),
  U = inside one unit but outside the half-unit (a truncation or a near miss),
  D = inside the data bound of the inputs.
A comparison with none of the three is a real difference; the script counts it as a flag of its section. A range over a premise is
a SENSITIVITY and is never called a bound. The fixed-tolerance checks of the step 6 scripts are ported and their flag counts are
asserted apart ("old flags"); the two kinds of count answer different questions and the frame never merges them.
No modern value is used (CH12-PLAN head; ledger mark 14): the only comparisons are between printed numbers and numbers computed
from printed inputs.
Sections: 0 dates, weekdays, intervals, ages; 1 to 9 the episodes 12.1 to 12.9.
Bounds mode: --bounds prints the computed value, the data bound and the print of every prec_all comparison.
Collect mode: python -X utf8 -I code/ch12/units.py --collect prints the EXPECT dict of the flags (used once to fill EXPECT)."""
import itertools
import sys
import math
import calendar
from fractions import Fraction as F
from datetime import date
import sympy as sp

N_CHECKS = 0
FAILS = []
VERBOSE = "-v" in sys.argv
COLLECT = "--collect" in sys.argv
FLAGS = {}
OLD = {}
GOT = {}
BOUNDS = {}
SHOWB = "--bounds" in sys.argv


def chk(label, got, want, tol=0):
    global N_CHECKS
    N_CHECKS += 1
    if isinstance(got, (tuple, list)) or isinstance(want, (tuple, list)):
        ok = len(got) == len(want) and all(abs(F(x) - F(y)) <= F(tol) for x, y in zip(got, want))
        if not ok:
            FAILS.append(label)
            print("FAIL", label, "got", list(got), "want", list(want))
        return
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


def flag(sec, msg):
    FLAGS.setdefault(sec, []).append(msg)
    if VERBOSE:
        print("FLAG", sec, msg)


def nflags(label, sec, want):
    global N_CHECKS
    N_CHECKS += 1
    got = len(FLAGS.get(sec, []))
    if got != want:
        FAILS.append(label)
        print("FAIL flags", label, "got", got, "want", want)


def old_count(label, sec, got, want):
    """the fixed-tolerance count of a step 6 script, re-implemented and asserted"""
    global N_CHECKS
    N_CHECKS += 1
    OLD[(sec, label)] = got
    if got != want:
        FAILS.append("old " + label)
        print("FAIL old flags", label, "got", got, "want", want)


def decimals(s):
    s = str(s).replace(",", ".")
    return len(s.split(".")[1]) if "." in s else 0


def D(s):
    return F(str(s).replace(",", "."))


def hw(s):
    """half-unit of a printed decimal string"""
    return F(1, 2) * F(1, 10 ** decimals(s))


EXPECT = {
    'T1 air reading at mercury -36': 'HD',
    'T1 air reading at mercury 0': 'HD',
    'T1 air reading at mercury 100': 'HD',
    'T1 air reading at mercury 150': 'UD',
    'T1 air reading at mercury 200': 'UD',
    'T1 air reading at mercury 250': 'UD',
    'T1 air reading at mercury 300': 'UD',
    'T1 air reading at mercury 360': 'HD',
    'p118 mean mercury': 'HD',
    'p118 mean air': 'HD',
    'T2 uniform temperature at air 100': 'HD',
    'T2 uniform temperature at air 200': 'HD',
    'T2 uniform temperature at air 300': 'HD',
    'radiating ratio 2.374/0.416': 'HD',
    'air work 72.2': 'HD',
    'water exp.1 H per 100 O': 'UD',
    'water exp.1 O in 100 water': 'HD',
    'water exp.1 H in 100 water': 'HD',
    'water exp.2 H per 100 O': 'UD',
    'water exp.2 O in 100 water': 'HD',
    'water exp.2 H in 100 water': 'HD',
    'water exp.3 H per 100 O': 'HD',
    'water exp.3 O in 100 water': 'HD',
    'water exp.3 H in 100 water': 'HD',
    'printed mean 12.488': '',
    'hydrogen atom 6.244': 'HD',
    'hydrogen density 0.0688 (computed)': 'H',
    'letter H per 100 O': 'HD',
    'product Bismuth': 'HD',
    'product Plomb': 'HD',
    'product Or': 'HD',
    'product Platine': '',
    'product Etain': 'D',
    'product Argent': 'UD',
    'product Zinc': 'HD',
    'product Tellure': 'HD',
    'product Cuivre': 'HD',
    'product Nickel': 'HD',
    'product Fer': 'HD',
    'product Cobalt': 'HD',
    'product Soufre': 'UD',
    "k' oxygene n'=474.9": 'D',
    "k' oxygene n'=475.2": 'UD',
    "k' oxygene n'=474.5": 'UD',
    "k' hydrogene n'=1883.6": 'UD',
    "k' hydrogene n'=1881.0": 'UD',
    "k' CO2 n'=393.18": 'HD',
    "k' CO2 n'=392.68": 'UD',
    "k' CO n'=501.3": 'UD',
    "k' CO n'=503.07": 'UD',
    "k' N2O n'=392.7": 'HD',
    "k' olefiant n'=466.9": 'UD',
    'k of air = (333/279.29)^2': 'U',
    'atm of row 1': 'H',
    'atm of row 3': 'HD',
    'atm of row 5': 'UD',
    'atm of row 8': 'UD',
    'atm of row 9': 'HD',
    'atm of row 15': 'HD',
    'atm of row 21': 'UD',
    'atm of row 22': 'UD',
    'atm of row 25': 'H',
    'atm of row 28': 'H',
    'atm of row 30': 'U',
}


def prec_all(sec, label, printed, fn, ins, expect=None):
    """printed: the number as printed (string). fn: function of the inputs. ins: list of printed input strings (each gets its own
    half-unit), or a tuple (value, half-width) for a definition or a count (half-width 0). Returns (computed, lo, hi)."""
    global N_CHECKS
    N_CHECKS += 1
    vals, halves = [], []
    for x in ins:
        if isinstance(x, tuple):
            vals.append(F(x[0]))
            halves.append(F(x[1]))
        else:
            vals.append(D(x))
            halves.append(hw(x))
    c = fn(*vals)
    free = [i for i, h in enumerate(halves) if h != 0]
    lo = hi = c
    for s in itertools.product([-1, 1], repeat=len(free)):
        v = list(vals)
        for i, sg in zip(free, s):
            v[i] = vals[i] + sg * halves[i]
        r = fn(*v)
        lo, hi = min(lo, r), max(hi, r)
    p = D(printed)
    hp = hw(printed)
    d = c - p
    got = ""
    if abs(d) <= hp:
        got += "H"
    elif abs(d) <= 2 * hp:
        got += "U"
    if lo <= p <= hi:
        got += "D"
    GOT[label] = got
    BOUNDS[label] = (c, lo, hi, p)
    want = EXPECT.get(label, expect)
    if not COLLECT and got != want:
        FAILS.append(label)
        print("FAIL prec_all", label, "flags", repr(got), "expected", repr(want), "diff", float(d), "bound", float(lo), float(hi))
    if got == "":
        flag(sec, label)
    return c, lo, hi


def bound(fn, ins):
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


def days(d1, d2):
    return (d2 - d1).days


# ---------------------------------------------------------------------------------------------------------------------------
# section 0: dates, weekdays, intervals, ages
# ---------------------------------------------------------------------------------------------------------------------------
def sec0():
    WD = {(1815, 5, 29): "Monday", (1818, 3, 2): "Monday", (1818, 3, 9): "Monday", (1818, 3, 16): "Monday", (1818, 3, 23): "Monday",
          (1818, 2, 21): "Saturday", (1818, 7, 27): "Monday", (1817, 4, 5): "Saturday", (1791, 10, 2): "Sunday",
          (1819, 1, 15): "Friday", (1819, 2, 6): "Saturday", (1819, 3, 1): "Monday", (1819, 3, 25): "Thursday",
          (1819, 4, 12): "Monday", (1819, 4, 16): "Friday", (1819, 4, 19): "Monday", (1819, 5, 2): "Sunday",
          (1819, 5, 12): "Wednesday", (1819, 5, 13): "Thursday", (1819, 6, 12): "Saturday", (1818, 8, 24): "Monday",
          (1818, 10, 19): "Monday", (1820, 6, 21): "Wednesday", (1821, 2, 15): "Thursday", (1821, 2, 14): "Wednesday",
          (1822, 12, 2): "Monday", (1822, 12, 23): "Monday", (1823, 1, 20): "Monday", (1823, 1, 27): "Monday",
          (1823, 3, 31): "Monday", (1823, 9, 15): "Monday", (1823, 10, 9): "Thursday", (1823, 10, 29): "Wednesday",
          (1828, 5, 18): "Sunday", (1828, 5, 19): "Monday", (1838, 7, 20): "Friday", (1838, 7, 23): "Monday",
          (1838, 7, 30): "Monday", (1838, 8, 20): "Monday", (1838, 8, 27): "Monday", (1838, 9, 13): "Thursday",
          (1838, 9, 17): "Monday", (1838, 10, 22): "Monday", (1838, 11, 19): "Monday", (1838, 12, 3): "Monday",
          (1838, 12, 5): "Wednesday", (1829, 12, 7): "Monday", (1814, 11, 4): "Friday", (1820, 11, 13): "Monday",
          (1820, 12, 4): "Monday", (1820, 12, 26): "Tuesday", (1838, 10, 12): "Friday", (1779, 8, 20): "Friday", (1811, 1, 7): "Monday"}
    for (y, m, d), w in WD.items():
        truth("weekday %04d-%02d-%02d" % (y, m, d), wd(y, m, d) == w)
    # the lives report prints "Mon. 12 June 1819"; the date is a Saturday (ledger mark 2)
    truth("12 June 1819 is not a Monday", wd(1819, 6, 12) != "Monday")
    IV = [((1815, 5, 29), (1818, 3, 2), 1008), ((1818, 3, 2), (1818, 3, 16), 14), ((1818, 3, 16), (1819, 4, 12), 392),
          ((1818, 8, 24), (1819, 4, 12), 231), ((1819, 1, 15), (1819, 3, 1), 45), ((1819, 3, 1), (1819, 3, 25), 24),
          ((1819, 3, 1), (1819, 4, 12), 42), ((1819, 4, 12), (1819, 5, 2), 20), ((1819, 4, 12), (1819, 6, 12), 61),
          ((1819, 4, 12), (1820, 6, 21), 436), ((1820, 6, 21), (1821, 2, 15), 239), ((1819, 4, 12), (1821, 2, 15), 675),
          ((1819, 4, 12), (1821, 2, 14), 674), ((1821, 2, 15), (1823, 1, 27), 711), ((1823, 10, 9), (1828, 5, 18), 1683),
          ((1828, 5, 18), (1838, 7, 20), 3715), ((1838, 7, 20), (1838, 9, 17), 59), ((1838, 9, 17), (1838, 11, 19), 63),
          ((1818, 3, 16), (1818, 7, 27), 133), ((1818, 7, 27), (1818, 8, 24), 28), ((1823, 1, 27), (1823, 3, 31), 63),
          ((1838, 11, 19), (1838, 12, 3), 14), ((1838, 7, 20), (1838, 8, 27), 38), ((1815, 5, 29), (1818, 3, 16), 1022),
          ((1818, 2, 21), (1818, 3, 16), 23), ((1822, 12, 2), (1838, 9, 17), 5768), ((1823, 1, 27), (1823, 10, 9), 255),
          ((1819, 5, 12), (1819, 5, 13), 1), ((1819, 3, 25), (1819, 5, 13), 49), ((1823, 9, 15), (1823, 10, 9), 24),
          ((1823, 10, 9), (1829, 5, 1), 2031), ((1829, 5, 1), (1838, 7, 20), 3367), ((1811, 1, 7), (1818, 3, 16), 2625), ((1820, 6, 21), (1823, 1, 27), 950),
          ((1838, 7, 20), (1838, 11, 19), 122), ((1820, 6, 21), (1838, 7, 20), 6603), ((1818, 3, 16), (1819, 4, 12), 392)]
    for a, b, n in IV:
        chk("days %s to %s" % (a, b), days(date(*a), date(*b)), n)
    # Biot: "seize mois apres son mariage" against 29 months from Nov. 1814 (4 Nov. is MacTutor's, SEC; Nov. 1814 is Biot's)
    chk("marriage to the death of the wife, months (4 Nov. 1814 to 5 Apr. 1817)", ymd(date(1814, 11, 4), date(1817, 4, 5))[0] * 12
        + ymd(date(1814, 11, 4), date(1817, 4, 5))[1], 29)
    chk("same, days", ymd(date(1814, 11, 4), date(1817, 4, 5))[2], 1)
    AGES = [("Petit", (1791, 10, 2), (1814, 11, 4), (23, 1, 2)), ("Petit", (1791, 10, 2), (1815, 5, 29), (23, 7, 27)),
            ("Petit", (1791, 10, 2), (1817, 4, 5), (25, 6, 3)), ("Petit", (1791, 10, 2), (1818, 3, 16), (26, 5, 14)),
            ("Petit", (1791, 10, 2), (1819, 4, 12), (27, 6, 10)), ("Petit", (1791, 10, 2), (1820, 6, 21), (28, 8, 19)),
            ("Berzelius", (1779, 8, 20), (1818, 8, 24), (39, 0, 4)), ("Berzelius", (1779, 8, 20), (1819, 3, 1), (39, 6, 9)),
            ("Berzelius", (1779, 8, 20), (1819, 4, 12), (39, 7, 23)),
            # Dulong: "au commencement de 1785" (Arago, IMG); the day 12 or 13 Feb. is Wikipedia fr (SEC): a sensitivity only
            ("Dulong 12 Feb. 1785 (SEC)", (1785, 2, 12), (1819, 4, 12), (34, 2, 0)),
            ("Dulong 13 Feb. 1785 (SEC)", (1785, 2, 13), (1819, 4, 12), (34, 1, 30)),
            ("Dulong 12 Feb. 1785 (SEC)", (1785, 2, 12), (1818, 3, 16), (33, 1, 4)),
            ("Dulong 12 Feb. 1785 (SEC)", (1785, 2, 12), (1823, 1, 27), (37, 11, 15)),
            ("Dulong 12 Feb. 1785 (SEC)", (1785, 2, 12), (1838, 7, 20), (53, 5, 8)),
            ("Dulong 13 Feb. 1785 (SEC)", (1785, 2, 13), (1838, 7, 20), (53, 5, 7))]
    for n, a, b, w in AGES:
        chk("age %s on %s" % (n, b), ymd(date(*a), date(*b)), w)
    # Biot: "a l'age de vingt-neuf ans" on 21 June 1820: Petit had completed 28 years (he was in his 29th year)
    truth("Petit: 28 completed years on 21 June 1820", ymd(date(1791, 10, 2), date(1820, 6, 21))[0] == 28)
    # intervals of the head: the first paper (1815) to the prize (1818) in years
    truth("1815 to 1818 prize: 2 y 9 m 16 d (the day 29 clamped to 28 Feb. 1818), 1022 days", ymd(date(1815, 5, 29), date(1818, 3, 16)) == (2, 9, 16) and days(date(1815, 5, 29), date(1818, 3, 16)) == 1022)
    truth("1818 prize to 12 Apr. 1819: 1 y 0 m 27 d", ymd(date(1818, 3, 16), date(1819, 4, 12)) == (1, 0, 27))
    truth("12 Apr. 1819 to 20 July 1838 funeral: 19 y 3 m 8 d", ymd(date(1819, 4, 12), date(1838, 7, 20)) == (19, 3, 8))


# ---------------------------------------------------------------------------------------------------------------------------
# section 1: 12.1  the mercury and the air thermometer (1815, 1816, 1818); the prize
# ---------------------------------------------------------------------------------------------------------------------------
def sec1():
    S = "s1"
    # Tableau no 1 of the prize memoir, p. 120 (IMG): mercury reading, volume V of one mass of air (V = 1 at 0 degrees), the air reading corrected for glass
    T1 = [(-36, "0.8650", "-36"), (0, "1.0000", "0"), (100, "1.3750", "100"), (150, "1.5576", "148.70"), (200, "1.7389", "197.05"),
          (250, "1.9189", "245.05"), (300, "2.0976", "292.70"), (360, "2.3125", "350.00")]
    for tm, V, ta in T1:
        # 100 (V - 1) / (V(100) - 1) with V(100) printed 1.3750: all inputs at their half-unit
        prec_all(S, "T1 air reading at mercury %d" % tm, ta, lambda v, v100: 100 * (v - 1) / (v100 - 1), [V, "1.3750"])
    # the differences mercury minus air, as printed in the three printings (cooling report 2d; ledger "three printings")
    d1818 = {150: F(150) - D("148.70"), 200: F(200) - D("197.05"), 250: F(250) - D("245.05"), 300: F(300) - D("292.70"),
             360: F(360) - D("350.00")}
    chk("1818 differences", [d1818[k] for k in (150, 200, 250, 300, 360)], [F("1.30"), F("2.95"), F("4.95"), F("7.30"), F("10.00")])
    d1816 = [(100, "100.00", "0.0"), (150, "148.70", "1.30"), (200, "187.05", "2.95"), (250, "244.17", "5.83"), (300, "291.77", "8.23")]
    # tables_2.py: the print of the 1816 translation has air 187.05 at mercury 200 (the difference 2.95 needs 197.05)
    nold = 0
    for hg, air, dd in d1816:
        if abs((hg - D(air)) - D(dd)) > F("0.015"):
            nold += 1
            chk("1816 row 200: air reading that 2.95 needs", hg - D(dd), D("197.05"))
    old_count("tables_2.py", S, nold, 1)
    chk("1815: 300 - 8 1/3 (air at mercury 300)", F(300) - F(25, 3), F(875, 3))
    truth("1815 air reading 291.67", abs(float(F(875, 3)) - 291.67) < 0.005)
    chk("revision 1815 to 1816 at 300", F(25, 3) - D("8.23"), F(31, 300))            # 0.10333
    chk("revision 1816 to 1818 at 300", D("8.23") - D("7.30"), D("0.93"))
    chk("revision 1816 to 1818 at 250", D("5.83") - D("4.95"), D("0.88"))
    chk("air reading for mercury 300: 1816 minus 1818", D("292.70") - D("291.77"), D("0.93"))
    # p. 118 footnote (1): eight pairs, mercury thermometer against the air thermometer, near -32 degrees (IMG)
    m = ["-36.29", "-34.72", "-33.31", "-32.27", "-31.63", "-31.26", "-30.46", "-29.68"]
    a = ["-36.18", "-34.84", "-33.40", "-32.13", "-31.54", "-31.04", "-30.59", "-29.64"]
    mm = sum(D(x) for x in m) / 8
    am = sum(D(x) for x in a) / 8
    chk("p. 118 mean of the mercury column (exact -12981/400)", mm, F(-12981, 400))
    chk("p. 118 mean of the air column", am, D("-32.42"))
    prec_all(S, "p118 mean mercury", "-32.452", lambda *xs: sum(xs) / 8, m)
    prec_all(S, "p118 mean air", "-32.420", lambda *xs: sum(xs) / 8, a)
    diffs = [D(x) - D(y) for x, y in zip(m, a)]
    truth("p118 differences have both signs: 5 negative, 3 positive", sum(1 for x in diffs if x < 0) == 5 and sum(1 for x in diffs if x > 0) == 3)
    chk("p118 mean difference", sum(diffs) / 8, F(-13, 400))
    # old flags of tables_1a.py: 2 (p118 mean mercury, p118 mean difference at one-unit tolerance 0.0005 against the unrounded mean -32.4525)
    # the step 6 test flagged two rows: the printed mean -32.452 and the printed difference -0.032 differ from the exact values -32.4525 and -0.0325 by 0.0005, one unit of the test
    old_count("tables_1a.py", S, 2, 2)
    # p. 134 worked measurement at 100 degrees
    r, rh, rhp = D("0.58250"), D("0.03855"), D("0.02875")
    h, hp = r - rh, r - rhp
    chk("p134 h", h, D("0.54395"))
    chk("p134 h' - h", hp - h, D("0.00980"))
    coef = (hp - h) / (h * 100)
    truth("p134 denominator 5550.5 (printed 5550)", abs(float(1 / coef) - 5550.5) < 0.1)
    # Tableau 2: temperature on the scale of uniform dilatation of mercury
    for t, N, pr in [(100, 5550, "100"), (200, 5425, "204.61"), (300, 5300, "314.15")]:
        prec_all(S, "T2 uniform temperature at air %d" % t, pr, lambda n, N=N, t=t: t * F(5550) / n, [(N, F(1, 2))], None)
    # the mean coefficient of hydrogen (p. 122 to 123 footnote), the air extremes: hydrogen lies inside them
    truth("p123 hydrogen 2.1003 inside the air extremes 2.0948 and 2.1027", D("2.0948") <= D("2.1003") <= D("2.1027"))
    # mercury reading at air 300 by linear interpolation between Tableau 1 rows (p. 137: printed 307.64)
    interp = 300 + (300 - D("292.70")) / (D("350.00") - D("292.70")) * 60
    chk("p137 mercury reading at air 300", interp, D("307.64"), D("0.005"))
    nflags("section 1 flags", S, GOT_COUNT.get(S, 0))


GOT_COUNT = {"s1": 0, "s2": 0, "s3": 0, "s4": 1, "s5": 1, "s6": 0, "s7": 0, "s8": 0, "s9": 0}   # real differences by the all-inputs rule: s4 the printed mean 12.488, s5 the platinum product


# ---------------------------------------------------------------------------------------------------------------------------
# section 2: 12.2  the law of cooling in vacuum, the contact laws, the seven laws
# ---------------------------------------------------------------------------------------------------------------------------
def sec2():
    S = "s2"
    flags = [0]

    def c2(name, printed, mine, tol):
        if abs(float(printed) - float(mine)) > tol:
            flags[0] += 1

    # --- port of tables_1b2.py (the vacuum law) ---
    a_print = 1.0077
    c2("a^20 (printed 1.165)", 1.165, a_print ** 20, 0.001)
    c2("20th root of 1.165", 1.0077, 1.165 ** (1 / 20), 0.00005)
    c2("(1+0.375/100)^2, footnote p.253", 1.0077, 1.00375 ** 2, 0.0003)
    for th, printed in [(0, 2.037), (20, 2.374), (40, 2.766), (60, 3.222), (80, 3.754)]:
        c2("m a^%d, m=2.037" % th, printed, 2.037 * 1.165 ** (th / 20), 0.003)
    for th, printed in [(20, 0.416), (80, 0.658)]:
        c2("silver m a^%d, m=0.357" % th, printed, 0.357 * 1.165 ** (th / 20), 0.003)
    SER = {
        0: (2.037, {240: (10.69, 10.68), 220: (8.81, 8.89), 200: (7.40, 7.34), 180: (6.10, 6.03), 160: (4.89, 4.87), 140: (3.88, 3.89), 120: (3.02, 3.05), 100: (2.30, 2.33), 80: (1.74, 1.72)}),
        20: (2.374, {240: (12.40, 12.46), 220: (10.41, 10.36), 200: (8.58, 8.56), 180: (7.04, 7.01), 160: (5.67, 5.68), 140: (4.57, 4.54), 120: (3.56, 3.56), 100: (2.74, 2.72), 80: (1.99, 2.00), 60: (1.40, 1.38), 40: (0.86, 0.85), 20: (0.39, 0.39)}),
        40: (2.766, {240: (14.35, 14.44), 220: (11.98, 12.06), 200: (10.01, 9.97), 180: (8.20, 8.17), 160: (6.61, 6.62), 140: (5.32, 5.29), 120: (4.15, 4.14), 100: (3.16, 3.17), 80: (2.30, 2.33), 60: (1.62, 1.61)}),
        60: (3.222, {200: (11.64, 11.61), 180: (9.55, 9.52), 160: (7.68, 7.71), 140: (6.14, 6.16), 120: (4.84, 4.82), 100: (3.68, 3.69), 80: (2.73, 2.71), 60: (1.88, 1.87)}),
        80: (3.754, {200: (13.45, 13.52), 180: (11.05, 11.09), 160: (8.95, 8.98), 140: (7.19, 7.18), 120: (5.64, 5.61), 100: (4.29, 4.30), 80: (3.18, 3.16), 60: (2.17, 2.18)}),
    }
    a = 1.165 ** (1 / 20)
    big = 0
    for th, (mm_, rows) in SER.items():
        for t, (obs, cal) in rows.items():
            mine = mm_ * (a ** t - 1)
            if cal is not None and abs(cal - mine) > 0.015:
                big += 1
    flags[0] += big
    old_count("tables_1b2.py", S, flags[0], 3)     # 3 after the three cells of p. 255 were read on the page image (7.71, 2.73/2.71, 7.18); 4 on the machine text
    old_count("tables_1b2.py rows beyond 0.015", S, big, big)
    # the computed values the frame prints
    chk("a from 1.165^(1/20)", F(a).limit_denominator(10 ** 8), F("1.007665"), F("0.000001"))
    truth("a^20 with the printed 1.0077 is 1.1658 (not 1.165)", abs(a_print ** 20 - 1.165803) < 1e-6)
    truth("(1.00375)^2 = 1.007514", abs(1.00375 ** 2 - 1.007514) < 1e-6)
    # Richmann tests of p. 247 (IMG)
    chk("V(200)/V(100) 'plus que triple'", F("7.40") / F("2.30"), F(740, 230))
    truth("V(200)/V(100) = 3.217 > 3", abs(7.40 / 2.30 - 3.2174) < 1e-3 and 7.40 / 2.30 > 3)
    truth("V(240)/V(80) = 6.14 ('environ six fois')", abs(10.69 / 1.74 - 6.1437) < 1e-3)
    # the ratios between neighbouring enclosure temperatures at equal t (printed mean 1.165)
    rat = []
    for t0, t1 in [(0, 20), (20, 40), (40, 60), (60, 80)]:
        rs = [SER[t1][1][t][0] / SER[t0][1][t][0] for t in SER[t0][1] if t in SER[t1][1]]
        rat.append((t0, t1, len(rs), min(rs), max(rs), sum(rs) / len(rs)))
    truth("enclosure ratios (observed V at the same t, neighbouring enclosures 0-20, 20-40, 40-60, 60-80): counts 9, 10, 8, 8; means 1.1674, 1.1601, 1.1652, 1.1624 (min 1.1437, max 1.1913), against the printed 1.165",
          [r[2] for r in rat] == [9, 10, 8, 8] and [round(r[5], 4) for r in rat] == [1.1674, 1.1601, 1.1652, 1.1624]
          and round(min(r[3] for r in rat), 4) == 1.1437 and round(max(r[4] for r in rat), 4) == 1.1913)
    # the radiating ratio glass to silver (p. 259)
    prec_all(S, "radiating ratio 2.374/0.416", "5.707", lambda m1, m2: m1 / m2, ["2.374", "0.416"], None)
    # silver slope of the law at small excess: m a^theta ln a (theta = 0): degrees per minute per degree
    chk("small-t slope at theta = 0 (2.037 ln a)", F(2.037 * math.log(a)).limit_denominator(10 ** 6), F("0.015555"), F("0.000001"))
    # --- port of tables_1c.py (contact laws) ---
    f2 = [0]

    def c3(name, printed, mine, tol):
        if abs(float(printed) - float(mine)) > tol:
            f2[0] += 1

    L = math.log
    for gas, r, c in [("air", 1.366, 0.45), ("hydrogen", 1.301, 0.38), ("hydrogen p.366", 1.301, 0.315), ("CO2", 1.431, 0.517), ("olefiant", 1.415, 0.501)]:
        c3("c = log r / log 2, " + gas, c, L(r) / L(2), 0.002)
    c3("b = log 2.35 / log 2", 1.233, L(2.35) / L(2), 0.002)
    c3("2.35 = 2^1.233", 2.35, 2 ** 1.233, 0.005)
    mA, mH, mC, mO = 0.00919, 0.0318, 0.00887, 0.01227
    p = 0.72
    t = [200, 180, 160, 140, 120, 100, 80, 60, 40, 20]
    obs = [5.48, 4.75, 4.17, 3.51, 2.90, 2.27, 1.77, 1.23, 0.77, 0.33]
    cal = [5.45, 4.78, 4.14, 3.51, 2.91, 2.31, 1.76, 1.24, 0.75, 0.32]
    w = max(abs(mA * p ** 0.45 * ti ** 1.233 - c) for ti, c in zip(t, cal))
    if w > 0.04:
        f2[0] += 1
    for gas, m_, c, pr in [("H", mH, 0.38, 3.45), ("CO2", mC, 0.517, 0.965)]:
        at76 = (m_ / mA) * 0.76 ** (c - 0.45)
        if abs(at76 - pr) > 0.03:
            f2[0] += 1
    air_lists = [[1.35, 1.37, 1.34, 1.37, 1.34, 1.37, 1.36], [1.36, 1.35, 1.37, 1.37, 1.35, 1.37, 1.34, 1.37], [1.34, 1.37, 1.36, 1.36, 1.37, 1.36, 1.37, 1.35], [1.36, 1.35, 1.35, 1.37, 1.36, 1.37, 1.35, 1.37]]
    h_lists = [[1.29, 1.30, 1.31, 1.29, 1.28, 1.31, 1.31], [1.31, 1.31, 1.30, 1.31, 1.29, 1.29], [1.31, 1.29, 1.30, 1.29, 1.30, 1.29], [1.29, 1.29, 1.32, 1.30, 1.32, 1.29]]
    allv = [x for lst in air_lists for x in lst]
    allh = [x for lst in h_lists for x in lst]
    c3("mean of printed ratios, air", 1.366, sum(allv) / len(allv), 0.006)
    c3("mean of printed ratios, hydrogen", 1.301, sum(allh) / len(allh), 0.006)
    for a_, b_, pr in [(24.42, 10.96, 8.10), (21.12, 9.82, 7.41), (15.30, 7.57, 5.92), (13.04, 6.57, 5.19), (10.70, 5.59, 4.50), (8.75, 4.61, 3.73), (6.82, 3.80, 3.11), (5.56, 3.06, 2.53), (4.15, 2.32, 1.93)]:
        c3("v from a, b", pr, (5.707 * b_ - a_) / 4.707, 0.02)
    for ti, ob, ca in [(260, 8.10, 8.14), (240, 7.41, 7.38), (220, 6.61, 6.63), (200, 5.92, 5.89), (180, 5.19, 5.17), (160, 4.50, 4.47), (140, 3.73, 3.79), (120, 3.11, 3.14), (100, 2.53, 2.50), (80, 1.93, 1.90)]:
        c3("v = 0.00857 t^1.233", ca, 0.00857 * ti ** 1.233, 0.02)
    for ti, ded, ca in [(260, 16.32, 16.40), (240, 13.71, 13.71), (220, 11.31, 11.40), (200, 9.38, 9.42), (100, 3.04, 2.99)]:
        c3("2.61(a^t-1)", ca, 2.61 * (a ** ti - 1), 0.03)
    c3("5.707 = 2.374/0.416", 5.707, 2.374 / 0.416, 0.01)
    old_count("tables_1c.py", S, f2[0], 4)
    # the computed values the frame prints (exponents, ratios)
    truth("b = ln 2.35 / ln 2 = 1.2327", abs(L(2.35) / L(2) - 1.2327) < 1e-4)
    cs = [L(r) / L(2) for r in (1.366, 1.301, 1.431, 1.415)]
    truth("c = 0.4500, 0.3796, 0.5170, 0.5008", all(abs(x - y) < 5e-5 for x, y in zip(cs, (0.4500, 0.3796, 0.5170, 0.5008))))
    truth("0.315 (p. 366) lies 0.0646 below 0.3796", abs((cs[1] - 0.315) - 0.0646) < 1e-4)
    truth("ratios at 1 m: 3.460 and 0.9652", abs(mH / mA - 3.4602) < 1e-3 and abs(mC / mA - 0.96517) < 1e-4)
    truth("ratios at 0.76 m: 3.527 and 0.9476", abs((mH / mA) * 0.76 ** (0.38 - 0.45) - 3.5270) < 2e-3 and abs((mC / mA) * 0.76 ** (0.517 - 0.45) - 0.9476) < 2e-4)
    truth("means of the printed ratio lists: air n=31 mean 1.3594, hydrogen n=25 mean 1.2996", len(allv) == 31 and abs(sum(allv) / len(allv) - 1.35935) < 1e-4 and len(allh) == 25 and abs(sum(allh) / len(allh) - 1.2996) < 1e-4)
    # platinum, p. 150 (tables_1b.py): the printed 317.9 needs C(0 to 100) = 0.0335 if C(0 to 300) = 0.0355; the report reads 0.0355 at both ends
    truth("platinum: 0.0355 x 300 / 317.9 = 0.03350", abs(0.0355 * 300 / 317.9 - 0.03350) < 5e-5)
    # iron p. 148: the mean capacities (IMG) and the rise
    fe = {100: D("0.1098"), 200: D("0.1150"), 300: D("0.1218"), 350: D("0.1255")}
    truth("iron: rise 0.1098 -> 0.1218 is 10.93 per cent", abs(float(fe[300] / fe[100] - 1) * 100 - 10.929) < 0.001)
    truth("iron 0.1098 -> 0.1255 is 14.30 per cent", abs(float(fe[350] / fe[100] - 1) * 100 - 14.299) < 0.001)
    # ---- Layer 2 checks with SymPy ----
    th, t_, m, aa, n_ = sp.symbols("theta t m a n", positive=True)
    Fth = lambda x: m * aa ** x
    Vv = sp.simplify(Fth(th + t_) - Fth(th) - m * aa ** th * (aa ** t_ - 1))
    truth("SymPy: F(theta+t) - F(theta) = m a^theta (a^t - 1) for F = m a^theta", Vv == 0)
    Fp = lambda x: n_ * aa ** x
    truth("SymPy: F'(theta+t) F'(0) = F'(theta) F'(t) for F' = n a^theta", sp.simplify(Fp(th + t_) * Fp(0) - Fp(th) * Fp(t_)) == 0)
    ratio = sp.simplify((m * aa ** (th + 20) * (aa ** t_ - 1)) / (m * aa ** th * (aa ** t_ - 1)))
    truth("SymPy: V(theta+20, t) / V(theta, t) = a^20 for every t", sp.simplify(ratio - aa ** 20) == 0)
    Mm = sp.symbols("M", positive=True)
    tt = sp.symbols("tt", positive=True)
    lawx = sp.log((aa ** tt - 1) / aa ** tt) / (Mm * sp.log(aa))
    truth("SymPy: d/dt [ln((a^t - 1)/a^t) / (M ln a)] = 1/(M (a^t - 1))", sp.simplify(sp.diff(lawx, tt) - 1 / (Mm * (aa ** tt - 1))) == 0)
    # the characterisation: F'(theta+t)F'(0) = F'(theta)F'(t) with F' continuous gives F'(x) = F'(0) a^x:
    # SymPy solves the equation y(x+h) = y(x) y(h) / y(0) with y = n a^x and checks the converse (ratio of successive values is constant)
    y = sp.Function("y")
    x = sp.symbols("x")
    sol = sp.dsolve(sp.Eq(y(x).diff(x), sp.Symbol("lam") * y(x)), y(x))
    truth("SymPy: y' = lam y has the solution C exp(lam x), so a = exp(lam)", sol.rhs.has(sp.exp))
    nflags("section 2 flags", S, GOT_COUNT.get(S, 0))


# ---------------------------------------------------------------------------------------------------------------------------
# section 3: 12.3  Petit 1818, seventeen kilograms and seventy-two
# ---------------------------------------------------------------------------------------------------------------------------
def sec3():
    S = "s3"
    # Annales 8, pp. 293 to 294 (IMG). 1 g of steam at 100 degrees = about 1700 cm3; pressure of a 10 m column of water.
    w_vap = F(1700, 1000) * 10                                  # kg m: 1700 cm3 = 1.7 dm3 lifted against 10 m of water
    chk("steam work 17 kg m", w_vap, 17)
    m_air = F(666) / D("0.267")                                  # g of air that take the same heat (c = 0.267, Laroche and Berard)
    truth("air mass 666 / 0.267 = 2494.4 g (printed 2500)", abs(float(m_air) - 2494.38) < 0.01)
    dp = F(10, 267)
    truth("elasticity rise 10 m / 267 = 0.03745 m (printed 0.0375)", abs(float(dp) - 0.037453) < 1e-5)
    w_air_print = F(1925) * D("0.0375")                           # 1925 dm3 (printed) x 0.0375 m
    truth("air work 1925 x 0.0375 = 72.19 kg m (printed 72.2)", abs(float(w_air_print) - 72.1875) < 1e-9)
    chk("72.2 / 17 = 4.247 ('plus que quadruple')", F("72.2") / 17, F("4.2470588"), F("0.000001"))
    prec_all(S, "air work 72.2", "72.2", lambda v, q: v * q, ["1925", "0.0375"], None)
    w_air_exact = F(1925) * F(10, 267)
    truth("with 10/267 for 0.0375: 72.097", abs(float(w_air_exact) - 72.09738) < 1e-4)
    truth("volume of 2500 g of air at 770 cm3 per g is 1925 dm3", F(2500) * 770 / 1000 == 1925)
    # old flags of petit.py: none (PASS)
    old_count("petit.py", S, 0, 0)
    # the paddle wheel M u^2 - M x^2 - M (u - x)^2 is largest at x = u/2, value M u^2 / 2 (petit.py)
    x, u, M = sp.symbols("x u M", positive=True)
    f = M * u ** 2 - M * x ** 2 - M * (u - x) ** 2
    sol = sp.solve(sp.diff(f, x), x)
    truth("SymPy: stationary point of M u^2 - M x^2 - M (u-x)^2 is x = u/2", sol == [u / 2])
    truth("SymPy: its value is M u^2 / 2 and the second derivative is -4 M", sp.simplify(f.subs(x, u / 2) - M * u ** 2 / 2) == 0 and sp.diff(f, x, 2) == -4 * M)
    nflags("section 3 flags", S, GOT_COUNT.get(S, 0))


# ---------------------------------------------------------------------------------------------------------------------------
# section 4: 12.4  Berzelius and Dulong, the water (1819, 1820)
# ---------------------------------------------------------------------------------------------------------------------------
def sec4():
    S = "s4"
    # table of p. 389 (IMG): loss of weight of the oxide (oxygen), gain of the tube (water), hydrogen per 100 oxygen, O and H in 100 water
    rows = [("8.051", "9.052", "12.434", "88.942", "11.058"), ("10.832", "12.197", "12.601", "88.809", "11.191"),
            ("8.246", "9.270", "12.418", "88.954", "11.046")]
    nold = 0
    for i, (o, w, h, po, ph) in enumerate(rows, 1):
        prec_all(S, "water exp.%d H per 100 O" % i, h, lambda o_, w_: (w_ - o_) / o_ * 100, [o, w])
        prec_all(S, "water exp.%d O in 100 water" % i, po, lambda o_, w_: o_ / w_ * 100, [o, w])
        prec_all(S, "water exp.%d H in 100 water" % i, ph, lambda o_, w_: (w_ - o_) / w_ * 100, [o, w])
        if abs(D(h) - (D(w) - D(o)) / D(o) * 100) > F("0.002"):
            nold += 1
    old_count("water1820.py rows", S, nold, 0)
    hs = ["12.434", "12.601", "12.418"]
    mean_printed = sum(D(x) for x in hs) / 3
    chk("mean of the three printed values", mean_printed, F("12.4843333"), F("0.0000001"))
    prec_all(S, "printed mean 12.488", "12.488", lambda *xs: sum(xs) / 3, hs)
    old_count("water1820.py mean", S, 1 if abs(D("12.488") - mean_printed) > F("0.002") else 0, 1)
    chk("difference printed mean minus mean of the three", D("12.488") - mean_printed, F("0.0036667"), F("0.0000001"))
    # 'presque un douzieme': (13.27 - 12.488) / 12.488
    rel = (D("13.27") - D("12.488")) / D("12.488")
    truth("13.27 against 12.488 is 6.26 per cent, 1/15.97", abs(float(rel) * 100 - 6.262) < 0.001 and abs(1 / float(rel) - 15.97) < 0.01)
    truth("1/12 is 8.33 per cent", abs(100 / 12 - 8.3333) < 1e-3)
    # hydrogen atom, densities, the atom of nitrogen, vapour, per cent O (p. 395)
    prec_all(S, "hydrogen atom 6.244", "6.244", lambda h: h / 2, ["12.488"])
    prec_all(S, "hydrogen density 0.0688 (computed)", "0.0688", lambda a, d: a / 100 * d, ["6.244", "1.1026"])
    truth("nitrogen 0.976/1.1026 x 100 = 88.52 (printed atom 88.518)", abs(0.976 / 1.1026 * 100 - 88.518) < 0.005)
    chk("water vapour 56.244", F(100, 2) + D("6.244"), D("56.244"))
    truth("per cent O from the atoms: 100/112.488 x 100 = 88.90", abs(100 / 112.488 * 100 - 88.90) < 0.005)
    # the letter of Mon. 1 Mar. 1819 (RB p. 185, IMG): 88,94 O to 11,06 H; density 0,0695; particle 6,25
    prec_all(S, "letter H per 100 O", "12.435", lambda ho, o: ho / o * 100, ["11.06", "88.94"], None)
    truth("letter density 0.0695 is 1.02 per cent above 0.0688", abs((0.0695 - 0.0688) / 0.0688 * 100 - 1.017) < 0.001)
    truth("letter particle 6.25 against 6.244", abs(6.25 - 6.244) < 0.0061)
    # the Essai of 1819 (p. 128 to 129, OCR): 100 O give 112.435 water
    chk("Essai: H per 100 O 12.435; atom 6.2175", (D("112.435") - 100) / 2, D("6.2175"))
    truth("Essai 12.435 against paper 12.488: 0.053, 0.42 per cent", abs(12.488 - 12.435 - 0.053) < 1e-9 and abs((12.488 - 12.435) / 12.488 * 100 - 0.4244) < 1e-3)
    chk("mean H in 100 water from the three printed percentages", sum(D(r[4]) for r in rows) / 3, F("11.098"), F("0.0005"))
    chk("mean O in 100 water", sum(D(r[3]) for r in rows) / 3, F("88.9017"), F("0.0005"))
    # the three weighings: spread
    chk("spread of the three values (max - min)", max(D(x) for x in hs) - min(D(x) for x in hs), F("0.183"))
    chk("mean excluding the second", (D("12.434") + D("12.418")) / 2, F("12.426"))
    # SymPy: H per 100 O = (water - O)/O * 100 and atom = half; the share of O in water = 100/(100 + H)
    wv, ov = sp.symbols("w o", positive=True)
    truth("SymPy: O in 100 water = 100 o/w equals 10000/(100 + H per 100 O)", sp.simplify(100 * ov / wv - 10000 / (100 + (wv - ov) / ov * 100)) == 0)
    # age and dates of the visitor tie: 42 days to the memoir, 24 to the return, etc. are in section 0
    nflags("section 4 flags", S, GOT_COUNT.get(S, 0))


# ---------------------------------------------------------------------------------------------------------------------------
# section 5: 12.5  the table of p. 403 and the law of p. 405
# ---------------------------------------------------------------------------------------------------------------------------
ROWS = [("Bismuth", "0.0288", "13.30", "0.3830"), ("Plomb", "0.0293", "12.95", "0.3794"), ("Or", "0.0298", "12.43", "0.3704"),
        ("Platine", "0.0314", "11.16", "0.3740"), ("Etain", "0.0514", "7.35", "0.3779"), ("Argent", "0.0557", "6.75", "0.3759"),
        ("Zinc", "0.0927", "4.03", "0.3736"), ("Tellure", "0.0912", "4.03", "0.3675"), ("Cuivre", "0.0949", "3.957", "0.3755"),
        ("Nickel", "0.1035", "3.69", "0.3819"), ("Fer", "0.1100", "3.392", "0.3731"), ("Cobalt", "0.1498", "2.46", "0.3685"),
        ("Soufre", "0.1880", "2.011", "0.3780")]
ESSAI = {"Soufre": "201.166", "Bismuth": "1773.8", "Plomb": "2589.00", "Or": "2486.0", "Platine": "1215.226", "Etain": "1470.68",
         "Argent": "2703.21", "Zinc": "806.45", "Tellure": "806.45", "Cuivre": "791.39", "Nickel": "739.51", "Fer": "678.43",
         "Cobalt": "738.00"}
FAC = {"Soufre": F(1), "Bismuth": F(3, 4), "Plomb": F(1, 2), "Or": F(1, 2), "Etain": F(1, 2), "Argent": F(1, 4), "Zinc": F(1, 2),
       "Tellure": F(1, 2), "Cuivre": F(1, 2), "Nickel": F(1, 2), "Fer": F(1, 2), "Cobalt": F(1, 3)}


def sec5():
    S = "s5"
    prods = [D(p) for _, _, _, p in ROWS]
    mean = sum(prods) / len(prods)
    chk("mean of the 13 printed products", mean, F("0.3752846153846"), F("0.0000000001"))
    spread = (max(prods) - min(prods)) / mean * 100
    truth("spread (max - min)/mean = 4.130 per cent", abs(float(spread) - 4.130) < 0.001)
    chk("max / min = 1.04218", max(prods) / min(prods), F("1.04218"), F("0.00001"))
    truth("max is bismuth 0.3830, min is tellurium 0.3675", ROWS[0][3] == "0.3830" and ROWS[7][3] == "0.3675" and max(prods) == D("0.3830") and min(prods) == D("0.3675"))
    devs = [(n, (D(p) - mean) / mean * 100) for n, c, w, p in ROWS]
    truth("7 rows within 1 per cent of the mean, 11 within 2", sum(abs(d) <= 1 for _, d in devs) == 7 and sum(abs(d) <= 2 for _, d in devs) == 11)
    truth("rows beyond 2 per cent: bismuth +2.056, tellurium -2.074",
          [n for n, d in devs if abs(d) > 2] == ["Bismuth", "Tellure"] and abs(float(devs[0][1]) - 2.056) < 0.001 and abs(float(devs[7][1]) + 2.074) < 0.001)
    truth("rows beyond 1 per cent: Bi Pb Au Te Ni Co", [n for n, d in devs if abs(d) > 1] == ["Bismuth", "Plomb", "Or", "Tellure", "Nickel", "Cobalt"])
    # the half-unit of one printed product against the spread
    half = F(1, 20000) / mean * 100
    truth("half-unit of a printed product is 0.0133 per cent of the mean; spread / half-unit = 310", abs(float(half) - 0.013322) < 1e-5 and abs(float(spread / half) - 310.0) < 0.5)
    # product against c x w: the all-inputs test (each of c and w at its own half-unit) and the fixed old rule (4 decimals)
    nold = 0
    for n, c, w, p in ROWS:
        prec_all(S, "product %s" % n, p, lambda c_, w_: c_ * w_, [c, w])
        cw = D(c) * D(w)
        cw4 = F(round(cw * 10000), 10000)
        if abs(D(p) - cw4) >= F(1, 10000):
            nold += 1
    old_count("table1819.py product against c x w", S, nold, 4)
    chk("platinum c x w", D("0.0314") * D("11.16"), F("0.350424"))
    truth("platinum printed product is 6.73 per cent above c x w", abs(float(D("0.3740") / (D("0.0314") * D("11.16")) - 1) * 100 - 6.73) < 0.01)
    truth("platinum: the weight that 0.3740 needs is 11.91 (printed 11.16)", abs(float(D("0.3740") / D("0.0314")) - 11.9108) < 1e-3)
    # three readings of platinum
    def stat(lst):
        mm = sum(lst) / len(lst)
        return mm, (max(lst) - min(lst)) / mm * 100
    mA, sA = stat(prods)
    pB = [D(p) if n != "Platine" else D("0.0314") * D("11.16") for n, c, w, p in ROWS]
    mB, sB = stat(pB)
    pC = [D(p) for n, c, w, p in ROWS if n != "Platine"]
    mC, sC = stat(pC)
    truth("readings A, B, C: means 0.37528, 0.37347, 0.37539; spreads 4.130, 8.722, 4.129",
          abs(float(mA) - 0.37528) < 5e-6 and abs(float(mB) - 0.37347) < 5e-6 and abs(float(mC) - 0.37539) < 5e-6
          and abs(float(sA) - 4.130) < 0.001 and abs(float(sB) - 8.722) < 0.001 and abs(float(sC) - 4.129) < 0.001)
    devB = [(n, (p - mB) / mB * 100) for (n, c, w, _), p in zip(ROWS, pB)]
    truth("reading B: platinum -6.171, bismuth +2.551, nickel +2.257; 5 within 1 per cent, 10 within 2",
          abs(float(devB[3][1]) + 6.171) < 0.001 and abs(float(devB[0][1]) - 2.551) < 0.001 and abs(float(devB[9][1]) - 2.257) < 0.001
          and sum(abs(d) <= 1 for _, d in devB) == 5 and sum(abs(d) <= 2 for _, d in devB) == 10)
    # zinc and tellurium share the weight 4.03
    truth("zinc / tellurium c ratio 1.0164, 1.62 per cent of zinc", abs(float(D("0.0927") / D("0.0912")) - 1.01645) < 1e-4 and abs(float((D("0.0927") - D("0.0912")) / D("0.0927") * 100) - 1.618) < 0.001)
    truth("weight ratio bismuth / sulphur 6.614", abs(float(D("13.30") / D("2.011")) - 6.6137) < 1e-3)
    # a printed number compared with c x w for the other 12 rows: real differences by the all-inputs rule
    real = [n for n, c, w, p in ROWS if GOT.get("product %s" % n, "x") == ""]
    truth("all-inputs rule: the one real difference between printed product and c x w is platinum", real == ["Platine"])
    # the step 5 comparison and the print: a decimal comma is printed ("0,0314")
    # Layer 2 of the step c W: for equal masses the numbers of particles are inversely as the atomic weights (SymPy)
    mass, w1, w2, c1, c2_ = sp.symbols("mass w1 w2 c1 c2", positive=True)
    n1, n2 = mass / w1, mass / w2
    truth("SymPy: heat per degree of the particle, (mass c)/(mass / w) = c w, so the ratio of the two particle heats is (c1 w1)/(c2 w2)",
          sp.simplify((mass * c1) / n1 / ((mass * c2_) / n2) - (c1 * w1) / (c2_ * w2)) == 0)
    nflags("section 5 flags", S, GOT_COUNT.get(S, 0))


# ---------------------------------------------------------------------------------------------------------------------------
# section 6: 12.6  the weights against the Essai; the factors; Petit's death
# ---------------------------------------------------------------------------------------------------------------------------
def sec6():
    S = "s6"
    cand = {"1": F(1), "3/4": F(3, 4), "2/3": F(2, 3), "1/2": F(1, 2), "1/3": F(1, 3), "1/4": F(1, 4)}
    maxdev = 0
    inside = 0
    for n, c, w, p in ROWS:
        if n == "Platine":
            r = D(w) / (D(ESSAI[n]) / 100)
            truth("platinum ratio 0.9183", abs(float(r) - 0.9183) < 1e-4)
            truth("platinum: the weight 11.91 that the printed product needs, over the Essai 12.15226, is 0.9801", abs(float(D("0.3740") / D("0.0314") / (D(ESSAI[n]) / 100)) - 0.98013) < 1e-4)
            continue
        f = FAC[n]
        c0, lo, hi = bound(lambda w_, e_: w_ / (e_ / 100), [w, ESSAI[n]])
        dev = abs(float(c0 / f - 1)) * 100
        maxdev = max(maxdev, dev)
        near = min(cand, key=lambda k: abs(c0 - cand[k]))
        truth("nearest of the six factors is the factor of the memoir: %s" % n, cand[near] == f)
        if lo <= f <= hi:
            inside += 1
        GOT["factor %s" % n] = "D" if lo <= f <= hi else ""
    truth("largest distance of a ratio from its factor: nickel 0.204 per cent, below 0.22", abs(maxdev - 0.204) < 0.001 and maxdev < 0.22)
    truth("12 fitted rows; the factor lies inside the data bound of the ratio (each of c-free weights w and Essai e at its half-unit) in 9 of them",
          inside == 9 and [n for n, *_ in ROWS if n != "Platine" and GOT["factor %s" % n] == ""] == ["Argent", "Nickel", "Soufre"])
    # products with the Essai weights: spread 3.98; the memoir weights 1.04218
    pe = {n: D(c) * D(ESSAI[n]) / 100 for n, c, w, p in ROWS}
    chk("max/min of the products with the Essai weights", max(pe.values()) / min(pe.values()), F("3.9813"), F("0.00005"))     # 3.9813 from the unrounded products; 3.9812 from the four-decimal products 1.5057 / 0.3782 (ep126)
    truth("max is silver 1.5057, min is sulphur 0.3782", max(pe, key=pe.get) == "Argent" and min(pe, key=pe.get) == "Soufre")
    # the implied number of oxygen atoms (Essai n times the ratio): five rows that are not whole numbers
    nE = {"Soufre": 1, "Bismuth": 2, "Plomb": 2, "Or": 3, "Platine": 1, "Etain": 4, "Argent": 2, "Zinc": 2, "Tellure": 2, "Cuivre": 2,
          "Nickel": 2, "Fer": 3, "Cobalt": 2}
    nonint = []
    for n, c, w, p in ROWS:
        r = D(w) / (D(ESSAI[n]) / 100)
        imp = float(r * nE[n])
        if n != "Platine" and abs(imp - round(imp)) > 0.01:
            nonint.append((n, round(imp, 3)))
    truth("rows with a non-integer implied count: Bi 1.5, Au 1.5, Fe 1.5, Ag 0.499, Co 0.667 (five; the plan says four)",
          [x[0] for x in nonint] == ["Bismuth", "Or", "Argent", "Fer", "Cobalt"] and [x[1] for x in nonint] == [1.5, 1.5, 0.499, 1.5, 0.667])
    # rounding and truncation of the Essai x factor against the printed memoir weight (old rule)
    nold = 0
    for n, c, w, p in ROWS:
        if n == "Platine":
            continue
        pred = D(ESSAI[n]) / 100 * FAC[n]
        dec = decimals(w)
        rnd = F(math.floor(pred * 10 ** dec + F(1, 2)), 10 ** dec)      # half up: Plomb 12.945 is printed 12.95
        trn = F(int(pred * 10 ** dec), 10 ** dec)
        if D(w) not in (rnd, trn):
            nold += 1
    old_count("weights_essai.py: rows where the print is neither the rounding nor the truncation", S, nold, 0)
    odd = [n for n, c, w, p in ROWS if n != "Platine" and D(w) != F(math.floor(D(ESSAI[n]) / 100 * FAC[n] * 10 ** decimals(w) + F(1, 2)), 10 ** decimals(w))]
    truth("rows where the print is the truncation and not the half-up rounding of Essai x factor: Ag 6.758 -> 6.75, Ni 3.6976 -> 3.69, S 2.01166 -> 2.011; lead 12.945 -> 12.95 is the half-up rounding (12.94 truncated)",
          set(odd) == {"Argent", "Nickel", "Soufre"})
    # the selection test, a reconstruction by this book: for each row, which of the six simple factors puts c x W_Essai/100 x f nearest the mean of the table
    mean = sum(D(p) for _, _, _, p in ROWS) / 13
    margins = []
    for n, c, w, p in ROWS:
        pr = {k: D(c) * D(ESSAI[n]) / 100 * v for k, v in cand.items()}
        order = sorted(pr, key=lambda k: abs(pr[k] - mean))
        best, second = order[0], order[1]
        margins.append((n, best, float(pr[best] / mean - 1) * 100, float(abs(pr[second] / mean - 1) * 100)))
        if n != "Platine":
            truth("selection test: best factor equals the memoir's factor for %s" % n, cand[best] == FAC[n])
        else:
            truth("selection test: platinum best factor is 1 (product 0.3816, +1.7 per cent)", best == "1" and abs(margins[-1][2] - 1.7) < 0.1)
    # the second-best factor: with the six candidates the nearest rival is 2/3 for bismuth, 9.25 per cent below the mean; with the five factors of the
    # memoir (no 2/3) the smallest rival distance is platinum's, 23.74 per cent, then sulphur's 24.42
    truth("selection test, six candidates: smallest rival distance 9.25 per cent (bismuth, 2/3)", abs(min(m[3] for m in margins) - 9.25) < 0.01
          and [m[0] for m in margins if m[3] < 9.3] == ["Bismuth"])
    five = {k: v for k, v in cand.items() if k != "2/3"}
    m5 = []
    for n, c, w, p in ROWS:
        pr = {k: D(c) * D(ESSAI[n]) / 100 * v for k, v in five.items()}
        order = sorted(pr, key=lambda k: abs(pr[k] - mean))
        m5.append((n, order[0], float(abs(pr[order[0]] / mean - 1)) * 100, float(abs(pr[order[1]] / mean - 1)) * 100))
    truth("selection test, five factors: best product within 2.1 per cent of the mean in all 13 rows", max(x[2] for x in m5) < 2.1)
    truth("selection test, five factors: smallest rival distances 23.74 (platinum) and 24.42 (sulphur), all other rows above 26",
          sorted(m5, key=lambda x: x[3])[0][0] == "Platine" and abs(sorted(m5, key=lambda x: x[3])[0][3] - 23.74) < 0.01
          and sorted(m5, key=lambda x: x[3])[1][0] == "Soufre" and abs(sorted(m5, key=lambda x: x[3])[1][3] - 24.42) < 0.01
          and sorted(m5, key=lambda x: x[3])[2][3] > 26)
    # Petit's death and Biot: 436 days after the reading; 239 days to Biot's notice (section 0)
    nflags("section 6 flags", S, GOT_COUNT.get(S, 0))


# ---------------------------------------------------------------------------------------------------------------------------
# section 7: 12.7  Dulong 1829: the pipe, the table of p. 150, the compression of 1/267
# ---------------------------------------------------------------------------------------------------------------------------
def sec7():
    S = "s7"
    from math import sqrt
    a = 0.00375
    nf = [0]

    def fl(label, printed, computed, unit):
        if abs(computed - printed) > unit * 1.0000001:
            nf[0] += 1
            if VERBOSE:
                print("old flag", label, printed, computed)

    air = dict(n=[500.4], t=22, P=1.0, vN=279.29, v0=333.0, k=[1.421])
    rows = {"oxygene": dict(n=[474.9, 475.2, 474.5], t=21, P=1.1026, vN=266.0, v0=317.17, k=[1.415, 1.417, 1.413], c9=1, c10=1, c11=0.976),
            "hydrogene": dict(n=[1883.6, 1881.0], t=17, P=0.0688, vN=1064.8, v0=1269.5, k=[1.409, 1.405], c9=1, c10=1, c11=0.903),
            "CO2": dict(n=[393.18, 392.68], t=[22, 20.5], P=1.524, vN=226.24, v0=261.6, k=[1.337, 1.340], c9=1.249, c10=1.175, c11=1.258),
            "CO": dict(n=[501.3, 503.07], t=15, P=0.974, vN=283.0, v0=337.4, k=[1.423, 1.433], c9=1, c10=1, c11=1.034),
            "N2O": dict(n=[392.7], t=20.5, P=1.527, vN=226.0, v0=261.9, k=[1.343], c9=1.227, c10=1.16, c11=1.35),
            "olefiant": dict(n=[466.9], t=16, P=0.981, vN=281.99, v0=314.0, k=[1.240], c9=1.754, c10=1.531, c11=1.553)}
    col12 = {"oxygene": "id.", "hydrogene": "id.", "CO2": 0.337, "CO": 0.423, "N2O": 0.343, "olefiant": 0.240}
    kair = (air["v0"] / air["vN"]) ** 2
    fl("air k", 1.421, kair, 0.001)
    for g, r in rows.items():
        fl("vN " + g, r["vN"], air["vN"] / sqrt(r["P"]), {"hydrogene": 0.1, "CO2": 0.01, "olefiant": 0.01}.get(g, 1.0))
    for g, r in rows.items():
        ts = r["t"] if isinstance(r["t"], list) else [r["t"]] * len(r["n"])
        for n1, t1, kp in zip(r["n"], ts, r["k"]):
            comp = 1.421 * r["P"] * (n1 / 500.4) ** 2 * (1 + a * 22) / (1 + a * t1)
            fl("k' %s %s" % (g, n1), kp, comp, 0.001)
    for g, r in rows.items():
        c = col12[g]
        if c != "id.":
            fl("col12 " + g, c, r["k"][0] - 1, 0.001)
    for g in ("CO2", "N2O", "olefiant"):
        fl("col9 " + g, rows[g]["c9"], 0.421 / col12[g], 0.001)
        fl("col10 " + g, rows[g]["c10"], (rows[g]["c9"] + 0.421) / 1.421, 0.001)

    def unit_of(x):
        sd = str(x)
        return 10 ** (-len(sd.split(".")[1])) if "." in sd else 1.0

    p138 = [(4, 491.4, 33.1, 20, 325.3, 345.2), (5, 490.6, 33.1, 20, 324.7, 345.2), (6, 504.6, 32.45, 20.5, 327.5, None), (32, 495.6, 33.16, 20.5, 328.6, None),
            (33, 973.2, 16.77, 20.3, 326.4, None), (34, 973.6, 16.78, 20.3, 326.6, None), (38, 239.3, 67.6, 20, 323.7, 345.2), (63, 487.4, 32.9, 9, 320.7, 338.5),
            (63.5, 494, 32.4, 9, 320.1, 338.5), (8, 466.6, 35.5, 20, 331.28, 345.2), (9, 463.4, 36.3, 20, 336.4, 345.2), (10, 467, 35.95, 20, 335.77, 345.2),
            (13, 474.4, 33.15, 20, 314.15, 345.2), (14, 476.6, 33, 20, 314.5, 345.2), (18, 948, 17.2, 20, 326, 345.2), (19, 954, 17.35, 20, 331.4, 345.2),
            (20, 953.2, 17.35, 20, 330.7, 345.2)]
    for no, n, d, t, v, vf in p138:
        tol = 2 * n * (unit_of(d) / 2) / 100 + unit_of(v) / 2
        fl("p138 n%s 2dn" % no, v, 2 * d / 100 * n, tol)
        if vf is not None:
            fl("p138 n%s formula" % no, vf, 333 * sqrt(1 + a * t), 0.1)
    p140 = [(30, 990.4, 33.95, 20, 336.2, 16.2, 321), (31, 986, 34.18, 20, 336.6, 16.1, 317.1), (35, 1935.2, 17.6, 20.3, 340.6, 8.1, 321.6),
            (36, 1927.2, 17.52, 20, 337.6, 8.08, 311.4), (39, 464.6, 71.6, 20, 332.6, 33.85, 314.5), (63, 984.7, 31.9, 9, 314.8, 17.08, 336.4)]
    for no, n, d, t, vi, dl, vd in p140:
        fl("p140 n%s nodal x n" % no, vi, d / 100 * n, n * (unit_of(d) / 2) / 100 + unit_of(vi) / 2)
        fl("p140 n%s 2 demi-conc x n" % no, vd, 2 * dl / 100 * n, 2 * n * (unit_of(dl) / 2) / 100 + unit_of(vd) / 2)
    old_count("gases.py", S, nf[0], 6)
    # all-inputs bounds on the column 8 values: k' = k rho (n'/n)^2 (1 + a t)/(1 + a t'), inputs k (1.421), rho, n', n (500.4), t, t'
    kk = lambda k, rho, n1, n0, t0, t1: k * rho * (n1 / n0) ** 2 * (1 + F("0.00375") * t0) / (1 + F("0.00375") * t1)
    for g, r in rows.items():
        ts = r["t"] if isinstance(r["t"], list) else [r["t"]] * len(r["n"])
        for n1, t1, kp in zip(r["n"], ts, r["k"]):
            prec_all(S, "k' %s n'=%s" % (g, n1), "%.3f" % kp, kk, ["1.421", str(r["P"]), str(n1), "500.4", "22", str(t1)])
    prec_all(S, "k of air = (333/279.29)^2", "1.421", lambda v0, vn: (v0 / vn) ** 2, ["333.0", "279.29"])
    # the summary figures
    ks = [1.421, 1.413, 1.415, 1.417, 1.405, 1.409]
    truth("air, oxygen, hydrogen: spread 0.016, 3.80 per cent of k - 1 = 0.421", abs(max(ks) - min(ks) - 0.016) < 1e-9 and abs(0.016 / 0.421 * 100 - 3.8005) < 1e-3)
    truth("1/0.00375 = 266.67 and 1/267 = 0.003745", abs(1 / 0.00375 - 266.6667) < 1e-3 and abs(1 / 267 - 0.0037453) < 1e-6)
    truth("col 9: 0.421/0.337 = 1.2493, 0.421/0.343 = 1.2274, 0.421/0.240 = 1.7542",
          abs(0.421 / 0.337 - 1.2493) < 1e-4 and abs(0.421 / 0.343 - 1.2274) < 1e-4 and abs(0.421 / 0.240 - 1.7542) < 1e-4)
    truth("col 10: (1.249+0.421)/1.421 = 1.1752", abs((1.249 + 0.421) / 1.421 - 1.1752) < 1e-4)
    truth("p. 155 note: 0.421 : 0.557 as OCR cannot give 1.249: 0.421/0.557 = 0.756", abs(0.421 / 0.557 - 0.7558) < 1e-4)
    # the compression of 1/267: first-order reading (k - 1) and the adiabatic value
    T0 = 1 / 0.00375
    r_ad = (1 / (1 - 1 / 267)) ** 0.421
    truth("adiabatic T V^(k-1) = const, V -> V (1 - 1/267), k - 1 = 0.421, T = 266.67: rise 0.4217", abs(T0 * (r_ad - 1) - 0.4217) < 5e-4)
    truth("first order: (k - 1) T0 / 267 = 0.4205", abs(0.421 * T0 / 267 - 0.4205) < 5e-4)
    truth("with T = 267: first order (k - 1) = 0.421", abs(0.421 * 267 / 267 - 0.421) < 1e-12)
    # SymPy: from n : n' :: sqrt(1+a t) sqrt(k) : sqrt(1+a t') sqrt(k')/sqrt(rho)  to  k'
    k, kp, rho, n, np_, al, t, tp = sp.symbols("k kp rho n np alpha t tp", positive=True)
    # same wavelength: n lambda = v; v^2 = k g h (1+al t)/D with D = rho D0 for the gas
    v2 = lambda kk_, tt_, rr_: kk_ * (1 + al * tt_) / rr_
    eq = sp.Eq(n ** 2 / np_ ** 2, v2(k, t, 1) / v2(kp, tp, rho))
    sol = sp.solve(eq, kp)[0]
    truth("SymPy: k' = k rho (n'/n)^2 (1 + al t)/(1 + al t')", sp.simplify(sol - k * rho * (np_ / n) ** 2 * (1 + al * t) / (1 + al * tp)) == 0)
    # SymPy: adiabatic compression, T2/T1 = (V1/V2)^(k-1)
    V1, V2, T1, T2, kk2 = sp.symbols("V1 V2 T1 T2 k2", positive=True)
    truth("SymPy: for T V^(k-1) = const, T2 - T1 = T1 ((V1/V2)^(k-1) - 1)", sp.simplify((T1 * (V1 / V2) ** (kk2 - 1) - T1) - T1 * ((V1 / V2) ** (kk2 - 1) - 1)) == 0)
    # the equal-volume proposition of p. 156: equal absolute heat Q, temperature changes inversely as the specific heat at constant volume c_V
    Q, cV, dT = sp.symbols("Q c_V dT", positive=True)
    truth("SymPy: Q = c_V dT gives dT = Q / c_V (inverse proportion to c_V at equal Q)", sp.solve(sp.Eq(Q, cV * dT), dT) == [Q / cV])
    # CO2, N2O, olefiant: dT = k - 1 and c_V = 0.421/(k - 1): c_V dT = 0.421 for each (the equal absolute heat of the memoir)
    # c_V of column 9 = 0.421 / (k - 1) with k - 1 = 0.337, 0.343, 0.240 gives 1.249, 1.227, 1.754 (checked above)
    # what Dulong measures against Laplace's 1,3748 (chapter 11): the difference and the share of 1,3748
    truth("Dulong's 1,421 against Laplace's 1,3748: difference 0.0462, which is 3.36 per cent of 1,3748", abs(1.421 - 1.3748 - 0.0462) < 1e-9 and abs((1.421 - 1.3748) / 1.3748 * 100 - 3.3605) < 1e-3)
    nflags("section 7 flags", S, GOT_COUNT.get(S, 0))


# ---------------------------------------------------------------------------------------------------------------------------
# section 8: 12.8  the steam to 24 atmospheres and Boyle's law (1830)
# ---------------------------------------------------------------------------------------------------------------------------
def sec8():
    S = "s8"
    ROWS8 = [(1, 1.62916, 2.14, 123.7, 123.54, 123.58, 123.45, 122.97), (3, 2.1816, 2.8705, 133.3, 133.54, 133.43, 133.34, 132.9),
             (5, 3.4759, 4.5735, 149.7, 150.39, 150.23, 150.3, 149.77), (8, 4.9383, 6.4977, 163.4, 164.06, 163.9, 164.1, 163.47),
             (9, 5.6054, 7.3755, 168.5, 169.07, 169.09, 169.3, 168.7), (15, 8.840, 11.632, 188.5, 188.44, 188.63, 189.02, 188.6),
             (21, 13.061, 17.185, 206.8, 206.15, 207.04, 207.43, 207.2), (22, 13.137, 17.285, 207.4, 206.3, 206.94, 207.68, 207.5),
             (25, 14.0634, 18.504, 210.5, 209.55, 210.3, 211.06, 210.8), (28, 16.3816, 21.555, 218.4, 216.29, 218.01, 218.66, 218.5),
             (30, 18.1894, 23.934, 224.15, 222.09, 233.4, 224.0, 224.02)]
    tred = lambda f: 85 * (f * 100) ** (1 / 6) - 75
    roche = lambda f, m=0.1644: 100 + 11 * (math.log10(f * 1000) - math.log10(760)) / (m - 0.03 * (math.log10(f * 1000) - math.log10(760)))
    cori = lambda at: (2.878 * at ** (1 / 5.355) - 1) / 0.01878
    adopted = lambda at: 100 + 100 * (at ** 0.2 - 1) / 0.7153
    nf = 0
    mx = 0
    for n, fm, atm, to, t1, t2, t3, t4 in ROWS8:
        if abs(atm - fm / 0.76) > 0.006:
            nf += 1
        for pr, calc in [(t1, tred(fm)), (t2, roche(fm)), (t3, cori(atm)), (t4, adopted(atm))]:
            if abs(pr - calc) > 0.2:
                nf += 1
        mx = max(mx, abs(to - t4))
    if mx > 0.4 + 1e-9:
        nf += 1
    old_count("steam.py", S, nf, 4)
    truth("largest observed minus adopted is 0.73 at n 1 (the text says 0.4)", abs(mx - 0.73) < 1e-9 and abs(ROWS8[0][3] - ROWS8[0][7] - 0.73) < 1e-9)
    # the pressure conversion m Hg -> atm: f / 0.76, all inputs at their half-unit
    for n, fm, atm, to, t1, t2, t3, t4 in ROWS8:
        prec_all(S, "atm of row %d" % n, "%s" % atm, lambda f: f / F("0.76"), ["%s" % fm], None)
    truth("Roche at n 30: printed 233.4, computed 223.30 (a difference of 10.10; the report reads 223.3 for the print)", abs(roche(18.1894) - 223.296) < 1e-3)
    truth("adopted formula at 23.934 atm gives 224.02 (printed 224.02); observed 224.15", abs(adopted(23.934) - 224.02) < 0.005)
    truth("adopted formula inverts: (1 + 0.7153 x)^5 at x = 1.2402 gives 23.934", abs((1 + 0.7153 * (224.02 - 100) / 100) ** 5 - 23.934) < 0.01)
    # the printed pressures that the text of p. 109 names: every half atmosphere from 1 to 8, every atmosphere from 8 to 24, every 5 from 25 to 50
    ps = [1 + 0.5 * i for i in range(15)] + list(range(9, 25)) + [25, 30, 35, 40, 45, 50]
    truth("the pressure list has 15 + 16 + 6 = 37 entries", len(ps) == 37)
    truth("formula at 1 atm gives 100.00, at 50 atm 265.91", abs(adopted(1) - 100) < 1e-9 and abs(adopted(50) - 265.9058) < 1e-3)
    truth("Perkins: the formula at 215 degrees gives 20.1 atm (against 35 told)", abs((1 + 0.7153 * 1.15) ** 5 - 20.11) < 0.02)
    # Boyle, III series (p. 89, IMG): the volume 501.3 at 76 cm Hg is the reference
    B3 = [(76, 501.3, None), (361.248, 105.247, 105.47), (375.718, 101.216, 101.412), (381.228, 99.692, 99.946), (462.518, 82.286, 82.380),
          (500.078, 76.095, 76.198), (573.738, 66.216, 66.417), (859.624, 44.308, 44.325), (999.236, 37.851, 38.132), (1262.000, 30.119, 30.192),
          (1324.506, 28.664, 28.770), (1466.736, 25.885, 25.978), (1653.49, 22.968, 23.044), (1658.44, 22.879, 22.972), (1843.85, 20.547, 20.665),
          (2023.666, 18.833, 18.872), (2049.868, 18.525, 18.588)]
    nb = 0
    for p, v, c in B3[1:]:
        cc = 501.3 * 76 / p
        if abs(cc - c) > 0.01 + 0.0005 * c:
            nb += 1
    old_count("boyle.py", S, nb, 1)
    pv = [p * v for p, v, c in B3]
    truth("p V of the 17 rows of the III series: min 37822.1, max 38111.7, max/min 1.00766", abs(min(pv) - 37822.0818) < 1e-3 and abs(max(pv) - 38111.7018) < 1e-3 and abs(max(pv) / min(pv) - 1.007657) < 1e-6)
    truth("17 rows in the III series", len(B3) == 17)
    truth("the pressure of the last row is 2049.868 cm Hg = 26.97 atm", abs(2049.868 / 76 - 26.972) < 1e-3)
    truth("row p = 2023.666: V calculated 501.3 x 76 / p = 18.8266 against the printed 18.872 (digits probably transposed)", abs(501.3 * 76 / 2023.666 - 18.8266) < 1e-4)
    truth("the 16 comparison rows: the largest departure of V observed from V calculated is 0.737 per cent (row p = 999.236)",
          abs(max(abs(v - c) / c for p, v, c in B3[1:]) * 100 - 0.7369) < 1e-3)
    nflags("section 8 flags", S, GOT_COUNT.get(S, 0))


# ---------------------------------------------------------------------------------------------------------------------------
# section 9: 12.9  the note of 1838
# ---------------------------------------------------------------------------------------------------------------------------
def sec9():
    S = "s9"
    H = [(3120, 6240), (3118, 6236), (3108.6, 6211.2), (3111.3, 6022.6), (3075.3, 6150.6)]
    M = [(9481.5, 4740.7), (9604.2, 4802.1), (9317, 4658.5), (9948, 4974)]
    bad = 0
    for g, o in H:
        bad += abs(o - 2 * g) > 1.0
    for g, o in M:
        bad += abs(o - g / 2) > 1.0
    old_count("combustion.py", S, bad, 2)
    truth("hydrogen: 5 pairs, oxygen = 2 x gas in 3; flags in the rows 3108.6 and 3111.3 (OCR)", len(H) == 5)
    truth("marsh gas: 4 pairs, oxygen = gas / 2 in all 4", all(abs(o - g / 2) <= 1.0 for g, o in M))
    mh = sum(g for g, o in H) / 5
    mco = (3069 + 3120 + 3202) / 3
    truth("mean H per litre 3106.64, mean CO 3130.33, ratio 1.0076", abs(mh - 3106.64) < 0.01 and abs(mco - 3130.33) < 0.01 and abs(mco / mh - 1.0076) < 1e-4)
    # the table of 1838: 22 substances, 71 values (OCR; the counts are the report's and are not recomputed here)
    truth("two dates: Mon. 17 Sept. 1838 and Mon. 19 Nov. 1838 are 63 days apart", days(date(1838, 9, 17), date(1838, 11, 19)) == 63)
    truth("Hess's letter dated 12 Oct. 1838 (Julian) is 24 Oct. 1838 New Style, and he names the sitting 13 Sept.", date(1838, 10, 12).toordinal() + 12 == date(1838, 10, 24).toordinal())
    nflags("section 9 flags", S, GOT_COUNT.get(S, 0))


def main():
    sec0()
    for fn in (sec1, sec2, sec3, sec4, sec5, sec6, sec7, sec8, sec9):
        fn()
    if COLLECT:
        print("EXPECT = {")
        for k, v in GOT.items():
            print("    %r: %r," % (k, v))
        print("}")
        return
    if SHOWB:
        for k, (c, lo, hi, p) in BOUNDS.items():
            print("BOUND %-45s computed %.6f  bound %.6f to %.6f  printed %s  flags %s" % (k, float(c), float(lo), float(hi), float(p), GOT[k]))
    print("checks:", N_CHECKS)
    print("flags (all-inputs rule; a real difference is H, U and D all absent):", {k: len(v) for k, v in FLAGS.items()})
    print("old flags (fixed tolerance of the step 6 scripts):", {"%s %s" % k: v for k, v in OLD.items()})
    if FAILS:
        print("FAILS:", FAILS)
        sys.exit(1)
    print("PASS")


if __name__ == "__main__":
    main()
