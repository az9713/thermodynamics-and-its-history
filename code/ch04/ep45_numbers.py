# code/ch04/ep45_numbers.py -- every printed number of episode 4.5 (expansive working: the patent of 1782, Watt's example, Hornblower).
# Run from ROOT:  python -X utf8 code/ch04/ep45_numbers.py      (prints PASS at the end)
# Data are typed inline from Muirhead, Origin and Progress of the Mechanical Inventions of James Watt (1854), vol. 3, pp. 55-63, 86-87
# and Plate VIII Fig. 1 (EVIDENCE.md REPORT 9.3 section F; ledger 4:L-X4-5 to L-X4-10), and from the dates of REPORT 9.3 and 9.4.
# Exact arithmetic with fractions.Fraction where the source prints fractions; SymPy for the derivations. Modern values are [assumption].
import datetime
import math
from fractions import Fraction as F

import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


# ---------------------------------------------------------------------------------------------------------
section("A. (4.120) to (4.123): the mean pressure over the stroke under pressure inversely as volume")
x, c, p0, A, ell = sp.symbols("x c p0 A ell", positive=True)
p_up = p0                      # 0 <= x <= c: steam admitted at p0
p_dn = p0 * c / x              # c <= x <= 1: p V = const, V proportional to x
work_up = sp.integrate(p_up, (x, 0, c))
work_dn = sp.integrate(p_dn, (x, c, 1))
check(sp.simplify(work_up - p0 * c) == 0, "A1: integral of p0 from 0 to c is p0 c")
check(sp.simplify(work_dn - p0 * c * sp.log(1 / c)) == 0, "A2: integral of p0 c / x from c to 1 is p0 c ln(1/c)")
f_c = sp.simplify((work_up + work_dn) / p0)
check(sp.simplify(f_c - c * (1 + sp.log(1 / c))) == 0, "A3: f(c) = c (1 + ln(1/c))")
g_c = sp.simplify(f_c / c)
check(sp.simplify(g_c - (1 + sp.log(1 / c))) == 0, "A4: g(c) = f(c)/c = 1 + ln(1/c)")
check(sp.simplify(sp.diff(f_c, c) - sp.log(1 / c)) == 0, "A5: f'(c) = ln(1/c) > 0 for 0 < c < 1: more steam, more work")
check(sp.simplify(sp.diff(g_c, c) + 1 / c) == 0, "A6: g'(c) = -1/c < 0: less work per unit of steam as c grows")
check(sp.limit(f_c, c, 1) == 1 and sp.limit(g_c, c, 1) == 1, "A7: at c = 1 (no expansion) f = g = 1")
check(sp.limit(f_c, c, 0, "+") == 0 and sp.limit(g_c, c, 0, "+") == sp.oo, "A8: as c -> 0, f -> 0 and g -> infinity (the model, with no back pressure)")
FV = {}
for cc in (F(1, 4), F(1, 3), F(1, 2)):
    cs = sp.Rational(cc.numerator, cc.denominator)
    FV[cc] = (float(f_c.subs(c, cs)), float(g_c.subs(c, cs)))
    print("c = %s: f = %.6f  g = %.6f" % (cc, FV[cc][0], FV[cc][1]))
check(close(FV[F(1, 4)][0], 0.5965736, 1e-6) and close(FV[F(1, 3)][0], 0.6995374, 1e-6) and close(FV[F(1, 2)][0], 0.8465736, 1e-6),
      "A9: f(1/4) = 0.5966, f(1/3) = 0.6995, f(1/2) = 0.8466")
check(close(FV[F(1, 4)][1], 2.3862944, 1e-6) and close(FV[F(1, 3)][1], 2.0986123, 1e-6) and close(FV[F(1, 2)][1], 1.6931472, 1e-6),
      "A10: g(1/4) = 2.386, g(1/3) = 2.099, g(1/2) = 1.693")
