# code/ch13/ep137_numbers.py -- the numbers of Clapeyron 1834, pp. 181 to 187 (episode 13.7), checked by assertion.
# Exact arithmetic with fractions.Fraction where the print gives decimals or ratios; SymPy for each derivation;
# float only for the ratios of two large numbers (marked). Printed data are typed inline from the page images
# (Clapeyron 1834, leaves 29 to 35 of the scan, read by the writer of 13.7). Modern values only through
# code/ch13/ch13_modern_values.py (NIST SP 811 B.8 and B.9). Run from the book root:
#     python -X utf8 code/ch13/ep137_numbers.py          (prints PASS at the end)
import contextlib
import io
import itertools
import os
import runpy
from fractions import Fraction as F

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def section(t):
    print("\n== " + t + " ==")


def pct(x, ref):
    return (float(x) / float(ref) - 1.0) * 100.0


_b = io.StringIO()
with contextlib.redirect_stdout(_b):
    mv = runpy.run_path(os.path.join(HERE, "ch13_modern_values.py"))
check(_b.getvalue().strip().endswith("PASS"), "ch13_modern_values.py prints PASS")
T0, kgm = mv["T0"], mv["kgm"]
J_IT = kgm["IT"]

# ------------------------------------------------------------------------------------------
section("A. p. 181: the chain from Q = R(B - C log p) to 1/C = 1,41 (SymPy)")
t, p, v, R, dt, dv = sp.symbols("t p v R dt dv", positive=True)
B = sp.Function("B")(t)
C = sp.Function("C")(t)
Q = R * (B - C * sp.log(p))
cp_ = sp.diff(Q, t)                      # (dQ/dt) at constant p : the specific heat at constant pressure of the print
Qp = sp.diff(Q, p)
check(sp.simplify(Qp + R * C / p) == 0, "dQ/dp = -R C/p")
check(sp.simplify(cp_ - R * (sp.diff(B, t) - sp.log(p) * sp.diff(C, t))) == 0, "dQ/dt at constant p = R(dB/dt - log p dC/dt)")
# dQ = 0 for a sudden change dv: c_p dt + (dQ/dp) dp = 0 with dp from d(pv) = R dt: p dv + v dp = R dt
dp_ = (R * dt - p * dv) / v
rel = sp.simplify(cp_ * dt + Qp * dp_)
# the print's relation: (dt/C) c_p = R dp/p = (R dt - p dv)/(267 + t), with p v = R (267 + t)
lhs_print = dt / C * cp_
# dividing 0 = c_p dt - R C dp/p by C gives the print's (dt/C) c_p = R dp/p
eq_zero = cp_ * dt - R * C * dp_ / p
eq_print = lhs_print - R * dp_ / p
check(sp.simplify(eq_zero / C - eq_print) == 0, "0 = c_p dt - R C dp/p  is  (dt/C) c_p = R dp/p")
# R dp/p = (R dt - p dv)/(267 + t) when p v = R (267 + t)
check(sp.simplify((R * dp_ / p - (R * dt - p * dv) / (267 + t)).subs(p, R * (267 + t) / v)) == 0, "R dp/p = (R dt - p dv)/(267 + t)")
# at t = 0, dv = -v/267, dt = 0,421 (the print's replacement), p v = 267 R:
D, cpn = sp.symbols("D c_p", positive=True)
inv_c = sp.symbols("invC")
sol = sp.solve(sp.Eq(D * inv_c * cpn, (R * D + R * 267 * (sp.Rational(1, 267))) / 267), inv_c)[0]  # p dv = -pv/267 = -R at t = 0
check(sp.simplify(sol - R * (1 + D) / (267 * D * cpn)) == 0, "1/C = R (1 + D)/(267 D c_p) at t = 0")
vv, pp = sp.symbols("vv pp", positive=True)
sol2 = sp.simplify(sol.subs(R, pp * vv / 267))
check(sp.simplify(sol2 - pp * vv * (1 + D) / (267 ** 2 * D * cpn)) == 0, "1/C = p v (1 + D)/(267^2 D c_p)")


def invC(P, vol=F("0.770"), Dd=F("0.421"), c=F("0.267")):
    return P * vol * (1 + Dd) / (267 * 267 * Dd * c)


check(round(float(invC(F(10230))), 4) == 1.3968, "1/C at the printed p = 10230: 1.3968")
check(round(pct(1.41, invC(F(10230))), 2) == 0.94, "1,41 is 0.94 per cent above 1.3968")
print("pv = %s kg m; R = pv/267 = %.4f; 1/C = %.6f" % (F(10230) * F("0.770"), float(F(10230) * F("0.770") / 267), float(invC(F(10230)))))
# the arithmetic of the print's relation at t = 0, step by step
R0 = F(10230) * F("0.770") / 267
lhs0 = F("0.421") * F("0.267") * invC(F(10230))        # (dt/C) c_p with 1/C = 1.3968
rhs0 = R0 * (F("0.421") + 1) / 267
check(lhs0 == rhs0, "(0,421/C) 0,267 = R (1 + 0,421)/267 exactly for 1/C = invC(10230)")

