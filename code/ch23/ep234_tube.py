# ponytail: numbers of episode 23.4 (Loschmidt's diffusion tube, 1870, and its first readers). Run from the book root: python -X utf8 code/ch23/ep234_tube.py ; prints PASS.
import math
from datetime import date
import sympy as sp

def near(a, b, rel): return abs(a - b) <= rel * abs(b)

# (23.181) dates
d65, d1, d2, d2c, dth = date(1865, 10, 12), date(1870, 3, 10), date(1870, 5, 12), date(1870, 7, 21), date(1870, 3, 31)
assert d1.weekday() == 3 and d2.weekday() == 3 and d2c.weekday() == 3 and dth.weekday() == 3
assert (d1 - d65).days == 1610 and (dth - d1).days == 21 and (d2 - dth).days == 42 and (d2c - d2).days == 70
d72, d73 = date(1872, 10, 19), date(1873, 8, 14)
assert d72.weekday() == 5 and (d73 - d72).days == 299

# (23.182) the series: exact proof in the smallest case
z, t, k, L = sp.symbols("z t k L", positive=True)
n = sp.symbols("n", positive=True, integer=True)
A = sp.integrate(2 / L * sp.cos(n * sp.pi * z / L), (z, 0, L / 2))                     # cosine coefficient of the step (1 on the lower half)
assert sp.simplify(A - 2 / (n * sp.pi) * sp.sin(n * sp.pi / 2)) == 0
mode = sp.cos(n * sp.pi * z / L) * sp.exp(-n**2 * sp.pi**2 * k * t / L**2)
assert sp.simplify(sp.diff(mode, t) - k * sp.diff(mode, z, 2)) == 0                      # each term solves dc/dt = k d2c/dz2
assert sp.simplify(sp.diff(mode, z).subs(z, 0)) == 0 and sp.simplify(sp.diff(mode, z).subs(z, L)) == 0          # no flow through the ends
low = sp.integrate(sp.cos(n * sp.pi * z / L), (z, 0, L / 2))
up = sp.integrate(sp.cos(n * sp.pi * z / L), (z, L / 2, L))
assert sp.simplify(low - L / (n * sp.pi) * sp.sin(n * sp.pi / 2)) == 0
assert sp.simplify(up + L / (n * sp.pi) * sp.sin(n * sp.pi / 2)) == 0
Dn = sp.simplify(A * (low - up))                                                        # difference of the amounts, one mode (before the time factor)
for nn in (1, 3, 5, 7):
    assert sp.simplify(Dn.subs(n, nn) / (L / 2) - 8 / (nn * sp.pi) ** 2) == 0          # divided by the total L/2: 8/(n pi)^2
assert sp.simplify(Dn.subs(n, 2)) == 0 and sp.simplify(Dn.subs(n, 4)) == 0
# sum of 1/n^2 over odd n is pi^2/8 (from the sum over all n, pi^2/6, minus the even terms 1/4 of it)
assert sp.simplify(sp.pi**2 / 6 - sp.pi**2 / 24 - sp.pi**2 / 8) == 0
assert abs(sum(8 / (math.pi**2 * m**2) for m in range(1, 400001, 2)) - 1) < 1e-5

# (23.183) the constants of the working formula, L_t = 0.975 m
Lt = 0.975
A0 = Lt**2 / math.pi**2
c1, c2, c3 = A0 * math.log(10), A0 * math.log(8 / math.pi**2), A0 * (math.pi**2 / 8) ** 8 / 9
assert near(c1, 0.2217814, 1e-6) and near(c2, -0.02022862, 2e-6) and near(c3, 0.05743, 1e-4)
def kt_print(r): return c1 * math.log10(1 / r) + c2 + c3 * r**8
def kt_pr(r): return 0.2217814 * math.log10(1 / r) - 0.02022862 + 0.05743 * r**8
def kt_exact(r, terms=60):
    f = lambda y: 8 / math.pi**2 * sum(math.exp(-m * m * y) / (m * m) for m in range(1, 2 * terms, 2)) - r
    lo, hi = 1e-9, 30.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo * A0
for r in (0.3, 0.37, 0.45, 0.6):
    assert abs(kt_exact(r) - kt_pr(r)) < 1e-4 and abs(kt_pr(r) - kt_print(r)) < 1e-7
assert abs(kt_exact(0.75) - kt_pr(0.75)) > 1e-3                                         # outside the data

# (23.184) three rows of Table I as printed on p. 374 (read on the image), t = 1 hour
rows = [(0.28099, 0.71783, 0.99882, 0.059510), (0.28196, 0.72027, 1.00223, 0.059514), (0.28298, 0.72350, 1.00648, 0.059433)]
for qo, qu, ssum, kp in rows:
    assert near(qo + qu, ssum, 2e-5)
    r = (qu - qo) / (qu + qo)
    assert near(kt_pr(r), kp, 2e-4)
r1 = (0.71783 - 0.28099) / 0.99882
assert near(r1, 0.43736, 1e-4)
x1 = math.pi**2 * 0.059510 / Lt**2
back = 8 / math.pi**2 * sum(math.exp(-m * m * x1) / (m * m) for m in range(1, 41, 2))
assert near(back, r1, 3e-4) and near(x1, 0.6178, 1e-3)
assert near(0.0595 * 1e4 / 3600, 0.1653, 1e-3)
tau = Lt**2 / (math.pi**2 * 0.0595)
assert near(tau, 1.619, 2e-3)                                                           # hours

# (23.185) temperature column
assert near(290.8 / 253.0, 1.14941, 2e-5) and near((290.8 / 253.0) ** 2, 1.32114, 1e-4)
assert abs(290.8 / 252.0 - 290.8 / 253.0) > 3e-3 and near((290.8 / 252.0) ** 2, 1.3317, 1e-3)
assert near(1.36439 / 1.32114, 1.033, 5e-4)

# (23.186) the diffusion constants as the Theory of Heat prints them (OCR of its Appendix): k0 of part II, m2/h to cm2/s
assert near(0.05123 * 1e4 / 3600, 0.1423, 5e-4)

# (23.187) p = (1/3) M N v^2: the mass and the number occur only as the product
M, Nn, v2, rho, p = sp.symbols("M N v2 rho p", positive=True)
assert sp.simplify(sp.Rational(1, 3) * M * Nn * v2 - sp.Rational(1, 3) * (M * Nn) * v2) == 0
assert sp.simplify(sp.solve(sp.Eq(p, sp.Rational(1, 3) * rho * v2), v2)[0] - 3 * p / rho) == 0
# an example: air at 0 C and 1 atm, density 1.293 kg/m3: v2 = 3 p / rho
vrms = math.sqrt(3 * 101325 / 1.293)
assert near(vrms, 485.0, 2e-3)
print("PASS")
