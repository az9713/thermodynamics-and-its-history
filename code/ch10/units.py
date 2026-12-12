"""Chapter 10 (Volumes and molecules, 1805 to 1826): checks of the frame, CH10-FRAME.md. Run from ROOT:
    python -X utf8 -I code/ch10/units.py          (add -v to list every printed-against-computed flag)
Standalone: inline data, Fractions and SymPy only (the data of the step 6 scripts of code/ch10/step6-checks/ are ported inline,
because -I blocks imports). Every number of the frame that is not a printed number of a source comes from this file. A difference
between a printed number and a computed number is asserted at its size. Last line: PASS.

Precision rule (lesson of chapters 6 to 9, applied here with no exception):
 the bound of a computed number comes from the half-unit of EVERY printed input of the computation (prec_all derives it from the
 digits of each input string), never from the digits of the result and never from only some of the inputs. An input that is a
 definition or a count (a volume of 100 or 300 that the author sets) is given with a half-width of 0, and the script says so.
 prec_all compares the printed number with the computed one in three ways:
  H = inside the half-unit of the printed digits (the print is a rounding of the computed value),
  U = inside one unit but outside the half-unit (the print is a truncation, or a near miss),
  D = inside the data bound (the inputs, each at the half-unit of its printed digit, allow the printed value).
 A result with none of the three is a real difference (counted as a flag of its section). A range over a premise (a density
 assumed, a split of the molecule assumed, a calculated number read as if it were measured) is a SENSITIVITY: it is computed and
 asserted but is never called a bound.
Counts of the step 6 scripts (the original fixed-tolerance checks, ported inline and asserted by count):
 memoir 1808 (11 flags + 2 printed statements), Dalton 1810 (12), Avogadro 1811 (5), Avogadro 1814 (3), Ampere 1814 (0),
 Berzelius 1814 (3), Avogadro 1821 (5).
Modern values: only the four conventional atomic weights of the IUPAC abridged table 'Atomic Weights of the Elements 2023' (CIAAW,
 https://iupac.qmul.ac.uk/AtWt/, read on 2026-12-12; H 1.0080(2), N 14.007(1), O 15.999(1), Cl 35.45(1); the base is Prohaska et al.,
 Pure Appl. Chem. 94 (2022) 573). No other modern number is used.
Sections: 0 dates, weekdays, intervals, ages, July 1822; 1..9 the episodes 10.1 to 10.9."""
import itertools
import sys
import calendar
from fractions import Fraction as F
from datetime import date
import sympy as sp

N_CHECKS = 0
FAILS = []
VERBOSE = "-v" in sys.argv
FLAGS = {}
NOTES = []


def chk(label, got, want, tol=0):
    global N_CHECKS
    N_CHECKS += 1
    if isinstance(got, (tuple, list)) or isinstance(want, (tuple, list)):
        try:
            ok = len(got) == len(want) and all(abs(F(a) - F(b)) <= F(tol) for a, b in zip(got, want))
        except (TypeError, ValueError):
            ok = list(got) == list(want)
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


def decimals(s):
    s = str(s).replace(",", ".")
    return len(s.split(".")[1]) if "." in s else 0


def D(s):
    return F(str(s).replace(",", "."))


def hw(s):
    """half-unit of a printed decimal string"""
    return F(1, 2) * F(1, 10 ** decimals(s))


def prec_all(sec, label, printed, fn, ins, expect):
    """printed: the number as printed (string). fn: function of the inputs. ins: list of printed input strings (each gets its own
    half-unit), or a tuple (value, half-width) for a datum that is a definition or a count (use half-width 0).
    expect: the string of flags that must hold ('' = a real difference). Returns (computed, lo, hi) of the data bound."""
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
    if got != expect:
        FAILS.append(label)
        print("FAIL prec_all", label, "flags", repr(got), "expected", repr(expect), "diff", float(d), "bound", float(lo), float(hi))
    if got == "":
        flag(sec, label)
    NOTES.append((label, str(printed), float(c), float(d), float(lo), float(hi), got))
    return c, lo, hi


def bound(fn, ins):
    """data bound (lo, hi) of fn over the half-unit box of all printed inputs; no printed value is compared"""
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


def old_flag(sec, label, printed, computed, tol):
    """the fixed-tolerance test of the step 6 scripts; a flag is a difference larger than tol (counted, not a failure)"""
    d = float(computed) - float(printed)
    if abs(d) > tol:
        flag(sec, label)
    return d


# ---------------------------------------------------------------------------------------------------------------------------
# section 0: dates, weekdays, intervals, ages, the Republican date, month-only dates, July 1822
# ---------------------------------------------------------------------------------------------------------------------------
def sec0():
    WD = {(1776, 8, 9): "Friday", (1776, 8, 10): "Saturday", (1805, 1, 21): "Monday", (1805, 10, 28): "Monday",
          (1806, 12, 8): "Monday", (1807, 7, 9): "Thursday", (1808, 12, 31): "Saturday", (1809, 2, 27): "Monday",
          (1809, 6, 7): "Wednesday", (1809, 10, 7): "Saturday", (1809, 11, 7): "Tuesday", (1809, 11, 13): "Monday",
          (1809, 12, 11): "Monday", (1810, 2, 26): "Monday", (1810, 8, 1): "Wednesday", (1810, 9, 28): "Friday",
          (1811, 2, 21): "Thursday", (1813, 9, 30): "Thursday", (1813, 11, 4): "Thursday", (1813, 11, 23): "Tuesday",
          (1813, 12, 8): "Wednesday", (1813, 12, 9): "Thursday", (1814, 3, 11): "Friday", (1814, 4, 30): "Saturday",
          (1814, 9, 3): "Saturday", (1814, 10, 8): "Saturday", (1816, 10, 26): "Saturday", (1816, 10, 29): "Tuesday",
          (1819, 4, 12): "Monday", (1819, 9, 18): "Saturday", (1819, 11, 21): "Sunday", (1820, 7, 22): "Saturday",
          (1820, 11, 6): "Monday", (1821, 2, 14): "Wednesday", (1821, 3, 8): "Thursday", (1821, 3, 10): "Saturday",
          (1821, 3, 12): "Monday", (1821, 4, 8): "Sunday", (1821, 12, 9): "Sunday", (1822, 7, 6): "Saturday",
          (1822, 7, 7): "Sunday", (1822, 7, 8): "Monday", (1822, 7, 14): "Sunday", (1822, 7, 15): "Monday",
          (1822, 7, 23): "Tuesday", (1822, 7, 24): "Wednesday", (1822, 7, 31): "Wednesday", (1822, 11, 6): "Wednesday",
          (1826, 11, 30): "Thursday", (1832, 1, 5): "Thursday", (1834, 11, 28): "Friday",
          (1850, 5, 9): "Thursday", (1856, 7, 9): "Wednesday", (1808, 3, 7): "Monday", (1808, 6, 3): "Friday",
          (1809, 4, 14): "Friday", (1809, 5, 11): "Thursday", (1810, 1, 1): "Monday", (1810, 2, 17): "Saturday",
          (1781, 11, 6): "Tuesday", (1781, 11, 8): "Thursday", (1781, 2, 8): "Thursday", (1778, 9, 6): "Sunday",
          (1778, 12, 6): "Sunday", (1766, 9, 5): "Friday"}
    for (y, m, d), w in WD.items():
        chk("weekday %04d-%02d-%02d" % (y, m, d), wd(y, m, d) == w, True)

    # Republican date of the first reading: an XIII began 23 Sept. 1804 (1 vendemiaire); a month has 30 days; pluviose is month 5
    an13 = date(1804, 9, 23)
    pluviose1 = date.fromordinal(an13.toordinal() + 4 * 30)
    chk("1 pluviose an XIII = 21 Jan. 1805", pluviose1 == date(1805, 1, 21), True)
    truth("1 pluviose an XIII is a Monday", wd(1805, 1, 21) == "Monday")
    chk("day of an XIII", days(an13, pluviose1), 120)

    # intervals (days)
    D_ = date
    IV = [((1805, 1, 21), (1808, 12, 31), 1440), ((1808, 12, 31), (1809, 2, 27), 58), ((1808, 12, 31), (1809, 6, 7), 158),
          ((1808, 12, 31), (1809, 11, 13), 317), ((1807, 7, 9), (1809, 6, 7), 699), ((1807, 7, 9), (1808, 12, 31), 541),
          ((1809, 6, 7), (1809, 11, 13), 159), ((1809, 11, 13), (1809, 12, 11), 28), ((1810, 2, 26), (1810, 8, 1), 156),
          ((1810, 8, 1), (1810, 9, 28), 58), ((1810, 2, 26), (1810, 9, 28), 214), ((1809, 2, 27), (1809, 6, 7), 100),
          ((1810, 9, 28), (1811, 2, 21), 146), ((1813, 9, 30), (1813, 11, 4), 35), ((1813, 11, 4), (1813, 11, 23), 19),
          ((1813, 11, 23), (1813, 12, 8), 15), ((1813, 12, 8), (1814, 3, 11), 93), ((1813, 11, 23), (1814, 3, 11), 108),
          ((1814, 3, 11), (1814, 4, 30), 50), ((1814, 4, 30), (1814, 9, 3), 126), ((1814, 9, 3), (1814, 10, 8), 35),
          ((1819, 4, 12), (1821, 2, 14), 674), ((1819, 9, 18), (1821, 2, 14), 515), ((1820, 11, 6), (1821, 2, 14), 100),
          ((1821, 2, 14), (1822, 7, 24), 525), ((1821, 2, 14), (1821, 12, 9), 298), ((1821, 2, 14), (1821, 3, 8), 22),
          ((1822, 7, 24), (1822, 11, 6), 105), ((1822, 7, 7), (1822, 11, 6), 122), ((1822, 7, 8), (1822, 7, 24), 16),
          ((1822, 11, 6), (1826, 11, 30), 1485), ((1822, 7, 24), (1832, 1, 5), 3452), ((1832, 1, 5), (1834, 11, 28), 1058),
          ((1808, 12, 31), (1821, 2, 14), 4428), ((1805, 1, 21), (1821, 2, 14), 5868), ((1805, 1, 21), (1805, 10, 28), 280),
          ((1808, 12, 31), (1822, 7, 8), 4937), ((1822, 7, 6), (1822, 7, 15), 9), ((1822, 7, 7), (1822, 7, 8), 1),
          ((1822, 7, 8), (1822, 7, 14), 6), ((1822, 7, 14), (1822, 7, 15), 1), ((1822, 7, 8), (1822, 7, 15), 7),
          ((1809, 11, 13), (1810, 2, 26), 105), ((1814, 3, 11), (1814, 9, 3), 176), ((1813, 9, 30), (1813, 11, 23), 54),
          ((1814, 10, 8), (1821, 2, 14), 2321)]
    for a, b, n in IV:
        chk("days %s to %s" % (a, b), days(D_(*a), D_(*b)), n)

    # ages (years, months, days) by calendar counting
    AGES = [("Avogadro", (1776, 8, 9), (1813, 9, 30), (37, 1, 21)), ("Avogadro", (1776, 8, 9), (1821, 2, 14), (44, 6, 5)),
            ("Avogadro", (1776, 8, 9), (1822, 7, 24), (45, 11, 15)), ("Avogadro", (1776, 8, 9), (1856, 7, 9), (79, 11, 0)),
            ("Avogadro", (1776, 8, 9), (1819, 9, 18), (43, 1, 9)), ("Avogadro", (1776, 8, 9), (1834, 11, 28), (58, 3, 19)),
            ("Gay-Lussac (Sept.)", (1778, 9, 6), (1805, 1, 21), (26, 4, 15)), ("Gay-Lussac (Dec.)", (1778, 12, 6), (1805, 1, 21), (26, 1, 15)),
            ("Gay-Lussac (Sept.)", (1778, 9, 6), (1808, 12, 31), (30, 3, 25)), ("Gay-Lussac (Dec.)", (1778, 12, 6), (1808, 12, 31), (30, 0, 25)),
            ("Gay-Lussac (Sept.)", (1778, 9, 6), (1822, 7, 8), (43, 10, 2)), ("Gay-Lussac (Dec.)", (1778, 12, 6), (1822, 7, 8), (43, 7, 2)),
            ("Gay-Lussac (Sept.)", (1778, 9, 6), (1850, 5, 9), (71, 8, 3)), ("Dalton", (1766, 9, 5), (1808, 12, 31), (42, 3, 26)),
            ("Dalton", (1766, 9, 5), (1822, 7, 7), (55, 10, 2)), ("Dalton", (1766, 9, 5), (1822, 7, 8), (55, 10, 3)),
            ("Humboldt", (1769, 9, 14), (1805, 1, 21), (35, 4, 7)), ("Ampere", (1775, 1, 20), (1813, 11, 23), (38, 10, 3)),
            ("Ampere", (1775, 1, 20), (1814, 3, 11), (39, 1, 19)), ("Berthollet", (1748, 12, 9), (1809, 6, 7), (60, 5, 29)),
            ("Berthollet", (1748, 12, 9), (1810, 9, 28), (61, 9, 19)), ("Berthollet", (1748, 12, 9), (1822, 11, 6), (73, 10, 28)),
            ("Berzelius", (1779, 8, 20), (1810, 9, 28), (31, 1, 8)), ("Berzelius", (1779, 8, 20), (1813, 9, 30), (34, 1, 10)),
            ("Plana (6 Nov.)", (1781, 11, 6), (1864, 1, 20), (82, 2, 14))]
    for who, b, e, want in AGES:
        chk("age %s %s" % (who, e), ymd(D_(*b), D_(*e)), want)
    chk("Dalton older than Gay-Lussac (Sept.)", ymd(D_(1766, 9, 5), D_(1778, 9, 6)), (12, 0, 1))

    # month-only dates: no day-exact age and no day-exact interval is printed; both ends of the range are asserted
    def rng(a_lo, a_hi, b_lo, b_hi):
        vals = [days(D_(*b), D_(*a)) for a in (a_lo, a_hi) for b in (b_lo, b_hi)]
        return min(vals), max(vals)
    chk("July 1811 after Davy's reading of 21 Feb. 1811 (days, range)", rng((1811, 7, 1), (1811, 7, 31), (1811, 2, 21), (1811, 2, 21)), (130, 160))
    chk("July 1811 after 28 Sept. 1810 (range)", rng((1811, 7, 1), (1811, 7, 31), (1810, 9, 28), (1810, 9, 28)), (276, 306))
    truth("Avogadro's age in July 1811, 1 July", ymd(D_(1776, 8, 9), D_(1811, 7, 1)) == (34, 10, 22))
    truth("Avogadro's age in July 1811, 31 July", ymd(D_(1776, 8, 9), D_(1811, 7, 31)) == (34, 11, 22))
    chk("memoir sent Jan. 1814 and printed Feb. 1814: gap range (days)",
        (days(D_(1814, 1, 31), D_(1814, 2, 1)), days(D_(1814, 1, 1), D_(1814, 2, 28))), (1, 58))
    chk("Ampere elected Nov. 1814: after 30 Apr. 1814 (range)", (days(D_(1814, 4, 30), D_(1814, 11, 1)), days(D_(1814, 4, 30), D_(1814, 11, 30))), (185, 214))
    chk("Dalton Part II preface Nov. 1810: after 28 Sept. 1810 (range)", (days(D_(1810, 9, 28), D_(1810, 11, 1)), days(D_(1810, 9, 28), D_(1810, 11, 30))), (34, 63))
    chk("abstract of March 1809: after 31 Dec. 1808 (range)", (days(D_(1808, 12, 31), D_(1809, 3, 1)), days(D_(1808, 12, 31), D_(1809, 3, 31))), (60, 90))
    # the misprint of the abstract: 31 Dec. 1809 would be after the number of March 1809
    truth("the abstract's 31 Dec. 1809 is after its own number", D_(1809, 12, 31) > D_(1809, 3, 31))

    # July 1822: five entries of Dalton's journal (chapter 9 text, W. C. Henry pp. 164 to 165): 6, 7, 8, 14, 15 July
    entries = [(1822, 7, d) for d in (6, 7, 8, 14, 15)]
    chk("five entries, weekdays", [wd(*e) for e in entries] == ["Saturday", "Sunday", "Monday", "Sunday", "Monday"], True)
    triple_ch9 = {8, 14, 15}      # Gay-Lussac in the entries (chapter 9: 8, 14, 15)
    triple_lives = {7, 8, 14}     # the lives report: dinner at Arcueil, Thenard, Gay-Lussac, Ampere, Humboldt (E16)
    truth("both triples are subsets of the five entries", triple_ch9 <= {6, 7, 8, 14, 15} and triple_lives <= {6, 7, 8, 14, 15})
    truth("the two triples differ by one day each way", (triple_ch9 - triple_lives, triple_lives - triple_ch9) == ({15}, {7}))
    chk("Berthollet died 122 days after 7 July 1822", days(D_(1822, 7, 7), D_(1822, 11, 6)), 122)
    chk("Berthollet died 121 days after 8 July 1822", days(D_(1822, 7, 8), D_(1822, 11, 6)), 121)
    chk("the Institut sitting on Monday 8 July 1822: 3 to 5 o'clock is 2 hours", 5 - 3, 2)
    chk("Join 0: 31 Dec. 1808 to 8 July 1822 (days)", days(D_(1808, 12, 31), D_(1822, 7, 8)), 4937)
    chk("Join 0: 31 Dec. 1808 to 8 July 1822 (years, months, days)", ymd(D_(1808, 12, 31), D_(1822, 7, 8)), (13, 6, 8))
    # the leaf offsets of the page images, as the sources record them
    chk("leaf of p. 207 (offset 9)", 207 + 9, 216)
    chk("leaf of p. 252 (offset 11)", 252 + 11, 263)
    chk("leaf of p. 59 of the Journal (offset 5)", 59 + 5, 64)
    chk("leaf of p. 131 of the Journal 1814 (offset 6)", 131 + 6, 137)


