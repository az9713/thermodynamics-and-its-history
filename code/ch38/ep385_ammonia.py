"""Section 38.5: every number of ch38/ep385.md (ammonia, 1905 to 1908). Writes no file. Last line: PASS."""
from math import isclose, log10, sqrt
import sympy as sp


def near(name, value, target, rel=0.005):
    print(f"{name}: {value:.5g} (text {target})")
    assert isclose(value, target, rel_tol=rel), name


def solve(f, lo, hi):
    """Bisection for an increasing function f."""
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if f(m) > 0 else (m, hi)
    return lo


KAPPA = sqrt(0.25 * 0.75**3)
near("kappa", KAPPA, 3 * sqrt(3) / 16, 1e-12)
near("kappa, rounded", KAPPA, 0.3248, 2e-4)


def y_exact(Kp, P=1.0):
    return solve(lambda y: y / (1 - y)**2 - KAPPA * Kp * P, 0.0, 1 - 1e-12)


# (38.242): K_p from partial pressures
y, P = sp.symbols("y P", positive=True)
Kp = y * P / (sp.sqrt(P * (1 - y) / 4) * (3 * P * (1 - y) / 4)**sp.Rational(3, 2))
assert abs(float((Kp - y / (sp.sqrt(27) / 16 * (1 - y)**2 * P)).subs({y: 0.3, P: 7}))) < 1e-12

# (38.244), (38.245): convexity of G along the reaction, Cauchy-Schwarz gap positive
xi = sp.symbols("xi", positive=True)
n = [1 - xi, 3 - 3 * xi, 2 * xi]
nu = [-1, -3, 2]
second = sum(v**2 / m for v, m in zip(nu, n)) - sum(nu)**2 / sum(n)
assert all(float(second.subs(xi, k / 100)) > 0 for k in range(1, 100))
G = sum(m * sp.log(m / sum(n)) for m in n)
assert abs(float((sp.diff(G, xi, 2) - second).subs(xi, 0.37))) < 1e-9
assert abs(float(sum(sp.diff(m * 1, xi) for m in n) - sum(nu))) < 1e-12
assert sp.diff(xi / (2 - xi), xi).subs(xi, 0.5) > 0
# dG/dxi goes to minus infinity at xi = 0 and to plus infinity at xi = 1
dG = sum(v * sp.log(m / sum(n)) for v, m in zip(nu, n))
assert sp.limit(dG, xi, 0, "+") == -sp.oo and sp.limit(dG, xi, 1, "-") == sp.oo

# Nernst's formula (38.247) from (38.121)
C_N, C_H, C_A = 2.6, 2.2, 3.3
S = C_N + 3 * C_H - 2 * C_A
near("sum nu C, Table 10", S, 2.6, 1e-9)
near("24000/(2*4.571)", 24000 / (2 * 4.571), 2625, 2e-4)


def x_th(T, Q=24000, SC=2.6):
    return 0.325 * 10**(Q / (2 * 4.571 * T) - 1.75 * log10(T) - SC / 2)


def x_line(T):
    return 0.325 * 10**(2625 / T - 1.75 * log10(T) - 1.3)


near("T for x=1.2e-4", solve(lambda T: 1.2e-4 - x_line(T), 400, 2000), 871, 2e-3)
near("x at 893", x_line(893), 0.97e-4, 0.01)
near("vol% at 1273", 100 * x_line(1273), 0.00069, 0.01)
near("vol% at 1293 K (1020 C)", 100 * x_line(1293), 0.00063, 0.01)
near("0.012 / formula at 1020", 0.012 / (100 * x_line(1293)), 19, 0.02)
near("0.012 / 0.0048", 0.012 / 0.0048, 2.5, 1e-9)

# Jost's fit (38.248)
jost = lambda T: 10**(3065 / T - 6.918)
near("Jost vol% at 1273", 100 * jost(1273), 0.0031, 0.01)
near("Jost T for 1.2e-4", 3065 / (6.918 + log10(1.2e-4)), 1022.6, 5e-5)
near("heat from the slope", 2 * 4.571 * 3065, 28020, 1e-3)
near("yield factor at 60 atm (small y)", y_exact(jost(1273) / KAPPA, 60) / jost(1273), 60, 0.01)

# Haber 1908, p. 204: found and calculated values, formula (38.249)
T_C = [1000, 930, 850, 800, 750, 700]
found = [1.48, 2.00, 2.79, 3.33, 4.68, 6.8]
calc = [1.45, 1.90, 2.77, 3.60, 4.86, 6.8]


def haber(T):
    return 10**(2215 / T - 3.626 * log10(T) + 3.07e-4 * T + 0.29e-6 * T * T + 4.82)