check(close(math.log(4), 1.3862944, 1e-6) and close(0.25 * (1 + math.log(4)), FV[F(1, 4)][0], 1e-9), "A11: f(1/4) = (1 + ln 4)/4 with ln 4 = 1.386294")
check(FV[F(1, 4)][0] > 0.5, "A12: 0.5966 > 1/2 ('more than one-half')")

# ---------------------------------------------------------------------------------------------------------
section("B. (4.125): the three pressures of the example (p. 62)")
P0 = 14   # pounds on the square inch, the value the example uses ("nearly fourteen pounds")
dens = [F(1, 2), F(1, 3), F(1, 4)]
stroke_frac = [F(1, 2), F(3, 4), F(1)]
pr = [P0 * F(1, 4) / s for s in stroke_frac]
check(pr == [7, F(14, 3), F(7, 2)], "B1: p(1/2) = 7, p(3/4) = 14/3, p(1) = 7/2 lb with p0 = 14 and c = 1/4")
check([P0 * d for d in dens] == [7, F(14, 3), F(7, 2)], "B2: the same numbers as 14 lb times 1/2, 1/3, 1/4")
check([F(1, 4) / s for s in stroke_frac] == dens, "B3: Watt's fractions 1/2, 1/3, 1/4 are c/x, the density against the density at cut-off")
check(F(14, 3) == 4 + F(2, 3), "B4: 14/3 = 4 2/3 lb")
check([8 * s for s in stroke_frac] == [4, 6, 8], "B5: in a cylinder of 8 feet the three points are at 4, 6 and 8 feet (shut-off at 2 feet = c 8)")
check(2 == 8 * F(1, 4), "B6: steam shut off at two feet of 8: one fourth of the stroke")

# ---------------------------------------------------------------------------------------------------------
section("C. (4.126), (4.127): Watt's sum of twenty ordinates (Plate VIII Fig. 1)")
ords = [F(1)] * 5 + [F(5, n) for n in range(6, 21)]
check(len(ords) == 20, "C1: twenty ordinates")
mean20 = sum(ords) / 20
printed = {6: "0.833", 7: "0.714", 8: "0.625", 9: "0.555", 10: "0.500", 11: "0.454", 12: "0.417", 13: "0.385", 14: "0.357", 15: "0.333",
           16: "0.312", 17: "0.294", 18: "0.277", 19: "0.262", 20: "0.250"}
mean_printed = (5 + sum(F(v) for v in printed.values())) / 20
print("exact mean %.6f; mean of printed decimals %.6f; sum of the 20 ordinates exact %.6f" % (float(mean20), float(mean_printed), float(sum(ords))))
check(close(mean20, 0.57859, 5e-5), "C2: the exact mean of the twenty ordinates is 0.5786")
check(close(sum(ords), 11.5718, 5e-4), "C3: the sum of the twenty ordinates is 11.572")
check(close(mean_printed * 20, 11.568, 5e-4), "C3a: the printed decimals add to 11.568")
check(close(mean_printed, 0.5784, 5e-5), "C4: the mean of the printed decimals is 0.5784")
check(mean20 > F(57, 100) and mean_printed > F(57, 100), "C5: both exceed 0.57 ('greater than fifty-seven hundred parts')")
check(all(abs(F(printed[n]) - F(5, n)) < F(1, 1000) for n in printed if n != 19), "C6: each printed decimal but that of division 19 is 5/n to within 0.001 (some are cut, some rounded)")
check(abs(F(printed[19]) - F(5, 19)) > F(1, 1000) and close(F(5, 19), 0.263158, 1e-6) and close(abs(F(printed[19]) - F(5, 19)), 0.001158, 1e-6),
      "C7: division 19 prints 0.262 against 5/19 = 0.2632 (difference 0.0012)")
