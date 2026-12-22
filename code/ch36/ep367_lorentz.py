"""Numbers and checks of section 36.7: Lorentz in Rome, Lummer and Pringsheim, the correction of 1908."""
from math import pi, exp, sqrt, log, isqrt
import mpmath as mp
import sympy as sp

mp.mp.dps = 30

# Lorentz's (15): lambda = 2/sqrt(u^2/f^2 + v^2/g^2 + w^2/h^2). Count positive triples with lambda >= lam.
f, g, h, lam = 1.0, 1.5, 2.0, 0.02
top = 2 / lam
count = 0
for u in range(1, int(top * f) + 1):
    for v in range(1, int(top * g) + 1):
        rest = top ** 2 - (u / f) ** 2 - (v / g) ** 2
        if rest > 0:
            count += int(h * sqrt(rest))
lead = 4 * pi * f * g * h / (3 * lam ** 3)
assert 0.96 < count / lead < 1
print("triples", count, "leading term", round(lead))

# (16): 4 pi / lam^4 triples, two coordinates each, mean energy alpha T/3 each, doubled for the magnetic half
L, T, k = sp.symbols("L T k", positive=True)
assert sp.simplify(sp.diff(4 * sp.pi / (3 * L ** 3), L) + 4 * sp.pi / L ** 4) == 0
alpha = sp.Rational(3, 2) * k
F = 4 * sp.pi / L ** 4 * 2 * (alpha * T / 3) * 2
assert sp.simplify(F - 16 * sp.pi * alpha * T / (3 * L ** 4)) == 0 and sp.simplify(F - 8 * sp.pi * k * T / L ** 4) == 0

# mean of a q^2 with weight exp(-a q^2/Theta) is Theta/2
for a, th in ((0.3, 2.0), (5.0, 0.7)):
    w = lambda q: mp.exp(-a * q * q / th)
    mean = mp.quad(lambda q: a * q * q * w(q), [-mp.inf, 0, mp.inf]) / mp.quad(w, [-mp.inf, 0, mp.inf])
    assert abs(mean - th / 2) < 1e-20

# energy of the waves longer than lam0 at fixed T
l0 = sp.symbols("l0", positive=True)
above = sp.integrate(8 * sp.pi * k * T / L ** 4, (L, l0, sp.oo))
assert sp.simplify(above - 8 * sp.pi * k * T / (3 * l0 ** 3)) == 0

# (36.363): fixed total energy E, waves longer than lam1, matter with s squared terms
E, s_, V, lam1 = 1.0, 1e6, 1.0, 1e-4
for lam0 in (1e-5, 1e-6, 1e-7):
    N = 8 * pi * V / (3 * lam0 ** 3)
    kt = E / (s_ / 2 + N)
    longer = 8 * pi * V * kt / (3 * lam1 ** 3)
    print("lam0", lam0, "kT", kt, "energy longer than lam1", longer, "field", N * kt)
assert longer < 1e-8 and abs(N * kt - E) < 1e-9
assert 8 * pi / (3 * 1e-7 ** 3) / (8 * pi / (3 * 1e-6 ** 3)) > 999   # at fixed T the energy grows without limit

# pages 162-163: x = sqrt(a^2 + b^2 t^2) has x'' = a^2 b^2 / x^3
t, a, b = sp.symbols("t a b", positive=True)
x = sp.sqrt(a * a + b * b * t * t)
assert sp.simplify(sp.diff(x, t, 2) - a * a * b * b / x ** 3) == 0
av, bv = mp.mpf("1.3"), mp.mpf("0.8")
for n in (2, 6):
    num = mp.quadosc(lambda s: mp.cos(n * s) / (av ** 2 + bv ** 2 * s ** 2) ** 1.5, [0, mp.inf], omega=n)
    closed = n / (av * bv ** 2) * mp.besselk(1, n * av / bv)
    assert abs(num / closed - 1) < 1e-8


def printed(n):
    return 1 / (av * bv ** 2) * mp.sqrt(mp.pi * bv * n / (2 * av)) * mp.exp(-av * n / bv)


exact = lambda n: n / (av * bv ** 2) * mp.besselk(1, n * av / bv)
assert abs(exact(200) / printed(200) - 1) < 0.002

# page 160: for long waves e^(ch/k lam T) - 1 is near ch/(k lam T) = 3ch/(2 alpha lam T)
c, hh = sp.symbols("c hh", positive=True)
assert sp.simplify(3 * c * hh / (2 * alpha * L * T) - c * hh / (k * L * T)) == 0

# printed numbers
assert abs(1700 / 300 - 5.67) < 0.005 and abs(1600 / 300 - 5.33) < 0.005
assert 50 * 300 / 2000 == 7.5
assert (15 / 0.5) ** 4 == 810000
ratio = 0.1 * 288 / 1473
assert abs(288 / 1473 - 0.1955) < 0.0001 and abs(1 / ratio - 51.1) < 0.05
assert 15 + 273 == 288 and 1200 + 273 == 1473

# Planck's law at 0.5 micron, 300 and 1700 degrees; constants (34.361), c = 3e10
hP, kB, cl = 6.55e-27, 1.346e-16, 3e10
x300, x1700 = (hP * cl / (5e-5 * kB * temp) for temp in (300, 1700))
pl = (exp(x1700) - 1) / (exp(x300) - 1)
assert round(x300) == 97 and round(x1700, 1) == 17.2 and round(x300 - x1700) == 80
assert 1e-35 < pl < 2.5e-35 and round(300 / 1700, 2) == 0.18 and round(1473 / 288, 2) == 5.11
print("Planck ratio 300/1700 at 0.5 micron", pl, "equal shares", 300 / 1700)

# the same ratio with the constants of today, as in Fig. 36.32
h0, k0, c0 = 6.62607015e-34, 1.380649e-23, 2.99792458e8
y300, y1700 = (h0 * c0 / (0.5e-6 * k0 * temp) for temp in (300, 1700))
today = (exp(y1700) - 1) / (exp(y300) - 1)
assert 4.5e-35 < today < 5.5e-35
print("with the constants of today", today)
print("PASS")