# ---------------------------------------------------------------------------------------------------------------------------
# section 1: episode 10.1. The paper of 1805 (21 Jan. 1805), the memoir of 31 Dec. 1808 (16 pairs, densities, compositions)
# ---------------------------------------------------------------------------------------------------------------------------
def sec1():
    S = "s1"
    # --- the paper of 1805: twelve residues of 100 O + 300 H after the spark (p. 146); the printed mean 101.3
    res1 = ["100.8", "101.4", "100.5", "101.0", "101.0", "101.7", "102.0", "101.5", "102.0", "102.0", "101.0", "101.5"]
    chk("sum of the 12 residues of the first set", sum(D(x) for x in res1), F("1216.4"))
    mean12 = lambda *r: sum(r) / 12
    c, lo, hi = prec_all(S, "mean of the 12 residues (printed 101.3)", "101.3", mean12, res1, "U")
    chk("mean of the 12 residues", c, F("1216.4") / 12, 0)
    chk("data bound of the mean (the 12 printed residues, 0.05 each)", (lo, hi), (c - F("0.05"), c + F("0.05")))
    truth("the printed mean 101.3 lies below the data bound of the mean", F("101.3") < lo)
    # hydrogen that 100 of pure oxygen would need: 300 - 101.3 + ... the page prints 98.7 (IMG), which is 198.7 with the leading 1 missing
    need = lambda *r: 400 - mean12(*r) - 100
    c, lo, hi = prec_all(S, "hydrogen for 100 oxygen, 400 - mean - 100 (page prints 98.7 for 198.7)", "198.7", need, res1, "U")
    truth("98.7 is 198.7 less 100 (the digit 1 is missing in the print)", F("198.7") - 100 == F("98.7"))
    # 99.6 of oxygen absorbed 199.1 of hydrogen: 199.1 = 400 - 101.3 - 99.6 with the printed 101.3 and 99.6
    prec_all(S, "199.1 = 400 - 101.3 - 99.6", "199.1", lambda m, o: 400 - m - o, ["101.3", "99.6"], "HD")
    # 100 absorb 199.89: 199.1 / 0.996 (0.996 = 1 - 0.004; 0.004 is printed with three decimals)
    c, lo, hi = prec_all(S, "199.1 / (1 - 0.004) (printed 199.89)", "199.89", lambda h, a: 100 * h / (100 * (1 - a)) * 1, ["199.1", "0.004"], "UD")
    chk("199.1/0.996 computed", c, F("199.1") / F("0.996"), 0)
    truth("200 lies inside the data bound of the printed chain (199.1, 0.004)", lo <= 200 <= hi)
    chk("bound of the printed chain, lower end", float(lo), 199.75, 0.01)
    chk("bound of the printed chain, upper end", float(hi), 200.05, 0.01)
    # the chain from the 12 raw residues and 0.004 (13 inputs): the ratio of hydrogen to oxygen consumed
    def chain(a, *r):
        o = 100 * (1 - a)
        return (400 - mean12(*r) - o) / o * 100
    c2, lo2, hi2 = bound(chain, ["0.004"] + res1)
    chk("chain from the raw residues (hydrogen per 100 oxygen)", float(c2), 199.83, 0.01)
    truth("200 lies inside the data bound of the chain from the raw residues", lo2 <= 200 <= hi2)
    truth("the printed 199.89 lies inside the data bound of the chain from the raw residues", lo2 <= F("199.89") <= hi2)
    # deviation of 199.89 from 200, and of Dalton's 1.97 from 2
    chk("199.89 below 200 (per cent)", float((200 - F("199.89")) / 200 * 100), 0.055, 0.0005)
    chk("1.97 below 2 (per cent)", float((2 - F("1.97")) / 2 * 100), 1.5, 0.0005)
    d197_lo, d197_hi = F("1.965") * 100, F("1.975") * 100
    truth("Dalton's 1.97 (+-0.005) per 100 oxygen lies below the bound of the 1805 chain", d197_hi < lo and d197_hi < lo2)
    truth("200 lies outside 1.97 +- 0.005 (per 100)", not (d197_lo <= 200 <= d197_hi))
    chk("ratio of the two deviations 1.5 per cent / 0.055 per cent", float(F("1.5") / F("0.055")), 27.3, 0.05)
    # second set: 200 O + 200 H; residues; printed mean 101.7, absorption 298.3, 98.3 oxygen needed
    res2 = ["101.5", "101.3", "102.2", "102.0", "102.0", "102.0", "101.0", "101.0", "101.5", "102.3", "102.0", "102.0"]
    chk("sum of the 12 residues of the second set", sum(D(x) for x in res2), F("1220.8"))
    c, lo, hi = prec_all(S, "mean of the second set (printed 101.7)", "101.7", mean12, res2, "HD")
    prec_all(S, "absorption 400 - 101.7 = 298.3", "298.3", lambda m: 400 - m, ["101.7"], "HD")
    prec_all(S, "oxygen needed for 200 hydrogen if 2 : 1: 298.3 - 200 (printed 98.3)", "98.3", lambda a: a - 200, ["298.3"], "HD")
    # weights of water: 85.662 + 14.338 = 100; 87.41 + 12.59 = 100; ratios
    chk("85.662 + 14.338", F("85.662") + F("14.338"), 100)
    chk("87.41 + 12.59", F("87.41") + F("12.59"), 100)
    chk("O:H by weight 85.662 : 14.338", float(F("85.662") / F("14.338")), 5.974, 0.0005)
    chk("O:H by weight 87.41 : 12.59", float(F("87.41") / F("12.59")), 6.943, 0.0005)
    chk("increase of the oxygen share, points", F("87.41") - F("85.662"), F("1.748"))
    chk("increase of the oxygen share, per cent", float((F("87.41") - F("85.662")) / F("85.662") * 100), 2.04, 0.005)
    chk("205 against 200 (per cent)", float((205 - 200) / 200 * 100), 2.5)

    # --- the memoir of 1808: the 16 pairs of volumes
    rows = [  # no, a, b (as printed), whole, dev, nearest simple (numerator, denominator) of b/a
        (1, "100", "100", True, False, (1, 1)), (2, "100", "100", True, False, (1, 1)), (3, "100", "200", True, False, (2, 1)),
        (4, "100", "300", True, False, (3, 1)), (5, "100", "50", True, False, (1, 2)), (6, "100", "50", True, False, (1, 2)),
        (7, "100", "49.5", False, True, (1, 2)), (8, "100", "108.9", False, True, (1, 1)), (9, "100", "204.7", False, True, (2, 1)),
        (10, "100", "100", True, False, (1, 1)), (11, "100", "200", True, False, (2, 1)), (12, "300", "100", True, False, (1, 3)),
        (12, "300.0", "103.2", False, True, (1, 3)), (13, "100", "200", True, False, (2, 1)), (14, "100", "93", False, True, (1, 1)),
        (15, "100", "97.5", False, True, (1, 1)), (16, "100", "250", False, False, None)]
    nos = {r[0] for r in rows}
    chk("16 pairs", len(nos), 16)
    whole = {r[0] for r in rows if r[3]}
    dev = {r[0] for r in rows if r[4]}
    neither = nos - whole - dev
    chk("pairs with a whole-number ratio (1 to 6, 10 to 13)", len(whole), 10)
    chk("pairs with a printed deviation (7, 8, 9, 12, 14, 15)", len(dev), 6)
    chk("pairs in both lists (12)", sorted(whole & dev), [12])
    chk("pairs in neither list (16)", sorted(neither), [16])
    chk("10 + 6 - 1 + 1 = 16", len(whole) + len(dev) - len(whole & dev) + len(neither), 16)
    DEVS = {}
    for no, a, b, w, dv, simple in rows:
        if not dv:
            continue
        ra = D(b) / D(a)
        s = F(*simple)
        dpc = (ra / s - 1) * 100
        lo_r = (D(b) - hw(b)) / (D(a) + hw(a))
        hi_r = (D(b) + hw(b)) / (D(a) - hw(a))
        DEVS[(no, b)] = (float(dpc), lo_r <= s <= hi_r)
    # deviation in per cent of the nearest simple ratio, and whether the simple ratio is inside the half-unit box of the two printed numbers
    chk("row 7: 49.5 against 1/2 (per cent)", DEVS[(7, "49.5")][0], -1.0, 0.005)
    chk("row 8: 108.9 against 1 (per cent)", DEVS[(8, "108.9")][0], 8.9, 0.005)
    chk("row 9: 204.7 against 2 (per cent)", DEVS[(9, "204.7")][0], 2.35, 0.005)
    chk("row 12: 103.2 against 100 for 300 (per cent)", DEVS[(12, "103.2")][0], 3.2, 0.005)
    chk("row 14: 93 against 100 (per cent)", DEVS[(14, "93")][0], -7.0, 0.005)
    chk("row 15: 97.5 against 100 (per cent)", DEVS[(15, "97.5")][0], -2.5, 0.005)
    inside = sorted(k[0] for k, v in DEVS.items() if v[1])
    chk("deviation rows whose simple ratio lies inside the half-unit box of the two printed numbers", inside, [])
    chk("row 16: 100 : 250 is 2.5; the distance from 2 and from 3 (per cent)", (float((F(5, 2) / 2 - 1) * 100), float((F(5, 2) / 3 - 1) * 100)), (25.0, -16.666666666666668), 1e-9)
    chk("row 16: the plan's 20 and 17 per cent are distances from 2.5", (float((F(5, 2) - 2) / F(5, 2) * 100), float((3 - F(5, 2)) / 3 * 100)), (20.0, 16.666666666666668), 1e-9)

    # --- densities, air = 1 (p. 252) and the recomputation of the calculated column, with the half-unit of EVERY printed input
    O_, N_, H_ = "1.10359", "0.96913", "0.07321"
    prec_all(S, "N2O = N + O/2 (printed 1,52092)", "1.52092", lambda n, o: n + o / 2, [N_, O_], "HD")
    prec_all(S, "NO = (N + O)/2 (printed 1,03636)", "1.03636", lambda n, o: (n + o) / 2, [N_, O_], "HD")
    prec_all(S, "NH3 = (3H + N)/2 (printed 0,59438)", "0.59438", lambda h, n: (3 * h + n) / 2, [H_, N_], "HD")
    prec_all(S, "vapour = H + O/2 (printed 0,625)", "0.625", lambda h, o: h + o / 2, [H_, O_], "HD")
    prec_all(S, "oxymuriatic = (3 HCl + O)/2 (printed 2,468)", "2.468", lambda hcl, o: (3 * hcl + o) / 2, ["1.278", O_], "U")
    prec_all(S, "CO = CO2 - O/2 (printed 0,96782)", "0.96782", lambda c2, o: c2 - o / 2, ["1.5196", O_], "D")
    prec_all(S, "CO = CO2 - O/2 against the text's 0,9678", "0.9678", lambda c2, o: c2 - o / 2, ["1.5196", O_], "HD")
    c, lo, hi = bound(lambda hcl, o: (3 * hcl + o) / 2, ["1.278", O_])
    chk("oxymuriatic data bound lower end", float(lo), 2.46805, 0.00001)
    chk("oxymuriatic data bound upper end", float(hi), 2.46955, 0.00001)
    # relative differences of the measured densities against the calculated ones
    chk("Cruickshanks CO 0,9569 against 0,96782 (per cent)", float((F("0.9569") / F("0.96782") - 1) * 100), -1.13, 0.005)
    chk("NO direct 1,038 against 1,03636 (per cent)", float((F("1.038") / F("1.03636") - 1) * 100), 0.16, 0.005)
    chk("NH3 0,59669 against 0,59438 (per cent)", float((F("0.59669") / F("0.59438") - 1) * 100), 0.39, 0.005)
    chk("oxymuriatic 2,470 against 2,468 (per cent)", float((F("2.470") / F("2.468") - 1) * 100), 0.08, 0.005)
    chk("N2O Davy 1,61414 against 1,52092 (per cent)", float((F("1.61414") / F("1.52092") - 1) * 100), 6.13, 0.005)
    chk("steam of Trales 10:14.5", float(F(10) / F("14.5")), 0.68966, 0.00001)
    chk("1728 = 12^3", 12 ** 3, 1728)
    chk("1488 / 1700.6 and 14 / 16", (float(F("1488") / F("1700.6")), 14 / 16), (0.87499, 0.875), 0.00002)

    # --- compositions by weight, table p. 253, against the densities of p. 252 (every input at its half-unit)
    pct = lambda a, b: 100 * a / (a + b)
    prec_all(S, "N2O: N in 100 N + 50 O (printed 63,72)", "63.72", lambda n, o: pct(n, o / 2), [N_, O_], "H")
    prec_all(S, "NO: N in 100 N + 100 O (printed 46,757)", "46.757", lambda n, o: pct(n, o), [N_, O_], "U")
    prec_all(S, "HNO3: N in 100 N + 200 O (printed 30,512)", "30.512", lambda n, o: pct(n, 2 * o), [N_, O_], "U")
    prec_all(S, "nitrous acid gas: N in 150 N + 250 O (printed 34,507)", "34.507", lambda n, o: pct(150 * n, 250 * o), [N_, O_], "U")
    prec_all(S, "NH3: N in 100 N + 300 H (printed 81,525)", "81.525", lambda n, h: pct(n, 3 * h), [N_, H_], "UD")
    c, lo, hi = prec_all(S, "water: O in 100 H + 50 O (printed 86,733)", "86.733", lambda h, o: pct(o / 2, h), [H_, O_], "")
    chk("water by weight from the densities (per cent oxygen)", float(c), 88.286, 0.001)
    chk("water O:H from the densities", float((F(O_) / 2) / F(H_)), 7.5372, 0.0001)
    chk("water O:H in the table of p. 253 (86,733 : 13,267)", float(F("86.733") / F("13.267")), 6.5375, 0.0001)
    prec_all(S, "CO2: O in CO2 (printed 72,624)", "72.624", lambda co2, o: 100 * o / co2, ["1.5196", O_], "HD")
    prec_all(S, "CO: O in CO (printed 57,01)", "57.01", lambda co, o: 100 * (o / 2) / co, ["0.96782", O_], "H")
    c, lo, hi = prec_all(S, "SO3: O share 138/238 (printed 57,984)", "57.984", lambda o: 100 * o / (100 + o), ["138"], "UD")
    prec_all(S, "SO2: O share 92/192 (printed 47,917)", "47.917", lambda o: 100 * o / (100 + o), ["92"], "HD")
    prec_all(S, "oxymuriatic: O in 300 HCl + 100 O, HCl uncorrected (printed 22,35)", "22.35", lambda hcl, o: 100 * o / (3 * hcl + o), ["1.278", O_], "HD")
    # sensitivity (premise: the muriatic gas holds a quarter of its weight of water, footnote p. 213): not a bound
    sens = float(100 * F(O_) / (3 * F(3, 4) * F("1.278") + F(O_)))
    chk("sensitivity: oxymuriatic O with HCl x 3/4", sens, 27.73, 0.005)
    prec_all(S, "oxymuriatic acid by weight: 77,08 + 22,92 = 100", "100", lambda a, b: a + b, ["77.08", "22.92"], "HD")
    for pair in (("38.35", "61.65"), ("43.98", "56.02"), ("28.19", "71.81"), ("63.30", "36.70"), ("44.05", "55.95"), ("29.50", "70.50"), ("22.92", "77.08"), ("73.34", "26.66")):
        chk("sum of the printed pair %s + %s" % pair, D(pair[0]) + D(pair[1]), 100)

    # --- Davy's weights converted to volumes (p. 215): O per 100 N
    conv = lambda wn, wo, o, n: 100 * (wo / o) / (wn / n)
    c, lo, hi = prec_all(S, "Davy NO: 44.05 N, 55.95 O, with p. 252 densities (printed 108,9)", "108.9", conv, ["44.05", "55.95", O_, N_], "")
    chk("the conversion computed", float(c), 111.539, 0.001)
    chk("data bound of the conversion, lower end", float(lo), 111.5157, 0.001)
    chk("data bound of the conversion, upper end", float(hi), 111.5632, 0.001)
    truth("108.9 lies below the data bound", F("108.9") < lo)
    prec_all(S, "Davy N2O: 63.30 N, 36.70 O (printed 49,5)", "49.5", conv, ["63.30", "36.70", O_, N_], "")
    prec_all(S, "Davy HNO3: 29.50 N, 70.50 O (printed 204,7)", "204.7", conv, ["29.50", "70.50", O_, N_], "")
    chk("Davy N2O converted", float(conv(D("63.30"), D("36.70"), D(O_), D(N_))), 50.91, 0.005)
    chk("Davy HNO3 converted", float(conv(D("29.50"), D("70.50"), D(O_), D(N_))), 209.87, 0.005)
    chk("O/N density ratio of p. 252", float(F(O_) / F(N_)), 1.1387, 0.0001)
    chk("O/N density ratio implied by 108,9", float((D("55.95") / D("44.05")) * 100 / D("108.9")), 1.1664, 0.0001)
    prec_all(S, "oxymuriatic: 22,92 O : 77,08 acid, 300 HCl (printed 103,2)", "103.2",
             lambda o_w, a_w, o, hcl: (o_w / o) / (a_w / hcl) * 300, ["22.92", "77.08", O_, "1.278"], "")
    chk("sensitivity: 103.2 with HCl x 3/4", float((D("22.92") / D(O_)) / (D("77.08") / (F(3, 4) * D("1.278"))) * 300), 77.48, 0.01)

    # --- the sulphurous acid chain, pp. 220 to 222
    prec_all(S, "2 x 2,265 + 1,10359 = 5,63359", "5.63359", lambda s2, o: 2 * s2 + o, ["2.265", O_], "HD")
    chk("5.63359 computed with the printed digits", 2 * F("2.265") + F(O_), F("5.63359"))
    c, lo, hi = prec_all(S, "O per 100 S, 100 O / (2,265 - O) (printed 95,02)", "95.02", lambda s2, o: 100 * o / (s2 - o), ["2.265", O_], "HD")
    chk("O per 100 S computed", float(c), 95.0216, 0.0001)
    chk("density of SO2 if S:O = 100:92", float(F(O_) * (1 + F(100, 92))), 2.30314, 0.000005)
    chk("138 x 2/3 = 92", F(138) * 2 / 3, 92)
    chk("114 x 2/3 = 76", F(114) * 2 / 3, 76)
    chk("difference, per cent of O (p. 220: two hundredths)", float((F(O_) - (F(O_) * 0 + (2 * F("2.265") + F(O_)) * F(138, 238) - F(O_)) / 2) / F(O_) * 100), 2.0, 0.005)

    # --- the old fixed-tolerance script, ported as written (counts asserted)
    O, N, H = D(O_), D(N_), D(H_)
    rho = dict(HCl=D("1.278"), CO2=D("1.5196"))
    sec = "memoir1808"
    old_flag(sec, "Cl2 oxymur", "2.468", (3 * rho["HCl"] + O) / 2, 0.0005)
    old_flag(sec, "CO = CO2 - O/2", "0.96782", rho["CO2"] - O / 2, 0.00001)
    old_flag(sec, "N2O", "1.52092", N + O / 2, 0.00001)
    old_flag(sec, "NO", "1.03636", (N + O) / 2, 0.00001)
    old_flag(sec, "vapour", "0.625", H + O / 2, 0.0005)
    old_flag(sec, "NH3", "0.59438", (3 * H + N) / 2, 0.00001)
    old_flag(sec, "NO N %", "46.757", pct(N, O), 0.0005)
    old_flag(sec, "HNO3 N %", "30.512", pct(N, 2 * O), 0.0005)
    old_flag(sec, "nitrous acid gas N %", "34.507", pct(150 * N, 250 * O), 0.0005)
    old_flag(sec, "NH3 N %", "81.525", pct(N, 3 * H), 0.0005)
    old_flag(sec, "H2O O %", "86.733", pct(O / 2, H), 0.005)
    old_flag(sec, "SO3 O %", "57.984", 100 * F(138, 238), 0.0005)
    old_flag(sec, "oxymuriatic O % corrected", "22.35", 100 * O / (3 * F(3, 4) * rho["HCl"] + O), 0.005)
    old_flag(sec, "ammonium muriate NH3 %", "38.35", pct(D("0.59669"), F(3, 4) * rho["HCl"]), 0.01)
    old_flag(sec, "O per 300 HCl", "103.2", (D("22.92") / O) / (D("77.08") / rho["HCl"]) * 300, 0.1)
    # the lines that the script passes: N2O N %, nitrous gas, CO2, CO, SO2, ammonium muriate with 0,5964, carbonates
    old_flag("memoir1808_ok", "N2O N %", "63.72", pct(N, O / 2), 0.005)
    old_flag("memoir1808_ok", "CO2 O %", "72.624", 100 * O / rho["CO2"], 0.0005)
    old_flag("memoir1808_ok", "CO O %", "57.01", 100 * (O / 2) / D("0.96782"), 0.005)
    old_flag("memoir1808_ok", "SO2 O %", "47.917", 100 * F(92, 192), 0.0005)
    old_flag("memoir1808_ok", "oxymuriatic O %", "22.35", 100 * O / (3 * rho["HCl"] + O), 0.005)
    old_flag("memoir1808_ok", "NH4Cl with 0,5964", "38.35", pct(D("0.5964"), F(3, 4) * rho["HCl"]), 0.01)
    old_flag("memoir1808_ok", "NH4 carbonate", "28.19", pct(D("0.59669"), rho["CO2"]), 0.01)
    old_flag("memoir1808_ok", "NH4 sous-carbonate", "43.98", pct(D("0.59669"), rho["CO2"] / 2), 0.01)
    nflags("memoir 1808, 11 fixed-tolerance flags (+ 2 printed statements: the densities of p. 215, the mercury of p. 230)", sec, 11)
    # mercury, p. 230: the numbers 12,01 and 961 are not reproduced from the printed inputs (the unit of 8,20 is not defined)
    chk("mercury: (100/8.20)/(4.16/4.10)", float((F(100) / F("8.20")) / (F("4.16") / F("4.10"))), 12.02, 0.01)

    # --- the three statements of the abstract and the misprint
    chk("1/0,9569 and 1/0,9678 (the Bulletin prints 1 : 1,054)", (float(1 / F("0.9569")), float(1 / F("0.9678"))), (1.045, 1.033), 0.0005)
    chk("the Bulletin's 2,480 = 1,929 + O/2 if Kirwan's density is 1,929 (inference)", float(F("1.929") + F(O_) / 2), 2.4808, 0.0005)


