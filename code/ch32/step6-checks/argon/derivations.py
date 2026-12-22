# Exact checks of the derivations in ch32-argon.md, section 5. No network. Ends with PASS.
import sympy as sp

g, p0, r0, k, w, a, x, f, R, T, M = sp.symbols("gamma p0 rho0 k omega a x f R T M", positive=True)

# (1) linear sound: continuity, momentum, adiabat p = p0 (rho/rho0)^gamma
t = sp.symbols("t")
u = a * sp.cos(k * x - w * t)                 # gas velocity
r1 = r0 * k / w * u                           # density change from continuity
p1 = sp.diff(p0 * (1 + x / r0) ** g, x).subs(x, 0) * r1   # linearized adiabat
assert sp.simplify(sp.diff(r1, t) + r0 * sp.diff(u, x)) == 0
mom = sp.simplify((r0 * sp.diff(u, t) + sp.diff(p1, x)).subs(w, k * sp.sqrt(g * p0 / r0)))
assert mom == 0

# (2) dust tube: v = 2 n h, v^2 = gamma R T / M
ga, ha, hx, Ma, Mx, Ta, Tx, n = sp.symbols("ga ha hx Ma Mx Ta Tx n", positive=True)
gx = sp.solve(sp.Eq((2 * n * hx) ** 2 / (2 * n * ha) ** 2, (g * R * Tx / Mx) / (ga * R * Ta / Ma)), g)[0]
assert sp.simplify(gx - ga * (hx / ha) ** 2 * (Mx / Ma) * (Ta / Tx)) == 0

# (3) gamma = 1 + 2/f, and Clausius K/H = 3 (gamma - 1)/2
Cv = f * R / 2
gam = sp.simplify((Cv + R) / Cv)
assert sp.simplify(gam - (1 + 2 / f)) == 0
assert [gam.subs(f, v) for v in (3, 5, 6, 7)] == [sp.Rational(5, 3), sp.Rational(7, 5), sp.Rational(4, 3), sp.Rational(9, 7)]
KH = sp.Rational(3, 2) * R / Cv
assert sp.simplify(KH - 3 * (gam - 1) / 2) == 0

# (4) mole fraction x of rigid two-atom molecules (f = 5) in a one-atom gas
gmix = ((1 - x) * sp.Rational(5, 2) + x * sp.Rational(7, 2)) / ((1 - x) * sp.Rational(3, 2) + x * sp.Rational(5, 2))
assert sp.simplify(gmix - (5 + 2 * x) / (3 + 2 * x)) == 0
assert round(float(gmix.subs(x, sp.Rational(5, 100))), 3) == 1.645
inv = sp.solve(sp.Eq(gmix, g), x)[0]
assert sp.simplify(inv - (5 - 3 * g) / (2 * g - 2)) == 0
for v in (1.61, 1.629, 1.641, 1.644, 1.659):
    print("gamma %.3f -> x = %.3f" % (v, float(inv.subs(g, v))))
# Bevan's average of the two ratios is not the mixture ratio
assert round(0.95 * 5 / 3 + 0.05 * 1.4, 3) == 1.653
assert round(39.8 * 100 / 105, 1) == 37.9
# A2 fraction of molecules that lifts density 19.0 to 19.9 (p. 240: 474 in 10,000)
assert round((19.9 / 19.0 - 1) * 10000) == 474

# (5) two-gas density law, p. 220
al, d, D, Dp = sp.symbols("alpha d D Dp")
assert sp.simplify(sp.solve(sp.Eq(al * d + (1 - al) * D, Dp), d)[0] - (D + (Dp - D) / al)) == 0
# two-element trial, pp. 236-237
assert round((40 - 37) / (82 - 37) * 100, 1) == 6.7 and round((40 - 38) / (82 - 38) * 100, 1) == 4.5
# scales: density 19.9 (O = 16) is 19.75 times hydrogen if H = 1.008
assert round(19.9 / 1.008, 2) == 19.74
print("PASS")
