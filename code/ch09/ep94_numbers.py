"""Chapter 9, episode 9.4: Dalton, Essay IV (Memoirs of the Manchester Society vol. 5 part 2, pp. 595 to 602; read 30 Oct. 1801 or
before, printed 1802) and Gay-Lussac, "Recherches sur la dilatation des gaz et des vapeurs" (Annales de chimie 43, pp. 137 to 175,
read 11 pluviose an 10). Run from ROOT:
    python -X utf8 -I code/ch09/ep94_numbers.py
Standalone: inline data, Fractions, floats and SymPy only. Last line: PASS.
Precision rule of the chapter: a bound comes from the half unit of EVERY printed input of a number (each at its last printed digit),
by corners(); never from the digits of the result. A number printed as a round unit of measure (1000 parts, 100 parts, 100 degrees)
is perturbed as well, because that is the wider bound; the narrower bound with the unit numbers held exact is printed beside it.
A range over a premise (a volume of 1317 or 1333, the ratio 10 : 11, a linear law) is a SENSITIVITY and is never called a bound.
Sections:
 1  dates, weekdays, ages, intervals
 2  Dalton's measurement: sums, intervals, the scale to 180 degrees (all-input bounds)
 3  the cube hypothesis: the zero of heat (SymPy, all-input bound), the linear alternative, Layer 2 on the force law
 4  Crawford and Irvine as printed
 5  Gay-Lussac's trials, the means, 3/8 and the first-digit test
 6  the survey of Gay-Lussac (arithmetic of printed numbers, no bound claimed)
 7  Dalton against Gay-Lussac (all-input bounds)
 8  Dalton 1808 (read as OCR)"""
import itertools
import math
import sys
import calendar
from datetime import date, timedelta
from fractions import Fraction as F
import sympy as sp

N_CHECKS = 0
FAILS = []
OUT = []


def chk(label, got, want, tol=0):
    """exact (tol = 0) or tolerance check"""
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


def decimals(s):
    s = str(s)
    return len(s.split(".")[1]) if "." in s else 0


def hu(s):
    """half unit of the last printed digit of the decimal string s"""
    return F(1, 2) / 10 ** decimals(s)


H = F(1, 2)          # half of an integer unit


def prec(label, printed, computed, expect):
    """H = the computed value is inside the half unit of the printed digits; U = inside one unit but outside the half unit"""
    global N_CHECKS
    N_CHECKS += 1
    p = F(printed)
    h = F(1, 2) * F(1, 10 ** decimals(printed))
    d = F(computed) - p
    got = "H" if abs(d) <= h else ("U" if abs(d) <= 2 * h else "")
    if got != expect:
        FAILS.append(label)
        print("FAIL prec", label, "flag", repr(got), "expected", repr(expect), "diff", float(d))
    return d


def corners(fn, centers, halves):
    """worst-case range of fn over the corners of the half-unit box of ALL its printed inputs (a data bound)"""
    vals = []
    for s in itertools.product([-1, 1], repeat=len(centers)):
        vals.append(fn(*[c + sg * h for c, sg, h in zip(centers, s, halves)]))
    return min(vals), max(vals)


def report(label, lo, hi, centre):
    OUT.append("%s: centre %.6g, bound %.6g to %.6g" % (label, float(centre), float(lo), float(hi)))


def dec(s):
    return F(s.replace(",", "."))


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def add_ym(d, years, months):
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


# Republican calendar: first day of each year (an I to an XIV) and the twelve months of 30 days
RSTART = {1: date(1792, 9, 22), 2: date(1793, 9, 22), 3: date(1794, 9, 22), 4: date(1795, 9, 23), 5: date(1796, 9, 22),
          6: date(1797, 9, 22), 7: date(1798, 9, 22), 8: date(1799, 9, 23), 9: date(1800, 9, 23), 10: date(1801, 9, 23),
          11: date(1802, 9, 23), 12: date(1803, 9, 24), 13: date(1804, 9, 23), 14: date(1805, 9, 23)}
RMONTHS = ["vendemiaire", "brumaire", "frimaire", "nivose", "pluviose", "ventose", "germinal", "floreal", "prairial",
           "messidor", "thermidor", "fructidor"]


def rep(day, month, year):
    return RSTART[year] + timedelta(days=RMONTHS.index(month) * 30 + day - 1)



def days(d1, d2):
    return (d2 - d1).days


