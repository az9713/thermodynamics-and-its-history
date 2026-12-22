"""Section 38.1: every number of ch38/ep381.md (H. F. Weber 1875). Writes no file. Last line: PASS."""
from math import isclose, sqrt
import sympy as sp


def near(name, value, target, rel=0.005):
    print(f"{name}: {value:.5g} (text {target})")
    assert isclose(value, target, rel_tol=rel), name


# Situation
near("12 x Regnault diamond", 12 * 0.1469, 1.763)
quad = lambda t: 0.0947 + 0.000994 * t - 0.00000036 * t * t
near("1872 formula, 100/0", quad(100) / quad(0), 2.01)
near("1872 formula, 200/0", quad(200) / quad(0), 2.95)

# Stones and nine groups (pp. 394-399): (t, N, W, heat per gram as printed, C printed)
G = 3.562
assert 446 + 615 + 357 + 402 + 345 + 1397 == 3562
GROUPS = [(-79.7, 294.5, 20.43, 5.736, .0720), (-21.25, 104.0, 7.21, 2.024, .0953),
          (21.41, 124.0, 8.60, 2.414, .1128), (45.35, 285.9, 19.83, 5.568, .1228),
          (71.20, 489.5, 33.94, 9.529, .1339), (99.8, 748.6, 51.92, 14.576, .1461),
          (180.2, 696.1, 115.44, 32.41, .1799), (232.0, 681.3, 165.78, 46.57, .2006),
          (282.0, 903.8, 219.79, 61.70, .2187)]
for i, (t, N, W, q, C) in enumerate(GROUPS):
    assert abs(W / (G * abs(t)) - C) < .00011, t
    if i != 7:
        assert abs(W / G - q) < .005, t
near("slip 165.78/3.562", 165.78 / G, 46.54, 1e-4)
near("group VI, W from N", 748.6 / 14.42, 51.91, 2e-4)
RUNS = [(.0728, .0720, .0711), (.0948, .0960, .0951), (.1132, .1128, .1125), (.1225, .1232, .1228),
        (.1343, .1338, .1335), (.1463, .1460, .1459), (.1800, .1794, .1802), (.2009, .2002, .2007),
        (.2187, .2184, .2190)]
spread = [(max(r) - min(r)) / (sum(r) / 3) * 100 for r in RUNS]
print("spread of runs, percent:", [round(x, 2) for x in spread])
assert round(min(spread), 2) == 0.27 and round(max(spread), 1) == 2.4 and spread[0] == max(spread)

# True heats (p. 400)
H = [-5.736, -2.024, 2.414, 5.568, 9.529, 14.576, 32.41, 46.57, 61.70]
t = [-79.7, -21.2, 21.4, 45.35, 71.2, 99.8, 180.2, 232.0, 282.0]
pts_t = [t[0], t[1], 0.0] + t[2:]
pts_H = [H[0], H[1], 0.0] + H[2:]
LAB = [-50.5, -10.6, 10.7, 33.4, 58.3, 85.5, 140.0, 206.1, 247.0]
GAM = [.0635, .0955, .1128, .1318, .1532, .1765, .2218, .2733, .3026]
steps = []
for i in range(9):
    d = pts_t[i + 1] - pts_t[i]
    steps.append(d)
    assert abs((pts_H[i + 1] - pts_H[i]) / d - GAM[i]) < .00016, LAB[i]
    mid = (pts_t[i + 1] + pts_t[i]) / 2
    if LAB[i] != 247.0:
        assert abs(mid - LAB[i]) < .11, LAB[i]
    else:
        near("midpoint of last step", mid, 257.0, 1e-9)
print("steps:", [round(d, 2) for d in steps])
assert sorted(round(d, 1) for d in steps if d > 50) == [51.8, 58.5, 80.4]
for g, a in zip(GAM, [.762, 1.146, 1.354, 1.582, 1.838, 2.118, 2.662, 3.280, 3.631]):
    assert abs(12 * g - a) < .0006
rate = [(GAM[i + 1] - GAM[i]) / (LAB[i + 1] - LAB[i]) for i in range(8)]
near("last rate with 247", rate[-1], .000716, 1e-3)
near("last rate with 257", (GAM[8] - GAM[7]) / (257 - 206.1), .000576, 1e-3)
near("gamma 206 with 46.54", (46.54 - 32.41) / 51.8, .2728, 3e-4)
near("gamma 257 with 46.54", (61.70 - 46.54) / 50, .3032, 3e-4)
near("10 degrees x rate, share of gamma", 10 * .0006 / .3026, .02, 0.02)
printed_rates = [.000802, .000812, .000837, .000859, .000856]
near("spread of rates -50 to 85", max(printed_rates) / min(printed_rates) - 1, .071, 0.01)