for t, f, c, vol in zip(T_C, found, calc, [0.0048, 0.0065, 0.0091, 0.0108, 0.0152, 0.022]):
    assert abs(haber(t + 273) * 1e4 / c - 1) < 0.01, (t, haber(t + 273))
    assert abs(100 * y_exact(f * 1e-4) / vol - 1) < 0.01, (t, 100 * y_exact(f * 1e-4))
dev = max(abs(f / c - 1) for f, c in zip(found, calc))
near("largest deviation found/calc", dev, 0.075, 0.01)
for t, v in [(27, 96.32), (327, 1.67), (627, 0.039), (1000, 0.0048)]:
    assert abs(100 * y_exact(haber(t + 273)) / v - 1) < 0.03, (t, 100 * y_exact(haber(t + 273)))
# at 930 degrees the printed 0.0065 is the found value; the formula itself gives 0.0062
near("formula at 930", 100 * y_exact(haber(1203)), 0.0062, 0.005)

# Measured ratios at 1000 degrees
near("0.0048 / 0.0032", 0.0048 / 0.0032, 1.5, 1e-9)
near("Jost / formula", 0.0032 / (100 * x_line(1273)), 4.6, 0.01)
near("Haber / formula", 0.0048 / (100 * x_line(1273)), 6.9, 0.006)

# Thirty atmospheres (machine-text values of 1908)
F = [(700, 6.80, 0.022), (801, 3.56, 0.0116), (901, 2.13, 0.0069), (974, 1.48, 0.0048)]
for t, k, vol in F:
    assert abs(100 * y_exact(k * 1e-4) / vol - 1) < 0.01, t
near("801 against 800 of Table 1", 3.56 / 3.33 - 1, 0.069, 0.02)
near("700 against 700", 6.80 / 6.8, 1.0, 1e-9)
near("nearly one half at 1000", 0.0048 / 0.0031, 1.5, 0.05)
near("a quarter at 700", 0.022 / 0.018, 1.25, 0.03)

# Haber's two-term formula of 1908
T_two = 12000 / (4.57 * (log10(1.2e-4 / KAPPA) + 5.89))
near("two-term T", T_two, 1068, 1e-3)
near("minus 893", 1068 - 893, 175, 1e-9)
near("minus 871", 1068 - 871, 197, 1e-9)

# What the test tests
R = 1.985
# (38.247): ln K' = -Q'/(R T) + 3.5 ln T + const, so the heat at T is Q' + 3.5 R T
qs, rs, ts = sp.symbols("q r t", positive=True)
heat = sp.simplify(rs * ts**2 * sp.diff(-qs / (rs * ts) + sp.Rational(7, 2) * sp.log(ts), ts))
assert sp.simplify(heat - qs - sp.Rational(7, 2) * rs * ts) == 0
near("middle of 685..1040 C, K", (685 + 1040) / 2 + 273, 1136, 5e-4)
near("heat of (38.247) at 1136 K", 24000 + 3.5 * R * 1136, 31900, 1e-3)
Qm = 28020 - 3.5 * R * 1136
near("Q' that gives 28020 at 1136 K", Qm, 20100, 2e-3)
v = 100 * x_th(1273, Q=Qm)
near("vol% with that Q'", v, 0.0003, 0.08)
near("factor below the printed constants", x_th(1273) / x_th(1273, Q=Qm), 2.15, 2e-3)
near("factor below Jost", 0.0032 / v, 10, 0.01)
near("factor below Haber", 0.0048 / v, 15, 0.01)
v1 = 100 * x_th(1273, Q=Qm, SC=0.89)
near("vol% first list, that Q'", v1, 0.0023, 0.02)
near("factor below Haber, first list", 0.0048 / v1, 2, 0.05)
near("21.98 / 4.571", 21.98 / 4.571, 4.81, 1e-3)
near("one tenth in C_NH3", x_th(1273, SC=S - 0.2) / x_th(1273), 1.26, 0.002)
S1 = 1.40 + 3 * 1.23 - 2 * 2.10
near("sum nu C, first list", S1, 0.89, 1e-9)
near("vol% with first list", 100 * x_th(1273, SC=S1), 0.0050, 0.01)
near("factor between lists", x_th(1273, SC=S1) / x_th(1273), 7, 0.03)

# Exercise 38.5: 30 atmospheres, 1000 degrees, K_p = 1.48e-4
K = 1.48e-4
small = KAPPA * K * 30
exact = y_exact(K, 30)
near("small-y yield", small, 1.442e-3, 1e-3)
near("exact yield", exact, 1.438e-3, 1e-3)
near("relative difference", small / exact - 1, 0.0029, 0.02)
near("small-y at 700, 200 atm", KAPPA * 6.8e-4 * 200, 0.044, 0.01)
near("exact at 700, 200 atm", y_exact(6.8e-4, 200), 0.041, 0.01)
print("PASS")
