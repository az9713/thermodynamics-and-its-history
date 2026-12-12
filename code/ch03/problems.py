"""Recompute every number of the Solutions of chapter 3 (ch03/chapter03.md, section "Solutions").
Usage (from ROOT): python -X utf8 code/ch03/problems.py      (prints PASS)
Data are the authors' printed values as the chapter quotes them: Black, Lectures p. 122 to 124 and p. 158 (ice and
steam); Boerhaave 1732 (mixtures); Krafft 1739 pp. 229 to 231; Wilcke 1776 (unit 72); Irvine in Black p. 106
(Z = 1400, r_c = 9/10); the modern zero 491.67 degrees below 32 (an [assumption] of the chapter).
"""
from fractions import Fraction as F
from math import log
import sympy as sp

N = 0


def check(c, label):
    global N
    assert c, "FAILED: " + label
    N += 1


def near(x, y, tol):
    return abs(float(x) - float(y)) <= tol


# ------------------------------------------------ Problem 3.1: three readings and the air (3.9)
print("== Problem 3.1: readings 212, 152, 112 at equal steps ==")
x0, x1, x2 = F(212), F(152), F(112)
ta = (x0 * x2 - x1 ** 2) / (x0 + x2 - 2 * x1)
r = (x2 - x1) / (x1 - x0)
eps0 = x0 - ta
check(ta == 32 and r == F(2, 3) and eps0 == 180, "air 32, ratio 2/3, excess 180")
kh = log(1 / float(r))
check(near(kh, 0.405465, 5e-7), "kappa h = ln 3/2")
steps_half = log(2) / kh
check(near(steps_half, 1.7095, 5e-5), "half-life in steps 1.7095")
x3 = ta + eps0 * r ** 3
check(x3 == F(256, 3) and near(x3, 85.333, 5e-4), "x3 = 256/3")
# limit case: equal differences give a zero denominator
check(200 + 100 - 2 * 150 == 0, "readings 200, 150, 100: denominator 0")
print(f"t_a {ta}, r {r}, kappa h {kh:.6f}, half-life {steps_half:.4f} steps, next reading {float(x3):.3f}")

# ------------------------------------------------ Problem 3.2: Boerhaave's mixture (3.33)
print("== Problem 3.2: mercury 212, water 32, equal bulks, capacity ratio nu ==")


def mix(nu, th=F(212), tw=F(32)):
    return (nu * th + tw) / (nu + 1)


check(mix(F(2, 3)) == 104, "nu = 2/3 gives 104")
check(mix(F(20)) == F(32) + F(180 * 20, 21) and near(mix(F(20)), 203.4286, 5e-5), "nu = 20 gives 203.4286")
nu_100 = (F(100) - 32) / (F(212) - 100)
check(nu_100 == F(17, 28) and near(nu_100, 0.60714, 5e-6) and mix(nu_100) == 100, "mixture at 100: nu = 17/28")
check(mix(F(1)) == 122, "nu = 1 gives 122")
print(f"nu 2/3 -> {float(mix(F(2, 3))):.1f}; nu 20 -> {float(mix(F(20))):.4f}; mixture 100 -> nu {float(nu_100):.5f}")

# ------------------------------------------------ Problem 3.3: Black's second ice experiment (3.133)
print("== Problem 3.3: ice 119, water 135, glass 8 of water, water at 190, mixture at 53, ice at 32 ==")


def Lf(tw, tm=F(53), ice=F(119), water=F(135), glass=F(8), t0=F(32)):
    total = ice + water + glass
    expected = (tw - t0) * (water + glass) / total
    return (expected - (tm - t0)) * total / ice