# ------------------------------------------------------------------ section 1: dates, ages
def s1_dates():
    truth("1 1 vendemiaire an X = 23 Sept 1801", rep(1, "vendemiaire", 10) == date(1801, 9, 23))
    truth("1 11 pluviose an X = 31 Jan 1802, a Sunday", rep(11, "pluviose", 10) == date(1802, 1, 31) and date(1802, 1, 31).weekday() == 6)
    chk("1 11 pluviose is day 131 of an X (4 x 30 + 11)", days(RSTART[10], date(1802, 1, 31)) + 1, 131)
    chk("1 an X has 365 days", days(RSTART[10], RSTART[11]), 365)
    truth("1 2, 16 and 30 Oct. 1801 are Fridays", [date(1801, 10, d).weekday() for d in (2, 16, 30)] == [4, 4, 4])
    chk("1 30 Oct. 1801 to 31 Jan. 1802 = 93 days", days(date(1801, 10, 30), date(1802, 1, 31)), 93)
    chk("1 2 Oct. 1801 to 31 Jan. 1802 = 121 days", days(date(1801, 10, 2), date(1802, 1, 31)), 121)
    truth("1 Dalton at 30 Oct. 1801 = 35 y 1 m 25 d", ymd(date(1766, 9, 5), date(1801, 10, 30)) == (35, 1, 25))
    truth("1 Gay-Lussac at 31 Jan. 1802 = 23 y 4 m 25 d (born 6 Sept. 1778)", ymd(date(1778, 9, 6), date(1802, 1, 31)) == (23, 4, 25))
    truth("1 Gay-Lussac at 31 Jan. 1802 = 23 y 1 m 25 d if born 6 Dec. 1778", ymd(date(1778, 12, 6), date(1802, 1, 31)) == (23, 1, 25))
    truth("1 6 Sept. 1778 and 6 Dec. 1778 are Sundays", date(1778, 9, 6).weekday() == 6 and date(1778, 12, 6).weekday() == 6)
    chk("1 6 Sept. 1778 to 6 Dec. 1778 = 91 days", days(date(1778, 9, 6), date(1778, 12, 6)), 91)
    truth("1 6 nivose an VI = 26 Dec. 1797, a Tuesday", rep(6, "nivose", 6) == date(1797, 12, 26) and date(1797, 12, 26).weekday() == 1)
    truth("1 Gay-Lussac at 26 Dec. 1797 = 19 y 3 m 20 d (born 6 Sept. 1778)", ymd(date(1778, 9, 6), date(1797, 12, 26)) == (19, 3, 20))
    truth("1 1 Dec. 1783 is a Monday", date(1783, 12, 1).weekday() == 0)
    chk("1 1802 - 15 = 1787 (a count back from the print, not a printed year)", 1802 - 15, 1787)
    chk("1 9 May 1850 minus 6 Sept. 1778: 71 y 8 m 3 d", ymd(date(1778, 9, 6), date(1850, 5, 9)) == (71, 8, 3), True)
    truth("1 Dalton and Gay-Lussac: 6 Sept. 1778 minus 5 Sept. 1766 = 4384 days", days(date(1766, 9, 5), date(1778, 9, 6)) == 4384)


# ------------------------------------------------------------------ section 2: Dalton's measurement
def s2_measurement():
    chk("2 1321 + 4 = 1325", 1321 + 4, 1325)
    chk("2 212 - 55 = 157", 212 - 55, 157)
    chk("2 167 + 158 = 325", 167 + 158, 325)
    chk("2 77 1/2 + 77 1/2 = 155 (the whole interval is printed 157)", F(155, 2) * 2, 155)
    chk("2 157 - 155 = 2 degrees left out", 157 - 155, 2)
    chk("2 55 + 77 1/2 = 132 1/2", 55 + F(155, 2), F(265, 2))
    chk("2 55 + 155 = 210", 55 + 155, 210)
    chk("2 first interval: 167 over 77 1/2 degrees = 334/155 parts a degree", F(167) / F(155, 2), F(334, 155))
    chk("2 second interval: 158 over 77 1/2 degrees = 316/155 parts a degree", F(158) / F(155, 2), F(316, 155))
    chk("2 ratio of the second to the first rate = 158/167", (F(158) / F(155, 2)) / (F(167) / F(155, 2)), F(158, 167))
    truth("2 the fall of the rate is 9/167 = 5.39 per cent", round(float(1 - F(158, 167)) * 10000) == 539)
    chk("2 whole rate: 325/157 parts a degree on 1000", F(325, 157), F(325, 157))
    chk("2 scaled to 180 degrees: 325 x 180/157 = 372.61", F(round(float(F(325 * 180, 157)), 2)).limit_denominator(100), F("372.61"))
    truth("2 372.61 lies inside the 370 to 380 of p. 572", 370 <= F(325 * 180, 157) <= 380)
    # bounds from all printed inputs: 1000, 1321, 4, 55, 212
    gain = lambda v0, v1, g: (v1 + g - v0) / v0
    lo, hi = corners(gain, [F(1000), F(1321), F(4)], [H, H, H])
    report("2 gain D = (1321 + 4 - 1000)/1000, all three inputs", lo, hi, gain(F(1000), F(1321), F(4)))
    lo, hi = corners(lambda v1, g: (v1 + g - 1000) / F(1000), [F(1321), F(4)], [H, H])
    report("2 gain D with the unit 1000 held exact", lo, hi, F(325, 1000))
    lo, hi = corners(lambda v1, g: v1 + g, [F(1321), F(4)], [H, H])
    chk("2 the sum 1321 + 4 lies between 1324 and 1326", (lo, hi), (1324, 1326))
    scaled = lambda v0, v1, g, t1, t2: (v1 + g - v0) / (t2 - t1) * 180 * 1000 / v0
    c = [F(1000), F(1321), F(4), F(55), F(212)]
    lo, hi = corners(scaled, c, [H] * 5)
    report("2 parts on 1000 over 180 degrees, all five inputs", lo, hi, scaled(*c))
    truth("2 the printed 370 is inside that bound and the printed 380 is outside it (above)", lo <= 370 <= hi and hi < 380)
    truth("2 380 lies 3.08 above the upper end, 0.8 per cent of 380", (round(float(380 - hi), 2), round(float((380 - hi) / 380 * 100), 1)) == (3.08, 0.8))
    lo, hi = corners(lambda v1, g, t1, t2: (v1 + g - 1000) / (t2 - t1) * 180, c[1:], [H] * 4)
    report("2 parts on 1000 over 180 degrees, unit 1000 held exact", lo, hi, scaled(*c))
    # the two intervals: fall of the rate, from 167, 158 (integers) and 77 1/2 twice (half unit 1/4 each)
    fall = lambda a1, a2, w1, w2: (1 - (a2 / w2) / (a1 / w1)) * 100
    c = [F(167), F(158), F(155, 2), F(155, 2)]
    lo, hi = corners(fall, c, [H, H, F(1, 4), F(1, 4)])
    report("2 fall of the rate between the two intervals, per cent", lo, hi, fall(*c))
    truth("2 zero lies outside the bound of the fall (a diminishing rate)", lo > 0)
    # the two degrees left out: (212 - 55) - (77 1/2 + 77 1/2), inputs 212, 55 and the two intervals
    left = lambda t2, t1, w1, w2: (t2 - t1) - (w1 + w2)
    c = [F(212), F(55), F(155, 2), F(155, 2)]
    lo, hi = corners(left, c, [H, H, F(1, 4), F(1, 4)])
    report("2 degrees left out by the two intervals", lo, hi, left(*c))
    truth("2 zero lies outside the bound of the degrees left out", lo > 0)
    # per cent of the other gases: "6 or 8 parts on the whole 325"
    chk("2 6 parts on 325 = 1.85 per cent", F(round(float(F(6, 325) * 100), 2)).limit_denominator(100), F("1.85"))
    chk("2 8 parts on 325 = 2.46 per cent", F(round(float(F(8, 325) * 100), 2)).limit_denominator(100), F("2.46"))


