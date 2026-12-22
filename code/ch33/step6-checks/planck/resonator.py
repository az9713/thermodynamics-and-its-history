"""U <-> u_nu for Planck's resonator. Gaussian units, checked with c = nu0 = 1.
f'' + 2 sigma nu0 f' + (2 pi nu0)^2 f = (3 c^3 sigma / (4 pi^2 nu0)) Z
Claim: U = 3 c^3 J/(32 pi^2 nu0^2), J = one-sided spectrum of Z at nu0; J = 4 pi u/3  =>  U = c^3 u/(8 pi nu0^2)."""
from math import pi, tan, atan, cos, exp

def energy(sigma, S, c=1.0, nu0=1.0, n=200000):
    K = 16 * pi**4 * nu0**3 / (3 * c**3 * sigma)
    L = 4 * pi**2 * nu0 / (3 * c**3 * sigma)
    A = 3 * c**3 * sigma / (4 * pi**2 * nu0)
    g = sigma * nu0 / (2 * pi)                       # half width of the resonance in frequency
    # nu = nu0 + g*tan(th) removes the sharp peak; th from nu = 0 to nu = infinity
    lo, hi = atan(-nu0 / g), pi / 2
    h = (hi - lo) / n
    tot = 0.0
    for i in range(n):
        th = lo + (i + .5) * h
        nu = nu0 + g * tan(th)
        H2 = A * A / ((4 * pi**2 * (nu0**2 - nu**2))**2 + (4 * pi * sigma * nu0 * nu)**2)
        tot += S(nu) * H2 * (K + L * (2 * pi * nu)**2) / 2 * g / cos(th)**2 * h
    return tot

target = 3 / (32 * pi**2)
# flat spectrum: exact for every sigma
for s in (0.5, 0.05, 0.005):
    assert abs(energy(s, lambda nu: 1.0) / target - 1) < 2e-3, (s, energy(s, lambda nu: 1.0) / target)
# curved spectrum with J(nu0) = 1: the error falls with sigma
S = lambda nu: nu**3 * exp(3 * (1 - nu)) if nu < 60 else 0.0
err = [abs(energy(s, S) / target - 1) for s in (0.1, 0.01, 0.001)]
print("relative error for sigma = 0.1, 0.01, 0.001:", err)
assert err[0] > err[1] > err[2] and err[2] < 2e-3
# Planck's chain of factors: J = 32 pi^2 K/(3c), u = 8 pi K/c  =>  J = 4 pi u/3, U = c^2 K/nu^2 = c^3 u/(8 pi nu^2)
c, nu, Kray = 2.9, 1.7, 0.6
J, u = 32 * pi**2 * Kray / (3 * c), 8 * pi * Kray / c
assert abs(J - 4 * pi * u / 3) < 1e-12
U = 3 * c**3 * J / (32 * pi**2 * nu**2)
assert abs(U - c**2 * Kray / nu**2) < 1e-12 and abs(U - c**3 * u / (8 * pi * nu**2)) < 1e-12
print("PASS")
