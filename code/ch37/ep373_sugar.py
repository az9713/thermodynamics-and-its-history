"""Section 37.3: the flow round a sphere in a pure strain, the mean strain, the numbers of 1905 and 1906.
Writes no file. Last line: PASS."""
from math import pi, sqrt, log, exp, isclose
import numpy as np
import sympy as sp


def near(name, value, target, rel=0.01):
    print(f"{name}: {value:.5g} (text {target})")
    assert isclose(value, target, rel_tol=rel), name


# --- (37.121), (37.123) to (37.126), symbolically, a and eta kept -------------------------------
x, y, z, a, eta, e1, e2 = sp.symbols("x y z a eta e1 e2")
X, E = (x, y, z), (e1, e2, -e1 - e2)
r = sp.sqrt(x**2 + y**2 + z**2)
M = sum(c * s**2 for c, s in zip(E, X))
lap = lambda f: sum(sp.diff(f, s, 2) for s in X)
div = lambda u: sum(sp.diff(c, s) for c, s in zip(u, X))
pt = {x: sp.Rational(13, 10), y: sp.Rational(-7, 10), z: sp.Rational(9, 10), a: sp.Rational(3, 5),
      eta: sp.Rational(7, 3), e1: sp.Rational(2, 3), e2: sp.Rational(-1, 5)}
zero = lambda q: abs(sp.N(sp.sympify(q).subs(pt), 30)) < 1e-18

u = [c * s * (1 - a**5 / r**5) - sp.Rational(5, 2) * (a**3 / r**5 - a**5 / r**7) * s * M for c, s in zip(E, X)]
p = -5 * eta * a**3 * M / r**5
assert zero(div(u)) and all(zero(eta * lap(u[i]) - sp.diff(p, X[i])) for i in range(3))
flow1 = [s * M / r**5 for s in X]
flow2 = [2 * c * s / r**5 - 5 * s * M / r**7 for c, s in zip(E, X)]
assert zero(div(flow1)) and zero(div(flow2))
assert all(zero(eta * lap(flow1[i]) - sp.diff(2 * eta * M / r**5, X[i])) and zero(lap(flow2[i])) for i in range(3))
for n in (5, 7, 9):
    assert zero(lap(1 / r**n) - n * (n - 1) / r**(n + 2))
    assert zero(lap(x * M / r**n) - (4 * e1 * x / r**n + n * (n - 7) * x * M / r**(n + 2)))
    assert zero(div([s * M / r**n for s in X]) - (5 - n) * M / r**n)
assert zero(lap(e1 * x / r**5) - 10 * e1 * x / r**7)
al, be = -sp.Rational(5, 2) * a**3, -a**5 / 2
assert all(zero(u[i] - (E[i] * X[i] + al * flow1[i] + be * flow2[i])) for i in range(3))
on = {x: 2 * a / 7, y: 3 * a / 7, z: 6 * a / 7}
assert all(sp.simplify(c.subs(on).subs(a, sp.Rational(4, 3))) == 0 for c in u)
print("(37.121): Stokes equations, continuity, no slip: exact")


# --- mean strain: flux of the disturbance u' = u - E.x (a = 1) ------------------------------------
EV = np.array([1.0, -0.3, -0.7])
Phi = 4 * pi / 3


def dist(P):                                   # P: (..., 3), outside the unit sphere
    r2 = (P**2).sum(-1)[..., None]
    Mv = (P**2 * EV).sum(-1)[..., None]
    return -EV * P / r2**2.5 - 2.5 * (r2**-2.5 - r2**-3.5) * P * Mv


ct, wt = np.polynomial.legendre.leggauss(40)
ph = np.arange(64) * 2 * pi / 64
C, F = np.meshgrid(ct, ph, indexing="ij")
S = np.sqrt(1 - C**2)
N = np.stack([S * np.cos(F), S * np.sin(F), C], -1)
W = wt[:, None] * 2 * pi / 64
for R in (1.0, 2.0, 10.0):
    flux = np.einsum("ij,ijk,ijl->kl", W * R**2, dist(R * N), N)
    near(f"ball R={R}: flux of u'_x over -Phi E1", flux[0, 0] / (-Phi * EV[0]), 1.0, 1e-9)
    assert np.allclose(flux, -Phi * np.diag(EV), atol=1e-9)
near("integral of x^2 M, R = 1", (W * N[..., 0]**2 * (N**2 * EV).sum(-1)).sum(), 8 * pi / 15 * EV[0], 1e-10)


