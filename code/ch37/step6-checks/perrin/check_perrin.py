"""Recompute Perrin's printed tables (ch37, task perrin). Reads nothing, writes nothing."""
from math import pi, log, exp, sqrt, erf, degrees

R, g = 83.2e6, 981.0          # Perrin's R (erg/K) and g
F_PERRIN = 29e13              # N e in e.s.u. (memoir p. 18, CR 147 p. 594)
N_MODERN = 6.02214076e23


def fit(h, n):
    """Least-squares slope of ln n against height (cm); returns slope, standard error."""
    x = [v * 1e-4 for v in h]
    y = [log(v) for v in n]
    k = len(x)
    xm, ym = sum(x) / k, sum(y) / k
    sxx = sum((a - xm) ** 2 for a in x)
    b = sum((a - xm) * (c - ym) for a, c in zip(x, y)) / sxx
    res = sum((c - ym - b * (a - xm)) ** 2 for a, c in zip(x, y))
    return -b, sqrt(res / (k - 2) / sxx)


def N_height(h, n, a_um, dd, T=293.0):
    s, se = fit(h, n)
    s, se = abs(s), se
    N = R * T * s / (4 / 3 * pi * (a_um * 1e-4) ** 3 * g * dd)
    return N, N * se / s


print("1. Height tables: N/1e22 by log-linear fit, +- = scatter of the points (modern estimate)")
tables = {
    "T1 a=.14 (dd assumed .207)": ([0, 25, 50, 75, 100], [200, 170, 146, 116, 100], .14, .207),
    "T2 a=.212 planes 5,35,65,95": ([5, 35, 65, 95], [100, 47, 22.6, 12], .212, .2067),
    "T2 with CR 21 Sep step 40um": ([0, 40, 80, 120], [100, 47, 22.6, 12], .212, .2067),
    "T3 a=.29 (dd .30)": ([5, 15, 25, 35], [100, 43, 22, 10], .29, .30),
    "T5 mastic a=.52": ([0, 6, 12, 18], [1880, 940, 530, 305], .52, .063),
}
res = {}
for name, args in tables.items():
    N, dN = N_height(*args)
    res[name] = N
    print(f"   {name:32s} {N/1e22:6.1f} +- {dN/1e22:4.1f}")
T2 = res["T2 a=.212 planes 5,35,65,95"]
assert abs(T2 / 1e22 - 70.5) < 2.0, T2
assert res["T2 with CR 21 Sep step 40um"] / 1e22 < 56

# geometric rows as printed
for first, ratio_printed in ((100, [100, 48, 23, 11.1]),):
    q = 0.48
    assert [round(100 * q ** i, 1) for i in range(4)] == [100.0, 48.0, 23.0, 11.1]
print("   geometric row 100,48,23,11.1 = 0.48**i; Le Radium prints 46 for 48 (misprint)")

# consecutive-ratio scatter for T2 (second form of method b)
obs = [100, 47, 22.6, 12]
r = [log(obs[i] / obs[i + 1]) for i in range(3)]
m = sum(r) / 3
sem = sqrt(sum((v - m) ** 2 for v in r) / 2 / 3)
print(f"   T2 step ratios ln: {[round(v, 3) for v in r]}, mean {m:.3f} +- {sem:.3f} ({100*sem/m:.1f} %)")

print("2. Sensitivity and derived constants")
print(f"   radius +1 % -> N {100*(1.01**-3-1):+.2f} %")
assert abs(1.01 ** -3 - 1 + 0.0294) < 0.001
N = 70.5e22
for label, val, printed in (("e/1e-10", F_PERRIN / N * 1e10, 4.11), ("n/1e19", N / 22400 / 1e19, 3.15),
                            ("alpha/1e-16", 3 * R / 2 / N * 1e16, 1.77), ("w0/1e-13", 3 * R / 2 / N * 273 * 1e13, 0.48),
                            ("O2/1e-24", 32 / N * 1e24, 45.4), ("H/1e-24", 1.008 / N * 1e24, 1.43)):
    print(f"   {label:12s} computed {val:.3f} printed {printed}")
    assert abs(val / printed - 1) < 0.01
