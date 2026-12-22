"""Checks for section 38.7: a frequency without heat. Prints only; writes no file."""
from itertools import product
from math import exp, pi, sqrt

R = 8.31e7          # erg per degree and gram-molecule (the value in Lindemann's print)
BETA = 4.86e-11     # h/k, s K
C0 = 3e10           # speed of light, cm/s

def close(a, b, tol, label):
    ok = abs(a - b) <= tol
    print(f"{'ok ' if ok else 'BAD'} {label}: {a:.6g} (expect {b:.6g})")
    assert ok, label

# --- 26 neighbors of a cubic block: exact sum of cos^2 for any direction ---
nb = [n for n in product((-1, 0, 1), repeat=3) if any(n)]
assert len(nb) == 26
for e in [(1, 0, 0), (1, 1, 1), (0.3, -0.5, 0.81)]:
    ee = sum(c * c for c in e)
    s = sum(sum(a * b for a, b in zip(n, e)) ** 2 / (sum(a * a for a in n) * ee) for n in nb)
    close(s, 26 / 3, 1e-12, f"sum cos^2 along {e}")
close(2 + 8 * 0.5 + 8 / 3, 26 / 3, 1e-12, "6+12+8 split")
close(sum(sum(a * a for a in n) for n in nb), 54, 0, "sum of squared distances / s^2")

# --- the factor of (38.361) ---
pre = (2 * pi / sqrt(6)) * (6 / pi) ** (1 / 3)
def factor(N):
    return pre * C0 / N ** (1 / 3)
close(factor(7e23), 1075, 1, "factor, N=7e23")
close(factor(6.3e23), 1114, 1, "factor, N=6.3e23")
close((6 / pi) ** (1 / 3), 1.2407, 1e-4, "d over lattice spacing")
close(factor(7e23) / (6 / pi) ** (1 / 3), 867, 1, "factor with d = spacing")
# d chosen as Einstein; 6 neighbors: sum cos^2 = 2, pairs 6 -> same nu
for z in (6, 26):
    force = z / 3                     # sum cos^2, times a
    kappa_inv = z * 2 / 18            # times a N d^2 / v
    close(force / kappa_inv, 3, 1e-12, f"a-free ratio, z={z}")
# actual distances in the 3x3x3 block, one spring for each
ratio_real = sqrt((26 / 9) / (6 / (6 / pi) ** (2 / 3)))
close(ratio_real, 0.861, 0.001, "nu(real distances)/nu(Einstein)")
close(factor(7e23) / ratio_real, 1249, 2, "factor, real distances")

# --- silver ---
M, rho, kap = 107.9, 10.5, 0.92e-12
base = M ** (1 / 3) * rho ** (1 / 6) * sqrt(kap)
lam = factor(7e23) * base
close(lam * 1e4, 72.7, 0.05, "silver, micrometers")
close(factor(7e23) / (6 / pi) ** (1 / 3) * base * 1e4, 58.6, 0.05, "silver, d = spacing")
close(factor(7e23) / ratio_real * base * 1e4, 84.4, 0.1, "silver, real distances")
close(lam * 1e4 * sqrt(0.84 / 0.92), 69.4, 0.05, "silver, Richards 0.84")
close(lam * 1e4 * sqrt(1.04 / 0.92), 77.3, 0.05, "silver, Richards 1.04")
d = (6 * (M / rho) / (pi * 7e23)) ** (1 / 3)
a = 18 / 26 * (M / rho) / (kap * d * d * 7e23)
nu = sqrt(26 / 3 * a * 7e23 / M) / (2 * pi)
close(d, 3.04e-8, 0.005e-8, "d, cm")
close(a, 1.20e4, 0.01e4, "a, dyn/cm")
close(nu, 4.13e12, 0.005e12, "nu from compressibility")
lam_h = C0 / (162 / BETA) * 1e4
close(lam_h, 90.0, 0.05, "from a = 162 K")
close(lam_h / (lam * 1e4), 1.24, 0.005, "ratio 90.0/72.7")
close(90 / 73, 1.23, 0.005, "ratio of printed values")
theta_el = BETA * nu
close(theta_el, 201, 0.5, "theta from compressibility, K")
# copper as a second check of the table (Grueneisen 0.74)
close(factor(7e23) * 63.6 ** (1 / 3) * 8.9 ** (1 / 6) * sqrt(0.74e-12) * 1e4, 53, 0.5, "copper")

