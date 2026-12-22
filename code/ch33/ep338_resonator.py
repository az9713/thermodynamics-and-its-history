"""Section 33.8: relation U <-> u_nu (integrals, limit, balance), entropy, Wien law, constants."""
from datetime import date
from math import pi, sqrt, exp, log, atan, tan, cos, sin

assert (date(1899, 5, 18) - date(1899, 4, 27)).days == 21
c, nu0 = 1.0, 1.0


def consts(s, nu=nu0):
    K = 16 * pi**4 * nu**3 / (3 * c**3 * s)
    L = 4 * pi**2 * nu / (3 * c**3 * s)
    A = 3 * c**3 * s / (4 * pi**2 * nu)
    assert abs(L * A - 1) < 1e-12 and abs(K / L - (2 * pi * nu)**2) < 1e-9
    return K, L, A


def integ(fun, a, b, n=100000):
    """integral over (0, inf) with x = a + (b/2) tan(th), which removes a sharp peak at a"""
    lo, hi = atan(-2 * a / b), pi / 2
    h = (hi - lo) / n
    tot = 0.0
    for i in range(n):
        th = lo + (i + .5) * h
        tot += fun(a + b / 2 * tan(th)) * b / 2 / cos(th)**2 * h
    return tot


# (33.428) lemma
for a, b in ((1.0, 0.1), (2.3, 1.7), (0.5, 0.02)):
    D = lambda x: (a * a - x * x)**2 + b * b * x * x
    assert abs(integ(lambda x: x * x / D(x), a, b) / (pi / (2 * b)) - 1) < 1e-3
    assert abs(integ(lambda x: 1 / D(x), a, b) / (pi / (2 * a * a * b)) - 1) < 1e-3


def energy(s, S):
    """first form of (33.427)"""
    K, L, A = consts(s)

    def f(nu):
        H2 = A * A / ((4 * pi**2 * (nu0**2 - nu**2))**2 + (4 * pi * s * nu0 * nu)**2)
        return S(nu) * H2 * (K + L * (2 * pi * nu)**2) / 2
    return integ(f, nu0, s * nu0 / pi)


target = 3 * c**3 / (32 * pi**2 * nu0**2)
for s in (0.5, 0.05, 0.005):                       # flat spectrum: exact
    assert abs(energy(s, lambda x: 1.0) / target - 1) < 2e-3
    b0 = s * nu0 / pi
    w = lambda x: b0 / pi * (nu0**2 + x * x) / ((nu0**2 - x * x)**2 + b0**2 * x * x)
    assert abs(integ(w, nu0, b0) - 1) < 2e-3
    for S in (lambda x: exp(-x),):                  # second form of (33.427) equals the first
        assert abs(energy(s, S) / (target * integ(lambda x: S(x) * w(x), nu0, b0)) - 1) < 1e-6
S = lambda x: x**3 * exp(3 * (1 - x)) if x < 60 else 0.0      # S(nu0) = 1
err = [abs(energy(s, S) / target - 1) for s in (0.1, 0.01, 0.001)]
assert err[0] > err[1] > err[2] and err[2] < 2e-3, err

# (33.425): J = 32 pi^2 K/(3c) = 4 pi u/3, U = c^2 K/nu^2 = c^3 u/(8 pi nu^2)
cc, nu, Kr = 2.9, 1.7, 0.6
J, u = 32 * pi**2 * Kr / (3 * cc), 8 * pi * Kr / cc
assert abs(J - 4 * pi * u / 3) < 1e-12
U = 3 * cc**3 * J / (32 * pi**2 * nu**2)
assert abs(U - cc**2 * Kr / nu**2) < 1e-12 and abs(U - cc**3 * u / (8 * pi * nu**2)) < 1e-12
# integral of sin^2 over the sphere
N = 20000
assert abs(sum(2 * pi * sin((i + .5) * pi / N)**3 * pi / N for i in range(N)) - 8 * pi / 3) < 1e-6

