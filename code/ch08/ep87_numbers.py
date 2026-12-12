"""code/ch08/ep87_numbers.py -- chapter 8, episode 8.7 (Rumford's Enquiry, Phil. Trans. 94 (1804) pp. 77 to 182; the register of 11 March 1803).
Every number printed in ch08/ep87.md that is not a printed number of a source comes from this file (sections A to G).
Standalone: inline data, Fractions and SymPy only. Run from the book root:  python -X utf8 -I code/ch08/ep87_numbers.py   (prints PASS).
Sources of the inline data: Phil. Trans. 94 (1804), pages seen as images: pp. 83, 88, 93, 94, 95, 97, 99, 100, 139, 140, 145, 146
(scan s3id13528420; leaf = page + 20); dates from the pages named in ep87.md.
Bound rule: a bound is taken from the half unit of the printed inputs (method d), by the corners of the half-unit box.
A range over a premise is a sensitivity, never a bound. prec() flags: H = the print is a rounding (inside half the last printed
unit); U = inside one unit (a truncation or a near miss); D = inside the data bound; empty = none of these.
"""
import itertools
import math
import sys
from datetime import date, timedelta
from fractions import Fraction as F

import sympy as sp

N = 0
FAILS = []
NOTES = []


def chk(label, got, want, tol=0):
    global N
    N += 1
    if abs(F(got) - F(want)) > F(tol):
        FAILS.append(f"{label}: got {float(F(got))} want {float(F(want))}")


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)


def decimals(s):
    s = str(s)
    return len(s.split(".")[1]) if "." in s else 0


def prec(label, printed, computed, expect, data=None, hu=None):
    """Flags of a printed number against a computed one (H, U, D); the flag set must equal expect."""
    global N
    N += 1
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
        FAILS.append(f"prec {label}: flags {got!r} expected {expect!r}, diff {float(d)}")
    NOTES.append((label, str(printed), float(computed), float(d), got))
    return d


def diff(label, printed, computed, size, tol=0):
    global N
    N += 1
    d = F(computed) - F(printed)
    if abs(d - F(size)) > F(tol):
        FAILS.append(f"diff {label}: got {float(d)} want {float(F(size))}")
    return d


def corners(fn, centers, halves):
    vals = [fn(*[c + sg * h for c, sg, h in zip(centers, s, halves)]) for s in itertools.product([-1, 1], repeat=len(centers))]
    return min(vals), max(vals)


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def days(a, b):
    return (b - a).days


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


# Republican calendar: first day of each year (an XII to an XIV) and twelve months of 30 days
RSTART = {12: date(1803, 9, 24), 13: date(1804, 9, 23), 14: date(1805, 9, 23)}
RMONTHS = ["vendemiaire", "brumaire", "frimaire", "nivose", "pluviose", "ventose", "germinal", "floreal", "prairial",
           "messidor", "thermidor", "fructidor"]


def rep(day, month, year):
    return RSTART[year] + timedelta(days=RMONTHS.index(month) * 30 + day - 1)