# ------------------------------------------------------------------ section 3: the cube hypothesis and the zero of heat
def zex(v0, v1, g, t1, t2):
    """distance of the zero of heat below 32 F: (t1 + z0) : (t2 + z0) = cuberoot(v0) : cuberoot(v1 + g), z0 below 0 F; returns z0 + 32"""
    r = ((v1 + g) / v0) ** (1.0 / 3.0)
    return (t2 - t1 * r) / (r - 1) + 32


def s3_zero():
    r10 = F(11, 10)
    z_rounded = F(157) / (r10 - 1) - 23
    chk("3 with the ratio 10 : 11 exactly the zero is 1547 below freezing", z_rounded, 1547)
    chk("3 with 10 : 11 the zero is 1515 below 0 F", z_rounded - 32, 1515)
    chk("3 check of the ratio: (55 + 1547 - 32) : (212 + 1547 - 32) = 1570 : 1727 = 10 : 11", F(55 - 32 + 1547) / F(212 - 32 + 1547), F(10, 11) * 1, 0)
    chk("3 10 : 11 needs a volume 1000 x (11/10)^3 = 1331 at 212, not 1325", F(1000) * r10 ** 3, 1331)
    r_ex = sp.Rational(1325, 1000) ** sp.Rational(1, 3)
    z_ex = 157 / (r_ex - 1) - 23
    zf = float(sp.N(z_ex, 30))
    chk("3 SymPy: exact ratio (53/40)^(1/3) gives the zero 1573.4 below freezing", F(round(zf, 1)).limit_denominator(10), F("1573.4"))
    truth("3 1325 = 5^2 x 53 is not a cube", sp.factorint(1325) == {5: 2, 53: 1})
    chk("3 cube root of 1325 = 10.9834 (ratio 10 : 10.9834)", F(round(float(sp.N(sp.Integer(1325) ** sp.Rational(1, 3), 20)), 4)).limit_denominator(10000), F("10.9834"))
    d = F("1573.4") - 1547
    chk("3 the rounding of the ratio moves the zero by 26.4 degrees", d, F("26.4"))
    prec("3 the shift is 1.7 per cent of 1547", "1.7", d / 1547 * 100, "H")
    # the bound of the ratio itself, from 1000, 1321 and 4
    rho = lambda v0, v1, g: ((v1 + g) / v0) ** (1.0 / 3.0)
    lo, hi = corners(rho, [1000.0, 1321.0, 4.0], [0.5, 0.5, 0.5])
    report("3 ratio of the cube roots, all three inputs", lo, hi, rho(1000.0, 1321.0, 4.0))
    truth("3 the ratio 1.1 (10 : 11) lies outside the bound of the ratio", 1.1 > hi)
    # the zero from all five printed inputs: 1000, 1321, 4, 55, 212
    c = [1000.0, 1321.0, 4.0, 55.0, 212.0]
    lo5, hi5 = corners(zex, c, [0.5] * 5)
    report("3 zero of heat Z, exact ratio, all five inputs", lo5, hi5, zex(*c))
    lo4, hi4 = corners(lambda v1, g, t1, t2: zex(1000.0, v1, g, t1, t2), c[1:], [0.5] * 4)
    report("3 zero of heat Z, exact ratio, unit 1000 held exact", lo4, hi4, zex(*c))
    lo3, hi3 = corners(lambda v1, g, t1: zex(1000.0, v1, g, t1, 212.0), c[1:4], [0.5] * 3)
    report("3 zero of heat Z, exact ratio, three inputs (1321, 4, 55; 212 and 1000 held exact)", lo3, hi3, zex(*c))
    truth("3 the three-input bound is 1563 to 1584", (round(lo3), round(hi3)) == (1563, 1584))
    truth("3 the printed 1547 lies outside the all-input bound", 1547 < lo5)
    truth("3 1547 lies 8.4 degrees below the lower end", round(lo5 - 1547, 1) == 8.4)
    # with the ratio 10 : 11 taken as printed, only the two temperatures are inputs
    z1011 = lambda t1, t2: (t2 - 1.1 * t1) / 0.1 + 32
    lo, hi = corners(z1011, [55.0, 212.0], [0.5, 0.5])
    report("3 zero of heat Z with the ratio 1.1 taken as printed, inputs 55 and 212", lo, hi, z1011(55.0, 212.0))
    truth("3 the bound of that zero contains 1547; it overlaps the exact-ratio bound between %.1f and %.1f" % (lo5, hi), lo <= 1547 <= hi and lo5 < hi)
    # sensitivity (not a bound): a total volume 1317 or 1333 at 212
    s_lo, s_hi = zex(1000.0, 1317.0, 0.0, 55.0, 212.0), zex(1000.0, 1333.0, 0.0, 55.0, 212.0)
    OUT.append("3 sensitivity (not a bound): total 1317 gives Z = %.0f, total 1333 gives Z = %.0f, range %.0f" % (s_lo, s_hi, s_lo - s_hi))
    truth("3 sensitivity to 1317 and 1333: 1610 and 1538, range 72", (round(s_lo), round(s_hi), round(s_lo - s_hi)) == (1610, 1538, 72))
    # the linear alternative: V proportional to the heat from the zero
    zl = F(1000 * 212 - 1325 * 55, 1325 - 1000)
    chk("3 linear alternative: 5565/13 = 428.08 below 0 F", zl, F(5565, 13))
    chk("3 linear alternative: 460.08 below freezing", zl + 32, F(5981, 13))
    chk("3 the two zeros differ by a factor 3.42 (1573.4/460.1)", F(round(float(F("1573.4") / (zl + 32)), 2)).limit_denominator(100), F("3.42"))
    zlin = lambda v0, v1, g, t1, t2: (v0 * t2 - (v1 + g) * t1) / (v1 + g - v0) + 32
    cl = [1000.0, 1321.0, 4.0, 55.0, 212.0]
    lo, hi = corners(zlin, cl, [0.5] * 5)
    report("3 linear alternative, zero below freezing, all five inputs", lo, hi, zlin(*cl))
    truth("3 the linear zero is far below the exact-ratio bound", hi < lo5)
    # Layer 2: the missing link between "force proportional to heat" and "diameter proportional to heat"
    k, Hh, L, p = sp.symbols("k H L p", positive=True)
    q = sp.symbols("q", real=True)
    force = k * Hh * L ** (-q)
    eq = sp.Eq(p, force / L ** 2)
    Lsol = sp.solve(eq, L)[0]
    V = sp.simplify(Lsol ** 3)
    expo = sp.simplify(sp.diff(sp.log(V), Hh) * Hh)
    truth("3 SymPy: at fixed p, V goes as H to the power 3/(q + 2)", sp.simplify(expo - 3 / (q + 2)) == 0)
    truth("3 SymPy: q = 1 gives V as H (the linear alternative)", sp.simplify(expo.subs(q, 1) - 1) == 0)
    truth("3 SymPy: the cube (V as H^3) needs q = -1 at a fixed pressure", sp.solve(sp.Eq(3 / (q + 2), 3), q) == [-1])
    F0 = sp.symbols("F0", positive=True)
    Lf = sp.solve(sp.Eq(F0, k * Hh * L ** (-q)), L)[0]
    expf = sp.simplify(sp.diff(sp.log(Lf ** 3), Hh) * Hh)
    truth("3 SymPy: at a fixed force on one particle, V goes as H to the power 3/q", sp.simplify(expf - 3 / q) == 0)
    truth("3 SymPy: the cube needs q = 1 at a fixed force on one particle (the force k H / L)", sp.solve(sp.Eq(3 / q, 3), q) == [1])
    truth("3 SymPy: q = -1 gives L as H (diameter proportional to heat)", sp.simplify(Lsol.subs(q, -1) / Hh).free_symbols == {k, p})
    for n_, zz in ((1, F(5981, 13)), (3, F("1573.4"))):
        rr = sp.Rational(1325, 1000) ** sp.Rational(1, n_)
        zn = float(sp.N(157 / (rr - 1) - 23, 30))
        truth("3 exponent n = %d: zero %.1f below freezing" % (n_, zn), abs(zn - float(zz)) < 0.06)


