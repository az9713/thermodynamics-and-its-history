"""Chapter 11 (Sound and the two specific heats of a gas, 1687 to 1823): checks of the frame, CH11-FRAME.md. Run from ROOT:
    python -X utf8 -I code/ch11/units.py          (add -v to list every printed-against-computed flag)
Standalone: inline data, Fractions, math and SymPy only (the data of the step 6 scripts of code/ch11/step6-checks/ are ported
inline, because -I blocks imports). Every number of the frame that is not a printed number of a source comes from this file.
A difference between a printed number and a computed number is asserted at its size. Last line: PASS.

Precision rule (chapters 6 to 12, no exception): the bound of a computed number comes from the half-unit of EVERY printed input of
the computation (prec_all derives it from the digits of each input string), never from the digits of the result and never from only
some inputs. A definition or a count has half-width 0. prec_all gives three flags:
  H = the print is inside the half-unit of its own last digit (a rounding of the computed value),
  U = inside one unit but outside the half-unit (a truncation or a near miss),
  D = inside the data bound of the inputs.
A comparison with none of the three is a real difference; the script counts it as a flag of its section and asserts the count.
A range over a premise is a SENSITIVITY and is never called a bound.
The fixed-tolerance FLAG lines of the step 6 scripts are NOT re-counted here: this file counts only by the all-inputs rule.
No modern value is used (CH11-PLAN head; ledger mark 12). Two numbers that no print gives are labelled [assumption] where they are
defined: the metre per toise 1.949036 (section 0, from the printed pair 173,01 toises = 337,2 m only as a check) and the
sexagesimal third as 1/60 second (not used in a result).
Sections: 0 dates, weekdays, intervals, ages; 1 to 8 the episodes 11.1 to 11.8.
Bounds mode: --bounds prints the computed value, the data bound and the print of every prec_all comparison.
Collect mode: --collect prints the EXPECT dict of the flags (used to fill EXPECT)."""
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


def _unused_old_count(label, sec, got, want):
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
    "GL author's 0.80 = 4 x 0.20": 'HD',
    'N1726 air : mercury 870 x 13 2/3 = 11890': 'HD',
    'N1726 circumference 2 pi 29725 = 186768': 'HD',
    'N1726 speed 186768 / 190 3/4 = 979': 'H',
    'N1726 1088 x 21/20 = 1142': 'HD',
    'N1687 850 x 13 2/3 = 11617': 'HD',
    'N1687 A = 30 x 11617 = 348500 (print)': 'D',
    'N1687 A / 12 = 29042 feet': 'H',
    'N1687 circumference 2 pi 29042 = 182476': 'HD',
    'N1687 speed 182476 / 188 4/7 = 968': 'H',
    'A1738 14 March 11756 toises / 68 s = 173': 'HD',
    'A1738 16 March 11756 / 68 1/4 = 172 toises 1 pied 1/2 = 172.25': 'HD',
    'A1738 Montlhery to Montmartre 14636 / 84 1/2 = 173': 'H',
    'A1738 1142 x 811/864 = 1072 pieds': 'HD',
    'Arago mean of 172.88 and 172.25 = 172.56': 'U',
    'Arago 1738 data at +10 degrees 172.56 + 4 x 0.321 = 173.84': 'HD',
    'Arago 173.84 - 173.01 = 0.83 toise': 'HD',
    'Laplace 1816 173 toises = 337.18 m (factor an assumption)': 'H',
    'Arago 173,01 toises = 337,2 m (factor an assumption)': 'HD',
    'Biot1802 k from 1038: (1038/915)^2 - 1 = 0,2869': 'HD',
    'Biot1802 k from 1080: (1080/915)^2 - 1 = 0,3922 (print)': 'D',
    'Biot1802 beta = 240 k = 68,856 (k = 0,2869)': 'HD',
    'Biot1802 beta = 240 k = 94,3 (k = 0,3922)': '',
    'Biot1802 beta = 80 / 0,35 = 228': 'UD',
    'Biot1802 k = 228 / 240 = 0,95': 'HD',
    'Biot1802 915 sqrt(1,95) = 1277,73': 'HD',
    'Poisson1808 sqrt(g h ratio) = 279,296 (the print has 279,395)': 'HD',
    'Poisson1808 as printed 279,395': 'D',
    'Poisson1808 282,42 = 279,296 sqrt(1 + 6 x 0,00375)': 'HD',
    'Poisson1808 k = (337,18 / 282,42)^2 - 1 = 0,4254': 'HD',
    'Poisson1808 m = 0,4254 (1 + 6 x 0,00375) / 0,00375 = 115,99': 'HD',
    'Poisson1808 sqrt(1 + 30 x 0,00375) - 1 = 1/16 = 0,0625': '',
    "Poisson1808 (337,18 / 282,42) - 1 = 'un cinquieme' 0,2": 'H',
    'Biot1816 sqrt(10463 x 0,76 x 9,8088) = 279,29 (print) against 279,282': 'UD',
    'Biot1816 279,29 sqrt(1 + 6 x 0,00375) = 282,42': 'UD',
    "Biot1816 (337,18 - 282,42) / 337,18 = 0,162 'moindre de 1/6'": 'H',
    'Biot1816 a = 0,4254 (1 + 6 x 0,00375) / 0,00375 = 115,99': 'HD',
    'Biot1816 282,42 - 279,29 = 3,13': 'HD',
    'Biot1816 3,13 x 337,18 / 282,42 = 3,74': 'HD',
    'Biot1816 337,18 - 3,74 = 333,44': 'HD',
    'DB air per weight: mean of 0.2498, 0.2813, 0.2697 = 0.2669': 'HD',
    'DB pressure ratio 1.0058 / 0.7405 = 1.3583': 'HD',
    'DB specific heat ratio of the two pressures (1.2127 + 1.2665) / 2 = 1.2396': 'HD',
    'DB (1.36 - 1) / (1.24 - 1) = 3/2 (Laplace 1816)': 'HD',
    'DB per volume hydrogen 14.214 / 15.734 = 0.9033': 'U',
    'DB per volume carbonic acid 19.8 / 15.734 = 1.2583': 'D',
    'DB per volume oxygen 15.365 / 15.734 = 0.9765': 'HD',
    'DB per volume nitrous oxide 21.246 / 15.734 = 1.3503': 'HD',
    'DB per volume olefiant gas 24.435 / 15.734 = 1.5530': 'HD',
    'DB per volume carbonic oxide 16.27 / 15.734 = 1.034': 'HD',
    'L1816 282,42 sqrt(3/2) = 345,89 (the print has 345,35)': '',
    'L1816 (337,18 / 282,42)^2 = 1,4254': 'HD',
    'L1816 282,42 sqrt(1,4254) = 337,18': 'HD',
    'L1816 linear compression 42,5 / 3 = 14,17 (the print has 14,5)': '',
    'L1816 shortening 14,5 / 10,325 = 1,4044 millionths': 'HD',
    'L1816 speed in rain water sqrt(g / 1,4044e-6) = 2642,8': 'HD',
    'L1816 rain water / sqrt 3 = 1525,8': 'HD',
    'CD pressure inside before: 766,5 - 13,81 = 752,69': 'HD',
    'CD volume of the air left at atmospheric pressure 28,40 x 752,69 / 766,5 = 27,888': 'HD',
    'CD the next printed line has 27,880': '',
    'CD pressure inside after: 766,5 - 3,611 = 762,889 (print 762,88)': 'UD',
    'CD volume at atmospheric pressure after 28,40 x 762,889 / 766,5 = 28,26': 'U',
    'CD air that entered 0,377 litre': 'U',
    'CD excess temperature 3,611 / 762,889 x (266,67 + 12,5) = 1,3212': 'D',
    'CD 1,3212 x 28,40 / 0,377 = 99': 'U',
    'CD 1,3212 x 75 = 99': 'H',
    'CD loss correction 99 + 99/8 = 111,375 (print 110,4)': '',
    'CD carbonic acid correction 77,50 + 77,50/2 = 116,25 (print 116,23)': '',
    'CD mean of 116,25 and 111,375 = 113,81 (print 113,62)': '',
    'CD mean of 116,25 and 110,4 = 113,33 (print 113,62)': '',
    'CD first method 112 x 1000 / 400 = 280': 'HD',
    'CD 102 x 80 / 30,24 = 269,8': 'HD',
    'CD Laplace ratio 13,81 / (13,81 - 3,611) = 1,354': 'HD',
    "CD Poisson's finite form = 1,3492 (print p. 10)": 'D',
    'GLW ratio printed 1,37244': 'U',
    'B 9549,6 / 54,6 = 174,90 toises': 'HD',
    'B error of 2 toises on the distance: 2 / 54,6 = 0,04 toise': 'H',
    'B 0,2 s on 54,6 s changes the speed by 0,64 toise': 'HD',
    'B reduction to +10 degrees 174,90 - 0,321 (15,9 - 10) = 173,01': 'HD',
    'B mean of the two stations (54,43 + 54,81) / 2 = 54,6': 'H',
    'B 22 June, 2-livre shots: mean of six row means = 53,72': 'HD',
    'B 22 June, 3-livre shots: mean of five row means = 53,78': 'HD',
    'B 172,56 toises + 4 x 0,321 = 173,84': 'HD',
    'B 173,84 - 173,01 = 0,83 toise': 'HD',
    'B 174,901 toises at 1,949036 = 340,889 m (Laplace 1823, p. 126)': 'H',
    'L1822 Newton at 0 degrees sqrt(g h D) = 279,331': 'D',
    'L1822 279,331 sqrt(1 + 16 x 0,00375) = 287,59': 'HD',
    'L1822 340,9 - 287,59 = 53,3': 'HD',
    'L1822 287,59 sqrt(1,3748) = 337,202': 'D',
    'L1822 337,202 + 0,574 = 337,776': 'HD',
    'L1822 340,9 - 337,776 = 3,1': 'HD',
    'L1823 279,331 sqrt(1 + 15,9 x 0,00375) sqrt(1,3748) = 337,144': 'HD',
    'L1823 sqrt(2) x 283,4 = 400,78 (print 400,4)': '',
    'L1823 13,81 - 3,611 = 10,199': 'HD',
    'L1823 286,1 sqrt(1,354) = 332,9': 'HD',
    'L1823 337,2 x (286,1 / 283,4 - 1) = 3,2': 'HD',
    'L1823 337,2 + 3,2 = 340,4': 'HD',
    'L1823 340,4 - 332,9 = 7,5': 'HD',
    'L1823 286,1 sqrt(1,37244) = 335,2': 'HD',
    'L1823 340,4 - 335,2 = 5,2': 'HD',
    'L1823 337,144 + 0,571 = 337,715': 'HD',
    'L1823 340,889 - 337,715 = 3,174': 'HD',
    "P1823 k = 1 + (P - P'') P' / ((P'' - P') P'') = 1,3492": 'HD',
    "P1823 gamma = (P'' - P') / P' = 0,01355": 'HD',
    'P1823 omega = (k - 1)(1 + alpha theta) gamma / alpha = 1,321': 'HD',
    'P1823 a = sqrt(k h g / D) = 331,97': 'UD',
    'P1823 340,89 - 331,97 = 8,92': 'HD',
    'P1823 8,92 - 2,69 = 6,23': 'HD',
    'P1823 1 / 0,00375 = 266,7': 'HD',
    'P1823 omega from the observed speed less 2,69 = 1,513': 'D',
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


