"""Episode 9.2 (chapter 9): numbers of the text of ch09/ep92.md (the four principles and mixed gases, Essay I, 2, 16 and 30 Oct. 1801).
Run from ROOT:  python -X utf8 -I code/ch09/ep92_numbers.py
Sections: A dates, weekdays, intervals, ages; B the share of the pressure (Layer 1 and the smallest-setting proof, SymPy);
C Prop. 1 and the spacing (n L^3 = 1); D the five atmospheres of p. 546 to 547 (sums); E the comparison with Table I of 1805
(differences, shares, bounds from ALL printed inputs); F the use of principle 1 for a vapour (p. 573).
A bound is the worst case over the corners of the box of half-units of EVERY printed input of the quantity.
Standalone: standard library and SymPy only."""
import calendar
import itertools
from datetime import date
from fractions import Fraction as F

import sympy as sp

n_chk = 0


def chk(name, got, want, tol=0):
    global n_chk
    n_chk += 1
    assert abs(F(got) - F(want)) <= F(tol), f"{name}: got {got}, want {want}, tol {tol}"


def truth(name, cond):
    global n_chk
    n_chk += 1
    assert cond, name


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def days(a, b):
    return (b - a).days


def add_ym(d, years, months):
    mm = d.month - 1 + months
    y, m = d.year + years + mm // 12, mm % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def ymd(d1, d2):
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    mo = 0
    while add_ym(d1, y, mo + 1) <= d2:
        mo += 1
    return y, mo, (d2 - add_ym(d1, y, mo)).days


def corners(fn, centers, halves):
    vals = [fn(*[c + s * h for c, s, h in zip(centers, sg, halves)]) for sg in itertools.product([-1, 1], repeat=len(centers))]
    return min(vals), max(vals)


# ---------------------------------------------------------------- A. dates
def sec_a():
    DAL = date(1766, 9, 5)
    R1, R2, R3 = date(1801, 10, 2), date(1801, 10, 16), date(1801, 10, 30)
    for nm, d in [("2 Oct. 1801", R1), ("16 Oct. 1801", R2), ("30 Oct. 1801", R3)]:
        truth(f"A {nm} is a Friday", wd(d.year, d.month, d.day) == "Friday")
    chk("A first to second reading: 14 days", days(R1, R2), 14)
    chk("A second to third reading: 14 days", days(R2, R3), 14)
    chk("A first to last reading: 28 days", days(R1, R3), 28)
    fridays = [d for d in range(1, 32) if date(1801, 10, d).weekday() == 4]
    truth("A the Fridays of Oct. 1801 are 2, 9, 16, 23 and 30", fridays == [2, 9, 16, 23, 30])
    truth("A 30 Oct. is the last Friday of the month; 2 and 16 Oct. are not", fridays[-1] == 30)
    chk("A three evenings against the two evenings of law XIV", 3 - 2, 1)
    truth("A Dalton on 2 Oct. 1801 = 35 y 0 m 27 d", ymd(DAL, R1) == (35, 0, 27))
    truth("A Dalton on 30 Oct. 1801 = 35 y 1 m 25 d", ymd(DAL, R3) == (35, 1, 25))
    chk("A 27 June 1800 to 2 Oct. 1801", days(date(1800, 6, 27), R1), 462)
    chk("A 30 Oct. 1801 to the reading of 12 Nov. 1802 (Table I of 1805)", days(R3, date(1802, 11, 12)), 378)
    truth("A 12 Nov. 1802 is a Friday", wd(1802, 11, 12) == "Friday")


