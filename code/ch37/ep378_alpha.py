"""Section 37.8: Rutherford and Geiger 1908, Regener 1909. Every number of the text.

Data are copied from the page images (Proc. R. Soc. A 81, pp. 141-173;
Sitzungsber. Preuss. Akad. 1909, p. 965). Writes no file. Last line: PASS.
"""
from math import pi, sqrt, log, exp, lgamma, factorial, comb

C_LIGHT = 2.998e10          # cm/s; 1 statvolt = 299.8 V
YEAR = 3.156e7              # s


def near(a, b, rel=0.005):
    assert abs(a - b) <= rel * abs(b), (a, b)


def chi2_cdf(x, dof):
    """Lower tail of the chi-square law (series of the lower gamma function)."""
    a, y = dof / 2.0, x / 2.0
    term = total = 1.0 / a
    for n in range(1, 500):
        term *= y / (a + n)
        total += term
    return total * exp(a * log(y) - y - lgamma(a))


# ---- p. 142: the direct effect of one alpha particle --------------------
q = 43000 * 3.4e-10                      # esu
volt = q / 50 * 299.8                    # capacity 50 cm
mm = volt * 10000                        # 10 000 mm per volt
print("p.142 charge %.3g esu, %.3g V, deflection %.2f mm (print 0,3)" % (q, volt, mm))
near(q, 1.46e-5); near(mm, 0.88)
near(q / 2 * 299.8, 2.1e-3, 0.05)        # electroscope of 2 esu
mm2 = 172000 * 3.4e-10 / 50 * 299.8 * 10000   # ions doubled, not halved
print("with 172 000 ions: %.2f mm" % mm2); near(mm2, 3.5, 0.01)

# ---- solid angle --------------------------------------------------------
b = 0.123 / 2                            # radius of the aperture, cm
A = pi * b * b
for r in (350.0, 150.0):
    t = (b / r) ** 2
    lead = t / 4
    # expansion of (1 - (1+t)^-1/2)/2 = t/4 - 3t^2/16 + ...
    rel = 3 * t / 4
    exact = 0.5 * t / (sqrt(1 + t) * (sqrt(1 + t) + 1))   # stable form
    near(exact, lead, 1e-6)
    print("r=%g: A/4 pi r^2 = %.4g, relative excess of the simple form %.2g" % (r, A / (4 * pi * r * r), rel))
    near((lead - exact) / exact, rel, 0.01)
g = 4 * pi * 350 ** 2 / A
print("4 pi r^2/A at 350 cm = %.4g (print 1,25e8), ratio %.3f" % (g, g / 1.25e8))
assert round(g / 1e8, 3) == 1.296
near(g / 1.25e8, 1.036, 1e-3)
near(16 * 350 ** 2 / 0.125 ** 2, 1.254e8, 1e-3)   # diameter 1.25 mm instead of 1.23

# ---- Table 2, p. 154 ----------------------------------------------------
T2 = [(350, .309, 45, 3.06), (350, .154, 25, 3.33), (350, .11, 16, 2.96),
      (150, .055, 49, 3.43), (150, .031, 25, 3.11)]
ratios = []
for r, rho, k, printed in T2:
    mine = 4 * pi * r * r / A * (k / 600) / (rho * 1e-3) / 1e10
    ratios.append(printed / mine)
    print("  T2 r=%d rho=%.3f mg k=%d print %.2f this book %.2f" % (r, rho, k, printed, mine))
assert sum(x[2] for x in T2) == 160
alt = [4 * pi * r * r / (pi * 0.0625 ** 2) * (k / 600) / (rho * 1e-3) / 1e10 for r, rho, k, _ in T2]
print("with 1.25 mm:", " ".join("%.2f" % v for v in alt))
assert max(abs(x[3] / v - 1) for x, v in zip(T2, alt)) < 0.03
print("print/this book: %.3f to %.3f" % (min(ratios), max(ratios)))
assert 0.94 < min(ratios) and max(ratios) < 0.98
near(sum(x[3] for x in T2) / 5, 3.18, 0.002)