def sq(x):
    return F(math.sqrt(float(x)))


# ---------------------------------------------------------------------------------------------------------------------------
# section 0: dates, weekdays, intervals, ages
# ---------------------------------------------------------------------------------------------------------------------------
def sec0():
    # (y, m, d): weekday printed in the plan (CH11-PLAN section 9) or computed here
    WD = {
        (1686, 7, 15): "Monday",   # 5 July 1686 Julian (licence of the Principia) = 15 July Gregorian (10 days in the 17th century)
        (1738, 3, 13): "Thursday", (1738, 3, 14): "Friday", (1738, 3, 16): "Sunday", (1738, 3, 19): "Wednesday",
        (1738, 3, 20): "Thursday", (1738, 3, 21): "Friday", (1738, 3, 24): "Monday", (1738, 3, 25): "Tuesday",
        (1738, 4, 16): "Wednesday",
        (1801, 9, 23): "Wednesday",
        (1806, 9, 8): "Monday", (1806, 9, 15): "Monday", (1807, 2, 26): "Thursday", (1807, 7, 9): "Thursday",
        (1807, 8, 17): "Monday", (1808, 4, 24): "Sunday", (1808, 8, 24): "Wednesday",
        (1811, 1, 7): "Monday", (1812, 1, 20): "Monday", (1812, 1, 31): "Friday", (1812, 2, 3): "Monday",
        (1812, 2, 5): "Wednesday", (1812, 3, 23): "Monday", (1813, 1, 31): "Sunday", (1813, 12, 23): "Thursday",
        (1814, 6, 4): "Saturday", (1816, 4, 11): "Thursday", (1816, 10, 26): "Saturday", (1816, 10, 29): "Tuesday",
        (1816, 11, 25): "Monday", (1816, 12, 23): "Monday",
        (1819, 1, 5): "Tuesday", (1819, 4, 12): "Monday", (1819, 11, 1): "Monday", (1819, 12, 20): "Monday",
        (1821, 9, 10): "Monday", (1822, 4, 29): "Monday", (1822, 6, 21): "Friday", (1822, 6, 22): "Saturday",
        (1822, 7, 10): "Wednesday", (1822, 7, 24): "Wednesday", (1822, 11, 6): "Wednesday",
        (1823, 4, 1): "Tuesday", (1823, 5, 12): "Monday", (1827, 3, 5): "Monday", (1827, 3, 7): "Wednesday",
        (1815, 5, 29): "Monday",
    }
    for (y, m, d), w in WD.items():
        truth("weekday %d-%02d-%02d" % (y, m, d), wd(y, m, d) == w)
    # Julian to Gregorian in 1686: Julian date + 10 days
    truth("5 July 1686 Julian + 10 days = 15 July 1686", date(1686, 7, 5).toordinal() + 10 == date(1686, 7, 15).toordinal())
    # year X of the Republic starts 1 vendemiaire an X = 23 Sept 1801; fructidor = month 12, days 331 to 360 of the year
    y10 = date(1801, 9, 23)
    f1 = date.fromordinal(y10.toordinal() + 11 * 30)      # 1 fructidor an X (11 months of 30 days before it)
    f30 = date.fromordinal(y10.toordinal() + 11 * 30 + 29)
    truth("1 fructidor an X = 19 Aug 1802, 30 fructidor an X = 17 Sept 1802", f1 == date(1802, 8, 19) and f30 == date(1802, 9, 17))
    # intervals in days
    iv = {
        "15 Sept 1806 to 9 July 1807 (preface signed)": (date(1806, 9, 15), date(1807, 7, 9), 297),
        "15 Sept 1806 to 17 Aug 1807 (Poisson reads)": (date(1806, 9, 15), date(1807, 8, 17), 336),
        "15 Sept 1806 to 29 Oct 1816 (Plana's letter, chapter 10)": (date(1806, 9, 15), date(1816, 10, 29), 3697),
        "17 Aug 1807 to 7 Jan 1811": (date(1807, 8, 17), date(1811, 1, 7), 1239),
        "7 Jan 1811 to 20 Jan 1812": (date(1811, 1, 7), date(1812, 1, 20), 378),
        "7 Jan 1811 to 31 Jan 1813 (title-leaf date of tome 85)": (date(1811, 1, 7), date(1813, 1, 31), 755),
        "3 Feb 1812 to 31 Jan 1813": (date(1812, 2, 3), date(1813, 1, 31), 363),
        "25 Nov 1816 to 23 Dec 1816": (date(1816, 11, 25), date(1816, 12, 23), 28),
        "29 Oct 1816 to 25 Nov 1816": (date(1816, 10, 29), date(1816, 11, 25), 27),
        "23 Dec 1816 to 21 June 1822": (date(1816, 12, 23), date(1822, 6, 21), 2006),
        "10 Sept 1821 to 21 June 1822": (date(1821, 9, 10), date(1822, 6, 21), 284),
        "29 Apr 1822 to 21 June 1822": (date(1822, 4, 29), date(1822, 6, 21), 53),
        "21 June 1822 to 1 Apr 1823 (an example day of the sheet 'AVRIL 1823')": (date(1822, 6, 21), date(1823, 4, 1), 284),
        "6 Nov 1822 to 1 Apr 1823": (date(1822, 11, 6), date(1823, 4, 1), 146),
        "5 Jan 1819 to 21 June 1822": (date(1819, 1, 5), date(1822, 6, 21), 1263),
        "29 May 1815 (chapter 12 begins) to 1 Apr 1823 (example day)": (date(1815, 5, 29), date(1823, 4, 1), 2864),
        "13 Mar 1738 to 25 Mar 1738 (the nights)": (date(1738, 3, 13), date(1738, 3, 25), 12),
        "15 July 1686 (Gregorian licence) to 15 Sept 1806": (date(1686, 7, 15), date(1806, 9, 15), 43890),
    }
    for k, (a, b, want) in iv.items():
        truth("interval " + k, days(a, b) == want)
    # spans in years, months, days
    truth("15 Sept 1806 to 1 Apr 1823 (example day) = 16 y 6 m 17 d", ymd(date(1806, 9, 15), date(1823, 4, 1)) == (16, 6, 17))
    truth("29 May 1815 to 1 Apr 1823 (example day) = 7 y 10 m 3 d", ymd(date(1815, 5, 29), date(1823, 4, 1)) == (7, 10, 3))
    truth("1687 to 1823 = 136 years; 1738 to 1822 = 84 years", 1823 - 1687 == 136 and 1822 - 1738 == 84)
    truth("years between the episodes: 1806 to 1687 = 119; 1738 to 1802 = 64; 1823 to 1815 = 8", 1806 - 1687 == 119 and 1802 - 1738 == 64 and 1823 - 1815 == 8)
    truth("31 Jan 1813 to 25 Nov 1816 = %d days (join 4)" % 1394, days(date(1813, 1, 31), date(1816, 11, 25)) == 1394)
    # ages: birth dates are from later sources (SEC) and are not documents of the time
    AG = {
        "Laplace, 15 Sept 1806, born 23 Mar 1749 (Fourier; R&C)": (date(1749, 3, 23), date(1806, 9, 15), (57, 5, 23)),
        "Laplace, 15 Sept 1806, born 28 Mar 1749 (Arago)": (date(1749, 3, 28), date(1806, 9, 15), (57, 5, 18)),
        "Laplace, 23 Dec 1816, born 23 Mar 1749": (date(1749, 3, 23), date(1816, 12, 23), (67, 9, 0)),
        "Laplace, 5 Mar 1827, born 23 Mar 1749 (78th year: age 77)": (date(1749, 3, 23), date(1827, 3, 5), (77, 11, 10)),
        "Laplace, 5 Mar 1827, born 28 Mar 1749": (date(1749, 3, 28), date(1827, 3, 5), (77, 11, 5)),
        "Gay-Lussac, 15 Sept 1806, born 6 Sept 1778 (Arago, chapter 9)": (date(1778, 9, 6), date(1806, 9, 15), (28, 0, 9)),
        "Gay-Lussac, 15 Sept 1806, born 6 Dec 1778 (later texts)": (date(1778, 12, 6), date(1806, 9, 15), (27, 9, 9)),
        "Gay-Lussac, 21 June 1822, born 6 Sept 1778": (date(1778, 9, 6), date(1822, 6, 21), (43, 9, 15)),
        "Poisson, 17 Aug 1807, born 21 June 1781": (date(1781, 6, 21), date(1807, 8, 17), (26, 1, 27)),
        "Delaroche, 23 Dec 1813 (death), born 9 Dec 1781": (date(1781, 12, 9), date(1813, 12, 23), (32, 0, 14)),
        "Berard, 31 Jan 1813, born 12 Oct 1789": (date(1789, 10, 12), date(1813, 1, 31), (23, 3, 19)),
        "Berard, 20 Dec 1819, born 12 Oct 1789": (date(1789, 10, 12), date(1819, 12, 20), (30, 2, 8)),
        "Welter, 22 June 1822, born 3 May 1763": (date(1763, 5, 3), date(1822, 6, 22), (59, 1, 19)),
        "Desormes, Sept 1812 (1 Sept), born 3 June 1777": (date(1777, 6, 3), date(1812, 9, 1), (35, 2, 29)),
        "Clement, 1 Sept 1812, born 12 Jan 1779": (date(1779, 1, 12), date(1812, 9, 1), (33, 7, 20)),
    }
    for k, (a, b, want) in AG.items():
        truth("age " + k, ymd(a, b) == want)
    # the Plana letter of chapter 10 (Tue 29 Oct 1816) and the two Mondays of the 1816 notes
    truth("days of 1816: 25 Nov 1816 is 27 days after 29 Oct 1816", days(date(1816, 10, 29), date(1816, 11, 25)) == 27)
    # Laplace: minister 12 Nov to 25 Dec 1799 = 43 days (chapter 7; used for the life only)
    truth("Laplace minister 43 days", days(date(1799, 11, 12), date(1799, 12, 25)) == 43)
    # Berthollet died 6 Nov 1822 = 105 days after 24 July 1822 (chapter 10)
    truth("Berthollet 105 days", days(date(1822, 7, 24), date(1822, 11, 6)) == 105)
    # the length of the Bureau's two nights: Fri 21 and Sat 22 June 1822
    truth("21 and 22 June 1822 are consecutive", days(date(1822, 6, 21), date(1822, 6, 22)) == 1)