# ---------------------------------------------------------------- B. the share of the pressure
def sec_b():
    m, n, P, V = sp.symbols("m n P V", positive=True)
    # Layer 1 (p. 544): the density of A becomes m/(m+n), that of the compound being unity; Prop. 1: pressure as density
    dens_A, dens_B = m / (m + n), n / (m + n)
    pA, pB = P * dens_A, P * dens_B
    truth("B SymPy: pA = P m/(m+n)", sp.simplify(pA - P * m / (m + n)) == 0)
    truth("B SymPy: pB = P n/(m+n)", sp.simplify(pB - P * n / (m + n)) == 0)
    truth("B SymPy: pA + pB = P", sp.simplify(pA + pB - P) == 0)
    truth("B SymPy: pA/pB = m/n", sp.simplify(pA / pB - m / n) == 0)
    truth("B SymPy: the shares of the pressure m/(m+n) and n/(m+n) add to 1", sp.simplify(dens_A + dens_B - 1) == 0)
    chk("B example m = 1, n = 4, P = 30: pA = 6", F(30) * 1 / (1 + 4), 6)
    chk("B example m = 1, n = 4, P = 30: pB = 24", F(30) * 4 / (1 + 4), 24)
    chk("B 6 + 24 = 30", 6 + 24, 30)
    chk("B 24 / 6 = 4 = n/m", F(24, 6), 4)
    # Layer 2: the smallest setting. m and n are volumes at the pressure P; the vessel has volume V; Prop. 1 for each gas alone;
    # (H4) the pressure of A in the vessel is the pressure that A would have alone in V; the wall feels the sum.
    pA_V, pB_V = P * m / V, P * n / V                                # Prop. 1: A alone in V has density m/V of its density at P
    total = pA_V + pB_V
    truth("B SymPy: the total is P (m+n)/V", sp.simplify(total - P * (m + n) / V) == 0)
    truth("B SymPy: the total is P exactly when V = m + n (no change of bulk on mixing)", sp.simplify(total.subs(V, m + n) - P) == 0)
    truth("B SymPy: for V different from m + n the total differs from P", sp.simplify(total.subs(V, 2 * (m + n)) - P) != 0)
    # the premise that each gas alone obeys Prop. 1: pressure x volume is constant for A: P m = pA V
    truth("B SymPy: A alone obeys pA V = P m", sp.simplify(pA_V * V - P * m) == 0)
    chk("B Prop. 1 example: twice the force, 1/2 of the space", 1 / F(2), F(1, 2))
    chk("B Prop. 1 example: three times the force, 1/3 of the space", 1 / F(3), F(1, 3))


# ---------------------------------------------------------------- C. the spacing
def sec_c():
    N, L = sp.symbols("N L", positive=True)
    sol = sp.solve(sp.Eq(N * L ** 3, 1), L)
    truth("C SymPy: N L^3 = 1 gives L = N^(-1/3)", sol == [N ** sp.Rational(-1, 3)])
    truth("C SymPy: a density 8 times larger halves the spacing", sp.simplify((8 * N) ** sp.Rational(-1, 3) / N ** sp.Rational(-1, 3) - sp.Rational(1, 2)) == 0)
    chk("C 8^(-1/3) = 1/2", sp.Integer(8) ** sp.Rational(-1, 3), sp.Rational(1, 2))
    chk("C a density 27 times larger divides the spacing by 3", sp.Integer(27) ** sp.Rational(-1, 3), sp.Rational(1, 3))
    chk("C a density twice larger: spacing 2^(-1/3) = 0.7937", F(round(2 ** (-1 / 3), 4)).limit_denominator(10000), F("0.7937"))
    chk("C the volume per particle 1/N is L^3", sp.simplify(1 / N - (N ** sp.Rational(-1, 3)) ** 3), 0)


# ---------------------------------------------------------------- D. the five atmospheres of 1801
def sec_d():
    az, ox, aq, co = F("21.2"), F("7.8"), F("0.5"), F("0.5")
    chk("D 21.2 + 7.8 = 29.0", az + ox, F("29.0"))
    chk("D 21.2 + 7.8 + 0.5 + 0.5 = 30.0", az + ox + aq + co, F("30.0"))
    chk("D 0.5 + 0.5 = 1.0 for vapour and carbonic acid", aq + co, 1)
    # the printed range of the aqueous vapour: 0.05 inch (half a tenth, a cold winter here) to 1 inch (the torrid zone)
    chk("D with the vapour at half a tenth, 0.05: sum 29.55", az + ox + F("0.05") + co, F("29.55"))
    chk("D with the vapour at 1 inch: sum 30.5", az + ox + 1 + co, F("30.5"))
    chk("D range of the sum from the printed range of the vapour: 0.95", (az + ox + 1 + co) - (az + ox + F("0.05") + co), F("0.95"))
    chk("D 21.2 / 7.8 = 106/39", az / ox, F(106, 39))
    truth("D 106/39 = 2.72", round(float(F(106, 39)), 2) == 2.72)