# ---- Table 3, p. 155 ----------------------------------------------------
T3 = [(161, 3.20), (59, 3.10), (118, 3.30), (93, 3.13), (194, 3.43), (150, 3.34), (99, 3.43)]
total = sum(k for k, _ in T3)
plain = sum(v for _, v in T3) / len(T3)
wtd = sum(k * v for k, v in T3) / total
chi3 = sum(k * (v - wtd) ** 2 / wtd ** 2 for k, v in T3)
print("T3: %d throws, mean %.3f, weighted %.3f; x1.03 = %.3f" % (total, plain, wtd, 3.28 * 1.03))
print("T3: sum k (dQ/Q)^2 = %.2f, expected %d, P(<=) = %.3f" % (chi3, len(T3) - 1, chi2_cdf(chi3, 6)))
assert total == 874
near(plain, 3.28, 0.002); near(chi3, 1.1, 0.05); near(chi2_cdf(chi3, 6), 0.02, 0.15)
print("counting error of %d throws: %.1f percent; of 8000: %.1f percent" % (total, 100 / sqrt(total), 100 / sqrt(8000)))
near(1 / sqrt(total), 0.034, 0.01); near(1 / sqrt(8000), 0.011, 0.02)

# ---- Table 1, p. 145 ----------------------------------------------------
throws = [[11, 12, 10, 11], [10, 11, 8], [10, 9, 13, 8, 12], [18, 8, 12], [10, 6, 10],
          [9, 10, 12, 11], [10, 11], [11, 13, 8], [8, 20], [8, 12, 14, 6]]
counts = [4, 3, 5, 4, 3, 4, 2, 3, 3, 4]
assert [len(m) + (1 if (18 in m or 20 in m) else 0) for m in throws] == counts
assert sum(counts) == 35
near(sum(map(sum, throws)) / 35, 10, 0.01)
M, N = len(counts), sum(counts)
mean = N / M
ss = sum((k - mean) ** 2 for k in counts)
print("T1: mean %.2f, sum of squared departures %.2f, law %.1f; variance %.2f (of 10) %.2f (of 9)"
      % (mean, ss, (M - 1) * mean, ss / M, ss / (M - 1)))
near(ss, 6.5, 1e-9); near((M - 1) * mean, 31.5, 1e-9)
# exact: P(sum k^2 <= observed | 35 counts in 10 equal minutes)
limit = sum(k * k for k in counts)
states = {(0, 0): 1.0}
for _ in range(M):
    new = {}
    for (s, sq), w in states.items():
        for k in range(0, N - s + 1):
            if sq + k * k > limit:
                break
            key = (s + k, sq + k * k)
            new[key] = new.get(key, 0.0) + w / factorial(k)
    states = new
p_exact = sum(w for (s, _), w in states.items() if s == N) * factorial(N) / M ** N
print("T1: exact probability of so small a spread %.4f; chi-square %.4f"
      % (p_exact, chi2_cdf(ss / mean, M - 1)))
near(p_exact, 0.0096, 0.01)
assert 0.005 < chi2_cdf(ss / mean, M - 1) < 0.008
p5 = max(counts) - min(counts)
assert p5 == 3
# the law at z = 3.5
pk = [exp(-3.5) * 3.5 ** k / factorial(k) for k in range(30)]
out = 1 - sum(pk[2:6])
print("law z=3.5: P(k<2 or k>5) = %.3f; all ten inside 2..5: %.4f" % (out, (1 - out) ** 10))
near(out, 0.278, 0.005); near((1 - out) ** 10, 0.038, 0.03)

# ---- the law of chance --------------------------------------------------
z = 3.5
for big in (10 ** 2, 10 ** 4, 10 ** 6):
    p = z / big
    P3 = comb(big, 3) * p ** 3 * (1 - p) ** (big - 3)
    print("binomial N=%d: P(3)=%.6f, variance %.6f" % (big, P3, big * p * (1 - p)))
near(P3, exp(-z) * z ** 3 / 6, 1e-5)
near(sum(k * k * w for k, w in enumerate(pk)) - sum(k * w for k, w in enumerate(pk)) ** 2, z, 1e-8)
nu = 3.5 / 60
f1, f5 = 1 - exp(-nu * 1), 1 - exp(-nu * 5)
print("waiting time: mean %.1f s, below 1 s %.3f (of 34 gaps %.1f), below 5 s %.3f" % (1 / nu, f1, 34 * f1, f5))
near(1 / nu, 17.1, 0.005); near(f1, 0.057, 0.01); near(34 * f1, 1.9, 0.03); near(f5, 0.25, 0.02)
near(sqrt(3.4e7), 5830, 0.001)
near(sqrt(20), 4.47, 0.002); near(sqrt(60), 7.75, 0.002)

