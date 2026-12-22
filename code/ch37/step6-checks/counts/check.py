"""Checks for ch37-counts.md: Rutherford-Geiger 1908, Regener 1909, Millikan 1911.
All data are copied from the page images. Prints our values; asserts agreement or the stated difference."""
from math import pi, sqrt, log

def near(a, b, rel=0.005):
    assert abs(a - b) <= rel * abs(b), (a, b)

# ---- R-G paper 1 ----
A123 = pi * (0.123 / 2) ** 2
g350 = 4 * pi * 350 ** 2 / A123
print("4 pi r^2/A at 350 cm = %.4g (print 1.25e8)" % g350)
near(g350, 1.2955e8)
# r cm, rho mg, throws in 10 min, printed Q0/1e10
T2 = [(350, .309, 45, 3.06), (350, .154, 25, 3.33), (350, .11, 16, 2.96), (150, .055, 49, 3.43), (150, .031, 25, 3.11)]
for r, rho, k, q in T2:
    mine = 4 * pi * r * r / A123 * (k / 600) / (rho * 1e-3) / 1e10
    print("  T2 r=%d rho=%.3f k=%d printed %.2f ours %.2f ratio %.3f" % (r, rho, k, q, mine, q / mine))
    assert 0.93 < q / mine < 0.98
plain = sum(x[3] for x in T2) / 5
wtd = sum(x[2] * x[3] for x in T2) / sum(x[2] for x in T2)
print("T2 plain mean %.3f, weighted %.3f, throws %d" % (plain, wtd, sum(x[2] for x in T2)))
T3 = [(161, 3.20), (59, 3.10), (118, 3.30), (93, 3.13), (194, 3.43), (150, 3.34), (99, 3.43)]
m3 = sum(q for _, q in T3) / 7
w3 = sum(k * q for k, q in T3) / sum(k for k, _ in T3)
print("T3 mean %.3f weighted %.3f total %d; x1.03 = %.3f" % (m3, w3, sum(k for k, _ in T3), m3 * 1.03))
near(m3, 3.28)
# Table 1 and scintillation tables
thr = [[11,12,10,11],[10,11,8],[10,9,13,8,12],[18,8,12],[10,6,10],[9,10,12,11],[10,11],[11,13,8],[8,20],[8,12,14,6]]
near(sum(map(sum, thr)) / 35, 10, 0.01)
T4 = [(39,31),(38,49),(34,29),(32,31),(31,32),(28,27),(27,28),(25,21),(23,25),(21,21)]
T5 = [(36,31),(34,30),(31,31),(30,29),(27,29)]
for T, tot, av in ((T4, 294, .99), (T5, 150, .96)):
    assert sum(o for _, o in T) == tot
    near(sum(o / c for c, o in T) / len(T), av, 0.006)
# electrometer example p.142
q = 43000 * 3.4e-10
mm = q / 50 * 299.79 * 10000
print("p.142 electrometer %.2f mm (print 0.3)" % mm)
near(mm, 0.88)
near(q / 2 * 299.79, 2.1e-3, 0.05)

# ---- R-G paper 2 ----
I = [(1,21.0,495,2.24,1.75,1.99,8.8),(1,18.5,495,1.74,1.55,1.68,8.3),(2,13.9,495,1.61,1.27,1.44,9.2),
     (1,11.4,495,1.31,1.07,1.19,9.6),(1,10.6,495,1.19,.92,1.05,9.1),(2,6.98,495,.856,.706,.78,10.0),(2,3.08,146,1.11,.87,.99,8.7)]
II = [(2,16.1,495,1.90,1.47,1.68,9.3),(1,14.8,495,1.63,1.28,1.45,9.1),(2,10.7,304,2.06,1.84,1.95,10.0),
      (1,9.8,304,1.85,1.40,1.62,9.9),(2,6.32,146.5,2.22,1.83,2.02,8.7),(1,5.16,146.5,2.02,1.46,1.72,9.1)]
means = []
for name, T in (("I", I), ("II", II)):
    m = sum(t[0] * t[6] for t in T) / sum(t[0] for t in T)
    means.append(m)
    print("Exp", name, "weighted mean E = %.3f" % m)
    for n, t in enumerate(T, 1):
        half = (t[3] + t[4]) / 2
        if abs(half - t[5]) > 0.0151:
            print("   row %d: (i1+i2)/2 = %.3f, printed %.2f" % (n, half, t[5]))
