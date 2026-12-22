"""Numbers and proof checks of section 36.4. Prints them; writes no file. Ends with PASS."""
from datetime import date
from itertools import combinations, permutations, product
from math import comb, exp, expm1, factorial, isclose, log, pi
from random import randint, seed

import sympy as sp

h, k, c = 6.55e-27, 1.346e-16, 3e10          # (34.361); c of Planck's prints
beta_print = 4.866e-11                       # Einstein 1905, p. 136


def show(name, value, target=None, rel=2e-3):
    print(f"{name}: {value:.6g}")
    if target is not None:
        assert isclose(value, target, rel_tol=rel), (name, value, target)


show("beta = h/k", h / k, beta_print)
show("days from 17 March to 9 June 1905", (date(1905, 6, 9) - date(1905, 3, 17)).days, 84)

# (36.182)-(36.187): entropy in the range of Wien's formula
rho, al, be, nu, dnu, V, V0, E, c_, e_h = sp.symbols("rho alpha beta nu dnu V V0 E c h", positive=True)
phi = -rho / (be * nu) * (sp.log(rho / (al * nu**3)) - 1)
oneT = sp.diff(phi, rho)
assert sp.simplify(oneT + sp.log(rho / (al * nu**3)) / (be * nu)) == 0
T = sp.symbols("T", positive=True)
wien = al * nu**3 * sp.exp(-be * nu / T)
assert sp.simplify(sp.expand_log(oneT.subs(rho, wien), force=True) - 1 / T) == 0
assert sp.limit(phi, rho, 0, "+") == 0
S = lambda vol: sp.expand(V * phi.subs(rho, E / (V * dnu)) * dnu).subs(V, vol)
S_print = -E / (be * nu) * (sp.log(E / (V * al * nu**3 * dnu)) - 1)
assert sp.simplify(S(V) - S_print) == 0
diff = sp.expand_log(S(V) - S(V0), force=True) - E / (be * nu) * sp.log(V / V0)
assert sp.simplify(sp.expand_log(diff, force=True)) == 0

# comparison with (33.430): Z resonators with a = beta, b = h, alpha = 8 pi h / c^3
Z = 8 * sp.pi * nu**2 * V * dnu / c_**3
U = E / Z
S1 = -U / (be * nu) * sp.log(U / (sp.E * e_h * nu))
lhs = sp.expand_log(Z * S1, force=True)
rhs = sp.expand_log(S_print.subs(al, 8 * sp.pi * e_h / c_**3), force=True)
assert sp.simplify(lhs - rhs) == 0
print("Z resonators of (33.430) give the print's entropy: identical")

# section 5: two systems, functional equation solved by C ln W + const
C, K1, K2, x, y = sp.symbols("C K1 K2 x y", positive=True)
f1 = lambda w: C * sp.log(w) + K1
f2 = lambda w: C * sp.log(w) + K2
assert sp.simplify(sp.expand_log(f1(x) + f2(y) - (C * sp.log(x * y) + K1 + K2), force=True)) == 0

# central comparison and exercise
show("10 points, half the volume", 0.5**10, 1 / 1024)
show("V/V0 with chance 1/e for 10 quanta", exp(-1 / 10), 0.905)
show("quanta in 1 erg at 0.5 micron", 1 / (h * c / 0.5e-4), 2.54e11)

# mean quantum
s = sp.symbols("s", positive=True)
I3 = sp.integrate(s**3 * sp.exp(-s), (s, 0, sp.oo))
I2 = sp.integrate(s**2 * sp.exp(-s), (s, 0, sp.oo))
assert I3 / I2 == 3 and I3 == 6 and I2 == 2
planck = float(sp.pi**4 / 15 / (2 * sp.zeta(3)))
show("mean quantum, Planck's formula, in kT", planck, 2.701)

