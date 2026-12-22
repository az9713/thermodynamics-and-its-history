"""Numbers of section 30.2 (two ways to count). Ends with PASS."""
import math
from fractions import Fraction as Fr

R, T0, L, Mw = 8.3145, 273.15, 6009.5, 0.018015
F, eps0, epsr = 96485.332, 8.8541878e-12, 78.4


def near(x, y, tol):
    assert abs(x - y) <= tol, (x, y)


# (30.61) counting identity, exact
for m, n, g in [(7, 3, 2), (1, 9, 3), (0, 5, 4), (5, 0, 2)]:
    a = Fr(n, m + n)
    assert Fr(m + g * n, m + n) == 1 + (g - 1) * a

# (30.65) freezing constant
Kf = R * T0**2 * Mw / L
near(Kf, 1.860, 0.0005)
near(10 * Kf, 18.60, 0.005)          # formal slope per 100 g
near(2 * 273**2 / (100 * 79), 18.87, 0.005)   # van 't Hoff's formula
near(Kf * 1.0 / 18.5, 0.10, 0.002)   # one mole per liter would give i = 0.1

# (30.67) separation of one millionth of the ions of 1 L of 1 mol/L
Q = 1e-6 * F
rad = (3e-3 / (4 * math.pi)) ** (1 / 3)
W = Q**2 / (4 * math.pi * eps0 * epsr * rad)
thermal = 2 * R * 298.15
near(Q, 0.096, 0.001)
near(rad, 0.062, 0.0005)
near(W, 1.7e7, 0.05e7)
near(thermal, 5000, 50)
assert W / thermal > 3400, W / thermal
print(f"Kf={Kf:.4f}  W={W:.4g} J  W/(2RT)={W/thermal:.0f}")

# resolution example of subsection 6
near(0.05 * 1.01, 0.05, 0.001)       # 5 per cent of i is 0.05 in alpha (g = 2)
near(0.01 * 0.01, 0.0001, 1e-12)     # 1 per cent of alpha = 0.01


# (30.69), (30.70)
def i_f(g, a, ph):
    return (1 + (g - 1) * a) * ph


def i_c(g, a, b):
    return 1 + (g - 1) * a * b


for g, a, ph, b in [(2, 0.7, 0.9, 0.8), (3, 0.4, 1.1, 0.6), (4, 1.0, 1.0, 1.0)]:
    near(i_f(g, a, ph) - i_c(g, a, b),
         (ph - 1) * (1 + (g - 1) * a) + (g - 1) * a * (1 - b), 1e-12)
near(i_f(2, 1, 0.93), 1.86, 1e-12)
near(i_c(2, 1, 0.86), 1.86, 1e-12)
for ph in (0.7, 0.93, 0.99):         # agreement line beta = 2 phi - 1
    near(i_f(2, 1, ph), i_c(2, 1, 2 * ph - 1), 1e-12)

# (30.71) pairing only lowers the freezing value
for g in (2, 3):
    for a in (0.0, 0.3, 0.9):
        for y in (0.0, 0.5, 1.0):
            particles = (g * a) + (1 - a) * (1 - y) + (1 - a) * y / 2
            near(particles, 1 + (g - 1) * a - (1 - a) * y / 2, 1e-12)

# (30.72), (30.73): two-stage split
def lam_ratio(a1, a2, uH, uA, uB):
    num = a1 * (1 - a2) * (uH + uA) + a1 * a2 * (2 * uH + 2 * uB)
    return num / (2 * uH + 2 * uB)


for a1 in (0.2, 0.9, 1.0):
    for a2 in (0.0, 0.4, 0.99):
        count = (1 - a1) + 2 * a1 * (1 - a2) + 3 * a1 * a2
        near(count, 1 + a1 + a1 * a2, 1e-12)
        near(1 + 2 * a1 * (1 + a2) / 2, count, 1e-12)
        near(lam_ratio(a1, a2, 7, 2, 2), a1 * (1 + a2) / 2, 1e-12)   # uA == uB
        assert abs(lam_ratio(a1, a2, 7, 2, 3) - a1 * (1 + a2) / 2) > 1e-6

# exercise
i = 0.189 / (Kf * 0.100)
near(i, 1.016, 0.001)
near(0.005 / (Kf * 0.100), 0.027, 0.0005)
rel = math.hypot(0.005, 0.005)
near(rel, 0.0071, 0.0001)
near(rel * 0.016, 0.00011, 0.00001)
print(f"exercise i={i:.4f}")
print("PASS")
