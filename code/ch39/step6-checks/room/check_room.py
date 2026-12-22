"""Arithmetic checks for ch39 task room. Writes no files. Last line PASS."""
from math import pi, sqrt, exp, cosh, sinh

# Onnes p. 308: E_T = b/(exp(b/T)-1); the printed W ratio is sqrt(273 E273)/sqrt(T E_T)
E = lambda T: 30.0 / (exp(30.0 / T) - 1.0)   # b = 30 (Comm. 120b, search extract only)
printed = lambda T: sqrt(273 * E(273)) / sqrt(T * E(T))
assert printed(2) > printed(4.25) > printed(20) > 1      # grows as T -> 0: upside down
assert 1 / printed(3) < 1 / printed(4.25) < 1 / printed(20) < 1

# Comm. 124c, p. 820: ohm values against the report's ratios
assert abs(1e-5 / 60 - 1.667e-7) < 1e-9 and 1e-5 / 60 < 1e-6
assert abs(0.115 / 60 - 0.0019) < 5e-5
assert abs(0.40 / 0.002 - 200) < 1e-9                            # scale fig 14 / fig 11

# Langevin p. 395 series
for a in (0.05, 0.1):
    exact = cosh(a) / sinh(a) - 1 / a
    assert abs(exact - (a / 3 - a**3 / 45)) < a**5
# p. 404
I0 = 7e23 * 1.77e7 * 6.5e-27 / (8 * pi) / 3
assert abs(I0 - 1068) < 1 and abs(1080 / I0 - 1.011) < 0.002
assert abs(1123.5 / I0 - 1.052) < 0.002
assert abs(12410 / 11 - 1128.2) < 0.1 and abs(3381 / 3 - 1127.0) < 0.1
assert abs(9018 / 1123.5 - 8.03) < 0.01 and abs(10140 / 1123.5 - 9.03) < 0.01
# Wien against Langevin, n = 1: energy element against action element
assert abs((1 / pi) / (1 / (12 * pi)) - 12) < 1e-9

# Sommerfeld pp. 327-328
h, c, beta = 6.55e-27, 3e10, 0.4
e2 = 4 * pi * (4.7e-10) ** 2
f = beta**2 / sqrt(1 - beta**2)
r = e2 * f / (9 * h * c)
assert abs(r - 2.7e-4) < 0.1e-4                                  # (14)
h_exp = e2 * f * 6e3 / (9 * c)
assert abs(h_exp - 10.6e-27) < 0.3e-27                           # (15)
assert abs(h_exp / h - 1.63) < 0.03
# (12): int (m/2) v'^2 dt over uniform stop = E_k tau/3
N = 100000
assert abs(sum((1 - (i + .5) / N) ** 2 for i in range(N)) / N - 1 / 3) < 1e-6

# p. 329: h/4 in place of h/2pi divides (14) by pi/2 and reaches the measured 1,7.10^-4
assert abs(r / (pi / 2) - 1.72e-4) < 0.05e-4 and abs(r / (pi / 2) - 1 / 6e3) < 0.1e-4
print("PASS")