# ------------------------------------------------------------------ section 4: Crawford, Irvine
def s4_crawford():
    chk("4 Dalton 1547 minus Crawford 1532 as Dalton prints it = 15", 1547 - 1532, 15)
    prec("4 15 is 0.97 per cent of 1547", "0.97", F(15, 1547) * 100, "H")
    chk("4 Crawford 1788 p. 264, as taken from chapter 7: 1551 - 1333 = 218", 1551 - 1333, 218)
    chk("4 Irvine 1805, as taken from chapter 3: 1400 - 140 = 1260", 1400 - 140, 1260)


# ------------------------------------------------------------------ section 5: Gay-Lussac's trials
S5 = {"air": ("137,40 137,61 137,44 137,55 137,48 137,57".split(), "137,50", "U"),
      "hydrogene": ("137,49 137,56".split(), "137,52", "H"),
      "oxigene": ("137,47 137,54 137,45".split(), "137,48", "U"),
      "azote": ("137,42 137,56 137,50 137,46 137,55".split(), "137,49", "U")}


def s5_trials():
    means = {}
    for name, (vals, printed, fl) in S5.items():
        v = [dec(x) for x in vals]
        m = sum(v) / len(v)
        means[name] = m
        d = m - dec(printed)
        got = "H" if abs(d) <= F(1, 200) else ("U" if abs(d) <= F(1, 100) else "")
        truth("5 %s: printed mean %s, flag %s" % (name, printed, fl), got == fl)
        truth("5 %s: the mean is within 0.01 of the print" % name, abs(d) < F(1, 100))
        lo, hi = corners(lambda *x: sum(x) / len(x), v, [F(1, 200)] * len(v))
        report("5 mean of the %d trials of %s, each at 0.005" % (len(v), name), lo, hi, m)
    chk("5 air mean 16501/120 = 137.5083", means["air"], F(16501, 120))
    truth("5 air: the mean rounds to 137.51 and truncates to 137.50", F(round(means["air"] * 100), 100) == F("137.51") and F(int(means["air"] * 100), 100) == F("137.50"))
    chk("5 air: spread 137,61 - 137,40 = 0.21", dec("137,61") - dec("137,40"), F(21, 100))
    lo, hi = corners(lambda a, b: a - b, [dec("137,61"), dec("137,40")], [F(1, 200)] * 2)
    report("5 spread of the six trials of air", lo, hi, F(21, 100))
    chk("5 hydrogen mean 5501/40 = 137.525 (the print 137,52 is a rounding half to even)", means["hydrogene"], F(5501, 40))
    chk("5 oxygen mean 20623/150", means["oxigene"], F(20623, 150))
    chk("5 azote mean 68749/500 = 137.498", means["azote"], F(68749, 500))
    truth("5 azote: the mean rounds to 137.50, the print is 137,49 (a truncation)", F(round(means["azote"] * 100), 100) == F("137.50") and F(int(means["azote"] * 100), 100) == F("137.49"))
    truth("5 numbers of trials: 6, 2, 3, 5 (16 in all)", [len(S5[k][0]) for k in ("air", "hydrogene", "oxigene", "azote")] == [6, 2, 3, 5] and sum(len(S5[k][0]) for k in S5) == 16)
    tab167 = {"air": F("37.50"), "hydrogene": F("37.52"), "oxigene": F("37.48"), "azote": F("37.49")}
    chk("5 the four gases span 37.52 - 37.48 = 0.04", tab167["hydrogene"] - tab167["oxigene"], F("0.04"))
    lo, hi = corners(lambda a, b: a - b, [F("37.52"), F("37.48")], [F(1, 200)] * 2)
    report("5 span of the four printed means", lo, hi, F("0.04"))
    lo, hi = corners(lambda a, b, c: (a - b) / c * 100, [F("37.52"), F("37.48"), F("37.50")], [F(1, 200)] * 3)
    report("5 span in per cent of 37.50", lo, hi, F("0.04") / F("37.50") * 100)
    chk("5 p. 168: two ten-thousandths: 0.02/100 = 2/10000", F(2, 100) / 100, F(2, 10000))
    chk("5 largest difference of a printed mean from the air mean: 0.02 (hydrogen +0.02, oxygen -0.02)", max(abs(tab167[g] - tab167["air"]) for g in tab167), F(2, 100))
    chk("5 the scatter of the single trials of air (0.21) is 10.5 times 0.02", F("0.21") / F("0.02"), F("10.5"))
    # 3/8
    inc = F("37.50")
    per80, per100 = inc / 100 / 80, inc / 100 / 100
    chk("5 37.50 over 100 degrees = 3/8 per 100", inc / 100, F(3, 8))
    chk("5 37.50 over 80 degrees: 3/640 = 1/213.333", per80, F(3, 640))
    chk("5 37.50 over 100 degrees: 3/800 = 1/266.667", per100, F(3, 800))
    prec("5 213,33 against 640/3 = 213.3333", "213.33", F(640, 3), "H")
    prec("5 266,66 against 800/3 = 266.6667", "266.66", F(800, 3), "U")
    truth("5 80/213,33 = 0.375006 and 100/266,66 = 0.375009", (round(float(F(80) / F("213.33")), 6), round(float(F(100) / F("266.66")), 6)) == (0.375006, 0.375009))
    lo, hi = corners(lambda a, b: a / b, [F(80), F("213.33")], [H, hu("213.33")])
    report("5 80/213,33, inputs 80 and 213,33", lo, hi, F(80) / F("213.33"))
    lo2, hi2 = corners(lambda b: F(80) / b, [F("213.33")], [hu("213.33")])
    report("5 80/213,33, the 80 held exact", lo2, hi2, F(80) / F("213.33"))
    truth("5 3/8 lies inside the bound with 80 exact", lo2 <= F(3, 8) <= hi2)
    truth("5 with the first digit 1: 80/113.33 = 0.7059 and 100/166.66 = 0.6000, unequal", (round(80 / 113.33, 4), round(100 / 166.66, 4)) == (0.7059, 0.6))
    chk("5 the two scales: 213.33 x 5/4 = 266.6625", F("213.33") * F(5, 4), F("266.6625"))
    gl = lambda g, v, dg: (g / v) / dg
    lo, hi = corners(gl, [F("37.50"), F(100), F(100)], [hu("37.50"), H, H])
    report("5 gain per centigrade degree 37.50/100/100, all three inputs", lo, hi, gl(F("37.50"), F(100), F(100)))
    truth("5 3/800 lies inside the bound", lo <= F(3, 800) <= hi)


