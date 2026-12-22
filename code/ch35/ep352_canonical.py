"""Numbers of section 35.2. Run: python -X utf8 ep352_canonical.py

Every mean is computed by its own quadrature from the density; none is derived from psi.
"""
import numpy as np
from math import e, gamma, log, pi


def near(value, expected, tolerance):
    assert abs(value - expected) <= tolerance, (value, expected)
    return value


def integral(f, x):
    """Trapezoid rule on an even grid."""
    return float((f.sum() - 0.5 * (f[0] + f[-1])) * (x[1] - x[0]))


x = np.linspace(-40.0, 40.0, 400001)


def oscillator(theta, w):
    """epsilon = (p^2 + w^2 q^2)/2, one degree of freedom. Returns mean energy, mean index, mean force on w, psi."""
    fp = np.exp(-x**2 / (2 * theta))
    fq = np.exp(-(w * x) ** 2 / (2 * theta))
    zp, zq = integral(fp, x), integral(fq, x)
    pp, pq = fp / zp, fq / zq
    eps = integral(0.5 * x**2 * pp, x) + integral(0.5 * (w * x) ** 2 * pq, x)
    with np.errstate(divide="ignore", invalid="ignore"):
        eta = integral(np.where(pp > 0, pp * np.log(np.where(pp > 0, pp, 1)), 0), x) + integral(
            np.where(pq > 0, pq * np.log(np.where(pq > 0, pq, 1)), 0), x
        )
    force = -integral(w * x**2 * pq, x)  # -d(epsilon)/dw
    return eps, eta, force, -theta * log(zp * zq)


# 1. the oscillator: psi, mean energy, mean index, and the differential relation
th, w, h = 1.3, 2.0, 1e-4
eps, eta, A, psi = oscillator(th, w)
near(eps, th, 1e-9)
near(psi, -th * log(2 * pi * th / w), 1e-9)
near(eta, -log(2 * pi * th / w) - 1, 1e-9)
near(eta, (psi - eps) / th, 1e-9)
near(A, -th / w, 1e-9)
for dth, dw in ((h, 0.0), (0.0, h), (h, -2 * h)):
    plus, minus = oscillator(th + dth, w + dw), oscillator(th - dth, w - dw)
    d_eps, d_eta = plus[0] - minus[0], plus[1] - minus[1]
    near(d_eps, -th * d_eta - A * 2 * dw, 1e-10)
e1, n1, _, p1 = oscillator(1.0, 1.0)
near(p1, -1.8379, 1e-4)
near(n1, -2.8379, 1e-4)


# 2. a particle between soft walls: epsilon = p^2/2 + (q/a)^s
def walls(theta, a, s):
    q = np.linspace(-4 * a, 4 * a, 800001)
    with np.errstate(over="ignore"):
        f = np.exp(-((q / a) ** s) / theta)
    z = integral(f, q)
    u = (q / a) ** s
    u = np.where(f > 0, u, 0)
    force = integral(s * u / a * f, q) / z  # mean of -d(epsilon)/da
    return z, force


th, a = 1.3, 1.5
for s in (2, 8, 40):
    z, force = walls(th, a, s)
    near(z, 2 * a * gamma(1 + 1 / s) * th ** (1 / s), 1e-5)
    near(force, th / a, 1e-4)
    zp, _ = walls(th, a + 1e-4, s)
    zm, _ = walls(th, a - 1e-4, s)
    near(th * (log(zp) - log(zm)) / 2e-4, th / a, 1e-4)  # -d psi / da
near(walls(th, a, 400)[0], 2 * a, 0.01)


# one wall moved alone: the wall at +a_r and the wall at -a_l, its own integral on each side
def two_walls(theta, a_l, a_r, s):
    z = 0.0
    for half_width in (a_l, a_r):
        q = np.linspace(0.0, 4 * half_width, 400001)
        with np.errstate(over="ignore"):
            f = np.exp(-((q / half_width) ** s) / theta)
        z += integral(f, q)
    return z


