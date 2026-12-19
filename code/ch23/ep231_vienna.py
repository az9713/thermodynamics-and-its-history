# ponytail: numbers of episode 23.1 (Vienna, 12 Oct. 1865). Run from the book root: python -X utf8 code/ch23/ep231_vienna.py ; prints PASS.
# Every number that the episode prints is asserted here. Models: units.py sections 1, 2, 3 and 8b.
import math
from datetime import date
from fractions import Fraction as F
import sympy as sp

def near(a, b, rel): return abs(a - b) <= rel * abs(b)

# dates
d65, d66, d66b, d3n, bday = date(1865, 10, 12), date(1866, 12, 17), date(1866, 5, 31), date(1865, 11, 3), date(1821, 3, 15)
assert d65.weekday() == 3 and d66.weekday() == 0 and d66b.weekday() == 3 and d3n.weekday() == 4 and bday.weekday() == 3
assert (d66 - d65).days == 431 and (d66b - d65).days == 231 and (d3n - d65).days == 22 and (d65 - date(1865, 3, 15)).days == 211
assert d65.year - bday.year == 44

# (23.3) mean relative speed for one speed
v, th, u = sp.symbols("v theta u", positive=True)
rel_theta = sp.integrate(v * sp.sqrt(2 - 2 * sp.cos(th)) * sp.sin(th) / 2, (th, 0, sp.pi))
assert sp.simplify(rel_theta - sp.Rational(4, 3) * v) == 0
c = sp.symbols("c")
rel_c = sp.integrate(v * sp.sqrt(2 - 2 * c) / 2, (c, -1, 1))              # same with c = cos(theta)
assert sp.simplify(rel_c - sp.Rational(4, 3) * v) == 0
assert sp.simplify(sp.integrate(sp.sqrt(2 * (1 - c)), (c, -1, 1)) - sp.Rational(8, 3)) == 0
# antiderivative used in the text: d/dc [ -(1/3) * 2^(1/2) * 2 (1-c)^(3/2) ] = sqrt(2 (1-c))
assert sp.simplify(sp.diff(-sp.Rational(2, 3) * sp.sqrt(2) * (1 - c) ** sp.Rational(3, 2), c) - sp.sqrt(2 * (1 - c))) == 0
assert sp.simplify(-sp.Rational(2, 3) * sp.sqrt(2) * (0 - 2 ** sp.Rational(3, 2)) - sp.Rational(8, 3)) == 0   # value at c = -1 minus value at c = 1

# (23.5) relative velocity under the law of speeds
sig = sp.symbols("sigma", positive=True); r = sp.symbols("r", positive=True)
mean_speed = lambda S: sp.integrate(r * 4 * sp.pi * r**2 * (1 / (2 * sp.pi * S**2)) ** sp.Rational(3, 2) * sp.exp(-r**2 / (2 * S**2)), (r, 0, sp.oo))
m1 = sp.simplify(mean_speed(sig)); m2 = sp.simplify(mean_speed(sp.sqrt(2) * sig))
assert sp.simplify(m1 - sp.sqrt(8 / sp.pi) * sig) == 0 and sp.simplify(m2 / m1 - sp.sqrt(2)) == 0
# normalisation of the density used (one component, variance sigma^2; relative component, variance 2 sigma^2)
x = sp.symbols("x", real=True)
assert sp.simplify(sp.integrate(sp.exp(-x**2 / (2 * sig**2)) / sp.sqrt(2 * sp.pi * sig**2), (x, -sp.oo, sp.oo)) - 1) == 0

# (23.4)-(23.7) the two paths
N, l, s, eps = sp.symbols("N l s epsilon", positive=True)
l_cl = 3 / (4 * sp.pi * N * s**2); l_mx = 1 / (sp.sqrt(2) * sp.pi * N * s**2)
assert sp.simplify(l_cl / l_mx - 3 * sp.sqrt(2) / 4) == 0 and near(3 * math.sqrt(2) / 4, 1.0607, 1e-4)
# (23.9), (23.10)
e_cl = sp.simplify(sp.solve(sp.Eq(l, l_cl), N)[0] * sp.pi * s**3 / 6); assert sp.simplify(e_cl - s / (8 * l)) == 0
e_mx = sp.simplify(sp.solve(sp.Eq(l, l_mx), N)[0] * sp.pi * s**3 / 6); assert sp.simplify(e_mx - s / (6 * sp.sqrt(2) * l)) == 0
assert near(6 * math.sqrt(2), 8.4853, 1e-4)
# (23.11) the volume per molecule against the volume of the path: 1/N = (16/3) * (pi l s^2 / 4)
assert sp.simplify(1 / sp.solve(sp.Eq(1, sp.Rational(4, 3) * N * sp.pi * l * s**2), N)[0] - sp.Rational(16, 3) * sp.pi * l * s**2 / 4) == 0

