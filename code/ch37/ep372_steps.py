"""Section 37.2: identities and numbers of the text. Writes no file. Last line: PASS."""
from itertools import product
from math import pi, sqrt, cos, exp, isclose

import sympy as sp

# ---------------------------------------------------------------- independent steps, exact enumeration
steps = {-2: 0.1, -1: 0.3, 0: 0.2, 1: 0.3, 2: 0.1}             # mean 0
var = sum(p * d * d for d, p in steps.items())
for m in (1, 2, 5):
    msq = 0.0
    for path in product(steps, repeat=m):
        w = 1.0
        for d in path:
            w *= steps[d]
        msq += w * sum(path) ** 2
    assert isclose(msq, m * var, rel_tol=1e-12), m
print("independent steps: <x_m^2> = m sigma^2")

# fourth moment of +-s steps: (3 m^2 - 2 m) s^4, Gaussian value 3 m^2 s^4
for m in (1, 4, 10):
    m4 = sum(sum(path) ** 4 for path in product((-1, 1), repeat=m)) / 2 ** m
    assert m4 == 3 * m * m - 2 * m
    assert isclose(m4 / (3 * m * m), 1 - 2 / (3 * m))
print("+-s steps: <x^4> / Gaussian = 1 - 2/(3 m)")

# ---------------------------------------------------------------- diffusion equation and the bridge
x = sp.symbols("x", real=True)
D, t = sp.symbols("D t", positive=True)
P = sp.exp(-x**2 / (4 * D * t)) / sp.sqrt(4 * sp.pi * D * t)
assert sp.simplify(sp.diff(P, t) - D * sp.diff(P, x, 2)) == 0
assert sp.simplify(sp.integrate(P, (x, -sp.oo, sp.oo))) == 1
assert sp.simplify(sp.integrate(x**2 * P, (x, -sp.oo, sp.oo)) - 2 * D * t) == 0
assert sp.simplify(sp.integrate(x**2 * sp.diff(P, x, 2), (x, -sp.oo, sp.oo)) - 2) == 0
assert sp.limit(x**2 * sp.diff(P, x), x, sp.oo) == 0 and sp.limit(x * P, x, sp.oo) == 0
print("Gaussian solves the equation; integral 1, mean square 2 D t; bridge integral 2")

# ---------------------------------------------------------------- limit of small steps, test function cos
Dn, tn = 0.5, 1.0
for m in (10, 100, 1000, 10000):
    tau = tn / m
    s = sqrt(2 * Dn * tau)
    lhs = cos(s) ** m                                       # <cos x_m> for +-s steps
    rhs = exp(-Dn * tn)                                     # <cos G>, variance 2 D t
    third = s**3 + 2 * sqrt(2 / pi) * s**3                  # <|step|^3> + <|Gaussian step|^3>
    assert abs(lhs - rhs) <= m * third / 6
print("replacement bound holds; error at m = 1e4:", f"{abs(lhs - rhs):.1e}")

# rare long jumps: same mean square, another limit
L, tau0 = 2.0, 1.0
for m in (10**4, 10**6):
    p = (tn / m) / tau0
    jumps = (1 - p + p * cos(L)) ** m
assert isclose(jumps, exp(tn / tau0 * (cos(L) - 1)), rel_tol=1e-4)
gauss = exp(-tn / tau0 * L**2 / 2)
assert abs(jumps - gauss) > 0.1
print(f"rare jumps: <cos x> -> {jumps:.3f}, Gaussian of the same variance {gauss:.3f}")

# ---------------------------------------------------------------- exercise: neighbor correlation
for c in (-1.0, -0.4, 0.0, 0.5, 1.0, 3.0):
    q = c / (1 + c * c)
    assert abs(q) <= 0.5
    for m in (1, 2, 6):
        msq = 0.0
        for xi in product((-1, 1), repeat=m + 1):
            msq += sum((xi[i + 1] + c * xi[i]) / sqrt(1 + c * c) for i in range(m)) ** 2
        msq /= 2 ** (m + 1)
        assert isclose(msq, m + 2 * (m - 1) * q, rel_tol=1e-12, abs_tol=1e-12), (c, m)
for q in (0.6, -0.6):
    m = 100
    assert min(m + 2 * (m - 1) * q, m - 2 * (m - 1) * q) < 0
print("correlated steps: <x^2> = sigma^2 (m + 2 (m-1) q), with |q| <= 1/2")

# ---------------------------------------------------------------- the printed example (cgs)
R, N, T, a = 8.31e7, 6e23, 290.0, 0.5e-4


def lam(sec, visc):
    return sqrt(sec * R * T / N / (3 * pi * visc * a))


for visc in (1.35e-2, 1.1e-2):
    print(f"viscosity {visc}: 1 s {lam(1, visc)*1e4:.3f} micron, 60 s {lam(60, visc)*1e4:.2f} micron")
assert isclose(lam(1, 1.35e-2), 0.795e-4, rel_tol=1e-3) and isclose(lam(60, 1.35e-2), 6.15e-4, rel_tol=2e-3)
assert isclose(lam(1, 1.1e-2), 0.88e-4, rel_tol=3e-3) and isclose(lam(60, 1.1e-2), 6.82e-4, rel_tol=2e-3)

# ---------------------------------------------------------------- the lower limit in time
kB, rho_g, visc = 1.380649e-16, 1.2, 0.011
Gam = 6 * pi * visc * a
mass = 4 * pi / 3 * a**3 * rho_g
Dg = kB * T / Gam
vth = sqrt(kB * T / mass)
tc = 2 * mass / Gam
assert isclose(sqrt(2 * Dg / tc), vth, rel_tol=1e-12)
print(f"sqrt(2D/t) equals the thermal speed at t = 2m/Gamma = {tc:.2g} s")
assert isclose(tc, 1.2e-7, rel_tol=0.02)
s1, s001 = sqrt(2 * Dg), sqrt(2 * Dg / 0.01)
print(f"sqrt(2D/t): t = 1 s {s1*1e4:.2f} micron/s, t = 0.01 s {s001*1e4:.1f} micron/s, thermal {vth*1e4:.0f} micron/s")
assert isclose(s1 * 1e4, 0.88, rel_tol=0.01) and isclose(s001 * 1e4, 8.8, rel_tol=0.01)

# ---------------------------------------------------------------- scatter of a mean square
for n in (50, 200):
    print(f"{n} displacements: relative scatter of the mean square {sqrt(2/n):.3f}")
assert isclose(sqrt(2 / 200), 0.1) and isclose(sqrt(2 / 50), 0.2)
# sensitivity: N goes as 1/a
assert isclose(1 - 1 / 1.05, 0.048, rel_tol=0.01)
assert min(m for m in range(1, 200) if 2 / (3 * m) <= 0.01) == 67
assert isclose(lam(1, 1.1e-2) / lam(1, 1.35e-2) - 1, 0.11, rel_tol=0.04)
assert isclose(lam(60, 1.35e-2) / (2 * a), 6, rel_tol=0.03)

print("PASS")
