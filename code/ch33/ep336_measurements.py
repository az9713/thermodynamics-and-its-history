"""Checks for section 33.6 (cavity measurements, 1897 to 1899).
Data are typed from the page images of the prints. Every check asserts; last line PASS."""
import math

LGE = math.log10(math.e)
FAIL = []


def check(name, ok):
    if not ok:
        FAIL.append(name)
        print("FAIL", name)


def mean(v):
    return sum(v) / len(v)


def fit(xs, ys):
    mx, my = mean(xs), mean(ys)
    s = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return s, my - s * mx


# (33.301), (33.302): opening of a diffuse cavity
def eff(a, f):
    return a / (a + f * (1 - a))


for a in (0.1, 0.5, 0.9):
    for f in (0.001, 0.01, 0.1):
        series = sum(a * ((1 - a) * (1 - f)) ** n for n in range(4000))
        check("cavity series", abs(series - eff(a, f)) < 1e-9)
        check("cavity deviation", abs(1 - eff(a, f) - f * (1 - a) / (a + f * (1 - a))) < 1e-12)
print("deviation a=.1 f=.01: %.1f%%  a=.9 f=.01: %.2f%%" % (100 * (1 - eff(.1, .01)), 100 * (1 - eff(.9, .01))))

# 1897, Table II (Ann. 63, p. 408): T, printed C, reduced deflection, computed
R97 = [(373.1, 127, 156, 143), (492.5, 124, 638, 600), (733, 118, 3320, 3270), (755, 120, 3810, 3700),
       (799, 111, 4440, 4660), (820, 116, 5150, 5170), (877, 118, 6910, 6810), (1106, 110, 16400, 17200),
       (1125, 111, 17700, 18500), (1403, 116, 44700, 45000), (1492, 116, 57400, 57600),
       (1522, 113, 60600, 62400), (1561, 114, 67800, 69100)]
check("13 runs", len(R97) == 13)
for T, C, obs, calc in R97:
    c_here = obs / (T ** 4 - 290.0 ** 4) * 1e10
    check("C row %s" % T, abs(c_here - C) < 1.0)
    check("calc row %s" % T, abs(116 * (T ** 4 - 290.0 ** 4) * 1e-10 / calc - 1) < 0.005)
Cs = [r[1] for r in R97]
m = mean(Cs)
sd = math.sqrt(sum((c - m) ** 2 for c in Cs) / 12)
check("mean C", round(m) == 116)
print("mean C %.2f  range %d-%d  std err (scatter only) %.1f" % (m, min(Cs), max(Cs), sd / math.sqrt(13)))


def ssr(n):
    r = [math.log(obs) - math.log(T ** n - 290.0 ** n) for T, C, obs, calc in R97]
    mr = mean(r)
    return sum((x - mr) ** 2 for x in r)


best = min((3.5 + i * 0.001 for i in range(1001)), key=ssr)
print("best exponent %.3f" % best)
check("best exponent", abs(best - 3.93) < 0.015)


def ssr_d(n):  # least squares of the deflections themselves, the constant free
    xs = [T ** n - 290.0 ** n for T, C, obs, calc in R97]
    k = sum(x * r[2] for x, r in zip(xs, R97)) / sum(x * x for x in xs)
    return sum((r[2] - k * x) ** 2 for x, r in zip(xs, R97))


best_d = min((3.5 + i * 0.001 for i in range(1001)), key=ssr_d)
print("best exponent, deflections %.3f" % best_d)
check("best exponent deflections", abs(best_d - 4.02) < 0.006)
check("furnace from 526 C, bath to 604 C", 799 - 273 == 526 and 877 - 273 == 604)
rel = 4 * 10 * 799 ** 3 / (799 ** 4 - 290.0 ** 4)
print("10 degrees at 799 abs changes C by %.1f%%" % (100 * rel))

# February 1899, Table I (p. 33): T, lambda_m, E_m*1e-7, printed A, printed B*1e9
S1 = [(836.5, 3.5, 220.5, 2928, 5383), (1087, 2.61, 795, 2837, 5227), (1377, 2.10, 2662, 2892, 5377),
      (1416, 2.02, 3070, 2860, 5393)]