# ---------------------------------------------------------------------------------------------
# A. Dates, weekdays, Republican dates, intervals (8.260, 8.268)
# ---------------------------------------------------------------------------------------------
def secA():
    for (y, m, d), w in [((1803, 3, 11), "Friday"), ((1803, 3, 12), "Saturday"), ((1803, 12, 15), "Thursday"),
                         ((1803, 12, 23), "Friday"), ((1804, 2, 2), "Thursday"), ((1804, 2, 3), "Friday"),
                         ((1804, 3, 20), "Tuesday"), ((1804, 5, 20), "Sunday"), ((1804, 6, 2), "Saturday"),
                         ((1804, 6, 6), "Wednesday"), ((1804, 6, 26), "Tuesday"), ((1804, 6, 28), "Thursday"),
                         ((1804, 6, 29), "Friday"), ((1804, 1, 22), "Sunday"), ((1804, 2, 7), "Tuesday")]:
        truth(f"weekday {y}-{m}-{d} = {w}", wd(y, m, d) == w)
    truth("2 Feb. 1804 is a Thursday (a meeting day of the Royal Society)", date(1804, 2, 2).weekday() == 3)
    truth("an XII begins 24 Sept. 1803", RSTART[12] == date(1803, 9, 24))
    truth("an XIII begins 23 Sept. 1804", RSTART[13] == date(1804, 9, 23))
    chk("an XII has 365 days (24 Sept. 1803 to 23 Sept. 1804)", days(RSTART[12], RSTART[13]), 365)
    truth("9 Messidor an XII = 28 June 1804", rep(9, "messidor", 12) == date(1804, 6, 28))
    truth("6 Messidor an XII = 25 June 1804", rep(6, "messidor", 12) == date(1804, 6, 25))
    truth("7 Messidor an XII = 26 June 1804", rep(7, "messidor", 12) == date(1804, 6, 26))
    truth("10 Messidor an XII = 29 June 1804", rep(10, "messidor", 12) == date(1804, 6, 29))
    chk("28 June against the 26 June of the contents: 2 days", days(date(1804, 6, 26), rep(9, "messidor", 12)), 2)
    chk("28 June against the 29 June: 1 day", days(rep(9, "messidor", 12), date(1804, 6, 29)), 1)
    chk("11 Mar. 1803 to 2 Feb. 1804", days(date(1803, 3, 11), date(1804, 2, 2)), 328)
    chk("15 Dec. 1803 to 2 Feb. 1804", days(date(1803, 12, 15), date(1804, 2, 2)), 49)
    chk("23 Dec. 1803 to 2 Feb. 1804", days(date(1803, 12, 23), date(1804, 2, 2)), 41)
    chk("2 Feb. to 3 Feb. 1804", days(date(1804, 2, 2), date(1804, 2, 3)), 1)
    chk("2 Feb. to 20 Mar. 1804 (Leslie's dedication)", days(date(1804, 2, 2), date(1804, 3, 20)), 47)
    chk("20 Mar. to 20 May 1804", days(date(1804, 3, 20), date(1804, 5, 20)), 61)
    chk("2 June to 6 June 1804", days(date(1804, 6, 2), date(1804, 6, 6)), 4)
    chk("6 June to 26 June 1804", days(date(1804, 6, 6), date(1804, 6, 26)), 20)
    chk("2 Feb. to 28 June 1804", days(date(1804, 2, 2), date(1804, 6, 28)), 147)
    chk("9 May 1802 to 2 Feb. 1804", days(date(1802, 5, 9), date(1804, 2, 2)), 634)
    chk("22 Jan. to 2 Feb. 1804", days(date(1804, 1, 22), date(1804, 2, 2)), 11)
    chk("2 Feb. to 7 Feb. 1804", days(date(1804, 2, 2), date(1804, 2, 7)), 5)
    chk("22 Jan. to 7 Feb. 1804", days(date(1804, 1, 22), date(1804, 2, 7)), 16)
    chk("6 June 1804 against 11 Mar. 1803 (Munich register to Davy's letter)", days(date(1803, 3, 11), date(1804, 6, 6)), 453)
    chk("9 May 1802 to 6 June 1804 (two years and 28 days after Rumford left England: 759 days)", days(date(1802, 5, 9), date(1804, 6, 6)), 759)
    chk("pages of the paper: pp. 77 to 182", 182 - 77 + 1, 106)
    chk("pages of the paper of 1798: pp. 80 to 102", 102 - 80 + 1, 23)
    chk("pages of the paper of 1799: pp. 179 to 194", 194 - 179 + 1, 16)
    chk("106 against 23: 4.6 times", round(F(106, 23), 1), F("4.6"))
    chk("the Edinburgh Review of July 1804 after the reading of Feb. 1804: 5 months (months only)", 7 - 2, 5)