# ---------------------------------------------------------------------------------------------------------------------------
# section 1: episode 11.1, Gay-Lussac, "Premier essai" (read Mon 15 Sept 1806, printed 1807), Arcueil tome 1, pp. 180-203
# ---------------------------------------------------------------------------------------------------------------------------
GL = {  # gas: [(density as barometer height in m, fall in the full flask, rise in the empty flask)]  (pp. 188, 195, 199, IMG)
    "air": [("0.76", "0.61", "0.58"), ("0.38", "0.34", "0.34"), ("0.19", "0.20", "0.20")],
    "hydrogen": [("0.76", "0.92", "0.77"), ("0.38", "0.54", "0.54")],
    "carbonic acid": [("0.76", "0.56", "0.50"), ("0.38", "0.30", "0.31")],
    "oxygen": [("0.76", "0.58", "0.56"), ("0.38", "0.31", "0.32")],
}


def sec1():
    real = []
    for g, rows in GL.items():
        for d, c, h in rows:
            diff = D(c) - D(h)
            bnd = hw(c) + hw(h)                      # every input at its half-unit
            if abs(diff) > bnd:
                real.append((g, d, float(diff)))
                flag(1, "fall minus rise, %s at %s: %s" % (g, d, float(diff)))
    # the four real differences are the four rows at the density 0.76 (air, hydrogen, carbonic acid, oxygen)
    truth("GL 4 real differences fall minus rise, all at 0.76",
          len(real) == 4 and all(r[1] == "0.76" for r in real) and sorted(r[0] for r in real) == sorted(GL))
    nflags("GL flags", 1, 4)
    chk("GL air fall minus rise at 0.76 = 0.03", D("0.61") - D("0.58"), F(3, 100))
    chk("GL hydrogen fall minus rise at 0.76 = 0.15", D("0.92") - D("0.77"), F(15, 100))
    chk("GL carbonic acid fall minus rise at 0.76 = 0.06", D("0.56") - D("0.50"), F(6, 100))
    chk("GL oxygen fall minus rise at 0.76 = 0.02", D("0.58") - D("0.56"), F(2, 100))
    # air: equal fall and rise at the densities 0.38 and 0.19
    chk("GL air equal at 0.38", D("0.34") - D("0.34"), 0)
    chk("GL air equal at 0.19", D("0.20") - D("0.20"), 0)
    # proportionality to the density: the fall at the half and at the quarter of the density
    chk("GL air fall 0.34 / 0.61 = 0.5574", D("0.34") / D("0.61"), F(5574, 10000), F(1, 10000))
    chk("GL air fall 0.20 / 0.61 = 0.3279", D("0.20") / D("0.61"), F(3279, 10000), F(1, 10000))
    prec_all(1, "GL author's 0.80 = 4 x 0.20", "0.80", lambda a, n: a * n, ["0.20", (4, 0)], "H")
    chk("GL 0.80 / 0.61 = 1.3115", D("0.80") / D("0.61"), F(13115, 10000), F(1, 10000))
    chk("GL air thermometer 5.0 / alcohol 0.61 = 8.197", D("5.0") / D("0.61"), F(8197, 1000), F(1, 1000))
    chk("GL density ratio 0.76 / 0.19 = 4", D("0.76") / D("0.19"), 4)
    chk("GL hydrogen / air, fall at 0.76 = 1.508", D("0.92") / D("0.61"), F(1508, 1000), F(1, 1000))
    chk("GL hydrogen / air, rise at 0.76 = 1.328", D("0.77") / D("0.58"), F(1328, 1000), F(1, 1000))
    chk("GL carbonic acid / air, fall at 0.76 = 0.918", D("0.56") / D("0.61"), F(918, 1000), F(1, 1000))
    chk("GL oxygen / air, fall at 0.76 = 0.951", D("0.58") / D("0.61"), F(951, 1000), F(1, 1000))
    chk("GL sums fall + rise: air 1.19, hydrogen 1.69", (D("0.61") + D("0.58"), D("0.92") + D("0.77")), (F(119, 100), F(169, 100)))
    # the two flasks: 2 x 12 litres; the lighter the gas the larger the change at one density (hydrogen against air)
    truth("GL hydrogen change larger than air at 0.76 (fall and rise)", D("0.92") > D("0.61") and D("0.77") > D("0.58"))
    truth("GL heavier gases smaller: carbonic acid and oxygen below air at 0.76",
          D("0.56") < D("0.61") and D("0.58") < D("0.61") and D("0.50") < D("0.58") and D("0.56") < D("0.58"))
    # 1812 (text source): mixing of equal volumes, c1/c2 = (Tm - T2)/(T1 - Tm), both signs of Tm where the print gives none
    rows = [("air -21 / air +21", -21, 21, "0", 0), ("hydrogen -22 / air +22", -22, 22, "0", 0),
            ("CO2 -24 / air +25.5", -24, F(51, 2), "0.4", 1), ("hydrogen +23 / CO2 -23", 23, -23, "0.2", 0),
            ("air +22 / oxygen -21", 22, -21, "0.8", 1), ("air -21 / nitrogen +21", -21, 21, "0.4", 1)]
    devs = []
    for name, T1, T2, tm, unsigned in rows:
        for sgn in ((1, -1) if unsigned else (1,)):
            Tm = D(tm) * sgn
            r = (Tm - F(T2)) / (F(T1) - Tm)
            devs.append(abs(r - 1))
    chk("GL1812 largest departure of c1/c2 from 1 (unfavourable sign) in per cent = 11.4", max(devs) * 100, F(114, 10), F(1, 20))
    chk("GL1812 smallest departure among the four unequal rows (favourable sign) in per cent = 1.75", min(d for d in devs if d != 0) * 100, F(1754, 1000), F(1, 1000))
    chk("GL1812 two rows give exactly 0", sum(1 for d in devs if d == 0), 2)
    # the print for equal volumes: three of the six printed Tm have no sign in the print (the text layer)
    truth("GL1812 three of six rows have a Tm with no sign", sum(1 for r in rows if r[4]) == 3)