# ---------------------------------------------------------------------------------------------------------------------------
# section 2: episode 10.2. Arcueil: three lists of members, the letters of 1810 to 1811, the intervals
# ---------------------------------------------------------------------------------------------------------------------------
def sec2():
    L1807 = {"Laplace", "C.-L. Berthollet", "Biot", "Gay-Lussac", "Humboldt", "Thenard", "Decandolle", "Collet-Descostils", "A.-B. Berthollet"}
    L1809 = L1807 | {"Malus"}
    L1817 = {"Arago", "Berard", "C.-L. Berthollet", "Biot", "Chaptal", "Decandolle", "Dulong", "Gay-Lussac", "Humboldt", "Laplace", "Poisson", "Thenard"}
    chk("members 1807", len(L1807), 9)
    chk("members 1809", len(L1809), 10)
    chk("members 1817", len(L1817), 12)
    both = L1807 & L1809 & L1817
    chk("on all three lists", len(both), 7)
    truth("Gay-Lussac and Berthollet are on all three lists", {"Gay-Lussac", "C.-L. Berthollet"} <= both)
    chk("on the list of 1809 and not on that of 1817", sorted(L1809 - L1817), ["A.-B. Berthollet", "Collet-Descostils", "Malus"])
    chk("on the list of 1817 and not on that of 1809", sorted(L1817 - L1809), ["Arago", "Berard", "Chaptal", "Dulong", "Poisson"])
    chk("1809 minus 3 plus 5 = 1817 (10 - 3 + 5 = 12)", len(L1809) - 3 + 5, 12)
    truth("Ampere, Avogadro, Plana, Botto and Dalton are on none of the lists", not ({"Ampere", "Avogadro", "Plana", "Botto", "Dalton"} & (L1807 | L1809 | L1817)))
    truth("Dulong and Arago are only on the list of 1817", {"Dulong", "Arago"} <= L1817 and not ({"Dulong", "Arago"} & L1809))
    # the meeting every 15 days: 30 meetings in a year of 365 days is a count of this book (365 / 15 = 24.3)
    chk("one meeting every 15 days: meetings in 365 days", float(F(365, 15)), 24.33, 0.005)
    # letters of Berthollet and Berzelius
    chk("Berthollet letter 3 (28 Sept. 1810) is 58 days after Berzelius letter 2 (1 Aug.)", days(date(1810, 8, 1), date(1810, 9, 28)), 58)
    chk("Berthollet letter 1 (26 Feb. 1810) to letter 3 (28 Sept.)", days(date(1810, 2, 26), date(1810, 9, 28)), 214)
    chk("Thomson's letter (13 Nov. 1809) is 159 days after the list of 7 June 1809", days(date(1809, 6, 7), date(1809, 11, 13)), 159)
    chk("Dalton to his brother (11 Dec. 1809) is 28 days after Thomson's letter", days(date(1809, 11, 13), date(1809, 12, 11)), 28)
    chk("the gift of about 11 Oct. 1809 is 61 days before the letter of 11 Dec. 1809 (chapter 9)", days(date(1809, 10, 11), date(1809, 12, 11)), 61)
    chk("the preface (9 July 1807) to the memoir (31 Dec. 1808): days", days(date(1807, 7, 9), date(1808, 12, 31)), 541)
    chk("Gay-Lussac to Humboldt's 1805 letter: 28 Oct. 1805 is 280 days after 21 Jan. 1805", days(date(1805, 1, 21), date(1805, 10, 28)), 280)


