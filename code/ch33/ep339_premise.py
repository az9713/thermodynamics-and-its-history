"""Section 33.9: the 3/5, the general entropy theorem, the n-resonator premise, the open function."""
import random
from datetime import date
from math import pi, sin, cos, log, exp

assert (date(1900, 3, 22) - date(1900, 2, 2)).days == 48 and date(1900, 2, 2).weekday() == 4


def sphere(g, n=20000):
    h = pi / n
    return sum(g((i + .5) * h) * 2 * pi * sin((i + .5) * h) * h for i in range(n))


assert abs(sphere(lambda t: sin(t)**2) - 8 * pi / 3) < 1e-6
assert abs(sphere(lambda t: sin(t)**4) - 32 * pi / 15) < 1e-6

# (33.485) to (33.487): exact dS_t of (33.483) against (3/5) S'' dU DU
a, b, nu, sig, c = 0.4, 2.0, 1.3, 0.01, 3.0
S = lambda x: -x / (a * nu) * log(x / (exp(1) * b * nu))
S1 = lambda x: -log(x / (b * nu)) / (a * nu)
S2 = lambda x: -1 / (a * nu * x)
Lr = lambda K: nu**2 / c**2 * S(c**2 * K / nu**2)        # (33.486)
U0 = 1.7
K0 = nu**2 * U0 / c**2
err = []
for DU in (0.02, -0.02, 0.002, -0.002):
    dt = 1.0
    dU = -2 * sig * nu * DU * dt
    dSt = S1(U0 + DU) * dU + 3 * c**2 * sig / (4 * pi * nu) * dt * sphere(
        lambda t: Lr(K0 + nu**2 / c**2 * sin(t)**2 * DU) - Lr(K0))
    pred = 0.6 * S2(U0) * dU * DU
    assert dSt > 0 and pred > 0
    err.append(abs(dSt / pred - 1))
assert max(err[2:]) < max(err[:2]) / 5 < 3e-3, err

# theorem of part 4: (33.488), (33.489) with random rays and several concave S
random.seed(1)
concave = [(S, S1), (lambda x: log(x), lambda x: 1 / x), (lambda x: x**0.5, lambda x: 0.5 / x**0.5),
           (lambda x: log(1 + x), lambda x: 1 / (1 + x))]
N = 40
h = pi / N
ang = [((i + .5) * h, 2 * pi * sin((i + .5) * h) * h) for i in range(N)]
for f, f1 in concave:
    for _ in range(400):
        U = random.uniform(0.01, 8)
        flux = gain = 0.0
        for t, w in ang:
            x, x1, om = random.uniform(0.01, 8), random.uniform(0.01, 8), random.uniform(0, pi)
            z = x * sin(om)**2 + x1 * cos(om)**2
            x2 = x * cos(om)**2 + x1 * sin(om)**2
            x3 = z * cos(t)**2 + U * sin(t)**2
            assert abs(x2 + x3 - x - x1 - sin(t)**2 * (U - z)) < 1e-12
            br = f(x2) + f(x3) - f(x) - f(x1)
            assert br >= sin(t)**2 * f1(U) * (U - z) - 1e-12
            flux += w * sin(t)**2 * (U - z)
            gain += w * br
        k = 3 * sig * nu / (4 * pi)
        assert f1(U) * (-k * flux) + k * gain >= -1e-12

# (33.490) to (33.492)
al = 0.7
Phi_w = lambda x: al / x            # Planck's solution
Phi_2 = lambda x: al / x**2         # second function
n, U, DU, dU = 10, 1.0, 0.01, -0.001
for Phi in (Phi_w, Phi_2, lambda x: 1 / (x + x * x)):
    Phin = lambda x: Phi(x / n) / n
    assert abs(-(n * dU) * (n * DU) * Phin(n * U) - n * (-dU * DU * Phi(U))) < 1e-15
true2 = n * (-dU * DU * Phi_2(U))
subs2 = -(n * dU) * (n * DU) * Phi_2(n * U)
assert abs(true2 - 1e-4 * al) < 1e-15 and abs(subs2 - 1e-5 * al) < 1e-15
assert abs(-(n * dU) * (n * DU) * Phi_w(n * U) - 1e-4 * al) < 1e-15
assert abs(Phi_2(3.0 / n) / n / Phi_2(3.0) - 10) < 1e-12
# premise: n S(x/n) - S(x) has degree one in x for (33.491), not for S'' = -1/U^2 (S = log)
d = lambda F, x: n * F(x / n) - F(x)
assert abs(d(S, 4.0) - 2 * d(S, 2.0)) < 1e-12
assert abs(d(log, 4.0) - 2 * d(log, 2.0)) > 1
# (33.491) and temperature
al_, be = 0.9, 1.4
Sa = lambda x: -al_ * x * log(be * x)
x, e = 2.0, 1e-4
assert abs((Sa(x + e) - 2 * Sa(x) + Sa(x - e)) / e**2 + al_ / x) < 1e-6
assert abs((Sa(x + e) - Sa(x - e)) / (2 * e) + al_ * log(be * exp(1) * x)) < 1e-6

# part 8: S = Sigma(U/nu) gives U = nu h(nu/T); the entropy of 1899 is one choice
Sig = lambda y: -(y / a) * log(y / (exp(1) * b))
for nu_ in (0.5, 1.3, 4.0):
    for y in (0.3, 1.0, 5.0):
        assert abs(Sig(y) - (-(nu_ * y) / (a * nu_) * log(nu_ * y / (exp(1) * b * nu_)))) < 1e-12
    for T in (0.7, 2.0):
        U = nu_ * b * exp(-a * nu_ / T)                 # h(y) = b exp(-a y)
        assert abs((Sig((U + e * U) / nu_) - Sig((U - e * U) / nu_)) / (2 * e * U) - 1 / T) < 1e-6
print("PASS")
