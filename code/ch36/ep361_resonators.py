"""Numbers and proof checks of section 36.1. Prints them; writes no file. Ends with PASS."""
from math import exp, expm1, isclose, pi

import sympy as sp
from mpmath import mp, mpf, quad, inf

R, c = 8.31e7, 3e10                  # Planck's prints (Chapter 34); not printed by Einstein in 1905
beta = 4.866e-11                     # Einstein 1905, p. 136
alpha_print, alpha = 6.10e-56, 6.10e-57   # p. 136 as printed; value that p. 137 needs
N_print = 6.17e23                    # p. 137
h, k = 6.55e-27, 1.346e-16           # (34.361)


def show(name, value, target=None, rel=5e-3):
    print(f"{name}: {value:.5g}")
    if target is not None:
        assert isclose(value, target, rel_tol=rel), (name, value, target)


print("-- section 2 of the paper")
show("N with 6.10e-57", beta / alpha * 8 * pi * R / c**3, N_print)
show("N with printed 6.10e-56", beta / alpha_print * 8 * pi * R / c**3, 6.17e22)
show("alpha from printed N (exercise)", 8 * pi * R * beta / (N_print * c**3), alpha)
show("alpha = 8 pi h/c^3", 8 * pi * h / c**3, alpha)
show("mass of H, 1/N", 1 / N_print, 1.62e-24)
show("R/N", R / N_print, k, 2e-3)
show("8 pi R beta", 8 * pi * R * beta)
x_, y_, z_ = sp.symbols("h k c", positive=True)
assert sp.simplify((8 * sp.pi * x_ / z_**3) / (x_ / y_) - 8 * sp.pi * y_ / z_**3) == 0

print("-- 300 degrees")
T = 300.0
numax = c / 0.5e-4
cut = 8 * pi * k * T * numax**3 / (3 * c**3)
total = 8 * pi**5 * k**4 * T**4 / (15 * h**3 * c**3)
mp.dps = 20
x_int = quad(lambda x: x**3 / mp.expm1(x), [0, 1, 10, 50, inf])
show("Planck integral / (pi^4/15)", float(x_int / (mp.pi**4 / 15)), 1.0, 1e-10)
show("classical up to 0.5 micron, erg/cm^3", cut, 2.71, 5e-3)
show("Planck, all frequencies, erg/cm^3", total, 5.72e-5)
show("ratio", cut / total, 4.7e4, 1e-2)
show("h nu/kT at 0.5 micron", h * numax / (k * T))
lo, hi = 1e-6, 1.0
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if expm1(mid) / mid < 1.01 else (lo, mid)
show("x where classical/Planck = 1.01", lo, 0.0199, 2e-3)
show("wavelength there at 300, cm", h * c / (lo * k * T), 0.245, 1e-2)

print("-- total without limit: the integral grows as nu_max^3")
for m in (1, 10, 100):
    v = quad(lambda nu: 8 * mp.pi * nu**2 * k * T / c**3, [0, m * numax])
    show(f"up to {m} x nu_max", float(v), cut * m**3, 1e-9)
n_gas = N_print / 22400
nu_eq = (9 * c**3 * n_gas / (16 * pi)) ** (1 / 3)
show("molecules per cm^3 at 0 C, 1 atm", n_gas, 2.75e19, 1e-2)
show("nu at which radiation = gas translation", nu_eq, 5.1e16, 1e-2)
show("its wavelength, cm", c / nu_eq, 5.9e-7, 2e-2)
show("check of equality", (8 * pi * nu_eq**3 / (3 * c**3)) / (1.5 * n_gas), 1.0, 1e-9)

print("-- one resonator, two couplings (white forces)")
m, w0, gg, gr, kT, Uf = 1.3, 7.0, 0.4, 0.15, 2.0, 5.0
G = gg + gr
Dg, Dr = m * gg * kT, m * gr * Uf