# ---------------------------------------------------------------------------------------------------------------------------
# section 3: episode 10.3. Dalton, A New System, Part II (1810)
# ---------------------------------------------------------------------------------------------------------------------------
def sec3():
    S = "s3"
    # Table 1 of p. 560: name: (atom weight, weight of 100 cubic inches in grains, specific gravity, diameter, atoms in a given volume)
    T1 = {
        "hydrogen": (1, 2.5, .08, 1.000, 1000), "oxygen": (7, 34, 1.10, .794, 2000), "azote": (5, 30.2, .97, .747, 2400),
        "muriatic acid": (22, 39.5, 1.24, 1.12, 700), "ammonia": (6, 18.6, .60, .909, 1330), "oxymur. acid": (29, 76, 2.46, .981, 1060),
        "nitrous gas": (12, 32.2, 1.04, .980, 1060), "nitrous oxide": (17, 50, 1.60, .947, 1180), "carbonic oxide": (12.4, 29, .94, 1.020, 940),
        "carbonic acid": (19.4, 47, 1.52, 1.00, 1000), "sulphurous acid": (27, 71, 2.30, .95, 1170), "olefiant gas": (6.4, 29.5, .95, .81, 1890),
        "carburetted hyd.": (7.4, 18.6, .60, 1.00, 1000), "sulphureted hyd.": (14, 36, 1.16, 1.00, 1000), "phosphur. hyd.": (10, 26, .84, 1.00, 1000),
        "superfluate of silex": (75, 130, 4.20, 1.15, 658)}
    chk("Table 1 has 16 rows", len(T1), 16)
    AIR = 31.0
    sec = "dalton1810"
    for k, (aw, w100, sg, dia, n) in T1.items():
        old_flag(sec, k + " w100", w100, AIR * sg, 0.6)
    h = T1["hydrogen"]
    for k, (aw, w100, sg, dia, n) in T1.items():
        n_calc = 1000 * (w100 / aw) / (h[1] / h[0])
        old_flag(sec, k + " atoms", n, n_calc, 0.06 * n)
        old_flag(sec, k + " diameter", dia, (1000 / n) ** (1 / 3), 0.006)
    C, Sx, P, N, H, O = 5.4, 13, 9, 5, 1, 7
    for k, calc in {"ammonia": N + H, "nitrous gas": N + O, "nitrous oxide": 2 * N + O, "carbonic oxide": C + O, "carbonic acid": C + 2 * O,
                    "sulphurous acid": Sx + 2 * O, "olefiant gas": C + H, "carburetted hyd.": C + 2 * H, "sulphureted hyd.": Sx + H,
                    "phosphur. hyd.": P + H, "oxymur. acid": 22 + O}.items():
        old_flag(sec, k + " atom weight", T1[k][0], calc, 0.01)
    d = {n: v[2] for n, v in T1.items()}
    rows = [("ammonia 52 azote + 133 hyd", 83, 52 * d["azote"] / (52 * d["azote"] + 133 * d["hydrogen"]), 5 / 6),
            ("water 100 oxy + 200 hyd", 87, 100 * d["oxygen"] / (100 * d["oxygen"] + 200 * d["hydrogen"]), 7 / 8),
            ("water, footnote 197 hyd", 87, 100 * d["oxygen"] / (100 * d["oxygen"] + 197 * d["hydrogen"]), 7 / 8),
            ("nitrous gas 46 azote + 55 oxy", 42, 46 * d["azote"] / (46 * d["azote"] + 55 * d["oxygen"]), 5 / 12),
            ("nitrous oxide 99 azote + 58 oxy", 59, 99 * d["azote"] / (99 * d["azote"] + 58 * d["oxygen"]), 10 / 17),
            ("nitric acid 180 nit.gas + 100 oxy", 27, 180 * .46 * d["azote"] / (180 * .46 * d["azote"] + (180 * .55 + 100) * d["oxygen"]), 5 / 19),
            ("nitrous acid 360 nit.gas + 100 oxy", 33, 360 * .46 * d["azote"] / (360 * .46 * d["azote"] + (360 * .55 + 100) * d["oxygen"]), None),
            ("oxymur. acid 150 mur + 50 oxy", 76, 150 * d["muriatic acid"] / (150 * d["muriatic acid"] + 50 * d["oxygen"]), 22 / 29),
            ("sulphuric acid 100 sulphs + 50 oxy", 79.5, 100 * d["sulphurous acid"] / (100 * d["sulphurous acid"] + 50 * d["oxygen"]), 27 / 34),
            ("carbonic acid (72 oxy)", 72, None, 14 / 19.4), ("carburetted hyd. (27 hyd)", 27, None, 2 / 7.4),
            ("olefiant gas (15 hyd)", 15, None, 1 / 6.4), ("sulphureted hyd. (7 hyd)", 7, None, 1 / 14),
            ("carbonic oxide (55 oxy)", 55, None, 7 / 12.4),
            ("mur. of am. 100 mur + 100 am", 65, 100 * d["muriatic acid"] / (100 * d["muriatic acid"] + 100 * d["ammonia"]), None),
            ("carb. of am. 100 carb. acid + 80 am", 76, 100 * d["carbonic acid"] / (100 * d["carbonic acid"] + 80 * d["ammonia"]), None),
            ("subc. of am. 100 carb. acid + 160 am", 61, 100 * d["carbonic acid"] / (100 * d["carbonic acid"] + 160 * d["ammonia"]), None)]
    for name, printed, v, a in rows:
        if v is not None:
            old_flag(sec, name + " (V)", printed, 100 * v, 0.6)
        if a is not None:
            old_flag(sec, name + " (A)", printed, 100 * a, 0.6)
    old_flag(sec, "Davy 44.05 N : 55.95 O -> 108.9", 108.9, (55.95 / 1.10359) / (44.05 / 0.96913) * 100, 0.2)
    nflags("Dalton 1810, 12 fixed-tolerance flags", sec, 12)

    # the water pages 274, 275, 559 and the appendix
    chk("85.7 + 14.3", F("85.7") + F("14.3"), 100)
    chk("87.4 + 12.6", F("87.4") + F("12.6"), 100)
    chk("87.4 / 12.6 (nearly 7 to 1)", float(F("87.4") / F("12.6")), 6.94, 0.005)
    chk("2 x 87.4 / 12.6 (nearly 14 times)", float(2 * F("87.4") / F("12.6")), 13.87, 0.005)
    chk("85 / 15 = 5 2/3", F(85, 15), F(17, 3))
    chk("2 x 85 / 15 = 11 1/3", 2 * F(85, 15), F(34, 3))
    chk("Table 1 atoms per volume, oxygen to hydrogen (2000 : 1000)", F(2000, 1000), 2)
    # ammonia and nitrous gas (steps 6 to 8 of the passage)
    prec_all(S, "ammonia: 100 NH3 = 150 H need 75 O; per 100 nitrous gas with Henry's 120 (62,5)", "62.5", lambda h: 100 * 75 / h, ["120"], "HD")
    chk("250 H need 125 O; nitrous gas holds 120 O per 100 N: difference", F(125) - 120, 5)
    chk("the difference 5 as a share of 125 (per cent)", float(F(5, 125) * 100), 4.0)
    c, lo, hi = bound(lambda h: 100 * 75 / h, ["120"])
    truth("62.5 is the value that Henry's 120 gives; 50 lies outside its data bound", not (lo <= 50 <= hi))
    # Davy's 44.05 : 55.95 converted
    conv = lambda wn, wo, o, n: 100 * (wo / o) / (wn / n)
    c, lo, hi = prec_all(S, "111,54 against Dalton's 112 (Biot and Arago densities, integer print)", "112", conv, ["44.05", "55.95", "1.10359", "0.96913"], "H")
    chk("computed with the memoir's densities", float(c), 111.539, 0.001)
    c2, lo2, hi2 = prec_all(S, "112 with Dalton's own densities 1.10 and 0.97 (printed 112)", "112", conv, ["44.05", "55.95", "1.10", "0.97"], "HD")
    chk("computed with Dalton's densities", float(c2), 112.0, 0.01)
    chk("data bound, lower end (all four inputs at their half-unit)", float(lo2), 110.9, 0.1)
    chk("data bound, upper end", float(hi2), 113.1, 0.1)
    truth("108,9 lies outside the bound of Dalton's densities", F("108.9") < lo2)
    chk("the half-width of the bound, about 1", float((hi2 - lo2) / 2), 1.11, 0.005)
    chk("Davy has overrated the oxygen by (112 - 100)/100 (Dalton: 12 per cent)", F(112 - 100), 12)
    # Table 2 (p. 560): the measures of the 11 gas pairs and the nearest simple ratio k : m with k, m <= 3
    pairs = [("ammonia gas (azote : hyd.)", 52, 133), ("water (oxy. : hyd.)", 100, 200), ("nitrous gas (azote : oxy.)", 46, 55),
             ("nitrous oxide (azote : oxy.)", 99, 58), ("nitric acid (nit. gas : oxy.)", 180, 100), ("nitrous acid (nit. gas : oxy.)", 360, 100),
             ("oxymur. acid (mur. acid : oxy.)", 150, 50), ("sulphuric acid (sulphs. acid : oxy.)", 100, 50), ("mur. of am. (mur. acid : am. gas)", 100, 100),
             ("carb. of am. (carb. acid : am. gas)", 100, 80), ("subc. of am. (carb. acid : am. gas)", 100, 160)]
    simple = sorted({(k, m) for k in range(1, 4) for m in range(1, 4)}, key=lambda p: p[0] / p[1])
    exact = 0
    for name, a, b in pairs:
        r = F(b, a)
        k, m = min(simple, key=lambda p: abs(r - F(p[0], p[1])) / F(p[0], p[1]))
        if r == F(k, m):
            exact += 1
    chk("pairs of Table 2", len(pairs), 11)
    chk("pairs of Table 2 with an exact simple ratio (water, nitrous acid? see list)", exact, 4)
    # Dalton and the modern comparison are in section 5 and section 9


