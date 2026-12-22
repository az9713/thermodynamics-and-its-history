"""Section 34.1: every formula and number of the text. Ends with PASS."""
from math import exp, pi, sqrt, sin, cos, isclose, isqrt, floor

ok = True
def check(name, good):
    global ok
    ok &= bool(good)
    if not good:
        print("FAIL", name)

def integral(f, a, b, n=20000):             # Simpson
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))

# ratios of specific heats, gamma = 1 + 2/f
check("f=3", round(1 + 2 / 3, 2) == 1.67)
check("f=5", round(1 + 2 / 5, 1) == 1.4)

# Wien's law at 60 mu and 1000 degrees with c2 = 14455
z = 14455 / (60 * 1000)
check("exponent", round(z, 3) == 0.241)
check("limit over value", round(exp(z), 2) == 1.27)
check("value over limit", round(exp(-z), 2) == 0.79)

# harmonic mode: |time mean of (potential - kinetic)| <= E/(omega Theta)
E, om, ph = 2.0, 3.0, 0.4
for Th in (1.0, 17.3, 400.0):
    m = integral(lambda t: E * (cos(om * t + ph) ** 2 - sin(om * t + ph) ** 2), 0, Th) / Th
    check("mode bound", abs(m) <= E / (om * Th) + 1e-9)

# positive whole triples with |m| <= R
def count(R):
    R2 = R * R
    n = 0
    for a in range(1, int(R) + 1):
        for b in range(1, int(R) + 1):
            rest = R2 - a * a - b * b
            if rest >= 1:
                n += isqrt(floor(rest))
    return n

for R in (5, 20, 60, 100, 200):
    N, V = count(R), pi * R**3 / 6
    check("upper bound", N <= V)
    check("lower bound", N >= pi * (R - sqrt(3)) ** 3 / 6)
    check("error bound", V - N <= sqrt(3) * pi * R**2 / 2)
    print(R, N, round(N / V, 3))
check("count 20", count(20) == 3719)
check("count 100", count(100) == 511776)
check("R=20", round(count(20) / (pi * 20**3 / 6), 3) == 0.888)
check("R=100", round(count(100) / (pi * 100**3 / 6), 3) == 0.977)
# shell, h large against 1 and small against R
for R, h, tol in ((200, 20, 0.15),):
    check("shell", abs((count(R + h) - count(R)) / (pi * R * R * h / 2) - 1) < tol)

# theta q^2 dq -> theta lambda^-4 dlambda
theta, l1, l2 = 1.7, 0.8, 1.3
check("change of variable", isclose(integral(lambda q: theta * q * q, 1 / l2, 1 / l1),
                                    integral(lambda l: theta * l**-4, l1, l2), rel_tol=1e-9))
# form of the displacement law
for T, lam in ((2.0, 3.0), (5.0, 0.2)):
    check("T^5 psi(lambda T)", isclose(T * lam**-4, T**5 * (lam * T) ** -4))

# Rayleigh's form with the exponential factor
c1, c2 = 1.4, 2.3
E6 = lambda l: c1 * theta * l**-4 * exp(-c2 / (l * theta))
# total: substitute l = c2/(theta x)
tot = integral(lambda x: E6(c2 / (theta * x)) * c2 / (theta * x * x), 1e-6, 60)
check("total", isclose(tot, 2 * c1 * theta**4 / c2**3, rel_tol=1e-7))
ls = [0.5 + 0.1 * i for i in range(200)]
check("T lambda^-4 only falls", all(a**-4 > b**-4 for a, b in zip(ls, ls[1:])))
lm = c2 / (4 * theta)
check("maximum", E6(lm) > E6(lm * 1.001) and E6(lm) > E6(lm * 0.999))
big = 1e4
check("large lambda", isclose(E6(big) / (c1 * theta * big**-4), 1 - c2 / (big * theta), rel_tol=1e-7))

# (33.421) with U = kappa T: u_lambda ~ T lambda^-4
c, kap = 3.0, 0.9
u_lam = lambda lam, T: 8 * pi * (c / lam) ** 2 / c**3 * kap * T * c / lam**2
check("resonator route", isclose(u_lam(2, 5) / u_lam(1, 5), 2.0**-4) and isclose(u_lam(1, 10) / u_lam(1, 5), 2))

print("PASS" if ok else "FAIL")