# ---- scintillations, p. 158 ---------------------------------------------
T4 = [(39, 31), (38, 49), (34, 29), (32, 31), (31, 32), (28, 27), (27, 28), (25, 21), (23, 25), (21, 21)]
T5 = [(36, 31), (34, 30), (31, 31), (30, 29), (27, 29)]
for T, tot, av in ((T4, 294, .99), (T5, 150, .96)):
    assert sum(o for _, o in T) == tot
    near(sum(o / c for c, o in T) / len(T), av, 0.006)

# ---- the charge, p. 167 --------------------------------------------------
K, Ncount = 0.0172, 3.4e10
# n obs, mg Ra, capacity cm, i1, i2, printed mean current, printed E/1e-10
I = [(1, 21.0, 495, 2.24, 1.75, 1.99, 8.8), (1, 18.5, 495, 1.74, 1.55, 1.68, 8.3),
     (2, 13.9, 495, 1.61, 1.27, 1.44, 9.2), (1, 11.4, 495, 1.31, 1.07, 1.19, 9.6),
     (1, 10.6, 495, 1.19, 0.92, 1.05, 9.1), (2, 6.98, 495, .856, .706, 0.78, 10.0),
     (2, 3.08, 146, 1.11, 0.87, 0.99, 8.7)]
II = [(2, 16.1, 495, 1.90, 1.47, 1.68, 9.3), (1, 14.8, 495, 1.63, 1.28, 1.45, 9.1),
      (2, 10.7, 304, 2.06, 1.84, 1.95, 10.0), (1, 9.8, 304, 1.85, 1.40, 1.62, 9.9),
      (2, 6.32, 146.5, 2.22, 1.83, 2.02, 8.7), (1, 5.16, 146.5, 2.02, 1.46, 1.72, 9.1)]
means = []
for name, T in (("I", I), ("II", II)):
    m = sum(x[0] * x[6] for x in T) / sum(x[0] for x in T)
    means.append(m)
    print("series %s: weighted mean %.3f" % (name, m))
    for j, x in enumerate(T):
        half = (x[3] + x[4]) / 2
        if abs(half - x[5]) > 0.012:
            print("  series %s row %d: (i1+i2)/2 = %.3f, print %.2f" % (name, j + 1, half, x[5]))
near(means[0], 9.16, 0.002); near(means[1], 9.34, 0.002)
near(sum(means) / 2, 9.25, 0.002); near(sum(means) / 4, 4.63, 0.002)
assert abs((1.74 + 1.55) / 2 - 1.645) < 1e-9 and abs((2.02 + 1.46) / 2 - 1.74) < 1e-9
assert len(I) + len(II) == 13
const = [x[6] * x[1] / (x[2] * x[5]) for x in I + II]
cm_ = sum(const) / 13
spread = max(abs(c / cm_ - 1) for c in const)
print("E Q/(C i): spread +-%.1f percent over 13 rows" % (100 * spread))
odd = 10                                   # series II, row 4 (9,8 mg)
rest = [c for j, c in enumerate(const) if j != odd]
rm = sum(rest) / 12
rsp = max(abs(c / rm - 1) for c in rest)
print("  without II row 4: +-%.1f percent; II row 4 stands %.1f percent above" % (100 * rsp, 100 * (const[odd] / rm - 1)))
assert rsp < 0.03 and 0.06 < const[odd] / rm - 1 < 0.08
# implied volts per scale division (this book's inference), from each row
vd = []
for x in I + II:
    n = K * (x[1] * 1e-3) * Ncount            # particles per second on the plate
    charge_rate = n * x[6] * 1e-10            # esu/s
    vd.append(charge_rate / (x[5] * x[2]) * 299.8 * 1000)   # mV per division
print("implied sensitivity %.2f to %.2f mV per division, mean %.2f" % (min(vd), max(vd), sum(vd) / 13))
near(sum(vd) / 13, 3.3, 0.02)
n1 = K * 0.021 * Ncount
print("row 1: n = %.3g per second" % n1)
near(n1, 1.23e7, 0.005)