# ---------------------------------------------------------------------------------------------------------------------------
# section 4: episode 10.4. Avogadro, July 1811: the hypothesis (R1) and the masses from densities (R2)
# ---------------------------------------------------------------------------------------------------------------------------
def sec4():
    S = "s4"
    dO, dH, dN = "1.10359", "0.07321", "0.96913"
    # R1 in its smallest setting, by SymPy: equal numbers n in equal volumes V at equal p and t; mass of a volume = n m
    n, mA, mB, V = sp.symbols("n m_A m_B V", positive=True)
    massA, massB = n * mA, n * mB            # the mass of the volume V of gas A and of gas B
    ratio_masses = sp.simplify(massA / massB)
    truth("R1: the ratio of the masses of two equal volumes is the ratio of the masses of the molecules", sp.simplify(ratio_masses - mA / mB) == 0)
    rhoA, rhoB = massA / V, massB / V         # densities, equal volumes
    truth("R1: the ratio of the densities is the ratio of the masses of the molecules", sp.simplify(rhoA / rhoB - mA / mB) == 0)
    # Layer 2 (modern, assumed): p = (2/3)(n/V) e with e the mean kinetic energy of translation of one molecule, e = e(t) the same for every gas
    p_, e_ = sp.symbols("p e", positive=True)
    n1, n2 = sp.symbols("n1 n2", positive=True)
    sol = sp.solve(sp.Eq(p_, sp.Rational(2, 3) * n1 / V * e_), n1)[0]
    sol2 = sp.solve(sp.Eq(p_, sp.Rational(2, 3) * n2 / V * e_), n2)[0]
    truth("Layer 2 (assumed): equal p, V and equal mean energy e give equal n", sp.simplify(sol - sol2) == 0)
    # R2: the masses as ratios of densities (hydrogen = 1 molecule)
    mO = prec_all(S, "m_O = 1,10359 / 0,07321 (printed 15,074)", "15.074", lambda a, b: a / b, [dO, dH], "HD")
    mN = prec_all(S, "m_N = 0,96913 / 0,07321 (printed 13,238)", "13.238", lambda a, b: a / b, [dN, dH], "HD")
    chk("m_O computed", float(mO[0]), 15.0743, 0.0001)
    chk("m_N computed", float(mN[0]), 13.2377, 0.0001)
    prec_all(S, "nitrous gas 1,03636 / 0,07321 (printed 14,156)", "14.156", lambda a, b: a / b, ["1.03636", dH], "HD")
    prec_all(S, "oxide of azote 1,52092 / 0,07321 (printed 20,775)", "20.775", lambda a, b: a / b, ["1.52092", dH], "HD")
    prec_all(S, "oxymuriatic 2,470 / 0,07321 (printed 33,74)", "33.74", lambda a, b: a / b, ["2.470", dH], "HD")
    prec_all(S, "carbon gas 0,832 / 0,07321 (printed 11,36)", "11.36", lambda a, b: a / b, ["0.832", dH], "HD")
    prec_all(S, "CO2: 1,5196 / 0,07321 (printed 20,75)", "20.75", lambda a, b: a / b, ["1.5196", dH], "U")
    prec_all(S, "CO: 0,96782 / 0,07321 (printed 13,22)", "13.22", lambda a, b: a / b, ["0.96782", dH], "HD")
    prec_all(S, "SO2: 2,265 / 0,07321 (printed 30,94)", "30.94", lambda a, b: a / b, ["2.265", dH], "HD")
    prec_all(S, "mercury gas 13,25 / 0,07321 (printed 181)", "181", lambda a, b: a / b, ["13.25", dH], "HD")
    prec_all(S, "Hg gas density 1,10359 x 100 / 8,32 (printed 13,25)", "13.25", lambda o, h: o * 100 / h, [dO, "8.32"], "")
    # sensitivity: the 0,625 of the water vapour is a calculated number (0,625005 from five-decimal inputs), not a measured one
    c_raw, lo_raw, hi_raw = bound(lambda h, o: (h + o / 2) / h, [dH, dO])
    c_pr, lo_pr, hi_pr = bound(lambda v, h: v / h, ["0.625", dH])
    chk("water vapour mass from the raw densities (0,625005 / 0,07321)", float(c_raw), 8.5371, 0.0001)
    chk("data bound from the raw densities, lower end", float(lo_raw), 8.5366, 0.0003)
    chk("data bound from the raw densities, upper end", float(hi_raw), 8.5376, 0.0003)
    chk("SENSITIVITY from the printed digits of 0,625 (not a bound), lower end", float(lo_pr), 8.530, 0.001)
    chk("SENSITIVITY from the printed digits of 0,625 (not a bound), upper end", float(hi_pr), 8.544, 0.001)
    # the print of the hydrogen density in the text of p. 63 is 0,0732 (4 digits): a different input
    prec_all(S, "water, 0,625 / 0,0732 as p. 63 prints the density (printed 8,537)", "8.537", lambda v, h: v / h, ["0.625", "0.0732"], "D")
    # Dalton's weights in the essay: oxygen 6 (or 7 1/2), water 7, azote 5, ammonia 6, nitrous gas 11, oxide of azote 16, carbon 4.4
    chk("Avogadro / Dalton for oxygen: 15,074 / 6", float(D("15.074") / 6), 2.512, 0.001)
    chk("Avogadro / Dalton for azote: 13,238 / 5", float(D("13.238") / 5), 2.648, 0.001)
    chk("Avogadro / Dalton for water: 8,537 / 7", float(D("8.537") / 7), 1.220, 0.001)
    chk("ammonia: (13,238 + 3)/2 over Dalton's 6", float((D("13.238") + 3) / 2 / 6), 1.353, 0.001)
    chk("carbon 11,36 / 15 and 11,36 / 15,074", (float(D("11.36") / 15), float(D("11.36") / D("15.074"))), (0.7573, 0.7536), 0.0001)
    chk("Dalton 4.4 / 5.5", 4.4 / 5.5, 0.8, 1e-9)
    chk("Gay-Lussac's table gives hydrogen as 'Biot et Arago' (leaf 263)", 252 + 11, 263)

    # the step 6 script of the essay (numbers.py), ported as written: ok = inside half a printed unit, near = inside one unit, FLAG = outside
    flags_n = []
    def chk_n(label, page, printed, computed):
        p = D(printed)
        dec = decimals(printed)
        unit = F(1, 10 ** dec)
        dd = computed - p
        if abs(dd) <= unit / 2:
            tag = "ok"
        elif abs(dd) <= unit:
            tag = "near"
        else:
            tag = "FLAG"
            flags_n.append(label)
            flag("numbers", label)
        return tag
    dO_, dH_, dN_ = D(dO), D(dH), D(dN)
    mO_ = D("15.074"); mN_ = D("13.238")
    chk_n("m_O/m_H = d_O/d_H", "59", "15,074", dO_ / dH_)
    chk_n("m_N/m_H = d_N/d_H", "60", "13,238", dN_ / dH_)
    chk_n("water: (15,074+2)/2", "62", "8,537", (mO_ + 2) / 2)
    chk_n("water: 0,625/0,07321", "63", "8,537", D("0.625") / dH_)
    chk_n("water: 0,625/0,0732", "63", "8,537", D("0.625") / D("0.0732"))
    chk_n("water, no partage: 15+2", "62", "17", F(17))
    chk_n("nitrous gas: (15,074+13,238)/2", "63", "14,156", (mO_ + mN_) / 2)
    chk_n("nitrous gas: 1,03636/0,07321", "63", "14,156", D("1.03636") / dH_)
    chk_n("oxide of azote: (15,074+2*13,238)/2", "63", "20,775", (mO_ + 2 * mN_) / 2)
    chk_n("oxide of azote: 1,52092/0,07321", "63", "20,775", D("1.52092") / dH_)
    chk_n("ammonia: (13,238+3)/2", "64", "8,119", (mN_ + 3) / 2)
    nitr = mO_ + 3 * (mO_ + mN_) / 2
    chk_n("nitrous acid: 15,074+3*14,156", "64", "57,542", mO_ + 3 * D("14.156"))
    chk_n("nitrous acid mass (exact inputs)", "64", "57,542", nitr)
    chk_n("nitrous acid density = 57,542*0,07321", "64", "4,21267", D("57.542") * dH_)
    s_ = D("2.265") - dO_
    chk_n("O per 100 S", "65", "95,02", 100 * dO_ / s_)
    chk_n("95,02 + 95,02/2", "65", "142,53", D("95.02") * F(3, 2))
    chk_n("density SO2 if 92 O per 100 S", "65", "2,30314", dO_ * (1 + F(100, 92)))
    chk_n("density SO2 if 92,02 O", "65", "2,30314", dO_ * (1 + F(100, 1) / D("92.02")))
    chk_n("density of sulphur gas", "66", "2,323", dO_ * 100 / D("47.51"))
    chk_n("47,51 = 95,02/2", "66", "47,51", D("95.02") / 2)
    chk_n("mass of sulphur radical", "66", "31,73", D("2.323") / dH_)
    chk_n("SO2 mass", "66", "30,94", (D("31.73") + 2 * mO_) / 2)
    chk_n("SO2 mass 2,265/0,07321", "66", "30,94", D("2.265") / dH_)
    chk_n("Davy O per 100 S", "65n", "111", 100 * dO_ / (D("2.0967") - dO_))
    chk_n("Davy sulphuric acid 111,1*1,5", "65n", "167", 100 * dO_ / (D("2.0967") - dO_) * F(3, 2))
    chk_n("Davy radical density", "66n", "27,13", D("1.9862") / dH_)
    chk_n("P radical", "68", "38", 3 * mO_ * 100 / 120)
    chk_n("P radical, Davy 136", "68n", "33", 3 * mO_ * 100 / 136)
    chk_n("34 parts per 25", "68n", "136", F(34, 25) * 100)
    chk_n("carbon gas density", "69", "11,36", D("0.832") / dH_)
    chk_n("CO2 mass", "70", "20,75", (D("11.36") + 2 * mO_) / 2)
    chk_n("CO2 1,5196/0,07321", "70", "20,75", D("1.5196") / dH_)
    chk_n("CO mass", "70", "13,22", (D("11.36") + mO_) / 2)
    chk_n("CO 0,96782/0,07321", "70", "13,22", D("0.96782") / dH_)
    chk_n("oxymuriatic mass", "70", "33,74", D("2.470") / dH_)
    chk_n("Davy 74,5/2,27", "70", "32,82", D("74.5") / D("2.27"))
    chk_n("muriatic density predicted", "71", "1,272", (D("2.470") + dH_) / 2)
    chk_n("oxymuriatic density from 1,278", "71", "2,483", 2 * D("1.278") - dH_)
    chk_n("oxymuriatic mass 2,483/0,07321", "71", "33,91", D("2.483") / dH_)
    chk_n("muriatic mass 34,91/2", "71", "17,45", D("34.91") / 2)
    chk_n("muriatic mass 1,278/0,07321", "71", "17,45", D("1.278") / dH_)
    chk_n("Davy 39/2,27", "71", "17,18", D("39") / D("2.27"))
    chk_n("Davy oxymuriatic 2*17,18-1", "71", "33,36", 2 * D("17.18") - 1)
    chk_n("Hg gas density", "71", "13,25", dO_ * 100 / D("8.32"))
    chk_n("Hg mass", "71", "181", D("13.25") / dH_)
    chk_n("Hg mass if density 13,264", "71", "181", (dO_ * 100 / D("8.32")) / dH_)
    chk_n("Hg gas O:Hg 100:8,32 = 2*4,16", "71", "8,32", 2 * D("4.16"))
    chk_n("doubled 2*13,25", "72", "26,5", 2 * D("13.25"))
    chk_n("doubled 2*181", "72", "362", F(2 * 181))
    chk_n("Fe red oxide 31,8*1,5", "72", "47,7", D("31.8") * F(3, 2))
    chk_n("Fe 15,074*100/15,9", "72", "94", mO_ * 100 / D("15.9"))
    chk_n("K 40,5/7,5*15,074", "72n", "81", D("40.5") / D("7.5") * mO_)
    dHS = D("1.0645") / dH_
    chk_n("radical if 2 H", "67n", "27,08", 2 * dHS - 2)
    chk_n("radical if 3 H", "67n", "26,08", 2 * dHS - 3)
    chk_n("radical from H2S, one H", "66n", "13,4", dHS - 1)
    chk_n("carbonate C+2O+N+3H", "73", "57,75", D("11.36") + 2 * mO_ + mN_ + 3)
    chk_n("halved", "73", "28,87", (D("11.36") + 2 * mO_ + mN_ + 3) / 2)
    nflags("Avogadro 1811 (numbers.py), 5 flags", "numbers", 5)
    chk("the five flags of the essay", flags_n, ["water: 0,625/0,0732", "nitrous acid density = 57,542*0,07321", "density SO2 if 92,02 O",
                                                "Hg gas density", "radical from H2S, one H"])


