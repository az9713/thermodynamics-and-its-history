"""Checks: largest Boltzmann term against the total count; the modern derivation; the 1906 ellipse."""
from math import lgamma, log, exp, comb, factorial, pi, sqrt

fails = []


def check(name, ok, value=""):
    print(("ok   " if ok else "FAIL ") + name + " " + str(value))
    if not ok:
        fails.append(name)


lf = lambda n: lgamma(n + 1)


# Sum over occupation numbers w_j of N!/prod w_j! equals binom(N+P-1,P) (Planck 1906, p. 152)
def partitions(p, maxpart, parts):
    if p == 0:
        yield []
        return
    if parts == 0:
        return
    for j in range(min(p, maxpart), 0, -1):
        for rest in partitions(p - j, j, parts - 1):
            yield [j] + rest


def total(n, p):
    s = 0
    for part in partitions(p, p, n):
        d = factorial(n - len(part))
        for j in set(part):
            d *= factorial(part.count(j))
        s += factorial(n) // d
    return s


check("sum of Boltzmann numbers = binom(N+P-1,P)",
      all(total(n, p) == comb(n + p - 1, p) for n in range(1, 8) for p in range(0, 11)))
check("1906 example N=3, P=4 gives 15", total(3, 4) == 15)


# ln(largest term) / ln(J): occupation numbers near the geometric law, adjusted to the two sums
def largest(n, p):
    q = p / (n + p)
    w = []
    j = 1
    left_n, left_p = n, p
    while True:
        m = int(round(n * (1 - q) * q**j))
        if m < 1 or j * m > left_p or m > left_n:
            break
        w.append(m)
        left_n -= m
        left_p -= j * m
        j += 1
    while left_p > 0:  # put the remaining units on single molecules
        k = min(left_p, max(j, 1))
        w.append(1)
        left_n -= 1
        left_p -= k
    assert left_n >= 0
    return lf(n) - lf(left_n) - sum(lf(m) for m in w)


ratios = []
for n in (100, 1000, 30000):
    ratios.append(largest(n, n) / (lf(2 * n - 1) - lf(n) - lf(n - 1)))
check("ln(max term)/ln J rises to 1", ratios[0] < ratios[1] < ratios[2] < 1 and ratios[2] > 0.995,
      ["%.4f" % r for r in ratios])

# Modern derivation: marginal of one resonator in the microcanonical set
for x in (0.3, 2.0):  # x = P/N
    for n in (1000, 100000):
        p = int(x * n)
        mean = sum(j * exp(lf(p - j + n - 2) - lf(p - j) - lf(n - 2) - (lf(n + p - 1) - lf(p) - lf(n - 1)))
                   for j in range(0, min(p, 200) + 1))
        check("mean quanta = P/N, x=%g N=%d" % (x, n), abs(mean - x) < 1e-6 * max(1, x), mean)
    r = exp(lf(p - 1 + n - 2) - lf(p - 1) - (lf(p + n - 2) - lf(p)))  # prob(1)/prob(0)
    check("geometric ratio x/(1+x), x=%g" % x, abs(r - x / (1 + x)) < 1e-4, r)
# canonical check with h nu = 1, kT = 1/b
for b in (0.05, 1.0, 6.0):
    z = sum(exp(-b * j) for j in range(2000))
    u = sum(j * exp(-b * j) for j in range(2000)) / z
    check("canonical U at b=%g" % b, abs(u - 1 / (exp(b) - 1)) < 1e-9 * max(1, u))
# Stirling: binomial log against the entropy form, relative error O(ln N / N)
for n in (10**2, 10**4, 10**6):
    p = 2 * n
    s = (n + p) * log(n + p) - n * log(n) - p * log(p)
    err = s - (lf(n + p - 1) - lf(p) - lf(n - 1))
    check("0 < error < ln N + 2 at N=%d" % n, 0 < err < log(n) + 2, "%.3f" % err)
# classical limit: element to 0 gives U = kT
for e in (1e-1, 1e-3, 1e-5):
    check("e/(exp(e)-1) near 1 - e/2 at e=%g" % e, abs(e / (exp(e) - 1) - (1 - e / 2)) < e * e)
# 1906, p. 155: area of U = K f^2/2 + g^2/(2L) is U/nu with nu = sqrt(K/L)/(2 pi)
U, K, L = 3.7, 11.0, 0.29
nu = sqrt(K / L) / (2 * pi)
check("ellipse area = U/nu", abs(pi * sqrt(2 * U / K) * sqrt(2 * U * L) - U / nu) < 1e-12)

print("PASS" if not fails else "FAILED: %s" % fails)
raise SystemExit(1 if fails else 0)
