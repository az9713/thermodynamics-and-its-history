"""Numbers and checks of section 36.3: slow exchange and h = 0."""
from math import pi, exp, log, log10, sqrt
import mpmath as mp
import sympy as sp

mp.mp.dps = 25

# the oscillator: z = x' + i w x obeys z' - i w z = F/m when m(x'' + w^2 x) = F
t, w, m = sp.symbols("t w m", positive=True)
x = sp.Function("x")(t)
z = x.diff(t) + sp.I * w * x
assert sp.simplify(z.diff(t) - sp.I * w * z - (x.diff(t, 2) + w ** 2 * x)) == 0

# smooth force 1/(1+t^2): Fourier integral pi exp(-w)
for wt in (0.5, 3, 8):
    val = 2 * mp.quadosc(lambda s: mp.cos(wt * s) / (1 + s * s), [0, mp.inf], omega=wt)
    assert abs(val / (mp.pi * mp.exp(-wt)) - 1) < 1e-10

# the same by the oscillator itself: integrate the equation for a gaussian force (smooth) and compare
def energy_rk(force, w_, a, b, n):
    h = (b - a) / n
    xx, v, s = 0.0, 0.0, a
    f = lambda s, xx, v: (v, force(s) - w_ * w_ * xx)
    for _ in range(n):
        k1 = f(s, xx, v)
        k2 = f(s + h / 2, xx + h / 2 * k1[0], v + h / 2 * k1[1])
        k3 = f(s + h / 2, xx + h / 2 * k2[0], v + h / 2 * k2[1])
        k4 = f(s + h, xx + h * k3[0], v + h * k3[1])
        xx += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        v += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        s += h
    return 0.5 * (v * v + w_ * w_ * xx * xx)


g = lambda s: exp(-s * s)
assert abs(energy_rk(g, 2.0, -8.0, 8.0, 4000) / ((sqrt(pi) * exp(-1.0)) ** 2 / 2) - 1) < 1e-6
jump = lambda s: exp(-s)
assert abs(energy_rk(jump, 3.0, 0.0, 30.0, 30000) / (1 / (2 * (1 + 9))) - 1) < 1e-4

# the jump force: integral F0 tau / (1 + i w tau)
for wt in (1, 10):
    val = mp.quad(lambda s: mp.exp(-s - 1j * wt * s), mp.linspace(0, 40, 80))
    assert abs(val - 1 / (1 + 1j * wt)) < 1e-10

# M(sigma') of the pulse 1/(1+t^2) (tau = 1, strip |Im t| < 1): finite below 1, grows without bound at 1
M = lambda sp_: 2 * mp.quad(lambda v: 1 / abs(1 + (v - 1j * sp_) ** 2), [0, mp.mpf("1e-6"), mp.mpf("1e-3"), 1, mp.inf])
Ms = [M(mp.mpf(1) - mp.mpf(10) ** -k) for k in (1, 3, 5)]
assert Ms[0] < Ms[1] < Ms[2] and Ms[2] - Ms[1] > 4 and Ms[1] - Ms[0] > 4
for wt in (2, 8):                                   # the bound (36.123)
    assert mp.pi * mp.exp(-wt) <= M(mp.mpf("0.9")) * mp.exp(-wt * mp.mpf("0.9"))

# F = (1-t^2)^2 on |t|<1: no jump, no corner; transform 16 j_2(w)/w^2, so energy envelope 1/w^6
u_ = sp.symbols("u")
f = (1 - u_ ** 2) ** 2
for end in (-1, 1):
    assert f.subs(u_, end) == 0 and sp.diff(f, u_).subs(u_, end) == 0 and sp.diff(f, u_, 2).subs(u_, end) == 8
j2 = lambda z: mp.sqrt(mp.pi / (2 * z)) * mp.besselj(2.5, z)
for wt in (3, 17, 60):
    val = mp.quad(lambda v: (1 - v * v) ** 2 * mp.cos(wt * v), mp.linspace(-1, 1, 41))
    assert abs(val - 16 * j2(wt) / wt ** 2) < 1e-15
