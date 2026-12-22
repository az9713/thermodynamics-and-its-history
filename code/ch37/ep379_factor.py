"""Section 37.9: the stresses of 1906 and 1911, the factor 5/2 by three numerical routes that do not use
the symbolic traction, and the numbers of 1911. Writes no file. Last line: PASS. Units: a = 1, eta = 1."""
from math import pi, sqrt, isclose
import numpy as np
import sympy as sp

EV = np.array([1.0, -0.3, -0.7])
d2 = float(EV @ EV)
Phi = 4 * pi / 3


def near(name, value, target, rel=0.01):
    print(f"{name}: {value:.6g} (text {target:.6g})")
    assert isclose(value, target, rel_tol=rel), name


# --- the field of (37.121); gradients by central differences ------------------------------------------
def fields(P):
    r2 = (P**2).sum(-1)[..., None]
    M = (P**2 * EV).sum(-1)[..., None]
    u = EV * P * (1 - r2**-2.5) - 2.5 * (r2**-2.5 - r2**-3.5) * P * M
    return u, (-5 * M * r2**-2.5)[..., 0]


def grad(P, h=1e-5):                                   # G[..., i, j] = du_i/dx_j
    return np.stack([(fields(P + h * e)[0] - fields(P - h * e)[0]) / (2 * h) for e in np.eye(3)], -1)


def stress(P):
    G = grad(P)
    return -fields(P)[1][..., None, None] * np.eye(3) + G + np.swapaxes(G, -1, -2)


def gauss(n, lo, hi):
    g, w = np.polynomial.legendre.leggauss(n)
    return (g + 1) / 2 * (hi - lo) + lo, w / 2 * (hi - lo)


ct, wt = gauss(24, -1, 1)
ph = np.arange(48) * 2 * pi / 48
C, F = np.meshgrid(ct, ph, indexing="ij")
S = np.sqrt(1 - C**2)
N = np.stack([S * np.cos(F), S * np.sin(F), C], -1)    # unit normals
W = wt[:, None] * np.ones(48) * 2 * pi / 48             # solid angle

# Route 1: stresslet on r = a (one-sided: evaluate just outside)
r0 = 1.0 + 2e-5
T = np.einsum("...ik,...k->...i", stress(r0 * N), N)
Sij = np.einsum("ab,abi,abj->ij", W * r0**2, T, r0 * N)
Sdev = Sij - np.trace(Sij) / 3 * np.eye(3)
for i in range(3):
    near(f"stresslet S_{i+1}{i+1} / (Phi E{i+1})", Sdev[i, i] / (Phi * EV[i]), 5.0, 2e-3)


# Route 2: dissipation in the shell a < r < R, and the mean strain from the outer surface
def outer_flux(P, n, w):                               # F_ij of the whole velocity over a surface
    u = fields(P)[0]
    B = np.einsum("ab,abi,abj->ij", w, u, n)
    return (B + B.T) / 2


def coefficient(Wk, Fm, V):                            # (eta*/eta - 1)/phi
    Es = Fm / V
    return (Wk / (2 * (Es**2).sum() * V) - 1) / (Phi / V)


shell = {}
for R in (10.0, 20.0):
    t, wr = gauss(60, 0.0, np.log(R))
    Wk = 0.0
    for tk, wk in zip(t, wr):
        r = np.exp(tk)
        G = grad(r * N)
        e = (G + np.swapaxes(G, -1, -2)) / 2
        Wk += wk * r**3 * (W * 2 * (e**2).sum((-1, -2))).sum()
    V = 4 * pi * R**3 / 3
    Fm = outer_flux(R * N, N, W * R**2)
    near(f"shell R={R}: mean strain / E1", Fm[0, 0] / V / EV[0], 1 - Phi / V, 1e-8)
    near("  heat / 2 d2 (V + Phi/2)", Wk / (2 * d2 * (V + Phi / 2)), 1.0, 2 / R**5 + 1e-7)
    shell[R] = coefficient(Wk, Fm, V)
    near("  factor", shell[R], 2.5, 0.01)
