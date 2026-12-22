"""Section 33.7: dates, reversal identities, field at the center, mirror condition, return, ringing resonator."""
from datetime import date
from math import sin, cos, exp, pi, sqrt

# ---- dates of the notes
d = [date(1897, 2, 4), date(1897, 6, 17), date(1897, 7, 8), date(1897, 11, 18),
     date(1897, 12, 16), date(1898, 3, 3), date(1898, 7, 7)]
assert [(b - a).days for a, b in zip(d, d[1:])] == [133, 21, 133, 28, 77, 126]
assert (d[-1] - d[0]).days == 518

c, K, L, tau = 1.3, 2.0, 0.7, 2.6


def D(g, t, n, h=1e-2):
    """central finite differences of order 1..3"""
    if n == 0:
        return g(t)
    if n == 1:
        return (g(t - 2 * h) - 8 * g(t - h) + 8 * g(t + h) - g(t + 2 * h)) / (12 * h)
    if n == 2:
        return (g(t + h) - 2 * g(t) + g(t - h)) / h**2
    return (g(t + 2 * h) - 2 * g(t + h) + 2 * g(t - h) - g(t - 2 * h)) / (2 * h**3)


phi = lambda t: sin(1.3 * t) + 0.4 * cos(2.9 * t + .2) + 0.1 * t
f = lambda t: phi(t + tau) - phi(t)          # (33.366)
lhs = lambda g, t: K * g(t) + L * D(g, t, 2) - 2 / (3 * c**3) * D(g, t, 3)
res = lambda g, p, t: lhs(g, t) - 4 / (3 * c**3) * D(p, t, 3)   # residual of (33.368)
fu = lambda t: f(-t)
boltz = lambda t: -phi(-t) - f(-t)           # (33.369)
planck = lambda t: -phi(-t)
pts = [-3.1, -0.4, 0.0, 0.9, 2.2]
for t in pts:
    assert abs(boltz(t + tau) - boltz(t) - fu(t)) < 1e-12
    # residual of the reversed pair equals residual of the original at -t (so zero stays zero)
    assert abs(res(fu, boltz, t) - res(f, phi, -t)) < 1e-6
    # Planck's pair leaves 4 f'''(-t)/(3c^3)
    assert abs(res(fu, planck, t) - res(f, phi, -t) - 4 / (3 * c**3) * D(f, -t, 3)) < 1e-6
assert max(abs(planck(t + tau) - planck(t) - fu(t)) for t in pts) > 0.1

# reversed field equals F(-t, r)
F = lambda p, g, t, r: (p(t - r / c) + g(t - r / c) - p(t + r / c)) / r
assert max(abs(F(boltz, fu, t, r) - F(phi, f, -t, r)) for t in pts for r in (.3, 1.1)) < 1e-12

# (33.364): the reversed primary wave stays finite as r -> 0
g = lambda s: f(-s)
for t in pts:
    for r in (1e-3, 1e-5):
        v = (g(t + r / c) - g(t - r / c)) / r
        assert abs(v - 2 * D(g, t, 1) / c) < 1e-4


# ---- field E = grad dF/dz - z F_tt/c^2 from a function F(r,t)
def E_vec(F, x, z, t, h=2e-3):
    P = lambda x, z: F(sqrt(x * x + z * z), t)
    Ex = (P(x + h, z + h) - P(x + h, z - h) - P(x - h, z + h) + P(x - h, z - h)) / (4 * h * h)
    r = sqrt(x * x + z * z)
    Ez = (P(x, z + h) - 2 * P(x, z) + P(x, z - h)) / h**2 - D(lambda s: F(r, s), t, 2) / c**2
    return Ex, Ez


prim = lambda r, t: (phi(t - r / c) - phi(t + r / c)) / r
# (33.367) field at the center: average of two points near the center
for t in (0.3, 1.7):
    Ez = E_vec(prim, 0.02, 0.015, t)[1]
    assert abs(Ez - 4 / (3 * c**3) * D(phi, t, 3)) < 3e-2, (Ez, 4 / (3 * c**3) * D(phi, t, 3))

