"""Section 39.8: every number and every "only", "cannot" of the text, checked by example.
Units: energies of one resonator in h'nu (e), q = alpha h' nu. Writes no file."""
from datetime import date
from math import comb, exp, expm1, log, pi
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma, gammainc


def near(a, b, rel):
    return abs(a - b) <= rel * abs(b)


def planck(q):
    return 1 / expm1(q)


def total(f, lo=0.0, hi=np.inf):
    return quad(f, lo, hi, limit=500)[0]


# 1. Point weights at n = 0, 1, 2, ... give Planck's mean; other weights do not.
for q in (0.3, 1.0, 4.0):
    z = [exp(-q * n) for n in range(400)]
    assert near(sum(n * t for n, t in enumerate(z)) / sum(z), planck(q), 1e-10)
    z2 = [(n + 1) * exp(-q * n) for n in range(400)]                    # weights n+1
    assert near(sum(n * t for n, t in enumerate(z2)) / sum(z2), 2 * planck(q), 1e-10)

# 2. Canonical law of one resonator among p atoms: exact weight w(e)(H-e)^(p-1), H = pX.
#    Order of limits: p grows with H/p = X fixed.


def y_exact_points(p, X):
    H = p * X
    ns = np.arange(int(H - 1e-9) + 1)
    lw = (p - 1) * np.log(H - ns)
    w = np.exp(lw - lw.max())
    return float((ns * w).sum() / w.sum())


X = 1.0
errs = [abs(y_exact_points(p, X) - planck(1 / X)) for p in (10, 100, 10000)]
assert errs[0] > errs[1] > errs[2] and errs[2] < 1e-4
print("finite p, point weights, X=1: errors against Planck %.4f %.4f %.6f" % tuple(errs))
# w = e^m: Y/X = m+1 exactly for every n, p (Dirichlet). Check by simulation for m=2, n=3, p=5.
rng = np.random.default_rng(1)
d = rng.dirichlet([3] * 3 + [1] * 5, 400000)
assert near(d[:, 0].mean() / d[:, 3].mean(), 3, 0.01)


# 3. Finite total. int q^3 e^{-qe} dq = 6/e^4.
for e in (0.5, 2.0):
    assert near(total(lambda q: q**3 * exp(-q * e)), 6 / e**4, 1e-8)
I_planck = total(lambda q: q**3 * planck(q) if q < 500 else 0.0)
assert near(I_planck, pi**4 / 15, 1e-9)


# A: point weight 1 at 0 plus density r(e) = e^4/(1+e^4) = 1 - 1/(1+e^4).
def yA(q):
    a = quad(lambda e: exp(-q * e) / (1 + e**4), 0, np.inf)[0]
    b = quad(lambda e: e * exp(-q * e) / (1 + e**4), 0, np.inf)[0]
    if q > 5:  # no cancellation at large q: integrate r itself, t = qe
        a1 = quad(lambda t: (t / q) ** 4 / (1 + (t / q) ** 4) * exp(-t), 0, 80)[0] / q
        b1 = quad(lambda t: t * (t / q) ** 4 / (1 + (t / q) ** 4) * exp(-t), 0, 80)[0] / q**2
        return b1 / (1 + a1)
    return (1 / q**2 - b) / (1 + 1 / q - a)


I_A = total(lambda q: q**3 * yA(q), 1e-6, 5) + total(lambda q: q**3 * yA(q), 5, 200)
I_A += 60 / 200**2            # large q: y ~ 120/q^6, so int_Q^inf q^3 y = 60/Q^2
assert near(yA(50) * 50**6, 120, 0.01)
# Cut at q = 60 without the tail, the integral is 4.338 (the tail is 60/60^2).
assert near(I_A - 60 / 60**2, 4.338, 2e-3)
# Bounded-density condition: int_1^inf q^3 e^{-qz} dq is at most 6/z^4 and, for z<=1, a fixed fraction of it.
for z in (0.01, 0.3, 1.0):
    frac = total(lambda t: t**3 * exp(-t), z) / 6
    assert total(lambda t: t**3 * exp(-t), 1) / 6 <= frac <= 1
