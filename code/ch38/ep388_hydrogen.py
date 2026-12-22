"""Numbers of section 38.8 (liquid hydrogen and the two-term formula, 1911). Writes no file."""
import math
from datetime import date

R = 1.985  # cal per gram-atom and degree


def near(value, printed, tol, label):
    assert abs(value - printed) <= tol, (label, value, printed)
    print(f"{label:58s} {value:12.6g}   printed/text {printed}")


def g(u):
    if u > 600:
        return 0.0
    return u * u * math.exp(-u) / (-math.expm1(-u)) ** 2


def one(theta, T):
    return 3 * R * g(theta / T)


def two(theta, T):
    return 1.5 * R * (g(theta / T) + g(theta / (2 * T)))


near(3 * R, 5.96, 0.006, "3R")
near((date(1911, 5, 4) - date(1911, 2, 23)).days, 70, 0, "days, February paper to issue of April paper")
near(0.223 / 5.96, 0.0374, 0.0001, "copper at 23.5 K against 3R (less than 1/20)")

# The thermometer: platinum formula of III p. 313. The constant is printed 0.0021;
# p. 312 (limit 0.0211) and the column of calculated values need 0.0211.
w = lambda T, c=0.0211: 0.583 / math.expm1(110 / T) + c
for T, obs, calc in [(20.45, 0.0237, 0.0238), (22.6, 0.02585, 0.0256), (28.2, 0.0333, 0.0331),
                     (34.1, 0.0443, 0.0452), (56.9, 0.1200, 0.1197)]:
    near(w(T), calc, 0.00006, f"platinum w at {T} (observed {obs})")
    assert abs(w(T) / obs - 1) < 0.022 and abs(w(T, 0.0021) - calc) > 0.018
near(w(273.09), 1.196, 0.001, "platinum w at 273.09 (the value in brackets)")
lead = lambda T: 0.1626 / math.expm1(38 / T) + 0.00070
near(lead(14.39), 0.01315, 0.00006, "lead w at 14.39")
near(lead(56.48), 0.1703, 0.0003, "lead w at 56.48")
slope = (math.log(0.538 / 0.223) / math.log(33.4 / 23.5)) * 0.223 / 23.5
near(slope, 0.0238, 0.0002, "power law: copper dC/dT at 23.5 K, cal/deg^2")
near(slope * 0.2, 0.0048, 0.0001, "effect of 0.2 deg, cal")
near(slope * 0.2 / 0.223 * 100, 2.1, 0.05, "percent of C")

# The lead table, III p. 307 (block of 392.25 g)
M = 392.25 / 207.1
rows = [(23.0, 2.47, 13.96, 5.66, 5.60, 2.96, 3.00, 1), (28.3, 7.04, 53.0, 7.53, 7.45, 3.93, 3.71, -5),
        (36.5, 1.39, 11.03, 7.94, 7.83, 4.13, 4.38, 4), (37.9, 10.55, 94.5, 8.96, 8.84, 4.67, 4.48, -4),
        (38.1, 2.45, 20.9, 8.55, 8.43, 4.45, 4.50, 1), (85.5, 5.48, 60.3, 11.00, 10.65, 5.62, 5.63, 0),
        (90.2, 5.15, 56.5, 10.98, 10.61, 5.61, 5.67, 1)]
for T, dT, E, WC, WCk, C, curve, diff in rows:
    assert abs(E / dT - WC) < 0.025, (T, E / dT, WC)
    assert abs(WCk / M - C) < 0.01, (T, WCk / M, C)
    d = (curve - C) / C * 100
    print(f"  lead {T:5} K  E/dT {E / dT:6.3f}  C {WCk / M:5.3f}  (curve - C)/C {d:+5.1f}% printed {diff:+d}")
near((4.38 - 4.13) / 4.13 * 100, 6.1, 0.05, "lead 36.5 K, percent (printed +4)")
near(5.66 - 5.60, 0.06, 1e-9, "lead 23 K, vessel share cal/deg")

