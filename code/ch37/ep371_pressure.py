"""Section 37.1: identities and numbers of the text. Writes no file. Last line: PASS."""
from math import pi, sqrt, isclose

import sympy as sp

# ---------------------------------------------------------------- flows round a sphere
X = x, y, z = sp.symbols("x y z", real=True)
a, eta = sp.symbols("a eta", positive=True)
U = sp.symbols("U1 U2 U3")
r = sp.sqrt(x**2 + y**2 + z**2)
Ux = sum(c * s for c, s in zip(U, X))


def D(f, i): return sp.diff(f, X[i])
def div(u): return sum(D(u[i], i) for i in range(3))
def lap(f): return sum(sp.diff(f, s, 2) for s in X)
def stress(u, p): return [[-p * int(i == j) + eta * (D(u[i], j) + D(u[j], i)) for j in range(3)] for i in range(3)]


# rational points: two on the sphere of radius 7, one in the liquid
on = [{x: 2, y: 3, z: 6, a: 7}, {x: -6, y: 2, z: -3, a: 7}]
out = {x: 3, y: -4, z: 12, a: 5}


def zero(expr, at):
    return sp.simplify(sp.sympify(expr).subs(at)) == 0


v = [sp.Rational(3, 4) * a * (U[i] / r + Ux * X[i] / r**3) for i in range(3)]
w = [a**3 / 4 * (U[i] / r**3 - 3 * Ux * X[i] / r**5) for i in range(3)]
u = [v[i] + w[i] for i in range(3)]
p = sp.Rational(3, 2) * eta * a * Ux / r**3

assert zero(div(v), out) and zero(div(w), out)
assert all(zero(lap(w[i]), out) for i in range(3))
assert all(zero(eta * lap(v[i]) - D(p, i), out) for i in range(3))
for at in on:
    assert all(zero(u[i] - U[i], at) for i in range(3))
    S = stress(u, p)
    for i in range(3):
        traction = sum(S[i][j] * X[j] for j in range(3)) / a
        assert zero(traction + sp.Rational(3, 2) * eta / a * U[i], at)
print("no slip: equations, boundary value and traction -(3 eta/2a) U hold; drag 6 pi eta a U")

# energy identity d_j(u_i sigma_ij) = 2 eta e_ij e_ij for a solution of the slow-flow equations
S = stress(u, p)
lhs = div([sum(u[i] * S[i][j] for i in range(3)) for j in range(3)])
e2 = sum(((D(u[i], j) + D(u[j], i)) / 2) ** 2 for i in range(3) for j in range(3))
assert zero(lhs - 2 * eta * e2, out)
print("energy identity holds")

# the surface term of a difference of two flows falls like 1/R
vals = []
for R in (10**3, 10**4):
    at = {x: sp.Rational(2 * R, 7), y: sp.Rational(3 * R, 7), z: sp.Rational(6 * R, 7),
          a: 1, eta: 1, U[0]: 1, U[1]: 2, U[2]: -1}
    t = sum(u[i] * S[i][j] * X[j] / r for i in range(3) for j in range(3))
    vals.append(float(t.subs(at)) * 4 * pi * R**2)
assert isclose(vals[0] / vals[1], 10, rel_tol=1e-2)
print(f"surface term at R = 1e3, 1e4: {vals[0]:.3e}, {vals[1]:.3e}")

# exercise: perfect slip
us = [a / 2 * (U[i] / r + Ux * X[i] / r**3) for i in range(3)]
ps = eta * a * Ux / r**3
assert zero(div(us), out) and all(zero(eta * lap(us[i]) - D(ps, i), out) for i in range(3))
for at in on:
    n = [X[i] / a for i in range(3)]
    assert zero(sum((us[i] - U[i]) * n[i] for i in range(3)), at)
    S = stress(us, ps)
    t = [sum(S[i][j] * n[j] for j in range(3)) for i in range(3)]
    Un = sum(U[i] * n[i] for i in range(3))
    assert all(zero(t[i] + 3 * eta / a * Un * n[i], at) for i in range(3))