def spec(power):                        # (1/2 pi) int 2D w^power / m^2 |...|^2 dw over all w
    f = lambda w: w**power / ((w0**2 - w**2) ** 2 + (G * w) ** 2)
    pts = [0, w0 - 3 * G, w0 - G / 2, w0, w0 + G / 2, w0 + 3 * G, 3 * w0, inf]
    return float(2 * (Dg + Dr) / m**2 * quad(f, pts, maxdegree=8) / mp.pi)


v2, x2 = spec(2), spec(0)
U = m * v2 / 2 + m * w0**2 * x2 / 2
show("U from the spectrum", U, (gg * kT + gr * Uf) / G, 1e-6)
show("m<v^2> / m w0^2<x^2>", v2 / (w0**2 * x2), 1.0, 1e-6)
Pg = Dg / m - gg * m * v2
show("power gas -> resonator", Pg, gg * gr * (kT - Uf) / G, 1e-5)
show("power resonator -> field", -(Dr / m - gr * m * v2), Pg, 1e-5)

print("-- premise (d): a force with the spectrum of (36.1), u ~ w^2 (cut off by exp(-w))")
C = lambda s: mp.re(2 / (1 - 1j * s) ** 3)        # = int_0^oo w^2 e^-w cos(ws) dw
assert abs(C(0.7) - quad(lambda o: o**2 * mp.exp(-o) * mp.cos(0.7 * o), [0, 10, 40, inf])) < 1e-12
absint = 2 * quad(lambda s: abs(C(s)), [0, 1, 10, inf])
for L in (10, 100, 1000):
    part = 2 * quad(C, [0, 1, 3, 10, L])
    show(f"int of C over |s| < {L}", float(part))
    assert abs(part) < 5 / L**2
assert absint > 1

print("-- premise (d): colored force, falling damping; U -> D(w0)/(m Gamma)")
spec_w = lambda o: (o / w0) ** 2 * mp.exp(-((o - w0) / (3 * w0)) ** 2)   # 1 at w0, cut off far above
errs = []
for Gm in (0.4, 0.2, 0.1, 0.05):
    f = lambda o: spec_w(o) * (o**2 + w0**2) / ((w0**2 - o**2) ** 2 + (Gm * o) ** 2)
    pts = [0, w0 - 3 * Gm, w0 - Gm / 2, w0, w0 + Gm / 2, w0 + 3 * Gm, 3 * w0, 12 * w0, inf]
    ratio = float(2 * quad(f, pts, maxdegree=8) / mp.pi / 2 * Gm)       # U / (D/(m Gamma)) with D = m = 1
    errs.append(abs(ratio - 1))
    show(f"Gamma/w0 = {Gm / w0:.4f}: U m Gamma / D", ratio)
assert all(1.7 < a / b < 2.3 for a, b in zip(errs, errs[1:]))   # error proportional to Gamma/w0

print("-- matter with a number of resonators that grows like nu_m^2")
shares = [(1.5 * 10 + v**2) / (1.5 * 10 + v**2 + 8 * pi * v**3 / 3) for v in (1e1, 1e3, 1e5)]
assert shares[0] > shares[1] > shares[2] and shares[2] < 2e-6

print("-- time means of a free oscillation; canonical oscillator")
t, w, A, Th, q, p, mm = sp.symbols("t omega A Theta q p m", positive=True)
xt = A * sp.cos(w * t)
kin = sp.integrate(mm * sp.diff(xt, t) ** 2 / 2, (t, 0, 2 * sp.pi / w)) * w / (2 * sp.pi)
pot = sp.integrate(mm * w**2 * xt**2 / 2, (t, 0, 2 * sp.pi / w)) * w / (2 * sp.pi)
assert sp.simplify(kin - pot) == 0
Z = sp.integrate(sp.exp(-q**2 / (2 * Th)), (q, -sp.oo, sp.oo))
assert sp.simplify(sp.integrate(q**2 / 2 * sp.exp(-q**2 / (2 * Th)), (q, -sp.oo, sp.oo)) / Z - Th / 2) == 0
print("PASS")
