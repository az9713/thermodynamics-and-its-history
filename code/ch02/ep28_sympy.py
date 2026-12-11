# code/ch02/ep28_sympy.py -- SymPy check of the derivation (2.173) of ch02/ep28.md:
# the work of the atmosphere on a piston of diameter d over a stroke l is Lambda l
# with Lambda = (pi/4) d^2 p0; a fraction f of it raises the work W of one stroke,
# so f = W/(Lambda l); 0 < f <= 1 and l <= L (the cylinder height) give
# W/Lambda <= l <= L and W/(Lambda L) <= f <= 1.
# Run from ROOT:  python -X utf8 code/ch02/ep28_sympy.py      (prints PASS)
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert bool(cond), "FAILED: " + label
    N += 1


d, p0, l, L, W, f = sp.symbols("d p_0 l L W f", positive=True)
Lam = sp.pi / 4 * d ** 2 * p0
fsol = sp.solve(sp.Eq(f * Lam * l, W), f)[0]
check(sp.simplify(fsol - W / (Lam * l)) == 0, "f = W/(Lambda l)")
# f <= 1  <=>  l >= W/Lambda ; f is decreasing in l, so its least value on l <= L is at l = L
check(sp.simplify(sp.diff(fsol, l) + W / (Lam * l ** 2)) == 0, "df/dl = -W/(Lambda l^2) < 0")
lmin = sp.solve(sp.Eq(fsol, 1), l)[0]
check(sp.simplify(lmin - W / Lam) == 0, "f = 1 at l = W/Lambda")
fmin = fsol.subs(l, L)
num = {d: 21, p0: sp.Rational(14735, 1000), W: sp.Rational(10) * (10 + sp.Rational(3, 16)) * 153, L: 7 + sp.Rational(10, 12)}
check(abs(float(lmin.subs(num)) - 3.054) < 0.0005, "l_min = 3.054 ft")
check(abs(float(fmin.subs(num)) - 0.390) < 0.0005, "f_min = 0.390")
print("l_min =", float(lmin.subs(num)), "ft; f_min =", float(fmin.subs(num)))
print("PASS (" + str(N) + " checks)")