S2 = [(813.5, 3.67, 178, 2986, 1308), (947, 3.10, 387, 2936, 1290), (1089, 2.54, 828, 2766, 1334),
      (1234, 2.29, 1560, 2826, 1313), (1426, 2.01, 3350, 2866, 1329)]
for name, tab, al, Am, Bm in (("I", S1, 5.0, 2879, 5345), ("II", S2, 5.2, 2876, 1315)):
    for T, lm, Em, A, B in tab:
        check("A %s %s" % (name, T), abs(T * lm - A) <= 1.0)
        b_here = Em * 1e7 / T ** al * 1e9
        check("B %s %s" % (name, T), abs(b_here / B - 1) < 0.004)
    a_mean = mean([r[3] for r in tab])
    check("mean A " + name, abs(a_mean - Am) <= 1)
    check("mean B " + name, abs(mean([r[4] for r in tab]) - Bm) <= 1)
    A = [r[3] for r in tab]
    s = math.sqrt(sum((x - mean(A)) ** 2 for x in A) / (len(A) - 1) / len(A))
    print("series %s: mean A %.2f, std err %.0f, c = %.1f*A = %.1f" % (name, a_mean, s, al, al * Am))
check("5A", 5 * 2879 == 14395)
b1087 = 795 * 1e7 / 1087 ** 5 * 1e9
check("B at 1087 recomputed 5239", round(b1087) == 5239)
check("mean of B with 5239 is 5348", round((5383 + b1087 + 5377 + 5393) / 4) == 5348)
check("5.2A", round(5.2 * 2876) == 14955)
C1 = 5345e-9 * 2879.0 ** 5 * math.e ** 5
C2 = 1315e-9 * 2876.0 ** 5.2 * math.e ** 5.2
print("C series I from B A^5 e^5: %.4g ; series II: %.4g" % (C1, C2))
check("C I = B A^5 e^5", abs(C1 / 1569e11 - 1) < 0.001)
check("C II", abs(C2 / 2307e11 - 1) < 0.003)
check("A B^5 e^5 as printed is not 1569e11", abs(2879 * (5345e-9) ** 5 * math.e ** 5 / 1569e11 - 1) > 0.5)

# November 1899, series IV (p. 218): T, lambda_m, E_m, printed A, B*1e17, T from B, diff
S4 = [(1646, 1.78, 270.6, 2928, 2246, 1653.5, 7.5), (1460.4, 2.04, 145.0, 2979, 2184, 1460.0, -0.4),
      (1259.0, 2.35, 68.8, 2959, 2176, 1257.5, -1.5), (1094.5, 2.71, 34.0, 2966, 2164, 1092.3, -2.2),
      (998.5, 2.96, 21.50, 2956, 2166, 996.5, -2.0), (908.5, 3.28, 13.66, 2980, 2208, 910.1, 1.6),
      (723, 4.08, 4.28, 2950, 2166, 721.5, -1.5), (621.2, 4.53, 2.026, 2814, 2190, 621.3, 0.1)]
for T, lm, Em, A, B, Tb, d in S4:
    check("A IV %s" % T, abs(T * lm - A) <= 2.1)
    check("B IV %s" % T, abs(Em / T ** 5 * 1e17 / B - 1) < 0.004)
    check("T_B %s" % T, abs((Em / 2188e-17) ** 0.2 - Tb) < 1.0)
a4 = mean([r[3] for r in S4])
print("series IV mean A %.1f (print 2940), mean B %.1f; A spread %+.1f%% to %+.1f%%"
      % (a4, mean([r[4] for r in S4]), 100 * (2814 / 2940 - 1), 100 * (2980 / 2940 - 1)))
check("mean A IV", abs(a4 - 2940) < 2)
check("mean B IV", abs(mean([r[4] for r in S4]) - 2188) < 1)
b1646 = 270.6 / 1646 ** 5 * 1e17
check("B at 1646 recomputed 2240", round(b1646) == 2240)
check("T_B 1653.5 fits 2240", abs((270.6 / (2188e-17)) ** 0.2 - 1653.5) < 0.6 and abs(1646 * (2240 / 2188) ** 0.2 - 1653.5) < 0.6)
check("mean with 2240 is 2187", round((sum(r[4] for r in S4) - 2246 + 2240) / 8) == 2187)