# ------------------------------------------------------------------------------------------
section("B. The pressure that the print's 1,41 needs, with the printed digits as bounds")
p_star = F("1.41") * F(10230) / invC(F(10230))
check(round(float(p_star), 1) == 10326.4, "p that gives exactly 1.41: 10326.4")
check(round(float(invC(F(10333))), 4) == 1.4109 and round(float(invC(F(10330))), 4) == 1.4105, "p = 10333 gives 1.4109; p = 10330 gives 1.4105")
# the print 1,41 is read to its last digit: 1.405 to 1.415. The inputs are read to the half-unit of their last printed digit.
lo, hi = F("1.405"), F("1.415")
Pl = lo * F(10230) / invC(F(10230))
Ph = hi * F(10230) / invC(F(10230))
print("p for 1.405 to 1.415 with the inputs as printed: %.1f to %.1f" % (float(Pl), float(Ph)))
check(Pl < F(10333) < Ph and not (Pl < F(10230) < Ph), "10333 lies in the interval, 10230 does not")
# widen by the half-units of 0,770 (v), 0,267 (c_p), 0,421 (D); the print gives 0,421 and 0,267 with three digits
corners = []
for dvv, dd, dc in itertools.product((F(-5, 10000), F(5, 10000)), repeat=3):
    corners.append(invC(F(10230), F("0.770") + dvv, F("0.421") + dd, F("0.267") + dc))
mn, mx = min(corners), max(corners)
Plw, Phw = lo * F(10230) / mx, hi * F(10230) / mn
print("p for 1,41 with the half-unit of v, D, c_p as well: %.1f to %.1f" % (float(Plw), float(Phw)))
check(Plw < F(10333) < Phw, "10333 inside the widened interval")
check(not (Plw < F(10230) < Phw), "10230 outside the widened interval")

# ------------------------------------------------------------------------------------------
section("C. p. 183: the four rows (1/C = (dp/dt)/k, k = latent heat per m3 of vapour)")
# columns as printed: 1/(dp/dt) in atmospheres per degree, density of the vapour (air = 1), latent heat per kg, boiling point, 1/C
rows = {
    "ether": (F("28.12"), F("2.280"), F("90.8"), F("35.5"), F("1.365")),
    "alcohol": (F("25.19"), F("1.258"), F("207.7"), F("78.8"), F("1.208")),
    "water": (F("29.1"), F("0.451"), F("543.0"), F(100), F("1.115")),
    "turpentine": (F(30), F("3.207"), F("76.8"), F("156.8"), F("1.076")),
}
V_AIR = F("0.770")      # m3 of 1 kg of air at 0 degC and the atmosphere (p. 181)


def row_invC(P, x, dens_at_0=True):
    inv, dens, L, tb, _ = x
    d = dens if dens_at_0 else dens * 267 / (267 + tb)
    k = L * d / V_AIR                  # heat per m3 of vapour, delta/rho neglected (p. 183)
    return (P / inv) / k


for P in (F(10230), F(10333)):
    print("p = %s: " % P + ", ".join("%s %.4f" % (n, float(row_invC(P, x))) for n, x in rows.items()))
check([round(float(row_invC(F(10230), x)), 4) for x in rows.values()] == [1.3531, 1.1968, 1.1053, 1.0661], "p. 183 rows at 10230")
check([round(float(row_invC(F(10333), x)), 4) for x in rows.values()] == [1.3667, 1.2088, 1.1165, 1.0768], "p. 183 rows at 10333")
check([round(float(row_invC(F(10333), x) - x[4]), 4) for x in rows.values()] == [0.0017, 0.0008, 0.0015, 0.0008], "differences at 10333: 0.0017, 0.0008, 0.0015, 0.0008")
# the reading of "la densite de l'air etant 1": air at the same temperature and pressure as the vapour would give a different 1/C
alt = {n: row_invC(F(10333), x, dens_at_0=False) for n, x in rows.items()}
print("other reading (air at the boiling point), p = 10333: " + ", ".join("%s %.4f" % (n, float(a)) for n, a in alt.items()))
check(all(abs(float(alt[n]) - float(x[4])) > 0.1 for n, x in rows.items()), "the other reading is 0.1 or more away from every printed row")
check(all(abs(float(row_invC(F(10333), x)) - float(x[4])) < 0.002 for x in rows.values()), "the reading 'air at 0 degC' is within 0.002 of every row")
# the pressure that closes each row exactly, with the printed digits of every input as bounds
print("p that closes each row exactly (inputs as printed) and with the half-units of the inputs:")
Pint = []
for n, x in rows.items():
    inv, dens, L, tb, pr = x
    exact = F(10333) * pr / row_invC(F(10333), x)
    # bound: print +- 0.0005; inv, dens, L +- half-unit of the last digit
    hu = lambda d: F(5, 10 ** (d + 1))          # half-unit of a last printed digit with d decimals
    inv_d = {F("28.12"): 2, F("25.19"): 2, F("29.1"): 1, F(30): 0}[inv]
    lo_ = (pr - F(5, 10000)) * ((inv - hu(inv_d)) * (L - hu(1)) * (dens - hu(3)) / V_AIR)
    hi_ = (pr + F(5, 10000)) * ((inv + hu(inv_d)) * (L + hu(1)) * (dens + hu(3)) / V_AIR)
    Pint.append((lo_, hi_))
    print("  %-10s exact %.1f; bounds %.1f to %.1f; 10230 inside: %s" % (n, float(exact), float(lo_), float(hi_), lo_ < 10230 < hi_))
