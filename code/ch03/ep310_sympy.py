# code/ch03/ep310_sympy.py -- SymPy checks of the derivations of episode 3.10 (Irvine's rule, the zero of heat).
# Run from ROOT:  python -X utf8 code/ch03/ep310_sympy.py      (prints PASS at the end)
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


L, r, Z, H_i, H_w = sp.symbols("L r Z H_i H_w", positive=True)
a, b, xx, l = sp.symbols("a b x l", positive=True)

# S1. Layer 2 (this book's model): constant capacities down to one zero. Water has capacity 1, ice r.
#     Z = distance of the zero below 32 in thermometer degrees.  Heat of water at 32: H_w = 1 x Z; of ice at 32: H_i = r Z.
#     Melting at 32 takes L (water degrees): L = H_w - H_i.   (3.230)
sol = sp.solve(sp.Eq(L, Z - r * Z), Z)[0]
check(sp.simplify(sol - L / (1 - r)) == 0, "S1: Z = L/(1 - r)")
Hi = sp.simplify(r * sol)
check(sp.simplify(Hi - L * r / (1 - r)) == 0, "S1b: H_i = r L/(1 - r)")
check(sol.subs({L: 140, r: sp.Rational(9, 10)}) == 1400 and Hi.subs({L: 140, r: sp.Rational(9, 10)}) == 1260, "S1c: Z = 1400, H_i = 1260")
check(sp.simplify(sol - Hi - L) == 0, "S1d: H_w - H_i = L")
check(sp.simplify(Hi / sol - r) == 0, "S1e: H_i/H_w = r (Irvine p. 121: absolute heats are as the capacities)")

# S2. Layer 1: Irvine p. 122, with a = capacity of the fluid, b = capacity of the solid, x = absolute heat of the solid,
#     l = latent heat: premise "absolute heats are as capacities" H_w/x = a/b;  l = H_w - x.   (3.237)
Hw_ = sp.solve(sp.Eq(sp.Symbol("Hw") / xx, a / b), sp.Symbol("Hw"))[0]
l_expr = sp.simplify(Hw_ - xx)
check(sp.simplify(l_expr - (xx * a - xx * b) / b) == 0, "S2: l = (x a - x b)/b (p. 122)")
c_ = sp.Symbol("c", positive=True)
check(sp.simplify(l_expr.subs(a, b + c_) - c_ * xx / b) == 0, "S2b: with a - b = c: l = c x/b")
check(sp.simplify(sp.solve(sp.Eq(l, c_ * xx / b), xx)[0] - b * l / c_) == 0, "S2c: x = b l/c")
check(sp.simplify((b * l / c_).subs({b: 9, c_: 1, l: 140})) == 1260 and sp.simplify((b * l / c_).subs({b: 1, c_: 1, l: 140})) == 140, "S2d: 9 x 140/1 = 1260; 1 x 140/1 = 140 (the numerator read on the image)")
# the four values of p. 122 (b : a = 9:10, 8:9, 7:8, 6:7; c = 1)
check([sp.Rational(bb * 140, 1) for bb in (9, 8, 7, 6)] == [1260, 1120, 980, 840], "S2e: 1260, 1120, 980, 840")
# p. 121: "whole heat = capacity of the solid x latent heat / difference of the capacities"; examples 1:2, 1:3, 10:11
ex = {(1, 2): 1, (1, 3): sp.Rational(1, 2), (10, 11): 10}
check(all(sp.Rational(bb) * 1 / (aa - bb) == v for (bb, aa), v in ex.items()), "S2f: x/l = 1, 1/2, 10 for 1:2, 1:3, 10:11")
# p. 121 second example: absolute heat of ice 1250 and capacities 9:10 -> water 1250 x 10/9; latent = difference
check(sp.Rational(1250) * sp.Rational(10, 9) == sp.Rational(12500, 9) and sp.Rational(12500, 9) - 1250 == sp.Rational(1250, 9), "S2g: 1250 x 10/9 = 1388.89; difference 138.89")
check(sp.Rational(12500, 9).evalf(6) > 1388.88 and abs(float(sp.Rational(12500, 9)) - 1388.88) < 0.01, "S2h: 1388.88 (printed) against 1388.889")
# 1250:1390 = 125:139; with l = 140: x = b l/c with b = 125, c = 14
check((sp.Rational(125) * 140 / 14) == 1250 and sp.Rational(1250, 1390) == sp.Rational(125, 139), "S2i: 125 : 139 and 125 x 140/14 = 1250")

# S3. The 155.555 chain (pp. 106-107): 140 water-degrees = 140 / r ice-degrees; with r = 9/10: 155.556; and 1400 x 9/10 = 1260.
check(sp.Rational(140) / sp.Rational(9, 10) == sp.Rational(1400, 9) and abs(float(sp.Rational(1400, 9)) - 155.5556) < 1e-4, "S3: 140/(9/10) = 1400/9 = 155.556")
check(sp.Rational(1400) - sp.Rational(1400, 9) == sp.Rational(11200, 9) and sp.Rational(1400, 9) * sp.Rational(9, 10) == 140, "S3b: 1400 - 1400/9 = 1244.4; 155.556 x 9/10 = 140")
check(1400 - 140 == 1260 and sp.Rational(1400) * sp.Rational(9, 10) == 1260, "S3c: 1400 - 140 = 1260 = 1400 x 9/10")

# S4. The zero from a given distance: r = 1 - L/Z  (the ratio that gives a given zero with L in the model)
r_of_Z = sp.solve(sp.Eq(Z, L / (1 - r)), r)[0]
check(sp.simplify(r_of_Z - (1 - L / Z)) == 0, "S4: r = 1 - L/Z")
# S5. Sensitivity of Z to r: dZ/dr = L/(1-r)^2
check(sp.simplify(sp.diff(L / (1 - r), r) - L / (1 - r) ** 2) == 0, "S5: dZ/dr = L/(1 - r)^2")
check(sp.simplify((L / (1 - r) ** 2).subs({L: 140, r: sp.Rational(9, 10)})) == 14000, "S5b: at r = 9/10: 14000 degrees per unit of r")
print("\nPASS (%d checks)" % N)
