"""Numbers and identities that CH37-PLAN.md states. Writes no file. Last line: PASS."""
from math import pi, sqrt, log, exp, isclose
import sympy as sp

R, NA, e_mod = 8.314462618e7, 6.02214076, 4.80320       # erg/K; 10^23; 10^-10 esu


def near(name, value, target, rel=0.01):
    print(f"{name}: {value:.4g} (plan {target})")
    assert isclose(value, target, rel_tol=rel), name


# Flow identities, a = 1, viscosity 1 -------------------------------------------------
X = x, y, z = sp.symbols("x y z", real=True)
r = sp.sqrt(x**2 + y**2 + z**2)
E = sp.symbols("E1 E2")
rates = (E[0], E[1], -E[0] - E[1])
M = sum(c * s**2 for c, s in zip(rates, X))


def div(u): return sum(sp.diff(c, s) for c, s in zip(u, X))
def stress(u, p): return [[-p * int(i == j) + sp.diff(u[i], X[j]) + sp.diff(u[j], X[i]) for j in range(3)] for i in range(3)]


pt = {x: sp.Rational(2, 7), y: sp.Rational(3, 7), z: sp.Rational(6, 7)}      # on the sphere
far = {x: 1, y: 2, z: 3}
zero = lambda q, at: sp.simplify(sp.sympify(q).subs(at)) == 0

# (a) sphere held in the uniform stream (1, 0, 0): traction is constant, 3/2, so the drag is 6 pi
u = [(1 - sp.Rational(3, 4) / r - sp.Rational(1, 4) / r**3) * int(i == 0)
     - sp.Rational(3, 4) * (1 / r**3 - 1 / r**5) * x * X[i] for i in range(3)]
p = -sp.Rational(3, 2) * x / r**3
assert zero(div(u), far) and all(zero(c, pt) for c in u)
assert all(zero(sum(sp.diff(u[i], s, 2) for s in X) - sp.diff(p, X[i]), far) for i in range(3))
t = [sum(stress(u, p)[i][j] * X[j] for j in range(3)).subs(pt) for i in range(3)]
assert [sp.nsimplify(c) for c in t] == [sp.Rational(3, 2), 0, 0]
print("translation: traction 3/2 on the unit sphere, drag 4 pi * 3/2 = 6 pi")

# (b) sphere turning about z with unit speed: torque 8 pi
u = [-y / r**3, x / r**3, sp.Integer(0)]
t = [sum(stress(u, 0)[i][j] * X[j] for j in range(3)) for i in range(3)]
torque = sp.simplify(x * t[1] - y * t[0])
assert zero(torque + 3 * (x**2 + y**2), pt)                 # -3 sin^2; surface mean of sin^2 is 2/3
print("rotation: torque 4 pi * 3 * 2/3 = 8 pi")

# (c) sphere in a pure strain: the field of the thesis; traction 5 E n
u = [c * s * (1 - 1 / r**5) - sp.Rational(5, 2) * (1 / r**5 - 1 / r**7) * s * M for c, s in zip(rates, X)]
p = -5 * M / r**5
assert zero(div(u), far) and all(zero(c, pt) for c in u)
assert all(zero(sum(sp.diff(u[i], s, 2) for s in X) - sp.diff(p, X[i]), far) for i in range(3))
t = [sum(stress(u, p)[i][j] * X[j] for j in range(3)) for i in range(3)]
assert all(zero(t[i] - 5 * rates[i] * X[i], pt) for i in range(3))
print("strain: traction 5 E n, stresslet 5 * (4 pi/3) E, factor 5/2")

# Einstein's own route: heat 2 d2 k (1 + h f), mean strain squared d2 (1 - 2 f) -> 1 + (h + 2) f
assert (-1 + 2, 0.5 + 2) == (1, 2.5)

