"""Numbers and identities of section 26.4. Writes no file; ends with PASS."""

from datetime import date
from math import exp, inf, pi, sqrt

import numpy as np
import sympy as sp
from scipy.integrate import quad


def near(value, target, tolerance):
    assert abs(value - target) <= tolerance, (value, target, tolerance)


def show(label, *values):
    print(f"{label}: " + ", ".join(f"{v:.6g}" if isinstance(v, (float, np.floating)) else str(v) for v in values))


# 1. The date and the pair sign
assert date(1873, 6, 14).strftime("%A") == "Saturday"
x, r, phi = sp.symbols("x r phi", positive=True)
assert sp.expand((x + r) * (-phi) + x * phi) == -r * phi
born, degree = date(1837, 11, 23), date(1873, 6, 14)
assert degree.year - born.year - ((degree.month, degree.day) < (born.month, born.day)) == 35
assert (1873 - 1871) * 12 + 6 - 12 == 18                    # December 1871 to June 1873, in months
show("years from the doctorate to the Nobel lecture", (date(1910, 12, 12) - date(1873, 6, 14)).days / 365.25)

# 2. Surface layer: relative error of (26.182b) for a sphere of radius 1 mm, layer 5e-5 mm
layer, radius = 5e-5, 1.0
exact_loss = 1 - (1 - layer / radius)**3
show("layer: 3 delta/R and exact", 3 * layer / radius, exact_loss)
assert exact_loss <= 3 * layer / radius

# 3. Mean-field attraction, tail w = -eps (d/r)^6 outside d = 1, eps = 1, density 1
tail_only = (2 * pi / 3) * (-1 + 3 * quad(lambda s: s**2 * -s**-6, 1, inf)[0])
contact = (2 * pi / 3)
target = 0.5 * quad(lambda s: 4 * pi * s**2 * -s**-6, 1, inf)[0]
near(tail_only + contact, target, 1e-10)
near(tail_only / target, 2, 1e-10)
show("force moment alone / complete first order", tail_only / target)

# 4. Laplace: H/K for three laws of the lost potential energy Pi(f)
f, lam, s = sp.symbols("f lambda s", positive=True)


def ratio(weight, upper):
    return sp.simplify(sp.integrate(f**3 * weight, (f, 0, upper)) / (2 * sp.integrate(f**2 * weight, (f, 0, upper))))


assert ratio(sp.exp(-f / lam), sp.oo) == sp.Rational(3, 2) * lam
assert ratio(sp.Integer(1), s) == sp.Rational(3, 8) * s                 # force only at the distance s
assert sp.simplify(ratio(sp.DiracDelta(f - s), sp.oo) - s / 2) == 0      # energy concentrated at s
# orders of integration, tested on the exponential law: K = 2 pi D^2 int psi, H = 2 pi D^2 int z psi
psi = sp.integrate(f * sp.exp(-f / lam), (f, x, sp.oo))
assert sp.simplify(sp.integrate(psi, (x, 0, sp.oo)) - sp.integrate(f**2 * sp.exp(-f / lam), (f, 0, sp.oo))) == 0
assert sp.simplify(sp.integrate(x * psi, (x, 0, sp.oo)) - sp.integrate(f**3 * sp.exp(-f / lam), (f, 0, sp.oo)) / 2) == 0
# direct check of K - H/R: column over a ball of radius R, lambda = 1, density 1
def pull(R):
    """Column of unit section and unit density outside a ball, by exact caps of spheres round each point."""
    def lost(z):
        area = lambda g: 2 * pi * g**2 * (1 - (2 * R * z + z * z + g * g) / (2 * (R + z) * g))
        return quad(lambda g: area(g) * exp(-g), z, z + 40, epsabs=1e-13)[0]
    return lost(0.0)     # the integral of the force over the column is the energy lost at the surface
K_l, H_l = 2 * pi * 2, pi * 6
for R in (100.0, 1000.0):
    show(f"ball R = {R:g} ranges: exact, K - H/R", pull(R), K_l - H_l / R)
    near(pull(R), K_l - H_l / R, 100 / R**2)

# 5. Water: pages 26 and 100 to 101. H in mg/mm, 1 atm = 10^4 mg/mm^2 (his) or 10332
tension = 16.4 / 2
show("water film tension, mN/m", tension * 1e-6 * 9.80665 / 1e-3 * 1e3)
show("water K/(H/1 mm) with 5000 atm and 15.5 mg/mm", 5000 * 1e4 / 15.5)
print("substance      x1 printed   with 10^4   with 10332   (10^-6 mm)")
liquids = {"ether": (1300, 3.7, 0.29), "alcohol": (2100, 5.0, 0.25), "carbon disulfide": (2900, 6.6, 0.23),
           "water": (5000, 15.5, 0.31), "mercury": (22500, 110.0, 0.49)}