# (23.12) packings
assert near(math.pi / math.sqrt(18), 0.7405, 1e-4) and near(math.sqrt(18) / math.pi, 1.3505, 1e-3)
assert near(math.pi / 6, 0.5236, 1e-4) and near(6 / math.pi, 1.9099, 1e-3)

# (23.13) the five coefficients; gas volume implied by water
gas_water = 18 / 0.00081
assert near(gas_water, 22222, 1e-3)
for e, shown in ((0.00154, 34.2), (0.00143, 31.8), (0.00102, 22.7)):
    assert near(e * 22222, shown, 5e-3)
assert near(28 / 44 * 100, 63.64, 1e-3) and near(14 / 46 * 100, 30.43, 1e-3) and near(30.45 + 69.15, 99.60, 1e-9) and near(65.45 + 34.15, 99.60, 1e-9)
# (23.14) air
assert near(1.224 * 1.17, 1.432, 1e-3)
assert F(1, 770) / F(3, 2) == F(1, 1155) and near(float(F(1, 1155)), 0.000866, 1e-3)
assert near(1 / (0.77 / 1.16 + 0.23 / 1.4545), 1.2167, 1e-3)
# (23.15), (23.16)
INCH_MM = 25.4
assert near(INCH_MM / 447000, 5.682e-5, 1e-3) and near(1e3 / 16e6, 6.25e-5, 1e-9)
assert near(0.000140 / (INCH_MM / 447000), 2.464, 1e-3)
s_paper = 8 * 0.000866 * 0.000140
assert near(s_paper, 9.696e-7, 1e-3)
s140 = float(8 * F(1, 1155) * 140); s170 = float(8 * F(1, 1155) * 170)
assert near(s140, 0.9697, 1e-3) and near(s170, 1.1775, 1e-3)
assert near(s140 * 1e-9 / 1e-10, 9.697, 1e-3)                    # tenth-metres
# (23.18)
assert round(7e-4 / 1e-6) == 700 and 1 / 1e6 == 1e-6
# (23.19) Nobert
assert F(1, 4000) / F(1, 10**6) == 250 and 400**3 == 64_000_000 and near(250 * 2 ** (1 / 3), 314.98, 1e-4)
cube_mm3 = (1 / 4000) ** 3
assert near(64e6 / cube_mm3, 4.096e18, 1e-9) and near(100e6 / cube_mm3, 6.4e18, 1e-9)
# (23.21)-(23.23) the numbers per volume (per mm3)
eps_air = 1 / 1155
N_cube = 1e18 * eps_air                                          # one molecule in a cube of side 1 Millionstel mm, condensed 1155 times
assert near(N_cube, 8.658e14, 1e-3) and near(N_cube, 866e12, 2e-3) and near(N_cube * 1155, 1.0e18, 3e-4)
N_rel = lambda L, S: 3 / (4 * math.pi * L * S**2)
N_abs, N_pap = N_rel(170e-6, 1.17e-6), N_rel(140e-6, 0.969e-6)
assert near(N_abs, 1.03e15, 0.01) and near(N_pap, 1.82e15, 0.01)
assert near(6 * eps_air / (math.pi * s140**3 * 1e-18), N_rel(140e-6, s140 * 1e-6), 1e-9)     # N = 6 eps / (pi s^3) is the same as N = 3 / (4 pi l s^2) when s = 8 eps l
assert near(N_pap / N_cube, 2.10, 5e-3) and near(N_abs / N_cube, 1.19, 5e-3) and 2.0 < N_pap / N_cube < 2.2
assert near(6 / math.pi, 1.9099, 1e-3)
sphere_cell = 6 * eps_air / (math.pi * (1e-6) ** 3)
assert near(sphere_cell / N_cube, 6 / math.pi, 1e-9)
# (23.24) modern comparison
KB, P0, T0 = 1.380649e-23, 101325.0, 273.15
n0_cm3 = P0 / (KB * T0) * 1e-6
n15 = P0 / (KB * 288.15); lam = 6.6317e-8
s_mod = math.sqrt(1 / (math.sqrt(2) * math.pi * n15 * lam))
assert near(n0_cm3, 2.68678e19, 1e-5) and near(s_mod, 3.650e-10, 2e-3)
assert near(N_cube * 1e3 / n0_cm3, 0.0322, 5e-3) and near(N_pap * 1e3 / n0_cm3, 0.0677, 5e-3)
assert near(140e-6 * 1e-3 / lam, 2.11, 5e-3) and near(s140 * 1e-9 / s_mod, 2.66, 5e-3)
print("N per mm3: cube cell %.4g, abstract inputs %.4g, paper inputs %.4g; ratio %.2f" % (N_cube, N_abs, N_pap, N_pap / N_cube))
print("PASS")