# Thesis numbers ---------------------------------------------------------------------
def size(np3, np1): return sqrt(np3 / np1), sqrt(np1**3 / np3)        # P, N
T, rg = 273 + 9.5, 8.31e7
np1 = rg * T / (6 * pi * 0.0135 * 0.384 / 86400)
np3 = 3 / (4 * pi) * 342 * 2.45
P, N = size(np3, np1)
near("NP^3, 1905", np3, 200); near("NP, 1905", np1, 2.08e16); near("P, 1905", P, 9.9e-8); near("N, 1905", N, 2.1e23, .02)
near("4,15 sqrt(2.5)", 4.15 * sqrt(2.5), 6.56); near("6,56 over modern", 6.56 / NA - 1, 0.089, .01)
near("2,45/2.5", 2.45 / 2.5, 0.98)

# Displacement and rotation -----------------------------------------------------------
lam = lambda n, k, a, t, T=290: sqrt(rg * T * t / (n * 3 * pi * k * a)) * 1e4
near("1 s, N = 6e23, 0,0135, um", lam(6e23, .0135, .5e-4, 1), 0.8); near("1 min", lam(6e23, .0135, .5e-4, 60), 6.15)
near("1 s with 0,011", lam(6e23, .011, .5e-4, 1), 0.88)
near("rotation, degrees", sqrt(rg * 290 / (4e23 * 4 * pi * .0135 * (.5e-4)**3)) * 180 / pi, 97)
near("momentum time, s", 2 * (0.5e-4)**2 / (9 * 0.01), 5.6e-8)
near("Smoluchowski over Einstein: squares", 64 / 27, 2.37); near("roots", 8 / (3 * sqrt(3)), 1.54)
near("root of 27/64", sqrt(27 / 64), 0.650)
near("two friction estimates of 1906: (2/3 m n) over (M n delta = 9/32 m n)", (2 / 3) / (9 / 32), 64 / 27, 1e-9)
g = lambda s: 1 - (1 - exp(-s)) / s                       # <x^2>/(2Dt), s = t/(relaxation time)
near("exact/long-time law at s = 10", g(10), 0.90); near("at s = 100", g(100), 0.99)
near("small s: g/(s/2)", g(1e-3) / 5e-4, 1)

# Perrin ------------------------------------------------------------------------------
near("70,5 over modern", 70.5 / 60.2214 - 1, 0.17, .01)
drho, a, F = 0.2067, 0.212e-4, 29.0                      # F in 10^13 esu
def N_step(ratio, h, T=293): return rg * T * log(ratio) / (4 / 3 * pi * a**3 * 981 * drho * h) / 1e22
near("N from 100 -> 12 over 90 um", N_step(100 / 12, 90e-4), 71, .02)
near("e = F/N, 1909", F * 10 / 70.5, 4.11); near("weights: a 1 percent, N percent", (1.01**3 - 1) * 100, 3.03)
near("4 deg: e 4,2 against modern", 4.2 / e_mod - 1, -0.126, .01)
near("series 1, 120 s", rg * 290 * 120 / (144e-8 * 3 * pi * .011 * a) / 1e22, 91.5)
near("plain mean of four", (80 + 73 + 68 + 56) / 4, 69.25)

# Rutherford and Geiger, Planck, Millikan ------------------------------------------------
near("4 pi r^2/A at 350 cm", 4 * pi * 350**2 / (pi / 4 * .123**2), 1.295e8)
near("e, R-G against modern", 4.65 / e_mod - 1, -0.032, .01); near("Pe/e", 2.88e14 / 4.65e-10, 6.19e23)
near("Planck e", 4.69 / e_mod - 1, -0.0236, .01); near("Millikan e", 4.891 / e_mod - 1, 0.0183, .01)
near("viscosity 0,5 percent in e", 1.5 * .5, .75); near("Millikan N", 5.922 / NA - 1, -0.0166, .01)
near("viscosity that would give the modern e, 10^-7 poise", 1785.6 * (e_mod / 4.891)**(2 / 3), 1764)
near("70 over 59.2", 70 / 59.22, 1.18)

# Bancelin: slope of his table against volume fraction = percent (as the print gives it) ----
c = [0, .24, .33, .53, .66, 1.05, 2.11]; v = [1016, 1023, 1025, 1029, 1033, 1044, 1074]
rel = [w / v[0] - 1 for w in v]
near("Bancelin factor through the origin", sum(p * q for p, q in zip(c, rel)) / sum(p * p for p in c) * 100, 2.7, .05)
print("PASS")
