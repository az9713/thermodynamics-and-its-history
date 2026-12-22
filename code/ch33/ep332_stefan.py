"""Numbers of section 33.2 (Stefan 1879). Run: python -X utf8 ep332_stefan.py
Data are the printed numbers of Stefan, Sitzungsber. Wien 79 II, pp. 391-428."""
from datetime import date
from math import log, exp, pi, sqrt

a = 1.0077                      # as printed, p. 391
a100 = 2.146                    # as printed, p. 413 (used in the quotients)
T4 = lambda t: (273 + t) ** 4

born, day = date(1835, 3, 24), date(1879, 3, 20)
age = day.year - born.year - ((day.month, day.day) < (born.month, born.day))
assert age == 43

# p. 392, shell 0 C
t = list(range(80, 241, 20))
obs = [1.74, 2.30, 3.02, 3.88, 4.89, 6.10, 7.40, 8.81, 10.69]
new = [1.66, 2.30, 3.05, 3.92, 4.93, 6.09, 7.42, 8.92, 10.62]
dp_res = [2, -3, -3, -1, 2, 7, 6, -8, 1]
for ti, p in zip(t, new):
    assert abs((T4(ti) - T4(0)) / 6e9 - p) < 0.006
S4 = sum(abs(o - p) for o, p in zip(obs, new)); Sdp = sum(map(abs, dp_res)) / 100
assert round(S4, 2) == 0.40 and Sdp == 0.33
rel = max(abs(o - p) / o for o, p in zip(obs, new))
assert 0.044 < rel < 0.047          # 80 degrees: 0.08 of 1.74
assert abs(0.11 / 8.81 - 0.0125) < 0.0001

# equal logarithmic slopes: 4/T = ln a
Tstar = 4 / log(a)
assert abs(Tstar - 521.5) < 0.2
print("T* = %.1f K = %.0f C" % (Tstar, Tstar - 273))

def D(exc, shell):              # quotient of the two laws for one excess
    T2 = 273 + shell
    return ((T2 + exc) ** 4 - T2 ** 4) / (a100 ** (exc / 100) - 1)

# pp. 406-407, bare and silvered, shell 20
exc = [100, 120, 140, 160, 180, 200]
glas = [4.99, 6.46, 8.05, 9.85, 11.76, 14.04]
silb = [2.80, 3.50, 4.32, 5.19, 6.02, 6.93]
diff = [2.19, 2.96, 3.73, 4.66, 5.74, 7.11]
assert all(abs(g - s - d) < 1e-9 for g, s, d in zip(glas, silb, diff))
q_dp = [1.911, 1.977, 1.950, 1.947, 1.944, 1.972]
q_4 = [1329, 1363, 1343, 1341, 1345, 1375]
for e, d, qa, qb in zip(exc, diff, q_dp, q_4):
    assert abs(d / (a100 ** (e / 100) - 1) - qa) < 0.008
    assert abs(d / ((293 + e) ** 4 - 293 ** 4) * 1e12 - qb / 10) < 0.3
def spread(v):
    m = sum(v) / len(v)
    return 100 * (max(v) - min(v)) / m
print("p407 spread DP %.1f %%, T4 %.1f %%" % (spread(q_dp), spread(q_4)))
assert abs(spread(q_dp) - 3.4) < 0.1 and abs(spread(q_4) - 3.4) < 0.1
Dv = [D(e, 20) for e in exc]
print("D(exc) shell 20 spread %.1f %%" % spread(Dv))
assert spread(Dv) < 1.6

# pp. 408-409, de la Provostaye and Desains
c4 = [4648, 4588, 4621, 4624, 4641]; cdp = [6212, 6236, 6327, 6373, 6432]
b4 = [5156, 5123, 5157]; bdp = [6818, 7014, 7109]
print("p408 %.1f %.1f ; black-gold %.1f %.1f" % (spread(c4), spread(cdp), spread(b4), spread(bdp)))
assert abs(spread(c4) - 1.3) < 0.05 and abs(spread(cdp) - 3.5) < 0.05
assert abs(spread(b4) - 0.7) < 0.05 and abs(spread(bdp) - 4.2) < 0.05
assert all(x < y for x, y in zip(cdp, cdp[1:])) and all(x < y for x, y in zip(bdp, bdp[1:]))
assert abs(spread([5407, 5418, 5417]) - 0.2) < 0.05 and abs(spread([7044, 7105, 7277]) - 3.3) < 0.05