def cyl_ratio(lam, H=2000.0):
    S_ = lam * H
    g, w = np.polynomial.legendre.leggauss(200)
    s = (g + 1) / 2 * S_
    ws = w / 2 * S_
    ang = np.arange(16) * 2 * pi / 16
    P = np.stack([np.full((200, 16), H), s[:, None] * np.cos(ang), s[:, None] * np.sin(ang)], -1)
    face = (dist(P)[..., 0] * (ws * s)[:, None]).sum() * 2 * pi / 16
    return 2 * face / (-Phi * EV[0])            # both end faces give the same; the side has n_x = 0


for lam, shown in ((1.0, 1.33), (10.0, 0.37), (0.1, 0.037)):
    num = cyl_ratio(lam)
    near(f"cylinder S/H={lam}: quadrature", num, shown, 0.01)
    near("  formula (37.134)", 15 / 4 * lam**2 / (1 + lam**2)**1.5, num, 2e-3)

# --- sugar, April 1905 --------------------------------------------------------------------------
Rg = 8.31e7
X5 = 3 / (4 * pi) * 342 * 2.45
Y5 = Rg * (273 + 9.5) / (6 * pi * 0.0135 * 0.384 / 86400)
near("2,45 from 1,0245", 0.0245 / 0.01, 2.45, 1e-9)
near("solid volume from the density", (1 / 1.00388 - 0.99) / 0.01, 0.61, 0.01)
near("X = N a^3, 1905", X5, 200, 1e-3)
near("Y = N a, 1905", Y5, 2.08e16, 0.003)
a5, N5 = sqrt(200 / 2.08e16), sqrt(2.08e16**3 / 200)
near("a from printed X, Y (print 9,9e-8)", a5, 9.8e-8, 0.002)
near("N from printed X, Y", N5, 2.12e23, 0.003)

# --- January 1906 ---------------------------------------------------------------------------------
lin = lambda t, t0, v0, t1, v1: exp(log(v0) + (t - t0) / (t1 - t0) * log(v1 / v0))
w_tr = lin(18.5, 5.45, .01494, 22.02, .00955)
w_h = lin(18.5, .21, .01781, 20.72, .00991)
s1 = lin(18.5, 13.32, .01218, 20.00, .01031)
s5 = lin(18.5, 12.58, .01381, 20.29, .01127)
near("water, Thorpe and Rodger", w_tr, 0.0105, 0.001)
near("slope 1 to 5 percent", (s5 - s1) / 4, 0.00028, 0.02)
near("slope water-1 percent, Hosking", s1 - w_h, 0.00014, 0.03)
near("slope water-1 percent, T and R", s1 - w_tr, 0.00020, 0.02)


def six(slope, water=0.0105):
    X6 = 3 / (4 * pi) * 342 / 0.01 * slope / water
    Y6 = Rg * (273 + 18.5) / (6 * pi * water * 0.33 / 86400)
    return X6, Y6, sqrt(X6 / Y6), sqrt(Y6**3 / X6)


X6, Y6, a6, N6 = six(0.00025)
near("X 1906", X6, 194, 0.003)
near("Y 1906", Y6, 3.20e16, 0.002)
near("a 1906, cm (print 0,78e-6 mm)", a6, 7.8e-8, 0.003)
near("N 1906 (print 4,15e23)", N6, 4.11e23, 0.002)
near("below print, percent", (1 - N6 / 4.15e23) * 100, 0.9, 0.08)
near("N at slope 0.00028", six(0.00028)[3], 3.9e23, 0.01)
near("N at slope 0.00020", six(0.00020)[3], 4.6e23, 0.01)
near("4,15 / 2,1", 4.15 / 2.1, 1.98, 0.003)
near("factor from Y", (3.20 / 2.08)**1.5, 1.9, 0.01)
near("change of X, percent", (1 - X6 / 200) * 100, 3, 0.1)
near("Planck over 4,15", 6.175 / 4.15, 1.49, 0.002)
near("1 percent in D, percent in N", (1.01**1.5 - 1) * 100, 1.5, 0.01)

# --- exercise 3 -----------------------------------------------------------------------------------
for c, N_text, a_text in ((1.0, 2.12e23, 9.8e-8), (2.5, 3.35e23, 6.2e-8)):
    Xc = X5 / c
    near(f"exercise c={c}: N", sqrt(Y5**3 / Xc), N_text, 0.01)
    near(f"exercise c={c}: a", sqrt(Xc / Y5), a_text, 0.01)
print("PASS")