for name, (K, H, printed) in liquids.items():
    a4, a5 = H / (K * 1e4) * 1e6, H / (K * 10332) * 1e6
    print(f"{name:16s} {printed:6.2f} {a4:12.4f} {a5:12.4f}")
    near(a4, printed, 0.0125)
show("alcohol print / quotient", 0.25 / (5.0 / 2.1e7 * 1e6))
for name, size in (("ether", 0.40), ("alcohol", 0.27)):
    x1 = liquids[name][2]
    show(f"{name}: x1/s, against s/2, against 3s/8", x1 / size, 2 * x1 / size, 8 * x1 / size / 3)

# 6. Path loss: every collision law with mean partner velocity zero gives 4 b1/V
rng = np.random.default_rng(1873)
size = 2_000_000


def unit(n):
    v = rng.normal(size=(n, 3))
    return v / np.linalg.norm(v, axis=1)[:, None]


def path(v1, v2):
    """d = 1. Returns mean relative speed / mean speed, mean loss per collision, loss per path / (n b1/N)."""
    g = v1 - v2
    c = unit(len(g))
    c *= np.sign(np.einsum("ij,ij->i", g, c))[:, None]     # uniform on the hemisphere that faces g
    rate = np.einsum("ij,ij->i", g, c)
    loss = np.einsum("ij,ij->i", c, v1) / np.linalg.norm(v1, axis=1)
    speed = np.linalg.norm(v1, axis=1).mean()
    # collision rate per unit density = 2 pi <rate>; b1 = pi/6 per molecule
    return (np.linalg.norm(g, axis=1).mean() / speed, (rate * loss).sum() / rate.sum(),
            2 * pi * (rate * loss).mean() / speed / (pi / 6))


cases = {"partners at rest": (unit(size), np.zeros((size, 3)), 1, 2 / 3),
         "equal speeds": (unit(size), unit(size), 4 / 3, 1 / 2),
         "Maxwell law": (rng.normal(size=(size, 3)), rng.normal(size=(size, 3)), sqrt(2), sqrt(2) / 3)}
for name, (v1, v2, speed_ratio, loss_mean) in cases.items():
    got = path(v1, v2)
    show(name, *got)
    near(got[0], speed_ratio, 3e-3)
    near(got[1], loss_mean, 2e-3)
    near(got[2], 4, 1.5e-2)
mu, y = sp.symbols("mu y", real=True)
law = sp.integrate((mu - y) / 2, (y, -1, mu))              # equal speeds: weight of mu = c.V1/|V1|
law = sp.simplify(law / sp.integrate(law, (mu, -1, 1)))
assert sp.expand(law - sp.Rational(3, 8) * (1 + mu)**2) == 0
assert sp.integrate(mu * law, (mu, -1, 1)) == sp.Rational(1, 2)
assert sp.integrate(law, (mu, -1, 0)) == sp.Rational(1, 8)
assert sp.integrate(mu, (mu, 0, 1)) == sp.Rational(1, 2)          # equal elements of the hemisphere
assert sp.integrate(mu * 2 * mu, (mu, 0, 1)) == sp.Rational(2, 3)  # equal elements of the disk

# 7. Collision virial: angular integral, and the factor 4
theta, d = sp.symbols("theta d", positive=True)
assert sp.integrate(2 * sp.pi * sp.cos(theta)**2 * sp.sin(theta), (theta, 0, sp.pi / 2)) == 2 * sp.pi / 3
assert sp.simplify((sp.Rational(2, 3) * sp.pi * d**3) / (sp.pi * d**3 / 6)) == 4

# 8. Molar scaling of (delta) and the expansion of the model
v, n, p, a, b, T, R, w = sp.symbols("v n p a b T R w", positive=True)
V = n * v
assert sp.simplify((p + n**2 * a / V**2) * (V - n * b) / n - (p + a / v**2) * (v - b)) == 0
series = sp.series(1 / (1 - b * w) - a * w / (R * T), w, 0, 4).removeO()
assert sp.simplify(series.coeff(w, 1) - (b - a / (R * T))) == 0
assert series.coeff(w, 2) == b**2
for volume in (10, 100, 1000):                              # b = 1, a = 2 RT, so b - a/RT = -1
    show(f"model, v = {volume} b, a = 2bRT: (pv/RT - 1) v/b", (volume / (volume - 1) - 2 / volume - 1) * volume)

