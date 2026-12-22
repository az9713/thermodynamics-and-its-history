"""Numbers of section 35.6 (molecules without names). Run: python -X utf8 ep356_generic.py"""
from math import comb, exp, factorial, lgamma, log, pi, sqrt


def near(value, expected, tol):
    assert abs(value - expected) <= tol, (value, expected)
    return value


# 1. Joining two equal halves, nu molecules each
def specific(nu):
    return 2 * nu * log(2)


def generic(nu):
    return 2 * nu * log(2) - (lgamma(2 * nu + 1) - 2 * lgamma(nu + 1))


for nu, s, g in ((10, 13.863, 1.736), (1000, 1386.3, 4.026)):
    near(specific(nu), s, 0.05); near(generic(nu), g, 1e-3)
    print(nu, round(specific(nu), 3), round(generic(nu), 4),
          "half log(pi nu)", round(0.5 * log(pi * nu), 4), "upper", round(0.5 * log(pi * (nu + 0.5)), 4))
assert comb(20, 10) == 184756
for nu in list(range(1, 200)) + [10**3, 10**4]:
    d = log(4) * nu - log(comb(2 * nu, nu))
    assert 0 <= d <= log(2 * nu + 1)
    assert 0.5 * log(pi * nu) - 1e-12 <= d <= 0.5 * log(pi * (nu + 0.5)) + 1e-12
# the monotone quantities of the proof
c = lambda n: comb(2 * n, n) / 4 ** n
for n in range(2, 300):
    assert n * c(n) ** 2 > (n - 1) * c(n - 1) ** 2 and (n + .5) * c(n) ** 2 < (n - .5) * c(n - 1) ** 2
NA = 6.02214076e23   # modern value
print("one mole each side: 2 nu log2 = %.3e, half log(pi nu) = %.3f" % (2 * NA * log(2), 0.5 * log(pi * NA)))

# 2. The residual is minus the log of the probability of the equal split
for nu in (1, 10, 50):
    p_half = comb(2 * nu, nu) * 0.5 ** (2 * nu)
    near(generic(nu), -log(p_half), 1e-9)

# 3. Canonical ideal gas: -eta_gen per particle tends to a function of v/nu
def minus_eta_gen(nu, v, c0=2.0):
    return nu * log(v) + c0 * nu - lgamma(nu + 1)


for nu in (10**2, 10**4, 10**6):
    gap = minus_eta_gen(2 * nu, 2.0 * nu) - 2 * minus_eta_gen(nu, 1.0 * nu)
    near(gap, generic(nu), 1e-6)
    print("nu =", nu, " doubling excess =", round(gap, 4), " per molecule", "%.2e" % (gap / (2 * nu)))

# 4. Grand ensemble of an ideal gas: Poisson, variance = mean = Theta d(mean)/d(mu)
Th, lam, v, mu = 1.3, 2.0, 3.0, 0.4
def stats(mu):
    a = [exp(mu * n / Th) * (v * lam) ** n / factorial(n) for n in range(120)]
    Z = sum(a)
    m1 = sum(n * x for n, x in enumerate(a)) / Z
    m2 = sum(n * n * x for n, x in enumerate(a)) / Z
    return Z, m1, m2 - m1 * m1


Z, m1, var = stats(mu)
near(m1, v * lam * exp(mu / Th), 1e-9)
near(var, m1, 1e-9)
near(Th * (stats(mu + 1e-5)[1] - stats(mu - 1e-5)[1]) / 2e-5, var, 1e-6)
near(-Th * log(Z), -Th * v * lam * exp(mu / Th), 1e-9)


# minus mean H for the grand ensemble: (energy - Omega - mu*nu)/Theta, energy = 1.5*nu*Theta
def minus_H(vol):
    nbar = vol * lam * exp(mu / Th)
    Om = -Th * vol * lam * exp(mu / Th)
    return (1.5 * nbar * Th - Om - mu * nbar) / Th


near(minus_H(6.0), 2 * minus_H(3.0), 1e-12)

# 5. Two molecules on a segment of length 2: exchange halves the extension, doubles the density
spec_density = 1 / 4; gen_density = 2 * spec_density
near(spec_density * 4, 1, 0); near(gen_density * 2, 1, 0)
# unlike gases: the factorials do not combine
for nu in (10, 1000):
    nvA = minus_eta_gen(nu, 2.0) - minus_eta_gen(nu, 1.0)
    near(2 * nvA, specific(nu), 1e-6)
print("PASS")
