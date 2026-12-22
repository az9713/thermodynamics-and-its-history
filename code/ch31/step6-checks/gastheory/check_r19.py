"""Checks for R19: Gastheorie I, par. 3 to 8. No network. Ends with PASS."""
import itertools
import random
from math import factorial, log, pi, sqrt

import sympy as sp

# 1. Log inequality: phi(t) = (t-1) ln t >= 0, zero only at t = 1.
t = sp.symbols("t", positive=True)
phi = (t - 1) * sp.log(t)
assert phi.subs(t, 1) == 0
assert sp.diff(phi, t).subs(t, 1) == 0
assert sp.simplify(sp.diff(phi, t, 2) - (1 / t + 1 / t**2)) == 0  # > 0: convex


# 2. Symmetrization: eq. (25), (26), (28) -> eq. (33) on a discrete velocity model.
# Species m (f) and m1 (F), equal mass, velocities on a small square lattice.
V = [(x, y) for x in range(-1, 2) for y in range(-1, 2)]


def collisions(vs):
    """All (i, j, k, l) with momentum and energy conserved, (i, j) != (k, l)."""
    out = []
    for i, j, k, l in itertools.product(range(len(vs)), repeat=4):
        a, b, c, d = vs[i], vs[j], vs[k], vs[l]
        if (i, j) == (k, l):
            continue
        if a[0] + b[0] == c[0] + d[0] and a[1] + b[1] == c[1] + d[1]:
            if sum(q * q for q in a + b) == sum(q * q for q in c + d):
                out.append((i, j, k, l))
    return out


C = collisions(V)
assert C
random.seed(1)
for trial in range(20):
    f = [random.uniform(0.05, 3) for _ in V]
    F = [random.uniform(0.05, 3) for _ in V]
    df = [0.0] * len(V)
    dF = [0.0] * len(V)
    for i, j, k, l in C:
        df[i] += (f[k] * F[l] - f[i] * F[j]) + (f[k] * f[l] - f[i] * f[j])
        dF[j] += (f[k] * F[l] - f[i] * F[j])  # partner of species m1
        dF[i] += (F[k] * F[l] - F[i] * F[j])
    assert abs(sum(df)) < 1e-9 and abs(sum(dF)) < 1e-9  # cause 1 of p. 35
    lhs = sum(log(f[i]) * df[i] + log(F[i]) * dF[i] for i in range(len(V)))
    rhs = 0.0
    for i, j, k, l in C:
        cross = (log(f[k] * F[l]) - log(f[i] * F[j])) * (f[k] * F[l] - f[i] * F[j])
        mm = (log(f[k] * f[l]) - log(f[i] * f[j])) * (f[k] * f[l] - f[i] * f[j])
        MM = (log(F[k] * F[l]) - log(F[i] * F[j])) * (F[k] * F[l] - F[i] * F[j])
        rhs += -0.5 * cross - 0.25 * mm - 0.25 * MM
    assert abs(lhs - rhs) < 1e-8 and rhs <= 0, (lhs, rhs)

# 3. p. 43: two equal masses, both speed c; one leaves with gamma, the other sqrt(2c^2-gamma^2).
c, g = sp.symbols("c gamma", positive=True)
assert sp.simplify(g**2 + sp.sqrt(2 * c**2 - g**2) ** 2 - 2 * c**2) == 0

# 4. p. 39 urn; p. 41 Stirling expansion and constant C.
assert factorial(20) // factorial(10) ** 2 == 184756
n1, w = sp.symbols("n1 omega", positive=True)
stirling = (n1 * w + sp.Rational(1, 2)) * sp.log(n1 * w) - n1 * w + sp.log(2 * sp.pi) / 2
printed = ((n1 * w + sp.Rational(1, 2)) * sp.log(n1) + n1 * w * (sp.log(w) - 1)
           + (sp.log(w) + sp.log(2 * sp.pi)) / 2)
assert sp.simplify(sp.expand_log(stirling - printed, force=True)) == 0

# 5. par. 7: eqs. (39), (40), (44), (45), (46), (49).
x, lam, h, m = sp.symbols("c lambda h m", positive=True)
for k in range(4):
    even = sp.integrate(x ** (2 * k) * sp.exp(-lam * x**2), (x, 0, sp.oo))
    odd = sp.integrate(x ** (2 * k + 1) * sp.exp(-lam * x**2), (x, 0, sp.oo))
    dfac = sp.prod(range(1, 2 * k, 2))
    assert sp.simplify(even - dfac * sp.sqrt(sp.pi) / (2 ** (k + 1) * sp.sqrt(lam ** (2 * k + 1)))) == 0
    assert sp.simplify(odd - sp.factorial(k) / (2 * lam ** (k + 1))) == 0


def I(p):
    return sp.integrate(x**p * sp.exp(-h * m * x**2), (x, 0, sp.oo))


c2 = sp.simplify(I(4) / I(2))
c1 = sp.simplify(I(3) / I(2))
assert sp.simplify(c2 - sp.Rational(3, 2) / (h * m)) == 0
assert sp.simplify(c1 - 2 / sp.sqrt(sp.pi * h * m)) == 0
assert sp.simplify(c2 / c1**2 - 3 * sp.pi / 8) == 0
assert abs(3 * pi / 8 - 1.178) < 5e-4
assert sp.simplify(I(4) / I(0) - 3 / (4 * h**2 * m**2)) == 0

# 6. par. 8: eqs. (54) to (57), entropy, H of the Maxwell state.
R, mu, beta, T, rho, M, n, k, kap = sp.symbols("R mu beta T rho M n k kappa", positive=True)
gv = 3 * R * (1 + beta) / (2 * mu)
gp = R * (3 * (1 + beta) + 2) / (2 * mu)
assert sp.simplify(gp - gv - R / mu) == 0
assert sp.simplify(gp / gv - (1 + 2 / (3 * (1 + beta)))) == 0
assert sp.simplify(sp.solve(sp.Eq(gp / gv, kap), beta)[0] - (2 / (3 * (kap - 1)) - 1)) == 0
assert (gp / gv).subs(beta, 0) == sp.Rational(5, 3)
# entropy: S = (R k / mu) ln(T^(3(1+beta)/2) / rho); dQ/T needs "dT" in the first term.
S = R * k / mu * (sp.Rational(3, 2) * (1 + beta) * sp.log(T) - sp.log(rho))
assert sp.simplify(sp.diff(S, T) - R * k / mu * 3 * (1 + beta) / (2 * T)) == 0
assert sp.simplify(sp.diff(S, rho) - R * k / mu * rho * sp.diff(1 / rho, rho)) == 0
hh = 1 / (2 * R * M * T)
a = (rho / m) * sp.sqrt(hh**3 * m**3 / sp.pi**3)
a_printed = rho * T ** sp.Rational(-3, 2) * sp.sqrt(m / (8 * sp.pi**3 * R**3 * M**3))
assert sp.simplify(a / a_printed - 1) == 0
aa = sp.symbols("a", positive=True)
fm = aa * sp.exp(-h * m * x**2)
N = sp.integrate(4 * sp.pi * x**2 * fm, (x, 0, sp.oo))
Hv = sp.integrate(sp.expand(4 * sp.pi * x**2 * fm * (sp.log(aa) - h * m * x**2)), (x, 0, sp.oo))
assert sp.simplify(Hv - N * (sp.log(aa) - sp.Rational(3, 2))) == 0
print("PASS")