# (33.429) and (33.424): covariance equations of the white-noise model, slowly varying J
for s in (0.02, 0.005):
    K, L, A = consts(s)
    beta, om = s * nu0, 2 * pi * nu0
    Jt = lambda t: 1 + 0.5 * sin(0.3 * s * t)

    def rhs(t, y):
        m, n, p, V = y
        U = L * (om**2 * m + p) / 2
        return (2 * n, p - 2 * beta * n - om**2 * m, -4 * beta * p - 2 * om**2 * n + A * A * Jt(t) / 2,
                3 * c**3 * s * Jt(t) / (16 * pi**2 * nu0) - 2 * beta * V)
    y, t, h, worst, end = [0, 0, 0, 0], 0.0, 0.01, 0.0, 3 / beta
    while t < end:
        k1 = rhs(t, y)
        k2 = rhs(t + h / 2, [a + h / 2 * b for a, b in zip(y, k1)])
        k3 = rhs(t + h / 2, [a + h / 2 * b for a, b in zip(y, k2)])
        k4 = rhs(t + h, [a + h * b for a, b in zip(y, k3)])
        y = [a + h / 6 * (p + 2 * q + 2 * r + w) for a, p, q, r, w in zip(y, k1, k2, k3, k4)]
        t += h
        if t > 0.5 / beta:
            worst = max(worst, abs(L * (om**2 * y[0] + y[2]) / 2 / y[3] - 1))
    assert worst < 2 * s, (s, worst)

# (33.430) to (33.432): entropy, slope, equilibrium
a, b, nu, T = 0.7, 1.9, 1.3, 2.1
Se = lambda U: -U / (a * nu) * log(U / (exp(1) * b * nu))
dS = lambda U: -log(U / (b * nu)) / (a * nu)
for U in (0.2, 1.0, 3.0):
    assert abs((Se(U + 1e-6) - Se(U - 1e-6)) / 2e-6 - dS(U)) < 1e-6
U = b * nu * exp(-a * nu / T)
assert abs(dS(U) - 1 / T) < 1e-12 and abs(Se(U) - b * (nu / T + 1 / a) * exp(-a * nu / T)) < 1e-12
# ray entropy (43) equals (nu^2/c^2) S(U)
Kray = nu**2 * U / cc**2
assert abs(-Kray / (a * nu) * log(cc**2 * Kray / (exp(1) * b * nu**3)) - nu**2 / cc**2 * Se(U)) < 1e-12
# (33.431)
for U, V in ((0.2, 1.0), (3.0, 0.4), (1.0, 1.0)):
    s, n = 0.03, 5.0
    Udot = 2 * s * nu * (V - U)
    rate = n * Udot * (dS(U) - dS(V))
    assert abs(rate - 2 * s * n / a * (V - U) * log(V / U)) < 1e-12 and rate >= -1e-15

# (33.434): integrals of u_nu and of the entropy
N = 200000
top = 60 * T / a
h = top / N
u = s_ = 0.0
for i in range(N):
    x = (i + .5) * h
    e = exp(-a * x / T)
    u += 8 * pi * b * x**3 / cc**3 * e * h
    s_ += 8 * pi / cc * b * x * x / cc**2 * (x / T + 1 / a) * e * h
assert abs(u / (48 * pi * b * T**4 / (cc**3 * a**4)) - 1) < 1e-6
assert abs(s_ / (64 * pi * b * T**3 / (cc**3 * a**4)) - 1) < 1e-6
assert abs(s_ / (4 * u / (3 * T)) - 1) < 1e-6

# (33.436), (33.437) and the other values of c_2
cl = 3e10
ratio = 0.01763 * 419e5 * cl**2 / (12 * pi * (373**4 - 273**4))
assert round(ratio / 1e15, 3) == 1.278
av = 1.4455 / cl
bv = ratio * av**4
assert round(av * 1e10, 4) == 0.4818
assert abs(bv / 6.8867e-27 - 1) < 1e-4 and round((bv / 6.885e-27 - 1) * 1e4, 1) == 2.5, (bv / 6.885e-27 - 1) * 1e4
b_of = lambda c2: ratio * (c2 * 1e-4 / cl)**4
assert abs(b_of(14395) / 6.773e-27 - 1) < 2e-4 and abs(b_of(14955) / 7.890e-27 - 1) < 2e-4
assert round(1.4395 / cl * 1e10, 4) == 0.4798
assert round(400 * 40 / 14455, 1) == 1.1
f, a_, b_ = 6.685e-8, 0.4818e-10, 6.885e-27
units = (sqrt(b_ * f / cl**3), sqrt(b_ * cl / f), sqrt(b_ * f / cl**5), a_ * sqrt(cl**5 / (b_ * f)))
for got, printed in zip(units, (4.13e-33, 5.56e-5, 1.38e-43, 3.50e32)):
    assert abs(got / printed - 1) < 4e-3, (got, printed)
# present values (SI exact h, k)
h_, k_ = 6.62607015e-34, 1.380649e-23
assert round(100 * (6.885e-34 / h_ - 1), 1) == 3.9 and round(100 * (0.4818e-10 / (h_ / k_) - 1), 1) == 0.4
print("PASS")