# ------------------------------------------------------------------ section 6: the survey (arithmetic of printed numbers)
def s6_survey():
    per80 = F("37.50") / 100 / 80
    chk("6 De Luc 1/215 over Gay-Lussac 3/640 = 640/645 = 128/129", F(1, 215) / per80, F(128, 129))
    truth("6 De Luc is 0.78 per cent below Gay-Lussac", round(float(1 - F(128, 129)) * 10000) == 78)
    lo, hi = corners(lambda c, g, v, d: (1 / c) / ((g / v) / d), [F(215), F("37.50"), F(100), F(80)], [H, hu("37.50"), H, H])
    report("6 De Luc over Gay-Lussac, inputs 215, 37.50, 100, 80", lo, hi, F(128, 129))
    truth("6 the ratio 1 lies inside that bound", lo <= 1 <= hi)
    v1675 = 1 + per80 * F("16.75")
    truth("6 linear from 0: the coefficient at 16 3/4 is 1/230.08; against De Luc ratio 0.9344",
          (round(float(v1675 / per80), 2), round(float((per80 / v1675) / F(1, 215)), 4)) == (230.08, 0.9344))
    chk("6 Amontons: 80/60 = 4/3", F(80, 60), F(4, 3))
    chk("6 Gay-Lussac 137.50/100 = 1.375", F("137.50") / 100, F(11, 8))
    chk("6 Nuguet 2:1 against 1.375 = 1.45", F(round(float(F(2) / F("1.375")), 2)).limit_denominator(100), F("1.45"))
    chk("6 Nuguet 16:1 against 1.375 = 11.64", F(round(float(F(16) / F("1.375")), 2)).limit_denominator(100), F("11.64"))
    chk("6 La Hire 35 1/2 : 1 against 1.375 = 25.82", F(round(float(F("35.5") / F("1.375")), 2)).limit_denominator(100), F("25.82"))
    pri = [("Air commun", "1.32"), ("Gaz hydrogene", "2.05"), ("Gaz nitreux", "2.02"), ("Gaz acide carbonique", "2.20"),
           ("Gaz acide muriatique", "1.33"), ("Gaz oxigene", "2.21"), ("Gaz azote", "1.65"), ("Gaz acide sulfureux", "2.37"),
           ("Gaz acide fluorique", "2.83"), ("Gaz ammoniacal", "4.75")]
    vals = [F(v) for _, v in pri]
    chk("6 Priestley: largest/smallest = 4.75/1.32 = 3.598", F(round(float(max(vals) / min(vals)), 3)).limit_denominator(1000), F("3.598"))
    chk("6 Priestley: muriatic acid over common air = 1.33/1.32 = 1.008", F(round(float(F("1.33") / F("1.32")), 3)).limit_denominator(1000), F("1.008"))

    def f1(x):
        return 1 / dec(x)
    rows = {
        "air commun": [f1("12,67"), f1("5,61"), f1("2,49"), f1("3,57"), f1("1,067")],
        "air vital": [f1("22,12"), f1("4,92"), f1("1,53"), 3 + f1("1,73"), 1 + f1("2,09")],
        "gaz azote": [f1("29,41"), f1("5,41"), f1("1,82"), 5 + f1("57,2"), 5 + f1("1,062")],
        "gaz hydrogene": [f1("11,91"), f1("6,92"), f1("6,85"), f1("58,82"), f1("2,55")],
        "gaz nitreux": [f1("15,33"), f1("9,00"), f1("3,73"), f1("6,88"), f1("1,65")],
        "gaz acide carbonique": [f1("9,049"), f1("5,099"), f1("2,31"), f1("3,69"), 1 + f1("105,3")],
        "gaz ammoniacal": [f1("3,58"), f1("1,75"), 1 + f1("1,35"), 3 + f1("4,69"), 5 + f1("1,248")],
    }
    closes = {n: abs(sum(c[:4]) - c[4]) < F(3, 100) for n, c in rows.items()}
    truth("6 Guyton and Duvernois, cells as read: five of seven rows close within 0.03; air vital and gaz azote do not",
          [n for n, ok in closes.items() if not ok] == ["air vital", "gaz azote"])
    truth("6 air commun 0 to 80: 1/1.067 = 0.937 against 0.375, ratio 2.50", (round(float(rows["air commun"][4]), 3), round(float(rows["air commun"][4] / F(3, 8)), 2)) == (0.937, 2.5))
    chk("6 gaz ammoniacal 5.80 over air commun 0.937: 6.19", F(round(float(rows["gaz ammoniacal"][4] / rows["air commun"][4]), 2)).limit_denominator(100), F("6.19"))
    chk("6 Dalton p. 596 reports 4/10 and more than 12 times 4/10 = 4.8 for de Morveau and du Vernois", F(12) * F(4, 10), F("4.8"))