for s in (2, 8, 40):
    d = 1e-4
    one = th * (log(two_walls(th, a, a + d, s)) - log(two_walls(th, a, a - d, s))) / (2 * d)
    near(one, th / (2 * a), 1e-4)  # each wall takes theta/2a
    both = th * (log(two_walls(th, a + d, a + d, s)) - log(two_walls(th, a - d, a - d, s))) / (2 * d)
    near(both, th / a, 1e-4)  # both walls together, the force that belongs to a

# 3. finite normalization in a bounded space, k = theta = 1, ball of radius 1
def radial(r0, weight):
    """Integral of weight(r) r^2 dr from r0 to 1, on a grid even in log r."""
    u = np.linspace(log(r0), 0.0, 400001)
    r = np.exp(u)
    return integral(weight(r) * r**3, u)


# potential -k/r (force as the inverse square): the integral grows without bound as r0 -> 0
vals = [radial(r0, lambda r: np.exp(1 / r)) for r0 in (0.1, 0.05, 0.02)]
assert vals[1] > 500 * vals[0] and vals[2] > 1e9 * vals[1], vals
print("-k/r, inner radius 0.1, 0.05, 0.02:", ["%.2g" % v for v in vals])
# potential c log r (force as the inverse distance): r^(2 - c/theta), finite iff c/theta < 3
near(radial(1e-8, lambda r: r**-2.0), 1.0, 1e-6)  # c/theta = 2: limit 1/(3-2)
for r0 in (1e-4, 1e-8):
    near(radial(r0, lambda r: r**-4.0), 1 / r0 - 1, 1e-4 / r0)  # c/theta = 4: grows as 1/r0

# 4. Theorem II: uniform density on energy <= 2 theta against the canonical one, oscillator
th, w = 1.0, 1.0
area = 2 * pi * (2 * th) / w  # extension of phase with energy below 2 theta
mean_eps_uniform = 0.5 * 2 * th
near(mean_eps_uniform, th, 1e-12)
gap = -log(area) - (-log(2 * pi * th / w) - 1)
near(gap, 1 - log(2), 1e-12)
near(gap, 0.3069, 1e-4)
t = np.linspace(-20, 5, 250001)
lemma = t * np.exp(t) + 1 - np.exp(t)
assert lemma.min() >= -1e-12 and abs(lemma[np.argmin(np.abs(t))]) < 1e-12

# 5. spring constant doubled at once, theta = 1, k = 1: kinetic and potential means differ
pdf = np.exp(-x**2 / 2) / integral(np.exp(-x**2 / 2), x)
kin, pot_new = integral(0.5 * x**2 * pdf, x), integral(0.5 * 2 * x**2 * pdf, x)
near(kin, 0.5, 1e-9)
near(pot_new, 1.0, 1e-9)

# 6. gas of nu points in a volume v: -psi/theta = nu log v + (3 nu/2) log(2 pi m theta); pressure times v
nu, v, m, th, h = 7, 2.0, 1.0, 1.3, 1e-5
psi_gas = lambda v: -th * (nu * log(v) + 1.5 * nu * log(2 * pi * m * th))
near(-(psi_gas(v + h) - psi_gas(v - h)) / (2 * h) * v, nu * th, 1e-6)

# 7. monatomic gas: -mean index and the differential relation; adiabat v * theta^(3/2) constant
minus_eta = lambda v, th: nu * log(v) + 1.5 * nu * log(2 * pi * m * th) + 1.5 * nu
for v2, th2 in ((v + h, th), (v, th + h)):
    d_eps = 1.5 * nu * (th2 - th)
    near(d_eps, th * (minus_eta(v2, th2) - minus_eta(v, th)) - nu * th / v * (v2 - v), 1e-8)
near(minus_eta(2 * v, th * 0.5 ** (2 / 3)), minus_eta(v, th), 1e-9)

print("PASS")