# Lemma (38.2): exact checks on a quartic and a cubic
s, m, d = sp.symbols("s m d", real=True)
mean = lambda f: sp.integrate(f(m + s), (s, -d / 2, d / 2)) / d
assert sp.expand(mean(lambda x: x**4) - m**4 - (m**2 * d**2 / 2 + d**4 / 80)) == 0
# xi^2 = m^2 + d^2/40 gives gamma''(xi) d^2/24, and m^2 < xi^2 < (|m| + d/2)^2
assert sp.expand(12 * (m**2 + d**2 / 40) * d**2 / 24 - (m**2 * d**2 / 2 + d**4 / 80)) == 0
assert 1 / 40 < 1 / 4
assert sp.expand(mean(lambda x: (x - m)**3)) == 0
assert sp.integrate(s**2 / 2, (s, -d / 2, d / 2)) == d**3 / 24

# Size of the curvature term
c2 = -2 * 0.00000036
near("gamma''", c2, -0.00000072, 1e-9)
err = [c2 * w * w / 24 for w in steps]
near("error on 80.4 step", err[6], -0.00019, 0.03)
assert abs(err[6]) / GAM[6] < .001
rel = [abs(e) / g for e, g in zip(err, GAM)]
assert max(rel[:6] + rel[7:]) < .002
assert max(abs(e) for e in err) < .0002 + 1e-9     # a few units of the fourth decimal

# Amplification (38.3)
fac = H[8] / (H[8] - H[7])
near("factor, last step", fac, 4.1, 0.01)
near("half percent, shift of gamma", .005 * H[8] / 50, .0062, 0.01)
near("half percent, share", .005 * fac, .020, 0.03)

# High temperature (pp. 401-404, 414-419)
T = {"Xa": (506.2, 22.34), "Xb": (487.5, 22.71), "XIa": (679.8, 22.16), "XIb": (664.0, 22.50),
     "XIIa": (892.2, 22.63), "XIIb": (900.4, 22.41), "XIIIa": (1036.7, 22.22), "XIIIb": (1020.9, 22.60)}
Tq = {k: a + b for k, (a, b) in T.items()}
print("furnace temperatures:", {k: round(v, 1) for k, v in Tq.items()})
for pair, lo, hi in (("X", 509, 529), ("XI", 686, 702), ("XII", 914, 923), ("XIII", 1043, 1059)):
    assert all(lo <= Tq[pair + x] <= hi for x in "ab")
PAIRS = [(.4438, .4378, .4408), (.4535, .4444, .4489), (.4622, .4557, .4589)]
diff = [(a - b) / c * 100 for a, b, c in PAIRS]
assert [round(x, 1) for x in diff] == [1.4, 2.0, 1.4]
near("105.20 x 5.569", 105.20 * 5.569, 585.9, 1e-4)
near("104.20 x 5.569", 104.20 * 5.569, 580.3, 1e-4)
for g, a in ((.4408, 5.29), (.4489, 5.39), (.4589, 5.51), (.4431, 5.32), (.4529, 5.43), (.4674, 5.61)):
    assert abs(12 * g - a) < .006
near("rate 600-800", (.4489 - .4408) / (806.5 - 606.7), .0000405, 0.003)
near("rate 800-1000", (.4589 - .4489) / (985.0 - 806.5), .0000561, 0.003)
near("1 percent of 229.6", .01 * 229.6, 2.3, 0.01)
near("change of one quotient", .01 * 229.6 / 173.5, .013, 0.02)
near("rise of the three means", .4589 - .4408, .0181, 1e-6)
heats = {"graphite": (158.14, 234.82, 335.05), "diamond": (148.72, 225.11, 324.56)}
dg = [b - a for a, b in zip(heats["graphite"], heats["graphite"][1:])]
dd = [b - a for a, b in zip(heats["diamond"], heats["diamond"][1:])]
near("first difference of differences (print 0,39)", dg[0] - dd[0], .29, 1e-6)
near("second (print 0,78)", dg[1] - dd[1], .78, 1e-6)
near("excess per degree, first", (dg[0] - dd[0]) / 200, .0015, 0.04)
near("excess per degree, second", (dg[1] - dd[1]) / 250, .0031, 0.01)

