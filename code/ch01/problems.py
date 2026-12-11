"""Check every number of the Solutions of chapter 1 (ch01/chapter01.md, section "Solutions").
Usage (from ROOT): python code/ch01/problems.py      (prints PASS)
Data are typed inline from the chapter (Boyle, Defence 1662, pp. 60, 64; Power 1664, p. 129;
Hooke 1665, pp. 227 to 228; Mariotte 1679, pp. 37 to 47).
"""
from fractions import Fraction as F
from math import log, sqrt, exp
import sympy as sp

N = 0
def check(c, label):
    global N
    assert c, "FAILED: " + label
    N += 1

def near(x, y, tol):
    return abs(float(x) - float(y)) < tol

# ---------------------------------------------------------------- problem 1
print("== Problem 1.1: Boyle's condensation table, row AA = 24, with (1.42), (1.45), (1.46) ==")
C = 29 + F(2, 16); V0 = F(12); V = F(6)          # AA = 24 quarter-inch spaces = 6 in
B = 29 + F(11, 16); D = 58 + F(13, 16)
check(B + C == D, "D = B + C at AA = 24")
ph = C * V0 / V
r = D - ph; eps = r / ph
dh = dV = dV0 = F(1, 8); dp0 = F(1, 32)
coef = abs(1 - V0 / V)
b = dh + coef * dp0 + ph * (dV / V + dV0 / V0)
check(ph == F(233, 4) and r == F(9, 16) and eps == F(9, 932), "phat, r, eps")
check(coef == 1 and b == F(253, 128), "bound 253/128")
check(near(b, 1.9766, 5e-5) and near(r / b, 0.2846, 5e-5), "b, ratio")
print("phat = %s = %.4f; r = %s = %.4f in; eps = %.3f %%; b = %s = %.4f in; |r|/b = %.4f"
      % (ph, float(ph), r, float(r), float(eps) * 100, b, float(b), float(r / b)))
# the division at which the bound would equal |r| (dh, dV, dV0 equal; dp0 kept)
d = sp.symbols("d", positive=True)
dstar = sp.solve(sp.Eq(d + coef * sp.Rational(1, 32) + sp.Rational(233, 4) * (d / 6 + d / 12), sp.Rational(9, 16)), d)[0]
check(sp.expand(d + coef * sp.Rational(1, 32) + sp.Rational(233, 4) * (d / 6 + d / 12)) == sp.Rational(1, 32) + sp.Rational(249, 16) * d, "bound = 1/32 + (249/16) d")
check(dstar == sp.Rational(17, 498) and near(dstar, 0.034137, 1e-6), "d* = 17/498")
print("bound = |r| when dh = dV = dV0 = %s = %.5f in (about 1/%.0f in)" % (dstar, float(dstar), 1 / float(dstar)))
check(near(1 / float(dstar), 29.29, 0.005) and near(float(dstar) / (1 / 8), 0.273, 5e-4), "about 1/29 in; 0.273 of 1/8 in")
# with the frame's first coefficient V0/V = 2 the bound would be larger by 1/32
check(abs(V0 / V) * dp0 - coef * dp0 == F(1, 32), "difference of the two coefficients at AA = 24")

# ---------------------------------------------------------------- problem 2
print("\n== Problem 1.2: Boyle's rarefaction row A = 32, the leak on V0, with (1.50), (1.46) ==")
Cr = 29 + F(3, 4); Dr = 1 + F(2, 8); A = F(32)
def r_of(x): return Dr - Cr * (1 + x) / A
def b_of(x):
    v0 = 1 + x
    return F(1, 16) + abs(1 - v0 / A) * F(1, 8) + Cr * v0 / A * (F(1, 16) / A + F(1, 16) / v0)