assert abs(shell[20.0] - 2.5) < abs(shell[10.0] - 2.5)


# Route 3: a cylinder around the sphere (axis x). Another shape, another mean strain, the same factor
def cylinder(Sr, H):
    ang = np.arange(32) * 2 * pi / 32
    wa = 2 * pi / 32
    parts = []
    s, ws = gauss(120, 0.0, Sr)
    for side in (1, -1):                               # end faces
        P = np.stack([np.full((120, 32), side * H), s[:, None] * np.cos(ang), s[:, None] * np.sin(ang)], -1)
        n = np.zeros_like(P); n[..., 0] = side
        parts.append((P, n, (ws * s)[:, None] * wa * np.ones(32)))
    x, wx = gauss(120, -H, H)
    n = np.stack([np.zeros((120, 32)), np.cos(ang) * np.ones((120, 1)), np.sin(ang) * np.ones((120, 1))], -1)
    P = Sr * n; P[..., 0] = x[:, None]
    parts.append((P, n, wx[:, None] * Sr * wa * np.ones(32)))
    Wk, Fm = 0.0, np.zeros((3, 3))
    for P, n, w in parts:
        u = fields(P)[0]
        Wk += np.einsum("ab,abi,abij,abj->", w, u, stress(P), n)
        Fm += outer_flux(P, n, w)
    return Wk, Fm, 2 * pi * Sr**2 * H


for Sr, H in ((20.0, 20.0), (60.0, 20.0)):
    Wk, Fm, V = cylinder(Sr, H)
    Es = Fm / V
    near(f"cylinder S={Sr} H={H}: (W - 2 E*:E* V) / (5 Phi d2)", (Wk - 2 * (Es**2).sum() * V) / (5 * Phi * d2), 1.0, 5e-3)
    near("  factor", coefficient(Wk, Fm, V), 2.5, 0.01)
def correction(F, V):                                  # -(F_ii)/(Phi E_i): the shape number of 37.3
    return -(np.diag(F) / V - EV) / EV / (Phi / V)


for Sr, H in ((20.0, 20.0), (60.0, 20.0)):
    Wk, Fm, V = cylinder(Sr, H)
    lam = Sr / H
    near(f"cylinder S/H={lam}: axis correction", correction(Fm, V)[0], 15 / 4 * lam**2 / (1 + lam**2)**1.5, 0.01)

# flat cylinder: all three corrections almost vanish (flux of u - E.x on faces and rim)
Sr, H = 2000.0, 20.0
ang = np.arange(32) * 2 * pi / 32
s0, w0 = gauss(200, 0.0, np.log(Sr / H + 1))
s, ws = H * (np.exp(s0) - 1), w0 * H * np.exp(s0)     # points crowd where the field is large
F = np.zeros((3, 3))
for side in (1, -1):
    P = np.stack([np.full((200, 32), side * H), s[:, None] * np.cos(ang), s[:, None] * np.sin(ang)], -1)
    n = np.zeros_like(P); n[..., 0] = side
    B = np.einsum("ab,abi,abj->ij", (ws * s)[:, None] * np.ones(32) * 2 * pi / 32, fields(P)[0] - EV * P, n)
    F += (B + B.T) / 2
xr, wx = gauss(200, -np.arcsinh(H / Sr), np.arcsinh(H / Sr))
n = np.stack([np.zeros((200, 32)), np.cos(ang) * np.ones((200, 1)), np.sin(ang) * np.ones((200, 1))], -1)
P = Sr * n; P[..., 0] = (Sr * np.sinh(xr))[:, None]
B = np.einsum("ab,abi,abj->ij", (wx * Sr * np.cosh(xr))[:, None] * np.ones(32) * Sr * 2 * pi / 32,
              fields(P)[0] - EV * P, n)
F += (B + B.T) / 2
flat = -np.diag(F) / (Phi * EV)
print("flat cylinder S/H=100, shape numbers:", np.round(flat, 4))
assert np.abs(flat).max() < 0.06