# ---------------------------------------------------------------------------------------------
# B. The register of 11 March 1803 (8.261)
# ---------------------------------------------------------------------------------------------
def secB():
    chk("No. 1: 94 degrees at 11 h 30, 84 at 12 h 25: 55 minutes", (12 * 60 + 25) - (11 * 60 + 30), 55)
    chk("No. 2: 94 degrees at 11 h 2 1/2, 84 at 11 h 39: 36 1/2 minutes", F(11 * 60 + 39) - (F(11 * 60) + F(5, 2)), F(73, 2))
    r = F(55) / F("36.5")
    chk("ratio 55/36.5 = 1.5068", r, F("1.50685"), F("5e-5"))
    # half units: clock times printed to the minute (half 1/2 minute) and to the half minute (half 1/4 minute) for 11 h 2 1/2
    t1l, t1h = corners(lambda a, b: b - a, [F(11 * 60 + 30), F(12 * 60 + 25)], [F(1, 2), F(1, 2)])
    chk("55 minutes: lowest corner 54", t1l, 54)
    chk("55 minutes: highest corner 56", t1h, 56)
    t2l, t2h = corners(lambda a, b: b - a, [F(11 * 60) + F(5, 2), F(11 * 60 + 39)], [F(1, 4), F(1, 2)])
    chk("36 1/2 minutes: lowest corner 35.75", t2l, F("35.75"))
    chk("36 1/2 minutes: highest corner 37.25", t2h, F("37.25"))
    chk("ratio data range: lowest 1.450", t1l / t2h, F("1.44966"), F("5e-5"))
    chk("ratio data range: highest 1.566", t1h / t2l, F("1.56643"), F("5e-5"))
    truth("the data range of the ratio contains 1 only if the covered time exceeds the naked: it does not", t1l / t2h > 1)
    chk("the experiment of 11 and 12 March: 10 h 10 to 12 h 26 next day", ((24 + 12) * 60 + 26) - (10 * 60 + 10), 26 * 60 + 16)
    chk("26 h 16 min = 26 h 16 min; printed '26 hours' differs by 16 minutes (1.0 per cent of 26 h)", round(F(16, 26 * 60) * 100, 1), F("1.0"))
    # the standard interval: 50 to 40 degrees above the air (10 degrees), the eighth-degree reading
    chk("the standard interval is 10 degrees", 50 - 40, 10)
    chk("eighth part of a degree = 0.125 degree", F(1, 8), F("0.125"))
    chk("half unit of a reading to the eighth: 1/16 degree", F(1, 16), F("0.0625"))


# ---------------------------------------------------------------------------------------------
# C. The logarithm rule (8.263)
# ---------------------------------------------------------------------------------------------
def secC():
    # SymPy: a body whose cooling velocity is proportional to the reading obeys  t = m (log T0 - log T)
    t, k, T0, T = sp.symbols("t k T0 T", positive=True)
    Tt = T0 * sp.exp(-k * t)
    truth("sympy: dT/dt = -k T for T = T0 exp(-k t)", sp.simplify(sp.diff(Tt, t) + k * Tt) == 0)
    sol = sp.solve(sp.Eq(T, Tt), t)[0]
    truth("sympy: t = (ln T0 - ln T)/k", sp.simplify(sol - (sp.log(T0) - sp.log(T)) / k) == 0)
    m = sp.symbols("m", positive=True)
    truth("sympy: with log10 the constant is m = ln 10 / k",
          sp.simplify(sol - (sp.log(10) / k) * (sp.log(T0) / sp.log(10) - sp.log(T) / sp.log(10))) == 0)
    # the example of p. 88
    l1, l2 = math.log10(94.75), math.log10(90.25)
    prec("log 94 3/4 = 1.9765792", "1.9765792", F(l1), "H")
    prec("log 90 1/4 = 1.9554472", "1.9554472", F(l2), "H")
    prec("difference 0.0211320", "0.0211320", F(l1 - l2), "H")
    chk("m = 900/0.0211320 = 42589.4", F(900) / F("0.0211320"), F("42589.4"), F("0.05"))
    prec("m printed 42590 against 900/0.0211320", "42590", F(900) / F("0.0211320"), "U", hu=F(1, 2))
    chk("data bound of m from the half unit of 0.0211320 (5e-8): 0.1008", F(900) / F("0.0211320") ** 2 * F("5e-8"), F("0.1008"), F("5e-4"))
    chk("the difference between 42590 and 900/0.0211320 is 0.56", F(42590) - F(900) / F("0.0211320"), F("0.56"), F("0.005"))
    chk("0.56 is 5.6 times the data bound 0.1008 (the print is a rounding up of 42589.4)",
        round((F(42590) - F(900) / F("0.0211320")) / (F(900) / F("0.0211320") ** 2 * F("5e-8")), 1), F("5.6"))
    prec("log 94 = 1.9731279", "1.9731279", F(math.log10(94)), "H")
    prec("log 94 3/4 - log 94 = 0.0034513", "0.0034513", F(math.log10(94.75) - math.log10(94)), "U")
    prec("147 seconds = 42590 x 0.0034513", "147", F(42590) * F("0.0034513"), "H")
    chk("147 seconds = 2 minutes 27 seconds", 2 * 60 + 27, 147)
    chk("147 s against the observed 2 1/2 minutes = 150 s: 3 seconds", 150 - 147, 3)
    # the second example: readings 86 1/4 at 11 h 30 and 82 1/2 at 11 h 45, time to 84
    a, b = 86.25, 82.5
    mm = 900 / (math.log10(a) - math.log10(b))
    t84 = mm * (math.log10(a) - math.log10(84))
    chk("second example: m = 46619.7", F(mm), F("46619.7"), F("0.05"))
    chk("second example: time to 84 degrees = 535.2 s", F(t84), F("535.2"), F("0.05"))
    chk("535.2 s = 8 min 55 s (to the second)", round(t84), 8 * 60 + 55)
    chk("11 h 30 + 8 min 55 s is 11 h 38 min 55 s: 5 s before 11 h 39", (11 * 3600 + 39 * 60) - (11 * 3600 + 30 * 60 + 8 * 60 + 55), 5)

    def f(x, y, dt):
        return F(dt) / (F(str(math.log10(x))) - F(str(math.log10(y)))) * (F(str(math.log10(x))) - F(str(math.log10(84))))
    lo, hi = corners(lambda x, y, dt: f(float(x), float(y), dt), [F("86.25"), F("82.5"), F(900)], [F(1, 8), F(1, 8), F(30)])
    chk("data range of 535 s (readings to a quarter degree, 15 minutes to the minute): low 488 s", lo, F("488.2"), F("0.2"))
    chk("data range of 535 s: high 584 s", hi, F("584.2"), F("0.2"))
    truth("the observed 540 s (11 h 30 to 11 h 39) is inside that range", lo <= 540 <= hi)