check(r_of(0) == F(41, 128) and near(b_of(0), 0.2435, 5e-5), "x = 0: r = 41/128, b = 0.2435")
x16 = F(1, 16)
check(near(r_of(x16), 0.2622, 5e-5) and near(b_of(x16), 0.2434, 5e-5) and r_of(x16) > b_of(x16), "x = 1/16 still outside")
# r - b is strictly decreasing in x on [0, 1]: derivative check by sympy
x = sp.symbols("x", nonnegative=True)
rs = sp.Rational(5, 4) - sp.Rational(119, 4) * (1 + x) / 32
bs = sp.Rational(1, 16) + (1 - (1 + x) / 32) * sp.Rational(1, 8) + sp.Rational(119, 4) * (1 + x) / 32 * (sp.Rational(1, 16) / 32 + sp.Rational(1, 16) / (1 + x))
g = sp.simplify(rs - bs)
dg = sp.diff(g, x)
check(dg == sp.Rational(-60791, 65536), "dg/dx = -60791/65536, a constant")
check(sp.expand(g) == sp.Rational(5033, 65536) - sp.Rational(60791, 65536) * x, "r - b = 5033/65536 - (60791/65536) x")
check(float(dg) < 0, "r - b decreasing")
xs = sp.solve(sp.Eq(g, 0), x)[0]
check(xs == sp.Rational(5033, 60791) and near(xs, 0.08279, 5e-6), "x* = 5033/60791")
print("x = 0: r = %.4f, b = %.4f; x = 1/16: r = %.4f, b = %.4f; r - b = 0 at x* = %s = %.5f in (about %.2f eighths)"
      % (float(r_of(0)), float(b_of(0)), float(r_of(x16)), float(b_of(x16)), xs, float(xs), float(xs) * 8))
check(near(float(xs) * 8, 0.662, 0.0005), "x* in eighths")
check(near(float(dg), -0.9276, 5e-5), "slope")
print("d(r - b)/dx = %.4f" % float(dg))

# ---------------------------------------------------------------- problem 3
print("\n== Problem 1.3: Power, Exp. 11, mountain air read at Barlow, with (1.14), (1.20) ==")
AE, AD, BD, ps, pr = F(9), F(1735, 100), F(1431, 100), F(274, 10), F(284, 10)
ps_fit = (pr - BD) * AD / AE
pr_fit = BD + ps * AE / AD
check(near(ps_fit, 27.1624, 5e-5) and near(ps_fit - ps, -0.2376, 5e-5), "p_s that fits")
check(near(pr_fit, 28.5233, 5e-5) and near(pr_fit - pr, 0.1233, 5e-5), "p_r that fits")
phat = ps * AE / AD
rr = (pr - BD) - phat
check(near(phat, 14.2133, 5e-5) and near(F(1, 2) / AE * 100, 5.56, 0.005), "phat 14.2133; half a division 5.56 % of AE")
bnd = F(5, 100) + AE / AD * F(5, 100) + F(5, 1000) + phat * (F(1, 2) / AE + F(1, 2) / AD)
check(near(rr, -0.1233, 5e-5) and near(bnd, 1.2802, 5e-5) and abs(rr) < bnd, "r and bound (1.20)")
print("p_s that fits = %.4f (printed 27.4; difference %+.4f); p_r that fits = %.4f (printed 28.4; %+.4f)"
      % (float(ps_fit), float(ps_fit - ps), float(pr_fit), float(pr_fit - pr)))
print("r = %.4f in; bound (1.20) = %.4f in" % (float(rr), float(bnd)))
check(near(pr_fit - pr, -rr, 1e-12), "p_r shift equals -r")
check(near(bnd / abs(rr), 10.39, 0.005), "bound 10.4 times |r|")
print("bound / |r| = %.2f" % float(bnd / abs(rr)))

# ---------------------------------------------------------------- problem 4
print("\n== Problem 1.4: Hooke's slices, (1.81), (1.85) ==")
Nn, H0 = 1000, 35000
ell = lambda n: F(H0, Nn - n)
check(ell(993) == 5000 and ell(994) > 5000 and ell(994) == F(17500, 3), "first slice above a mile is n = 994")
print("ell_993 = %s ft; ell_994 = %.1f ft" % (ell(993), float(ell(994))))
Z900 = H0 * sum(F(1, k) for k in range(100, 1000))
cont = H0 * log(10)
bd = F(H0 * 900, Nn * 100)
check(near(Z900, 80748.3, 0.05) and near(cont, 80590.5, 0.05), "Z_900 and H0 ln 10")
check(near(float(Z900) - cont, 157.8, 0.05), "difference 157.8 ft")
check(bd == 315 and 0 < float(Z900) - cont < float(bd), "difference inside the bound 315 ft")
print("Z_900 = %.1f ft; H0 ln 10 = %.1f ft; difference %.1f ft; bound %s ft" % (float(Z900), cont, float(Z900) - cont, bd))

# ---------------------------------------------------------------- problem 5
print("\n== Problem 1.5: the continuous atmosphere (1.84) and Power's readings (1.10) ==")
dz = H0 * log(28.4 / 27.4)
fall = 28.4 * (1 - exp(-1000 / H0))
check(near(dz, 1254.6, 0.05) and near(fall, 0.8000, 5e-4), "dz, fall")
print("dz = 35000 ln(28.4/27.4) = %.1f ft; fall for 1000 ft from 28.4 in: %.4f in" % (dz, fall))
dz1 = H0 * (log(28.45 / 27.35)); dz2 = H0 * log(28.35 / 27.45)
check(near(dz1, 1380.1, 0.05) and near(dz2, 1129.1, 0.05), "range with +-0.05 in")
print("with readings +-0.05 in: %.1f to %.1f ft; width %.1f ft" % (dz2, dz1, dz1 - dz2))
check(near(dz1 - dz2, 251.0, 0.05), "width 251 ft")