# Inequality of the memoir: Phi(a) <= int_0^x w + e^{-(a-a0) x} Phi(a0), here w = 1.
for a_, x_ in ((2.0, 0.1), (50.0, 0.1), (50.0, 0.01)):
    assert 1 / a_ <= x_ + exp(-(a_ - 1) * x_) * 1.0
# B: point weight 1 at 0 plus density 1 for e > 1.
yB = lambda q: exp(-q) * (1 + 1 / q) / (q + exp(-q))
I_B = total(lambda q: q**3 * yB(q) if q < 500 else 0.0, 1e-9)
for f in (yA, yB):
    assert near(1e-3 * f(1e-3), 1, 0.01)          # equal share kT at small q
    assert f(30) < 1e-4
print("int q^3 y dq: Planck %.3f, gapless %.3f, gap %.3f" % (I_planck, I_A, I_B))
assert near(I_A, 4.354, 2e-3) and near(I_B, 2.656, 2e-3)
# Without the point weight (density only) y ~ 1/q or larger, and the total grows without limit.
assert near(quad(lambda q: q**3 * (1 / q), 0, 100)[0], 100**3 / 3, 1e-9)
# With a ground energy 1/2 kept in y the total grows as Q^4/8.
assert near(total(lambda q: q**3 * (0.5 + planck(q)), 1e-9, 100), 100**4 / 8 + pi**4 / 15, 1e-6)


# 4. Exercise: w = g delta_0 + e^m (e<1) + 1 (e>1).
def yE(q, m, g):
    low = gammainc(m + 1, q) * gamma(m + 1) / q ** (m + 1)
    dlow = gammainc(m + 2, q) * gamma(m + 2) / q ** (m + 2)
    return (dlow + exp(-q) * (1 / q + 1 / q**2)) / (g + low + exp(-q) / q)


def part(m, g, a, b):
    return quad(lambda t: exp(4 * t) * yE(exp(t), m, g), log(a), log(b), limit=500)[0]


assert near(part(2, 1.0, 1e3, 1e4), 6 * log(10), 0.02)                   # m=2: log, diverges
assert part(3, 1.0, 1e3, 1e4) < 0.03 and part(3, 1.0, 1e4, 1e5) < 0.003  # m=3: converges
assert near(part(3, 0.0, 1e2, 1e3), 4 * (1e9 - 1e6) / 3, 0.02)           # g=0: diverges
print("exercise: m=2 adds %.2f per decade; m=3 adds %.4f then %.5f"
      % (part(2, 1.0, 1e3, 1e4), part(3, 1.0, 1e3, 1e4), part(3, 1.0, 1e4, 1e5)))


# 5. Boxes of width d at every n: no point weight; y - planck = 1/q - d/(e^{qd}-1).
def extra(q, d):
    return 1 / q - d / expm1(q * d)


for q, d in ((0.7, 0.3), (3.0, 0.05)):
    edges = [(n, n + d) for n in range(200)]
    a = sum((exp(-q * lo) - exp(-q * hi)) / q for lo, hi in edges)
    b = sum((lo * exp(-q * lo) - hi * exp(-q * hi)) / q + (exp(-q * lo) - exp(-q * hi)) / q**2 for lo, hi in edges)
    assert near(b / a, planck(q) + extra(q, d), 1e-9)
for d, q in ((0.01, 1), (0.01, 5), (1e-4, 5), (1e-4, 10)):
    print("boxes d=%g q=%g: added %.3g, Planck %.3g, ratio %.1f%%" % (d, q, extra(q, d), planck(q), 100 * extra(q, d) / planck(q)))
assert near(extra(1, 0.01), 0.005, 0.01) and near(extra(1e4, 0.01), 1e-4, 1e-9)