# ---------------------------------------------------------------- E. 1801 against 1805
def sec_e():
    az, ox, aq, co = F("21.2"), F("7.8"), F("0.5"), F("0.5")
    az5, ox5, aq5, co5 = F("23.36"), F("6.18"), F("0.44"), F("0.02")
    chk("E 1805 Table I: 23.36 + 6.18 + .44 + .02 = 30.00", az5 + ox5 + aq5 + co5, 30)
    chk("E azotic: 21.2 - 23.36 = -2.16", az - az5, F("-2.16"))
    chk("E oxygenous: 7.8 - 6.18 = +1.62", ox - ox5, F("1.62"))
    chk("E aqueous vapour: 0.5 - 0.44 = +0.06", aq - aq5, F("0.06"))
    chk("E carbonic acid: 0.5 - 0.02 = +0.48", co - co5, F("0.48"))
    chk("E the four differences add to 0", (az - az5) + (ox - ox5) + (aq - aq5) + (co - co5), 0)
    chk("E carbonic acid 0.5 / 0.02 = 25", co / co5, 25)
    chk("E azotic 23.36 / 21.2 = 1.1019", F(round(float(az5 / az), 4)).limit_denominator(10000), F("1.1019"))
    chk("E oxygenous 7.8 / 6.18 = 1.2621", F(round(float(ox / ox5), 4)).limit_denominator(10000), F("1.2621"))
    # shares of the two dry gases
    s01, s05 = ox / (az + ox), ox5 / (az5 + ox5)
    chk("E 1801 share 7.8/29.0 = 39/145", s01, F(39, 145))
    chk("E 1805 share 6.18/29.54 = 309/1477", s05, F(309, 1477))
    truth("E 39/145 = 0.269 and 309/1477 = 0.209", (round(float(s01), 3), round(float(s05), 3)) == (0.269, 0.209))
    chk("E 29.54 = 23.36 + 6.18", az5 + ox5, F("29.54"))
    # bounds: half-units of BOTH printed inputs of each share
    lo1, hi1 = corners(lambda a, o: o / (a + o), [az, ox], [F(1, 20), F(1, 20)])
    truth("E 1801 share bound 0.2672 to 0.2707", (round(float(lo1), 4), round(float(hi1), 4)) == (0.2672, 0.2707))
    lo5, hi5 = corners(lambda a, o: o / (a + o), [az5, ox5], [F(1, 200), F(1, 200)])
    truth("E 1805 share bound 0.2090 to 0.2094 (23.36 and 6.18 to the half of 0.01)", (round(float(lo5), 4), round(float(hi5), 4)) == (0.2090, 0.2094))
    truth("E the box of the printed 21 per cent, 0.205 to 0.215 (half unit 0.5 per cent), lies below the 1801 bound", F(215, 1000) < lo1)
    truth("E the box 0.205 to 0.215 contains the 1805 bound", F(205, 1000) <= lo5 and hi5 <= F(215, 1000))
    chk("E the box lies below the 1801 bound by 0.0522 (rounded to 0.0001)", F(round(float(lo1 - F(215, 1000)), 4)).limit_denominator(10000), F("0.0522"))
    truth("E the two bounds do not overlap", hi5 < lo1)
    truth("E the gap between the bounds is 0.058 (rounded to 0.001)", round(float(lo1 - hi5), 3) == 0.058)
    chk("E 1801 share over 1805 share = 57603/44805", s01 / s05, F(57603, 44805))
    truth("E 57603/44805 = 1.286", round(57603 / 44805, 3) == 1.286)
    chk("E the 1801 share minus the 1805 share is 0.060 (rounded)", F(round(float(s01 - s05), 3)).limit_denominator(1000), F("0.060"))


# ---------------------------------------------------------------- F. principle 1 used for a vapour (p. 573)
def sec_f():
    # air condensed into space 1 by 60 inches; water of 212 F gives a vapour of 30 inches; the air expands until its force is 30
    P, e = F(60), F(30)
    p_air = P - e                 # the air alone must press 60 - 30 = 30 inches
    V = P * 1 / p_air             # Prop. 1 for the air alone: p V = 60 x 1
    chk("F the air must press 30 inches when the vapour presses 30 of the 60", p_air, 30)
    chk("F the air then fills a space 2 (60 x 1 / 30)", V, 2)
    chk("F 30 + 30 = 60: the two together support the pressure of 60 inches", p_air + e, 60)
    # the rule of p. 572, p/(p - f), for p = 60, f = 30
    chk("F p/(p - f) = 60/30 = 2", P / (P - e), 2)
    p, f = sp.symbols("p f", positive=True)
    truth("F SymPy: 1 + f/(p - f) = p/(p - f)", sp.simplify(1 + f / (p - f) - p / (p - f)) == 0)


def main():
    for fn in (sec_a, sec_b, sec_c, sec_d, sec_e, sec_f):
        fn()
    print(f"checks: {n_chk}")
    print("PASS")


main()