# p. 414: from the quotient to H100 - H0
AA = 135e-12 * 0.45
assert abs(AA - 6075e-14) < 1e-20
x = AA * 273 ** 4; assert abs(x - 0.3374) < 5e-5
AT0 = 0.3374 * 1.03; assert abs(AT0 - 0.3475) < 5e-5
H = 0.3475 * ((373 / 273) ** 4 - 1); assert abs(H - 0.8635) < 1e-3
assert abs(0.8635 / 0.88 - 0.981) < 5e-4
assert abs(0.3054 * 1.03 - 0.3146) < 5e-5
assert abs(0.3146 * ((373 / 273) ** 4 - 1) - 0.7818) < 1e-3
assert abs(0.7818 / 0.88 - 0.888) < 1e-3 and abs(0.7961 / 0.88 - 0.905) < 1e-3

# modern constant (later knowledge); 1 cal = 4.184 J assumed
h, k, c = 6.62607015e-34, 1.380649e-23, 299792458.0
sigma = 2 * pi ** 5 * k ** 4 / (15 * h ** 3 * c ** 2)
sig_cal = sigma * 1e-4 * 60 / 4.184          # cal cm^-2 min^-1 K^-4
A_st = 1 / (373 ** 4 - 273 ** 4)
H_mod = sig_cal * (373 ** 4 - 273 ** 4); H0_mod = sig_cal * 273 ** 4
print("sigma %.4e cal; A Stefan %.4e; ratio %.3f; H %.3f H0 %.3f" % (sig_cal, A_st, A_st / sig_cal, H_mod, H0_mod))
assert abs(H_mod - 1.12) < 0.005 and abs(H0_mod - 0.452) < 0.001 and abs(A_st / sig_cal - 0.891) < 0.001
assert abs(A_st * 273 ** 4 - 0.40) < 0.005 and abs(1 / (a100 - 1) - 0.87) < 0.005

# p. 421, Tyndall through Wuellner
assert abs(122 / 10.4 - 11.7) < 0.05
r = (1473 / 798) ** 4; assert abs(r - 11.6) < 0.05
n = log(11.7) / log(1473 / 798); assert abs(n - 4.01) < 0.005
old = a ** 675; old2 = a100 ** 6.75
assert abs(old - 177) < 0.6 and abs(old2 - 173) < 0.6
n_lo = log(11.7) / log(1373 / 798); n_hi = log(11.7) / log(1573 / 798)
print("n %.3f, 1100C %.2f, 1300C %.2f, old %.1f / %.1f" % (n, n_lo, n_hi, old, old2))
assert abs(n_lo - 4.53) < 0.005 and abs(n_hi - 3.62) < 0.005

# pp. 421-422, Draper
Td = [800, 864, 927, 991, 1055, 1119, 1183, 1247, 1311, 1375, 1439, 1502, 1566]
M = [.87, 1.10, 1.50, 1.80, 2.20, 2.80, 3.70, 5.00, 6.80, 8.60, 10.0, 12.5, 15.5]
q = [I / T ** 4 * 1e13 for T, I in zip(Td, M)]
assert [round(z) for z in q] == [21, 20, 20, 19, 18, 18, 19, 21, 23, 24, 23, 25, 26]
print("Draper q %.1f to %.1f ratio %.2f" % (min(q), max(q), max(q) / min(q)))
X = [log(T) for T in Td]; Y = [log(I) for I in M]
N = len(X); mx, my = sum(X) / N, sum(Y) / N
Sxx = sum((v - mx) ** 2 for v in X)
slope = sum((u - mx) * (v - my) for u, v in zip(X, Y)) / Sxx
res = [v - my - slope * (u - mx) for u, v in zip(X, Y)]
se = sqrt(sum(z * z for z in res) / (N - 2) / Sxx)
print("Draper exponent %.2f +- %.2f" % (slope, se))
assert abs(slope - 4.39) < 0.005 and abs(se - 0.13) < 0.005
assert abs(15.5 / 0.87 - 17.8) < 0.05 and abs((1566 / 800) ** 4 - 14.7) < 0.05
assert abs(a ** 766 - 356) < 2
assert abs(a ** 400 - 21.5) < 0.1 and abs(a ** 800 - 462.2) < 1

