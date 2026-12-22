"""Numbers and small proofs that CH39-PLAN.md uses. Writes no file; prints PASS at the end."""
from math import exp, expm1, log, pi

def integ(f, a, b, n=100000):
    h = (b - a) / n
    return h * sum(f(a + (i + 0.5) * h) for i in range(n))

near = lambda a, b, tol: abs(a - b) <= tol * max(abs(b), 1e-300)

# 1. Lorentz (39), second route: gradient force of the slow part of e^2 E^2/(2 m w^2).
# Directions n, n' isotropic and independent; sum over polarizations of (e.e')^2 = 1 + cos^2 g; mean over the
# four pairs = (1 + cos^2 g)/4; <(n_x - n'_x)^2> = (2/3)(1 - cos g) at fixed g.
g = integ(lambda m: (1 + m * m) / 4 * 2 / 3 * (1 - m) / 2, -1, 1)
assert near(g, 2 / 9, 1e-6)
sigma_over = 6 * pi                      # e^4/m^2 = 6 pi c^4 sigma (rational units)
D_force = sigma_over / 4 * 2 * pi * g    # times c^2 sigma int u^2/w^2 dw
D_photon = 2 / 3 * pi**2                 # scattering route: (2 sigma/3c) pi^2 c^3 int u^2/w^2 dw
assert near(D_force, D_photon, 1e-6)
# In Lorentz's form: u_w dw = F dl, sigma = 6 pi R^2 -> coefficient of (R^2/c) int l^4 F^2 dl.
coef = D_photon * 6 * pi / (2 * pi) ** 3  # u = F l^2/(2 pi c), so c^2 u^2/w^2 dw = F^2 l^4/((2 pi)^3 c) dl
assert near(coef, 0.5, 1e-6)
# cut-off spectrum u = w^2 (kT = 1, pi^2 c^3 = 1): whole resistance 4/3, in-band resistance 1/3
assert near(3 * (2 / 3) / (4 * 4 / 3), 3 / 8, 1e-12)      # total kinetic energy / kT with the whole resistance
assert near(3 * (2 / 3) / (4 * 1 / 3), 3 / 2, 1e-12)      # with the in-band resistance: equal shares
assert near(5 * 3 / 8, 15 / 8, 1e-12) and near(15 / 8 / 1.5, 5 / 4, 1e-12)

# 2. Planck, February 1911: rest rho uniform; n is a sum of independent survivors; variance < mean.
def feb(eta_tau, m=2000):
    mean = var = second = 0.0
    for i in range(m):
        s = (i + 0.5) / m
        p = [exp(-eta_tau * (s + j)) for j in range(int(60 / eta_tau) + 2)]
        a = sum(p); v = sum(x * (1 - x) for x in p)
        mean += a / m; second += (v + a * a) / m
    return mean, second - mean**2
for et in (0.3, 1.0, 3.0):
    mean, var = feb(et)
    assert near(mean, 1 / et, 1e-4) and var < mean < mean + mean**2, (et, mean, var)
print("February law, eta tau = 1: mean %.4f, variance %.4f; the counting needs %.4f" % (*feb(1.0), 2.0))

# 3. July 1911: P_n = eta (1-eta)^n = x^n/(1+x)^(n+1), x = 1/eta - 1; mean (1/eta - 1/2) eps; entropy and T.
for eta in (0.2, 0.5, 0.9):
    P = [eta * (1 - eta) ** n for n in range(400)]
    b = 1 / eta - 1
    assert near(sum(P[n] * (n + 0.5) for n in range(400)), 1 / eta - 0.5, 1e-9)
    assert near(P[3], b**3 / (1 + b) ** 4, 1e-9)
    assert near(-sum(p * log(p) for p in P if p > 0), (1 + b) * log(1 + b) - b * log(b), 1e-9)
    x = log(1 + 1 / b)
    assert near(0.5 + 1 / expm1(x), 1 / eta - 0.5, 1e-12) and near(eta, 1 - exp(-x), 1e-12)
    # energy variance in the model against kT^2 dU/dT of the canonical law: they differ by eps^2/12
    var_model = sum(P[n] * ((n + 0.5) ** 2 + 1 / 12) for n in range(400)) - (1 / eta - 0.5) ** 2
    canon = exp(x) / expm1(x) ** 2
    assert near(var_model - canon, 1 / 12, 1e-7)

# 4. Accumulation time of the first theory: eps/(2 s nu U) = (e^x - 1)/(2 s nu).
x = 3.0
U = 1 / expm1(x)  # eps = 1; absorbed power 2 s nu U
assert near(1 / U, exp(x) - 1, 1e-12)