# Paschen, April 1899 (pp. 413-414): lambda_m*T and J_m/T^5 for bolometers II to V
BOL = {"II": ((2894,), (1.877, 1.886, 1.869, 1.873)),
       "III": ((2903, 2891, 2887, 2891, 2884), (3.807, 3.805, 3.76, 3.78, 3.83)),
       "IV": ((2891, 2889, 2885, 2890, 2886), (2.006, 2.012, 1.984, 2.023, 1.98)),
       "V": ((2890, 2893, 2889, 2889), (2.121, 2.117, 2.123, 2.12))}
means = [2894, 2892, 2888, 2890]
# bolometer III: the printed products give 2891.2, the print says 2892
check("Paschen mean III", abs(mean(BOL["III"][0]) - 2891.2) < 0.05)
for k, v in (("IV", 2888), ("V", 2890)):
    check("Paschen mean " + k, abs(mean(BOL[k][0]) - v) <= 0.5)
check("Paschen grand mean", abs(mean(means) - 2891) < 0.5)
check("c2", 5 * 2891 == 14455)
print("3 per mille of 14455 = %.0f" % (0.003 * 14455))
for k, v in BOL.items():
    print("bolometer %s J/T^5 spread %.1f%%" % (k, 100 * (max(v[1]) - min(v[1])) / mean(v[1])))
c1V = 2.120e-14 * 2890.0 ** 5 * math.e ** 5
print("c1 from bolometer V: %.0f (print 634100)" % c1V)
check("c1 V", abs(c1V / 634100 - 1) < 0.001)

# Paschen's isochromates, p. 416: log10 J at T
TP = [373.0, 462.4, 577.1, 723.0]
ISO = {7.738: ([0.184 - 1, 0.599 - 1, 0.951 - 1, 0.2407], 14440),
       6.263: ([0.132 - 1, 0.647 - 1, 0.0826, 0.4375], 14460),
       4.663: ([0.846 - 2, 0.548 - 1, 0.1240, 0.5954], 14450),
       3.355: ([0.155 - 2, 0.1305 - 1, 0.9311 - 1, 0.5775], 14450),
       2.280: ([None, 0.043 - 2, 0.236 - 1, 0.1869], 14450),
       1.887: ([None, None, 0.669 - 2, 0.825 - 1], 14360)}
mine = {}
for lam, (lg, printed) in ISO.items():
    pts = [(1 / t, y) for t, y in zip(TP, lg) if y is not None]
    s, g = fit([p[0] for p in pts], [p[1] for p in pts])
    mine[lam] = -s * lam / LGE
    res = max(abs(y - (g + s * x)) for x, y in pts)
    check("Paschen line %s straight" % lam, res < 0.01)
    check("Paschen c2 %s" % lam, abs(mine[lam] / printed - 1) < 0.005)
    print("Paschen %.3f: c2 fitted here %.0f, printed %d, n=%d, x=%.0f-%.0f"
          % (lam, mine[lam], printed, len(pts), lam / max(p[0] for p in pts), lam / min(p[0] for p in pts)))
# standard error of each fitted constant; printed value within one standard error
for lam, (lg, printed) in ISO.items():
    pts = [(1 / t, y) for t, y in zip(TP, lg) if y is not None]
    if len(pts) < 3:
        continue
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    s, g = fit(xs, ys)
    rss = sum((y - g - s * x) ** 2 for x, y in pts)
    se = math.sqrt(rss / (len(pts) - 2) / sum((x - mean(xs)) ** 2 for x in xs)) * lam / LGE
    print("Paschen %.3f: std err %.0f, fitted minus printed %.0f" % (lam, se, mine[lam] - printed))
    check("printed within one std err %s" % lam, abs(mine[lam] - printed) <= se)
A4 = [r[3] for r in S4]
se4 = math.sqrt(sum((x - mean(A4)) ** 2 for x in A4) / 7 / 8)
print("series IV std err of mean A %.1f" % se4)
check("se IV", round(se4) == 19)
five = [mine[l] for l in mine if l != 1.887]
print("five lines: fitted %.0f-%.0f mean %.0f spread %.1f%%"
      % (min(five), max(five), mean(five), 100 * (max(five) / min(five) - 1)))