# 6. July model, energies in eps, x = alpha eps.
x = 1.0
eta = -expm1(-x)
beta = (1 - eta) / eta
n = rng.geometric(eta, 2_000_000) - 1
U = n + rng.random(n.size)
assert near(U.mean(), beta + 0.5, 0.005) and near(U.var(), beta**2 + beta + 1 / 12, 0.01)
mean = lambda a: 1 / expm1(a) + 0.5
dvar = -(mean(x + 1e-6) - mean(x - 1e-6)) / 2e-6
assert near(dvar, beta**2 + beta, 1e-6)
# density (1-e^-x) e^{-x n} on [n, n+1) divided by e^{-x U} is the would-be weight: it depends on x.
wt = lambda a, U_: -expm1(-a) * exp(-a * int(U_)) * exp(a * U_)
assert not near(wt(1.0, 0.5) / wt(1.0, 0.0), wt(2.0, 0.5) / wt(2.0, 0.0), 0.1)
# Weights at n + 1/2: same mean, canonical variance.
z = [exp(-x * (k + 0.5)) for k in range(400)]
m1 = sum((k + 0.5) * t for k, t in enumerate(z)) / sum(z)
m2 = sum((k + 0.5) ** 2 * t for k, t in enumerate(z)) / sum(z)
assert near(m1, beta + 0.5, 1e-10) and near(m2 - m1**2, beta**2 + beta, 1e-9)
print("July at x=1: beta %.4f, canonical variance %.4f, July variance %.4f" % (beta, beta**2 + beta, beta**2 + beta + 1 / 12))

# 7. Planck, January 1912: p J with p = 3c^3/(32 pi^2 h nu^3), J = 4 pi u/3.
h, nu, c, kB, T = 6.55e-27, 6e14, 3e10, 1.346e-16, 5000.0
xx = h * nu / (kB * T)
p = 3 * c**3 / (32 * pi**2 * h * nu**3)
J = 1 / (p * expm1(xx))
assert near(3 * J / (4 * pi), 8 * pi * h * nu**3 / c**3 / expm1(xx), 1e-12)
S = lambda Ub: (Ub + 0.5) * log(Ub + 0.5) - (Ub - 0.5) * log(Ub - 0.5)   # per k, Ub in eps
Ub = mean(x)
assert near((S(Ub + 1e-6) - S(Ub - 1e-6)) / 2e-6, x, 1e-6)
# 8. Part 4 with n resonators kept: points at 0, 1, 2, ... (energies in eps), p atoms, H/p = 1 fixed.
#    Exact marginal of one resonator: sum over the others' total t (n-1 ways-count) of (1-(e+t)/H)^(p-1).


def y_exact_n(n, p, X=1.0):
    H = p * X
    top = int(H - 1e-9) if H < 80 else 80          # terms above 80 are below exp(-78)
    s = np.arange(top + 1)                          # s = e + t, total of the n resonators
    ways = np.array([comb(int(v) + n - 1, n - 1) for v in s], dtype=float)
    lw = (p - 1) * np.log1p(-s / H)
    w = ways * np.exp(lw)
    return float((s * w).sum() / w.sum()) / n       # by symmetry each holds 1/n of the total


for n in (2, 3):
    errs_n = [abs(y_exact_n(n, p) - planck(1.0)) for p in (10, 100, 10000)]
    assert errs_n[0] > errs_n[1] > errs_n[2] and errs_n[2] < 1e-3
    assert near(1 - n * y_exact_n(n, 10000) / 10000, 1.0, 1e-3)      # atoms' mean tends to 1/alpha
    print("n=%d, p=10, 100, 10000: errors against Planck %.4f %.5f %.7f" % ((n,) + tuple(errs_n)))
assert near(y_exact_n(1, 100), y_exact_points(100, 1.0), 1e-12)
# The domination: (1 - a s/p)^(p-1) <= exp(-3 a s/4) for p >= 4 and 0 <= s < p/a.
for p in (4, 5, 17, 1000):
    s = np.linspace(0, p, 2000, endpoint=False)
    assert np.all((1 - s / p) ** (p - 1) <= np.exp(-0.75 * s) * (1 + 1e-12))

# 9. Ehrenfest, July 1911 (dates and the third example, p. 109).
assert (date(1911, 10, 30) - date(1911, 10, 3)).days == 27           # issue out before the council
yIII = lambda q: (exp(-q) + exp(-q) * (1 / q + 1 / q**2)) / (1 + exp(-q) + exp(-q) / q)
assert near(1e-3 * yIII(1e-3), 1, 0.01) and near(yIII(400) / planck(400), 1, 0.01)   # like Planck at both ends
print("PASS")