L0 = Lf(F(190))
check(L0 == F(17092, 119) and near(L0, 143.6303, 5e-5), "L_f = 17092/119 = 143.63")
expected = F(158) * 143 / 262
check(near(expected, 86.2366, 5e-5), "expected rise 86.24")
L_round = (86 - F(21)) * 262 / 119
check(L_round == F(17030, 119) and near(L_round, 143.1092, 5e-5), "with the printed 86: 143.11")
lo, hi = Lf(F(379, 2)), Lf(F(381, 2))
check(lo == F(34041, 238) and hi == F(34327, 238), "water at 189.5 and 190.5")
check(near(lo, 143.0294, 5e-5) and near(hi, 144.2311, 5e-5), "143.03 and 144.23")
lo2, hi2 = Lf(F(190), tm=F(105, 2)), Lf(F(190), tm=F(107, 2))
check(lo2 == F(22594 - 5371, 119) and hi2 == F(22594 - 5633, 119), "mixture at 52.5 and 53.5")
check(near(lo2, 144.7311, 5e-5) and near(hi2, 142.5294, 5e-5), "144.73 and 142.53")
print(f"L_f {float(L0):.4f}; printed 86 gives {float(L_round):.4f}; water 189.5..190.5: {float(lo):.4f}..{float(hi):.4f}; "
      f"mixture 53.5..52.5: {float(hi2):.4f}..{float(lo2):.4f}")

# ------------------------------------------------ Problem 3.4: Black's steam trials (3.170)
print("== Problem 3.4: L_s = (212 - 50) tau_2 / tau_1 ==")


def Ls(t1, t2, t0=50):
    return F(212 - t0) * t2 / t1


s1 = Ls(F(4), F(20))
s2 = Ls(F(7, 2), F(18))
s3a, s3b = Ls(F(25, 4), F(28)), Ls(F(25, 4), F(29))
check(s1 == 810 and near(s2, 833.1429, 5e-5) and near(s3a, 725.76, 5e-3) and near(s3b, 751.68, 5e-3), "810, 833.14, 725.76, 751.68")
b_lo, b_hi = Ls(F(9, 2), F(39, 2)), Ls(F(7, 2), F(41, 2))
check(near(b_lo, 702.0, 5e-2) and near(b_hi, 948.857, 5e-3), "trial 1 bounds 702.0 and 948.9")
vals = [float(s1), float(s2), float(s3a), float(s3b)]
rng = max(vals) - min(vals)
check(near(rng, 107.383, 5e-3), "range of the four values 107.4")
print(f"810, {float(s2):.2f}, {float(s3a):.2f}, {float(s3b):.2f}; trial 1 bounds {float(b_lo):.1f} to {float(b_hi):.1f}; range {rng:.2f}")

# ------------------------------------------------ Problem 3.5: Irvine's zero (3.230)
print("== Problem 3.5: Z = L_f / (1 - r_c) ==")
Z = lambda L, rc: F(L) / (1 - F(rc))
check(Z(140, F(9, 10)) == 1400 and F(9, 10) * Z(140, F(9, 10)) == 1260, "Z = 1400, H_i = 1260")
check(Z(140, F(125, 139)) == 1390 and F(125, 139) * Z(140, F(125, 139)) == 1250, "r_c = 125/139 gives Z = 1390, H_i = 1250")
modern = F(49167, 100)
rc_modern = 1 - F(140) / modern
check(near(rc_modern, 0.71526, 5e-6), "r_c = 0.71526 puts Z at 491.67")
z_lo, z_hi = Z(140, F(89, 100)), Z(140, F(91, 100))
check(near(z_lo, 1272.727, 5e-4) and near(z_hi, 1555.556, 5e-4), "r_c 0.89 and 0.91: 1272.7 and 1555.6")
check(near(Z(140, F(9, 10)) / modern, 2.847, 5e-4), "1400 is 2.847 times the modern zero")
print(f"Z 1400, H_i 1260; r_c 125/139 -> {Z(140, F(125, 139))}; r_c at modern zero {float(rc_modern):.5f}; "
      f"r_c 0.89..0.91 -> {float(z_lo):.1f}..{float(z_hi):.1f}")

# ------------------------------------------------ Problem 3.6: Wilcke's rule with the unit 72 (3.202)
print("== Problem 3.6: t_x = (M t_h - U n) / (M + n), U = 72 ==")
U = 72


def tx(M, th, n):
    return (F(M) * th - U * F(n)) / (F(M) + F(n))