# Planck's formula: slope of the entropy at fixed E
m, n_ = sp.symbols("M n", positive=True)     # M modes proportional to V, n = E/(h nu)
SP = m * ((1 + n_ / m) * sp.log(1 + n_ / m) - n_ / m * sp.log(n_ / m))
assert sp.simplify(sp.expand_log(sp.diff(SP, m) - sp.log(1 + n_ / m), force=True)) == 0
for nb in (0.01, 0.1, 1, 10):
    show(f"ln(1+n)/n at n={nb}", log(1 + nb) / nb)
    show(f"  h nu/kT there", log(1 + 1 / nb))
    assert isclose(1 / expm1(log(1 + 1 / nb)), nb)
show("slope at n=0.01", log(1.01) / 0.01, 0.995)
show("slope at n=1", log(2), 0.693)


def dS(M0, n, frac):                          # exact difference of the two entropies, unit k
    f = lambda M: M * ((1 + n / M) * log(1 + n / M) - n / M * log(n / M))
    return f(M0 * frac) - f(M0)


a, b = dS(10, 10, 0.5) / (10 * log(0.5)), dS(10, 10, 0.25) / (10 * log(0.25))
show("Planck, nbar0=1: (S-S0)/(n ln V/V0), half", a, 0.6226)
show("Planck, nbar0=1: the same, quarter", b, 0.5488)
assert abs(a - b) > 0.05                        # not a fixed factor times ln(V/V0)

# range of Wien's formula must hold in the smaller part
show("nbar in the part, nbar0=1e-3, V/V0=1e-4", 1e-3 / 1e-4, 10)


# modern proof: two independent groups of modes, Z1 and Z - Z1, n quanta in all
def p_all(Z1, Zt, n):                          # P(no quantum in the second group | n)
    ways = lambda M, q: comb(M + q - 1, q)
    direct = ways(Z1, n) / sum(ways(Z1, j) * ways(Zt - Z1, n - j) for j in range(n + 1))
    prod_ = 1.0
    for j in range(n):
        prod_ *= (Z1 + j) / (Zt + j)
    assert isclose(direct, prod_, rel_tol=1e-9), (direct, prod_)
    return prod_


for Z1, Zt, n in ((3, 6, 2), (5, 20, 7), (40, 100, 9), (50, 100, 1)):
    p = p_all(Z1, Zt, n)
    assert p >= (Z1 / Zt)**n * (1 - 1e-12)
    assert p <= ((Z1 + n) / (Zt + n))**n * (1 + 1e-12)
show("n=2, Z1=Z/2, Z=10", p_all(5, 10, 2), (10 + 2) / (4 * (10 + 1)))


def ln_p(Z1, Zt, n):
    return sum(log((Z1 + j) / (Zt + j)) for j in range(n))


n, Zt = 1000, 10**6
lr = ln_p(Zt // 2, Zt, n) - n * log(0.5)
show("nbar", n / Zt, 1e-3)
show("probability / (1/2)^n", exp(lr), 1.65, 3e-3)
show("ln P / (n ln 1/2)", ln_p(Zt // 2, Zt, n) / (n * log(0.5)), 0.99928, 1e-5)

# Poisson limit of the total number: generating function ((1-q)/(1-q z))^M
mean, z = 2.0, 0.3
for M in (10, 1000, 100000):
    q = (mean / M) / (1 + mean / M)
    val = ((1 - q) / (1 - q * z))**M
    print(f"M={M}: generating function {val:.6f}, Poisson {exp(mean * (z - 1)):.6f}")
assert isclose(val, exp(mean * (z - 1)), rel_tol=1e-3)

# converse: inclusion-exclusion picks exactly the tuples that use all n parts
seed(1)
for n in (2, 3, 4):
    val = {}
    for t in product(range(n), repeat=n):
        key = tuple(sorted(t))
        val.setdefault(key, randint(-9, 9))
    G = lambda I: sum(val[tuple(sorted(t))] for t in product(I, repeat=n))
    total = sum((-1)**(n - r) * G(I) for r in range(1, n + 1) for I in combinations(range(n), r))
    assert total == factorial(n) * val[tuple(range(n))] == sum(val[tuple(sorted(t))] for t in permutations(range(n)))
print("inclusion-exclusion identity: holds for n = 2, 3, 4")
print("PASS")
