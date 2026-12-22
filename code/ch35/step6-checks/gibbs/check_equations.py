"""Recompute equations read on the page images of Gibbs 1902. Prints PASS last; any failure raises."""
import math

import numpy as np
import sympy as sp
from scipy.integrate import quad


def ok(name, cond):
    if not cond:
        raise SystemExit("FAIL: " + name)
    print("ok  ", name)


def close(a, b, tol=1e-8):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


# (16): div of the phase velocity is 0 for a q-dependent mass matrix and forces that are not a gradient
q1, q2, p1, p2, t = sp.symbols("q1 q2 p1 p2 t")
m11, m12, m22, F1, F2 = [sp.Function(n) for n in ("m11", "m12", "m22", "F1", "F2")]
ek = (m11(q1, q2) * p1**2 + 2 * m12(q1, q2) * p1 * p2 + m22(q1, q2) * p2**2) / 2
div = sum(sp.diff(sp.diff(ek, p), q) + sp.diff(-sp.diff(ek, q) + F(q1, q2, t), p)
          for q, p, F in ((q1, p1, F1), (q2, p2, F2)))
ok("(16) divergence vanishes without a force-function", sp.simplify(div) == 0)

# (205): canonical energy variance = Theta^2 d(mean energy)/dTheta, anharmonic case H = p^2/2 + q^4
def moments(theta):
    def z(f, pot, scale):
        return quad(lambda x: f(pot(x)) * math.exp(-pot(x) / theta), -scale, scale, epsabs=0, epsrel=1e-12)[0]
    parts = []
    for pot, scale in ((lambda p: p * p / 2, 40.0), (lambda q: q**4, 8.0)):
        z0 = z(lambda e: 1.0, pot, scale)
        m1 = z(lambda e: e, pot, scale) / z0
        m2 = z(lambda e: e * e, pot, scale) / z0
        parts.append((m1, m2 - m1 * m1))
    return parts[0][0] + parts[1][0], parts[0][1] + parts[1][1]


th, h = 1.3, 1e-4
var = moments(th)[1]
ok("(205) variance = Theta^2 dE/dTheta", close(var, th**2 * (moments(th + h)[0] - moments(th - h)[0]) / (2 * h), 1e-6))

# (205) in the variables Theta = 2 kappa T gives 2 kappa T^2 dE/dT (the Einstein form quoted in the task)
T, kappa = sp.symbols("T kappa", positive=True)
E = sp.Function("E")
lhs = (2 * kappa * T) ** 2 * E(T).diff(T) / (2 * kappa)
ok("Theta = 2 kappa T maps (205) to 2 kappa T^2 dE/dT", sp.simplify(lhs - 2 * kappa * T**2 * E(T).diff(T)) == 0)

# (228) and the relative central moments on pp. 77-79
n, x = sp.symbols("n x", positive=True)


def central(shape, k):
    raw = lambda j: sp.gammasimp(sp.gamma(shape + j) / sp.gamma(shape))
    mu = raw(1)
    return sp.factor(sum(sp.binomial(k, j) * raw(j) * (-mu) ** (k - j) for j in range(k + 1)) / mu**k)


kin = [central(n / 2, k) for k in (2, 3, 4)]
want = [2 / n, 8 / n**2, 48 / n**3 + 12 / n**2]
ok("kinetic relative moments 2/n, 8/n^2, 48/n^3+12/n^2", all(sp.simplify(a - b) == 0 for a, b in zip(kin, want)))
har = [central(n, k) for k in (2, 3, 4)]
want = [1 / n, 2 / n**2, 3 / n**2 + 6 / n**3]
ok("harmonic relative moments 1/n, 2/n^2, 3/n^2+6/n^3", all(sp.simplify(a - b) == 0 for a, b in zip(har, want)))

# (369): left side equals -mean(d2phi/de2); the printed form -(square) is negative, so it is a misprint
nn, Th = 7, 1.7
dens = lambda e: e ** (nn - 1) * math.exp(-e / Th) / (math.gamma(nn) * Th**nn)
mean = lambda f: quad(lambda e: f(e) * dens(e), 0, np.inf, epsrel=1e-12)[0]
left = mean(lambda e: ((nn - 1) / e - 1 / Th) ** 2)
right = mean(lambda e: (nn - 1) / e**2)
ok("(369) correct right side is -mean(d2phi)", close(left, right) and left > 0)
ok("(369) printed right side has the wrong sign", -mean(lambda e: ((nn - 1) / e**2) ** 2) < 0)

# (385)
s = n / 2
ok("(385) (1-2/n) mean(ep) mean(1/ep) = 1", sp.gammasimp((1 - 2 / n) * s * sp.gamma(s - 1) / sp.gamma(s)).simplify() == 1)

# (481) Carnot bound from (479), (480)
d1, T1, T2 = sp.symbols("d1 T1 T2", positive=True)
d2 = sp.solve(d1 / T1 + sp.Symbol("d2") / T2, sp.Symbol("d2"))[0]
ok("(481) W = (T1-T2)/T1 * d1 at equality", sp.simplify(d1 + d2 - (T1 - T2) / T1 * d1) == 0)

# (508) sum e^{a v}/v! = exp(e^a)
a = 0.9
ok("(508) series", close(sum(math.exp(a * v) / math.factorial(v) for v in range(80)), math.exp(math.exp(a))))

# (539) number variance = Theta dN/dmu in a grand ensemble of points (weights z^v/v!)
def nstats(mu, theta=1.4, z1=3.0):
    lw = np.array([v * (mu / theta + math.log(z1)) - math.lgamma(v + 1) for v in range(200)])
    w = np.exp(lw - lw.max())
    w /= w.sum()
    v = np.arange(200)
    m = float((w * v).sum())
    return m, float((w * (v - m) ** 2).sum())


ok("(539) variance = Theta dN/dmu", close(nstats(0.5)[1], 1.4 * (nstats(0.5 + h)[0] - nstats(0.5 - h)[0]) / (2 * h), 1e-6))

# (544): integral of (543) gives 2 Theta (...), the page prints Theta/2
lo, hi = 50.0, 80.0
integral = quad(lambda v: v**-1.5, lo, hi)[0]
ok("(544) factor is 2", close(integral, 2 * (lo**-0.5 - hi**-0.5)))
ok("(544) printed factor 1/2 is not equal", not close(integral, 0.5 * (lo**-0.5 - hi**-0.5)))

# n! : entropy change on joining two equal masses of v like points
for v in (10, 1000, 100000):
    specific = 2 * v * math.log(2)  # without v!
    generic = specific - (math.lgamma(2 * v + 1) - 2 * math.lgamma(v + 1))
    ok(f"joining, v={v}: specific {specific:.4g}, generic {generic:.3f}", 0 < generic < math.log(v) + 1)

# p. 146 stirring: 90 degree black sector, angular velocity = r; fixed cell tends to 1/4 black
rng = np.random.default_rng(1)
r = rng.uniform(0.5, 0.6, 400000)
phi = rng.uniform(0.0, 0.3, 400000)
frac = lambda time: float((((phi - r * time) % (2 * math.pi)) < math.pi / 2).mean())
ok("fixed cell, early: not 1/4", abs(frac(0.0) - 1.0) < 1e-9)
ok("fixed cell, late: 1/4", abs(frac(1.0e5) - 0.25) < 0.01)

print("PASS")
