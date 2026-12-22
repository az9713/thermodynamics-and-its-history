"""Numbers of section 35.4 (one energy for all). Run: python -X utf8 ep354_shell.py"""
from math import cos, exp, lgamma, log, pi, sin, sqrt


def near(value, expected, tol):
    assert abs(value - expected) <= tol, (value, expected)
    return value


def quad(f, a, b, n=20000):
    """Simpson rule; n even."""
    h = (b - a) / n
    s = f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n))
    return s * h / 3


# 1. One square of energy x*Theta against a bath of m squares. E = (m+1)*Theta/2,
#    so the square has the same mean energy Theta/2 as in the canonical law.
def ratio(m, x=3.0):
    E = (m + 1) / 2                      # Theta = 1
    shell = exp(lgamma((m + 1) / 2) - lgamma(0.5) - lgamma(m / 2)) / sqrt(E) * (1 - x / E) ** (m / 2 - 1)
    return shell / (exp(-x) / sqrt(pi))


rs = {m: ratio(m) for m in (10, 100, 1000, 10000)}
print("shell/canonical at 3 Theta:", {m: round(r, 5) for m, r in rs.items()})
near(rs[10], 0.797, 5e-4); near(rs[100], 0.992, 5e-4); near(rs[1000], 0.9992, 5e-5)
# density of the square is normalized
m = 10; E = (m + 1) / 2
dens = lambda u: exp(lgamma((m + 1) / 2) - lgamma(0.5) - lgamma(m / 2)) / sqrt(E) * max(0.0, 1 - u * u / E) ** (m / 2 - 1)
near(quad(dens, -sqrt(E), sqrt(E)), 1.0, 1e-8)
near(quad(lambda u: u * u * dens(u), -sqrt(E), sqrt(E)), 0.5, 1e-8)


# shape factor with E = m*Theta/2: log ratio to exp(-x) is (2x - x^2)/m + O(1/m^2)
def logshape(m, x):
    return (m / 2 - 1) * log(1 - 2 * x / m) + x


for x in (1.0, 3.0):
    near(logshape(10**6, x) * 10**6, 2 * x - x * x, 1e-3)
# the bound used for dominated convergence
for m in (4, 10, 100, 1000):
    for i in range(1, 100):
        x = i / 100 * m / 2
        assert logshape(m, x) - x <= -(1 - 2 / m) * x + 1e-12
# not uniform: x = half of the total energy
far = [exp(logshape(m, m / 4)) for m in (10, 100, 1000)]
print("shape ratio at x = E/2:", ["%.2e" % v for v in far])
assert far[0] > far[1] > far[2] and far[2] < 1e-30

# 2. Toy bath of the test: w2(y) = y^(m/2-1) * (1 + sin(y/ell)/2). Small spread of the whole,
#    but members with near energies disagree. Theta = 1; logs, since the power overflows.
ell = 0.05


def logw2(y, m):
    return (m / 2 - 1) * log(y) + log(1 + 0.5 * sin(y / ell))


def whole(m, Th=1.0):
    """Mean and variance of the energy of the canonical bath."""
    mean, sd = m * Th / 2, Th * sqrt(m / 2)
    lo, hi = max(1e-9, mean - 12 * sd), mean + 14 * sd
    n = 2 * int((hi - lo) / (2 * pi * ell / 40) / 2 + 1)
    h = (hi - lo) / n
    c = logw2(m / 2 - 1, m) - (m / 2 - 1) / Th
    s0 = s1 = s2 = 0.0
    for i in range(n + 1):
        y = lo + i * h
        w = (1 if i in (0, n) else (4 if i % 2 else 2)) * exp(logw2(y, m) - y / Th - c)
        s0 += w; s1 += w * (y - mean); s2 += w * (y - mean) ** 2
    return mean + s1 / s0, s2 / s0 - (s1 / s0) ** 2


for m in (200, 2000):
    mean, var = whole(m)
    mean, var = mean + 0.5, var + 0.5          # the body: one square, mean Theta/2, variance Theta^2/2
    near(sqrt(var) / mean / sqrt(2 / m), 1.0, 3e-3)
    slope = (whole(m, 1.001)[0] - whole(m, 0.999)[0]) / 0.002 + 0.5
    near(sqrt(var) / slope / sqrt(2 / m), 1.0, 5e-3)   # change of modulus, Delta Theta
    print("toy bath m =", m, " spread/mean =", round(sqrt(var) / mean, 5), " sqrt(2/m) =", round(sqrt(2 / m), 5))

m, x = 2000, pi * ell
E0 = 2 * pi * ell * round(m / 2 / (2 * pi * ell))        # sin(E/ell) = 0, E near m*Theta/2
E1 = E0 + pi * ell / 2                                  # sin(E/ell) = 1
r_a, r_b = (exp(logw2(E - x, m) - logw2(E, m) + x) for E in (E0, E1))
print("toy bath, ratio/e^{-x/Theta} at two near total energies:", round(r_a, 4), round(r_b, 4))
near(r_a, 1.0, 1e-3); near(r_b, 1 / 3, 1e-3)


# the canonical whole gives the part the factor e^{-x/Theta} exactly
def mix(x, m=20):
    return quad(lambda E: exp(logw2(E - x, m) - E) if E > x else 0.0, x, x + 80, 40000)


near(mix(0.3) / mix(0.0), exp(-0.3), 1e-9)

# 2b. d(mean potential energy)/d(Theta) = variance / Theta^2 >= 0, checked for U = q^4
def pot(Th, k):
    return (quad(lambda q: q ** (4 * k) * exp(-q ** 4 / Th), -6, 6)
            / quad(lambda q: exp(-q ** 4 / Th), -6, 6))


