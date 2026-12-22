"""Checks of Lorentz's report of 1911 (p. 25-39). Units c = hbar = k = 1 where possible."""
from math import pi, exp, expm1, atan


def integ(f, a, b, n=200000):
    # midpoint rule
    h = (b - a) / n
    return h * sum(f(a + (i + 0.5) * h) for i in range(n))


# p. 39: ratio of the two integrals 0.168, result 0.315 kT
num = integ(lambda x: x**4 * exp(-2 * x) / (-expm1(-x))**2, 0, 60)
den = integ(lambda x: x**3 * exp(-x) / (-expm1(-x)), 0, 60)
ratio = num / den
assert abs(ratio - 0.168) < 0.0005
assert abs(15 / 8 * ratio - 0.315) < 0.001
assert abs(1.5 / (15 / 8 * ratio) - 4.76) < 0.02  # "presque 5 fois trop petit"

# eq. (27): int_0^inf sin^2(2 pi R/lambda) dlambda = pi^2 R (R = 1), x = 2 pi/lambda
X = 2000.0
I = 2 * pi * (integ(lambda x: (__import__("math").sin(x) / x)**2, 0, X, 2000000) + 0.5 / X)
assert abs(I - pi**2) < 1e-3

# Thomson scatterer: particle part + wave part of the momentum noise equals 2kT * resistance,
# at each frequency, for Planck's u (T = 1). Common factor sigma/c left out.
for w in (0.05, 0.5, 1.0, 3.0, 8.0, 20.0):
    u = lambda w: w**3 / (pi**2 * expm1(w))
    d = 1e-6 * w
    R = u(w) - w * (u(w + d) - u(w - d)) / (2 * d) / 3
    D = 2 / 3 * (w * u(w) + pi**2 * u(w)**2 / w**2)
    assert abs(D / (2 * R) - 1) < 1e-6, (w, D / (2 * R))

# Lorentz's (39) against the wave part: (R^2/2) int lambda^4 F^2 dlambda, not 5/2.
# F = u(w) w^2/(2 pi), lambda = 2 pi/w, sigma = 6 pi R^2.
w = 1.7
uw = 0.9
F = uw * w**2 / (2 * pi)
lam = 2 * pi / w
wave_per_dw = (2 * 6 * pi / 3) * pi**2 * uw**2 / w**2
lorentz_form_per_dw = lam**4 * F**2 * (2 * pi / w**2)  # lambda^4 F^2 |dlambda/dw|
assert abs(wave_per_dw / lorentz_form_per_dw - 0.5) < 1e-12  # so coefficient 1/2, printed 5/2

# consequences: corrected (45) and (41)
corrected45 = 15 / 8 / 5 * ratio
assert abs(corrected45 - 0.063) < 0.001
assert abs(15 / 8 / 5 - 3 / 8) < 1e-15

# Langevin, p. 43: int_0^inf dx/(1+x^2) = pi/2 -> kT/2
assert abs((atan(1e12)) - pi / 2) < 1e-9
print("ratio", ratio, "15/8*ratio", 15 / 8 * ratio, "corrected", corrected45)
print("PASS")