check([lo_ < 10230 < hi_ for lo_, hi_ in Pint] == [False, False, False, True], "10230 is inside the bounds of the turpentine row only")
inter_lo = max([lo_ for lo_, _ in Pint] + [Plw])
inter_hi = min([hi_ for _, hi_ in Pint] + [Phw])
print("intersection of the four rows and the 1,41 interval: %.1f to %.1f" % (float(inter_lo), float(inter_hi)))
check(inter_lo < inter_hi, "the intervals have a common part")
check(not (inter_lo < F(10230) < inter_hi), "10230 is not in the common part")
check(inter_lo < F(10333) < inter_hi, "10333 is in the common part")

# ------------------------------------------------------------------------------------------
section("D. p. 184: C at 0 and at 100 degrees, and dC/dt")
C0, C100 = 1 / F("1.41"), 1 / F("1.115")
check(round(float(C0), 4) == 0.7092 and round(float(C100), 4) == 0.8969, "C = 0,7092 and 0,8969")
inc = C100 - C0
rate = inc / 100
check(round(float(inc), 4) == 0.1876 and round(float(rate), 6) == 0.001876, "increase 0.1876 (print 0,187), rate 0.001876 (print 0,00187)")
check(int(float(inc) * 1000) == 187 and int(float(rate) * 100000) == 187, "the print truncates: 0.1876 -> 0,187 and 0.001876 -> 0,00187")
LB = F("0.002565")
print("0,002565 / 0.001876 = %.3f; C(100) if the rate 0,002565 held from 0 to 100: %.4f, 1/C = %.4f (print 1,115: %.1f per cent)" %
      (float(LB / rate), float(C0 + LB * 100), float(1 / (C0 + LB * 100)), pct(1 / (C0 + LB * 100), F("1.115"))))
check(round(float(LB / rate), 2) == 1.37, "the rate of Laroche and Berard is 1.37 times the rate between 0 and 100")
check(round(float(1 / (C0 + LB * 100)), 4) == 1.0355, "1/C = 1.0355 if 0,002565 held for 100 degrees")
C100b = 1 / F("1.106")
print("with 1,106 at 100: C = %.4f, increase %.4f, rate %.6f" % (float(C100b), float(C100b - C0), float((C100b - C0) / 100)))
check(round(float((C100b - C0) / 100), 6) == 0.001949, "rate with 1,106: 0.001949")

# ------------------------------------------------------------------------------------------
section("E. p. 185: the two columns and the product (1/C)(267 + t)")
ts = [F(0), F("35.5"), F("78.8"), F(100), F("156.8")]
left = [F("1.586"), F("1.292"), F("1.142"), F("1.102"), F("1.072")]
right = [F("1.410"), F("1.365"), F("1.208"), F("1.106"), F("1.078")]
A_ = [F("1.410"), F("1.365"), F("1.208"), F("1.115"), F("1.076")]
check([round(float((a - b) / a * 100), 1) for a, b in zip(left, right)] == [11.1, -5.7, -5.8, -0.4, -0.6], "left minus right, per cent of left")
series = {"A (p. 181 and p. 183)": A_, "B (p. 185, right column)": right, "C (p. 185, left column)": left}
expect = {"A (p. 181 and p. 183)": ([376.5, 412.9, 417.7, 409.2, 456.0], 21.1),
          "B (p. 185, right column)": ([376.5, 412.9, 417.7, 405.9, 456.9], 21.4),
          "C (p. 185, left column)": ([423.5, 390.8, 394.9, 404.4, 454.3], 16.2)}