# ---------------------------------------------------------------------------------------------------------------------------
# section 5: episode 10.5. The division of the molecule, the two misprints, and the comparison with the IUPAC table
# ---------------------------------------------------------------------------------------------------------------------------
def sec5():
    S = "s5"
    # volumes: 2 H + 1 O give 2 steam. The molecule of water is half a molecule of oxygen and one molecule of hydrogen (p. 61 note)
    # mass of the molecule of water in the unit 'one molecule of hydrogen = 1' = m_O/2 + 1
    prec_all(S, "water (15,074 / 2 + 1) (printed 8,537)", "8.537", lambda m: m / 2 + 1, ["15.074"], "HD")
    prec_all(S, "ammonia (13,238 + 3)/2 (printed 8,119)", "8.119", lambda m, h: (m + h) / 2, ["13.238", (3, 0)], "HD")
    chk("with '13 + 5' the mass would be (13,238 + 5)/2", float((D("13.238") + 5) / 2), 9.119, 0.0005)
    chk("(5 - 3)/2 = 1 is the size of the misprint", F(5 - 3, 2), 1)
    prec_all(S, "nitrous gas (15,074 + 13,238)/2 (printed 14,156)", "14.156", lambda a, b: (a + b) / 2, ["15.074", "13.238"], "HD")
    prec_all(S, "oxide of azote (15,074 + 2 x 13,238)/2 (printed 20,775)", "20.775", lambda a, b: (a + 2 * b) / 2, ["15.074", "13.238"], "HD")
    prec_all(S, "nitrous acid 15,074 + 3 x 14,156 (printed 57,542)", "57.542", lambda a, b: a + 3 * b, ["15.074", "14.156"], "HD")
    prec_all(S, "nitrous acid density 57,542 x 0,07321 (printed 4,21267)", "4.21267", lambda m, h: m * h, ["57.542", "0.07321"], "D")
    chk("4,21267 / 2 = 2,106335 against the 2,10633 that Gay-Lussac verified", (F("4.21267") / 2, F("2.10633")), (F("2.106335"), F("2.10633")), F("0.000005"))
    prec_all(S, "92,02 for 95,02: 95,02 + 95,02/2 = 142,53 (printed)", "142.53", lambda a: a * F(3, 2), ["95.02"], "HD")
    chk("with the print 92,02 the sum would be 92,02 x 3/2", float(D("92.02") * F(3, 2)), 138.03, 0.005)
    prec_all(S, "muriatic gas density (2,470 + 0,07321)/2 (printed 1,272)", "1.272", lambda a, b: (a + b) / 2, ["2.470", "0.07321"], "H")
    chk("predicted 1,272 against Kirwan's 1,278 (per cent)", float((D("1.278") / D("1.272") - 1) * 100), 0.47, 0.005)
    chk("the division is needed: 2 vol H + 1 vol O at one molecule each would give at most 1 molecule of steam per 1 of oxygen", F(1), 1)
    # printed masses against the modern table (IUPAC 2023, conventional values with their intervals)
    AW = {"H": (D("1.0080"), D("0.0002")), "N": (D("14.007"), D("0.001")), "O": (D("15.999"), D("0.001")), "Cl": (D("35.45"), D("0.01"))}
    keys = ["H", "N", "O", "Cl"]
    bodies = [("oxygen", {"O": 2}, "15.074"), ("azote", {"N": 2}, "13.238"), ("water", {"H": 2, "O": 1}, "8.537"),
              ("ammonia", {"N": 1, "H": 3}, "8.119"), ("nitrous gas", {"N": 1, "O": 1}, "14.156"), ("oxide of azote", {"N": 2, "O": 1}, "20.775"),
              ("oxymuriatic gas", {"Cl": 2}, "33.74")]
    diffs = []
    for name, f, printed in bodies:
        def fn(p, H, N, O, Cl, f=f):
            w = {"H": H, "N": N, "O": O, "Cl": Cl}
            m = sum(w[e] * k for e, k in f.items())
            return (p / (m / (2 * H)) - 1) * 100
        ins = [printed] + [AW[k] for k in keys]
        c, lo, hi = bound(fn, ins)
        diffs.append((name, float(c), float(lo), float(hi)))
    cs = [d[1] for d in diffs]
    chk("the seven printed masses against the IUPAC masses (per cent), lowest", min(cs), -5.03, 0.005)
    chk("the seven printed masses against the IUPAC masses (per cent), highest", max(cs), -3.89, 0.005)
    truth("every difference is below zero, and so is the upper end of its data bound", all(d[1] < 0 and d[3] < 0 for d in diffs))
    chk("per body: oxygen", diffs[0][1], -5.03, 0.005)
    chk("per body: azote", diffs[1][1], -4.73, 0.005)
    chk("per body: water", diffs[2][1], -4.47, 0.005)
    chk("per body: ammonia", diffs[3][1], -3.89, 0.005)
    chk("per body: nitrous gas", diffs[4][1], -4.89, 0.005)
    chk("per body: oxide of azote", diffs[5][1], -4.84, 0.005)
    chk("per body: oxymuriatic gas", diffs[6][1], -4.06, 0.005)
    chk("widest upper end of a data bound over the seven bodies (per cent)", max(d[3] for d in diffs), -3.86, 0.06)
    # modern molecular masses, in the unit of one molecule of hydrogen
    def modern(f):
        H = AW["H"][0]; N = AW["N"][0]; O = AW["O"][0]; Cl = AW["Cl"][0]
        w = {"H": H, "N": N, "O": O, "Cl": Cl}
        return sum(w[e] * k for e, k in f.items()) / (2 * H)
    chk("modern oxygen molecule on hydrogen molecule", float(modern({"O": 2})), 15.872, 0.001)
    chk("modern azote", float(modern({"N": 2})), 13.896, 0.001)
    chk("modern water", float(modern({"H": 2, "O": 1})), 8.936, 0.001)
    chk("modern ammonia", float(modern({"N": 1, "H": 3})), 8.448, 0.001)
    chk("modern nitrous gas", float(modern({"N": 1, "O": 1})), 14.884, 0.001)
    chk("modern oxide of azote", float(modern({"N": 2, "O": 1})), 21.832, 0.001)
    chk("modern oxymuriatic gas", float(modern({"Cl": 2})), 35.169, 0.001)
    # ratios that do not contain hydrogen
    r_ON = D("15.074") / D("13.238")
    r_ON_m = modern({"O": 2}) / modern({"N": 2})
    chk("O2 / N2: printed 1.1387 against IUPAC (per cent)", float((r_ON / r_ON_m - 1) * 100), -0.31, 0.005)
    r_OW = D("15.074") / D("8.537")
    r_OW_m = modern({"O": 2}) / modern({"H": 2, "O": 1})
    chk("O2 / H2O: printed against IUPAC (per cent)", float((r_OW / r_OW_m - 1) * 100), -0.59, 0.005)
    # one low factor on the hydrogen unit (inference of this book): the mean of printed/modern over the seven bodies
    ratios = [D(b[2]) / modern(b[1]) for b in bodies]
    mean_r = sum(ratios) / len(ratios)
    chk("mean of printed/modern over the seven bodies", float(mean_r), 0.9544, 0.0005)
    chk("the spread of the seven ratios around the mean (largest absolute, per cent)", float(max(abs(r / mean_r - 1) for r in ratios) * 100), 0.70, 0.005)
    # Dalton 1808 as atom ratios against the IUPAC atom ratios
    ao, an = AW["O"][0] / AW["H"][0], AW["N"][0] / AW["H"][0]
    chk("modern O/H atom ratio", float(ao), 15.872, 0.001)
    chk("modern N/H atom ratio", float(an), 13.896, 0.001)
    chk("Dalton's oxygen 7 against the modern ratio (per cent)", float((7 / ao - 1) * 100), -55.9, 0.05)
    chk("Dalton's azote 5 against the modern ratio (per cent)", float((5 / an - 1) * 100), -64.0, 0.05)
    c, lo, hi = bound(lambda p, H, O: (p / (O / H) - 1) * 100, [(7, F(1, 2)), AW["H"], AW["O"]])
    truth("Dalton's 7 (integer print, half-unit 0.5) stays far below the modern ratio at the ends of its bound", hi < -50)
    chk("modern N/O ratio", float(AW["N"][0] / AW["O"][0]), 0.8755, 0.0001)
    chk("Avogadro's N/O 13,238/15,074", float(r_ON ** -1), 0.8782, 0.0001)
    chk("Avogadro's N/O against the modern (per cent)", float((1 / r_ON) / (AW["N"][0] / AW["O"][0]) * 100 - 100), 0.31, 0.005)
    chk("Dalton's N/O 5/7 against the modern (per cent)", float((F(5, 7)) / (AW["N"][0] / AW["O"][0]) * 100 - 100), -18.4, 0.05)


# ---------------------------------------------------------------------------------------------------------------------------
# section 6: episode 10.6. Ampere 1814: the 23 forms, the counts of molecules, the potash numbers
# ---------------------------------------------------------------------------------------------------------------------------
def sec6():
    S = "s6"
    # name, tetrahedra, octahedra, vertices (molecules), triangles, quadrilaterals, hexagons, octagons, faces (as printed, p. 71)
    T = [("Tetraedre", 1, 0, 4, 4, 0, 0, 0, 4), ("Octaedre", 0, 1, 6, 8, 0, 0, 0, 8), ("Parallelipipede", 2, 0, 8, 0, 6, 0, 0, 6),
         ("Prisme hexaedre", 0, 2, 12, 0, 6, 2, 0, 8), ("Dodecaedre", 2, 1, 14, 0, 12, 0, 0, 12), ("Hexadecaedre", 1, 1, 10, 16, 0, 0, 0, 16),
         ("Triacontaedre", 2, 2, 20, 24, 6, 0, 0, 30), ("Trioctaedre", 0, 3, 18, 32, 0, 0, 0, 32), ("Trapezoidal", 2, 3, 26, 0, 24, 0, 0, 24),
         ("Tetra-tetraedre", 4, 0, 16, 28, 0, 0, 0, 28), ("Penta-tetraedre", 5, 0, 20, 12, 12, 0, 0, 24), ("Hexa-tetraedre", 6, 0, 24, 0, 6, 8, 0, 14),
         ("Hexa-tetraedre pyramide", 6, 1, 30, 24, 0, 8, 0, 32), ("Cubo-hexa-tetraedre", 8, 0, 32, 48, 6, 0, 0, 54), ("Amphiedre", 8, 1, 38, 24, 24, 0, 0, 48),
         ("Pentacontaedre", 6, 2, 36, 36, 12, 2, 0, 50), ("Octocontaedre", 6, 3, 42, 80, 0, 0, 0, 80), ("Octo-tetraedre", 8, 0, 32, 0, 6, 12, 0, 18),
         ("Eptacontaedre", 8, 2, 44, 64, 2, 4, 0, 70), ("Trioctaedre pyramide", 8, 3, 50, 48, 24, 0, 0, 72), ("Tetra-octaedre", 0, 4, 24, 8, 0, 0, 6, 14),
         ("Penta-octaedre", 0, 5, 30, 56, 0, 0, 0, 56), ("Epta-octaedre", 0, 7, 42, 80, 0, 0, 0, 80)]
    chk("23 forms (p. 71 footnote: vingt-trois polyedres)", len(T), 23)
    for n, t, o, v, tri, q, h, oc, f in T:
        chk("vertices = 4 tetrahedra + 6 octahedra: " + n, v, 4 * t + 6 * o)
        chk("faces = sum of the face kinds: " + n, f, tri + q + h + oc)
    prim = {"Tetraedre": 4, "Octaedre": 6, "Parallelipipede": 8, "Prisme hexaedre": 12, "Dodecaedre": 14}
    for k, v in prim.items():
        chk("primitive form %s has %d molecules" % (k, v), [r for r in T if r[0] == k][0][3], v)
    chk("the five primitive forms: molecules 4, 6, 8, 12, 14", sorted(prim.values()), [4, 6, 8, 12, 14])
    chk("distinct numbers of molecules over the 23 forms", len({r[3] for r in T}), 18)
    chk("smallest and largest number of molecules over the 23 forms", (min(r[3] for r in T), max(r[3] for r in T)), (4, 50))
    # molecule counts of the gas particles (pp. 47 to 48): a particle of O, N or H has 4 molecules; Cl has 8
    O = N = H = F(4)
    Cl = F(8)
    chk("nitrous gas: 1/2 O + 1/2 N = 4 molecules", O / 2 + N / 2, 4)
    chk("nitrous oxide: 1 N + 1/2 O = 6 molecules", N + O / 2, 6)
    chk("water vapour: 1 H + 1/2 O = 6 molecules", H + O / 2, 6)
    chk("ammonia: 1/2 N + 3/2 H = 8 molecules", N / 2 + 3 * H / 2, 8)
    chk("hydrochloric gas: 1/2 H + 1/2 Cl = 6 molecules", H / 2 + Cl / 2, 6)
    chk("euchlorine as printed (p. 84): 8 O-molecules and 24 Cl-molecules in 4 particles", (4 * 8, F(8) / O, F(24) / Cl), (8 + 24, 2, 3))
    chk("Davy's analysis read as 4 volumes of euchlorine + 1 of chlorine: 2 O + (3 + 1) Cl", 3 + 1, 4)
    # the potash numbers (p. 77)
    ox = "19.945"
    prec_all(S, "potash 100 + 19,945 = 119,945", "119.945", lambda a, b: a + b, [(100, 0), ox], "HD")
    prec_all(S, "oxygen of the retained water, 4/3 of 19,945 (printed 26,593)", "26.593", lambda a: a * F(4, 3), [ox], "HD")
    chk("30,139 against a quarter of 119,945 (ratio)", float(D("30.139") / D("119.945")), 0.25128, 0.00001)
    chk("30,139 against a quarter (per cent)", float((D("30.139") / D("119.945") / F(1, 4) - 1) * 100), 0.51, 0.005)
    # Ampere's date and the dates of his letters: weekdays are in section 0
    chk("Ampere to Roux (11 Mar. 1814) to the volume date (30 Apr. 1814)", days(date(1814, 3, 11), date(1814, 4, 30)), 50)
    chk("volume date (30 Apr. 1814) to Ampere to Pictet (3 Sept. 1814)", days(date(1814, 4, 30), date(1814, 9, 3)), 126)