# ---------------------------------------------------------------------------------------------------------------------------
# section 2: episode 11.2, Newton 1687 and 1726, the Academie 1738 (Cassini de Thury), Arago 1822 on the 1738 data
# ---------------------------------------------------------------------------------------------------------------------------
def sec2():
    # 1726, p. 372 (IMG): water : mercury = 1 : 13 2/3; air : water = 1 : 870; mercury column 30 English inches
    prec_all(2, "N1726 air : mercury 870 x 13 2/3 = 11890", "11890", lambda a, b: a * b, ["870", (F(41, 3), 0)], "H")
    chk("N1726 A = 30 x 11890 = 356700 inches", 30 * 11890, 356700)
    chk("N1726 A / 12 = 29725 feet", F(356700, 12), 29725)
    c = lambda a: 2 * F(math.pi) * a
    prec_all(2, "N1726 circumference 2 pi 29725 = 186768", "186768", c, ["29725"], "HD")
    T = lambda aa, l: 2 * sq(aa / l)
    # the print gives the time as a mixed fraction, 190 3/4 s, so its unit is 1/4 s and its half-unit 1/8 s
    chk("N1726 time of the long pendulum 190 3/4 s (computed 190.78)", T(F(356700), F(196, 5)), F(763, 4), F(1, 8))
    prec_all(2, "N1726 speed 186768 / 190 3/4 = 979", "979", lambda cc, t: cc / t, ["186768", (F(763, 4), 0)], "HD")
    chk("N1726 979 + 109 = 1088", 979 + 109, 1088)
    prec_all(2, "N1726 1088 x 21/20 = 1142", "1142", lambda a: a * F(21, 20), ["1088"], None)
    chk("N1726 1142 / 979 = 1.1665", F(1142, 979), F(11665, 10000), F(1, 10000))
    # 1687, p. 370 (IMG): air : mercury 1 : 11617 = 850 x 13 2/3; 30 inches; 348500 inches printed
    prec_all(2, "N1687 850 x 13 2/3 = 11617", "11617", lambda a, b: a * b, ["850", (F(41, 3), 0)], None)
    prec_all(2, "N1687 A = 30 x 11617 = 348500 (print)", "348500", lambda a: 30 * a, ["11617"], None)
    prec_all(2, "N1687 A / 12 = 29042 feet", "29042", lambda a: a / 12, ["348500"], None)
    prec_all(2, "N1687 circumference 2 pi 29042 = 182476", "182476", c, ["29042"], None)
    # the print has 188 4/7 (not 188.6): the divisor is the exact fraction 1320/7 (corrected at assembly)
    prec_all(2, "N1687 speed 182476 / 188 4/7 = 968", "968",
             lambda cc, t: cc / t, ["182476", (F(1320, 7), 0)], None)
    # the Academie 1738 (memoir, pp. 133-135 and 141, IMG for 134, 135, 141)
    prec_all(2, "A1738 14 March 11756 toises / 68 s = 173", "173", lambda d, t: d / t, ["11756", "68"], None)
    prec_all(2, "A1738 16 March 11756 / 68 1/4 = 172 toises 1 pied 1/2 = 172.25", "172.25",
             lambda d, t: d / t, ["11756", (F(273, 4), 0)], None)
    prec_all(2, "A1738 Montlhery to Montmartre 14636 / 84 1/2 = 173", "173", lambda d, t: d / t, ["14636", (F(169, 2), 0)], None)
    chk("A1738 173 toises x 6 = 1038 pieds de roi", 173 * 6, 1038)
    chk("A1738 du Hamel 180 toises x 6 = 1080 pieds", 180 * 6, 1080)
    prec_all(2, "A1738 1142 x 811/864 = 1072 pieds", "1072", lambda a: a * F(811, 864), ["1142"], None)
    chk("A1738 1072 - 1038 = 34 pieds", 1072 - 1038, 34)
    chk("A1738 barometer 27 p 11 l minus 27 p 2 1/4 l = 8 3/4 lignes", (27 * 12 + 11) - (27 * 12 + F(9, 4)), F(35, 4))
    # Arago 1822, p. 221 (IMG)
    prec_all(2, "Arago mean of 172.88 and 172.25 = 172.56", "172.56", lambda a, b: (a + b) / 2,
             [(F(11756, 68), 0), (F(689, 4), 0)], None)
    prec_all(2, "Arago 1738 data at +10 degrees 172.56 + 4 x 0.321 = 173.84", "173.84", lambda a, k: a + 4 * k, ["172.56", "0.321"], None)
    prec_all(2, "Arago 173.84 - 173.01 = 0.83 toise", "0.83", lambda a, b: a - b, ["173.84", "173.01"], None)
    # metres: [assumption] 1.949036 m per toise; the print gives only the pair 173,01 toises = 337,2 m (Arago p. 221)
    f = F("1.949036")
    lo, hi = F("337.15") / F("173.01"), F("337.25") / F("173.01")
    truth("A toise factor 1.949036 lies inside the factor range of the printed pair 173,01 toises = 337,2 m", lo < f < hi)
    prec_all(2, "Laplace 1816 173 toises = 337.18 m (factor an assumption)", "337.18", lambda t: t * f, [(173, 0)], None)
    prec_all(2, "Arago 173,01 toises = 337,2 m (factor an assumption)", "337.2", lambda t: t * f, ["173.01"], None)
    # Laplace 1816 against Newton 282.42 (p. 240): the gap of the two numbers that the chapter's question rests on
    chk("N-L 337.18 - 282.42 = 54.76 m/s", F("337.18") - F("282.42"), F("54.76"))
    chk("N-L 337.18 / 282.42 = 1.1939", F("337.18") / F("282.42"), F(11939, 10000), F(1, 10000))
    chk("N-L (337.18 - 282.42) / 337.18 = 0.1624", (F("337.18") - F("282.42")) / F("337.18"), F(1624, 10000), F(1, 10000))
    chk("N-L 6 x 5/4 = 7.5 (a Reaumur reading, an inference only)", 6 * F(5, 4), F(15, 2))
    # symbolic: the rule of Newton in the book's symbols (derivation of the model, Layer 2)
    p, rho, g, h = sp.symbols("p rho g h", positive=True)
    # isothermal Newton: v^2 = p / rho with p / rho = g h for a homogeneous atmosphere of height h
    truth("N rule: v = sqrt(g h) when p = rho g h", sp.simplify(sp.sqrt((rho * g * h) / rho) - sp.sqrt(g * h)) == 0)
    # Laplace's own form with eps = g/2: sqrt(2 h eps) = sqrt(g h)
    eps = g / 2
    truth("N rule in Laplace's letters: sqrt(2 h eps) = sqrt(g h) for eps = g / 2", sp.simplify(sp.sqrt(2 * h * eps) - sp.sqrt(g * h)) == 0)
    chk("eps = g / 2 with g = 9.80875: 4.904375", F("9.80875") / 2, F("4.904375"))
    # Layer 2 of Newton's rule: the linear wave equation of an elastic fluid with p = p(rho) (the book's derivation inside the model)
    x_, t_, e_, rho0 = sp.symbols("x t epsilon rho0", positive=True)
    r_ = sp.Function("r")(x_, t_)
    w_ = sp.Function("w")(x_, t_)
    c2 = sp.Function("c2")                      # c2(rho) = dp/drho
    rho_t = rho0 + e_ * r_
    u_t = e_ * w_
    cont = sp.diff(rho_t, t_) + sp.diff(rho_t * u_t, x_)
    mom = rho_t * (sp.diff(u_t, t_) + u_t * sp.diff(u_t, x_)) + c2(rho_t) * sp.diff(rho_t, x_)
    cont1 = sp.diff(cont, e_).subs(e_, 0)
    mom1 = sp.diff(mom, e_).subs(e_, 0)
    truth("Layer 2: order-one continuity r_t + rho0 w_x = 0", sp.simplify(cont1 - (sp.diff(r_, t_) + rho0 * sp.diff(w_, x_))) == 0)
    truth("Layer 2: order-one momentum rho0 w_t + c2(rho0) r_x = 0", sp.simplify(mom1 - (rho0 * sp.diff(w_, t_) + c2(rho0) * sp.diff(r_, x_))) == 0)
    wt = -c2(rho0) * sp.diff(r_, x_) / rho0     # w_t from the momentum equation
    rtt = -rho0 * sp.diff(wt, x_)               # r_tt = -rho0 w_xt, with w_xt = d/dx of w_t
    truth("Layer 2: r_tt = c2(rho0) r_xx, so v^2 = dp/drho; Newton's p = rho g h gives v^2 = g h", sp.simplify(rtt - c2(rho0) * sp.diff(r_, x_, 2)) == 0)