# right-end sum of a falling function: S_n = (1/n) sum_{i=1}^n phi(i/n) <= integral of phi over [0,1]
phi = lambda t: min(F(1), F(1, 4) / t) if t > 0 else F(1)
S20 = sum(phi(F(i, 20)) for i in range(1, 21)) / 20
check(S20 == mean20, "C8: the twenty ordinates are phi(i/20), i = 1..20, phi(t) = p(t)/p0 = min(1, (1/4)/t)")
# proof of S_n <= integral: on [(i-1)/n, i/n] phi >= phi(i/n) because phi is non-increasing; sum the n inequalities.
t_s, i_s = sp.symbols("t i", positive=True)
check(sp.simplify(sp.diff(c / t_s, t_s) + c / t_s**2) == 0 and sp.simplify(sp.diff(c / t_s, t_s).subs({c: sp.Rational(1, 4), t_s: sp.Rational(1, 2)})) < 0,
      "C9: d/dt (c/t) = -c/t^2 < 0: the falling branch is decreasing; the branch p0 is constant: phi is non-increasing")
integral = float(f_c.subs(c, sp.Rational(1, 4)))
gap = integral - float(mean20)
print("integral %.6f, S20 %.6f, gap %.6f" % (integral, float(mean20), gap))
check(float(mean20) < integral and close(gap, 0.0180, 5e-4), "C10: S20 = 0.5786 lies below the integral 0.5966 by 0.0180")
# size of the gap for n = 20 from the bound S_n >= integral - (phi(0) - phi(1))/n:  phi(0)=1, phi(1)=1/4
lo = integral - (1 - 0.25) / 20
check(lo <= float(mean20) <= integral and close(lo, 0.5591, 5e-4), "C11: integral - (1 - 1/4)/20 = 0.5591 <= S20 <= integral: the sum is 0.0375 below at most")
# the midpoint sum for comparison (book's computation): the rule would have been closer
mid20 = sum(phi(F(2 * i - 1, 40)) for i in range(1, 21)) / 20
check(close(mid20, 0.5962, 5e-5) and abs(float(mid20) - integral) < gap, "C12: the midpoint sum of the same curve is 0.5962, nearer to the integral than Watt's sum")
check(close(float(mean20) / integral, 0.9698, 5e-4), "C13: Watt's sum is 0.970 of the integral")

# ---------------------------------------------------------------------------------------------------------
section("D. (4.128), (4.129): the load, the mean pressure, the back pressure")
check(F(10) * F(1, 2) == 5, "D1: 10 lb times 1/2 = 5 lb ('five pounds')")
mean_p = P0 * FV[F(1, 4)][0]
check(close(mean_p, 8.352, 5e-4) and close(mean_p - 5, 3.352, 5e-4), "D2: mean steam pressure 14 x 0.5966 = 8.352 lb; 3.352 lb remain after 5 lb")
check(close(mean_p / 10, 0.8352, 5e-5), "D3: the mean pressure 8.352 is 0.835 of the 10 lb of the full-pressure load")
check(close(P0 * 0.25 / 10, 0.35, 1e-9), "D4: the pressure at the end of the stroke, 3.5 lb, is 0.35 of 10 lb: steam pressure alone cannot hold the 10 lb load at the end of the stroke")
back = (P0 * FV[F(1, 4)][0] - 1) / (0.25) / (P0 - 1)
check(close(back, 2.2617, 5e-4), "D5: with 1 lb of back pressure the work per unit of steam is 2.262 times that of full admission at 14 - 1 lb")
# derivation of D5: work per stroke with back pressure pb is A l [p0 f(c) - pb]; steam used c A l; full admission: A l (p0 - pb) per A l of steam
pb = sp.symbols("pb", positive=True)
net = sp.simplify((p0 * f_c - pb) / c / (p0 - pb))
check(abs(float(net.subs({p0: 14, c: sp.Rational(1, 4), pb: 1})) - back) < 1e-9, "D6: SymPy: (p0 f(c) - pb)/(c (p0 - pb)) at p0 = 14, c = 1/4, pb = 1")
check(close(FV[F(1, 4)][1], 2.3863, 5e-5) and back < FV[F(1, 4)][1], "D7: 2.262 < 2.386")
# the lowest cut-off at which the expanded steam still exceeds 1 lb back pressure: p0 c >= pb  => c >= pb/p0
check(F(1, 14) == F(1) / P0 and close(1 / 14, 0.0714, 5e-4), "D8: with pb = 1 lb the expansion does work only while p0 c / x >= 1 lb: at x = 1 this needs c >= 1/14 = 0.0714")
c_min = F(1, 14)
fb = lambda cc: (P0 * float(cc) * (1 + math.log(1 / float(cc))) - 1)
check(close(fb(c_min), math.log(14), 1e-9) and close(math.log(14), 2.6391, 5e-5), "D9: net work of the stroke per unit of piston area and stroke at c = 1/14, pb = 1 lb: ln 14 = 2.639 lb")
# net work per unit of steam as a function of c for p0 = 14, pb = 1: maximum
cs_ = sp.symbols("c", positive=True)
w_unit = (14 * (1 + sp.log(1 / cs_)) - 1 / cs_)
crit = sp.solve(sp.diff(w_unit, cs_), cs_)
check(len(crit) == 1 and sp.simplify(crit[0] - sp.Rational(1, 14)) == 0, "D10: SymPy: the net work per unit of steam, 14 (1 + ln(1/c)) - 1/c, has its maximum at c = 1/14")
check(close(w_unit.subs(cs_, sp.Rational(1, 14)), 14 * (1 + math.log(14)) - 14, 1e-9) and close(14 * math.log(14), 36.9468, 5e-4),
      "D11: at c = 1/14 the net work per unit of steam is 14 ln 14 = 36.95 lb per square inch (per unit volume of steam)")