# --- the lines of p. 296 and of 1911, symbolically (far field) -----------------------------------------
x, y, z, a, k, A, B, R = sp.symbols("x y z a k A B R")
X, E = (x, y, z), (A, B, -A - B)
r = sp.sqrt(x**2 + y**2 + z**2)
M = sum(c * s**2 for c, s in zip(E, X))
u = [c * s - sp.Rational(5, 2) * a**3 * s * M / r**5 for c, s in zip(E, X)]
p = -5 * k * a**3 * M / r**5
sig = sp.Matrix(3, 3, lambda i, j: -p * int(i == j) + k * (sp.diff(u[i], X[j]) + sp.diff(u[j], X[i])))
zero = lambda q: sp.simplify(q) == 0
for i in range(3):
    for j in range(3):
        du = E[i] * int(i == j) - sp.Rational(5, 2) * a**3 * (int(i == j) * M / r**5 + 2 * X[i] * E[j] * X[j] / r**5
                                                             - 5 * X[i] * X[j] * M / r**7)
        assert zero(sp.diff(u[i], X[j]) - du)                                                     # (37.484)
        s85 = (2 * k * E[i] * int(i == j) - 5 * k * a**3 * (E[i] + E[j]) * X[i] * X[j] / r**5
               + 25 * k * a**3 * M * X[i] * X[j] / r**7)
        assert zero(sig[i, j] - s85)                                                              # (37.485)
# Einstein's X_eta = -sigma_xy
right = 5 * k * a**3 * (A + B) * x * y / r**5 - 25 * k * a**3 * M * x * y / r**7
printed = 10 * k * a**3 * A * x * y / r**5 - 25 * k * a**3 * M * x * y / r**7
assert zero(-sig[0, 1] - right)
dudy, dvdx = sp.diff(u[0], y), sp.diff(u[1], x)
assert not zero(-k * (dudy + dvdx) - printed)
assert zero(-k * (dvdx + dvdx) - printed)                    # the inferred slip reproduces 10 A
print("stresses: (37.485) = 1911 lines; du/dy := dv/dx gives the 10 A of 1906")

Xn_right = 2 * k * A * x / r - 5 * k * a**3 * A * x / r**4 + 20 * k * a**3 * x * M / r**6
Xn_print = 2 * k * A * x / r - 10 * k * a**3 * A * x / r**4 + 25 * k * a**3 * x * M / r**6
assert zero(sum(sig[0, j] * X[j] for j in range(3)) / r - Xn_right)
xline = -2 * k * A + 10 * k * a**3 * A * x**2 / r**5 - 25 * k * a**3 * x**2 * M / r**7
xy = printed
xz = 10 * k * a**3 * A * x * z / r**5 - 25 * k * a**3 * M * x * z / r**7
assert zero(-(xline * x + xy * y + xz * z) / r - Xn_print)   # print's X_n follows from its own lines
print("print's X_n follows from its three lines; the right X_n is sigma.n")


def sphere_int(expr):                                        # polynomial in x, y, z over radius R
    tot = 0
    for (i, j, m), c in sp.Poly(sp.expand(expr), x, y, z).terms():
        if i % 2 or j % 2 or m % 2:
            continue
        df = lambda n: sp.factorial2(n - 1) if n else 1
        tot += c * 4 * sp.pi * df(i) * df(j) * df(m) / sp.factorial2(i + j + m + 1) * R**(i + j + m + 2)
    return sp.expand(tot)


delta2 = A**2 + B**2 + (A + B)**2
assert zero(sphere_int(M**2) - sp.Rational(8, 15) * sp.pi * R**6 * delta2)
V, F3 = 4 * sp.pi * R**3 / 3, 4 * sp.pi * a**3 / 3
Ex2 = sum((c * s)**2 for c, s in zip(E, X))
for coeffs, target in (((2, 5, 15), 2 * k * delta2 * (V + F3 / 2)), ((2, 10, 20), 2 * k * delta2 * (V - F3))):
    c1, c2, c3 = coeffs
    Wk = k * (c1 * sphere_int(Ex2) / R - c2 * a**3 * sphere_int(Ex2) / R**4 + c3 * a**3 * sphere_int(M**2) / R**6)
    assert zero(Wk - target)