for n, s in series.items():
    pr = [x * (267 + tt) for x, tt in zip(s, ts)]
    spread = float((max(pr) - min(pr)) / min(pr) * 100)
    check([round(float(q), 1) for q in pr] == expect[n][0] and round(spread, 1) == expect[n][1], "products " + n)
    print("%-28s %s spread %.1f per cent; mean %.1f" % (n, [round(float(q), 1) for q in pr], spread, float(sum(pr) / 5)))
# the effect of the number 267 and of the value at 0 degrees on the spread
for a in (F(267), F(273), T0):
    pr4 = [x * (a + tt) for x, tt in zip(A_[1:], ts[1:])]
    pr5 = [x * (a + tt) for x, tt in zip(A_, ts)]
    print("a = %s: four vapours %s spread %.1f per cent; with t = 0: %.1f per cent" % (
        float(a), [round(float(q), 1) for q in pr4], float((max(pr4) - min(pr4)) / min(pr4) * 100), float((max(pr5) - min(pr5)) / min(pr5) * 100)))
pr4_267 = [x * (267 + tt) for x, tt in zip(A_[1:], ts[1:])]
check(round(float((max(pr4_267) - min(pr4_267)) / min(pr4_267) * 100), 1) == 11.4, "four vapours with 267: spread 11.4 per cent")
# the modern comparison
for tt, x in zip(ts, A_):
    print("t = %-5s printed %.3f modern J/T %.4f difference %+.1f per cent" % (float(tt), float(x), float(J_IT / (T0 + tt)), pct(x, J_IT / (T0 + tt))))
check([round(pct(x, J_IT / (T0 + tt)), 1) for tt, x in zip(ts, A_)] == [-9.8, -1.3, -0.4, -2.5, 8.4], "modern comparison of series A: -9.8, -1.3, -0.4, -2.5, +8.4")
check(round(pct(F("1.586"), J_IT / T0), 1) == 1.5, "1,586 against J/T at 0 degC: +1.5")
check(round(float(J_IT), 2) == 426.93, "1 unit of heat = 426.93 kgf m (IT)")
check(round(float(F(1) / F("0.00375")), 2) == 266.67 and round(pct(F(267), T0), 2) == -2.25 and round(pct(F(800, 3), T0), 2) == -2.37, "267 and 266.67 against 273.15")
# the inference about the left column at 100 degrees: if only the latent heat differs
Lw = F("543.0") * F("1.115") / F("1.102")
print("left column at 100 degrees (1,102) implies a latent heat %.1f against 543.0 (%.1f per cent), if only k differs" % (float(Lw), pct(Lw, F("543.0"))))
check(round(float(Lw), 1) == 549.4, "implied latent heat 549.4")

# ------------------------------------------------------------------------------------------
section("F. p. 186: the heat of the compression of 1/267, 0,07911, and the second route")
h = F("0.267") * F("0.421") / F("1.421")
check(round(float(h), 6) == 0.079104 and round(float(h), 5) == 0.0791, "0,267 x 0,421/1,421 = 0.079104")
h2 = F("0.267") / (1 + 1 / F("0.421"))
check(h2 == h, "0,267 : (1 + 1/0,421) is the same number")
check(round(float(F("0.267") / (1 + F("2.375"))), 6) == round(float(F("0.267") / F("3.375")), 6) == 0.079111, "with 1/0,421 rounded to 2,375: 0.079111 (print 0,07911)")
# the decomposition: c_p = h + c_v, with h the heat of the isothermal expansion by 1/267 and c_v h/0,421
c_p, c_v, hh = sp.symbols("c_p c_v h", positive=True)
Dsym = sp.symbols("D", positive=True)
solh = sp.solve([sp.Eq(c_p, hh + c_v), sp.Eq(c_v, hh / Dsym)], [c_v, hh])
check(sp.simplify(solh[hh] - c_p * Dsym / (1 + Dsym)) == 0, "h = c_p D/(1 + D)")
# the same through (13.196): h = R C/267, c_v = c_p - R C/267, D c_v = h
RC = sp.symbols("RC", positive=True)
check(sp.simplify(sp.solve(sp.Eq(Dsym * (c_p - RC / 267), RC / 267), RC)[0] / 267 - c_p * Dsym / (1 + Dsym)) == 0, "route 2 gives the same h")
# second route with the printed 1/C = 1,41: dQ = R C dv/v, R = p v/267
for P in (F(10230), F(10333)):
    r2 = (P * F("0.770") / 267) * (1 / F("1.41")) / 267
    print("route 2 with C = 1/1,41 and p = %s: %.5f" % (P, float(r2)))