near((pot(1.001, 1) - pot(0.999, 1)) / 0.002, pot(1.0, 2) - pot(1.0, 1) ** 2, 1e-6)

# 3. Harmonic oscillator H = p^2/2 + a^2 q^2/2: V = 2 pi e/a, mean force -e/a
V = lambda e, a: 2 * pi * e / a
e, a, d = 1.7, 2.3, 1e-6
omega = (V(e + d, a) - V(e - d, a)) / (2 * d)
near(V(e, a) / omega, e, 1e-6)
A_mean = -quad(lambda t: a * (sqrt(2 * e) / a * sin(t)) ** 2, 0, 2 * pi) / (2 * pi)
near(A_mean, -e / a, 1e-9)
de, da = 1e-5, 2e-5
rhs = V(e, a) / omega * (log(V(e + de, a + da)) - log(V(e, a))) - A_mean * da
near(rhs, de, 1e-9)

# 4. Quartic oscillator H = p^2/2 + q^4/4: V/omega = 2 * time mean of the kinetic energy = 4e/3
def area(e, n=20000):
    top = (4 * e) ** 0.25
    f = lambda t: sqrt(max(0.0, 2 * (e - (top * sin(t)) ** 4 / 4))) * top * cos(t)
    return 2 * quad(f, -pi / 2, pi / 2, n)


e, d = 1.3, 1e-4
om4 = (area(e + d) - area(e - d)) / (2 * d)
near(area(e) / om4, 4 * e / 3, 1e-5)
# time mean: q = top sin t, dq/p = dt / sqrt((e/2)(1 + sin^2 t))*const
top = (4 * e) ** 0.25
invp = lambda t: top / sqrt(2 * e * (1 + sin(t) ** 2))
kin = lambda t: e * (1 - sin(t) ** 4)
mean_kin = quad(lambda t: kin(t) * invp(t), -pi / 2, pi / 2) / quad(invp, -pi / 2, pi / 2)
near(2 * mean_kin, 4 * e / 3, 1e-8)


# 5. Canonical mean of V/omega is Theta for V = e + e^2
Th = 0.7
Z = quad(lambda e: (1 + 2 * e) * exp(-e / Th), 0, 60, 60000)
num = quad(lambda e: (e + e * e) / (1 + 2 * e) * (1 + 2 * e) * exp(-e / Th), 0, 60, 60000)
near(num / Z, Th, 1e-8)

# 6. Squares: three temperatures, and -eta_bar - log V at e = m*Theta/2
for m in (1, 2, 3, 6, 20, 2000):
    e = 1.0
    T1 = 2 * e / m
    T2 = "infinite" if m == 2 else round(2 * e / (m - 2), 6)
    print("m =", m, " V/omega =", round(T1, 6), " de/dphi =", T2, " Theta =", round(2 * e / m, 6))


def gap(m, Th=1.0):
    e = m * Th / 2
    logV = m / 2 * log(pi * e) - lgamma(m / 2 + 1)
    minus_eta = m / 2 * (log(pi * Th) + 1)
    return minus_eta - logV


for m in (2, 20, 200, 20000):
    print("m =", m, " -eta - log V =", round(gap(m), 4), " half log(pi m) =", round(0.5 * log(pi * m), 4),
          " -eta/m =", round(m / 2 * (log(pi) + 1) / m, 4))
near(gap(20000), 0.5 * log(pi * 20000), 1e-3)

# 7. Parts of one shell: mean of V1/omega1 equals V/omega
V1 = lambda x: x + x * x; w1 = lambda x: 1 + 2 * x
V2 = lambda x: x ** 2.5; w2b = lambda x: 2.5 * x ** 1.5
E = 2.0
Vw = quad(lambda x: w1(x) * V2(E - x), 0, E)
om = quad(lambda x: w1(x) * w2b(E - x), 0, E)
m1 = quad(lambda x: V1(x) / w1(x) * w1(x) * w2b(E - x), 0, E) / om
m2 = quad(lambda x: w1(x) * V2(E - x), 0, E) / om
near(m1, Vw / om, 1e-7); near(m2, Vw / om, 1e-7)

# 8. Joining two systems with V = e + e^2, each at e = 1
tau = V1(1) / w1(1)
V12 = quad(lambda x: w1(x) * V1(2 - x), 0, 2)
w12 = quad(lambda x: w1(x) * w1(2 - x), 0, 2)
print("separate:", tau, " joined:", V12 / w12, " V12 =", round(V12, 6), " omega12 =", round(w12, 6))
near(V12, 10, 1e-9); near(w12, 46 / 3, 1e-9); near(V12 / w12, 15 / 23, 1e-9); near(tau, 2 / 3, 1e-12)
# a pure power keeps the value, so it is no counterexample
s = 2.5
V12p = quad(lambda x: s * x ** (s - 1) * (2 - x) ** s, 0, 2)
w12p = quad(lambda x: s * s * x ** (s - 1) * (2 - x) ** (s - 1), 0, 2)
near(V12p / w12p, 1 / s, 1e-4)

# 9. Most probable division, squares m1, m2: parts give 2E/(m1+m2-4), the whole 2E/(m1+m2-2)
m1_, m2_, E = 6, 10, 1.0
grid = [i / 100000 for i in range(1, 100000)]
xs = max(grid, key=lambda x: (m1_ / 2 - 1) * log(x) + (m2_ / 2 - 1) * log(E - x))
part = 2 * xs / (m1_ - 2)
near(part, 2 * (E - xs) / (m2_ - 2), 1e-4); near(part, 2 * E / (m1_ + m2_ - 4), 1e-4)
print("parts:", round(part, 6), " whole:", round(2 * E / (m1_ + m2_ - 2), 6))
print("PASS")