# ---------------------------------------------------------------------------------------------------------------------------
# section 3: episode 11.3, Biot 1802 (Journal de physique 55, pp. 173-182), Poisson 1808, Biot 1816
# ---------------------------------------------------------------------------------------------------------------------------
def sec3():
    beta = F("0.00375")
    # Biot 1802: Newton's speed 915 pieds; the observed 1038 pieds (1738) or 1080 pieds (du Hamel)
    prec_all(3, "Biot1802 k from 1038: (1038/915)^2 - 1 = 0,2869", "0.2869", lambda a, b: (a / b) ** 2 - 1, ["1038", "915"], None)
    prec_all(3, "Biot1802 k from 1080: (1080/915)^2 - 1 = 0,3922 (print)", "0.3922", lambda a, b: (a / b) ** 2 - 1, ["1080", "915"], None)
    chk("Biot1802 computed k from 1080 = 0,3932", (F(1080, 915)) ** 2 - 1, F("0.3932"), F(1, 10000))
    prec_all(3, "Biot1802 beta = 240 k = 68,856 (k = 0,2869)", "68.856", lambda n, k: n * k, [(240, 0), "0.2869"], None)
    prec_all(3, "Biot1802 beta = 240 k = 94,3 (k = 0,3922)", "94.3", lambda n, k: n * k, [(240, 0), "0.3922"], None)
    prec_all(3, "Biot1802 beta = 80 / 0,35 = 228", "228", lambda a, b: a / b, [(80, 0), "0.35"], None)
    prec_all(3, "Biot1802 k = 228 / 240 = 0,95", "0.95", lambda a, b: a / b, ["228", (240, 0)], None)
    prec_all(3, "Biot1802 915 sqrt(1,95) = 1277,73", "1277.73", lambda v, k: v * sq(k), ["915", "1.95"], None)
    # Poisson 1808 (14e cahier, pp. 360-363): g = 9m,7979; h = 0m,76; ratio 10475,68
    prec_all(3, "Poisson1808 sqrt(g h ratio) = 279,296 (the print has 279,395)", "279.296", lambda g, h, r: sq(g * h * r), ["9.7979", "0.76", "10475.68"], None)
    prec_all(3, "Poisson1808 as printed 279,395", "279.395", lambda g, h, r: sq(g * h * r), ["9.7979", "0.76", "10475.68"], None)
    prec_all(3, "Poisson1808 282,42 = 279,296 sqrt(1 + 6 x 0,00375)", "282.42", lambda v, b: v * sq(1 + 6 * b), ["279.296", "0.00375"], None)
    prec_all(3, "Poisson1808 k = (337,18 / 282,42)^2 - 1 = 0,4254", "0.4254", lambda a, b: (a / b) ** 2 - 1, ["337.18", "282.42"], None)
    prec_all(3, "Poisson1808 m = 0,4254 (1 + 6 x 0,00375) / 0,00375 = 115,99", "115.99",
             lambda k, b: k * (1 + 6 * b) / b, ["0.4254", "0.00375"], None)
    prec_all(3, "Poisson1808 sqrt(1 + 30 x 0,00375) - 1 = 1/16 = 0,0625", "0.0625", lambda b: sq(1 + 30 * b) - 1, ["0.00375"], None)
    prec_all(3, "Poisson1808 (337,18 / 282,42) - 1 = 'un cinquieme' 0,2", "0.2", lambda a, b: a / b - 1, ["337.18", "282.42"], None)
    # Biot 1816 (Traite de physique, tome 2, pp. 15-22): 10463, g 9,8088, h 0,76
    prec_all(3, "Biot1816 sqrt(10463 x 0,76 x 9,8088) = 279,29 (print) against 279,282", "279.29",
             lambda r, h, g: sq(r * h * g), ["10463", "0.76", "9.8088"], None)
    prec_all(3, "Biot1816 279,29 sqrt(1 + 6 x 0,00375) = 282,42", "282.42", lambda v, b: v * sq(1 + 6 * b), ["279.29", "0.00375"], None)
    prec_all(3, "Biot1816 (337,18 - 282,42) / 337,18 = 0,162 'moindre de 1/6'", "0.162", lambda a, b: (a - b) / a, ["337.18", "282.42"], None)
    prec_all(3, "Biot1816 a = 0,4254 (1 + 6 x 0,00375) / 0,00375 = 115,99", "115.99", lambda k, b: k * (1 + 6 * b) / b, ["0.4254", "0.00375"], None)
    chk("Biot1816 1/116 against 1/115.99", F(1, 116), F(1, 11599) * 100, F(1, 100000))
    prec_all(3, "Biot1816 282,42 - 279,29 = 3,13", "3.13", lambda a, b: a - b, ["282.42", "279.29"], None)
    prec_all(3, "Biot1816 3,13 x 337,18 / 282,42 = 3,74", "3.74", lambda a, b, c: a * b / c, ["3.13", "337.18", "282.42"], None)
    prec_all(3, "Biot1816 337,18 - 3,74 = 333,44", "333.44", lambda a, b: a - b, ["337.18", "3.74"], None)
    # the numbers of 1802 and of 1808 side by side: 1 + k
    chk("Biot1802 1 + k = 1.2869 and Poisson1808 1 + k = 1.4254", (F("0.2869") + 1, F("0.4254") + 1), (F("1.2869"), F("1.4254")))
    # symbolic: Biot's linearisation (p. 179-180) and Poisson's relation k(1823) = 1 + k(1808)
    s, k, g, n, H = sp.symbols("s k g n H", positive=True)
    eps = (1 + k * s) * g * n * H * (1 + s)
    lin = sp.series(eps, s, 0, 2).removeO()
    truth("Biot1802 eps linear in s: g n H (1 + (1 + k) s)", sp.simplify(lin - g * n * H * (1 + (1 + k) * s)) == 0)
    truth("Biot1802 (d eps / ds) at s = 0 over Delta(0) = g n H (1 + k)", sp.simplify(sp.diff(eps, s).subs(s, 0) - g * n * H * (1 + k)) == 0)
    al, th, m, gam, om = sp.symbols("alpha theta m gamma omega", positive=True)
    k1808 = al * m / (1 + al * th)
    k1823 = 1 + al * om / ((1 + al * th) * gam)
    truth("Poisson k(1823) = 1 + k(1808) with omega = m gamma", sp.simplify(k1823.subs(om, m * gam) - (1 + k1808)) == 0)
    truth("Poisson1808 linearised pressure: dp/dgamma = g h (1 + c m / (1 + c theta))",
          sp.simplify(sp.diff((g * H * (1 + gam) * (1 + (th + m * gam) * al) / (1 + th * al)), gam).subs(gam, 0) - g * H * (1 + al * m / (1 + al * th))) == 0)
    # the three limits of the order of printing: 1802 (fructidor an X, 19 Aug - 17 Sept), 17 Aug 1807 (read), 1816 (Biot's Traite)
    truth("Biot 1802 precedes Poisson's reading by 5 years less 2 days", days(date(1802, 9, 17), date(1807, 8, 17)) == 1795)


# ---------------------------------------------------------------------------------------------------------------------------
# section 4: episode 11.4, the prize question of Mon 7 Jan 1811; Delaroche and Berard (Annales de chimie 85, 31 Jan. 1813)
# ---------------------------------------------------------------------------------------------------------------------------
def _sec3_more():
    chk("Poisson1808 the printed 279,395 would give 279.395 sqrt(1 + 6 x 0,00375) = 282.52, not the printed 282,42",
        F("279.395") * sq(1 + 6 * F("0.00375")), F("282.52"), F(1, 200))
    chk("Poisson1808 the printed 279,395 minus the computed 279.296 = 0.099", F("279.395") - F("279.2958"), F("0.099"), F(1, 500))


def sec4():
    chk("DB the divisor 15.734 = mean of the two air observations 15.644 and 15.824", (D("15.644") + D("15.824")) / 2, F("15.734"))
    prec_all(4, "DB air per weight: mean of 0.2498, 0.2813, 0.2697 = 0.2669", "0.2669", lambda a, b, c: (a + b + c) / 3, ["0.2498", "0.2813", "0.2697"], None)
    chk("DB the three values span 12.6 per cent of the smallest", (D("0.2813") - D("0.2498")) / D("0.2498") * 100, F(126, 10), F(1, 20))
    prec_all(4, "DB pressure ratio 1.0058 / 0.7405 = 1.3583", "1.3583", lambda a, b: a / b, ["1.0058", "0.7405"], None)
    prec_all(4, "DB specific heat ratio of the two pressures (1.2127 + 1.2665) / 2 = 1.2396", "1.2396", lambda a, b: (a + b) / 2, ["1.2127", "1.2665"], None)
    prec_all(4, "DB (1.36 - 1) / (1.24 - 1) = 3/2 (Laplace 1816)", "1.5", lambda a, b: (a - 1) / (b - 1), ["1.36", "1.24"], None)
    # per equal volume, air = 1 (pp. 116-117): mean of table values at 0.76 m
    mean = {"air": ("15.644", "15.824"), "hydrogen": ("14.388", "14.040"), "carbonic acid": ("19.798", "19.801"), "oxygen": ("15.281", "15.449")}
    mm = {}
    for g, (a, b) in mean.items():
        mm[g] = (D(a) + D(b)) / 2
    chk("DB mean air 15.734", mm["air"], F("15.734"))
    chk("DB mean hydrogen 14.214", mm["hydrogen"], F("14.214"))
    chk("DB mean carbonic acid 19.7995", mm["carbonic acid"], F("19.7995"))
    chk("DB mean oxygen 15.365", mm["oxygen"], F("15.365"))
    prec_all(4, "DB per volume hydrogen 14.214 / 15.734 = 0.9033", "0.9033", lambda a, b: a / b, ["14.214", "15.734"], None)
    prec_all(4, "DB per volume carbonic acid 19.8 / 15.734 = 1.2583", "1.2583", lambda a, b: a / b, ["19.8", "15.734"], None)
    prec_all(4, "DB per volume oxygen 15.365 / 15.734 = 0.9765", "0.9765", lambda a, b: a / b, ["15.365", "15.734"], None)
    prec_all(4, "DB per volume nitrous oxide 21.246 / 15.734 = 1.3503", "1.3503", lambda a, b: a / b, ["21.246", "15.734"], None)
    prec_all(4, "DB per volume olefiant gas 24.435 / 15.734 = 1.5530", "1.5530", lambda a, b: a / b, ["24.435", "15.734"], None)
    prec_all(4, "DB per volume carbonic oxide 16.27 / 15.734 = 1.034", "1.034", lambda a, b: a / b, ["16.27", "15.734"], None)
    # the first table: air 1 col 11 printed 15.644 against 15.695 computed (a real flag of the print; inputs not repeated here)
    chk("DB air 1, column 11: printed 15.644, computed 15.695 (difference 0.051)", D("15.695") - D("15.644"), F("0.051"))
    # symbolic: the mixing rule behind Gay-Lussac 1812 and the water-equivalent behind a calorimeter
    c1, c2, T1, T2, Tm = sp.symbols("c1 c2 T1 T2 Tm")
    sol = sp.solve(sp.Eq(c1 * (T1 - Tm), c2 * (Tm - T2)), c1)[0]
    truth("mixing of equal volumes: c1 / c2 = (Tm - T2) / (T1 - Tm)", sp.simplify(sol / c2 - (Tm - T2) / (T1 - Tm)) == 0)
    # dates (section 0 holds the intervals): the cahier of 31 Jan. 1813 and the prize question
    truth("prize question 7 Jan 1811 is 755 days before 31 Jan 1813", days(date(1811, 1, 7), date(1813, 1, 31)) == 755)
    truth("the memoir of Clement and Desormes (Sept 1812) is after the deposit of 3 Feb 1812 by 211 days at 1 Sept",
          days(date(1812, 2, 3), date(1812, 9, 1)) == 211)