# pp. 423-425, Ericsson
ratio4 = lambda hi, lo: (T4(hi) - T4(15)) / (T4(lo) - T4(15))
assert abs(242.9 / 3.1 - 78.4) < 0.1
assert abs(ratio4(1615, 115) - 805) < 2 and abs(ratio4(215, 115) - 3.16) < 0.005
xc = (3.16 * 3.1 - 6.5) / (3.16 - 2); assert abs(xc - 2.84) < 0.005
corr = lambda x: (242.9 - 16 * x) / (3.1 - x)
print("corrected ratio x=2.84: %.0f, x=2.80: %.0f, x=2.90: %.0f" % (corr(2.84), corr(2.80), corr(2.90)))
assert abs(corr(2.84) - 760) < 2 and abs(corr(2.80) - 660) < 3 and abs(corr(2.90) - 983) < 3

# pp. 425-427, Sun
for H0, T in [(0.4, 5586), (0.04, 10147)]:
    assert abs(273 * (84888 / H0) ** 0.25 - 273 - T) < 10
# pp. 425-426: the old law with m = 0.87; Violle's sun, 1.44 times Pouillet's
for eps, printed in [(1.0, 1497), (0.1, 1797)]:
    assert int(log(84888 / (0.87 * eps)) / log(a)) == printed
for T in (5586, 10147):
    rise = ((T + 273) * 1.44 ** 0.25 - 273) / T - 1
    assert 0.095 < rise < 0.105      # the paper: by 10 percent

# pp. 407-410: units of the tables of quotients
t0 = 75.1
assert round(0.03640 / ((273 + t0) ** 4 - 287.7 ** 4) * 1e15) == 4648
assert round(0.03640 / (a100 ** ((t0 - 14.7) / 100) - 1) * 1e5) == 6212
assert round(2.19 / (393 ** 4 - 293 ** 4) * 1e13) == 1329

# p. 425: conduction subtracted at 1600
assert round(16 * 2.84, 1) == 45.4

# ratio of the two laws over the range of the p. 392 table (shell 0 C)
R = [(T4(ti) - T4(0)) / (a ** ti - 1) for ti in t]
sp = 100 * (max(R) - min(R)) / (sum(R) / len(R))
print("p392 ratio of the two laws varies by %.1f %%" % sp)
assert 3.5 < sp < 5.0

# all quotients by a^delta - 1 with a^100 = 2.146, pp. 407-410: (excess, difference, printed)
def four(x):
    while x < 1000:
        x *= 10
    return x
rows = [(e, d, round(q * 1000)) for e, d, q in zip(exc, diff, q_dp)]
rows += [(t_ - 14.7, d, p) for t_, d, p in [
    (75.1, .03640, 6212), (96.86, .05442, 6236), (108.6, .06633, 6327), (121.884, .08075, 6373),
    (136.584, .09881, 6432), (63.57, .03084, 6818), (108.58, .07351, 7014), (121.77, .08992, 7109),
    (108.58, .10864 - .04346, 6220), (121.77, .12960 - .05078, 6231), (48.18, .02049, 7044),
    (55.55, (.02593 + .02605 + .02605) / 3, 7105), (80.98, (.04820 + .04769) / 2, 7277)]]
calc = [four(d / (a100 ** (e / 100) - 1)) for e, d, _ in rows]
off = [(p, round(c_)) for (_, _, p), c_ in zip(rows, calc) if abs(c_ - p) > 8]
print("quotients:", len(rows), "off:", off)
assert len(rows) == 19 and off == [(7044, 7034)]
c6 = [d / (a100 ** (e / 100) - 1) for e, d in zip(exc, diff)]
print("p407 recomputed", ["%.3f" % v for v in c6])
assert [abs(v - q) < 0.002 for v, q in zip(c6, q_dp)] == [True, False, True, True, True, True]
assert abs(c6[1] - 1.973) < 0.0006
print("PASS")
