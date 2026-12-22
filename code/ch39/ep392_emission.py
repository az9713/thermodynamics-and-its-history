"""Numbers and checks for Section 39.2 (Planck's laws of emission of February and July 1911).
Writes no file. The last line is PASS."""
import random
from math import comb, cosh, exp, expm1, factorial, log, pi, sinh

near = lambda a, b, tol: abs(a - b) <= tol * max(abs(b), 1e-300)
coth = lambda y: cosh(y) / sinh(y)

# ---- (39.61): three forms of the mean energy, and the derivative of Planck's entropy (18), in units eps = 1
S = lambda U: (U + 0.5) * log(U + 0.5) - (U - 0.5) * log(U - 0.5)       # S/k as a function of U/eps
for x in (0.01, 0.3, 1.0, 5.0):                                          # x = eps/kT
    U = 0.5 * (exp(x) + 1) / expm1(x)
    assert near(U, 1 / expm1(x) + 0.5, 1e-12) and near(U, 0.5 * coth(x / 2), 1e-12)
    d = 1e-6 * (U - 0.5)
    assert near((S(U + d) - S(U - d)) / (2 * d), x, 1e-5)                # 1/T = dS/dU
# large T: the ratio new/old tends to 1, the difference stays eps/2
for x in (1.0, 0.1, 0.01):
    new, old = 0.5 * coth(x / 2), 1 / expm1(x)
    assert near(new - old, 0.5, 1e-9)
    print("x=%-5g new/old = %.4f  new/kT = %.5f  old/kT = %.4f" % (x, new / old, new * x, old * x))
assert near(0.5 * coth(0.005) * 0.01, 1 + 0.01**2 / 12, 1e-9)            # U = kT(1 + x^2/12 - ...)


# ---- February 1911: exact law of n at phase s (independent survivors with p_j = exp(-X (s + j)))
def law_at_phase(X, s, nmax=60):
    P = [1.0] + [0.0] * nmax
    j = 0
    while True:
        p = exp(-X * (s + j))
        if p < 1e-12:
            return P
        for n in range(nmax, 0, -1):
            P[n] = P[n] * (1 - p) + P[n - 1] * p
        P[0] *= 1 - p
        j += 1


def feb_law(X, m=400, nmax=60):
    tot = [0.0] * (nmax + 1)
    for i in range(m):                                                   # uniform phase, midpoint rule
        for n, v in enumerate(law_at_phase(X, (i + 0.5) / m, nmax)):
            tot[n] += v / m
    return tot


def moments(P):
    mean = sum(n * v for n, v in enumerate(P))
    return mean, sum(n * n * v for n, v in enumerate(P)) - mean**2


fixed = lambda X: 1 / (2 * X)                                            # mean of the variance at fixed phase
between = lambda X: coth(X / 2) / (2 * X) - 1 / X**2                     # variance of the phase mean
total = lambda X: fixed(X) + between(X)
closed2 = lambda m: m + m / expm1(1 / m) - m * m                         # the same with m = mean of n = 1/X
for X in (0.3, 1.0, 3.0):
    mean, var = moments(feb_law(X))
    assert near(mean, 1 / X, 1e-4) and near(var, total(X), 1e-3), (X, mean, var)
    assert near(total(X), closed2(1 / X), 1e-9)
    print("February X=%g: mean %.4f variance %.4f (fixed phase %.4f + between %.4f); counting needs %.4f"
          % (X, mean, var, fixed(X), between(X), (1 / X) * (1 + 1 / X)))
print("February X=1: %.4f + %.4f = %.4f against %.4f" % (fixed(1), between(1), total(1), 2.0))
assert near(fixed(1), 0.5, 1e-12) and abs(between(1) - 0.0820) < 5e-5 and abs(total(1) - 0.5820) < 5e-5
# variance below the mean, hence below mean + mean^2, on a wide range of X
for i in range(-300, 201):
    X = 10 ** (i / 100)
    m = 1 / X
    gap = m * (m - (1 / expm1(X) if X < 700 else 0.0))                   # mean - variance
    assert gap > 0, X
# long waves (large mean): variance -> mean/2 + 1/12 ; short waves: variance/mean -> 1
for m in (10.0, 100.0):
    print("mean %g: variance %.4f ; mean/2 + 1/12 = %.4f ; counting needs %g"
          % (m, closed2(m), m / 2 + 1 / 12, m + m * m))
    assert near(closed2(m), m / 2 + 1 / 12, 1e-4)
assert near(closed2(0.01) / 0.01, 1 - 0.01, 1e-9)                          # count: 1 + 0.01