# ---------------------------------------------------------------------------------------------
# D. The coverings (8.264)
# ---------------------------------------------------------------------------------------------
def secD():
    rows = [("1 coat", F(42), F("55.5")), ("2 coats", F("35.75"), F("55.25")), ("4 coats", F("30.25"), F("55.5")), ("8 coats", F("34.25"), F(55))]
    expect = [F("0.7568"), F("0.6471"), F("0.5450"), F("0.6227")]
    for (n, c, b), e in zip(rows, expect):
        chk(f"varnish {n}: covered/naked", c / b, e, F("5e-5"))
    for (n, c, b), e in zip(rows + [("candle black", F("36.125"), F("55.875"))], [F("0.0040"), F("0.0037"), F("0.0035"), F("0.0037"), F("0.0037")]):
        lo, hi = corners(lambda x, y: x / y, [c, b], [F(1, 8), F(1, 8)])
        chk(f"data half-width of the quotient {n} (times at the half unit 1/8 minute)", (hi - lo) / 2, e, F("5e-5"))
    chk("the quotients of 4 coats and 8 coats differ by 0.078, about 20 times the half-width 0.0035", F("34.25") / F(55) - F("30.25") / F("55.5"), F("0.0777"), F("5e-4"))
    truth("the smallest time is with 4 coats and the time with 8 coats is longer", min(c for _, c, _ in rows) == F("30.25") and F("34.25") > F("30.25"))
    chk("Exper. 11: candle black 36 1/8 against naked 55 7/8", F("36.125") / F("55.875"), F("0.6465"), F("5e-5"))
    chk("Exper. 11: 55 7/8 as a decimal", F(55) + F(7, 8), F("55.875"))
    chk("Exper. 11: 36 1/8 as a decimal", F(36) + F(1, 8), F("36.125"))
    chk("black paint: 35 against the 55 minutes of the page: 0.636", F(35) / F(55), F("0.6364"), F("5e-5"))
    chk("white paint: 36 against 55: 0.655", F(36) / F(55), F("0.6545"), F("5e-5"))