# 5. Poincare: finite total needs a point mass at zero only. Point mass 1 at 0 and density r(e) = e^4/(1+e^4).
r = lambda e: e**4 / (1 + e**4)
def phi(q, n=20000):
    top = 60 / q
    return 1 + integ(lambda e: r(e) * exp(-q * e), 0, top, n), integ(lambda e: e * r(e) * exp(-q * e), 0, top, n)
def y(q, n=20000):
    a, b = phi(q, n)
    return b / a
assert near(y(0.01) * 0.01, 1, 0.03)                       # equal share at small q
total = sum((lambda q: q**3 * y(q, 2000))(0.05 + 0.1 * i) * 0.1 for i in range(600))
tail = sum((lambda q: q**3 * y(q, 2000))(60.05 + 0.5 * i) * 0.5 for i in range(80))
assert tail < 0.02 * total
assert near(integ(lambda e: r(e) / e**3, 0, 200), integ(lambda e: e / (1 + e**4), 0, 200), 1e-9)
assert near(integ(lambda e: e / (1 + e**4), 0, 400, 400000), pi / 4, 1e-3)
print("Gap-free counterexample: int q^3 y dq = %.3f (tail beyond 60: %.4f); Planck: %.3f" % (total, tail, pi**4 / 15))
# with a gap: phi = 1 + e^-q/q
yg = lambda q: (exp(-q) / q + exp(-q) / q**2) / (1 + exp(-q) / q)
assert near(yg(1e-3) * 1e-3, 1, 0.01)
print("Counterexample with a gap: int q^3 y dq = %.3f" % integ(lambda q: q**3 * yg(q), 1e-6, 60))

# 6. Fluctuations from (36.427): solid and radiation, as Einstein prints them.
x = 1.7; Z = 30.0; E = Z / expm1(x); var = Z * exp(x) / expm1(x) ** 2
assert near(var / E**2, 1 / E + 1 / Z, 1e-12)
# 8 pi nu^2/c^3 per volume, volume f (c/4) t -> 2 pi nu^2 f t/c^2 degrees of freedom
assert near(8 * pi / 4, 2 * pi, 1e-12)

# 7. Warburg: e = s c^3 9654/(6.4938 2 pi R), s = 5.32e-5 (Kurlbaum, Chapter 34), c in cm K.
R = 8.315e7
e = lambda c, s=5.32e-5: s * c**3 * 9654 / (pi**4 / 15 * 2 * pi * R)
print("Warburg: e = %.3e and %.3e esu (printed 4,69 and 4,32)" % (e(1.46), e(1.42)))
assert near(e(1.46), 4.71e-10, 0.005) and near(e(1.42), 4.335e-10, 0.005)
print("  spread 14 200 to 14 600: factor %.3f in e" % (1.46 / 1.42) ** 3)

# 8. Perrin, p. 249: mean of the thirteen numbers; e from Ne = 29e13; diffusion factor.
N = [62, 68.3, 68.8, 65, 69, 75, 60, 64, 62.5, 64, 71, 60, 64]
assert len(N) == 13 and near(sum(N) / 13, 65.66, 1e-3)
s = (sum((n - sum(N) / 13) ** 2 for n in N) / 12) ** 0.5
print("Perrin: mean %.1f, sample deviation %.1f; e from 67: %.2e; 8/pi = %.3f; 69 -> %.0f" % (sum(N) / 13, s, 29e13 / 67e22, 8 / pi, 69 * 8 / pi))

# 9. Copper, Einstein's formula with 240.
ein = lambda T, b, R=1.985: 3 * R * (b / T) ** 2 * exp(b / T) / expm1(b / T) ** 2
print("Copper 240: 22,5 K %.4f; 23,5 K %.4f (printed 0,023)" % (ein(22.5, 240), ein(23.5, 240)))
assert abs(ein(23.5, 240) - 0.023) < 0.0015 and ein(22.5, 240) < 0.017

# 10. Planck January 1912: p from the classical limit; J and u.
h, k, c, nu, T = 6.55e-27, 1.346e-16, 3e10, 1e14, 1500.0
xx = h * nu / (k * T); p = 3 * c**3 / (32 * pi**2 * h * nu**3); J = 1 / expm1(xx) / p
assert near(3 * J / (4 * pi), 8 * pi * h * nu**3 / c**3 / expm1(xx), 1e-9)
print("PASS")