# Copper against one frequency, V table I
for T, calc, obs in [(88, 3.31, 3.38), (33.4, 0.234, 0.538), (23.5, 0.023, 0.223)]:
    near(one(240, T), calc, 0.008 if T > 50 else 0.0011, f"copper one term 240 at {T}")
near(0.223 / one(240, 23.5), 9.7, 0.1, "observed over calculated at 23.5 K")
near(0.538 / one(240, 33.4), 2.3, 0.05, "observed over calculated at 33.4 K")

# Copper against two terms, V table III
for T, obs, calc in [(88, 3.38, 3.37), (87, 3.33, 3.35), (33.4, 0.538, 0.600), (27.7, 0.324, 0.313), (23.5, 0.223, 0.155)]:
    near(two(320, T), calc, 0.016 if T > 50 else 0.0045, f"copper two terms 320 at {T} (obs {obs})")
near(0.223 / 0.155, 1.44, 0.005, "observed over calculated at 23.5 K, two terms")
near((0.600 - 0.538) / 0.538 * 100, 11.5, 0.1, "33.4 K: calculated above observed, percent")

# Silver, aluminium, lead: largest difference between the printed columns of V
for name, rows, biggest in [("Al", [(2.62, 2.61), (2.52, 2.52), (2.41, 2.42), (0.33, 0.314), (0.25, 0.228)], 0.022),
                            ("Ag", [(4.07, 4.06), (2.90, 2.95), (2.81, 2.79), (2.47, 2.41), (2.26, 2.21), (1.90, 1.91), (1.58, 1.58)], 0.06),
                            ("Pb", [(5.61, 5.65), (5.62, 5.61), (4.45, 4.51), (4.40, 4.43), (3.92, 3.72), (2.96, 3.06)], 0.20)]:
    near(max(abs(a - b) for a, b in rows), biggest, 1e-9, f"{name}: largest difference")

# Fits to the copper values below 100 K (Annalen 1911, p. 411)
cu = [(88, 3.38), (87, 3.36), (87, 3.30), (33.4, 0.538), (27.7, 0.324), (23.5, 0.223)]


def fit(f):
    rms = lambda th: math.sqrt(sum((f(th, T) - c) ** 2 for T, c in cu) / len(cu))
    best = min((100 + 0.5 * i for i in range(801)), key=rms)
    return best, rms(best)


b2, r2 = fit(two)
b1, r1 = fit(one)
near(b2, 320.5, 0.5, "best two-term theta")
near(r2, 0.041, 0.0006, "rms, cal")
near(b1, 233, 0.5, "best one-term theta")
near(r1, 0.169, 0.001, "rms, cal")

# One term set in the middle of the curve against the coldest point
data = {  # name: (anchor T, C), (coldest T, C), factor in the text
    "copper": ((88.0, 3.38), (23.5, 0.223), 8.5), "aluminum": ((88.3, 2.62), (32.4, 0.25), 3.9),
    "KCl": ((86.0, 4.36), (22.8, 0.58), 2.9), "NaCl": ((83.8, 3.82), (25.0, 0.29), 2.1),
    "silver": ((86.0, 4.40), (35.0, 1.58), 1.34), "lead": ((38.1, 4.45), (23.0, 2.96), 1.07)}
for name, ((T1, c1), (T0, c0), text) in data.items():
    lo, hi = 1.0, 2000.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if one(mid, T1) > c1 else (lo, mid)
    near(c0 / one(lo, T0), text, 0.05 if text > 2 else 0.006, f"{name}: observed/calculated, theta {lo:.1f}")


# How fast the heat falls
def p_formula(u):
    return u / math.tanh(u / 2) - 2


for u in (0.5, 2.0, 7.2, 10.2):
    h = 1e-6
    num = -u * (math.log(g(u * (1 + h))) - math.log(g(u * (1 - h)))) / (2 * u * h)
    assert abs(num - p_formula(u)) < 1e-5, (u, num, p_formula(u))
