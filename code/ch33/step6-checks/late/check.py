"""Recompute the numbers in .ignore/step6/ch33/ch33-late.md. Last line: PASS."""
from math import pi, sin, cos, isclose, exp

lam, A, sig, tau, c = 1.7, 0.6, 0.03, 2.5, 3.0

# Planck 1: absorbed energy, three printed forms
al = 3 * lam**3 * A / (16 * pi**3)          # alpha at cos = 1
assert isclose(16*pi**4*al**2/(3*lam**3), pi*al*A)
assert isclose(pi*al*A, 3*lam**3*A**2/(16*pi**2))

# Planck 2: invert tau = 2 pi sqrt(L/K), sigma = 16 pi^4/(3 lam^3 K), lam = c tau
lam2 = c * tau
K = 16*pi**4 / (3*lam2**3*sig)
L = K * tau**2 / (4*pi**2)
assert isclose(K, 16*pi**4/(3*sig*c**3*tau**3))     # correct K
assert isclose(L, 4*pi**2/(3*c**3*sig*tau))
assert not isclose(K, 16*pi/(3*c**3*sig*tau**3))    # printed K is a misprint
# equation (31): divide L f'' + (2K/3c^3 L) f' + K f by L
assert isclose(2*K/(3*c**3*L*L), 2*sig/tau)
assert isclose(K/L, 4*pi**2/tau**2)
assert isclose(1/L, 3*c**3*sig*tau/(4*pi**2))

# Planck 3: u = 4 pi Kint/c, Kint = 2 K_nu, K_nu = nu^2 U / c^2
nu, U = 4.0, 0.7
assert isclose(4*pi*(2*nu**2*U/c**2)/c, 8*pi*nu**2*U/c**3)

# Boltzmann III: (g) = (b) applied to (c), (d)
D, k, T, th = 1.3, 0.37, 2.0, 0.8
f = lambda t: -2*D*sin(k*pi)*sin(2*k*pi*t/T + pi*k - th)
ph = lambda t: D*cos(2*pi*k*t/T - th)
for t in (0.0, 0.3, 1.9):
    g = -D*cos(2*pi*k*t/T + th) - 2*D*sin(pi*k)*sin(2*pi*k*t/T - pi*k + th)
    assert isclose(-ph(-t) - f(-t), g)
    assert isclose(f(-t), 2*D*sin(k*pi)*sin(2*k*pi*t/T - pi*k + th))  # (e)

# Maxwell Art. 793: energy flux / energy density = velocity
v = 83.4 / 0.0000000882                      # ft/s
assert round(v*0.3048/1e8, 2) == 2.88

# Lebedew p. 454-455
assert round(0.0000308/0.0000258, 2) == 1.19
assert round(0.0000017/0.0000258, 2) == 0.07
assert round(7.74e5/3e10, 7) == 0.0000258
E = 1.55*3.61*4.18e7/300
assert round(E/1e5, 2) == 7.80                # printed 7.74
assert round(1.54*3.61*4.18e7/300/1e5, 2) == 7.75
print("E from printed factors:", round(E/1e5, 3), "e5 erg/s; printed 7.74e5")
# Rubens p. 586: c2 from 14500 to 26000 micron*K at 1000 K; printed 1/12 and 36 per cent
assert 1e-5 < exp(-11500/1000) < 1.1e-5
assert round(100*(1-exp(-11500/32000))) == 30
# Lebedew p. 456: row "Berechnet" = zero-thickness extrapolation, thickness ratio 5
assert abs((5*1.3-1.8)/4 - 1.2) < 0.05 and abs((5*1.2-1.5)/4 - 1.1) < 0.05
# Nichols and Hull p. 261: (observed - calculated)/calculated in per cent
d = [round(100*(o-c_)/c_, 1) for o, c_ in ((7.01, 7.05), (6.94, 6.86), (6.52, 6.48))]
assert d == [-0.6, 1.2, 0.6]      # printed -0.6, +1.1, -0.6
print("PASS")