# independent event-driven run of the law eta*n*dt (not the survivor picture): tau = 1, eta = 1
random.seed(1911)
t, n, m1, m2 = 0.0, 0, 0.0, 0.0
next_wrap, T_END, T0 = 1.0, 200000.0, 50.0
while t < T_END:
    te = t + random.expovariate(n) if n else float("inf")                # memoryless: redraw after each event
    tn = min(te, next_wrap)
    w = max(0.0, min(tn, T_END) - max(t, T0))
    m1 += w * n
    m2 += w * n * n
    t = tn
    if te < next_wrap:
        n -= 1
    else:
        n += 1
        next_wrap += 1.0
mean, var = m1 / (T_END - T0), m2 / (T_END - T0) - (m1 / (T_END - T0)) ** 2
print("event run eta tau=1: mean %.3f variance %.3f" % (mean, var))
assert near(mean, 1.0, 0.01) and near(var, total(1), 0.02)

# the distribution of n at eta tau = 1 against the count with the same mean 1
P = feb_law(1.0)
G = [1 / 2 ** (n + 1) for n in range(len(P))]
H = lambda Q: -sum(q * log(q) for q in Q if q > 1e-300)
print("n      :", list(range(5)))
print("Feb    :", ["%.4f" % v for v in P[:5]])
print("count  :", ["%.4f" % v for v in G[:5]])
print("entropy/k per oscillator: Feb law %.4f ; (18) %.4f" % (H(P), 2 * log(2)))
assert near(H(G), 2 * log(2), 1e-9) and H(P) < 2 * log(2)


# ---- July 1911: time fractions, mean, entropy, temperature (eps = 1, a = 1, so tau = 1)
def july_run(eta, cycles=200000):
    rnd = random.Random(int(eta * 1000))
    time_in, total_t, area = [0] * 200, 0, 0.0
    for _ in range(cycles):
        N = 1
        while rnd.random() >= eta:                                       # passes the level without emission
            N += 1
        for k in range(min(N, 200)):
            time_in[k] += 1
        total_t += N
        area += N * N / 2                                                # integral of U = t over the cycle
    return [c / total_t for c in time_in], area / total_t


for eta in (0.2, 0.5, 0.9):
    frac, Ubar = july_run(eta)
    assert all(abs(frac[n] - eta * (1 - eta) ** n) < 0.004 for n in range(8))
    assert near(Ubar, 1 / eta - 0.5, 0.01)
    b = 1 / eta - 1
    Pj = [eta * (1 - eta) ** n for n in range(600)]
    assert near(sum(n * p for n, p in enumerate(Pj)), b, 1e-9)
    assert near(sum(p * (n + 0.5) for n, p in enumerate(Pj)), 1 / eta - 0.5, 1e-9)
    assert near(Pj[3], b**3 / (1 + b) ** 4, 1e-9)
    assert near(moments(Pj)[1], b * (1 + b), 1e-9)
    assert near(H(Pj), (1 + b) * log(1 + b) - b * log(b), 1e-9)
    x = log(1 + 1 / b)                                                   # 1/T = dS/dU
    assert near(eta, 1 - exp(-x), 1e-12) and near(b, 1 / expm1(x), 1e-12)
    print("July eta=%g: fraction n=0 %.4f (%.4f) ; mean U/eps %.4f (%.4f)" % (eta, frac[0], eta, Ubar, 1 / eta - 0.5))
# the geometric law has the largest entropy at its mean: -sum P ln P <= -sum P ln G = entropy of G
for Q in (P, [0, 1], [0.6, 0, 0, 0.4]):
    m = moments(Q)[0]
    cross = -sum(q * (n * log(m / (1 + m)) - log(1 + m)) for n, q in enumerate(Q))
    assert near(cross, (1 + m) * log(1 + m) - m * log(m), 1e-9) and H(Q) <= cross

# example: x = h nu / kT = 1
x = 1.0
eta = 1 - exp(-x)
print("July at h nu = kT: eta = %.4f, beta = %.4f, mean U = %.4f eps" % (eta, 1 / expm1(x), 1 / expm1(x) + 0.5))

# ---- numbers in the text: the rest h nu/2 at lambda = 51.2 micrometer
h, k, c = 6.55e-27, 1.346e-16, 2.998e10
nu = c / 51.2e-4
eps = h * nu
print("lambda 51.2 um: nu = %.3e /s, eps = %.3e erg, h nu/k = %.1f K, h nu/(2k) = %.1f K" % (nu, eps, eps / k, eps / 2 / k))
x = eps / (k * 300)
print("at 300 K: x = %.4f ; old mean/kT = %.3f ; with rest /kT = %.3f ; rest/kT = %.3f"
      % (x, x / expm1(x), x / expm1(x) + x / 2, x / 2))
print("PASS")