# Platinum: fit C = a + b (T + T0) to Weber's eight platinum values, pp. 402-403
pt = [(506.2, 22.25, .03454), (487.5, 22.63, .03446), (679.8, 22.04, .03524), (664.0, 22.42, .03518),
      (892.2, 22.81, .03612), (900.4, 22.50, .03615), (1036.7, 22.11, .03672), (1020.9, 22.63, .03665)]
x = [dt + 2 * t0 for dt, t0, c in pt]
y = [c for dt, t0, c in pt]
mx, my = sum(x) / 8, sum(y) / 8
b = sum((i - mx) * (j - my) for i, j in zip(x, y)) / sum((i - mx)**2 for i in x)
near("platinum quadratic coefficient", b, .0000041, 0.05)
near("platinum linear coefficient", my - b * mx, .03232, 0.01)

# Verdict (pp. 573-575)
near("seven times", .4408 / .0635, 6.9, 0.01)
for c, w, a in ((.46, 12, 5.52), (.50, 11, 5.50), (.205, 28, 5.74), (.2055, 28, 5.754)):
    near("atomic heat", c * w, a, 1e-3)

# Weber's formula (38.5), (38.6)
A, B, q, h, K = sp.symbols("A B q h K", positive=True)
g = A - B * (1 + h * K) * sp.exp(-q * K)
assert sp.simplify(sp.diff(g, K) - B * sp.exp(-q * K) * ((q - h) + q * h * K)) == 0
assert g.subs(K, 0) == A - B and sp.limit(g, K, sp.oo) == A
assert 273 - 80 == 193

# Exercise: the step from 99.8 to 180.2 degrees
near("quotient", (H[6] - H[5]) / 80.4, .2218, 3e-4)
near("curvature term, share", abs(c2) * 80.4**2 / 24 / .2218, .00087, 0.02)
near("gamma(140) by the lemma", (H[6] - H[5]) / 80.4 - c2 * 80.4**2 / 24, .22201, 3e-4)
near("largest curvature that reaches 1 percent", .01 * .2218 * 24 / 80.4**2, .0000082, 0.02)
near("ratio to the 1872 curvature", .0000082 / .00000072, 11.4, 0.01)
# After review: Table 1 to 0.001 and 0.0001
unit = [.001] * 6 + [.01] * 3                  # last printed decimal of W/G
assert all(abs(round(W / G / u) - round(q / u)) <= 1 for i, ((t, N, W, q, C), u)
           in enumerate(zip(GROUPS, unit)) if i != 7)
assert max(abs(round(W / (G * abs(t)), 4) - C) for t, N, W, q, C in GROUPS) < .0001 + 1e-9
near("W/G group IV", 19.83 / G, 5.567, 1e-4)
near("W/G group V", 33.94 / G, 9.528, 1e-4)
near("C group V", 33.94 / (G * 71.20), .1338, 4e-4)
near("C group IX", 219.79 / (G * 282.0), .2188, 3e-4)

# Curvature from the second differences of Table 2, last value placed at 257.0
X = LAB[:8] + [257.0]
curv = [2 * ((GAM[i + 2] - GAM[i + 1]) / (X[i + 2] - X[i + 1]) - (GAM[i + 1] - GAM[i]) / (X[i + 1] - X[i]))
        / (X[i + 2] - X[i]) for i in range(7)]
print("curvature from Table 2:", [f"{c:.2g}" for c in curv])
assert max(range(7), key=lambda i: abs(curv[i])) == 6 and X[7] == 206.1
near("largest curvature, near 206", abs(curv[6]), 3.5e-6, 0.02)
near("ratio to the 1872 curvature (about five)", abs(curv[6] / c2), 4.8, 0.02)
near("term on the 51.8 step, share", abs(curv[6]) * steps[7]**2 / 24 / GAM[7], .0014, 0.03)
near("term on the first step with 1872, share", rel[0], .0016, 0.03)
assert max(rel) < .002

# Temperature ranges of the four pairs of high runs, rounded to the degree
for pair, lo, hi in (("X", 510, 529), ("XI", 687, 702), ("XII", 915, 923), ("XIII", 1044, 1059)):
    got = sorted(int(Tq[pair + x] + .5) for x in "ab")
    assert got == [lo, hi], (pair, got)

print("PASS")
