"""R21 checks (Gastheorie II): ratio of specific heats, third virial coefficient of hard spheres.

No network. Run: python -X utf8 check_r21.py
"""
import sympy as sp

ok = True


def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


# Classical equipartition: the mean of each quadratic energy term is kT/2.
x, a, kT = sp.symbols("x a kT", positive=True)
w = sp.exp(-a * x**2 / (2 * kT))
mean = sp.integrate(a * x**2 / 2 * w, (x, -sp.oo, sp.oo)) / sp.integrate(w, (x, -sp.oo, sp.oo))
check("mean of one quadratic term is kT/2", sp.simplify(mean - kT / 2) == 0)

# kappa = c_p/c_v with c_v = (mu + lam)/2 R and c_p = c_v + R.
mu, lam = sp.symbols("mu lam", positive=True)
cv = (mu + lam) / 2
kappa = sp.simplify((cv + 1) / cv)
check("kappa = 1 + 2/(mu+lambda) (p.132)", sp.simplify(kappa - (1 + 2 / (mu + lam))) == 0)

# Boltzmann's form: beta = mu/3 - 1 + eps, kappa = 1 + 2/(3(1+beta)) (eq. 138).
eps = sp.symbols("eps", nonnegative=True)
beta = mu / 3 - 1 + eps
check("eq. 138 follows from beta (p.128)",
      sp.simplify(1 + sp.Rational(2, 3) / (1 + beta) - (1 + 2 / (mu + 3 * eps))) == 0)


def k(m, l=0):
    return 1 + sp.Rational(2, m + l)


check("point molecule mu=3: 1 2/3", k(3) == sp.Rational(5, 3))
check("mu=5: 1.4", k(5) == sp.Rational(7, 5))
check("mu=6: 1 1/3", k(6) == sp.Rational(4, 3))
# p.132 example: two points joined by a linear force: 5 position + 1 distance = 6, lambda = 1.
check("two atoms with a spring: 1 2/7 = 1.2857", k(6, 1) == sp.Rational(9, 7) and round(float(k(6, 1)), 4) == 1.2857)

# Third virial coefficient of hard spheres (diameter s): B3 / B2**2 = 5/8 (eq. 156).
r, s = sp.symbols("r s", positive=True)
overlap = sp.pi / 12 * (4 * s + r) * (2 * s - r) ** 2  # two spheres of radius s, centres r apart
B3 = sp.Rational(1, 3) * sp.integrate(4 * sp.pi * r**2 * overlap, (r, 0, s))
B2 = 2 * sp.pi * s**3 / 3
check("B3/B2^2 = 5/8", sp.simplify(B3 / B2**2 - sp.Rational(5, 8)) == 0)

# van der Waals pressure rT/(v-b) expands with coefficient 1 at b^2/v^2, not 5/8.
b, v = sp.symbols("b v", positive=True)
ser = sp.series(1 / (1 - x), x, 0, 3).removeO()
check("v/(v-b) second-order coefficient is 1", ser.coeff(x, 2) == 1)

# Boltzmann's limit volume b/3 against close packing sigma^3/sqrt(2) per sphere (p.153, §6).
ratio = float(B2 / (s**3 / sp.sqrt(2)))
print(f"b / close-packed volume = {ratio:.3f} (b/3 is {100 * (1 - ratio / 3):.1f}% below close packing)")
check("b/3 is within 2% of close packing", abs(ratio / 3 - 1) < 0.02)

# Mean free path, eq. 171: contact density 1 + 5b/(8v) gives 1 - 5b/(8v) to first order.
g = 1 + sp.Rational(5, 8) * x
check("first-order inverse of contact factor", sp.series(1 / g, x, 0, 2).removeO() == 1 - sp.Rational(5, 8) * x)

print("RESULT:", "PASS" if ok else "FAIL")
