"""Planck comm. 3 eq. (24): phi(t+T) - phi(t) = f(t), T = 2R/c.
Test the two candidate reversed solutions: Boltzmann's (and Planck's of July 1898)
phi_u(t) = -phi(-t) - f(-t), and Planck's of Dec. 1897, phi_u(t) = -phi(-t). f_u(t) = f(-t)."""
from math import sin, cos
T = 2.7
# build any pair obeying (24): choose phi, define f from it
phi = lambda t: sin(1.3 * t) + 0.4 * cos(2.9 * t + .2) + 0.1 * t
f = lambda t: phi(t + T) - phi(t)
fu = lambda t: f(-t)
good = lambda t: -phi(-t) - f(-t)
old = lambda t: -phi(-t)
pts = [-3.1, -0.4, 0.0, 0.9, 2.2, 7.5]
assert max(abs(good(t + T) - good(t) - fu(t)) for t in pts) < 1e-12
assert max(abs(old(t + T) - old(t) - fu(t)) for t in pts) > 0.1
# field near the resonator, F(t,r) = [phi(t-r/c) + f(t-r/c) - phi(t+r/c)]/r  (c = 1)
F = lambda ph, ff, t, r: (ph(t - r) + ff(t - r) - ph(t + r)) / r
assert max(abs(F(good, fu, t, r) - F(phi, f, -t, r)) for t in pts for r in (.3, 1.1)) < 1e-12
print("PASS")