# sphere average of n_i n_j is delta_ij/3, so the force is -(3 eta/a) 4 pi a^2 U/3 = -4 pi eta a U
assert 3 * 4 / 3 == 4
print("perfect slip: normal velocity right, tangential stress zero, drag 4 pi eta a U")

# Sutherland's slip factor (1 + 2 eta/beta a)/(1 + 3 eta/beta a) has the limits 1 and 2/3
q = sp.symbols("q", positive=True)                      # q = eta/(beta a)
fac = (1 + 2 * q) / (1 + 3 * q)
assert sp.limit(fac, q, 0) == 1 and sp.limit(fac, q, sp.oo) == sp.Rational(2, 3)
assert 6 * sp.Rational(2, 3) == 4
print("Sutherland (1): factor runs from 6 pi to 4 pi")

# ---------------------------------------------------------------- pressure
n_, V, kT, J = sp.symbols("n V kT J", positive=True)
assert sp.simplify(kT * sp.diff(sp.log(J * V**n_), V) - n_ * kT / V) == 0
print("Z = J V^n gives p = n kT/V")

# ---------------------------------------------------------------- balance
K, Gam, dn, n0 = sp.symbols("K Gamma dn n", positive=True)
Dc = sp.symbols("D")
sol = sp.solve([K * n0 - kT * dn, K * n0 / Gam - Dc * dn], [dn, Dc], dict=True)[0]
assert sp.simplify(sol[Dc] - kT / Gam) == 0
print("balance: D = kT/Gamma, K cancels")

# ---------------------------------------------------------------- numbers, cgs units
k_B, N_A, R_gas = 1.380649e-16, 6.02214076e23, 8.314462618e7
T, visc, rad, rho = 290.0, 0.011, 0.5e-4, 1.0
assert isclose(R_gas / N_A, k_B, rel_tol=1e-6)
Gamma = 6 * pi * visc * rad
Dgrain = k_B * T / Gamma
print(f"Gamma = {Gamma:.4g} g/s, kT = {k_B*T:.4g} erg, D = {Dgrain:.4g} cm^2/s = {Dgrain*86400:.3g} cm^2/day")
assert isclose(Gamma, 1.037e-5, rel_tol=1e-3) and isclose(Dgrain, 3.86e-9, rel_tol=2e-3)
assert isclose(Dgrain * 86400, 3.34e-4, rel_tol=3e-3)
ratio = 0.33 / (Dgrain * 86400)
print(f"sugar 0.33 cm^2/day over grain: {ratio:.0f}")
assert 950 < ratio < 1020

speed = 1e-3
Re = rho * speed * rad / visc
print(f"rho U a / eta = {Re:.2g}")
assert isclose(Re, 5e-6, rel_tol=0.1)

t_flow = rho * rad**2 / visc
mass = 4 * pi / 3 * rad**3 * 1.2                        # grain density 1.2 g/cm^3, an example
vth = sqrt(k_B * T / mass)
tau_p = mass / Gamma
print(f"flow adjusts in {t_flow:.2g} s; mass {mass:.3g} g; one-axis thermal speed {vth:.2g} cm/s; m/Gamma {tau_p:.2g} s")
assert isclose(t_flow, 2.3e-7, rel_tol=0.02) and isclose(mass, 6.3e-13, rel_tol=0.01)
assert isclose(vth, 0.25, rel_tol=0.02) and isclose(tau_p, 6.1e-8, rel_tol=0.02)
assert t_flow > tau_p

wall = 1e9 * k_B * T                                    # 10^9 grains per cm^3, dyne/cm^2
print(f"pressure of 1e9 grains/cm^3: {wall:.2g} dyne/cm^2 = {wall/1.01325e6:.2g} atm")
assert isclose(wall, 4e-5, rel_tol=0.01) and isclose(wall / 1.01325e6, 4e-11, rel_tol=0.02)
radius_ratio = rad / 1e-7
assert 100 < radius_ratio < 1000

# egg albumin, Sutherland 1905, eqs (5), (6): 10^6 B^(1/3) D = 21 for large molecules, D = 7e-7 cm^2/s
assert isclose(27000 ** (1 / 3), 30, rel_tol=1e-9) and isclose(21e-6 / 30, 7e-7, rel_tol=1e-9)

print("PASS")