L = math.log(33.4 / 23.5)
pdata = math.log(0.538 / 0.223) / L
near(pdata, 2.5, 0.01, "power from the data, 33.4 to 23.5 K")
near(math.log(one(240, 33.4) / one(240, 23.5)) / L, 6.6, 0.05, "one term 240")
near(math.log(two(320, 33.4) / two(320, 23.5)) / L, 3.86, 0.005, "two terms 320")
lo, hi = 0.1, 20.0
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (lo, mid) if p_formula(mid) > pdata else (mid, hi)
near(lo, 4.4, 0.05, "u with power 2.5")
Tm = math.sqrt(33.4 * 23.5)
near(Tm, 28.0, 0.05, "geometric mean temperature")
near(lo * Tm, 123, 1, "theta with that power")
near(one(lo * Tm, 27.7), 1.4, 0.05, "heat at 27.7 K with that theta (observed 0.324)")

# Diamond, V table VII
for T, obs, calc in [(1169, 5.45, 5.19), (413, 2.66, 2.53), (358, 2.12, 2.07), (306, 1.58, 1.59), (262, 1.14, 1.16),
                     (232, 0.86, 0.87), (205, 0.62, 0.62), (92, 0.03, 0.009), (88, 0.03, 0.006), (42, 0.0, 0.0), (30, 0.0, 0.0)]:
    near(two(1940, T), calc, 0.012 if calc > 0.05 else 0.0012, f"diamond at {T} (obs {obs})")
near((5.45 - 5.19) / 5.45 * 100, 4.8, 0.05, "diamond 1169 K, percent")

# KCl and NaCl from the optical frequencies (tables VIII and IX)
pair = lambda a, b, T: (two(a, T) + two(b, T)) / 2
kcl = [(86, 4.36, 4.40), (76.6, 4.11, 4.10), (70, 3.79, 3.85), (63.2, 3.36, 3.57), (57.6, 3.06, 3.25), (52.8, 2.80, 2.96),
       (48.3, 2.85, 2.67), (39, 1.83, 1.98), (33.7, 1.25, 1.53), (30.1, 0.98, 1.23), (26.9, 0.76, 0.70), (22.8, 0.58, 0.61)]
nacl = [(83.4, 3.75, 3.61), (81.4, 3.54, 3.47), (69, 3.13, 2.94), (67.5, 3.06, 2.87), (28, 0.40, 0.48), (25.5, 0.31, 0.34), (25, 0.29, 0.32)]
for label, a, b, tab in [("KCl", 232.4, 203.2, kcl), ("NaCl", 265.2, 309.3, nacl)]:
    for T, obs, printed in tab:
        calc = pair(a, b, T)
        if abs(calc - printed) > 0.03:
            print(f"  {label} {T} K: formula gives {calc:.3f}, print {printed}, observed {obs}")
            assert (label, T) in (("KCl", 26.9), ("NaCl", 83.4))
near(pair(232.4, 203.2, 26.9), 0.95, 0.005, "KCl 26.9 K, formula (print 0.70)")
near(pair(265.2, 309.3, 83.4), 3.55, 0.005, "NaCl 83.4 K, formula (print 3.61)")
near(1.53 - 1.25, 0.28, 1e-9, "KCl 33.7 K, difference")
near((1.23 - 0.98) / 0.98 * 100, 26, 0.5, "KCl 30.1 K, percent")
near((3.13 - 2.94) / 3.13 * 100, 6.1, 0.05, "NaCl 69 K, percent")
near(4.865e-11 * 4.78e12, 232.4, 0.2, "KCl band 1, beta nu")
near(4.865e-11 * 4.18e12, 203.2, 0.2, "KCl band 2, beta nu")
near((232.4 + 203.2) / 2, 217.8, 1e-9, "mean")