near(means[0], 9.16, .002); near(means[1], 9.34, .002)
rat = [t[6] * t[1] / (t[2] * t[5]) for t in I + II]
print("E Q/(C i) spread %.3f to %.3f" % (min(rat), max(rat)))
near(1.28e6, 110 * 4.184e7 / 3600, .002)
E1 = 110 * 4.184e7 / 3600 / (4.15e4 * 3.4e10)
print("E from heat = %.3g" % E1); near(E1, 9.1e-10, .006)
lam = 1.09e-11
e_b = lam * 2.88e14 / (226 * 3.4e10)
print("e from Boltwood = %.3g" % e_b); near(e_b, 4.1e-10)
near(2.88e14 / 2.998e10, 9.6e3)            # so "9.6e4 e.m.u." is a misprint
NH = 2.88e14 / 4.65e-10
print("N per g H = %.3g; mass H %.3g; per cm3 from rho(H2)=8.99e-5: %.3g (print 2.72e19)" % (NH, 1 / NH, NH * 8.99e-5 / 2))
near(3.4e10 / 2.72e19, 1.25e-9); near(1.25e-9 * 468000 * 1000, .585)
he = 4 * 3.4e10 / 2.72e19
near(he * 86400 * 365 * 1000, 158)
near(4.15e4 * 3.4e10 * 9.3e-10 * 3600 / 4.184e7, 113, .003)
half = log(2) / (3.4e10 * 226 / NH) / 3.156e7
print("radium half-value time %.0f y (print 1760)" % half); near(half, 1760, .01)
Mm = 2 * 9.63 / 5.07
print("M/m = %.3f, x1.01 = %.3f (print 3.84)" % (Mm, Mm * 1.01))

# ---- Regener 1909 ----
i = 63.4 * 0.000765 / 178.5 * 100 / 72.05
E = i / 3.935e5
print("Regener E = %.3g e = %.3g" % (E, E / 2)); near(E, 9.58e-10, .002)

# ---- Millikan 1911, Table XIV (T, l*1e8, v, a*1e7, l/a, e1*1e10, e*1e10 or 0) ----
S = """24.0 945 .001315 313 .3020 7.384 0
26.0 954 .001673 358 .2172 6.864 0
23.8 944 .001927 386 .1993 6.142 0
19.9 929 .006813 755 .1230 5.605 0
24.6 948 .01085 967 .0980 5.490 4.892
26.4 955 .01107 979 .0975 5.496 4.889
24.0 945 .01164 1004 .0941 5.483 4.903
20.0 929 .01176 1006 .0923 5.482 4.916
24.8 949 .01193 1016 .0934 5.458 4.891
26.3 955 .01339 1084 .0883 5.448 4.908
23.6 943 .01415 1109 .0850 5.448 4.921
24.3 947 .01868 1281 .0739 5.349 4.900
24.0 945 .02613 1521 .0621 5.293 4.910
27.0 959 .03337 1730 .0554 5.257 4.918
23.2 942 .04265 1954 .0483 5.208 4.913
27.6 959 .05360 2205 .0435 5.143 4.884
26.8 958 .05534 2234 .0429 5.145 4.885
25.2 951 .06800 2481 .0384 5.143 4.912
23.8 944 .07270 2562 .0369 5.139 4.913
23.2 942 .08843 2815 .0325 5.102 4.901
24.6 948 .09822 2985 .0318 5.107 4.915
25.0 950 .1102 3166 .0300 5.065 4.884
27.7 959 .1219 3344 .0287 5.042 4.882
22.6 939 .1224 3329 .0282 5.096 4.923
24.0 944 .1267 3393 .0278 5.061 4.894
23.8 944 .15145 3712 .0254 5.027 4.880
25.2 948 .1644 3876 .0245 5.050 4.903
22.3 938 .2027 4297 .0218 4.989 4.858
21.8 936 .2175 4447 .0211 5.046 4.918
22.3 938 .3089 5315 .0177 4.980 0
24.4 947 .3969 6047 .0157 5.060 0
22.8 940 .4074 6104 .0154 5.033 0
25.2 951 .4735 6581 .0144 4.911 0"""
R = [tuple(map(float, l.split())) for l in S.splitlines()]
assert len(R) == 33
A = .817
mine = []
for n, (T, l, v, a, la, e1, e) in enumerate(R, 1):
    mine.append(e1 / (1 + A * la) ** 1.5)
    if e:
        if abs(mine[-1] - e) > 0.004:
            print("  row %d: e printed %.3f recomputed %.3f" % (n, e, mine[-1]))
    la2 = l * 1e-8 / (a * 1e-7)
    if abs(la2 / la - 1) > 0.012:
        print("  row %d: l/a printed %.4f from l,a %.4f" % (n, la, la2))
sel = [r for r in R if r[6]]
assert len(sel) == 25
mean = sum(r[6] for r in sel) / 25
dev = [r[6] - mean for r in sel]
pe = 0.6745 * sqrt(sum(d * d for d in dev) / (25 * 24))
print("mean of 25 printed e = %.4f (print 4.901); probable error %.3f %%" % (mean, 100 * pe / mean))
near(mean, 4.901, .001)
print("after -0.06%% and -0.14%%: %.4f (print 4.891)" % (mean * (1 - .0006) * (1 - .0014)))
near(mean * .998, 4.891, .001)
allm = sum(mine) / 33
print("our e at A=.817: 25 drops %.4f, all 33 %.4f, excluded 8 %.4f" % (
    sum(mine[4:29]) / 25, allm, (sum(mine[:4]) + sum(mine[29:])) / 8))