print("heat: right lines give V + Phi/2; 1906 lines give V - Phi (with 8/15, not the printed 4/15)")
h = sp.symbols("f")
assert sp.series((1 + h / 2) / (1 - 2 * h), h, 0, 2).removeO() == 1 + sp.Rational(5, 2) * h
assert sp.series((1 - h) / (1 - 2 * h), h, 0, 2).removeO() == 1 + h

# --- numbers of 1911 -------------------------------------------------------------------------------
near("4,15 sqrt(2.5), 10^23", 4.15 * sqrt(2.5), 6.56, 1e-3)
near("radius, cm", 7.8e-8 / sqrt(2.5), 4.9e-8, 0.01)
near("2,45 / 2.5", 2.45 / 2.5, 0.98, 1e-9)
near("carried water over solid sugar", 0.98 / 0.61 - 1, 0.6, 0.02)
near("same in 1905", 2.45 / 0.61 - 1, 3.0, 0.01)
near("X with c = 5/2", 194.4 / 2.5, 77.8, 0.001)
near("N from X, Y", sqrt(3.2044e16**3 / (194.4 / 2.5)), 6.50e23, 0.001)
near("below 6,56, percent", (1 - sqrt(3.2044e16**3 / (194.4 / 2.5)) / 6.56e23) * 100, 0.8, 0.1)
near("6,56 above modern, percent", (6.56 / 6.02214 - 1) * 100, 8.9, 0.01)
near("3,9/2,5", 3.9 / 2.5, 1.56, 1e-3)
near("radius factor", 1.56**(1 / 3), 1.16, 0.002)
near("2,9/2,5", 2.9 / 2.5, 1.16, 1e-3)
near("radius factor for 2,9", (2.9 / 2.5)**(1 / 3), 1.05, 0.002)
# flat cylinder, faces z = +-h: F_xz of the far field x (x.Ex)/r^5 does not vanish unless E_xz = 0; F_zz does
rho, h, Exz, Ezz = sp.symbols("rho h E_xz E_zz", positive=True)
ring = 2 * sp.pi * rho / (rho**2 + h**2)**sp.Rational(5, 2)
Fxz = sp.integrate(2 * h * Exz * rho**2 / 2 * ring, (rho, 0, sp.oo))
Fzz = sp.integrate(h * (-Ezz * rho**2 / 2 + Ezz * h**2) * ring, (rho, 0, sp.oo))
assert sp.simplify(Fxz - 4 * sp.pi * Exz / 3) == 0 and sp.simplify(Fzz) == 0
near("6,56 sqrt(2.9/2.5), 10^23", 6.56 * sqrt(2.9 / 2.5), 7.07, 0.002)

c = np.array([0, .24, .33, .53, .66, 1.05, 2.11]) / 100
v = np.array([.01016, .01023, .01025, .01029, .01033, .01044, .01074])
rel = v / v[0] - 1
near("Bancelin, line through water", c @ rel / (c @ c), 2.67, 0.002)
(slope, icpt), *_ = np.linalg.lstsq(np.vstack([c, np.ones(7)]).T, v, rcond=None)
near("Bancelin, free line", slope / icpt, 2.70, 0.002)
near("free starting point, poise", icpt, 0.010156, 1e-4)
near("one unit in the row 0,24", 0.00001 / 0.01016 / 0.0024, 0.4, 0.03)
for kap, units in ((1.0, 37), (2.5, 4.4), (2.7, 1.5)):
    near(f"largest miss for kappa={kap}, units of 0,00001", np.abs(v - v[0] * (1 + kap * c)).max() / 1e-5, units, 0.03)
print("PASS")
