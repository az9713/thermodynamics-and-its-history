# code/ch04/ep48_sympy.py -- SymPy checks of the derivations of ch04/ep48.md. Run from ROOT:  python -X utf8 code/ch04/ep48_sympy.py
import sympy as sp

# S1: the flask. The same fraction f after 17 ounces and after 4 grains: R(f) = (17 + f) * 437.5 / (4 + f).
f = sp.symbols("f", nonnegative=True)
R = (17 + f) * sp.Rational(875, 2) / (4 + f)
dR = sp.simplify(sp.diff(R, f))
assert sp.simplify(dR + sp.Rational(875, 2) * 13 / (4 + f) ** 2) == 0      # dR/df = -437.5 * 13 / (4 + f)^2
assert sp.simplify(dR.subs(f, 0)) < 0 and all(dR.subs(f, v) < 0 for v in (sp.Rational(1, 8), sp.Rational(1, 2), 1))
# dR/df < 0 for all f >= 0, so on 0 <= f <= 1/2 the bounds are at the ends: R(0) = 1859.4 and R(1/2) = 1701.4
assert abs(float(R.subs(f, 0)) - 1859.375) < 1e-9 and abs(float(R.subs(f, sp.Rational(1, 2))) - 1701.3889) < 1e-3
# general pair: R = (17 + a) * 437.5 / (4 + b): decreasing in b, increasing in a
a, b = sp.symbols("a b", nonnegative=True)
Rab = (17 + a) * sp.Rational(875, 2) / (4 + b)
assert sp.diff(Rab, a).subs({b: 0}) > 0 and sp.diff(Rab, b).subs({a: 0, b: 0}) < 0
# (17.5, 4.25) and (17.5, 4.5)
assert abs(float(Rab.subs({a: sp.Rational(1, 2), b: sp.Rational(1, 4)})) - 1801.4706) < 1e-3
assert abs(float(Rab.subs({a: sp.Rational(1, 2), b: sp.Rational(1, 2)})) - 1701.3889) < 1e-3
# the flask not full: a fraction phi of the flask holds steam, so the mass of steam in 4+b grains is phi times the full mass: R = R_full * phi
full = Rab.subs({a: sp.Rational(1, 2), b: sp.Rational(1, 4)})
assert abs(float(full * sp.Rational(17, 175) * 10) - 1750.0) < 0.5      # 17/17.5 = 34/35 of the flask: 1801.47 x 34/35 = 1750

# S2: Beighton's factor 5. 16 strokes of V_c = 113 gallons of 282 in3, m pints a minute of the pint v_p = 38.2 in3.
n, Vc, g, m, vp = sp.symbols("n V_c g m v_p", positive=True)
beta = n * Vc * g / (m * vp)
assert sp.simplify(beta.subs({n: 16, Vc: 113, g: 282, m: 5, vp: sp.Rational(382, 10)}) - sp.Rational(509856, 191)) == 0
assert sp.simplify(beta.subs({m: 1}) / beta.subs({m: 5}) - 5) == 0     # one pint for five multiplies beta by 5
assert abs(float(beta.subs({n: 16, Vc: 113, g: 282, m: 5, vp: sp.Rational(382, 10)})) - 2669.4) < 0.05

# S3: Southern's ratio. x = w * c / cf is the volume in in3 of the cold water gained, per cubic foot of steam (c = 27.65 in3 a pound);
# R_S = 1728 / x = (1728 / c) * cf / w, linear in cf and decreasing in w.
w, cf, c = sp.symbols("w c_f c", positive=True)
x = w * c / cf
RS = 1728 / x
assert sp.simplify(RS - 1728 * cf / (c * w)) == 0
assert sp.diff(RS, cf) > 0 and sp.diff(RS, w) < 0
val = RS.subs({w: sp.Rational(2025, 100), cf: sp.Rational(39153, 100), c: sp.Rational(2765, 100)})
assert abs(float(val) - 1208.3) < 0.1

# S4: the number of strokes that discharges one cubic foot: n = 1728 / (V0 + V1 * e), V0 the discharge, V1 the dead space,
# e the excess of the boiler elasticity over the atmosphere, in parts of the atmosphere (p. 161).
V0, V1, e, d, r, L = sp.symbols("V0 V1 e d r L", positive=True)
V0exp = sp.pi / 4 * (d ** 2 - r ** 2) * L
assert abs(float(V0exp.subs({d: sp.Rational(316, 100), r: sp.Rational(86, 100), L: 18})) - 130.712) < 1e-2
nn = 1728 / (V0 + V1 * e)
assert sp.diff(nn, e) < 0
for ee, want in ((sp.Rational(1, 3), 13.1640), (sp.Rational(5, 3), 12.9406), (3, 12.7246)):
    assert abs(float(nn.subs({V0: sp.Rational(1307, 10), V1: sp.Rational(17, 10), e: ee})) - want) < 1e-3
# with the OCR value 150.7 of the report the divisor would be 11.34: it does not give the printed 13.164
assert abs(float(nn.subs({V0: sp.Rational(1507, 10), V1: sp.Rational(17, 10), e: 1})) - 11.339) < 1e-3 * 2

# S5: the two conventions. R_hot = v_g / v_f(T); R_cold = v_g * rho_w. Their ratio is R_cold / R_hot = rho_w * v_f(T): it depends only on v_f.
vg, vf, rho = sp.symbols("v_g v_f rho", positive=True)
assert sp.simplify((vg * rho) / (vg / vf) - rho * vf) == 0
assert abs(float((rho * vf).subs({rho: sp.Rational(125, 2), vf: sp.Rational(167148, 10 ** 7)})) - 1.04468) < 1e-4
print("PASS ep48_sympy.py")