# what 24 percent in frequency does to the heat
def g(u):
    return u * u * exp(u) / (exp(u) - 1) ** 2
for T in (35.0, 100.0, 300.0):
    c1, c2 = 5.96 * g(162 / T), 5.96 * g(theta_el / T)
    print(f"    T={T}: C(162)={c1:.3f}  C({theta_el:.1f})={c2:.3f}  ratio {c1 / c2:.2f}")
close(5.96 * g(162 / 35), 1.27, 0.005, "C at 35 K, theta 162")
close(5.96 * g(theta_el / 35), 0.638, 0.002, "C at 35 K, theta from compressibility, unrounded")
close(5.96 * g(201 / 35), 0.634, 0.001, "C at 35 K with the rounded theta = 201 K of the text")
close(C0 / (factor(7e23) * base) / 1e12, 4.13, 0.005, "nu from (38.376), 1e12 per s")

# --- dimensions: m, d, kappa -> nu = C sqrt(d/(m kappa)) ---
# exponents (g, cm, s): m=(1,0,0), d=(0,1,0), kappa=(-1,1,2), nu=(0,0,-1)
al, be, ga = -0.5, 0.5, -0.5
assert (al - ga, be + ga, 2 * ga) == (0, 0, -1)
print("ok  dimensions")

# --- Lindemann ---
# amplitude eta*r/2; energy of one linear swing a*A^2/2
r_, eta_, a_ = 3.0, 0.2, 7.0
close(a_ * (eta_ * r_ / 2) ** 2 / 2, a_ * eta_ ** 2 * r_ ** 2 / 8, 1e-12, "a eta^2 r^2/8")
# x/(e^{x/T}-1) = T - x/2 + x^2/(12 T) - ...
for x_over_T in (0.1, 0.25, 0.5, 1.0):
    exact = x_over_T / (exp(x_over_T) - 1)
    two, three = 1 - x_over_T / 2, 1 - x_over_T / 2 + x_over_T ** 2 / 12
    print(f"    theta/Ts={x_over_T}: exact {exact:.5f}, two terms {two:.5f}, three {three:.5f}")
    assert 0 < exact - two <= x_over_T ** 2 / 12 and abs(exact - three) <= x_over_T ** 4 / 720
N_L = 6.175e23
k_L = sqrt(2 * R) * N_L ** (1 / 3) / (pi * 2 ** (1 / 6))
close(k_L, 3.113e11, 0.002e11, "coefficient times eta (print 3,114e11)")
for cL, eta_exp in ((2.06e12, 0.151), (2.12e12, 0.147), (2.80e12, 0.111)):
    close(k_L / cL, eta_exp, 0.001, f"eta implied by c_L={cL:.3g}")
close(k_L / 2.06e12 / 2, 0.076, 0.001, "amplitude over spacing at 2.06")

def lind(c, Ts, m, V):
    return c * sqrt(Ts / (m * V ** (2 / 3)))
# Nernst III, Table I: (name, M, Ts, V, printed formula value, value from the curve)
tab = [("Pb", 208, 600, 18.3, 1.4, 1.44), ("Ag", 108, 1234, 10.3, 3.3, 3.3),
       ("Zn", 65.4, 691, 9.2, 3.3, 3.6), ("Cu", 63.6, 1357, 7.1, 5.1, 4.9),
       ("Al", 27.1, 930, 10.0, 5.8, 6.0), ("J", 126.9, 386, 25.6, 1.4, 1.5),
       ("KCl/2", 37.2, 1051, 18.9, 4.2, 3.5)]
devs = {}
for name, m, Ts, V, printed, curve in tab:
    v = lind(2.12, Ts, m, V)
    devs[name] = v / curve - 1
    print(f"    {name}: recomputed {v:.3f}, printed {printed}, curve {curve}, dev {100 * devs[name]:+.0f}%")
    if name != "J":
        assert abs(v - printed) <= 0.07, name
