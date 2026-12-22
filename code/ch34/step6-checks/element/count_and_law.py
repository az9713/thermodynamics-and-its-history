"""Checks for Planck 1900/1901: the count, Stirling, the entropy, the maximum, the constants."""
from math import comb, lgamma, log, exp, pi

fails = []


def check(name, ok, value=""):
    print(("ok   " if ok else "FAIL ") + name + " " + str(value))
    if not ok:
        fails.append(name)


# The example table of Verh. p. 240 and Annalen p. 557
row = [7, 38, 11, 0, 9, 2, 20, 4, 4, 5]
check("example N=10, P=100", len(row) == 10 and sum(row) == 100)


# [p240-b]: brute force count of weak compositions
def count(n, p):
    if n == 1:
        return 1
    return sum(count(n - 1, p - j) for j in range(p + 1))


check("(N+P-1)!/((N-1)!P!) by enumeration",
      all(count(n, p) == comb(n + p - 1, p) for n in range(1, 7) for p in range(0, 8)))
# Boltzmann p. 391: J = binom(lambda+n-1, lambda), same number with n=N, lambda=P
check("Boltzmann J for n=lambda=7", comb(13, 7) == 1716)


# [p240-c]: error of the short Stirling form, per resonator
def exact(n, p):
    return lgamma(n + p) - lgamma(n) - lgamma(p + 1)


def short(n, p):
    return (n + p) * log(n + p) - n * log(n) - p * log(p)


rel = [(short(n, 3 * n) - exact(n, 3 * n)) / exact(n, 3 * n) for n in (10, 1000, 100000, 10**7)]
check("relative error of ln R falls to 0", all(a > b > 0 for a, b in zip(rel, rel[1:])) and rel[-1] < 1e-6,
      ["%.2e" % r for r in rel])
ratio10 = exp(short(10, 100) - exact(10, 100))
check("N=10,P=100: short form is larger than R by this factor", ratio10 > 1, "%.3g" % ratio10)

# (6) -> (11): dS/dU of S, with k = h nu = 1
S = lambda u: (1 + u) * log(1 + u) - u * log(u)
for u in (0.01, 1.0, 37.0):
    d = 1e-6 * u
    num = (S(u + d) - S(u - d)) / (2 * d)
    check("dS/dU = log(1+1/U) at U=%g" % u, abs(num - log(1 + 1 / u)) < 1e-6 * max(1, abs(num)))
    check("U(theta) inverts it", abs(1 / (exp(num) - 1) - u) < 1e-4 * u)

# the unprinted maximum of 14 December: two classes, grid search against the closed form
N1, N2, e1, e2, E0 = 400, 900, 1.0, 2.5, 1000.0
f = lambda E1: N1 * S(E1 / (N1 * e1)) + N2 * S((E0 - E1) / (N2 * e2))
grid = [E0 * i / 100000 for i in range(1, 100000)]
best = max(grid, key=f)
beta1 = log(1 + N1 * e1 / best) / e1
beta2 = log(1 + N2 * e2 / (E0 - best)) / e2
check("maximum gives a common 1/theta", abs(beta1 - beta2) / beta1 < 1e-3, (beta1, beta2))

# Annalen pp. 562-563
u1 = 4 * 7.31e5 / (3e10 * (373**4 - 273**4))
check("u(theta=1) = 7.061e-15", abs(u1 / 7.061e-15 - 1) < 2e-4, "%.5e" % u1)
zeta4 = pi**4 / 90
check("sum 1/n^4 = 1.0823", abs(zeta4 - 1.0823) < 5e-5, zeta4)
c = 3e10
k4h3 = 7.061e-15 * c**3 / (48 * pi * 1.0823)
check("k^4/h^3 = 1.1682e15", abs(k4h3 / 1.1682e15 - 1) < 2e-4, "%.5e" % k4h3)
# Wien root
x = 5.0
for _ in range(60):
    x = 5 * (1 - exp(-x))
check("root 4.9651", abs(x - 4.9651) < 5e-5, x)
hk = 4.9651 * 0.294 / c
check("h/k = 4.866e-11", abs(hk / 4.866e-11 - 1) < 2e-4, "%.5e" % hk)
h = 1.1682e15 * 4.866e-11**4
k = h / 4.866e-11
check("h = 6.55e-27", abs(h - 6.55e-27) < 0.005e-27, "%.5e" % h)
check("k = 1.346e-16", abs(k - 1.346e-16) < 0.0005e-16, "%.5e" % k)

# modern values (SI 2019 exact constants, not from the source), in erg units
hm, km = 6.62607015e-27, 1.380649e-16
print("info: h(1900)/h(modern)-1 = %.2f %%, k: %.2f %%" % (100 * (6.55e-27 / hm - 1), 100 * (1.346e-16 / km - 1)))

print("PASS" if not fails else "FAILED: %s" % fails)
raise SystemExit(1 if fails else 0)