check(close(float(w_unit.subs(cs_, sp.Rational(1, 14))) / 13, 2.8421, 5e-4) and close(float(w_unit.subs(cs_, sp.Rational(1, 4))) / 13, 2.2618, 5e-4), "D11a: net work per unit of steam against that of full admission at 13 lb net: 2.842 at c = 1/14 and 2.262 at c = 1/4")
check(close(w_unit.subs(cs_, sp.Rational(1, 4)), 14 * 2.3862944 - 4, 1e-6) and close(14 * 2.3862944 - 4, 29.408, 5e-3), "D12: at c = 1/4 it is 29.41")

# ---------------------------------------------------------------------------------------------------------
section("E. (4.130), (4.135): the unit of the example; the steam per unit of work")
INHG = F(338638, 100)          # Pa per inch of mercury at 32 F, NIST SP 811 [assumption]
PSI = F(6894757, 1000)         # Pa per pound on the square inch [assumption]
psi30 = 30 * INHG / PSI
check(close(psi30, 14.735, 5e-4), "E1: 30 inches of mercury = 14.735 lb on the square inch")
check(close(psi30 / 14, 1.0525, 5e-4), "E2: 14.735/14 = 1.0525")
check(close(0.25 / FV[F(1, 4)][0], 0.419, 5e-4) and close(1 / FV[F(1, 4)][1], 0.419, 5e-4), "E3: steam per unit of work (1/4)/0.5966 = 0.419 = 1/g(1/4)")
check(close(1 - 0.25 / FV[F(1, 4)][0], 0.581, 5e-4), "E4: saving of steam per unit of work, in the model: 0.581")
check(close(FV[F(1, 3)][1] / FV[F(1, 4)][1], 0.8795, 5e-4), "E5: g(1/3)/g(1/4) = 0.880")

# ---------------------------------------------------------------------------------------------------------
section("F. (4.131) to (4.134): dates, ages, spans")
d_horn = datetime.date(1781, 7, 13)
d_grant = datetime.date(1782, 3, 12)
d_sign = datetime.date(1782, 7, 3)
d_enrol = datetime.date(1782, 7, 4)
check((d_grant - d_horn).days == 242, "F1: 13 July 1781 to 12 Mar. 1782: 242 days")
check((d_enrol - d_horn).days == 356, "F2: 13 July 1781 to 4 July 1782: 356 days")
check((d_horn - datetime.date(1781, 6, 24)).days == 19 and (datetime.date(1781, 7, 16) - d_horn).days == 3, "F3: Watt to Boulton 24 June 1781 is 19 days before Hornblower's patent; 16 July is 3 days after")
check((datetime.date(1781, 7, 25) - d_horn).days == 12, "F4: Watt at Penryn on 25 July 1781, 12 days after")