# ------------------------------------------------------------------ section 7: Dalton against Gay-Lussac
def d_over_gl(v0, v1, g, t1, t2, g37, vol100, deg100):
    """Dalton's gain per Fahrenheit degree, referred to V(32 F) with the linear law [assumption], over Gay-Lussac's per degree"""
    gl = (g37 / vol100) / (deg100 * F(9, 5))
    dd = (v1 + g - v0) / v0 / (t2 - t1)
    base = 1 + gl * (t1 - 32)
    return dd * base / gl


def s7_compare():
    gl_F = (F(3, 8) / 100) * F(5, 9)
    chk("7 Gay-Lussac per Fahrenheit degree: 1/480 of V(32 F)", gl_F, F(1, 480))
    chk("7 total 32 to 212 F: Gay-Lussac 0.375", gl_F * 180, F(3, 8))
    base = 1 + gl_F * (55 - 32)
    chk("7 V(55 F) = 503/480 of V(32 F) by the linear law (assumption)", base, F(503, 480))
    c = [F(1000), F(1321), F(4), F(55), F(212), F("37.50"), F(100), F(100)]
    centre = d_over_gl(*c)
    chk("7 Dalton Essay IV referred to V(32 F) over Gay-Lussac = 6539/6280", centre, F(6539, 6280))
    prec("7 4.1 per cent above Gay-Lussac", "4.1", (centre - 1) * 100, "H")
    chk("7 Essay IV rescaled to V(32 F) and 180 degrees = 0.3905", F(round(float((F(325, 1000) / 157) * base * 180), 4)).limit_denominator(10000), F("0.3905"))
    lo, hi = corners(d_over_gl, c, [H, H, H, H, H, hu("37.50"), H, H])
    report("7 Dalton over Gay-Lussac, all eight printed inputs", lo, hi, centre)
    truth("7 one lies outside that bound (Dalton's rate is the larger)", lo > 1)
    lo2, hi2 = corners(lambda v1, g, t1, t2, g37: d_over_gl(F(1000), v1, g, t1, t2, g37, F(100), F(100)),
                       c[1:6], [H, H, H, H, hu("37.50")])
    report("7 Dalton over Gay-Lussac, the unit numbers 1000, 100 and 100 held exact", lo2, hi2, centre)
    truth("7 one lies outside the narrower bound too", lo2 > 1)
    # Dalton 1800: 1/500 a degree
    ratio1800 = lambda n500, g37, vol100, deg100: (1 / n500) / ((g37 / vol100) / (deg100 * F(9, 5)))
    chk("7 Dalton 1800: 1/500 a degree against 1/480 = 0.96", ratio1800(F(500), F("37.50"), F(100), F(100)), F("0.96"))
    chk("7 total 32 to 212 F: Dalton 1800 0.360", F(1, 500) * 180, F(9, 25))
    prec("7 Dalton 1800 against Gay-Lussac: 4.0 per cent below", "4.0", (1 - F(9, 25) / F(3, 8)) * 100, "H")
    lo, hi = corners(ratio1800, [F(500), F("37.50"), F(100), F(100)], [H, hu("37.50"), H, H])
    report("7 Dalton 1800 over Gay-Lussac, inputs 500, 37.50, 100, 100", lo, hi, F("0.96"))
    truth("7 one lies outside that bound", hi < 1)
    # Essay II: 1370 or 1380 on 1000 over 180 degrees
    for tot in (370, 380):
        r = F(tot, 180000) / gl_F
        OUT.append("7 Essay II %d per 1000 over 180 degrees over Gay-Lussac: %.4f" % (tot, float(r)))
    chk("7 Essay II: 370 per 1000 over 180 F against Gay-Lussac = 0.9867", F(round(float(F(370, 180000) / gl_F), 4)).limit_denominator(10000), F("0.9867"))
    chk("7 Essay II: 380 per 1000 over 180 F against Gay-Lussac = 1.0133", F(round(float(F(380, 180000) / gl_F), 4)).limit_denominator(10000), F("1.0133"))