# ---------------------------------------------------------------------------------------------
# E. The surfaces and the budget of heat, pp. 96 to 101 (8.265)
# ---------------------------------------------------------------------------------------------
def secE():
    pi = F("3.14159")
    prec("sides 50.136 = 4.03 x 3.14159 x 3.96", "50.136", F("4.03") * pi * F("3.96"), "H")
    ends = F("4.03") * pi * F("4.03") / 4
    prec("bottom 12.755 = 4.03 x 3.14159 x 4.03/4", "12.755", ends, "U")
    chk("top 12.253 = 12.755 - 0.502", F("12.755") - F("0.502"), F("12.253"))
    prec("the hole 0.502 = 0.8^2 x 3.14159/4", "0.502", F("0.8") ** 2 * pi / 4, "U")
    prec("neck 10.051 against 0.8 x 3.14159 x 4", "10.051", F("0.8") * pi * 4, "")
    chk("neck 0.8 x 3.14159 x 4 = 10.0531", F("0.8") * pi * 4, F("10.0531"), F("5e-5"))
    total = F("50.136") + F("12.755") + F("12.253") + F("10.051")
    chk("total 85.195", total, F("85.195"))
    prec("sides share 5885 parts against 10000 x 50.136/85.195", "5885", 10000 * F("50.136") / total, "H", hu=F(1, 2))
    chk("sides share 10000 x 50.136/85.195 = 5884.9", 10000 * F("50.136") / total, F("5884.9"), F("0.05"))
    chk("ends and neck by area: 10000 - 5885 = 4115 parts", 10000 - 5885, 4115)
    v99 = F(5885) * F("55.5") / F("45.5")
    chk("p. 99: 5885 x 55.5/45.5 = 7178.4", v99, F("7178.4"), F("0.05"))
    lo, hi = corners(lambda a, b, c: F(a) * b / c, [F(5885), F("55.5"), F("45.5")], [F(1, 2), F(1, 4), F(1, 4)])
    chk("p. 99: data half-width of 7178.4 = 72.4 (times to the half minute: half unit 1/4 minute)", (hi - lo) / 2, F("72.4"), F("0.1"))
    chk("p. 99: the printed 7015 is 163.4 below the computed value", v99 - 7015, F("163.4"), F("0.05"))
    chk("p. 99: 163.4 is 2.3 per cent of 7178.4", round((v99 - 7015) / v99 * 100, 1), F("2.3"))
    chk("p. 99: 163.4 is 2.26 times the half-width 72.4", round((v99 - 7015) / ((hi - lo) / 2), 2), F("2.26"))
    prec("p. 99: 7015 against 7178.4 with the data bound", "7015", v99, "", data=(hi - lo) / 2)
    chk("p. 99: 10000 - 7015 = 2985", 10000 - 7015, 2985)
    prec("p. 100: 1942 against 2985 x 36 1/8 / 55 1/2", "1942", F(2985) * F("36.125") / F("55.5"), "U", hu=F(1, 2))
    chk("p. 100: 2985 x 36.125/55.5 = 1942.9", F(2985) * F("36.125") / F("55.5"), F("1942.9"), F("0.05"))
    chk("p. 100: 10000 - 1942 = 8058", 10000 - 1942, 8058)
    prec("p. 100: 63 3/4 against 8058 x 55 1/2 / 7015", F("63.75"), F(8058) * F("55.5") / 7015, "H", hu=F(1, 8))
    chk("p. 100: 8058 x 55.5/7015 = 63.75", F(8058) * F("55.5") / 7015, F("63.75"), F("0.005"))
    prec("p. 100: 5654 against 36 1/8 / 63 3/4 x 10000", "5654", F("36.125") / F("63.75") * 10000, "")
    chk("p. 100: 36.125/63.75 x 10000 = 5666.7", F("36.125") / F("63.75") * 10000, F("5666.7"), F("0.05"))
    chk("p. 100: 5666.7 - 5654 = 12.7", F("36.125") / F("63.75") * 10000 - 5654, F("12.7"), F("0.05"))
    chk("p. 100: 10000 - 1627 = 8373", 10000 - 1627, 8373)
    prec("p. 100: 66 1/4 against 8373 x 55 1/2 / 7015", F("66.25"), F(8373) * F("55.5") / 7015, "H", hu=F(1, 8))
    chk("p. 100: 8373 x 55.5/7015 = 66.24", F(8373) * F("55.5") / 7015, F("66.24"), F("0.005"))
    prec("p. 100: 4566 against 30 1/4 / 66 1/4 x 10000", "4566", F("30.25") / F("66.25") * 10000, "H", hu=F(1, 2))
    chk("p. 100: 30.25/66.25 x 10000 = 4566.0", F("30.25") / F("66.25") * 10000, F("4566.0"), F("0.05"))
    chk("the share through the sides in the experiment of 36 1/8 minutes: 5654 parts printed, 56.5 per cent", F(5654, 10000), F("0.5654"))
    # the compounded effect of the 163.4 on what follows: the figures that follow follow from 7015
    chk("had 7178.4 been used: 2985 would be 2821.6", 10000 - v99, F("2821.6"), F("0.05"))