# Energy, derivative and limits
def energy(th, T):
    return 1.5 * R * (th / math.expm1(th / T) + th / 2 / math.expm1(th / (2 * T)))


for T in (20, 88, 300):
    num = (energy(320, T + 1e-4) - energy(320, T - 1e-4)) / 2e-4
    assert abs(num - two(320, T)) < 1e-6
near(two(320, 1e5), 3 * R, 1e-4, "high temperature limit")
ratio = lambda u: (1 + math.exp(u / 2)) / 2
for u in (0.001, 1.0, 10.0):
    kin, pot = u / math.expm1(u), u / 2 / math.expm1(u / 2)
    assert abs(pot / kin / ratio(u) - 1) < 1e-9
near(ratio(10), 74.7, 0.05, "potential over kinetic at T = theta/10")

# Averages over a period of the oscillator
N = 1000
s2 = sum(math.sin(2 * math.pi * i / N) ** 2 for i in range(N)) / N
near(s2, 0.5, 1e-12, "mean of sin^2")

# Cp - Cv with the constants of the table of 1911, Annalen p. 426
for T, text in [(88, 0.014), (273, 0.118)]:
    cv = two(321, T)
    near(cv * cv * T * 1.4e-5, text, 0.001, f"copper Cp - Cv at {T} K")

assert two(321, 23.5) ** 2 * 23.5 * 1.4e-5 < 0.001
near(5.45 - 5.19, 0.26, 1e-9, "diamond 1169 K, difference")

# Printed computed columns against the formula (one constant): largest gap
gaps = {320: [(88, 3.37), (87, 3.35), (33.4, 0.600), (27.7, 0.313), (23.5, 0.155)],
        405: [(88.3, 2.61), (86, 2.52), (83, 2.42), (35.1, 0.314), (32.4, 0.228)],
        222: [(77, 4.06), (53.8, 2.95), (51.4, 2.79), (45.5, 2.41), (42.9, 2.21), (39.1, 1.91), (35, 1.58)],
        92: [(90.2, 5.65), (85.5, 5.61), (38.1, 4.51), (36.8, 4.43), (28.3, 3.72), (23, 3.06)],
        1940: [(358, 2.07), (331, 1.82), (306, 1.59), (222, 0.78), (220, 0.74), (209, 0.65)]}
near(max(abs(two(th, T) - p) for th, rows in gaps.items() for T, p in rows), 0.018, 0.0005, "largest print - formula gap")
near(392.25 / 207.1, 1.894, 0.0005, "gram-atoms of lead")
near(13.96 / 2.47, 5.65, 0.003, "E over rise, lead 23 K")
near(5.60 / (392.25 / 208), 2.97, 0.005, "lead 23 K with atomic weight 208")
near(0.223 - 0.155, 0.068, 1e-9, "copper 23.5 K, observed minus printed computed")
near((3.38 - 3.31) / 3.38 * 100, 2.1, 0.05, "one term at 88 K, percent")
near((3.36 + 3.30) / 2, 3.33, 1e-9, "mean of the two values at 87 K")

# Exercise: entropy difference of two one-term solids
def entropy_gap(th1, th2, T, n=20000):
    a, b = math.log(th1 / T), math.log(th2 / T)   # integral of 3R g(u) du/u from th1/T to th2/T
    h = (b - a) / n
    return 3 * R * h * sum(g(math.exp(a + (i + 0.5) * h)) for i in range(n))


near(entropy_gap(100, 300, 1e6), 3 * R * math.log(3), 1e-6, "S1 - S2 at high T")
near(3 * R * math.log(3), 6.54, 0.005, "3R ln 3, cal per degree")
near(entropy_gap(95, 320, 1e6), 3 * R * math.log(320 / 95), 1e-6, "lead against copper")
near(3 * R * math.log(320 / 95), 7.23, 0.005, "lead against copper, cal per degree")
print("PASS")