def ymd(a, b):
    y = b.year - a.year
    m = b.month - a.month
    d = b.day - a.day
    if d < 0:
        m -= 1
        d += (b.replace(day=1) - datetime.timedelta(days=1)).day
    if m < 0:
        y -= 1
        m += 12
    return (y, m, d)


check(ymd(datetime.date(1753, 7, 5), d_horn) == (28, 0, 8), "F5: Jonathan Carter Hornblower at his patent: 28 years 0 months 8 days")
check((datetime.date(1775, 5, 8) - datetime.date(1775, 2, 22)).days == 75, "F6: 22 Feb. to 8 May 1775: 75 days")


def plus_months(d, k):
    y = d.year + (d.month - 1 + k) // 12
    m = (d.month - 1 + k) % 12 + 1
    return d.replace(year=y, month=m)


check(plus_months(d_grant, 4) == datetime.date(1782, 7, 12), "F7: four calendar months from 12 Mar. 1782 end on 12 July 1782")
check((datetime.date(1782, 7, 12) - d_sign).days == 9 and (datetime.date(1782, 7, 12) - d_enrol).days == 8, "F8: 3 July is 9 days and 4 July 8 days before the limit")
check((d_sign - d_grant).days == 113 and (d_enrol - d_grant).days == 114, "F9: 12 Mar. to 3 July 113 days; to 4 July 114 days")
check((datetime.date(1782, 2, 23) - datetime.date(1781, 10, 25)).days == 121 and (datetime.date(1782, 2, 23) - datetime.date(1781, 10, 26)).days == 120,
      "F10: the patent of 1781, grant 25 or 26 Oct. 1781 to enrolment 23 Feb. 1782: 121 or 120 days")
check((d_grant - datetime.date(1781, 10, 25)).days == 138, "F11: grant of 25 Oct. 1781 to the grant of 12 Mar. 1782: 138 days")
check((datetime.date(1781, 7, 13) - datetime.date(1777, 8, 4)).days == 1439, "F12: Watt at Chacewater on 4 Aug. 1777 to Hornblower's patent: 1439 days (3 years 11 months 9 days)")
check(ymd(datetime.date(1777, 8, 4), d_horn) == (3, 11, 9), "F13: 3 years 11 months 9 days")
check(d_horn.strftime("%A") == "Friday" and d_grant.strftime("%A") == "Tuesday" and d_sign.strftime("%A") == "Wednesday" and d_enrol.strftime("%A") == "Thursday",
      "F14: weekdays: 13 July 1781 Friday; 12 Mar. 1782 Tuesday; 3 July 1782 Wednesday; 4 July 1782 Thursday")
check(datetime.date(1781, 11, 19).strftime("%A") == "Monday", "F15: 19 Nov. 1781 was a Monday")
check((datetime.date(1781, 11, 19) - d_horn).days == 129, "F16: Watt to Boulton 19 Nov. 1781 is 129 days after Hornblower's patent")
check(ymd(datetime.date(1736, 1, 19), d_grant) == (46, 1, 21), "F17: Watt at the grant of 12 Mar. 1782: 46 years 1 month 21 days")
# the years of the 1769 patent, 14 years, and the Act 25 years
check(plus_months(datetime.date(1769, 1, 5), 12 * 14) == datetime.date(1783, 1, 5), "F18: Letters Patent of 5 Jan. 1769 for 14 years end on 5 Jan. 1783 (the Act of 1775 extends the privilege)")

print("\nPASS ep45_numbers.py: %d checks" % N)