def fit(rows):
    x = [r[4] for r in rows]; y = [r[5] ** (2 / 3) for r in rows]
    n = len(x); mx = sum(x) / n; my = sum(y) / n
    sxx = sum((u - mx) ** 2 for u in x)
    b = sum((u - mx) * (w - my) for u, w in zip(x, y)) / sxx
    c = my - b * mx
    s2 = sum((w - c - b * u) ** 2 for u, w in zip(x, y)) / (n - 2)
    se_c = sqrt(s2 * (1 / n + mx * mx / sxx)); se_b = sqrt(s2 / sxx)
    return c ** 1.5, b / c, 1.5 * se_c / c, se_b / b

for name, rows in (("rows 5-29", R[4:29]), ("rows 1-33", R), ("rows 4-33", R[3:])):
    e, a_, se_e, se_a = fit(rows)
    print("LSQ %-9s: e = %.4f (se %.2f %%), A = %.3f (se %.1f %%)" % (name, e, 100 * se_e, a_, 100 * se_a))
e25, A25, _, _ = fit(R[4:29])
near(e25, 4.901, .005); near(A25, .817, .04)
near((1788 + 1782 + 1788) / 3, 1785.6, .0005)   # three recent outflow values, p.385
# same all-33 figures with l/a taken from l and a in rows 2, 3, 20
R2 = [r if n not in (2, 3, 20) else r[:4] + (r[1] * 1e-8 / (r[3] * 1e-7),) + r[5:] for n, r in enumerate(R, 1)]
e_, a_, _, _ = fit(R2)
print("l/a from l,a: all-33 plain mean %.4f, LSQ e %.4f A %.3f" % (sum(r[5] / (1 + A * r[4]) ** 1.5 for r in R2) / 33, e_, a_))
# effect of 3 % in A
up = sum(r[5] / (1 + 1.03 * A * r[4]) ** 1.5 for r in sel) / 25
print("A +3%% changes e by %.2f %%" % (100 * (up / sum(mine[4:29]) * 25 - 1)))
# do the 8 omitted drops change e? weights = 1/(printed max. error)^2
err = [6,4,2.5,1.5,.5,.7,.4,.4,.8,.5,.4,.5,.5,.5,.5,.4,.5,.7,.5,.3,.4,.4,.5,.5,.5,.5,.3,.7,.4,1,1,1,1.5]
wm = lambda i: sum(mine[k] / err[k] ** 2 for k in i) / sum(1 / err[k] ** 2 for k in i)
print("weighted e: 25 drops %.4f, 33 drops %.4f; plain mean of 30-33 %.4f, of 1-4 %.4f" % (
    wm(range(4, 29)), wm(range(33)), sum(mine[29:]) / 4, sum(mine[:4]) / 4))
near(wm(range(33)), wm(range(4, 29)), .002)
# radius check: Stokes radius divided by sqrt(1+A l/a), oil .9041, air .0012
def mu(t): return .00017856 * (1 + .00276 * (t - 15))
near(mu(25.2), .0001836, .001)
worst = 0
for T, l, v, a, la, e1, e in R[4:29]:
    a0 = sqrt(9 * mu(T) * v / (2 * 980.3 * (.9041 - .0012)))
    worst = max(worst, abs(a0 / sqrt(1 + A * la) / (a * 1e-7) - 1))
print("radius column reproduced within %.1f %%" % (100 * worst))
# Table XVIII, p.394
a1 = [5.25,4.52,7.50,9.40,7.15,11.3,5.87,8.0,11.6,12.1,6.95,6.50,5.24]
a2 = [14.9,19.8,13.8,18.8,15.1,15.9,12.2,15.8,14.4,12.7,13.9]
near(sum(a1) / len(a1), 7.8); near(sum(a2) / len(a2), 15.2)
print("XVIII ranges %.2f-%.2f (text 5.2-11.6), %.1f-%.1f (text 12.7-19.8)" % (min(a1), max(a1), min(a2), max(a2)))
# derived constants, p.396-397
N = 9655 * 3e10 / 4.891e-10
print("N = %.4g n = %.4g alpha = %.4g m = %.4g" % (N, N / 22400, 1.5 * 8.315e7 / N, 1.008 / N))
near(N, 5.922e23, .001)
near(16 * 4.891e-10 ** 2 / .000197, 1.95e-14)
# Table XV viscosities
mu15 = [1752,1748,1780,1785,1807,1811,1812,1788,1782,1788]
near(sum(mu15) / 10, 1785, .001)
# Planck row for the comparison
print("modern-value differences (SI 2019, not from sources):")
for nm, v, m in (("RG e", 4.65, 4.80320), ("Regener e", 4.79, 4.80320), ("Millikan e", 4.891, 4.80320),
                 ("Planck e", 4.69, 4.80320), ("RG N (x1.008)", 6.19 * 1.008, 6.02214), ("Millikan N", 5.922, 6.02214),
                 ("Planck N", 6.175, 6.02214)):
    print("  %-14s %+.2f %%" % (nm, 100 * (v / m - 1)))
print("PASS")