# ---------------------------------------------------------------------------------------------------------------------------
# section 5: episode 11.5, Laplace 25 Nov. and 23 Dec. 1816 (Annales de chimie et de physique 3, pp. 162-166 and 238-241)
# ---------------------------------------------------------------------------------------------------------------------------
def sec5():
    prec_all(5, "L1816 282,42 sqrt(3/2) = 345,89 (the print has 345,35)", "345.35", lambda v, r: v * sq(r), ["282.42", (F(3, 2), 0)], None)
    chk("L1816 282,42 sqrt(3/2) = 345.8924", F("282.42") * sq(F(3, 2)), F("345.8924"), F(1, 10000))
    chk("L1816 345,35 / 282,42 = 1.2228 and its square 1.4952", ((F("345.35") / F("282.42")), (F("345.35") / F("282.42")) ** 2),
        (F("1.2228"), F("1.4952")), F(1, 1000))
    prec_all(5, "L1816 (337,18 / 282,42)^2 = 1,4254", "1.4254", lambda a, b: (a / b) ** 2, ["337.18", "282.42"], None)
    prec_all(5, "L1816 282,42 sqrt(1,4254) = 337,18", "337.18", lambda v, r: v * sq(r), ["282.42", "1.4254"], None)
    chk("L1816 345,35 - 337,18 = 8.17 (print) and 345.8924 - 337.18 = 8.7124 (computed)",
        (F("345.35") - F("337.18"), F("345.8924") - F("337.18")), (F("8.17"), F("8.7124")))
    chk("L1816 the printed gap to the computed gap: 0.5424", F("345.8924") - F("345.35"), F("0.5424"))
    chk("L1816 sqrt(3/2) - 1 = 22.5 per cent", (sq(F(3, 2)) - 1) * 100, F("22.47"), F(1, 100))
    chk("L1816 sqrt(1.4254) - 1 = 19.4 per cent", (sq(F("1.4254")) - 1) * 100, F("19.39"), F(1, 100))
    chk("L1823 sqrt(1,354) - 1 = 16.4 per cent", (sq(F("1.354")) - 1) * 100, F("16.36"), F(1, 100))
    chk("L1823 sqrt(1,37244) - 1 = 17.15 per cent", (sq(F("1.37244")) - 1) * 100, F("17.15"), F(1, 200))
    chk("L1822 sqrt(1,3748) - 1 = 17.25 per cent", (sq(F("1.3748")) - 1) * 100, F("17.25"), F(1, 200))
    chk("L1816 heat released on recompression (r - 1) / r = 1/3 for r = 3/2", (F(3, 2) - 1) / F(3, 2), F(1, 3))
    # water, pp. 165-166 and 241 (millionths; g = 9m,8088; atmosphere 10,325 m of water)
    prec_all(5, "L1816 linear compression 42,5 / 3 = 14,17 (the print has 14,5)", "14.5", lambda a: a / 3, ["42.5"], None)
    prec_all(5, "L1816 shortening 14,5 / 10,325 = 1,4044 millionths", "1.4044", lambda a, b: a / b, ["14.5", "10.325"], None)
    prec_all(5, "L1816 speed in rain water sqrt(g / 1,4044e-6) = 2642,8", "2642.8", lambda g, s: sq(g * 10 ** 6 / s), ["9.8088", "1.4044"], None)
    prec_all(5, "L1816 rain water / sqrt 3 = 1525,8", "1525.8", lambda v: v / sq(3), ["2642.8"], None)
    chk("L1816 1525,8 / 337,18 = 4.525 ('four and a half times' the speed in air)", F("1525.8") / F("337.18"), F("4.525"), F(1, 1000))
    # symbolic: Newton's rule gives sqrt(p / rho); adiabatic law p ~ rho^r gives sqrt(r p / rho); the ratio of the two is sqrt(r)
    p, rho, r, C = sp.symbols("p rho r C", positive=True)
    pa = C * rho ** r
    v2 = sp.diff(pa, rho)
    truth("Layer 2: dp/drho = r p / rho on p = C rho^r", sp.simplify(v2 - r * pa / rho) == 0)
    truth("Layer 2: v / v_N = sqrt(r)", sp.simplify(sp.sqrt(v2 / (pa / rho)) - sp.sqrt(r)) == 0)


# ---------------------------------------------------------------------------------------------------------------------------
# section 6: episode 11.6, Desormes and Clement (Journal de physique 89, Nov. 1819, pp. 321-346)
# ---------------------------------------------------------------------------------------------------------------------------
def sec6():
    V, Pb, a, b = "28.40", "766.5", "13.81", "3.611"
    prec_all(6, "CD pressure inside before: 766,5 - 13,81 = 752,69", "752.69", lambda p, d: p - d, [Pb, a], None)
    prec_all(6, "CD volume of the air left at atmospheric pressure 28,40 x 752,69 / 766,5 = 27,888", "27.888",
             lambda v, p, d: v * (p - d) / p, [V, Pb, a], None)
    prec_all(6, "CD the next printed line has 27,880", "27.880", lambda v, p, d: v * (p - d) / p, [V, Pb, a], None)
    prec_all(6, "CD pressure inside after: 766,5 - 3,611 = 762,889 (print 762,88)", "762.88", lambda p, d: p - d, [Pb, b], None)
    prec_all(6, "CD volume at atmospheric pressure after 28,40 x 762,889 / 766,5 = 28,26", "28.26",
             lambda v, p, d: v * (p - d) / p, [V, Pb, b], None)
    prec_all(6, "CD air that entered 0,377 litre", "0.377",
             lambda v, p, d1, d2: v * (p - d2) / p - v * (p - d1) / p, [V, Pb, a, b], None)
    T0 = 1 / D("0.00375")
    chk("CD 1 / 0,00375 = 266.667 (print 266,66 on p. 345)", T0, F(800, 3))
    prec_all(6, "CD excess temperature 3,611 / 762,889 x (266,67 + 12,5) = 1,3212",
             "1.3212", lambda d, p, b0, t: d / (p - d) * (1 / b0 + t), [b, Pb, "0.00375", "12.5"], None)
    prec_all(6, "CD 1,3212 x 28,40 / 0,377 = 99", "99", lambda x, v, w: x * v / w, ["1.3212", V, "0.377"], None)
    prec_all(6, "CD 1,3212 x 75 = 99", "99", lambda x, n: x * n, ["1.3212", (75, 0)], None)
    prec_all(6, "CD loss correction 99 + 99/8 = 111,375 (print 110,4)", "110.4", lambda x: x + x / 8, ["99"], None)
    prec_all(6, "CD carbonic acid correction 77,50 + 77,50/2 = 116,25 (print 116,23)", "116.23", lambda x: x + x / 2, ["77.50"], None)
    prec_all(6, "CD mean of 116,25 and 111,375 = 113,81 (print 113,62)", "113.62", lambda x, y: (x + y) / 2, ["116.25", "111.375"], None)
    prec_all(6, "CD mean of 116,25 and 110,4 = 113,33 (print 113,62)", "113.62", lambda x, y: (x + y) / 2, ["116.25", "110.4"], None)
    prec_all(6, "CD first method 112 x 1000 / 400 = 280", "280", lambda x: x * 1000 / 400, ["112"], None)
    chk("CD 280 - 12,5 = 267,5", F(280) - F("12.5"), F("267.5"))
    chk("CD second method 1 / 0,00375 = 266.67 (print 266,66)", T0, F("266.66"), F(1, 100))
    prec_all(6, "CD 102 x 80 / 30,24 = 269,8", "269.8", lambda x, y, z: x * y / z, ["102", "80", "30.24"], None)
    # the ratio that Laplace draws from the two readings
    prec_all(6, "CD Laplace ratio 13,81 / (13,81 - 3,611) = 1,354", "1.354", lambda x, y: x / (x - y), [a, b], None)
    chk("CD 13,81 - 3,611 = 10,199", D(a) - D(b), F("10.199"))
    chk("CD unrounded ratio 1.35405", D(a) / (D(a) - D(b)), F("1.35405"), F(1, 100000))
    # the three forms of the ratio of the specific heats from two pressure readings, in the book's reading (ideal gas; Layer 2)
    Pn = D(Pb)
    P1, P2 = Pn - D(a), Pn - D(b)          # inside before; inside after (rarefied first, then re-warmed)
    k_laplace = D(a) / (D(a) - D(b))
    k_poisson = 1 + (Pn - P2) * P1 / ((P2 - P1) * P2)
    k_exact = F(math.log(float(Pn / P1)) / math.log(float(P2 / P1)))
    chk("CD Laplace 1.3541, Poisson's finite form 1.3492, the exact adiabatic form 1.3509",
        (k_laplace, k_poisson, k_exact), (F("1.35405"), F("1.3492"), F("1.3509")), F(1, 5000))
    prec_all(6, "CD Poisson's finite form = 1,3492 (print p. 10)", "1.3492", lambda P, d1, d2: 1 + d2 * (P - d1) / (((P - d2) - (P - d1)) * (P - d2)),
             ["766.5", "13.81", "3.611"], None)
    # GL and Welter, compression: 16,3644 and 4,4409 mm above 757 mm
    ga, gb, g0 = D("16.3644"), D("4.4409"), D("757")
    chk("GLW ratio 16,3644 / (16,3644 - 4,4409) = 1.37245", ga / (ga - gb), F("1.37245"), F(1, 100000))
    prec_all(6, "GLW ratio printed 1,37244", "1.37244", lambda x, y: x / (x - y), ["16.3644", "4.4409"], None)
    # corrected at assembly: the compression pair P = 757, P' = 757 + 16.3644, P'' = 757 + 4.4409 gives 1.37828 (the frame had 1.3666, which does not reproduce)
    chk("GLW the finite form of Poisson on the compression pair = 1.37828 (a comparison by this book; no print)",
        1 + (g0 - (g0 + gb)) * (g0 + ga) / (((g0 + gb) - (g0 + ga)) * (g0 + gb)), F("1.37828"), F(1, 50000))
    # symbolic, Layer 2: air let in suddenly (adiabatic compression of the part inside), then cooling at constant volume
    P, Pp, Ppp, r, T, T1 = sp.symbols("P Pp Ppp r T T1", positive=True)
    # inside gas at T and Pp is compressed adiabatically to P: T1 = T (P/Pp)^((r-1)/r); then cools at constant volume to T: Ppp = P T / T1
    Ppp_expr = P * T / (T * (P / Pp) ** ((r - 1) / r))
    truth("Layer 2: P'' = P (P'/P)^((r-1)/r)", sp.simplify(Ppp_expr - P * (Pp / P) ** ((r - 1) / r)) == 0)
    r_sol = sp.solve(sp.Eq(sp.log(Ppp / P), ((r - 1) / r) * sp.log(Pp / P)), r)[0]
    truth("Layer 2: r = ln(P/P') / ln(P''/P')", sp.simplify(r_sol - sp.log(P / Pp) / sp.log(Ppp / Pp)) == 0 or
          sp.simplify(sp.expand_log(r_sol - sp.log(P / Pp) / sp.log(Ppp / Pp), force=True)) == 0)
    # first order in the excesses: r -> a / (a - b) with a = P - P', b = P - P'' (Laplace's form); the limit
    a_, b_, eps_ = sp.symbols("a b epsilon", positive=True)
    Pn_ = sp.Symbol("Pn", positive=True)
    rr = sp.log(Pn_ / (Pn_ - eps_ * a_)) / sp.log((Pn_ - eps_ * b_) / (Pn_ - eps_ * a_))
    lim = sp.limit(rr, eps_, 0)
    truth("Layer 2: the limit of the exact form for small excesses is a / (a - b)", sp.simplify(lim - a_ / (a_ - b_)) == 0)