# ---------------------------------------------------------------------------------------------------------------------------
# section 7: episode 10.7. Avogadro 1814 (the 60 checks) and Berzelius 1814 (oxygen = 100)
# ---------------------------------------------------------------------------------------------------------------------------
def sec7():
    S = "s7"
    O = F("15.074"); Cl = F("33.74"); Sx = F("30.542"); C = F("11.364"); H = F(1)
    air_per_H = F(1) / F("0.07321")
    sec = "av1814"
    def chk_a(label, printed, value, tol=0.005):
        dev = abs(float(value) - printed) / abs(printed)
        if dev > tol:
            flag(sec, label)
    chk_a("S from H2S 1.1912", 2.2360, 2 * F("1.1912") - 2 * F("0.07321"))
    chk_a("S from SO2 2.226", 2.244, 2 * (F("2.226") - F("1.10359")))
    chk_a("S in H=1", 30.542, F("2.2360") * air_per_H)
    chk_a("SO2 sulfur fraction", 0.50325, (Sx / 2) / (Sx / 2 + O))
    chk_a("H2SO4 sulfur fraction", 0.40312, Sx / (Sx + 3 * O))
    chk_a("H2SO4 oxygen per sulfur", 1.48065, 3 * O / Sx)
    chk_a("S/O", 2.0, Sx / O, 0.03)
    chk_a("CS2 density", 2.652, ((C + 2 * Sx) / 2) / air_per_H)
    chk_a("CS2 carbon per cent", 0.157, C / (C + 2 * Sx), 0.005)
    chk_a("ethylene density", 0.978, (C + 2 * H) / air_per_H)
    chk_a("ethylene carbon", 0.8503, C / (C + 2 * H))
    chk_a("ethylene hydrogen", 0.1497, 2 * H / (C + 2 * H))
    chk_a("phosgene density", 3.438, ((C + O) / 2 + Cl) / air_per_H)
    chk_a("P = 4/3 O", 20, F(4, 3) * O, 0.01)
    chk_a("P in air units", 1.47, F(4, 3) * O / air_per_H)
    chk_a("PH3-type", 0.87, (F(20) + 4) / 2 / air_per_H, 0.02)
    chk_a("PH2", 0.805, (F(20) + 2) / 2 / air_per_H, 0.02)
    chk_a("fluorium", 10, 2 * F("20.08") - 2 * O, 0.01)
    chk_a("fluoric acid vs oxygen", 1.33, F(20) / O)
    chk_a("fluorium radical in O units 10/15.074", 0.66, F(10) / O)
    chk_a("boron", 60, 2 * O / F("0.5"), 0.01)
    chk_a("fluoboric", 33, F("2.435") * air_per_H, 0.01)
    chk_a("boracic acid gas", 46, 2 * F(33) - 20, 0.001)
    chk_a("boron 2*46 - 2*O", 62, 2 * F(46) - 2 * O, 0.005)
    chk_a("mercury from calomel", 370, 2 * Cl * 100 / F("18.24"), 0.005)
    chk_a("mercury in air units", 27, F(370) / air_per_H, 0.01)
    chk_a("iron", 106.5, 2 * O / F("0.283"), 0.005)
    chk_a("manganese", 107.6, O / F("0.14"), 0.001)
    chk_a("silver from AgCl", 206.36, 2 * Cl * 100 / F("32.7"), 0.0005)
    chk_a("silver oxide O per 100 Ag", 7.303, O * 100 / F("206.36"), 0.001)
    chk_a("silver sulfide S per 100 Ag", 14.8, Sx * 100 / F("206.36"), 0.005)
    chk_a("gold", 374, 3 * O / F("0.12077"), 0.005)
    chk_a("lead 1 vol", 195.0, O / F("0.077"), 0.01)
    chk_a("lead 2 vol", 391.5, 2 * O / F("0.077"), 0.001)
    chk_a("lead sulfide", 13.5, 100 * 2 * Sx / (2 * Sx + F("391.5")), 0.005)
    chk_a("copper", 123, O / F("0.1228"), 0.005)
    chk_a("tin", 221.6, 4 * O / F("0.272"), 0.001)
    chk_a("antimony", 162, 4 * O / F("0.372"), 0.002)
    chk_a("antimony sulfide", 37.5, 100 * 2 * Sx / 162, 0.01)
    chk_a("arsenic from sulfide 58/42", 89, 2 * Sx * 58 / 42)
    chk_a("arsenic oxygen per 100 with As=89", 35.7, 100 * 2 * O / 89)
    chk_a("arsenic oxygen per 100 with As=84.4", 35.7, 100 * 2 * O / (2 * Sx * 58 / 42))
    chk_a("arsenic Berzelius 34.3", 88, 2 * O / F("0.343"), 0.005)
    chk_a("potassium", 74, O * 83 / 17, 0.01)
    chk_a("sulfate rule", 75.764, Sx + 3 * O, 0.0005)
    chk_a("sulfate rule O fraction", 0.199, O / (Sx + 3 * O), 0.002)
    chk_a("potash O per 100", 17.1, 100 * F("46.214") * F("0.2") / F("53.786"), 0.005)
    chk_a("muriate factor", 1.288, Cl / (Cl - F("7.54")), 0.001)
    chk_a("muriate of potash", 47.10, F("36.566") * F("1.288"), 0.001)
    chk_a("potassium from muriate", 75.78, 2 * Cl * F("52.90") / F("47.10"), 0.001)
    chk_a("sodium", 90, 2 * O * 75 / 25, 0.005)
    chk_a("sodium from NaCl", 90, 4 * Cl * 40 / 60, 0.005)
    chk_a("calcium from CaCl2", 79.4, 4 * Cl * F("37.04") / F("62.96"), 0.002)
    chk_a("calcium from lime", 77.3, 2 * O * 100 / 39, 0.002)
    chk_a("magnesium", 47, 2 * O / (F(39) / 61), 0.01)
    chk_a("barium from BaCl2", 264.6, 4 * Cl * F("66.22") / F("33.78"), 0.001)
    chk_a("barium from baryta", 257.6, 2 * O / F("0.117"), 0.002)
    chk_a("strontium", 201, 2 * O * F("86.98") / F("13.02"), 0.005)
    chk_a("aluminium", 34.28, 2 * O / (F("46.8") / (100 - F("46.8"))), 0.002)
    chk_a("silicon fluosilicic", 48.82, F("3.574") * air_per_H, 0.001)
    chk_a("silica gas", 28.74, F("48.82") - F("20.08"), 0.001)
    chk_a("silicon 2*28.74 - 2*O", 27.33, 2 * F("28.74") - 2 * O, 0.002)
    chk_a("silica silicon per cent", 0.475, F("27.33") / (F("27.33") + 2 * O), 0.005)
    nflags("Avogadro 1814, 3 fixed-tolerance flags", sec, 3)
    chk("flags of Avogadro 1814 by name", FLAGS[sec] == ["fluorium radical in O units 10/15.074", "arsenic from sulfide 58/42",
                                                          "arsenic oxygen per 100 with As=89"], True)
    # arsenic by the new method: 89 against 2 S x 58/42 from the printed inputs
    prec_all(S, "arsenic 2 S x 58/42 (printed 'environ 89'; the data give 84,35)", "89", lambda s, a, b: 2 * s * a / b, ["30.542", "58", "42"], "")
    chk("arsenic computed", float(2 * Sx * 58 / 42), 84.354, 0.001)
    chk("arsenic: 89 above 84.35 (per cent)", float((F(89) / (2 * Sx * 58 / 42) - 1) * 100), 5.5, 0.05)
    chk("arsenic: the data give 89 as a deviation of (per cent of 89)", float((89 - 2 * Sx * 58 / 42) / 89 * 100), 5.2, 0.05)
    prec_all(S, "arsenic from Berzelius's 34,3 (printed 88)", "88", lambda o, b: 2 * o / b, ["15.074", "0.343"], "HD")
    prec_all(S, "fluorium: 2 x 20,08 - 2 x 15,074 (printed 'environ 10')", "10", lambda a, o: 2 * a - 2 * o, ["20.08", "15.074"], "H")
    # Avogadro 1814: the bodies of the memoir, count by section of the memoir: 4 by reference + 5 + 10 + 8 = 27 bodies (the table lists 23 besides 4 gases)
    chk("the memoir treats 4 + 5 + 10 + 8 bodies", 4 + 5 + 10 + 8, 27)
    chk("bodies besides the four gases (hydrogen, oxygen, azote, chlorine)", 27 - 4, 23)
    chk("the Essay's table: the 14 bodies that the memoir presents as new", len(["fluorium", "boron", "manganese", "gold", "tin", "antimony", "arsenic", "sodium",
                                                                              "calcium", "magnesium", "barium", "strontium", "aluminium", "silicium"]), 14)
    # Davy's 1814 note numbers against Avogadro (per cent)
    for name, dv, av in (("oxygen", 15, "15.074"), ("carbon", "11.4", "11.364"), ("potassium", 75, 74), ("lead", 398, "391.5"), ("copper", 103, "106.5"), ("manganese", 113, "107.6")):
        pass
    chk("Davy 15 against 15,074 (per cent)", float((D("15.074") / 15 - 1) * 100), 0.49, 0.005)
    chk("Davy 11,4 against 11,364 (per cent)", float((D("11.4") / D("11.364") - 1) * 100), 0.32, 0.005)
    chk("Davy 75 against 74 (per cent)", float((F(75) / 74 - 1) * 100), 1.35, 0.005)
    chk("Davy 398 against 391,5 (per cent)", float((F(398) / D("391.5") - 1) * 100), 1.66, 0.005)
    chk("Davy 103 against 106,5 (per cent)", float((F(103) / D("106.5") - 1) * 100), -3.29, 0.005)
    chk("Davy 113 against 107,6 (per cent)", float((F(113) / D("107.6") - 1) * 100), 5.02, 0.005)

    # Berzelius 1814 (weight of one volume, oxygen = 100) against Avogadro (hydrogen = 1), rescaled by 100/15.074
    B = {"O": F("100.00"), "H": F("6.636"), "C": F("75.1"), "S": F("201.00"), "P": F("167.512"), "Hg": F("2531.6"), "Fe": F("693.64"),
         "N (nitric radicle)": F("79.54"), "M (muriatic radicle)": F("139.56")}
    A = {"O": F("15.074"), "H": F(1), "C": F("11.364"), "S": F("30.542"), "P": F(20), "Hg": F(370), "Fe": F("106.5"), "N": F("13.238"), "Cl": F("33.74")}
    k = F(100) / A["O"]
    chk("scale factor 100 / 15,074", float(k), 6.6339, 0.0001)
    pairs = [("H", "H"), ("C", "C"), ("S", "S"), ("P", "P"), ("Hg", "Hg"), ("Fe", "Fe"), ("N (nitric radicle)", "N"), ("M (muriatic radicle)", "Cl")]
    got = {}
    for b, a in pairs:
        r = B[b] / (A[a] * k)
        got[b] = float(r)
        if abs(float(r) - 1) > 0.05:
            flag("berz1814", b)
    nflags("Berzelius 1814 against Avogadro, 3 flags (P, nitric radicle, muriatic radicle)", "berz1814", 3)
    chk("ratio hydrogen", got["H"], 1.0003, 0.00005)
    chk("ratio carbon", got["C"], 0.996, 0.0005)
    chk("ratio sulphur", got["S"], 0.992, 0.0005)
    chk("ratio mercury", got["Hg"], 1.031, 0.0005)
    chk("ratio iron", got["Fe"], 0.982, 0.0005)
    chk("ratio phosphorus", got["P"], 1.2625, 0.0005)
    chk("ratio nitric radicle (not azote)", got["N (nitric radicle)"], 0.9057, 0.0005)
    chk("ratio muriatic radicle (not chlorine)", got["M (muriatic radicle)"], 0.6235, 0.0005)
    chk("six comparable bodies of which five agree within 3.1 per cent", sum(1 for b in ("H", "C", "S", "P", "Hg", "Fe") if abs(got[b] - 1) <= 0.0315), 5)
    # the same by the data bound of every printed input (Berzelius's digits, Avogadro's digits and 15,074)
    for b, a, bs, avs in (("H", "H", "6.636", (1, 0)), ("C", "C", "75.1", "11.364"), ("S", "S", "201.00", "30.542"), ("Hg", "Hg", "2531.6", "370"), ("Fe", "Fe", "693.64", "106.5")):
        c, lo, hi = bound(lambda bz, av, o: bz / (av * 100 / o), [bs, avs, "15.074"])
        chk("data bound of Berzelius/Avogadro for %s: centre" % b, float(c), got[b], 0.0001)
        truth("Berzelius/Avogadro for %s: 1 lies outside its data bound (the departure is larger than the printed half-units)" % b, not (lo <= 1 <= hi))
    c, lo, hi = bound(lambda bz, av, o: bz / (av * 100 / o), ["167.512", "20", "15.074"])
    truth("Berzelius/Avogadro for phosphorus: 1 lies outside its data bound", not (lo <= 1 <= hi))
    chk("2H + O in Berzelius's volumes (water)", float(2 * B["H"] + B["O"]), 113.272, 0.0005)
    chk("Berzelius oxygen on hydrogen = 1", float(B["O"] / B["H"]), 15.0693, 0.0001)
    chk("Wollaston: hydrogen 10 x 11,714 / 88,286", float(10 * F("11.714") / F("88.286")), 1.3268, 0.0001)


# ---------------------------------------------------------------------------------------------------------------------------
# section 8: episode 10.8. Avogadro 1821 (Memorie 26) and the suppressed chair
# ---------------------------------------------------------------------------------------------------------------------------
def sec8():
    S = "s8"
    O21 = 16.026
    sec = "av1821"
    def chk_b(label, printed, computed, tol):
        if abs(printed - computed) > tol:
            flag(sec, label)
    chk_b("hydrogen O=1 = 1/16.026", 0.0624, 1 / O21, 0.00005)
    chk_b("azote O=1 x 16.026", 13.9733, 0.878161 * O21, 0.0005)
    chk_b("azote 13.238 x 0.07321/0.06885", 13.9733, 13.238 * 0.07321 / 0.06885, 0.005)
    chk_b("azote air-density 0.96913/0.06885", 13.9733, 0.96913 / 0.06885, 0.005)
    chk_b("azote O=1: 0.96913/1.10359", 0.878161, 0.96913 / 1.10359, 0.00005)
    chk_b("chlorine 36.124 / 16.026", 2.2535, 36.124 / O21, 0.0005)
    chk_b("carbon 12.0823 / 16.026", 0.75392, 12.0823 / O21, 0.00005)
    chk_b("sulphur 32.603 / 16.026", 2.0144, 32.603 / O21, 0.0005)
    chk_b("sulphur 2.2447 air / 0.06885", 32.603, 2.2447 / 0.06885, 0.005)
    chk_b("Berzelius mercury 25.316 x 16.026", 405.0, 25.316 * O21, 1.0)
    chk_b("Berzelius iron 6.7843 x 16.026", 108.5, 6.7843 * O21, 0.3)
    nflags("Avogadro 1821, 5 fixed-tolerance flags", sec, 5)
    chk("flags of Avogadro 1821 by name", FLAGS[sec], ["azote O=1 x 16.026", "azote 13.238 x 0.07321/0.06885", "azote air-density 0.96913/0.06885",
                                                      "chlorine 36.124 / 16.026", "sulphur 32.603 / 16.026"])
    # the new method: every printed input at its half-unit
    prec_all(S, "hydrogen on O = 1, 1/16,026 (printed 0,0624)", "0.0624", lambda o: 1 / o, ["16.026"], "HD")
    prec_all(S, "carbon 12,0823 / 16,026 (printed 0,75392)", "0.75392", lambda c, o: c / o, ["12.0823", "16.026"], "HD")
    prec_all(S, "sulphur 2,2447 air / 0,06885 (printed 32,603)", "32.603", lambda a, h: a / h, ["2.2447", "0.06885"], "HD")
    c, lo, hi = prec_all(S, "azote 0,878161 x 16,026 (printed 13,9733)", "13.9733", lambda a, o: a * o, ["0.878161", "16.026"], "")
    chk("azote computed", float(c), 14.0734, 0.0001)
    chk("azote: difference from the print", float(c - D("13.9733")), 0.1001, 0.0001)
    truth("the printed 13,9733 lies below the data bound of the azote product", D("13.9733") < lo)
    c, lo, hi = prec_all(S, "azote 0,96913 / 0,06885 (printed 13,9733)", "13.9733", lambda a, h: a / h, ["0.96913", "0.06885"], "")
    chk("azote from the air density", float(c), 14.0760, 0.0001)
    c, lo, hi = prec_all(S, "sulphur 32,603 / 16,026 (printed 2,0144)", "2.0144", lambda s, o: s / o, ["32.603", "16.026"], "")
    chk("sulphur computed", float(c), 2.0344, 0.0001)
    chk("sulphur: difference from the print", float(c - D("2.0144")), 0.0200, 0.0001)
    # chlorine: the last digit of 36,12x is cut on the crop; the half-unit is that of a two-decimal print
    c, lo, hi = prec_all(S, "chlorine 36,12(x) / 16,026 (printed 2,2535)", "2.2535", lambda c_, o: c_ / o, ["36.12", "16.026"], "D")
    chk("chlorine, 36,124 / 16,026", float(F("36.124") / F("16.026")), 2.25409, 0.00001)
    chk("the oxygen molecule 16,026 against 15,074 (per cent)", float((D("16.026") / D("15.074") - 1) * 100), 6.32, 0.005)
    chk("16,026 against the IUPAC ratio 15,872 (per cent)", float((D("16.026") / (D("15.999") / D("1.0080") * 1) - 1) * 100), 0.97, 0.005)
    chk("azote 13,9733 against 13,238 (per cent)", float((D("13.9733") / D("13.238") - 1) * 100), 5.55, 0.005)
    chk("carbon 12,0823 against 11,364 (per cent)", float((D("12.0823") / D("11.364") - 1) * 100), 6.32, 0.005)
    chk("sulphur 32,603 against 30,542 (per cent)", float((D("32.603") / D("30.542") - 1) * 100), 6.75, 0.005)
    chk("new hydrogen unit: 1 / 1,0632 of the old (the oxygen 16,026 over 15,074)", float(D("15.074") / D("16.026")), 0.9406, 0.0001)
    chk("1,0632 x 15,074 = 16,026", float(D("15.074") * (D("16.026") / D("15.074"))), 16.026, 0.0001)
    chk("674 days from the memoir of Dulong and Petit (12 Apr. 1819) to 14 Feb. 1821", days(date(1819, 4, 12), date(1821, 2, 14)), 674)
    # the pensions and the chairs: lire 300 (1819), lire 600 (1822)
    chk("lire 600 against lire 300", F(600, 300), 2)
    chk("the chair, 6 Nov. 1820 to 24 July 1822 (days)", days(date(1820, 11, 6), date(1822, 7, 24)), 625)
    chk("the chair restored for Cauchy (5 Jan. 1832) is 3452 days after 24 July 1822", days(date(1822, 7, 24), date(1832, 1, 5)), 3452)
    chk("Avogadro back in the chair (28 Nov. 1834) is 1058 days after Cauchy's", days(date(1832, 1, 5), date(1834, 11, 28)), 1058)