# the two waves in g: a primary wave with phi = -g, field -4 g'''/(3 c^3) at the center
diff = lambda r, t: (g(t + r / c) - g(t - r / c)) / r
for t in (0.3, 1.7):
    Ez = E_vec(diff, 0.02, 0.015, t)[1]
    assert abs(Ez + 4 / (3 * c**3) * D(g, t, 3)) < 3e-2, (Ez, D(g, t, 3))

# (33.370): the modes above N, with less than eps^2/8, add less than eps^2/2
assert 4 / 8 == 1 / 2

# E_theta = sin th (F_tt/c^2 - F_r/r)
for r, th, t in ((1.4, 0.7, 0.3), (2.2, 2.0, 1.1)):
    x, z = r * sin(th), r * cos(th)
    Ex, Ez = E_vec(prim, x, z, t)
    Et = Ex * cos(th) - Ez * sin(th)
    formula = sin(th) * (D(lambda s: prim(r, s), t, 2) / c**2 - D(lambda q: prim(q, t), r, 1) / r)
    assert abs(Et - formula) < 1e-3, (Et, formula)

# mirror condition: size of the dropped term relative to the kept one, outgoing wave
lam, R = 1.0, 500.0
om = 2 * pi * c / lam
w = lambda r, t: cos(om * (t - r / c)) / r
num = max(abs((c**2 / R) * D(lambda r: w(r, t), R, 1, 1e-3)) for t in [i * 0.05 for i in range(40)])
den = max(abs(D(lambda s: w(R, s), t, 2, 1e-3)) for t in [i * 0.05 for i in range(40)])
assert abs(num / den - lam / (2 * pi * R)) < 0.05 * lam / (2 * pi * R)

# ---- (33.370) return: three incommensurate modes plus one static mode
om_k = [0.0, 1.0, sqrt(2), sqrt(3)]
z0 = [0.5, 1.0, 0.7, 0.4]
dist2 = lambda t: sum(a * a * abs(complex(cos(w_ * t) - 1, -sin(w_ * t)))**2 for a, w_ in zip(z0, om_k))
eps = 0.2
# search near multiples of the first period, after T0 = 100
n = int(100 / (2 * pi)) + 1
while dist2(2 * pi * n) >= eps**2:
    n += 1
    assert n < 10**6
assert 2 * pi * n > 100

# ---- ringing resonator and its reverse, (33.372)
sig, nu0, Lr = 0.01, 1.0, 1.0
w0 = 2 * pi * nu0
Gam = 2 * sig * nu0 * Lr
Kr = Lr * w0**2
beta = Gam / (2 * Lr)
wd = sqrt(w0**2 - beta**2)
q = lambda t: exp(-beta * t) * cos(wd * t)
for t in (0.2, 1.3, 4.4):
    assert abs(Lr * D(q, t, 2, 1e-4) + Gam * D(q, t, 1, 1e-4) + Kr * q(t)) < 1e-4
    qu = lambda s: q(-s)
    Eu = -2 * Gam * D(q, -t, 1, 1e-4)
    assert abs(Lr * D(qu, t, 2, 1e-4) + Gam * D(qu, t, 1, 1e-4) + Kr * qu(t) - Eu) < 1e-4
    Pa_u = Eu * D(qu, t, 1, 1e-4)
    Pe_u = Gam * D(qu, t, 1, 1e-4)**2
    assert abs(Pa_u - 2 * Pe_u) < 1e-6
# period average: emitted power = 2 sigma nu0 U
N = 4000
T = 2 * pi / wd
U = lambda t: (Kr * q(t)**2 + Lr * D(q, t, 1, 1e-4)**2) / 2
pe = sum(Gam * D(q, (i + .5) * T / N, 1, 1e-4)**2 for i in range(N)) / N
um = sum(U((i + .5) * T / N) for i in range(N)) / N
assert abs(pe / (2 * sig * nu0 * um) - 1) < 2e-2, pe / (2 * sig * nu0 * um)
print("PASS")