# ---- the factor two ------------------------------------------------------
E = 9.3e-10
print("E/e: %.2f (4,06), %.2f (3,4), %.2f (3,1), %.2f (3,0), %.2f (4,1)"
      % (E / 4.06e-10, E / 3.4e-10, E / 3.1e-10, E / 3.0e-10, E / 4.1e-10))
near(E / 4.06e-10, 2.29, 0.003); near(E / 3.0e-10, 3.1, 0.001); near(E / 4.1e-10, 2.27, 0.003)
F_print = 2.88e14                            # esu, per gram of hydrogen
lam = 1.09e-11
near(log(2) / (2000 * YEAR), lam, 0.01)
e_B = lam * F_print / (226 * Ncount)
print("Boltwood: e = %.3g esu; two per atom %.3g" % (e_B, 2 * e_B))
near(e_B, 4.085e-10, 0.001)
T3e = 2000 * e_B / (E / 3)
print("period needed for e = E/3: %.0f years; for E/2: %.0f years" % (T3e, 2000 * e_B / (E / 2)))
near(T3e, 2635, 0.003); near(2000 * e_B / (E / 2), 1757, 0.003)
print("period 1800: e = %.3g (print 'nearly 4,6')" % (e_B * 2000 / 1800))
near(e_B * 2000 / 1800, 4.54e-10, 0.003)
E_heat = 1.28e6 / (4.15e4 * Ncount)
print("heating: E = %.3g; 110 cal/g/h = %.3g erg/s" % (E_heat, 110 * 4.187e7 / 3600))
near(E_heat, 9.07e-10, 0.002); near(110 * 4.187e7 / 3600, 1.28e6, 0.002)
print("Pe = %.3g e.m.u. (print 9,6e4)" % (F_print / C_LIGHT))
near(F_print / C_LIGHT, 9.61e3, 0.002)

# ---- the numbers --------------------------------------------------------
e = E / 2
P = F_print / e
print("e = %.3g; atoms in 1 g H %.4g; per gram-molecule %.4g; mass %.4g g" % (e, P, P * 1.008, 1 / P))
near(e, 4.65e-10, 1e-9); near(P, 6.19e23, 0.001); near(P * 1.008, 6.24e23, 0.002); near(1 / P, 1.615e-24, 0.002)
M2 = 2 * 9.63 / 5.07 * 1.01
M3 = 3 * 9.63 / 5.07 * 1.01
print("atomic weight with 2e %.2f (helium 3,96, diff %.1f percent), with 3e %.2f" % (M2, 100 * (3.96 / M2 - 1), M3))
near(M2, 3.84, 0.002); near(M3, 5.76, 0.002); near(3.96 / M2 - 1, 0.031, 0.05)

# ---- Regener and the comparison -----------------------------------------
E_R = 0.000377 / 3.935e5
print("Regener E = %.4g, e = %.3g" % (E_R, E_R / 2))
near(E_R, 9.58e-10, 0.001); near(E_R / 2, 4.79e-10, 0.001)
near((4.84 + 4.54) / 2, 4.69, 0.001)
near((4.84 - 4.54) / 4.69, 0.064, 0.01)  # "about 6 percent"
modern = 4.80320e-10
for name, v in (("Planck", 4.69e-10), ("R-G", 4.65e-10), ("Regener", 4.79e-10), ("Perrin", 4.11e-10)):
    print("%-8s %.2f: %+.1f percent from the modern value" % (name, v * 1e10, 100 * (v / modern - 1)))
near(4.69e-10 / modern - 1, -0.024, 0.02); near(4.65e-10 / modern - 1, -0.032, 0.02)
near(4.79e-10 / modern - 1, -0.0027, 0.05)
print("Planck over R-G %.1f percent; R-G over Perrin %.1f percent" % (100 * (4.69 / 4.65 - 1), 100 * (4.65 / 4.11 - 1)))
near(4.69 / 4.65 - 1, 0.0086, 0.01); near(4.65 / 4.11 - 1, 0.131, 0.01)
near(6.2415 / 6.02214 - 1, 0.036, 0.03)
print("PASS")