# 9. Second coefficient: insertion integral, pressure integral, hard rods
well = 2 * pi * (1 / 3 - (exp(0.5) - 1) * (1.5**3 - 1) / 3)    # hard core 1, depth 0.5 kT to 1.5
by_parts = 2 * pi / 3 * (1 + (1 - exp(0.5)) * (1.5**3 - 1))      # contact step and outer step, as in the pressure integral
near(by_parts, well, 1e-12)
show("square well B2/d^3", well)
u = lambda s: 4 * (s**-12 - s**-6)                           # smooth test potential, kT = 2
du = lambda s: 4 * (-12 * s**-13 + 6 * s**-7)
insertion = 2 * pi * quad(lambda s: s * s * (1 - exp(-u(s) / 2)), 0.05, inf, limit=400)[0] + 2 * pi * 0.05**3 / 3
pressure = -(2 * pi / 3) / 2 * quad(lambda s: s**3 * du(s) * exp(-u(s) / 2), 0.3, inf, limit=400)[0]
near(insertion, pressure, 1e-6)
show("smooth potential: insertion and pressure integrals", insertion, pressure)


def rods(N, L):
    """Ring of length L, rods of length 1: Z_N = L (L - N)^(N-1). Returns Z_(N+1)/Z_N."""
    return (L - N) * (1 - 1 / (L - N))**N


for density in (0.02, 0.01, 0.005):
    values = [(rods(int(density * L), L) / L - 1 + 2 * density) / density**2 for L in (1e4, 1e5)]
    show(f"rods, density {density}: remainder/(density^2)", *values)
    assert all(abs(q) < 1 for q in values)

# 10. b - a/RT against the exact second coefficient, tail -eps (d/r)^6 outside the core
for be in (0.01, 0.1, 0.5, 1.0):
    exact = 1 - 3 * quad(lambda s: s * s * (exp(be * s**-6) - 1), 1, inf)[0]
    show(f"eps/kT = {be}: exact B2/b, b - a/RT", exact, 1 - be)

# 11. Third coefficient of hard spheres: (1/3) int over r < d of the common volume of two balls of radius d
lens = sp.Rational(4, 3) * sp.pi * (1 - 3 * r / 4 + r**3 / 16)
third = sp.integrate(4 * sp.pi * r**2 * lens, (r, 0, 1)) / 3
assert sp.simplify(third / (sp.Rational(2, 3) * sp.pi)**2) == sp.Rational(5, 8)
for ratio_v in (10, 4, 2):
    q = 1 / ratio_v
    show(f"v = {ratio_v} b: v/(v - b), 1 + q + 5q^2/8", 1 / (1 - q), 1 + q + 5 * q * q / 8)

# 12. Molecular sizes, pages 101 to 106 (millimeters)
b_air, l_air = 0.00197, 0.00007
s_air = 2 * b_air * l_air / (1 - b_air)
show("air: diameter", s_air)
show("air: volume of the molecules in 1 mm^3", 0.001976 / 4)
count = 0.000494 / (pi / 6 * 0.28e-6**3)
show("air: number per mm^3 from s = 0.28e-6", count)
closed = 3 / (16 * pi * b_air**2 * l_air**3)
show("air: number from 3/(16 pi b^2 l^3)", closed)
show("air: distance for 5e16", 5e16**(-1 / 3))
show("Stoney 1e18 / 5e16", 1e18 / 5e16)
modern = 101325 / (1.380649e-23 * 273.15) * 1e-9
show("modern number per mm^3; print/modern; recomputed/modern", modern, 5e16 / modern, count / modern)
show("distance over diameter", 0.0000025 / 0.28e-6)
inch = 25.4
for name, path_mm in (("1/447000 inch", inch / 447000), ("1/389000 inch", inch / 389000)):
    show(f"path {name} in mm; number", path_mm, 3 / (16 * pi * b_air**2 * path_mm**3))
show("0.00007 mm against 1/389000 inch", 0.00007 / (inch / 389000))
show("8 times the molecular volume, 1/", 1 / (8 * 0.000494))
show("x1 / (5e-5 mm), least and greatest", 0.23e-6 / 5e-5, 0.49e-6 / 5e-5)
show("effect of 10332 mg, percent", 100 * (1 - 10000 / 10332))
show("excess of b^2 over 5b^2/8, percent", 100 * (8 / 5 - 1))

# 13. The proposed problem: square well to 1.5 d
factor = 1.5**3 - 1
boyle = 1 / np.log(1 + 1 / factor)
show("well: a/(b N eps), kT/eps exact and from the equation, deficit in percent", factor, boyle, 100 * (1 - factor / boyle))
print("PASS")
