"""Recompute Stefan 1879 (Sitzungsber. 79 II, pp.391-428). Run: python -X utf8 stefan.py
Inputs are the printed numbers. PASS = every printed value is reproduced, except the
listed exceptions, and each exception has the stated explanation."""
T4 = lambda c: (273 + c) ** 4
a = 1.0077              # Dulong-Petit constant as printed p.391
b = 2.146 ** 0.01       # the value the print uses: a^100 = 2.146 (p.413)

def near(x, y, tol, label):
    assert abs(x - y) <= tol, (label, x, y)

def four(x):            # the print drops the decimal point: keep 4 digits
    while x < 1000:
        x *= 10
    return x

def quot(t, diff, base, shell):
    return four(diff / (base ** (t - shell) - 1)), four(diff / (T4(t) - T4(shell)))

# p.392, shell 0 C
obs = [1.74, 2.30, 3.02, 3.88, 4.89, 6.10, 7.40, 8.81, 10.69]
new = [1.66, 2.30, 3.05, 3.92, 4.93, 6.09, 7.42, 8.92, 10.62]
dif = [0.08, 0, -0.03, -0.04, -0.04, 0.01, -0.02, -0.11, 0.07]
dp = [2, -3, -3, -1, 2, 7, 6, -8, 1]
for t, o, p, d in zip(range(80, 241, 20), obs, new, dif):
    near((T4(t) - T4(0)) / 6e9, p, 0.006, ("p392", t))
    near(o - p, d, 1e-9, ("p392 diff", t))
assert sum(map(abs, dp)) == 33 and round(sum(map(abs, dif)) * 100) == 40

# p.401 conduction table and factor 25/27
for u, l, m in [(20, .0665, .062), (100, .3677, .340), (200, .8230, .762), (280, 1.2501, 1.157)]:
    L = 0.00324 * (u + 0.0027 * u * u / 2)
    near(L, l, 0.0002, ("p401", u)); near(25 / 27 * L, m, 0.0015, ("p401b", u))
near(3 * 15 / (0.45 * 9 * 12), 25 / 27, 1e-9, "p401 factor")

# Dulong-Petit quotients: (temperature, difference, printed DP, printed T^4, shell)
rows = [(20 + t, d, p, q, 20) for t, d, p, q in zip(range(100, 201, 20),
        [2.19, 2.96, 3.73, 4.66, 5.74, 7.11], [1911, 1977, 1950, 1947, 1944, 1972],
        [1329, 1363, 1343, 1341, 1345, 1375])]                                      # p.407
rows += [(t, d, p, q, 14.7) for t, d, p, q in [
    (75.1, .03640, 6212, 4648), (96.86, .05442, 6236, 4588), (108.6, .06633, 6327, 4621),
    (121.884, .08075, 6373, 4624), (136.584, .09881, 6432, 4641),                   # p.408
    (63.57, .03084, 6818, 5156), (108.58, .07351, 7014, 5123), (121.77, .08992, 7109, 5157),
    (108.58, .10864 - .04346, 6220, 4542), (121.77, .12960 - .05078, 6231, 4521),   # p.409
    (48.18, .02049, 7044, 5407), (55.55, (.02593 + .02605 + .02605) / 3, 7105, 5418),
    (80.98, (.04820 + .04769) / 2, 7277, 5417)]]                                    # p.410
off_a, off_b = [], []
for t, d, p, q, s in rows:
    near(quot(t, d, a, s)[1], q, 2, ("T^4 quotient", t))
    if abs(quot(t, d, a, s)[0] - p) > 8: off_a.append(t)
    if abs(quot(t, d, b, s)[0] - p) > 8: off_b.append((t, p, round(quot(t, d, b, s)[0])))