# ---------------------------------------------------------------------------------------------------------------------------
# section 7: episode 11.7, the Bureau des longitudes, Fri 21 and Sat 22 June 1822 (Arago, Annales 20, pp. 210-223) and Laplace's note (pp. 266-268)
# ---------------------------------------------------------------------------------------------------------------------------
def sec7():
    prec_all(7, "B 9549,6 / 54,6 = 174,90 toises", "174.90", lambda d, t: d / t, ["9549.6", "54.6"], None)
    prec_all(7, "B error of 2 toises on the distance: 2 / 54,6 = 0,04 toise", "0.04", lambda e, t: e / t, [(2, 0), "54.6"], None)
    prec_all(7, "B 0,2 s on 54,6 s changes the speed by 0,64 toise", "0.64", lambda d, t, e: (d / t) * e / t, ["9549.6", "54.6", "0.2"], None)
    prec_all(7, "B reduction to +10 degrees 174,90 - 0,321 (15,9 - 10) = 173,01", "173.01",
             lambda v, c, t, t0: v - c * (t - t0), ["174.90", "0.321", "15.9", (10, 0)], None)
    chk("B the printed 15.9 is not the inversion 15.89 of the copy script: 173.006 computed", D("174.90") - D("0.321") * (D("15.9") - 10), F("173.006"), F(1, 1000))
    prec_all(7, "B mean of the two stations (54,43 + 54,81) / 2 = 54,6", "54.6", lambda x, y: (x + y) / 2, ["54.43", "54.81"], None)
    prec_all(7, "B 22 June, 2-livre shots: mean of six row means = 53,72",
             "53.72", lambda *x: sum(x) / 6, ["53.7", "53.9", "53.7", "53.6", "53.7", "53.7"], None)
    prec_all(7, "B 22 June, 3-livre shots: mean of five row means = 53,78", "53.78", lambda *x: sum(x) / 5, ["53.9", "53.8", "53.8", "53.6", "53.8"], None)
    chk("B 2-livre against 3-livre: 0.11 per cent apart", abs(D("53.78") - D("53.72")) / D("53.75") * 100, F("0.11"), F(1, 100))
    prec_all(7, "B 172,56 toises + 4 x 0,321 = 173,84", "173.84", lambda a, k: a + 4 * k, ["172.56", "0.321"], None)
    prec_all(7, "B 173,84 - 173,01 = 0,83 toise", "0.83", lambda a, b: a - b, ["173.84", "173.01"], None)
    f = F("1.949036")                                               # [assumption], see section 2
    prec_all(7, "B 174,901 toises at 1,949036 = 340,889 m (Laplace 1823, p. 126)", "340.889", lambda t: t * f, [(F(95496, 546), 0)], None)
    # Laplace 1822, pp. 266-268
    prec_all(7, "L1822 Newton at 0 degrees sqrt(g h D) = 279,331", "279.331", lambda g, h, d: sq(g * h * d), ["9.80875", "0.76", "10466.82"], None)
    prec_all(7, "L1822 279,331 sqrt(1 + 16 x 0,00375) = 287,59", "287.59", lambda v, b: v * sq(1 + 16 * b), ["279.331", "0.00375"], None)
    prec_all(7, "L1822 340,9 - 287,59 = 53,3", "53.3", lambda a, b: a - b, ["340.9", "287.59"], None)
    prec_all(7, "L1822 287,59 sqrt(1,3748) = 337,202", "337.202", lambda v, r: v * sq(r), ["287.59", "1.3748"], None)
    prec_all(7, "L1822 337,202 + 0,574 = 337,776", "337.776", lambda a, b: a + b, ["337.202", "0.574"], None)
    prec_all(7, "L1822 340,9 - 337,776 = 3,1", "3.1", lambda a, b: a - b, ["340.9", "337.776"], None)
    chk("L1822 the extreme results within 1/136 of 1,3748: 0.0101, so 1.3647 to 1.3849", (F("1.3748") / 136, F("1.3748") - F("1.3748") / 136, F("1.3748") + F("1.3748") / 136),
        (F("0.0101"), F("1.3647"), F("1.3849")), F(1, 10000))
    chk("L1822 'not varied by a sixteenth': 1.3748 / 16 = 0.0859", F("1.3748") / 16, F("0.0859"), F(1, 10000))
    chk("L1822 the gap 3.124 as a part of 340.9 = 0.92 per cent (not 1/136)", F("3.124") / F("340.9") * 100, F("0.92"), F(1, 100))
    chk("L1822 1/136 of 340.9 = 2.5 m (not the gap)", F("340.9") / 136, F("2.507"), F(1, 1000))
    chk("L1822 the pressure range 142 to 2300 mm and the temperature range -20 to 40 degrees", (2300 / F(760), 142 / F(760)), (F("3.026"), F("0.187")), F(1, 1000))
    # the Newton value of the Bureau at 15.9 degrees and the ratio, as the sheet of 1823 has them
    prec_all(7, "L1823 279,331 sqrt(1 + 15,9 x 0,00375) sqrt(1,3748) = 337,144", "337.144",
             lambda v, b, t, r: v * sq(1 + t * b) * sq(r), ["279.331", "0.00375", "15.9", "1.3748"], None)
    # symbolic: the temperature factor of Newton's speed (a gas that expands by beta per degree): v(t) = v(0) sqrt(1 + beta t)
    rho0, rho_t, b, t, p, g = sp.symbols("rho0 rho_t beta t p g", positive=True)
    v0 = sp.sqrt(p / rho0)
    vt = sp.sqrt(p / (rho0 / (1 + b * t)))
    truth("Newton at a pressure p: v(t) = v(0) sqrt(1 + beta t) when the density falls as 1/(1 + beta t)", sp.simplify(vt - v0 * sp.sqrt(1 + b * t)) == 0)