a = tx(5, 100, 2)
check(a == F(356, 7) and near(a, 50.857, 5e-4), "5:2 at 100 gives 356/7")
check(F(U) * 2 / 5 == F(144, 5) and tx(5, F(144, 5), 2) == 0, "ice-cold at 28.8")
check(tx(1, 60, 1) == -6, "1:1 at 60 gives -6: the rule does not hold")
melted = F(60) / U
check(melted == F(5, 6), "5/6 of the snow melts")
check(tx(3, 67, 2) == F(57, 5) and tx(3, 86, 2) == F(114, 5), "rows of p. 102: 57/5 and 114/5")
print(f"5:2 at 100 -> {a} = {float(a):.3f}; ice-cold at {F(144, 5)}; 1:1 at 60 -> {tx(1, 60, 1)}; melted share {melted}")

# ------------------------------------------------ Problem 3.7: Krafft's weights 11 to 8 (3.80), (3.87)
print("== Problem 3.7: 4 measures at 42 and 1 of boiling water, weight rho on the hot part ==")


def kx(rho, mc=F(4), tc=F(42), mh=F(1), th=F(212)):
    return (mc * tc + rho * mh * th) / (mc + rho * mh)


k1 = kx(F(8, 11))
check(k1 == F(886, 13) and near(k1, 68.1538, 5e-5), "886/13 = 68.15")
check(kx(F(1)) == 76, "equal weights give 76")
rho68 = (F(68) - 42) * 4 / (F(212) - 68)
check(rho68 == F(13, 18) and near(1 / rho68, 1.3846, 5e-5), "printed 68: rho = 13/18, gamma/delta = 18/13")
r_lo, r_hi = (F(135, 2) - 42) * 4 / (F(212) - F(135, 2)), (F(137, 2) - 42) * 4 / (F(212) - F(137, 2))
check(near(1 / r_hi, 1.3538, 5e-5) and near(1 / r_lo, 1.4167, 5e-5), "gamma/delta from 1.3538 to 1.4167")
check(1 / r_hi < F(11, 8) < 1 / r_lo, "11/8 lies inside")
print(f"rho 8/11 -> {float(k1):.4f}; equal weights 76; printed 68 gives gamma/delta {float(1 / rho68):.4f}; "
      f"bounds {float(1 / r_hi):.4f} to {float(1 / r_lo):.4f}")

# ------------------------------------------------ derived numbers that the Solutions quote
check(near(hi - lo, 1.2017, 5e-5) and near(lo2 - hi2, 2.2017, 5e-5), "ranges 1.20 and 2.20 of Problem 3.3")
check(near(F(262, 143), 1.832, 5e-4), "factor 1.83")
check(near(b_hi - b_lo, 246.857, 5e-4) and near((b_hi - b_lo) / 810, 0.3048, 5e-5), "trial 1 range 246.9, 30.5 %")
check(near(rng / 810, 0.13257, 5e-5), "range of four results 13.3 % of 810")
check(near(z_hi - z_lo, 282.828, 5e-4) and near((z_hi - z_lo) / 1400, 0.2020, 5e-4), "change of Z 282.8, 20 %")
check(near(k1 - 68, 0.1538, 5e-5) and near(kx(F(1)) - 68, 8, 1e-9), "0.15 and 8 above 68")

# ------------------------------------------------ SymPy check of the closed forms used above
t_a, e0, rr, h = sp.symbols("t_a e0 r h", positive=True)
xs = [t_a + e0 * rr ** i for i in range(3)]
est = sp.simplify((xs[0] * xs[2] - xs[1] ** 2) / (xs[0] + xs[2] - 2 * xs[1]))
check(est == t_a, "three-reading estimate of the air is exact (SymPy)")
nu, th, tw = sp.symbols("nu th tw", positive=True)
tmix = (nu * th + tw) / (nu + 1)
check(sp.simplify(nu * (tmix - th) + (tmix - tw)) == 0, "mixture formula balances the heats (SymPy)")
Zs, Ls_, rc = sp.symbols("Z L r_c", positive=True)
check(sp.simplify(sp.solve(sp.Eq(Ls_, Zs - rc * Zs), Zs)[0] - Ls_ / (1 - rc)) == 0, "Z = L/(1 - r_c) (SymPy)")
print(f"{N} checks")
print("PASS")