print(f"   70.5e22 / modern = {N/N_MODERN:.3f}; 6.7e23 -> {6.7e23/N_MODERN:.3f}; 68.3e22 -> {68.3e22/N_MODERN:.3f}")
print(f"   1911: e from 68.3 = {F_PERRIN/68.3e22*1e10:.2f}, from 68.8 = {F_PERRIN/68.8e22*1e10:.2f} (printed 4.25, 4.21)")
print(f"   mean of five series {sum([65, 75, 65, 72, 70])/5:.1f} only if series 1 is taken as 65 (printed range 50-80)")

print("3. May 1908 (CR 146)")
print(f"   49.299 + 0.287 = {49.299+0.287:.3f}: the printed '49,586 cm3' equals the sum of the two masses")
a = (3 * 9.80e-15 / (4 * pi * 1.35)) ** (1 / 3)
s, _ = fit([0, 25, 50, 75, 100], [200, 170, 146, 116, 100])
N1908 = R * 293 * abs(s) / (9.80e-15 * g * (1 - 1 / 1.35))
print(f"   a = {a*1e4:.3f} um (printed 0.12); N from the five counts {N1908/1e22:.1f}e22 (printed 67)")
assert abs(a * 1e4 - 0.12) < 0.005 and abs(N1908 / 67e22 - 1) < 0.05

print("4. p. 44 pinhole readings")
low = "3203225312 3110334344 0313142213 1122301343 0221021324".split()
up = "2100113100 0200001220 2133100030 1021001010 1102410101".split()
sl, su = sum(int(c) for s_ in low for c in s_), sum(int(c) for s_ in up for c in s_)
print(f"   lower {sl}, upper {su}, ratio {sl/su:.2f} (emulsion not identified)")

print("5. Displacements, p. 77: N = tau R T / (3 pi a zeta xi^2), T = 290, a = .212 um")
series = {1: (0.011, [(30, 8.9, 50.2, 66), (60, 13.4, 113.5, 59), (90, 14.2, 128, 78), (120, 15.2, 144, 89)], 73),
          2: (0.012, [(30, 8.4, 45, 68), (60, 11.6, 86.5, 70.5), (90, 14.8, 140, 71), (120, 17.5, 195, 62)], 68)}
bad = []
for k, (zeta, rows, mean_p) in series.items():
    for t, mean_r, xi2, Np in rows:
        Nc = t * R * 290 / (3 * pi * .212e-4 * zeta * xi2 * 1e-8) / 1e22
        ray = 2 / pi * mean_r ** 2
        print(f"   s{k} {t:3d}s N {Nc:5.1f} (printed {Np}); (2/pi)mean^2 = {ray:6.1f} (printed xi^2 {xi2})")
        if abs(Nc / Np - 1) > 0.02:
            bad.append((k, t))
        assert abs(ray / xi2 - 1) < 0.025
    m = sum(x[3] for x in rows) / 4
    assert abs(m - mean_p) < 0.6, m
# two rows do not follow from the printed xi^2: s1 120 s (needs xi^2 148 = (2/pi)mean^2), s2 90 s (71 fits zeta .011)
assert bad == [(1, 120), (2, 90)], bad
print(f"   four series (80,73,68,56) mean {sum([80,73,68,56])/4:.2f}; printed 'exactement 70': NOT reproduced")
print(f"   two best (73,68) {(73+68)/2:.1f}; with 94 for the preliminary {sum([94,73,68,56])/4:.2f}")
mastic = [57, 69, 64, 65, 67, 64, 70, 88]
print(f"   p. 80 mastic table mean {sum(mastic)/8:.1f}, with 200-grain series 77: {(sum(mastic)+77)/9:.1f} (printed 72-74)")