# ---------------------------------------------------------------------------------------------
# F. The pages 139 to 146 (8.266)
# ---------------------------------------------------------------------------------------------
def secF():
    chk("33 min 15 s = 1995 s", 33 * 60 + 15, 1995)
    chk("39 min 30 s = 2370 s", 39 * 60 + 30, 2370)
    prec("0.84177 against 1995/2370", "0.84177", F(1995, 2370), "H")
    chk("p. 140: 4 x 3.14159 = 12.56636", 4 * F("3.14159"), F("12.56636"))
    prec("p. 140: 12.4263 against 4 x 3.14159", "12.4263", 4 * F("3.14159"), "")
    chk("p. 140: 12.56636 - 12.4263 = 0.14006", 4 * F("3.14159") - F("12.4263"), F("0.14006"), F("5e-6"))
    prec("p. 140: 74.5581/12.4263 = 6", "6", F("74.5581") / F("12.4263"), "H", hu=F(1, 2))
    chk("p. 140: 74.5581/12.4263 = 6.0000", F("74.5581") / F("12.4263"), 6, F("5e-5"))
    chk("p. 140: the closed cylinder of 4 in by 4 in has 24 pi = 75.398 square inches", F(24 * math.pi), F("75.398"), F("5e-4"))
    chk("p. 140: 74.5581/12.56636 = 5.933 (with the product in place of the printed 12.4263)", F("74.5581") / F("12.56636"), F("5.9332"), F("5e-4"))
    chk("p. 140: 75.398 - 74.5581 = 0.84 square inch", F("75.398") - F("74.5581"), F("0.8399"), F("5e-4"))
    chk("p. 140: 0.84 is 1.1 per cent of 74.5581", round(F("0.8399") / F("74.5581") * 100, 1), F("1.1"))
    chk("p. 140: 23.5 minutes / 3 = 7 min 50 s", F("23.5") / 3, F(7) + F(50, 60))
    chk("p. 141: 6 x 7 min 50 s = 47 minutes", 6 * (F(7) + F(50, 60)), 47)
    prec("p. 141: 8404 against 39 1/2 / 47 x 10000", "8404", F("39.5") / 47 * 10000, "H")
    chk("p. 141: 39.5/47 x 10000 = 8404.26", F("39.5") / 47 * 10000, F("8404.26"), F("0.005"))
    prec("p. 141: 1396 against 10000 - 8404", "1396", 10000 - 8404, "")
    diff("10000 - 8404 minus 1396 = 200", "1396", 10000 - 8404, 200)
    prec("p. 141: 1175 against 1396 x 33 1/4 / 39 1/2", "1175", F(1396) * F("33.25") / F("39.5"), "H")
    chk("1396 x 33.25/39.5 = 1175.1", F(1396) * F("33.25") / F("39.5"), F("1175.1"), F("0.05"))
    chk("with 1596: 1596 x 33.25/39.5 = 1343.5", F(1596) * F("33.25") / F("39.5"), F("1343.5"), F("0.05"))
    chk("p. 142: 10000 - 1175 = 8825", 10000 - 1175, 8825)
    chk("p. 142: compound ratio 8825/8404 x 39.5/33.25 = 1.2475", F(8825, 8404) * F("39.5") / F("33.25"), F("1.2475"), F("5e-5"))
    chk("p. 142: 10000/8025 = 1.2461 (8025 = 10000 - 1975 would give this)", F(10000, 8025), F("1.2461"), F("5e-5"))
    chk("'5 to 4' = 1.25 against the compound ratio: 0.0025", F("1.25") - F(8825, 8404) * F("39.5") / F("33.25"), F("0.0025"), F("5e-5"))
    # p. 145 and 146
    chk("p. 145: 1396 x 38.5/39.5 = 1360.7 (the rule of times does not give the printed 1081)", F(1396) * F("38.5") / F("39.5"), F("1360.7"), F("0.05"))
    chk("p. 145: 1396 x 37.25/39.5 = 1316.5 (nor the printed 1046)", F(1396) * F("37.25") / F("39.5"), F("1316.5"), F("0.05"))
    chk("p. 145: 1081/1046 = 1.0335 and 38.5/37.25 = 1.0336: the two printed losses are in the ratio of the two times",
        F(1081, 1046), F("1.0335"), F("5e-5"))
    chk("p. 145: 38.5/37.25 = 1.0336", F("38.5") / F("37.25"), F("1.0336"), F("5e-5"))
    chk("p. 145: 1081/38.5 = 28.08 parts a minute", F(1081) / F("38.5"), F("28.08"), F("0.005"))
    chk("p. 145: 1046/37.25 = 28.08 parts a minute", F(1046) / F("37.25"), F("28.08"), F("0.005"))
    chk("p. 145: 1396/39.5 = 35.34 parts a minute, the rate of p. 141", F(1396) / F("39.5"), F("35.34"), F("0.005"))
    chk("p. 145: 28.08/35.34 = 0.795", F(1081) / F("38.5") / (F(1396) / F("39.5")), F("0.7945"), F("5e-4"))
    chk("p. 145: 10000 - 1081 = 8919 (the first printing prints 9199)", 10000 - 1081, 8919)
    chk("p. 145: 10000 - 1046 = 8954 (printed 9954)", 10000 - 1046, 8954)
    diff("9954 printed minus 10000 - 1046 = 1000", 10000 - 1046, 9954, 1000)
    diff("9919 minus 10000 - 1081 = 1000", 10000 - 1081, 9919, 1000)
    chk("p. 145: 10000 - 81 = 9919", 10000 - 81, 9919)
    chk("p. 145: 10000 - 46 = 9954", 10000 - 46, 9954)
    v9597 = F(9919) * F("37.25") / F("38.5")
    prec("p. 145: 9597 against 9919 x 37.25/38.5", "9597", v9597, "H")
    chk("p. 145: 9919 x 37.25/38.5 = 9597.0", v9597, F("9597.0"), F("0.05"))
    chk("p. 146: 9954 - 9597 = 357", 9954 - 9597, 357)
    prec("p. 146: '1 to 27' against 9597/357", "27", F(9597) / 357, "H", hu=F(1, 2))
    chk("p. 146: 9597/357 = 26.88", F(9597) / 357, F("26.88"), F("0.005"))
    d = corners(lambda c, a, b: c * a / b, [F(9919), F("37.25"), F("38.5")], [F(1, 2), F(1, 8), F(1, 8)])
    half = (d[1] - d[0]) / 2
    chk("half-width of 9597 from 9919 (half unit 1/2) and the two times (half unit 1/8) = 63.85 parts", half, F("63.85"), F("0.01"))
    lo, hi = (9597 - half) / (357 + half + F(1, 2)), (9597 + half) / (357 - half - F(1, 2))
    chk("data range of '1 to 27': low 22.6", lo, F("22.6"), F("0.1"))
    chk("data range of '1 to 27': high 33.0", hi, F("33.0"), F("0.1"))
    chk("the difference 357 has data half-width 64.35 parts = 18.0 per cent", half + F(1, 2), F("64.35"), F("0.01"))
    chk("64.35 is 18.0 per cent of 357", (half + F(1, 2)) / 357, F("0.1803"), F("5e-4"))
    chk("p. 162: 18 squared over 9 squared = 4", F(18 ** 2, 9 ** 2), 4)