peak = max(abs(16 * j2(v) / v ** 2) * v ** 3 for v in mp.linspace(1000, 1007, 700))
assert abs(peak / 16 - 1) < 0.01

# 17 March to 13 April 1905
from datetime import date
assert (date(1905, 4, 13) - date(1905, 3, 17)).days == 27

# exercise, w tau = 10
smooth = pi ** 2 * exp(-20)
kink = 1 / 101
assert abs(smooth - 2.03e-8) < 0.01e-8 and abs(kink - 9.90e-3) < 0.01e-3
assert abs(smooth / kink - 2.05e-6) < 0.01e-6
print("smooth/jump at 10:", smooth / kink)

# the example at 0.5 micron, tau = 1e-13 s
wt = 2 * pi * 3e10 / 0.5e-4 * 1e-13
assert round(wt) == 377
assert abs(10 ** (-2 * wt / log(10) + 328) - 3.5) < 0.1
assert 4.5e5 < kink / smooth < 5.5e5
lg = -2 * wt / log(10)
assert round(lg, 1) == -327.5
print("omega tau", wt, "log10 exp(-2 omega tau)", lg)

# Jeans's section 8: period at least 1e-14 s in a cube, two squares per mode
s_over_l3 = 2 * 8 * pi * (1e14) ** 3 / (3 * (3e10) ** 3)
assert abs(s_over_l3 / (16 * pi * 1e12 / 81) - 1) < 1e-12
ratio = s_over_l3 / (3 * 4e19)
assert abs(ratio / (4 * pi / 243e7) - 1) < 1e-12 and abs(ratio - 5.17e-9) < 0.005e-9
RJ = 1.013e6 / (273 * 4e19)
assert abs(RJ - 9.28e-17) < 0.005e-17 and round(RJ / 1.380649e-16, 2) == 0.67

# Jeans's leaking wall: E = (E0 + A e^{-p th}/k)(1 - e^{-k t}) solves dE/dt = A e^{-p th} - k(E-E0)
A, k, E0, q = sp.symbols("A k E0 q", positive=True)
E = (E0 + A * q / k) * (1 - sp.exp(-k * t))
assert sp.simplify(E.diff(t) - (A * q - k * (E - E0))) == 0 and E.subs(t, 0) == 0

# Jeans's (1) is Planck's mean energy solved for 1/T
U, eps, K, T = sp.symbols("U eps K T", positive=True)
Up = eps / (sp.exp(eps / (K * T)) - 1)
assert sp.simplify(K / eps * sp.log(1 + eps / Up) - 1 / T) == 0

# bounds 1 - x/2 <= x/(e^x - 1) <= 1
for xv in [1e-6, 0.01, 0.3, 1, 1.9, 2, 5, 40]:
    r = mp.mpf(xv) / mp.expm1(xv)
    assert 1 - mp.mpf(xv) / 2 <= r <= 1

# total: integral x^3/(e^x-1) = pi^4/15; the total goes as h^-3
I = mp.quad(lambda v: v ** 3 / mp.expm1(v), [0, 1, 10, 60, mp.inf])
assert abs(I / (mp.pi ** 4 / 15) - 1) < 1e-12


def total(h, T=300.0, kB=1.380649e-16, c=2.99792458e10, top=80):
    nu_top = top * kB * T / h
    return mp.quad(lambda n: 8 * mp.pi * n ** 2 / c ** 3 * h * n / mp.expm1(h * n / (kB * T)),
                   mp.linspace(0, nu_top, 9))


h0 = 6.55e-27
assert abs(total(h0 / 10) / total(h0) / 1000 - 1) < 1e-8
# the two limits for one mode: a high mode keeps almost nothing however small h is
assert mp.mpf(100) / mp.expm1(100) < mp.mpf("1e-41")
print("PASS")