# ---------------------------------------------------------------- problem 6
print("\n== Problem 1.6: Mariotte's Problem II with 6 pouces of air and 18 of mercury, (1.125) ==")
xx = sp.symbols("x")
eq = sp.expand((6 + xx) * (10 + xx) - 28 * 6)
check(eq == xx**2 + 16 * xx - 108, "x^2 + 16x = 108")
roots = sp.solve(eq, xx)
check(set(roots) == {-8 + 2 * sp.sqrt(43), -8 - 2 * sp.sqrt(43)}, "roots -8 +- sqrt(172)")
xp = -8 + sqrt(172)
check(near(xp, 5.1149, 5e-5) and near(18 - xp, 12.8851, 5e-5), "x and mercury left")
check(near((6 + xp) * (28 - (18 - xp)), 168, 1e-9), "check by (H)")
xm = -8 - sqrt(172)
check(near(18 - xm, 39.1149, 5e-5) and 18 - xm > 24 and 18 - xm > 28, "other root rejected")
print("x = -8 + sqrt(172) = %.4f; mercury left %.4f; other root %.4f gives h = %.4f" % (xp, 18 - xp, xm, 18 - xm))
# Mariotte's own case recovered from the general equation (a + x)(28 - c + x) = 28 a, a = 9, c = 15
check(sp.expand((9 + xx) * (13 + xx) - 252) == xx**2 + 22 * xx - 135, "Mariotte's case")

# ---------------------------------------------------------------- problem 7
print("\n== Problem 1.7: Problem III (1.130), L = 20 ==")
L = F(20); w = F(2)
h7 = 28 * w / (L - w); d7 = w + h7
check(h7 == F(28, 9) and d7 == F(46, 9), "h = 28/9, d = 46/9")
print("w = 2: h = %s = %.4f, d = %s = %.4f pouces" % (h7, float(h7), d7, float(d7)))
Ls, ws = sp.symbols("L w", positive=True)
dexpr = ws * (Ls + 28 - ws) / (Ls - ws)
check(sp.simplify(sp.diff(dexpr, ws) - (Ls**2 - 2 * Ls * ws + ws**2 + 28 * Ls) / (Ls - ws)**2) == 0, "dd/dw")
wstar = 34 - sqrt(756)
check(near(wstar, 6.5045, 5e-5), "w* = 34 - sqrt(756)")
check(near(wstar * (20 + 28 - wstar) / (20 - wstar), 20, 1e-9), "d(w*) = L")
check(sp.simplify(sp.expand((Ls + 14)**2 - Ls**2) - (28 * Ls + 196)) == 0, "discriminant")
print("d = L at w* = 34 - sqrt(756) = %.4f pouces" % wstar)

# ---------------------------------------------------------------- problem 8
print("\n== Problem 1.8: the diving bell (1.133), (1.134), height 6 pieds ==")
eta = 6
Vb = -27 + sqrt(729 + 180)
check(near(Vb, 3.1496, 5e-5) and near(Vb / eta, 0.52494, 5e-6) and eta / 2 < Vb < eta, "V and V/V0")
check(near(Vb**2 + (60 - eta) * Vb - 30 * eta, 0, 1e-9), "g(V) = 0")
zeta = 30 - (eta - Vb)
check(near(zeta, 27.1496, 5e-5) and near(30 / (30 + zeta), Vb / eta, 1e-12), "inner surface and (1.133)")
print("V = %.4f pieds; V/V0 = %.5f; inner surface at %.4f pieds" % (Vb, Vb / eta, zeta))
check(near((Vb / eta - 0.5) * 100, 2.494, 5e-4) and near(eta - Vb, 2.85, 0.005), "2.494 %; 2.85 pieds above the rim")
etas = sp.symbols("eta", positive=True)
Vs = -(60 - etas) / 2 + sp.sqrt((60 - etas)**2 / 4 + 30 * etas)
check(sp.limit(Vs / etas, etas, 0, "+") == sp.Rational(1, 2), "limit 1/2 as eta -> 0")
print("V/V0 -> 1/2 as the height of the bell -> 0")

print("\n%d checks" % N)
print("PASS")