# ---------------------------------------------------------------------------------------------
# G. Small ratios and counts printed in ch08/ep87.md
# ---------------------------------------------------------------------------------------------
def secG():
    chk("p. 83: ends covered, 55 minutes against 36 1/2: difference 18.5 minutes", F(55) - F("36.5"), F("18.5"))
    chk("pp. 84 to 85: 11 trials; 54 1/2 to 56 minutes: spread 1.5", F(56) - F("54.5"), F("1.5"))
    chk("1.5 minutes is 2.7 per cent of 55", round(F("1.5") / 55 * 100, 1), F("2.7"))
    chk("the 20 March and the 20 May of 1804 are both the 20th: 61 days", days(date(1804, 3, 20), date(1804, 5, 20)), 61)
    chk("Rumford's '3d of February' against the 2nd printed: 1 day", days(date(1804, 2, 2), date(1804, 2, 3)), 1)


def main():
    for f in (secA, secB, secC, secD, secE, secF, secG):
        f()
    if "-v" in sys.argv:
        for lab, printed, comp, d, flags in NOTES:
            print(f"{lab:80s} printed {printed:>10s} computed {comp:>14.6f} diff {d:+.6f} flags {flags or '-'}")
    print(f"checks: {N}")
    if FAILS:
        for x in FAILS:
            print("FAIL", x)
        raise SystemExit(1)
    print("PASS")


if __name__ == "__main__":
    main()