# ------------------------------------------------------------------ section 8: Dalton 1808 (OCR)
def s8_1808():
    chk("8 1376 against Gay-Lussac's 1375 on 1000: 1 in 1375", F(1376 - 1375, 1375), F(1, 1375))
    chk("8 half of 376 is 188; 1000 + 188 = 1188", 1000 + F(1376 - 1000, 2), 1188)
    chk("8 the linear law gives the half at 122 F; printed 117 to 118 (mid 117 1/2)", (F(32 + 212, 2), F(235, 2)), (122, F(235, 2)))
    chk("8 122 - 117 1/2 = 4 1/2", 122 - F(235, 2), F(9, 2))
    chk("8 122 - 119 = 3", 122 - 119, 3)
    v55_32 = 1 + F(23) * F(376) / F(180000)
    chk("8 1376 on a base of 1000 at 32 gives 1312.9 per 1000 at 55 (linear law, assumption)", F(round(float(F(1376) / v55_32), 1)).limit_denominator(10), F("1312.9"))
    chk("8 1312.9 against Dalton's 1325 of 1801: 12.1", F("1325") - F("1312.9"), F("12.1"))


def s9_pins():
    """the bound lines that the text of the episode quotes"""
    pins = [
    "2 gain D = (1321 + 4 - 1000)/1000, all three inputs: centre 0.325, bound 0.323338 to 0.326663",
    "2 gain D with the unit 1000 held exact: centre 0.325, bound 0.324 to 0.326",
    "2 parts on 1000 over 180 degrees, all five inputs: centre 372.611, bound 368.36 to 376.919",
    "2 parts on 1000 over 180 degrees, unit 1000 held exact: centre 372.611, bound 369.114 to 376.154",
    "2 fall of the rate between the two intervals, per cent: centre 5.38922, bound 4.18865 to 6.57484",
    "2 degrees left out by the two intervals: centre 2, bound 0.5 to 3.5",
    "3 ratio of the cube roots, all three inputs: centre 1.09834, bound 1.09789 to 1.0988",
    "3 zero of heat Z, exact ratio, all five inputs: centre 1573.43, bound 1555.38 to 1591.63",
    "3 zero of heat Z, exact ratio, unit 1000 held exact: centre 1573.43, bound 1558.32 to 1588.62",
    "3 zero of heat Z, exact ratio, three inputs (1321, 4, 55; 212 and 1000 held exact): centre 1573.43, bound 1563.39 to 1583.52",
    "3 zero of heat Z with the ratio 1.1 taken as printed, inputs 55 and 212: centre 1547, bound 1536.5 to 1557.5",
    "3 sensitivity (not a bound): total 1317 gives Z = 1610, total 1333 gives Z = 1538, range 72",
    "3 linear alternative, zero below freezing, all five inputs: centre 460.077, bound 454.056 to 466.152",
    "5 mean of the 6 trials of air, each at 0.005: centre 137.508, bound 137.503 to 137.513",
    "5 mean of the 2 trials of hydrogene, each at 0.005: centre 137.525, bound 137.52 to 137.53",
    "5 mean of the 3 trials of oxigene, each at 0.005: centre 137.487, bound 137.482 to 137.492",
    "5 mean of the 5 trials of azote, each at 0.005: centre 137.498, bound 137.493 to 137.503",
    "5 spread of the six trials of air: centre 0.21, bound 0.2 to 0.22",
    "5 span of the four printed means: centre 0.04, bound 0.03 to 0.05",
    "5 span in per cent of 37.50: centre 0.106667, bound 0.0799893 to 0.133351",
    "5 80/213,33, inputs 80 and 213,33: centre 0.375006, bound 0.372653 to 0.377358",
    "5 80/213,33, the 80 held exact: centre 0.375006, bound 0.374997 to 0.375015",
    "5 gain per centigrade degree 37.50/100/100, all three inputs: centre 0.00375, bound 0.00371228 to 0.00378829",
    "6 De Luc over Gay-Lussac, inputs 215, 37.50, 100, 80: centre 0.992248, bound 0.978709 to 1.00592",
    "7 Dalton over Gay-Lussac, all eight printed inputs: centre 1.04124, bound 1.01841 to 1.06454",
    "7 Dalton over Gay-Lussac, the unit numbers 1000, 100 and 100 held exact: centre 1.04124, bound 1.03031 to 1.05232",
    "7 Dalton 1800 over Gay-Lussac, inputs 500, 37.50, 100, 100: centre 0.96, bound 0.949348 to 0.970724",
    "7 Essay II 370 per 1000 over 180 degrees over Gay-Lussac: 0.9867",
    "7 Essay II 380 per 1000 over 180 degrees over Gay-Lussac: 1.0133"
]
    for pn in pins:
        truth("9 pinned line: " + pn[:50], pn in OUT)


if __name__ == "__main__":
    s1_dates()
    s2_measurement()
    s3_zero()
    s4_crawford()
    s5_trials()
    s6_survey()
    s7_compare()
    s8_1808()
    s9_pins()
    for line in OUT:
        print(line)
    print(f"{N_CHECKS} checks")
    if FAILS:
        print("FAILED:", FAILS)
        sys.exit(1)
    print("PASS")
