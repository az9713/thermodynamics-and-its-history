"""Section 34.6: every number and identity of the text. Ends with PASS."""
from math import log, exp, pi, sqrt, comb, factorial, lgamma
from itertools import combinations_with_replacement

ok = True
def check(name, cond):
    global ok
    if not cond:
        ok = False
        print("FAIL", name)

def g(x):
    return (1 + x) * log(1 + x) - x * log(x) if x > 0 else 0.0

def S(U, eps, k=1.0):
    return k * g(U / eps)

def d(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)

def d2(f, x, h=1e-4):
    return (f(x + h) - 2 * f(x) + f(x - h)) / h**2

# slope and curvature of S; alpha = -k, beta = eps
for U in (0.3, 1.0, 4.0, 20.0):
    for eps in (0.5, 2.0):
        check("slope", abs(d(lambda u: S(u, eps), U) - log(1 + eps / U) / eps) < 1e-6)
        check("curv", abs(d2(lambda u: S(u, eps), U) + 1 / (U * (eps + U))) < 1e-3)

# law from the slope
for kT in (0.2, 1.0, 7.0):
    U = 1 / (exp(1 / kT) - 1)
    check("law", abs(log(1 + 1 / U) - 1 / kT) < 1e-12)

# y S'(y) -> k : the constant is forced
for a in (0.1, 1.0, 10.0):
    y = 1e7
    check("k forced", abs(y * a * log(1 + 1 / (a * y)) - 1) < 1e-5)

# medium: u = theta^5/(nu^2 c^3) f(theta/nu) is nu^3/c^3 times a function of theta/nu
f = lambda z: exp(-1 / z) * z**-4
th, nu, c = 3.0, 1.7, 2.0
F = lambda z: z**5 * f(z)
check("algebra", abs(th**5 / (nu**2 * c**3) * f(th / nu) - nu**3 / c**3 * F(th / nu)) < 1e-12)

# per wavelength: E = u c / lambda^2
h, k, c = 6.55e-27, 1.346e-16, 3e10
for lam, T in ((5e-5, 1000.0), (5.12e-3, 1500.0)):
    nu = c / lam
    u = 8 * pi * h * nu**3 / c**3 / (exp(h * nu / (k * T)) - 1)
    E = 8 * pi * c * h / lam**5 / (exp(c * h / (k * lam * T)) - 1)
    check("E(lambda)", abs(u * c / lam**2 / E - 1) < 1e-12)

# limits
a, b = 1 / (exp(1) - 1), 5 / (exp(5) - 1)
print("U/kT at x=1, 5:", round(a, 3), round(b, 4), "Wien x e^-x:", round(exp(-1), 3), round(5 * exp(-5), 4))
check("0.582", abs(a - 0.582) < 0.0005)
check("0.0339", abs(b - 0.0339) < 0.00005)
x = 0.1
print("U/kT at x=0.1:", round(x / (exp(x) - 1), 4), "1-x/2:", 1 - x / 2)
check("0.9508", abs(x / (exp(x) - 1) - 0.9508) < 0.0001)
# ratios of the limits to the law
check("ratios", abs(1 / a - 1.72) < 0.005 and abs(exp(-1) / a - 0.63) < 0.005
      and abs(5 * exp(-5) / b - 0.993) < 0.001 and 29 < 1 / b < 30)
# S for small element: S = k(1 + ln(U/eps)) + O(eps/U)
check("small eps", abs(g(1e6) - (1 + log(1e6))) < 1e-6)

# whole-number additive function that is not a logarithm
def Om(n):
    m, p = 0, 2
    while n > 1:
        while n % p == 0:
            n //= p
            m += 1
        p += 1
    return m
for m in range(1, 60):
    for n in range(1, 60):
        check("Omega additive", Om(m * n) == Om(m) + Om(n))
check("not log", Om(2) == Om(3) == 1 and Om(4) == 2 and Om(3) < Om(4) and Om(4) > Om(5))

# area of the ellipse U = K f^2/2 + g^2/(2L), and in the plane (f, f')
sig, nu = 1e-3, 5e12
K = 16 * pi**4 * nu**3 / (3 * c**3 * sig)
L = 4 * pi**2 * nu / (3 * c**3 * sig)
U = 1e-13
area = pi * sqrt(2 * U / K) * sqrt(2 * U * L)
check("area U/nu", abs(area / (U / nu) - 1) < 1e-12)
area2 = pi * sqrt(2 * U / K) * sqrt(2 * U / L)
check("area f fdot", abs(area2 / (3 * c**3 * sig * U / (4 * pi**2 * nu**2)) - 1) < 1e-12)

# mean energy of ring n, uniform in area (area proportional to U)
for n in range(5):
    pts = [n + (i + 0.5) / 1000 for i in range(1000)]
    check("ring mean", abs(sum(pts) / 1000 - (n + 0.5)) < 1e-9)

# 1906 picture: resonator numbers repeated, 3 resonators, 4 elements
strings = list(combinations_with_replacement("123", 4))
check("15 strings", len(strings) == 15 == factorial(6) // (factorial(2) * factorial(4)))

# Stirling factors cancel
N, P = 10, 100
lhs = (N + P) ** (N + P) * exp(-(N + P)) / (N**N * exp(-N) * P**P * exp(-P))
check("cancel", abs(lhs / ((N + P) ** (N + P) / (N**N * P**P)) - 1) < 1e-9)

# repair pass: what N!=N^N leaves out; an element nu*q(U/nu) also gives a function of U/nu
for n in (100, 1000, 10000):
    ratio = exp(lgamma(n + 1) - n * log(n) + n)
    check("left-out factor grows as sqrt N", abs(ratio / sqrt(2 * pi * n) - 1) < 1 / n)
q = lambda y: 1 + y * y
for y in (0.3, 2.0, 7.0):
    a, b = S(y * 1.0, 1.0 * q(y)), S(y * 5.0, 5.0 * q(y))
    check("element nu q(U/nu)", abs(a - b) < 1e-12)

print("PASS" if ok else "FAILED")