check(round(float((F(10230) * F("0.770") / 267) / F("1.41") / 267), 5) == 0.07837 and round(float((F(10333) * F("0.770") / 267) / F("1.41") / 267), 5) == 0.07915, "0.07837 and 0.07915")
# route 2 with the 1/C of (13.251) is route 1 exactly
check((F(10230) * F("0.770") / 267) / invC(F(10230)) / 267 == h, "with the unrounded reciprocal both routes coincide")
check(round(float(F(10230)*F("0.770")/267**2/F("1.3968")), 6) == 0.079106, "rounding the reciprocal before substitution changes the last digits")
# the literal C = 1/410
lit = (F(10230) * F("0.770") / 267) * F(1, 410) / 267
print("route 2 with the literal C = 1/410: %.6f (print 0,07911): ratio %.1f" % (float(lit), float(h / lit)))
check(round(float(lit), 6) == 0.00027 and round(float(h / lit), 1) == 293.5, "literal 1/410 gives 0.000270, 293.5 times too small")
check(round(1 / 1.41, 4) == 0.7092 and round(1 / 410, 6) == 0.002439, "1/1,41 = 0.7092; 1/410 = 0.002439")
check(round(float(F(410) / F("1.41")), 1) == 290.8, "410/1,41 = 290.8")

# ------------------------------------------------------------------------------------------
section("G. p. 187: iron; the law of p. 180 and the proportion (SymPy), the numbers")
T_, Tp, Tv, Cc, dpp = sp.symbols("T T_p T_v C dp")
# (13.202): dQ = -dp C (dv/dT)_p  with (dv/dT)_p = 1/T_v ... for a body with T(p,v): at constant p, dv/dT = 1/T_v
dQ_ = -dpp * Cc / Tv
alpha_air, alpha_iron, vol = sp.symbols("alpha_air alpha_iron vol", positive=True)
# for a volume vol at 0 degrees with cubic dilatability alpha: (dv/dT)_p = alpha vol
dQ_air = -dpp * Cc * alpha_air * vol
dQ_iron = -dpp * Cc * alpha_iron * vol
check(sp.simplify(dQ_air / dQ_iron - alpha_air / alpha_iron) == 0, "heat ratio = ratio of dilatabilities at equal volume, equal dp, equal C")
x = F("0.07911") * F("0.00003663") / F("0.00375")
check(round(float(x), 7) == 0.0007727 and round(pct(F("0.0007718"), x), 2) == -0.12, "x = 0.0007727 (print 0,0007718: -0.12 per cent)")
print("x from the exact 0.079104: %.7f; the print's 0,0007718 needs 0,07911 replaced by %.5f" % (float(h * F("0.00003663") / F("0.00375")), float(F("0.0007718") * F("0.00375") / F("0.00003663"))))
check(round(float(F("0.0007718") * F("0.00375") / F("0.00003663")), 5) == 0.07901, "the print's x needs 0.07901")
print("alpha_iron needed for 0,0007718: %.4e (print 3.663e-05)" % float(F("0.0007718") * F("0.00375") / F("0.07911")))
check(round(float(F("0.0007718") * F("0.00375") / F("0.07911")) * 1e5, 3) == 3.659, "alpha_iron needed: 3.659e-5")
check(round(float(F(5996) / F("0.77")), 1) == 7787.0, "5996 / 0.77 = 7787.0 kg per m3")
per_kg = F("0.0007718") / 5996
check(round(float(per_kg) * 1e7, 3) == 1.287, "0,0007718/5996 = 1.287e-7")
per_atm = per_kg * 267
check(round(float(per_atm) * 1e5, 3) == 3.437 and round(pct(F("0.00003436"), per_atm), 2) == -0.02, "x 267 = 3.437e-5 (print 0,00003436: -0.02 per cent)")
print("heat of 0.77 m3 of air for 1 atmosphere: %.3f; per kg of iron for 1 atmosphere: %.4e" % (float(F("0.07911") * 267), float(per_atm)))
check(round(float(F("0.07911") * 267), 3) == 21.122, "0.07911 x 267 = 21.122")
check(round(1 / 267, 6) == 0.003745 and round(float(F("0.00375") * 267), 5) == 1.00125, "1/267 = 0.003745; 267 x 0,00375 = 1.00125")