print("6. CR 147 p. 1045 root-of-time row")
print("  ", [round(6.7 * sqrt(k), 2) for k in (1, 2, 3, 4)], "printed 6.7 9.46 11.6 13.4")

print("7. p. 82 Gaussian bins of 1.7 um (|x|), calculated vs printed")
found = {1: [38, 44, 33, 33, 35, 11, 14, 6, 5, 2], 2: [48, 38, 36, 29, 16, 15, 8, 7, 4, 4]}
calc = {1: [48, 43, 40, 30, 23, 16, 11, 6, 4, 2], 2: [44, 40, 35, 28, 21, 15, 10, 5, 4, 2]}
for k, xi2 in ((1, 50.2), (2, 45.0)):
    xi, tot = sqrt(xi2), sum(found[k])
    mine = [tot * (erf((i + 1) * 1.7 / xi / sqrt(2)) - erf(i * 1.7 / xi / sqrt(2))) for i in range(10)]
    print(f"   s{k} found total {tot}, printed calc total {sum(calc[k])}; mine {[round(v) for v in mine]}")
    print(f"      max |mine - printed| = {max(abs(a_-b) for a_, b in zip(mine, calc[k])):.1f}")

print("8. p. 84 target test, rho = 7.16 um")
obs = [24, 76, 90, 67, 45, 34, 20, 4, 5]
prn = [27, 71, 84, 76, 54, 30, 14, 5, 4]
edges = [0, 2, 4, 6, 8, 10, 12, 14, 16, 1e9]
mine = [365 * (exp(-(edges[i] / 7.16) ** 2) - exp(-(edges[i + 1] / 7.16) ** 2)) for i in range(9)]
assert sum(obs) == 365 and sum(prn) == 365
print("   mine", [round(v) for v in mine], " max diff", round(max(abs(a_ - b) for a_, b in zip(mine, prn)), 1))
print(f"   2/sqrt(pi) = {2/sqrt(pi):.4f} (printed 9/8 = 1.125); 6.4 um -> rho {6.4*2/sqrt(pi):.2f} (printed 7.21)")

print("9. Large spheres (CR 149 p. 551, memoir pp. 90-91)")
for T, z in ((298, 0.00890), (293, 0.01002)):
    zeta = 1.28 * z
    xi = sqrt(60 * R * T / (N * 3 * pi * 5.75e-4 * zeta))
    alpha = sqrt(60 * R * T / (N * 4 * pi * zeta * 6.5e-4 ** 3))
    print(f"   T={T}: mean horizontal disp. {sqrt(pi/2)*xi*1e4:.2f} um/min, |x| mean {sqrt(2/pi)*xi*1e4:.2f}; "
          f"rms rotation {degrees(alpha):.1f} deg/min (printed 2.50 um, 14 deg)")
print(f"   N from 14.5 vs 14 deg: {70.5*(14/14.5)**2:.1f}e22 (printed 65)")
assert abs(70.5 * (14 / 14.5) ** 2 - 65) < 1

# p. 90-91 theory values are not reproduced with zeta = 1.28 x water; they would need zeta near 0.0100 poise
xi25 = sqrt(60 * R * 298 / (N * 3 * pi * 5.75e-4 * 1.28 * 0.0089))
assert abs(sqrt(pi / 2) * xi25 * 1e4 - 2.32) < 0.02
print(f"   with observed 2.35 um the 25 C theory gives N = {70.5*(2.32/2.35)**2:.0f}e22 (printed 78)")
assert abs((57+64+67+70)/4 - 64.5) < 0.01
print(f"   mastic: series means 64.5, 71.5, 77 -> {(64.5+71.5+77)/3:.1f}")

print("10. Small printed numbers")
print(f"   O2 rms speed at 0 C: {sqrt(3*R*273/32)/100:.0f} m/s (p. 19 prints 435)")
print(f"   4^10 = {4**10} (p. 57 prints 'deux millions' for 1/4 per 6 um at 60 um)")
print(f"   N e = {96550*3e9/1e13:.2f}e13 (rounded to 29)")

print("PASS")