# ---------------------------------------------------------------------------------------------------------------------------
# section 8: episode 11.8, the sheet "AVRIL 1823" (livre XII, chap. III, no. 7, pp. 119-128) and Poisson 1823 (Annales 23, pp. 5-16)
# ---------------------------------------------------------------------------------------------------------------------------
def sec8():
    # Layer 1, p. 121: i = 0 would give sqrt(2) x Newton
    prec_all(8, "L1823 sqrt(2) x 283,4 = 400,78 (print 400,4)", "400.4", lambda v: sq(2) * v, ["283.4"], None)
    chk("L1823 400,4 / sqrt(2) = 283.13 (the Newton value that gives 400,4)", F("400.4") / sq(2), F("283.13"), F(1, 100))
    chk("L1823 337,2 / 283,4 = 1.1898 and its square 1.4157", (F("337.2") / F("283.4"), (F("337.2") / F("283.4")) ** 2), (F("1.1898"), F("1.4157")), F(1, 1000))
    chk("L1823 337,2 - 283,4 = 53.8 m, 16.0 per cent of 337,2, 'un sixieme' = 16.7 per cent", (F("337.2") - F("283.4"), (F("337.2") - F("283.4")) / F("337.2") * 100),
        (F("53.8"), F("15.95")), F(1, 100))
    # Clement and Desormes, pp. 123-125 (see section 6 for the data)
    prec_all(8, "L1823 13,81 - 3,611 = 10,199", "10.199", lambda x, y: x - y, ["13.81", "3.611"], None)
    prec_all(8, "L1823 286,1 sqrt(1,354) = 332,9", "332.9", lambda v, r: v * sq(r), ["286.1", "1.354"], None)
    prec_all(8, "L1823 337,2 x (286,1 / 283,4 - 1) = 3,2", "3.2", lambda v, a, b: v * (a / b - 1), ["337.2", "286.1", "283.4"], None)
    prec_all(8, "L1823 337,2 + 3,2 = 340,4", "340.4", lambda a, b: a + b, ["337.2", "3.2"], None)
    prec_all(8, "L1823 340,4 - 332,9 = 7,5", "7.5", lambda a, b: a - b, ["340.4", "332.9"], None)
    # Gay-Lussac and Welter, p. 126
    prec_all(8, "L1823 286,1 sqrt(1,37244) = 335,2", "335.2", lambda v, r: v * sq(r), ["286.1", "1.37244"], None)
    prec_all(8, "L1823 340,4 - 335,2 = 5,2", "5.2", lambda a, b: a - b, ["340.4", "335.2"], None)
    chk("L1823 7,5 - 5,2 = 2,3: the theory is brought nearer by 2,3 m", F("7.5") - F("5.2"), F("2.3"))
    chk("L1823 1,37244 - 1,354 = 0.01844, 1.36 per cent of 1,354", (F("1.37244") - F("1.354"), (F("1.37244") - F("1.354")) / F("1.354") * 100), (F("0.01844"), F("1.362")), F(1, 1000))
    # the Bureau's experiment, pp. 126-127
    prec_all(8, "L1823 337,144 + 0,571 = 337,715", "337.715", lambda a, b: a + b, ["337.144", "0.571"], None)
    prec_all(8, "L1823 340,889 - 337,715 = 3,174", "3.174", lambda a, b: a - b, ["340.889", "337.715"], None)
    chk("L1823 3,174 / 340,889 = 0.93 per cent", F("3.174") / F("340.889") * 100, F("0.931"), F(1, 1000))
    # the ratio that the Bureau's speed would need, by the book's reading of the sheet: (340.889 - 0.571) / (Newton's speed at 15.9 degrees), squared
    vn159 = F("279.331") * sq(1 + F("15.9") * F("0.00375"))
    need = ((F("340.889") - F("0.571")) / vn159) ** 2
    need_nohyg = (F("340.889") / vn159) ** 2
    chk("L1823 the ratio that closes the gap, by this book: 1.4008 with the hygrometric term taken off, 1.4055 without it", (need, need_nohyg), (F("1.4008"), F("1.4055")), F(1, 2000))
    chk("L1823 1.4008 is 1.89 per cent above 1,3748", (need / F("1.3748") - 1) * 100, F("1.89"), F(1, 50))
    chk("P1823 8.92 / 340.89 = 2.62 per cent; 3.174 / 8.92 = 0.356", (F("8.92") / F("340.89") * 100, F("3.174") / F("8.92")), (F("2.62"), F("0.356")), F(1, 200))
    chk("Arago 0.83 toise x 1.949036 = 1.618 m/s (an assumption times a print)", F("0.83") * F("1.949036"), F("1.618"), F(1, 1000))
    chk("CD the three forms of the ratio: 1.35405 - 1.34932 = 0.0047", F("1.35405") - F("1.34932"), F("0.0047"), F(1, 10000))
    chk("L1823 340,889 - 337,144 = 3.745 (before the hygrometric term)", F("340.889") - F("337.144"), F("3.745"))
    base159 = F("279.331") * sq(1 + F("15.9") * F("0.00375"))
    chk("L1823 the ratio 1,3750 (p. 97) gives 337.168 against 337,144 (1,3748): 0.024 m", (base159 * sq(F("1.3750")), base159 * sq(F("1.3750")) - F("337.144")),
        (F("337.168"), F("0.024")), F(1, 1000))
    chk("L1823 p. 127: 144 mm is 1/5.3 of an atmosphere; 1460 mm is 1.92 atmospheres; 760 / 20 = 38 mm", (F(760, 144), F(1460, 760), F(760, 20)),
        (F("5.28"), F("1.92"), 38), F(1, 100))
    chk("L1823 Gap of the sheet in the Newton factor: 337,715 / 337,144 = 1.0017", F("337.715") / F("337.144"), F("1.0017"), F(1, 10000))
    # Poisson 1823 (Annales 23, p. 10)
    P0, d1, d2 = D("0.7665"), D("0.01381"), D("0.00361")
    P1, P2 = P0 - d1, P0 - d2
    prec_all(8, "P1823 k = 1 + (P - P'') P' / ((P'' - P') P'') = 1,3492", "1.3492", lambda P, a, b: 1 + b * (P - a) / (((P - b) - (P - a)) * (P - b)),
             ["0.7665", "0.01381", "0.00361"], None)
    prec_all(8, "P1823 gamma = (P'' - P') / P' = 0,01355", "0.01355", lambda P, a, b: ((P - b) - (P - a)) / (P - a), ["0.7665", "0.01381", "0.00361"], None)
    alpha = D("0.00375")
    prec_all(8, "P1823 omega = (k - 1)(1 + alpha theta) gamma / alpha = 1,321", "1.321",
             lambda k, al, th, g: (k - 1) * (1 + al * th) * g / al, ["1.3492", "0.00375", "12.5", "0.01355"], None)
    prec_all(8, "P1823 a = sqrt(k h g / D) = 331,97", "331.97", lambda k, hd, g: sq(k * hd * g), ["1.3492", "8327.66", "9.8087"], None)
    prec_all(8, "P1823 340,89 - 331,97 = 8,92", "8.92", lambda a, b: a - b, ["340.89", "331.97"], None)
    prec_all(8, "P1823 8,92 - 2,69 = 6,23", "6.23", lambda a, b: a - b, ["8.92", "2.69"], None)
    prec_all(8, "P1823 1 / 0,00375 = 266,7", "266.7", lambda al: 1 / al, ["0.00375"], None)
    prec_all(8, "P1823 omega from the observed speed less 2,69 = 1,513", "1.513",
             lambda v, c, hd, g, al, th, gm: ((v - c) ** 2 / (hd * g) - 1) * (1 + al * th) * gm / al,
             ["340.89", "2.69", "8327.66", "9.8087", "0.00375", "12.5", "0.01355"], None)
    chk("P1823 1,513 - 1,321 = 0,192", F("1.513") - F("1.321"), F("0.192"))
    chk("P1823 h/D = 0.76 x 10466,82 x (1 + 0,00375 x 12,5) = 8327.6 (an inference; the page does not print the product)",
        F("0.76") * F("10466.82") * (1 + F("0.00375") * F("12.5")), F("8327.66"), F(1, 20))
    chk("P1823 k(1823) = 1 + k(1808): 1,3492 against 1 + 0,4254 = 1,4254", (F("1.3492"), 1 + F("0.4254")), (F("1.3492"), F("1.4254")))
    chk("P1823 the rival's gap 8.92 m is 2.8 times the sheet's 3.174 m", F("8.92") / F("3.174"), F("2.81"), F(1, 100))
    chk("P1823 'reduced to half': 8.92 / 2 = 4.46 (the footnote of p. 10, no number printed by Laplace)", F("8.92") / 2, F("4.46"))
    # SymPy Layer 1 of Laplace's chain (pp. 119-123)
    rho, c, P, mu = sp.symbols("rho c P mu", positive=True)
    th = sp.Symbol("theta")
    VP, Vr = sp.symbols("V_P V_rho")
    dP_P, dr_r = sp.symbols("dP_over_P dr_over_r")
    sol = sp.solve(sp.Eq(dP_P * P * VP + dr_r * rho * Vr, 0), dP_P)[0]
    th_sol = sp.solve(sp.Eq(2 * (1 - th) * dr_r, sol), th)[0]
    truth("L1823 p. 122: 1 - theta = -(1/2) rho V_rho / (P V_P)", sp.simplify((1 - th_sol) + sp.Rational(1, 2) * rho * Vr / (P * VP)) == 0)
    gam = (-mu * rho * Vr) / (mu * P * VP)
    truth("L1823 p. 123: the ratio of the two heats = 2 (1 - theta)", sp.simplify(gam - 2 * (1 - th_sol)) == 0)
    h, eps = sp.symbols("h epsilon", positive=True)
    truth("L1823 p. 123: (v / v_N)^2 = 4 h eps (1 - theta) / (2 h eps) = the ratio of the two heats",
          sp.simplify(4 * h * eps * (1 - th_sol) / (2 * h * eps) - gam) == 0)
    truth("L1823 the case i = 0 (theta = 0): v = sqrt(2) v_N", sp.simplify(sp.sqrt(4 * h * eps) / sp.sqrt(2 * h * eps) - sp.sqrt(2)) == 0)
    # Layer 2 (the book's reading; ideal gas with constant specific heats; the first law and Mayer's relation are proved in chapter 15)
    T, R, cV, cP, V, p_, rho_ = sp.symbols("T R c_V c_P V p rho", positive=True)
    # dQ = c_V dT + p dV = 0 with p V = R T per unit mass: c_V dT = -p dV; dT/T = -(R/c_V) dV/V ; so T V^(R/c_V) = const; with r = c_P / c_V and c_P - c_V = R: R / c_V = r - 1
    r = sp.Symbol("r", positive=True)
    truth("Layer 2: (c_P - c_V) / c_V = r - 1 for r = c_P / c_V", sp.simplify((cP - cV) / cV - (cP / cV - 1)) == 0)
    Vf = sp.Function("Vf")
    t_ = sp.Symbol("t_")
    Tf = sp.Function("Tf")
    # T V^(r-1) = const: d/dt (ln T + (r-1) ln V) = 0 follows from c_V dT/T = -R dV/V with R = (r - 1) c_V
    expr = sp.diff(sp.log(Tf(t_)), t_) + (r - 1) * sp.diff(sp.log(Vf(t_)), t_)
    ode = sp.Eq(sp.diff(Tf(t_), t_) / Tf(t_), -(r - 1) * sp.diff(Vf(t_), t_) / Vf(t_))
    truth("Layer 2: c_V dT / T = -R dV / V gives d ln(T V^(r-1)) = 0", sp.simplify(expr.subs(sp.diff(Tf(t_), t_), sp.solve(ode, sp.diff(Tf(t_), t_))[0])) == 0)
    # p V^r = const; speed of sound squared = dp/drho at constant entropy = r p / rho (section 5)
    Vv, Cc = sp.symbols("V_v C_c", positive=True)
    rho_f = 1 / Vv
    p_f = Cc * Vv ** (-r)
    vs2 = sp.diff(p_f, Vv) / sp.diff(rho_f, Vv)
    truth("Layer 2: dp/drho = r p / rho for p V^r = C", sp.simplify(vs2 - r * p_f / rho_f) == 0)
    # Poisson 1823 (7), (8) (pp. 14-15): 1 + alpha theta = (rho / D)^(k-1) and p = P (rho / D)^k
    al, th2, kk, rr_, Dd, Pp = sp.symbols("alpha theta2 k rho_ D P_", positive=True)
    x = sp.Symbol("x", positive=True)           # x = rho / D
    theta_x = (x ** (kk - 1) - 1) / al
    truth("P1823 (7): alpha d theta / (1 + alpha theta) = (k - 1) d rho / rho", sp.simplify(sp.diff(theta_x, x) * al / (1 + al * theta_x) - (kk - 1) / x) == 0)
    truth("P1823 (8): p = P x (1 + alpha theta) = P x^k", sp.simplify(Pp * x * (1 + al * theta_x) - Pp * x ** kk) == 0)



def main():
    sec0()
    for fn in (globals().get("sec%d" % k) for k in range(1, 9)):
        if fn is not None and fn.__name__ == "sec4":
            _sec3_more()
        if fn:
            fn()
    for sec_, want_ in ((1, 4), (2, 0), (3, 2), (4, 0), (5, 2), (6, 5), (7, 0), (8, 1)):
        nflags("flags of section %d" % sec_, sec_, want_)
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
    if FAILS:
        print("FAILS:", FAILS)
        sys.exit(1)
    print("PASS")


if __name__ == "__main__":
    main()
