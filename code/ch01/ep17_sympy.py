# code/ch01/ep17_sympy.py -- SymPy checks of the derivations of ch01/ep17.md (episode 1.7).
# Run:  python -X utf8 code/ch01/ep17_sympy.py      (prints PASS at the end)
import sympy as sp

N = 0


def check(c, label):
    global N
    assert bool(c), "FAILED: " + label
    N += 1


p0, h, V, V0, L, d, x, y, u, a, Lam, b, z, q, kap = sp.symbols(
    "p0 h V V0 L d x y u a Lam b z q kappa", real=True)

# (1.112), (1.115): (H) with (M-), p0 = 28:  V/V0 = 28/(28 - h)
Vsol = sp.solve(sp.Eq(28 * V0, (28 - h) * V), V)[0]
check(sp.simplify(Vsol / V0 - 28 / (28 - h)) == 0, "rule from (H) and (M-)")
check(Vsol.subs(h, 14) == 2 * V0, "h = 14 doubles the air")

# (1.113): test 1, V = 39 - h:  (39 - h)(28 - h) = 28 x 25/2
sol = sp.solve(sp.Eq((39 - h) * (28 - h), 28 * sp.Rational(25, 2)), h)
check(sorted(sol) == [14, 53], "test 1 roots 14, 53")
# sensitivity dh/dp0 in the geometry of test 1: F = (39 - h)(p0 - h) - (25/2) p0
Fh = (39 - h) * (p0 - h) - sp.Rational(25, 2) * p0
dhdp = -sp.diff(Fh, p0) / sp.diff(Fh, h)
check(sp.simplify(dhdp.subs({h: 14, p0: 28}) - sp.Rational(25, 78)) == 0, "dh/dp0 = 25/78")

# (1.116): bent tube (M+) p = 28 + h, V0 = 12:  V = 336/(28 + h),  h = 28 (12 - V)/V
check(sp.simplify(sp.solve(sp.Eq((28 + h) * V, 28 * 12), V)[0] - 336 / (28 + h)) == 0, "bent tube V")
check(sp.simplify(sp.solve(sp.Eq((28 + h) * V, 28 * 12), h)[0] - 28 * (12 - V) / V) == 0, "bent tube h")

# (1.120): Problem I
V0I = (L - d - h) * (28 - h) / 28
check(sp.simplify(V0I * 28 - (28 - h) * (L - d - h)) == 0, "Problem I")

# (1.121): conversion de raison  a1:b1 = c1:d1  ->  a1:(a1-b1) = c1:(c1-d1)
a1, b1, c1, d1 = sp.symbols("a1 b1 c1 d1", positive=True)
lhs = a1 / (a1 - b1) - c1 / (c1 - d1)
check(sp.simplify(lhs.subs(c1, a1 * d1 / b1)) == 0, "conversion of ratio")

# (1.125): Problem II
e1 = sp.expand((9 + x) * (15 - x) - 28 * x)
check(sp.expand(e1 - (135 + 6 * x - x**2 - 28 * x)) == 0, "product of extremes")
check(sp.expand(-e1 - (x**2 + 22 * x - 135)) == 0, "x^2 + 22x - 135")
check(sp.expand((x + 11) ** 2 - 256 - (x**2 + 22 * x - 135)) == 0, "completing the square")
check(sorted(sp.solve(x**2 + 22 * x - 135, x)) == [-27, 5], "roots -27, 5")
# the rule form agrees: (9 + x)/9 = 28/(28 - (15 - x))
check(sp.expand((9 + x) * (13 + x) - 9 * 28 - (x**2 + 22 * x - 135)) == 0, "rule form")

# (1.126): general Problem II, y = final air:  y^2 + (28 - Lam) y - 28 a = 0
f = y**2 + (28 - Lam) * y - 28 * a
check(sp.expand(f - (y * (28 - (Lam - y)) - 28 * a)) == 0, "general equation from the rule")
check(sp.expand(f.subs(y, a) - a * (a - Lam)) == 0, "f(a) = a (a - Lam) <= 0")
check(sp.expand(f.subs(y, Lam) - 28 * (Lam - a)) == 0, "f(Lam) = 28 (Lam - a) >= 0")
check(sp.expand(f.subs({Lam: 24, a: 9}) - (y**2 + 4 * y - 252)) == 0, "Lam=24, a=9")
check(sp.solve(y**2 + 4 * y - 252, y) == [-18, 14], "y = 14")

# (1.130): Problem III
hIII = 28 * L / (L - u) - 28
check(sp.simplify(hIII - 28 * u / (L - u)) == 0, "Problem III h")
check(sp.simplify(u + hIII - u * (L + 28 - u) / (L - u)) == 0, "Problem III d")
check(sp.nsimplify((u + hIII).subs({L: 10, u: 1})) == sp.Rational(37, 9), "4 1/9")

# (1.133), (1.134): diving bell; rim at 30 pieds, bell height b, inner surface at 30 - (b - V)
g = sp.expand(V * (30 + 30 - (b - V)) - 30 * b)
check(sp.expand(g - (V**2 + (60 - b) * V - 30 * b)) == 0, "bell quadratic")
check(sp.expand(g.subs(V, b / 2) + b**2 / 4) == 0, "g(b/2) = -b^2/4 < 0")
check(sp.expand(g.subs(V, b) - 30 * b) == 0, "g(b) = 30 b > 0")

# (1.136): bottle
A = sp.Rational(335, 3)
eq = sp.expand((1005 * y * (A + y) - 336 * A) * sp.Rational(3, 335))
check(sp.expand(eq - (9 * y**2 + 1005 * y - 336)) == 0, "9y^2 + 1005y - 336")
check(sorted(sp.solve(eq, y)) == [-112, sp.Rational(1, 3)], "roots -112 and 1/3")
# claim before (1.138): residual air q > 0 lowers the root: phi(y) = kappa y + q - 336 a/(a + y) is increasing
phi = kap * y + q - 336 * a / (a + y)
check(sp.simplify(sp.diff(phi, y) - (kap + 336 * a / (a + y) ** 2)) == 0, "phi' = kappa + 336a/(a+y)^2 > 0")
check(sp.simplify(phi.subs({kap: 1005, a: A, y: sp.Rational(1, 3)}) - q) == 0, "phi(1/3) = q")

print("%d checks" % N)
print("PASS")