# Drift table
T2 = [(1.21, 13510, 1067), (1.96, 13810, 1219), (2.20, 14240, 1449), (3.63, 14800, 1771), (4.96, 16510, 2261)]
T4 = [(1.01, 13560), (1.30, 14330), (1.59, 14230), (2.11, 14670), (2.29, 14410), (3.32, 15330),
      (3.71, 15220), (3.85, 15260), (4.64, 15810), (4.96, 15890), (5.73, 16130)]
print("rise I %.0f%%, II %.0f%%, November round %.0f%%"
      % (100 * (16510 / 13510 - 1), 100 * (16130 / 13560 - 1), 100 * (18500 / 13500 - 1)))
check("series II not monotonic", sum(b[1] < a[1] for a, b in zip(T4, T4[1:])) == 3)
for T in (836.5, 1087, 1377, 1416):
    print("T=%s ratio isochromate/formula:" % T,
          " ".join("%.2f@%.2f" % (C / 1569 * math.exp(-(c - 14395) / (lam * T)), lam) for lam, c, C in T2))
for lam, c, C in T2:
    print("x range I at %.2f: %.0f-%.0f" % (lam, lam * 836.5, lam * 1416))

r836 = {lam: C / 1569 * math.exp(-(c - 14395) / (lam * 836.5)) for lam, c, C in T2}
check("ratios at 836.5", [round(r836[l], 2) for l in (1.21, 1.96, 4.96)] == [1.63, 1.11, 0.87])
check("37 percent is 18500 over 13500", round(100 * (18500 / 13500 - 1)) == 37)

# exercise
r = [math.exp(c / 4.96 * (1 / 1000 - 1 / 1500)) for c in (13510, 16510)]
print("exercise ratios %.3f %.3f" % tuple(r))
check("ex", abs(r[0] - 2.48) < 0.01 and abs(r[1] - 3.03) < 0.01)


# (33.310): a factor depending on lambda only leaves c unchanged
def c_app(E, lam, temps):
    s, _ = fit([1 / t for t in temps], [math.log(E(lam, t)) for t in temps])
    return -s * lam


temps = [836.5, 1087, 1377, 1416]
W = lambda lam, t: lam ** -5 * math.exp(-14395 / (lam * t))
for lam in (1.21, 4.96):
    check("factor k", abs(c_app(lambda l, t: 0.3 * l * W(l, t), lam, temps) - 14395) < 1e-6)
# (33.311): a temperature scale error changes c by one factor at every lambda
h = lambda t: t * (1 + 2e-5 * (t - 1000))
ratios = [c_app(lambda l, t: W(l, h(t)), lam, temps) / 14395 for lam in (1.21, 2.2, 4.96)]
check("temperature error: no drift", max(ratios) - min(ratios) < 1e-10 and abs(ratios[0] - 1) > 0.01)


# (33.312): additive stray light s ~ T^m
def local(lam, T, share, mm, d=1e-3):
    k = share / (1 - share) * W(lam, T) / T ** mm
    f = lambda t: math.log(W(lam, t) + k * t ** mm)
    return -lam * (f(T + d) - f(T - d)) / (1 / (T + d) - 1 / (T - d))


for lam in (1.21, 4.96):
    for mm in (4, 5):
        got = local(lam, 1100, 0.1, mm)
        check("stray formula", abs(got - (14395 + 0.1 * (mm * lam * 1100 - 14395))) < 0.5)
for mm in (5, 4):
    share = (16510 - 14395) / (mm * 4.96 * 1100 - 14395)
    print("stray share for 16510 at 4.96, 1100 abs, m=%d: %.0f%%" % (mm, 100 * share))


# (33.309): for u = T^5 psi(lambda T) the local c depends on lambda*T only
def u(l, t):  # any function of this form; chosen not to be of Wien's form
    x = l * t
    return t ** 5 / (x ** 5 * (math.exp(14000 / x) - 0.8))


def loc(l, t, d=1e-3):
    f = lambda tt: math.log(u(l, tt))
    return -l * (f(t + d) - f(t - d)) / (1 / (t + d) - 1 / (t - d))


check("function of x only", abs(loc(2.0, 1500) - loc(4.0, 750)) < 1e-3 and abs(loc(2.0, 1500) - loc(4.0, 1500)) > 1)

print("FAIL " + ", ".join(FAIL) if FAIL else "PASS")