# ------------------------------------------------------------------------------------------
section("H. The bridge to chapter 17: (IV.), (V.), and the values of C that Clausius prints")
# (IV.) from (13.195): dQ/dv at constant t is R C / v ; (V.) from (13.199)
rho, delta, k_, r_, dpdt, s_, sg = sp.symbols("rho delta k r dpdt s sigma", positive=True)
k_expr = (1 - delta / rho) * dpdt * Cc
r_expr = sp.simplify(k_expr / delta)
check(sp.simplify(r_expr - Cc * (1 / delta - 1 / rho) * dpdt) == 0, "r = k/delta = C (1/delta - 1/rho) dp/dt = C (s - sigma) dp/dt with s = 1/delta, sigma = 1/rho")
# (IV.): at constant t, p v = R(267 + t) gives dp = -p dv/v, and dQ = (dQ/dv)_t dv with (dQ/dv)_t = R C/v  (13.195)
dQdv_t = sp.simplify((sp.diff(Q, p) * (-p / v)))
check(sp.simplify(dQdv_t - R * C / v) == 0, "(IV.): dQ/dv at constant t is R C / v")
# Clausius Table I (as printed in chapter 17): C at 35.5, 78.8, 100, 156.8 against the inverse of the p. 183 values
cl = [F("0.733"), F("0.828"), F("0.897"), F("0.930")]
p183 = [F("1.365"), F("1.208"), F("1.115"), F("1.076")]
p185r = [F("1.365"), F("1.208"), F("1.106"), F("1.078")]
for c_, a_, b_ in zip(cl, p183, p185r):
    print("Clausius C %.3f: 1/%.3f = %.4f ; 1/%.3f = %.4f" % (float(c_), float(a_), float(1 / a_), float(b_), float(1 / b_)))
check([round(float(1 / a_), 3) for a_ in p183] == [0.733, 0.828, 0.897, 0.929], "1/p. 183: 0.733, 0.828, 0.897, 0.929")
check(round(float(1 / F("1.075")), 3) == 0.930, "1/1,075 = 0.930")
check([round(float(1 / b_), 3) for b_ in p185r] == [0.733, 0.828, 0.904, 0.928], "1/p. 185 right: 0.733, 0.828, 0.904, 0.928")
check([round(float(c_ / cl[0]), 2) for c_ in cl] == [1.0, 1.13, 1.22, 1.27], "Clausius ratios 1; 1,13; 1,22; 1,27")
check(round(float((1 / F("1.115")) / (1 / F("1.365"))), 3) == 1.224 and round(float((1 / F("1.106")) / (1 / F("1.365"))), 3) == 1.234, "1.224 with 1,115; 1.234 with 1,106")
# chapter 17: (273 + t)/C with Clausius's C
c17 = [round(float((273 + tt) / c_), 1) for tt, c_ in zip(ts[1:], cl)]
print("chapter 17, (273 + t)/C with Clausius's C: %s" % c17)
check(c17 == [420.9, 424.9, 415.8, 462.2], "chapter 17: 420.9, 424.9, 415.8, 462.2")
c17b = [round(float((273 + tt) * a_), 1) for tt, a_ in zip(ts[1:], p183)]
print("(273 + t) x printed 1/C of p. 183: %s" % c17b)
check(c17b == [421.1, 425.0, 415.9, 462.5], "273 + t with the printed 1/C: 421.1, 425.0, 415.9, 462.5")
check(round(float(F("462.2") / F("415.8") - 1) * 100, 1) == 11.2, "chapter 17 spread of the four: 11.2 per cent")
print("the same for 267 + t: %s" % [round(float(q), 1) for q in pr4_267])
# ------------------------------------------------------------------------------------------
section("I. Added checks: Carnot's number, the ratio of the specific heats, the atmosphere, the steam of chapter 12")
carnot_air = F(372, 267)
check(round(float(carnot_air), 4) == 1.3933, "Carnot 372/267 = 1.3933")
check(round(pct(invC(F(10230)), carnot_air), 2) == 0.26 and round(pct(F("1.41"), F("1.395")), 2) == 1.08, "1.3968 is 0.26 per cent above 1.3933; 1,41 is 1.08 per cent above 1,395")
# c_p/c_v = 1 + D, from p. 186 (c_p = h + c_v, c_v = h/D)
solr = sp.simplify((hh + hh / Dsym) / (hh / Dsym))
check(sp.simplify(solr - (1 + Dsym)) == 0, "c_p/c_v = 1 + D, with D = 0,421: k = 1,421")
check(F("1.421") == 1 + F("0.421"), "1 + 0,421 = 1,421 (chapter 12, (12.302))")
print("10230 / 0.76 = %.1f kg per m3 (the density of mercury that the two printed numbers imply; no density is printed)" % float(F(10230) / F("0.76")))
check(round(float(F(10230) / F("0.76")), 1) == 13460.5, "10230/0,76 = 13460.5")

