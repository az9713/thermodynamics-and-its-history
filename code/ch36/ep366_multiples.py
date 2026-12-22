"""Numbers and proof checks of section 36.6. Prints them; writes no file. Ends with PASS."""
from itertools import product
from math import comb, exp, expm1, factorial, isclose, lgamma, log, pi

import sympy as sp

R = 8.31e7                        # Planck's print (Chapter 34); not printed in 1906
beta, A = 4.866e-11, 9.6e3        # values of the paper of 1905, pp. 136 and 146


def show(name, value, target=None, rel=5e-3):
    print(f"{name}: {value:.6g}")
    if target is not None:
        assert isclose(value, target, rel_tol=rel), (name, value, target)


print("-- continuous energies")
E, H, m_, w = sp.symbols("E H m omega", positive=True)
# area of m xi^2/2 + m w^2 x^2/2 <= E is pi * semi-axis * semi-axis
area = sp.pi * sp.sqrt(2 * E / (m_ * w**2)) * sp.sqrt(2 * E / m_)
assert sp.simplify(area - 2 * sp.pi * E / (m_ * w)) == 0
vol = sp.Integer(1) * H**0
for n in range(1, 6):
    vol = sp.integrate(vol.subs(H, H - E), (E, 0, H))
    assert sp.simplify(vol - H**n / sp.factorial(n)) == 0
kT = 1.7
for n in (10, 1000, 100000):
    s_can = n + n * log(kT)
    s_shell = (n - 1) * log(n * kT) - lgamma(n) + log(1e-3)
    print(f"n={n}: (S_canonical - S_shell)/(n k) = {(s_can - s_shell) / n:.2e}")
assert abs(s_can - s_shell) / n < 2e-4

S_, k_, T_ = sp.symbols("S k T", positive=True)
for n in (2, 5, 1000):
    Hn = (n - 1) * k_ * T_                       # root of dS/dH = 1/T for S = (n-1) k ln H
    assert sp.simplify(sp.diff((n - 1) * k_ * sp.log(H), H).subs(H, Hn) - 1 / T_) == 0
    assert sp.simplify(Hn / n - sp.Rational(n - 1, n) * k_ * T_) == 0      # (36.304)
print("-- whole multiples")
tuples = [t for t in product(range(5), repeat=3) if sum(t) == 4]
show("tuples, 3 resonators 4 elements", len(tuples), 15, 0)
for j in range(5):
    print(f"  first resonator has {j}: {sum(t[0] == j for t in tuples)}/15")
assert sum(t[0] == 0 for t in tuples) == 5 and len(tuples) == comb(6, 4)
show("geometric share of j=0 at P/n=4/3", 1 / (1 + 4 / 3), 3 / 7, 1e-12)
n, mm = 3000, 2
P = mm * n
for j in range(4):
    p = comb(n + P - j - 2, P - j) / comb(n + P - 1, P)
    show(f"p_{j} at n=3000, P/n=2", p, mm**j / (1 + mm) ** (j + 1), 2e-3)
show("ln W(P+1)-ln W(P)", log(comb(n + P, P + 1)) - log(comb(n + P - 1, P)), log(1 + 1 / mm), 1e-3)
x = 5.0
show("U/kT at h nu/kT = 5", x / expm1(x), 0.0339, 2e-3)
show("share with no energy", 1 - exp(-x), 0.993, 1e-3)
show("epsilon/U at x=5", expm1(x))
show("U/epsilon against e^-x (Wien range)", (1 / expm1(x)) / exp(-x), 1.0, 1e-2)

print("-- other weights on the same multiples give another mean")
for x in (0.3, 1.0, 5.0):
    def mean(weight):
        ws = [weight(j) * exp(-j * x) for j in range(150)]
        return sum(j * v for j, v in enumerate(ws)) / sum(ws)
    show(f"x={x}: weight 1", mean(lambda j: 1.0), 1 / expm1(x), 1e-10)
    show(f"x={x}: weight j+1", mean(lambda j: j + 1.0), 2 / expm1(x), 1e-10)
    show(f"x={x}: weight 1/j!", mean(lambda j: 1 / factorial(j)), exp(-x), 1e-10)

print("-- necessity: partition function")
s, eps, E0 = sp.symbols("s epsilon E0", positive=True)
Z = sp.exp(-s * E0) / (1 - sp.exp(-s * eps))
assert sp.simplify(-sp.diff(sp.log(Z), s) - (E0 + eps / (sp.exp(s * eps) - 1))) == 0

print("-- Volta effect")
slope = R * beta / A * 1e-8       # volt second (1 volt = 1e8 emu)
show("R beta/A in volt s", slope, 4.2e-15, 3e-3)
show("frequency for 1 volt", 1 / slope, 2.4e14, 1.5e-2)
show("excess over the present h/e = 4.1357e-15, per cent", 100 * (slope / 4.135667e-15 - 1))
# the sign of V_12 = (R/A) beta (nu2 - nu1): V = (R/A) beta nu gives V2 - V1
assert isclose((slope * 9e14) - (slope * 7e14), slope * (9e14 - 7e14), rel_tol=1e-12)
print("PASS")