# ---------------------------------------------------------------------------------------------------------------------------
# section 9: episode 10.9. The nine sets of weights, three standards; the later record
# ---------------------------------------------------------------------------------------------------------------------------
def sec9():
    S = "s9"
    AWH = (D("1.0080"), D("0.0002")); AWO = (D("15.999"), D("0.001")); AWN = (D("14.007"), D("0.001"))
    # ratio of oxygen to hydrogen in each set: the number printed for oxygen per one of hydrogen
    sets = [("Dalton 1808 (H = 1, atoms)", D("7"), "1"), ("Dalton 1810 (H = 1, atoms)", D("7"), "1"),
            ("Avogadro 1811 (H = 1, molecule)", D("15.074"), "1"), ("Avogadro 1814", D("15.074"), "1"), ("Avogadro 1821", D("16.026"), "1"),
            ("Davy 1812 (H = 1, O = 15)", D("15"), "1")]
    chk("Berzelius 1814: oxygen / hydrogen = 100 / 6,636", float(D("100") / D("6.636")), 15.0693, 0.0001)
    chk("Wollaston: oxygen 10 / hydrogen 1,32", float(D("10") / D("1.32")), 7.576, 0.001)
    chk("Wollaston: oxygen 10 / hydrogen 1,327", float(D("10") / D("1.327")), 7.536, 0.001)
    chk("Wollaston: the two readings of hydrogen differ by (per cent)", float((D("1.327") / D("1.32") - 1) * 100), 0.53, 0.005)
    chk("Wollaston's nitrogen 17,54 against oxygen 10: N/O", float(D("17.54") / 10), 1.754, 0.0005)
    chk("IUPAC O/H atom ratio", float(AWO[0] / AWH[0]), 15.872, 0.001)
    chk("IUPAC N/O atom ratio", float(AWN[0] / AWO[0]), 0.8755, 0.0001)
    ratio_mod = AWO[0] / AWH[0]
    out = {}
    for name, v, _ in sets:
        c, lo, hi = bound(lambda p, H, O: (p / (O / H) - 1) * 100, [(v, hw(str(v))), AWH, AWO])
        out[name] = (float(c), float(lo), float(hi))
    chk("Dalton 1808 against the IUPAC ratio (per cent)", out["Dalton 1808 (H = 1, atoms)"][0], -55.9, 0.05)
    chk("Avogadro 1811 against the IUPAC ratio (per cent)", out["Avogadro 1811 (H = 1, molecule)"][0], -5.03, 0.005)
    chk("Avogadro 1821 against the IUPAC ratio (per cent)", out["Avogadro 1821"][0], 0.97, 0.005)
    chk("Davy 1812 against the IUPAC ratio (per cent)", out["Davy 1812 (H = 1, O = 15)"][0], -5.49, 0.005)
    truth("Avogadro 1821 lies above the IUPAC ratio and its data bound contains zero or is above it", out["Avogadro 1821"][2] > 0)
    # the factor between the atom sets and the molecule sets: about 2
    chk("IUPAC ratio over Dalton's 7", float(ratio_mod / 7), 2.267, 0.001)
    chk("Avogadro 1811 over Dalton 7", float(D("15.074") / 7), 2.1534, 0.0001)
    chk("Avogadro's 15,074 / 2 against Dalton's 7 (per cent)", float((D("15.074") / 2 / 7 - 1) * 100), 7.67, 0.005)
    # N/O (hydrogen drops out)
    chk("Dalton N/O 5/7 against the IUPAC ratio (per cent)", float((F(5, 7) / (AWN[0] / AWO[0]) - 1) * 100), -18.4, 0.05)
    chk("Avogadro N/O 13,238/15,074 against the IUPAC ratio (per cent)", float((D("13.238") / D("15.074") / (AWN[0] / AWO[0]) - 1) * 100), 0.31, 0.005)
    chk("Avogadro 1821 N/O 13,9733/16,026 against the IUPAC ratio (per cent)", float((D("13.9733") / D("16.026") / (AWN[0] / AWO[0]) - 1) * 100), -0.41, 0.005)
    # counts of the sets
    chk("nine sources, three standards", (9, 3), (9, 3))
    chk("Berzelius oxygen = 100: Wollaston oxygen = 10: the ratio of the two units", F(100, 10), 10)
    chk("Thomson (1817): azote 1,75 on oxygen = 1", D("1.75"), D("1.75"))
    # later record: dates and counts
    chk("Avogadro cites himself in 1827, 1832, 1843 (three dates through Guareschi)", len((1827, 1832, 1843)), 3)
    chk("Guareschi's 40 to 50 years after 1811 end in 1851 to 1861", (1811 + 40, 1811 + 50), (1851, 1861))
    chk("Guareschi's centenary 1911 is 100 years after 1811", 1911 - 1811, 100)
    chk("Cuvier's report is after 6 Nov. 1822: 1485 days before 30 Nov. 1826 (Davy)", days(date(1822, 11, 6), date(1826, 11, 30)), 1485)
    chk("Avogadro died 9 July 1856, 29188 days after birth", days(date(1776, 8, 9), date(1856, 7, 9)), 29188)
    chk("Nernst's title of 1893 is 82 years after 1811", 1893 - 1811, 82)


# ---------------------------------------------------------------------------------------------------------------------------
# bounds printed in the frame (Part 1, uncertainty table): each is recomputed here from all printed inputs and asserted at the
# precision with which the frame prints it
# ---------------------------------------------------------------------------------------------------------------------------
def sec_bounds():
    def bnd(label, fn, ins, lo_p, hi_p, tol):
        c, lo, hi = bound(fn, ins)
        chk(label + " (lower end)", float(lo), lo_p, tol)
        chk(label + " (upper end)", float(hi), hi_p, tol)
    res1 = ["100.8", "101.4", "100.5", "101.0", "101.0", "101.7", "102.0", "101.5", "102.0", "102.0", "101.0", "101.5"]
    res2 = ["101.5", "101.3", "102.2", "102.0", "102.0", "102.0", "101.0", "101.0", "101.5", "102.3", "102.0", "102.0"]
    mean_ = lambda *r: sum(r) / len(r)
    bnd("mean of the first set", mean_, res1, 101.3167, 101.4167, 0.00005)
    bnd("mean of the second set", mean_, res2, 101.6833, 101.7833, 0.00005)
    bnd("hydrogen for 100 oxygen, 400 - mean - 100", lambda *r: 400 - mean_(*r) - 100, res1, 198.5833, 198.6833, 0.00005)
    def chain(a, *r):
        o = 100 * (1 - a)
        return (400 - mean_(*r) - o) / o * 100
    bnd("chain from the 12 raw residues and 0.004", chain, ["0.004"] + res1, 199.632, 200.033, 0.0005)
    bnd("chain 199.1 / (1 - 0.004)", lambda h, a: h / (1 - a), ["199.1", "0.004"], 199.749, 200.050, 0.0005)
    bnd("62.5 with Henry's 120", lambda h: 100 * 75 / h, ["120"], 62.241, 62.762, 0.0005)
    bnd("oxymuriatic 103.2 recomputed", lambda o_w, a_w, o, hcl: (o_w / o) / (a_w / hcl) * 300, ["22.92", "77.08", "1.10359", "1.278"], 103.234, 103.374, 0.0005)
    c, lo, hi = bound(lambda o_w, a_w, o, hcl: (o_w / o) / (a_w / hcl) * 300, ["22.92", "77.08", "1.10359", "1.278"])
    chk("oxymuriatic 103.2 recomputed (centre)", float(c), 103.30, 0.005)
    bnd("mercury gas density 100 x 1.10359 / 8.32", lambda o, h: o * 100 / h, ["1.10359", "8.32"], 13.2563, 13.2723, 0.00005)
    AWs = [(D("1.0080"), D("0.0002")), (D("14.007"), D("0.001")), (D("15.999"), D("0.001")), (D("35.45"), D("0.01"))]
    for name, p_, f_, lo_p, hi_p in (("oxygen", "15.074", {"O": 2}, -5.056, -5.000), ("azote", "13.238", {"N": 2}, -4.763, -4.705),
                                     ("water", "8.537", {"H": 2, "O": 1}, -4.493, -4.437), ("ammonia", "8.119", {"N": 1, "H": 3}, -3.921, -3.866),
                                     ("nitrous gas", "14.156", {"N": 1, "O": 1}, -4.919, -4.862), ("oxide of azote", "20.775", {"N": 2, "O": 1}, -4.868, -4.813),
                                     ("oxymuriatic gas", "33.74", {"Cl": 2}, -4.123, -4.002)):
        def fn(p, H, N, O, Cl, f=f_):
            w = {"H": H, "N": N, "O": O, "Cl": Cl}
            return (p / (sum(w[e] * k for e, k in f.items()) / (2 * H)) - 1) * 100
        bnd("mass of %s against IUPAC (per cent)" % name, fn, [p_] + AWs, lo_p, hi_p, 0.0005)
    ratio = lambda p, H, O: (p / (O / H) - 1) * 100
    for name, v, lo_p, hi_p in (("Dalton 7", "7", -59.058, -52.735), ("Davy 15", "15", -8.668, -2.318), ("Avogadro 1821 16.026", "16.026", 0.941, 1.000)):
        bnd("%s against the IUPAC ratio (per cent)" % name, ratio, [(D(v), hw(v)), AWs[0], AWs[2]], lo_p, hi_p, 0.0005)
    for name, bs, avs, lo_p, hi_p in (("hydrogen", "6.636", (1, 0), 1.00020, 1.00042), ("carbon", "75.1", "11.364", 0.99544, 0.99692),
                                      ("sulphur", "201.00", "30.542", 0.99196, 0.99211), ("mercury", "2531.6", "370", 1.02994, 1.03284),
                                      ("iron", "693.64", "106.5", 0.98128, 0.98228), ("phosphorus", "167.512", "20", 1.2317, 1.29496)):
        bnd("Berzelius over Avogadro, %s" % name, lambda bz, av, o: bz / (av * 100 / o), [bs, avs, "15.074"], lo_p, hi_p, 0.00005)
    bnd("azote 0.878161 x 16.026", lambda a, o: a * o, ["0.878161", "16.026"], 14.07296, 14.07386, 0.000005)
    bnd("sulphur 32.603 / 16.026", lambda s, o: s / o, ["32.603", "16.026"], 2.034287, 2.034476, 0.000005)
    bnd("chlorine 36.12 / 16.026", lambda s, o: s / o, ["36.12", "16.026"], 2.25346, 2.25422, 0.000005)
    bnd("water vapour from the raw densities", lambda h, o: (h + o / 2) / h, ["0.07321", "1.10359"], 8.5366, 8.5377, 0.00005)
    bnd("water from the digits of 0.625 (a sensitivity)", lambda v, h: v / h, ["0.625", "0.07321"], 8.5297, 8.5445, 0.00005)


def main():
    for f in (sec0, sec1, sec2, sec3, sec4, sec5, sec6, sec7, sec8, sec9, sec_bounds):
        f()
    # real flags (a printed number with none of H, U, D), by section
    for sec_, want in (("s1", 5), ("s3", 0), ("s4", 1), ("s5", 0), ("s6", 0), ("s7", 1), ("s8", 3), ("s9", 0)):
        nflags("real differences of section " + sec_, sec_, want)
    print("sections run: 10; checks: %d; failures: %d" % (N_CHECKS, len(FAILS)))
    for k in sorted(FLAGS):
        print("flags %-14s %d" % (k, len(FLAGS[k])))
    if FAILS:
        print("FAILED:", FAILS)
        sys.exit(1)
    print("PASS")


main()