section("J. The left column of p. 185 at 156.8 degrees: a recomputation under the assumptions of p. 184 (a reading by this book)")
import math
# rows 5 and 8 of the table of p. 108 of the memoir of 1830, as ch12/chapter12.md (12.371) prints them: atmospheres and observed degrees
a5, t5, a8, t8 = 4.5735, 149.7, 6.4977, 163.4
check(abs(3.4759 / 0.76 - a5) < 1e-3 and abs(4.9383 / 0.76 - a8) < 1e-3, "rows 5 and 8: a = f/0.76 (12.371) within 0.001 of the print")
sl = math.log(a8 / a5) / (t8 - t5)                     # log-linear interpolation between rows 5 and 8: this book's choice
p_a = a5 * math.exp(sl * (156.8 - t5))
dpdt_a = sl * p_a
chord = (a8 - a5) / (t8 - t5)
print("rows 5 and 8: log-linear p(156.8) = %.4f atm, dp/dt = %.5f atm/degree; chord slope %.5f atm/degree" % (p_a, dpdt_a, chord))
check(round(p_a, 3) == 5.486 and round(dpdt_a, 4) == 0.1406 and round(chord, 3) == 0.140, "interpolation 5.486 atm, 0.1406 and chord about 0.140 atm per degree")
w100 = float(F("0.451") / V_AIR)                       # kg of steam per m3 at 100 degrees and 1 atmosphere, 'density of air = 1' read as air at 0 degrees
check(round(w100, 4) == 0.5857, "0,451/0,770 = 0.5857 kg per m3")
res = {}
for P in (10230, 10333):
    for tot in (643.0, 649.4):                          # L + t constant, with the latent heat 543.0 at 100 (p. 183) or 549.4 (implied by the left column at 100)
        Lh = tot - 156.8
        w = w100 * p_a * (267 + 100) / (267 + 156.8)    # gas laws applied to the steam (p. 184, second assumption)
        invc = dpdt_a * P / (Lh * w)
        res[(P, tot)] = invc
        print("  p = %d, L + t = %.1f: latent heat %.1f, steam %.3f kg/m3, 1/C = %.4f (print 1,072: %+.1f per cent)" % (P, tot, Lh, w, invc, pct(invc, 1.072)))
check(all(abs(pct(v, 1.072)) < 2.5 for v in res.values()), "all four variants lie within 2.5 per cent of the 1,072 of p. 185")
check(abs(pct(res[(10333, 643.0)], 1.072)) < 0.5, "the variant p = 10333, L + t = 643.0 is within 0.5 per cent of 1,072")
section("L. Added: the remark of p. 183 (dp/dt nearly equal, k nearly constant) and the pressure 10320")
rate = {n: 1 / x[0] for n, x in rows.items()}            # dp/dt in atmospheres per degree at the boiling point
kk = {n: x[2] * x[1] / V_AIR for n, x in rows.items()}   # k = latent heat x kg of vapour per m3, heat per m3 of vapour
print("dp/dt (atm/degree): %s; largest/smallest = %.3f" % ({n: round(float(v_), 5) for n, v_ in rate.items()}, float(max(rate.values()) / min(rate.values()))))
print("k (heat per m3 of vapour): %s; largest/smallest = %.3f" % ({n: round(float(v_), 1) for n, v_ in kk.items()}, float(max(kk.values()) / min(kk.values()))))
check(round(float(max(rate.values()) / min(rate.values())), 3) == 1.191, "dp/dt: largest/smallest = 1.191")
check(round(float(max(kk.values()) / min(kk.values())), 3) == 1.262 and round(float(min(kk.values())), 1) == 268.9 and round(float(max(kk.values())), 1) == 339.3, "k: 268.9 to 339.3, ratio 1.262")
closing = {n: F(10333) * x[4] / row_invC(F(10333), x) for n, x in rows.items()}
closing["1,41"] = p_star
cl_lo, cl_hi = min(closing.values()), max(closing.values())
print("closing pressures: %s; range %.1f to %.1f, spread %.3f per cent" % ({n: round(float(v_), 1) for n, v_ in closing.items()}, float(cl_lo), float(cl_hi), pct(cl_hi, cl_lo)))
check(round(float(cl_lo), 1) == 10319.4 and round(float(cl_hi), 1) == 10326.4 and round(pct(cl_hi, cl_lo), 2) == 0.07, "the five closing pressures lie from 10319.4 to 10326.4, 0.07 per cent apart")
check(round(pct(F(10230), cl_lo), 2) == -0.87 and round(pct(F(10230), cl_hi), 2) == -0.93, "10230 is 0.87 to 0.93 per cent below them")
check(inter_lo < F(10320) < inter_hi and Plw < F(10320) < Phw and all(lo_ < 10320 < hi_ for lo_, hi_ in Pint), "10320 (the digits of 10230 transposed) lies in all five intervals")
check(round(float(invC(F(10320))), 4) == 1.4091, "1/C at 10320: 1.4091")
print("rows at p = 10320: " + ", ".join("%s %.4f" % (n, float(row_invC(F(10320), x))) for n, x in rows.items()))