close(lind(2.12, 386, 126.9, 25.6), 1.25, 0.005, "iodine by the formula (print 1,4)")
close(lind(2.06, 1234, 108, 10.3), 3.2, 0.05, "silver at 2.06")
close(max(abs(devs[n]) for n in ("Pb", "Ag", "Zn", "Cu", "Al")), 0.086, 0.001, "five metals, largest deviation")
close(devs["KCl/2"], 0.21, 0.005, "half KCl")

# Lindemann p.612: deviations calc/found for 16 listed pairs (Bi has no found value)
p612 = {"Pb": (1.2, 1.4), "Sn": (2.7, 1.8), "Cd": (2.7, 2.1), "Sb": (3.1, 2.3), "Pt": (3.1, 3.1),
        "Ag": (3.3, 3.2), "Zn": (3.7, 3.1), "Mg": (5.1, 5.4), "Cu": (5.3, 4.7), "Al": (6.8, 5.6),
        "Cr": (7.2, 5.9), "J": (2.7, 1.4), "S": (5.5, 3.0), "Si": (10.7, 7.0), "Graphite": (22.6, 19.3),
        "Diamond": (27.3, 20.8)}
q = {k: c / f for k, (f, c) in p612.items()}
print("    p.612 calc/found:", ", ".join(f"{k} {v:.2f}" for k, v in q.items()))
assert len(p612) == 16
close(min(q.values()), 0.52, 0.005, "smallest calc/found (iodine)")
close(max(q.values()), 1.17, 0.005, "largest calc/found (lead)")
close(sum(abs(v - 1) > 0.2 for v in q.values()), 7, 0, "entries off by more than 20 percent")

# Lindemann p.611: dielectric route, no fit
pairs = [(5.12, 4.74, 8.1), (5.41, 4.74, 14.1), (8.87, 5.8, 52.8), (10.62, 5.8, 83.2),
         (17.68, 12.3, 43.6), (19.34, 12.3, 57.2), (9.77, 14.45, -32.6), (12.56, 14.45, -13.4),
         (1.55, 5.6, -72), (3.40, 5.6, -39.3), (49.0, 27.6, 77.6)]
for calc, found, pr in pairs:
    assert abs(100 * (calc / found - 1) - pr) < 0.9, (calc, found, pr)
close(sum(p for *_, p in pairs) / 11, 16.3, 0.05, "mean with quartz negative")
close(sum(abs(p) if p in (-32.6, -13.4) else p for *_, p in pairs) / 11, 24.7, 0.05, "mean with printed plus")
close(sum(abs(p) for *_, p in pairs) / 11, 44.9, 0.05, "mean size of deviations")

# --- Sutherland ---
calc, meas = (425.3, 505.6, 656.9, 754.9), (51.7, 63.4, 82.3, 96.4)
ratios = [c / m for c, m in zip(calc, meas)]
print("    Sutherland ratios", [round(x, 2) for x in ratios])
close(sum(ratios) / 4, 8.00, 0.005, "mean ratio")

# --- exercise: 6 neighbors at the lattice spacing ---
s_kappa = 3.0                                  # kappa = 3 v/(a s^2 N)
nu2 = 2 * s_kappa                              # nu^2 (4 pi^2) kappa s^2 M / v
close(nu2, 6, 1e-12, "6 v/(kappa M s^2)")
f6 = 2 * pi / sqrt(6) * C0 / 7e23 ** (1 / 3)
close(f6, 867, 1, "exercise factor")
close(f6 / factor(7e23), 0.806, 0.001, "exercise ratio")

# silver: the three sources of the frequency (Consequence)
close(3.33e12 * BETA, 162, 0.5, "theta, heats")
close(3.2e12 * BETA, 156, 0.6, "theta, melting point")
close(162 / (4 * 1234), 0.033, 0.001, "dropped term theta/(4 Ts)")
close((factor(7e23) / ratio_real) / (factor(7e23) / (6 / pi) ** (1 / 3)), 1.44, 0.005, "span of three choices")
close(1 / (2 * sqrt(pi)), 0.282, 0.001, "C for Einstein's d")
close(sqrt(6) / (2 * pi), 0.390, 0.001, "C for d = spacing")
for T, pct in ((300.0, 1), (100.0, 12)):
    close(100 * (g(162 / T) / g(theta_el / T) - 1), pct, 0.5, f"heat difference in percent at {T}")

print("PASS")
