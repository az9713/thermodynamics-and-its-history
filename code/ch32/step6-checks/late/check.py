"""Recompute the numbers in .ignore/step6/ch32/ch32-late.md. No network."""
import datetime
from math import isclose

def near(a, b, tol, what):
    print(f"{what}: computed {a:.5g}, print/report {b}")
    assert abs(a - b) <= tol, what

# 1.2 weekday of the Ramsay letter
assert datetime.date(1892, 11, 20).weekday() == 6  # Sunday
# 2.2 argon share of argon + nitrogen, CIPM-2007
near(0.009332 / (0.780848 + 0.009332) * 100, 1.181, 0.001, "Ar/(Ar+N2) %")
near(0.209790 - 0.0004, 0.209390, 1e-9, "x(O2)")
# 3.1 Ramsay, Collie, Travers: densities (O=16) from bulb data
# O2 weight per cm3 at 0 C, 760 mm: 1.42905 g/l (modern value, agent's input)
def density(V, t, p, w):
    w_o2 = V * 1.42905e-3 * p / 760 * 273.15 / (273.15 + t)
    return 16 * w / w_o2
rows = [  # V, t, p, w, printed, tolerance
    (33.023, 19.43, 763.2, 0.0061, 2.205, 0.01),
    (162.843, 17.07, 764.9, 0.03057, 2.218, 0.01),
    (162.843, 19.8, 730.0, 0.0278, 2.133, 0.01),
]
for i, (V, t, p, w, pr, tol) in enumerate(rows):
    near(density(V, t, p, w), pr, tol, f"helium density row {i}")
near((2.152 + 2.187 + 2.205) / 3, 2.181, 0.0005, "mean of three")
def gamma(lam, t, rho):
    return 1.408 * lam**2 * rho / ((36.04**2) * (273 + t) * 14.479 / (273 + 20.1))
g1 = gamma(98.8, 18.9, 2.218)
near(g1, 1.6276, 0.0002, "gamma first run, printed inputs (print says 1.632)")
print("series mean 1", sum([98.6, 98.6, 97.6, 98.3, 100.0, 98.6, 97.9]) / 7)
near(sum([98.6, 98.6, 97.6, 98.3, 100.0, 98.6, 97.9]) / 7, 98.514, 0.001, "mean half wave 1 (print says 98.8)")
print("gamma with recomputed mean", round(gamma(689.6 / 7, 18.9, 2.218), 4))
near(sum([102.7, 100.7, 101.6, 100.7, 102.6, 101.6, 100.9, 101.1]) / 8, 101.5, 0.05, "mean half wave 2")
near(sum([36.00, 36.03, 36.11, 35.89, 36.16]) / 5, 36.04, 0.005, "mean half wave air")
for t in (18.9, 19.8):
    print(f"gamma second run at {t} C:", round(gamma(101.5, t, 2.133), 4))
near(gamma(101.5, 18.9, 2.133), 1.652, 0.003, "gamma second run")
near(2.13 * 2, 4.26, 1e-9, "atomic weight")
# 3.2 Rayleigh 1896
near((3.2750 + 3.2748 + 3.2741) / 3, 3.2746, 0.00005, "argon weight mean")
near(16 * 3.2746 / 2.6276, 19.940, 0.001, "argon density")
near(8.19 / 8.53, 0.9601, 0.0001, "refractivity ratio of the sample row (print says 0.961)")
near((9.96 - 1.77) - 8.19, 0.0, 0.006, "suction air")
near(8.54 - 0.01, 8.53, 1e-9, "suction argon")
near(sum([0.962, 0.961, 0.961, 0.960]) / 4, 0.961, 0.0001, "refractivity mean")
near(sum([0.147, 0.146, 0.145, 0.146]) / 4, 0.146, 0.0001, "helium 29 July")
near(sum([0.147, 0.147, 0.145, 0.145]) / 4, 0.146, 0.0001, "helium 30 July")
near(3.3 / 200, 0.016, 0.0006, "Bath residue")
print("PASS")