print("DP rows off with a=1.0077:", len(off_a), "of", len(rows))
print("DP rows off with a^100=2.146:", off_b)
assert len(off_a) == len(rows) == 19 and off_b == [(48.18, 7044, 7034)]
near((b ** 1615 - b ** 15) / (b ** 115 - b ** 15), 177000, 1000, "p423 DP ratio")
near(0.7756 * 2.146, 1.6644, 0.0001, "p413")
near(a ** 100, 2.1534, 0.0001, "a^100")

# pp.411-420 absolute values
F = (373 / 273) ** 4 - 1
near(135e-12 * 0.45 * 1e14, 6075, 0.5, "p414 A-A'")
near(6075e-14 * 273 ** 4, 0.3374, 0.0001, "p414")
near(0.3475 * F, 0.8635, 0.001, "p414"); near(0.8635 / 0.88, 0.981, 0.001, "p414")
near(5414e-15 * 60 * 0.225 * 1e14, 7313, 5, "p415 A-A'")        # 7309, print 7313
near(7313e-14 * 273 ** 4, 0.4062, 0.0001, "p415")
near(0.4062 * 41 / 40, 0.4163, 0.0001, "p415 A' = A/40")
near(0.4163 * F, 1.0367, 0.003, "p415")                          # 1.0345, print 1.0367
near(0.1982 * 4624e-15 * 60 * 1e14, 5499, 1, "p416")
near(5499e-14 * 273 ** 4, 0.3054, 0.0001, "p416")
near(0.3054 * 1.03, 0.3146, 0.0001, "p416: print 0.3416, digits transposed")
near(0.3146 * F, 0.7818, 0.001, "p416")
near(0.7818 / 0.88, 0.888, 0.001, "p416"); near(0.7961 / 0.88, 0.905, 0.001, "p416; p419 prints 0.915")
near(1 / F, 0.40, 0.005, "p420 H0 fourth power"); near(1 / (2.146 - 1), 0.87, 0.005, "p420 H0 DP")
near(3.35 * 0.1138 * 7.788 / 3 * (10 / 340 - 10 / 596) * 60, 0.7504, 0.001, "p418 iron")

# pp.421-422 Tyndall and Draper
near(122 / 10.4, 11.7, 0.05, "Tyndall"); near((1473 / 798) ** 4, 11.6, 0.05, "Tyndall T^4")
Td = [800, 864, 927, 991, 1055, 1119, 1183, 1247, 1311, 1375, 1439, 1502, 1566]
M = [.87, 1.10, 1.50, 1.80, 2.20, 2.80, 3.70, 5.00, 6.80, 8.60, 10.0, 12.5, 15.5]
q = [round(z / T ** 4 * 1e13) for T, z in zip(Td, M)]
pr = [21, 20, 20, 19, 18, 19, 21, 23, 24, 23, 25, 25]
assert q == [21, 20, 20, 19, 18, 18, 19, 21, 23, 24, 23, 25, 26] and len(pr) == 12
assert q[:5] + q[6:12] == pr[:11]   # one of the two equal 18s is absent; last 25.8 printed 25
near(1.5 ** 4, 5, 0.1, "p422"); near(a ** 400, 21.5, 0.1, "p422"); near(a ** 800, 462.2, 1, "p422")

# pp.422-425 Ericsson
near(242.9 / 3.1, 80, 2, "p423"); near((T4(1615) - T4(15)) / (T4(115) - T4(15)), 805, 2, "p423")
near(3.1 / 929 * 1000, 3.34, 0.005, "p423")
near((T4(215) - T4(15)) / (T4(115) - T4(15)), 3.16, 0.005, "p424")
near((3.16 * 3.1 - 6.5) / (3.16 - 2), 2.84, 0.01, "p424")

# pp.426-427 Sun
for h, p in [(0.4, 5586), (0.04, 10147)]:
    near(273 * (84888 / h) ** .25 - 273, p, 10, "p426")
near(43.5 ** .25, 2.568, 0.001, "p427")
near(2173 * 2.568, 5580, 2, "p427"); near(2273 * 2.568, 5838, 2, "p427")
print("PASS")