check(round(pct(F("1.365"), F("1.076")), 1) == 26.9, "1,365 against 1,076: 26.9 per cent")
check([round(float(1 / x[0] * 10230 / 1) , 1) for x in rows.values()] == [363.8, 406.1, 351.5, 341.0], "dp/dt at the boiling points, kg/m2 per degree, at 10230")
cp_s, Cs_, Bs_, ps1, ps2 = sp.symbols("c_p Cprime Bprime p1 p2", positive=True)
cpf = lambda pr: R * (Bs_ - Cs_ * sp.log(pr))
check(sp.simplify(cpf(ps1) - cpf(ps2) + R * Cs_ * sp.log(ps1 / ps2)) == 0, "c_p(p) - c_p(p') = -R C' log(p/p')")
fac0, fac1 = float(T0 / 267), float((T0 + F("156.8")) / (267 + F("156.8")))
check(round(fac0, 4) == 1.0230 and round(fac1, 4) == 1.0145, "(273.15 + t)/(267 + t): 1.0230 at 0, 1.0145 at 156.8")
spread_a, spread_b, spread_c = 21.1, 21.4, 16.2
tops = [456.0 / 414.5, 456.9 / 414.0, 454.3 / 413.6]
check([round((x - 1) * 100, 1) for x in tops] == [10.0, 10.4, 9.8], "the 156.8 product is 10.0, 10.4, 9.8 per cent above the three means")
check(round((414.5 / 413.6 - 1) * 100, 1) == 0.2, "the three means agree within 0.2 per cent")
check([round(pct(m_, J_IT), 1) for m_ in (414.5, 414.0, 413.6)] == [-2.9, -3.0, -3.1], "means are 2.9 to 3.1 per cent below 426.93")
r2a = (F(10230) * F("0.770") / 267) / F("1.41") / 267
r2b = (F(10333) * F("0.770") / 267) / F("1.41") / 267
check(round(pct(r2a, F("0.07911")), 2) == -0.94 and round(pct(r2b, F("0.07911")), 2) == 0.06, "route 2 with 1/1,41: -0.94 and +0.06 per cent from 0,07911")
check(round(float(h), 6) == 0.079104 and round(float(F("0.07911") - h), 6) == 0.000006, "0,07911 is 0.000006 above 0.079104")
facs = [float((273 + tt) / (267 + tt)) for tt in ts[1:]]
check([round(f_, 4) for f_ in facs] == [1.0198, 1.0174, 1.0163, 1.0142], "(273 + t)/(267 + t): 1.0198, 1.0174, 1.0163, 1.0142")
print("ratios from p. 183: %s" % [round(float(F("1.365") / x), 3) for x in (F("1.365"), F("1.208"), F("1.115"), F("1.076"))])
check([round(float(F("1.365") / x), 3) for x in (F("1.365"), F("1.208"), F("1.115"), F("1.076"))] == [1.0, 1.130, 1.224, 1.269], "ratios from p. 183: 1.000; 1.130; 1.224; 1.269")
check(round(1 / 1.0753, 3) == 0.93 and round(float(1 / F("1.075")), 4) == 0.9302, "1/1,075 = 0.9302")
g_c = pct(C100, C0)
f_inv = -pct(F("1.115"), F("1.41"))
below = pct(inc / 100, LB)
r_lb = float(LB / ((C100b - C0) / 100))
print("C grows by %.3f per cent from 0 to 100; 1/C falls by %.3f per cent; 0,001876 is %.3f per cent from 0,002565; 0,002565/0.001949 = %.3f" % (g_c, f_inv, below, r_lb))
check(round(g_c, 2) == 26.46 and round(f_inv, 2) == 20.92, "C grows 26.46 per cent; 1/C falls 20.92 per cent")
check(round(below, 1) == -26.8 and round(r_lb, 3) == 1.316, "0,001876 is 26.8 per cent below 0,002565; with 1,106 the ratio is 1.316")

section("K. Added: the atmosphere in kgf/m2 (modern, NIST SP 811) and the position of 410")
atm_kgf = F(101325) / mv["G"]
print("standard atmosphere 101325 Pa / 9.80665 = %.2f kgf/m2" % float(atm_kgf))
check(round(float(atm_kgf), 2) == 10332.27, "101325/9.80665 = 10332.27")
check(Plw < atm_kgf < Phw and inter_lo < atm_kgf < inter_hi, "the modern atmosphere lies in the interval of 1,41 and in the common interval of the four rows")
means = [414.5, 414.0, 413.6]
print("410 against the means of the three series: %s per cent" % [round(pct(410, m_), 2) for m_ in means])
check([round(pct(410, m_), 1) for m_ in means] == [-1.1, -1.0, -0.9], "410 is 0.9 to 1.1 per cent below the three means")
print("\nPASS (%d checks)" % N)
print("PASS")
