"""units.py of chapter 18 (stage W1a). Run: python -X utf8 code/ch18/units.py   (from the book root).
Every number of CH18-FRAME.md that is not a printed number of a source is checked here.
Sections: 0 constants; 1 dates and day counts; 2 Table I and the means of Part II (Phil. Trans. 144);
3 the table of p. 349 and 273.68; 4 Part I (1853); 5 Part IV (1862); 6 Supplement (1852);
7 Part V of 1851 (Trans. RSE 20), SymPy; 8 dissipation paper (1852); 9 Thomson 1854 sum H/t;
10 Thomson 1854 thermo-electric chain; 11 Rankine and the three divisors; 12 Clausius 1854;
13 Clausius 1862 and 1865; 14 Thomson 1862 Earth paper.
A FLAG line records a printed number that differs from the recomputed one. A FLAG is a doubt, not a failure.
The last line is PASS with the number of checks."""
import math
import random
from datetime import date
from fractions import Fraction as F

import sympy as sp

N = 0
FLAGS = []


def chk(label, cond):
    global N
    N += 1
    assert cond, "FAIL: " + label


def near(label, a, b, tol):
    chk("%s: %r vs %r (tol %r)" % (label, a, b, tol), abs(a - b) <= tol)


def flag(label, printed, recomputed):
    """Record a doubt: the printed value differs from the recomputed value."""
    chk("flag %s must differ" % label, printed != recomputed)
    FLAGS.append("%s: printed %s, recomputed %s" % (label, printed, recomputed))


# ---------------------------------------------------------------- 0 constants
J, K, H, E = 1390, F("0.238"), 26224, F("0.003665")
PI_ATM = F(2117, 144)                      # one atmosphere in lb per square inch (Part II p. 348 reading)
chk("0.1 1/E = 272.851", round(float(1 / E), 3) == 272.851)
chk("0.2 772 x 1.8 = 1389.6", F(772) * F("1.8") == F("1389.6"))
near("0.3 J = 1390 against 1389.6", 1390, 1389.6, 0.5)
near("0.9 274.6 - 1/E = 1.75", 274.6 - float(1 / E), 1.749, 0.001)
near("0.4 2117/144", float(PI_ATM), 14.701, 0.001)
chk("0.5 373.7 = 273.7 + 100", F("273.7") + 100 == F("373.7"))
chk("0.6 a for alpha .00367 is 272.48", round(1 / 0.00367, 2) == 272.48)
chk("0.7 a for alpha .003665 is 272.85", round(1 / 0.003665, 2) == 272.85)
chk("0.8 1/.003653431 = 273.72 (Part II eq. (30) route)", round(1 / 0.003653431, 2) == 273.72)

# ---------------------------------------------------------------- 1 dates and day counts
D = {
    "1850-08-15": ("Thu", (1850, 8, 15)), "1851-04-21": ("Mon", (1851, 4, 21)), "1851-12-15": ("Mon", (1851, 12, 15)),
    "1852-04-19": ("Mon", (1852, 4, 19)), "1852-07-13": ("Tue", (1852, 7, 13)), "1852-09-03": ("Fri", (1852, 9, 3)),
    "1852-12-11": ("Sat", (1852, 12, 11)), "1852-12-24": ("Fri", (1852, 12, 24)), "1852-12-27": ("Mon", (1852, 12, 27)),
    "1852-12-31": ("Fri", (1852, 12, 31)), "1853-01-05": ("Wed", (1853, 1, 5)), "1853-01-14": ("Fri", (1853, 1, 14)),
    "1853-01-17": ("Mon", (1853, 1, 17)), "1853-06-15": ("Wed", (1853, 6, 15)), "1853-06-16": ("Thu", (1853, 6, 16)),
    "1853-10-14": ("Fri", (1853, 10, 14)), "1853-12-05": ("Mon", (1853, 12, 5)), "1853-12-29": ("Thu", (1853, 12, 29)),
    "1854-01-19": ("Thu", (1854, 1, 19)), "1854-05-01": ("Mon", (1854, 5, 1)), "1854-05-09": ("Tue", (1854, 5, 9)),
    "1854-06-15": ("Thu", (1854, 6, 15)), "1854-09-14": ("Thu", (1854, 9, 14)), "1855-07-24": ("Tue", (1855, 7, 24)),
    "1855-08-06": ("Mon", (1855, 8, 6)), "1855-09-12": ("Wed", (1855, 9, 12)), "1856-03-20": ("Thu", (1856, 3, 20)),
    "1856-05-12": ("Mon", (1856, 5, 12)), "1856-10-20": ("Mon", (1856, 10, 20)), "1856-11-16": ("Sun", (1856, 11, 16)),
    "1860-06-21": ("Thu", (1860, 6, 21)), "1862-01-27": ("Mon", (1862, 1, 27)), "1862-04-28": ("Mon", (1862, 4, 28)),
    "1862-06-19": ("Thu", (1862, 6, 19)), "1863-08-25": ("Tue", (1863, 8, 25)), "1865-04-24": ("Mon", (1865, 4, 24)),
    "1865-08-22": ("Tue", (1865, 8, 22)), "1865-09-04": ("Mon", (1865, 9, 4)), "1865-11-15": ("Wed", (1865, 11, 15)),
    "1867-09-23": ("Mon", (1867, 9, 23)),
}
for k, (wd, ymd) in D.items():
    chk("1.w %s is %s" % (k, wd), date(*ymd).strftime("%a") == wd)
GAPS = [  # (from, to, days)
    ("1851-04-21", "1851-12-15", 238), ("1851-12-15", "1852-04-19", 126), ("1852-04-19", "1852-09-03", 137),
    ("1852-04-19", "1853-01-14", 270), ("1852-07-13", "1852-09-03", 52), ("1852-09-03", "1852-12-11", 99),
    ("1852-12-11", "1852-12-24", 13), ("1852-12-11", "1854-01-19", 404), ("1852-12-11", "1854-05-01", 506),
    ("1851-12-15", "1852-12-11", 362), ("1853-01-05", "1853-01-17", 12), ("1853-01-17", "1854-01-19", 367),
    ("1852-12-27", "1853-01-17", 21), ("1853-12-05", "1854-01-19", 45), ("1854-01-19", "1854-05-01", 102),
    ("1851-12-15", "1854-05-01", 868), ("1854-05-01", "1854-09-27", 149), ("1853-06-16", "1854-06-15", 364),
    ("1853-06-15", "1853-10-14", 121), ("1854-05-09", "1854-06-15", 37), ("1854-06-15", "1860-06-21", 2198),
    ("1860-06-21", "1862-06-19", 728), ("1854-06-15", "1862-06-19", 2926), ("1854-06-15", "1865-04-24", 3966),
    ("1855-07-24", "1855-08-06", 13), ("1855-07-24", "1855-09-12", 50), ("1856-03-20", "1856-05-12", 53),
    ("1856-10-20", "1856-11-16", 27), ("1856-05-12", "1856-10-20", 161), ("1862-01-27", "1862-04-28", 91),
    ("1862-04-28", "1862-06-19", 52), ("1862-04-28", "1863-08-25", 484), ("1863-08-25", "1865-04-24", 608),
    ("1862-01-27", "1865-04-24", 1183), ("1865-04-24", "1865-08-22", 120), ("1865-08-22", "1865-09-04", 13),
    ("1865-04-24", "1865-11-15", 205), ("1865-08-22", "1865-11-15", 85), ("1865-09-04", "1865-11-15", 72),
    ("1865-04-24", "1867-09-23", 882), ("1856-11-16", "1865-04-24", 3081), ("1850-08-15", "1852-04-19", 613),
    ("1850-08-15", "1851-12-15", 487), ("1852-04-19", "1853-12-29", 619), ("1853-10-14", "1854-06-15", 244),
    ("1854-05-01", "1854-06-15", 45), ("1853-01-14", "1853-01-17", 3), ("1853-01-05", "1853-01-14", 9),
    ("1854-01-19", "1854-06-15", 147), ("1852-09-03", "1853-06-15", 285), ("1854-06-15", "1856-03-20", 644),
]


def iso(s):
    return date(*map(int, s.split("-")))


for a, b, n in GAPS:
    chk("1.d %s to %s = %d" % (a, b, n), (iso(b) - iso(a)).days == n)
# 27 Sept. 1854 (end of the additions of Thomson 1854) is a Wednesday
chk("1.e 27 Sept. 1854 is a Wed.", date(1854, 9, 27).strftime("%a") == "Wed")
chk("1.f 13 Sept. 1854 Wed, 15 Sept. 1854 Fri", date(1854, 9, 13).strftime("%a") == "Wed" and date(1854, 9, 15).strftime("%a") == "Fri")

# ---------------------------------------------------------------- 2 Table I (p. 325) and means of Part II
T1 = [  # n, cubic inches, water, P, P', bath, issuing, cooling
    (20, "10822", "0.51", "21.326", "14.400", "20.295", "20.201", "0.094"),
    (20, "10998", "0.30", "21.239", "14.252", "16.740", "16.615", "0.125"),
    (10, None, "0.56", "20.446", "14.609", "17.738", "17.622", "0.116"),
    (10, "10769", "0.66", "20.910", "14.772", "16.039", "15.924", "0.115"),
    (10, "10769", "0.66", "20.934", "14.775", "16.065", "15.967", "0.098"),
    (10, "10769", "0.66", "20.995", "14.779", "16.084", "15.984", "0.100"),
    (10, "10769", "0.66", "20.933", "14.782", "16.081", "15.974", "0.107"),
]
for r in T1:
    chk("2.1 bath - issuing = cooling, row P=%s" % r[3], F(r[5]) - F(r[6]) == F(r[7]))


def mean(col):
    v = [F(r[col]) for r in T1]
    return sum(v) / len(v)


near("2.2 mean water .5729", float(mean(2)), 0.5729, 0.00005)
near("2.3 mean P 20.969", float(mean(3)), 20.969, 0.0006)
near("2.4 mean P' 14.624", float(mean(4)), 14.624, 0.0006)
near("2.5 mean bath 17.006", float(mean(5)), 17.006, 0.0006)
near("2.6 mean issuing 16.898", float(mean(6)), 16.898, 0.0006)
near("2.7 mean cooling .1079 (print .108)", float(mean(7)), 0.1079, 0.00005)
near("2.8 cooling / (P - P') = .0170", float(mean(7) / (mean(3) - mean(4))), 0.0170, 0.00005)
m329 = sum(F(x) for x in ("0.0170", "0.0179", "0.0165", "0.0196", "0.0177", "0.0172", "0.0174")) / 7
chk("2.9 p. 329 mean .01761 (print .0176)", round(float(m329), 5) == 0.01761 and round(float(m329), 4) == 0.0176)
for T, ex, c, red, th in ((12.844, 60.601, 5.049, 8.33, 8.27), (19.077, 37.248, 2.938, 7.89, 8.07), (91.516, 74.938, 3.586, 4.78, 4.96)):
    near("2.10 CO2 p. 336 reduced %.3f" % T, c * 100 / ex, red, 0.006)
near("2.11 pure gas step p. 336", (3.472 * 100 - 1.052 * 4.49) / 95.51, 3.586, 0.0006)
# Rankine's simplified formula p. 337 (book's reading of the units): per 100 lb excess
P0V0, a_, C_, Kp = 17116, 1.9, 274.0, 300.7
simpl = [3 * P0V0 * a_ * C_ / (Kp * (T + C_) ** 2) * 100 / 14.7 for T in (12.844, 19.077, 91.516)]
near("2.12 simplified delta, T=12.844", simpl[0], 7.350, 0.002)
near("2.13 simplified delta, T=19.077", simpl[1], 7.041, 0.002)
near("2.14 simplified delta, T=91.516", simpl[2], 4.527, 0.002)
flag("2.15 Rankine p. 337 simplified formula against the printed theoretical 8.27", 8.27, round(simpl[0], 3))
near("2.16 ratio (T+C)^2", ((91.516 + 274.0) / (12.844 + 274.0)) ** 2, 1.624, 0.001)
near("2.17 reduced values 8.33/4.78", 8.33 / 4.78, 1.743, 0.001)

# ---------------------------------------------------------------- 3 table of p. 349
R349 = [
    ("I", "20.943", "14.777", "6.166", "0.105", "1.031", "0.174", "0.290", "289.4"),
    ("II", "21.282", "14.326", "6.956", "0.109", "0.942", "0.168", "0.291", "289.3"),
    ("III", "35.822", "14.504", "21.318", "0.375", "1.421", "0.519", "0.412", "289.97"),
    ("IV", "33.310", "14.692", "18.618", "0.364", "1.523", "0.470", "0.372", "290.065"),
    ("V", "55.441", "14.610", "40.831", "0.740", "1.892", "0.923", "0.480", "289.705"),
    ("VI", "53.471", "14.571", "38.900", "0.676", "1.814", "0.883", "0.475", "289.59"),
    ("VII", "79.464", "14.955", "64.509", "1.116", "2.272", "1.379", "0.592", "289.69"),
    ("VIII", "79.967", "14.785", "65.182", "1.142", "2.300", "1.376", "0.586", "289.73"),
]
est = []
for no, P, Pp, dP, d, c6, c7, c8, Jm in R349:
    P, Pp, dP, d, c6, c7, c8, Jm = map(F, (P, Pp, dP, d, c6, c7, c8, Jm))
    near("3.1 P - P' row %s" % no, float(P - Pp), float(dP), 0.0011)
    est.append(1 / E + 16 + c6 - c7 - c8)
pm = [F(r[8]) for r in R349]
mean_pr = sum(pm) / 8
chk("3.2 mean of printed column 289.68", round(float(mean_pr), 2) == 289.68)
chk("3.3 289.68 - 16 = 273.68 (print p. 349: 273.68)", round(float(mean_pr) - 16, 2) == 273.68)
diffs = [float(e - p) for e, p in zip(est, pm)]
near("3.4 row I sum rule", diffs[0], 0.018, 0.0005)       # 289.418 - 289.4
near("3.5 row II sum rule", diffs[1], 0.034, 0.0005)      # 289.334 - 289.3
for i, want in zip(range(2, 8), (-0.63, -0.53, -0.37, -0.28, -0.54, -0.54)):
    near("3.6 sum rule row %s" % R349[i][0], diffs[i], want, 0.006)
mean_est = sum(est) / 8
near("3.7 mean of the recomputed column 289.33", float(mean_est), 289.327, 0.001)
flag("3.8 p. 349 sum rule, rows III to VIII", "mean 289.68 printed", "mean %.3f recomputed" % float(mean_est))
# col 6 and col 7 recomputed from the formulae of p. 348 and p. 349
for no, P, Pp, dP, d, c6, c7, c8, Jm in R349:
    P, Pp, dP, d = float(P), float(Pp), float(dP), float(d)
    L = math.log(P / Pp)
    c6c = J * float(K) * d / (float(E) * H * L)
    near("3.9 col 6 row %s" % no, c6c, float(c6), 0.03)
    Ebar = 0.0036534 + (0.0000441 / 3.81) * dP / (float(PI_ATM) * L)
    c7c = 1 / float(E) - 1 / Ebar
    near("3.10 col 7 row %s" % no, c7c, float(c7), 0.03)
# p. 350 second calculation
p350 = [F(x) for x in ("289.044", "289.008", "288.849", "289.112", "288.787", "288.722", "288.505", "288.559")]
chk("3.11 p. 350 mean 288.8232 (print 288.82)", round(float(sum(p350) / 8), 4) == 288.8232)
chk("3.12 288.82 - 16 = 272.82 (not printed as such)", round(288.82 - 16, 2) == 272.82)
near("3.13 correction 288.82 - 288.851 = -.03", 288.82 - float(1 / E + 16), -0.03, 0.002)
chk("3.14 eq. (30) 273.72 against 273.68 differ by .04", round(273.72 - 273.68, 2) == 0.04)

# ---------------------------------------------------------------- 4 Part I (1853)
Pbar = 14.755
for P, b, i, c in ((36.069, 19.186, 18.810, 0.377), (35.912, 19.194, 18.832, 0.362), (35.900, 19.202, 18.854, 0.348)):
    near("4.1 bath - issuing, P=%.3f" % P, b - i, c, 0.0015)
near("4.2 delta/(P-P') row 1", 0.377 / (36.069 - Pbar), 0.01769, 0.00001)
near("4.3 delta/(P-P') row 2", 0.362 / (35.912 - Pbar), 0.01711, 0.00001)
near("4.4 delta/(P-P') row 3", 0.348 / (35.900 - Pbar), 0.01646, 0.00001)
near("4.5 p. 365 last row", 15.270 - 15.238, 0.032, 0.0015)

# ---------------------------------------------------------------- 5 Part IV (1862)
for name, c0, rows in (("air", .92, [(0, .92, .92), (7.1, .88, .87), (39.5, .75, .70), (92.8, .51, .51)]),
                       ("CO2", 4.64, [(0, 4.64, 4.64), (7.4, 4.37, 4.4), (35.6, 3.41, 3.63), (54.0, 2.95, 3.23), (93.5, 2.16, 2.57), (97.5, 2.14, 2.52)])):
    for t, act, th in rows:
        near("5.1 %s theory at %.1f" % (name, t), c0 * (273.7 / (273.7 + t)) ** 2, th, 0.015)
near("5.2 CO2 12.844: 5.049/60.601 = .0833", 5.049 / 60.601, 0.0833, 0.00005)
near("5.3 CO2 91.516: 3.586/74.938 = .0479", 3.586 / 74.938, 0.0479, 0.00005)
flag("5.4 Part IV p. 579 .0474 against .0479", 0.0474, round(3.586 / 74.938, 4))
near("5.5 100 in. Hg in lb per sq. ft by .299218/2114", 2114 / 0.299218, 7065.1, 0.1)
near("5.6 100 in. Hg in lb per sq. in.", 2114 / 0.299218 / 144, 49.06, 0.01)

# ---------------------------------------------------------------- 6 Supplement (1852)
S6 = {
    "S7": ([(1.9, .3, 1.08), (1.87, .45, 1.65), (1.9, .4, 1.43), (1.9, .5, 1.79), (1.9, .45, 1.61)], 1.51),
    "S8": ([(2.41, .5, 1.31), (2.41, .5, 1.31), (2.41, .5, 1.31), (2.41, .7, 1.83), (2.41, .6, 1.57)], 1.46),
    "S9": ([(2.9, .8, 1.73), (2.9, .8, 1.73), (3.04, .8, 1.66), (2.97, .7, 1.48)], 1.65),
    "S10": ([(4.11, 1.2, 1.95), (4.11, 1.3, 2.12), (4.11, 1.4, 2.28)], 2.12),
    "S11": ([(3.22, 3.5, 6.90), (3.31, 3.5, 6.73), (3.61, 3.8, 6.82), (2.30, 4.0, 11.05), (3.31, 6.1, 11.73), (2.58, 4.7, 11.41), (4.78, 5.3, 7.80), (1.9, 4.0, 14.34)], 9.60),
}
for s, (rows, pm_) in S6.items():
    for P, Dv, pr in rows:
        near("6.1 %s D/log10 P at P=%s" % (s, P), Dv / math.log10(P), pr, 0.02)
    near("6.2 %s mean of printed column" % s, sum(r[2] for r in rows) / len(rows), pm_, 0.011)
near("6.3 1416/1390", 1416 / 1390, 1.0187, 0.00005)
near("6.4 1430.6/1390", 1430.6 / 1390, 1.0292, 0.00005)
near("6.5 .98/1.81", 0.98 / 1.81, 0.54, 0.005)
chk("6.6 log10(10) = 1", math.log10(10) == 1)

# ---------------------------------------------------------------- 7 Part V of 1851 (Trans. RSE 20), SymPy
v, t, v0, p0, Js, Es, mu = sp.symbols("v t v0 p0 J E mu", positive=True)
p = p0 * v0 * (1 + Es * t) / v
muf = sp.Function("mu")(t)
N0 = sp.Function("N0")(t)
tau = sp.symbols("tau", positive=True)
dedv = Js / muf * sp.diff(p, t) - p                                             # second (8)
e9 = p0 * v0 * (Js * Es / muf - (1 + Es * t)) * sp.log(v / v0) + Js * sp.Integral(N0.subs(t, tau), (tau, 0, t))
chk("7.1 (9): d e/dv equals second (8)", sp.simplify(sp.diff(e9, v) - dedv) == 0)
N13 = N0 + (1 / Js) * p0 * v0 * sp.log(v / v0) * sp.diff(Js * Es / muf - (1 + Es * t), t)
chk("7.2 (13): N = (1/J) de/dt", sp.simplify(sp.diff(e9, t) / Js - N13) == 0)
K11 = sp.diff(e9, t) / Js + (1 / Js) * (sp.diff(e9, v) + p) * sp.diff(p, t) / (-sp.diff(p, v))
K14 = N13 + Es**2 * p0 * v0 / (muf * (1 + Es * t))
chk("7.3 (14): K", sp.simplify(K11 - K14) == 0)
# (10): printed integrand mu de/dv e^-phi; second (8) needs mu/J
Dd, pp_, ph = sp.symbols("D pp phi_t")           # D = de/dv, pp = p, ph = mu/J
printed10 = ph * pp_ + (Js * ph) * Dd            # d p/dt from the printed (10), integrand mu de/dv, mu = J phi'
needed = ph * (pp_ + Dd)                         # from the second (8)
chk("7.4 printed (10) differs from the second (8) by a factor J on the de/dv term",
    sp.simplify(printed10 - needed - ph * Dd * (Js - 1)) == 0 and sp.simplify(printed10 - needed) != 0)
fixed10 = ph * pp_ + (Js * ph) * Dd / Js         # with the factor 1/J
chk("7.5 (10) with the factor 1/J satisfies the second (8)", sp.simplify(fixed10 - needed) == 0)
FLAGS.append("7.6 eq. (10) of Part V (1851): the integrand lacks the factor 1/J")
ee = sp.Function("e")(v, t)
pf = sp.Function("p")(v, t)
M = (sp.diff(ee, v) + pf) / Js
Nn = sp.diff(ee, t) / Js
chk("7.7 (7): cross-derivative identity", sp.simplify(sp.diff(Js * M - pf, t) - sp.diff(Js * Nn, v) - (Js * sp.diff(M, t) - sp.diff(pf, t) - Js * sp.diff(Nn, v))) == 0)
Pr = sp.symbols("P", positive=True)
H19 = (1 / Js - Es / (mu * (1 + Es * t))) * p0 * v0 * (1 + Es * t) * sp.log(Pr)
Kd = sp.symbols("Kd")
sol = sp.solve(sp.Eq(1 / mu, (1 / Es + t) / Js + Kd / (Es * p0 * v0 * sp.log(Pr))), Kd)[0]
chk("7.8 (19) with Part I p. 357: K delta = -H", sp.simplify(sol + H19) == 0)
# footnote p. 482: 4.4 degrees at 0 C and 10 atm. TEST inputs (not printed in Part V): K .24, J 1390, E 1/273, p0 v0 = 2116.3 x 12.39
Kv, Jv, Ev, pv = 0.24, 1390.0, 1 / 273.0, 2116.3 * 12.39
mu0 = Ev / (1 / Jv + Kv * 4.4 / (pv * math.log(10)))
near("7.9 TEST implied mu(0 C)", mu0, 4.97, 0.005)
near("7.10 TEST J E", Jv * Ev, 5.0916, 0.0005)
near("7.11 TEST ratio mu(0)/(J E)", mu0 / (Jv * Ev), 0.976, 0.001)
near("7.12 TEST p0 v0 of one pound of air, 2116.3 x 12.39, against H = 26224 of Part II", pv, 26224, 5)
near("7.13 Rankine: 274.6 - 2.1 = 272.5", 274.6 - 2.1, 272.5, 1e-9)
near("7.14 'within 1/300' of 1390 is 4.63", 1390 / 300, 4.633, 0.001)

# ---------------------------------------------------------------- 8 dissipation paper (1852)
tt, S_, T_, a, Jd, tq = sp.symbols("t S T a J tq", positive=True)
mud = Jd / (tt + a)
R = sp.exp(-sp.integrate(mud.subs(tt, tq), (tq, T_, S_)) / Jd)
chk("8.1 R = (T+a)/(S+a) for mu = J/(t+a)", sp.simplify(R - (T_ + a) / (S_ + a)) == 0)
chk("8.2 1 - R = (S-T)/(S+a)", sp.simplify(1 - R - (S_ - T_) / (S_ + a)) == 0)
near("8.3 TEST S=160, T=40, a=273.7: 1-R", (160 - 40) / (160 + 273.7), 0.277, 0.0005)
w = sp.exp(-sp.integrate(mud.subs(tt, tq), (tq, 0, tt)) / Jd)
chk("8.4 weight exp(-(1/J) int_0^t mu) = a/(t+a)", sp.simplify(w - a / (tt + a)) == 0)
tv2 = [0, 3]
Tp1 = sum(F(1, x + 1) * x for x in tv2) / sum(F(1, x + 1) for x in tv2)
Tp2 = 2 / sum(F(1, x + 1) for x in tv2) - 1
chk("8.5 printed first and second forms agree: T = 3/5, so T + a = 1.6 (harmonic mean of 1 and 4)", Tp1 == Tp2 == F(3, 5))
chk("8.6 engine condition (geometric mean): T + a = 2, T = 1", math.isclose(math.sqrt(1 * 4) - 1, 1.0))
FLAGS.append("8.7 dissipation paper: the printed T (T + a = harmonic mean 1.6 for t + a = 1 and 4, so T = 0.6) differs from the engine condition (T + a = geometric mean 2, so T = 1); Thomson's note of 14 Jan. 1853 says the formulae 'require Corrections'")
chk("8.8 flag value: printed T 0.6 against engine T 1", Tp1 != 1)

# ---------------------------------------------------------------- 9 Thomson 1854, sum H/t
nloc = 5
tS = sp.symbols("t0:%d" % (nloc + 1), positive=True)
HS = sp.symbols("H0:%d" % (nloc + 1))
Sf = lambda j: sum(HS[k] / tS[k] for k in range(j + 1))
absorbed = {j: tS[j] * Sf(j - 1) for j in range(1, nloc)}
emitted = {0: HS[0]}
for j in range(1, nloc - 1):
    emitted[j] = tS[j] * Sf(j - 1) + HS[j]
net = {k: sp.simplify(HS[k] + absorbed.get(k, 0) - emitted.get(k, 0)) for k in range(nloc + 1)}
chk("9.1 intermediate temperatures cancel in the chain of engines", all(net[k] == 0 for k in range(nloc - 1)))
lawII = sp.simplify(net[nloc] / tS[nloc] + net[nloc - 1] / tS[nloc - 1])
chk("9.2 Law II on the net two-temperature system gives sum H/t", sp.simplify(lawII - sum(HS[k] / tS[k] for k in range(nloc + 1))) == 0)
random.seed(1854)
for _ in range(200):
    tv = [F(random.randint(200, 600), random.randint(1, 3)) for _ in range(nloc + 1)]
    hv = [F(random.randint(-50, 50), random.randint(1, 5)) for _ in range(nloc)]
    hv.append(-tv[nloc] * sum(hv[k] / tv[k] for k in range(nloc)))
    subs = {**{tS[k]: sp.Rational(tv[k].numerator, tv[k].denominator) for k in range(nloc + 1)},
            **{HS[k]: sp.Rational(hv[k].numerator, hv[k].denominator) for k in range(nloc + 1)}}
    vals = [net[k].subs(subs) for k in range(nloc + 1)]
    ok = all(x == 0 for x in vals[: nloc - 1]) and vals[nloc] / subs[tS[nloc]] + vals[nloc - 1] / subs[tS[nloc - 1]] == 0
    if not ok:
        raise AssertionError("9.3 exact trial failed")
N += 200
a_, b_ = sp.symbols("a b", positive=True)
Sn2, Hn1, Hn = sp.symbols("Sn2 Hn1 Hn")
sol9 = sp.solve(sp.Eq(Hn, -(a_ / b_) * (b_ * Sn2 + Hn1)), Hn)[0]
chk("9.4 print's line read as a product with a minus sign gives eq. (1)", sp.simplify(sol9 / a_ + Sn2 + Hn1 / b_) == 0)
FLAGS.append("9.5 Thomson 1854 p. 126: the printed line for H_t(n) has a minus sign and no multiplication sign; the chain is one engine off from the print's 'n-2'")
h1, h2, t1, t2 = sp.symbols("h1 h2 t1 t2", positive=True)
chk("9.6 Carnot cycle H/t - H'/t' = 0 from section 99", sp.simplify(sp.solve(sp.Eq(h1 / h2, t1 / t2), h1)[0] / t1 - h2 / t2) == 0)

# ---------------------------------------------------------------- 10 Thomson 1854 thermo-electric chain
Tt, Tp, x_ = sp.symbols("T Tp x", positive=True)
Pi = sp.Function("Pi")
s1, s2 = sp.Function("sigma1"), sp.Function("sigma2")
lhs14 = Pi(Tt) / Tt - Pi(Tp) / Tp + sp.Integral((s1(x_) - s2(x_)) / x_, (x_, Tp, Tt))
eq15 = sp.Derivative(Pi(Tt) / Tt, Tt).doit() + (s1(Tt) - s2(Tt)) / Tt
chk("10.1 (15) from (14) by differentiation", sp.simplify(sp.diff(lhs14, Tt).doit() - eq15) == 0)
Ss = sp.symbols("S")
sol16 = sp.solve(sp.diff(Pi(Tt) / Tt, Tt) + Ss / Tt, Ss)[0]
chk("10.2 (16) s1 - s2 = Pi/t - dPi/dt", sp.simplify(sol16 - (Pi(Tt) / Tt - sp.diff(Pi(Tt), Tt))) == 0)
F13 = Js * (Pi(Tt) - Pi(Tp) + sp.Integral(Pi(x_) / x_ - sp.diff(Pi(x_), x_), (x_, Tp, Tt)))
chk("10.3 (17) F = J int Pi/t dt from (13) and (16)", sp.simplify(F13.doit() - Js * sp.Integral(Pi(x_) / x_, (x_, Tp, Tt)).doit()) == 0)
tau_ = sp.symbols("tau", positive=True)
F18S = Js * (sp.diff(Pi(Tt), Tt) + Ss) * tau_
chk("10.4 (19) F = J Pi tau / t from (18) and (16)", sp.simplify(F18S.subs(Ss, Pi(Tt) / Tt - sp.diff(Pi(Tt), Tt)) - Js * Pi(Tt) / Tt * tau_) == 0)
sol120 = sp.dsolve(sp.Eq(sp.diff(Pi(Tt) / Tt, Tt), 0), Pi(Tt))
chk("10.5 section 120: Pi proportional to t when s1 = s2", sp.simplify(sol120.rhs / Tt).is_constant(Tt))

# ---------------------------------------------------------------- 11 Rankine and the three divisors
random.seed(7)
for _ in range(200):
    k = F(random.randint(1, 50), random.randint(1, 9))
    kappa = F(-random.randint(0, 300), 1)
    ta, tb = F(random.randint(400, 900)), F(random.randint(100, 399))
    dF = F(random.randint(1, 40), random.randint(1, 7))
    Q1, Q2 = k * (ta - kappa), k * (tb - kappa)
    H1, H2 = Q1 * dF, Q2 * dF
    assert (H1 - H2) / H1 == (Q1 - Q2) / Q1
    TA, TB = ta - kappa, tb - kappa
    assert H1 / TA - H2 / TB == 0
    assert H1 / Q1 == (H1 / TA) / k
    if kappa != 0:
        assert H1 / ta - H2 / tb != 0
N += 200
chk("11.1 the 200 trials ran (Rankine H = Q dF; sum H/T = 0 with T = t - kappa; H/t not constant if kappa != 0)", True)

# ---------------------------------------------------------------- 12 Clausius 1854
Qs, Q1s, Qps = sp.symbols("Q Q1 Qp")
fs, Fs = sp.Function("f"), sp.Function("F")
tc, tcp, tc1, tc2 = sp.symbols("t tp t1 t2")
eq7 = sp.expand((-Qs * fs(tc) + Q1s * Fs(tc1, tc2)) + (Qps * fs(tcp) + Q1s * (-Fs(tc1, tc2))))
chk("12.1 (7) from (5), (6) and (4)", sp.simplify(eq7 - (-Qs * fs(tc) + Qps * fs(tcp))) == 0)
Qp_sol = sp.solve(sp.Eq(-Qs * fs(tc) + Qps * fs(tcp), 0), Qps)[0]
F_sol = sp.solve(sp.Eq(sp.simplify(((Qps - Qs) * fs(tcp) + Qs * Fs(tc, tcp)).subs(Qps, Qp_sol)), 0), Fs(tc, tcp))[0]
chk("12.2 (8) F(t,t') = f(t') - f(t)", sp.simplify(F_sol - (fs(tcp) - fs(tc))) == 0)
T1s, T2s = sp.symbols("T1 T2", positive=True)
chk("12.3 passage of Q from T1 to T2 equals the double transformation", sp.simplify(Qs * (1 / T2s - 1 / T1s) - (Qs / T2s + (-Qs) / T1s)) == 0)
Ta, Tb, Qh, Qc = sp.symbols("Ta Tb Qh Qc", positive=True)
chk("12.4 N = 0 gives Qc/Qh = Tb/Ta", sp.simplify(sp.solve(sp.Eq(-Qh / Ta + Qc / Tb, 0), Qc)[0] / Qh - Tb / Ta) == 0)
Qt, Qv, Qtv, Qvt, Tx, Txp = sp.symbols("Qt Qv Qtv Qvt T Tprime")
cond = (Qvt / Tx - Txp * Qv / Tx**2) - Qtv / Tx
chk("12.5 (12): integrability condition", sp.simplify(cond * Tx**2 - (-(Qv * Txp) + Tx * (Qvt - Qtv))) == 0)
Aa, Cc = sp.symbols("A C", positive=True)
at, tt_ = sp.symbols("a t", positive=True)
chk("12.6 (14) with T = a + t: C = A (a + t)", sp.simplify(sp.solve(sp.Eq(sp.diff(at + tt_, tt_) / (at + tt_), Aa / Cc), Cc)[0] - Aa * (at + tt_)) == 0)
pK, vK, KK = sp.symbols("p v K", positive=True)
pfun = (at + tt_) / vK * KK
chk("12.7 (16) (dp/dt)/p = 1/(a + t)", sp.simplify(sp.diff(pfun, tt_) / pfun - 1 / (at + tt_)) == 0)
Tfun = sp.Function("T")
sol17 = sp.dsolve(sp.Eq(sp.Derivative(Tfun(tt_), tt_) / Tfun(tt_), 1 / (at + tt_)), Tfun(tt_))
chk("12.8 (17), (18) T = (a + t) times a constant", sp.simplify(sol17.rhs / (at + tt_)).is_constant(tt_))

# ---------------------------------------------------------------- 13 Clausius 1862 and 1865
Tq, Xq, Aq, Rq, mq, cq, T0q, vq = sp.symbols("T X A R m c T0 v", positive=True)
Mf, Nf = sp.Function("M")(Tq, Xq), sp.Function("N")(Tq, Xq)
lhs, rhs = sp.diff(Mf / Tq, Xq), sp.diff(Nf / Tq, Tq)
chk("13.1 (20) expanded", sp.simplify((lhs - rhs) - (sp.diff(Mf, Xq) / Tq - sp.diff(Nf, Tq) / Tq + Nf / Tq**2)) == 0)
chk("13.2 (20) with (18) leaves N/T^2, so N = 0 (22)", sp.simplify((lhs - rhs).subs(sp.diff(Mf, Xq), sp.diff(Nf, Tq)) - Nf / Tq**2) == 0)
dQ65, dHq, dZq = sp.symbols("dQ65 dH dZ")
eqII = sp.simplify((-dQ65 + dHq) / Tq + dZq)                 # (II) of 1862 with dQ_1862 = -dQ_1865
chk("13.3 (II) of 1862 equals dS - dQ/T of 1865 for dS = dH/T + dZ", sp.simplify(eqII - ((dHq / Tq + dZq) - dQ65 / Tq)) == 0)
chk("13.4 (29) Z - Z0 = m c log(T0/T)", sp.simplify(sp.expand_log(-(mq * cq * sp.log(Tq / T0q)) - mq * cq * sp.log(T0q / Tq), force=True)) == 0)
Zq = Aq * Rq * sp.log(vq)
chk("13.5 perfect gas: Z = A R log v gives (1/A) dZ/dv = dp/dT", sp.simplify(sp.diff(Zq, vq) / Aq - sp.diff(Rq * Tq / vq, Tq)) == 0)
d_, TA_, TB_ = sp.symbols("d T1 T2", positive=True)
chk("13.6 -dH/T1 + dH/T2 = dH (T1 - T2)/(T1 T2)", sp.simplify(-d_ / TA_ + d_ / TB_ - d_ * (TA_ - TB_) / (TA_ * TB_)) == 0)
pg, cg, Tg = sp.symbols("p c T", positive=True)
vgas = Rq * Tg / pg
chk("13.7 (65) with pv = RT and C = c + A R gives (66)",
    sp.simplify((cg + Aq * Rq) / Tg - (cg / Tg + Aq * Rq * sp.diff(sp.log(vgas), Tg))) == 0 and
    sp.simplify(-Aq * sp.diff(vgas, Tg) - Aq * Rq * sp.diff(sp.log(vgas), pg)) == 0)
chk("13.8 (65) integrable for the perfect gas", sp.simplify(sp.diff((cg + Aq * Rq) / Tg, pg) - sp.diff(-Aq * sp.diff(vgas, Tg), Tg)) == 0)
Sx, Sin, Ip = sp.symbols("S_final S_init I_path")
chk("13.9 (71) N = S - S0 - int dQ/T from (70) and (64)", sp.simplify((-Ip - (Sin - Sx)) - (Sx - Sin - Ip)) == 0)
cc, AR = F(3, 2), F(1)
near("13.10 TEST (67) S - S0 = 1.5 log 2 + log 3 (path independent)", float(cc) * math.log(2) + float(AR) * math.log(3), 2.138, 0.001)
chk("13.11 dH/T is a complete differential when H depends on T only", sp.diff(sp.Function("H")(Tq).diff(Tq) / Tq, vq) == 0)

# ---------------------------------------------------------------- 14 Thomson 1862 (Earth paper)
xe, te, ke, Ve, v0e, ze = sp.symbols("x t kappa V v0 z", positive=True)
dvdx = Ve / sp.sqrt(sp.pi * ke * te) * sp.exp(-xe**2 / (4 * ke * te))
ve = v0e + Ve * sp.erf(xe / (2 * sp.sqrt(ke * te)))
chk("14.1 printed (3): dv/dx", sp.simplify(sp.diff(ve, xe) - dvdx) == 0)
chk("14.2 printed (1): dv/dt = kappa d2v/dx2", sp.simplify(sp.diff(ve, te) - ke * sp.diff(ve, xe, 2)) == 0)
chk("14.3 integral of exp(-z^2) from 0 to infinity is sqrt(pi)/2", sp.integrate(sp.exp(-ze**2), (ze, 0, sp.oo)) == sp.sqrt(sp.pi) / 2)
kap, Vv = 400.0, 7000.0


def grad(V_, t_, x_):
    return V_ / math.sqrt(math.pi * kap * t_) * math.exp(-x_**2 / (4 * kap * t_))


near("14.4 sqrt(pi 400) = 35.4", math.sqrt(math.pi * 400), 35.4, 0.06)
near("14.5 exp(-5.6) = 1/270", 1 / math.exp(-5.6), 270, 0.5)
near("14.6 3 000 000 ft in miles = 568", 3e6 / 5280, 568, 0.2)
near("14.7 exponent at 3 000 000 ft, 1e9 years = 5.6", 3e6**2 / (1600 * 1e9), 5.625, 0.001)
near("14.8 sqrt(pi kappa t), t=1e8: 354 491 against print 354 000", math.sqrt(math.pi * kap * 1e8), 354491, 1)
near("14.9 4 kappa t = 1.6e11", 4 * kap * 1e8, 1.6e11, 1)
near("14.10 354000/7000 = 50.57", 354000 / 7000, 50.57, 0.01)
near("14.11 7000/(sqrt(pi)/2) = 7899 (print 7900)", Vv / (0.5 * math.sqrt(math.pi)), 7899, 1)
near("14.12 surface gradient 1/50.64", 1 / grad(Vv, 1e8, 0), 50.64, 0.01)
near("14.13 gradient at 400 000 ft recomputed 1/137.7", 1 / grad(Vv, 1e8, 4e5), 137.7, 0.1)
flag("14.14 gradient at 400 000 ft: 1/141 printed", 141, round(1 / grad(Vv, 1e8, 4e5), 1))
g0, g8 = grad(Vv, 1e8, 0), grad(Vv, 1e8, 8e5)
near("14.15 ratio at 800 000 ft = .0183", g8 / g0, 0.0183, 0.0001)
chk("14.16 ratio below 1/50 and gradient below 1/2550", g8 / g0 < 1 / 50 and g8 < 1 / 2550)
near("14.17 gradient at 10 000 years 1.975 (print 2)", grad(Vv, 1e4, 0), 1.975, 0.001)
for yr, pr in ((40000, 1.0), (160000, 0.5), (4000000, 0.1), (100000000, 0.02)):
    near("14.18 table at %d years" % yr, 2 * math.sqrt(10000 / yr), pr, 1e-9)
chk("14.19 1e8 - 4e6 = 96 000 000 and sqrt(4e6/1e8) = 1/5", 100000000 - 4000000 == 96000000 and math.isclose(math.sqrt(4e6 / 1e8), 0.2))
G = 1 / 50
near("14.20 age V=10 000: 198.9 million", 10000**2 / (math.pi * kap * G**2), 198.9e6, 0.1e6)
near("14.21 age V=7000: 97.5 million", 7000**2 / (math.pi * kap * G**2), 97.5e6, 0.1e6)
near("14.22 200/98 = (10000/7000)^2", 200 / 98, (10000 / 7000) ** 2, 0.002)
near("14.23 Poisson excess 1250 years = 25.07", G * math.sqrt(math.pi * kap * 1250), 25.07, 0.01)
near("14.24 Poisson excess 5000 years = 50.13", G * math.sqrt(math.pi * kap * 5000), 50.13, 0.01)
ages = {d: 7000**2 * d**2 / (math.pi * kap) for d in (15, 20, 50, 100, 110)}
near("14.25 age at G = 1/15: 8.8 million", ages[15], 8.8e6, 0.1e6)
near("14.26 age at G = 1/20: 15.6 million", ages[20], 15.6e6, 0.1e6)
near("14.27 age at G = 1/100: 389 million", ages[100], 389e6, 1e6)
near("14.28 age at G = 1/110: 471 million", ages[110], 471e6, 1e6)
FLAGS.append("14.29 Thomson 1862: the limits 20 and 400 million years are not reproduced from one set of printed inputs (G = 1/20 gives 15.6, G = 1/100 gives 389 million at V = 7000)")
chk("14.30 notice 50 to 500 against paper 20 to 400: ratios 2.5 and 1.25", 50 / 20 == 2.5 and 500 / 400 == 1.25)
near("14.31 Hirn: 100/273 = .366", 100 / 273, 0.366, 0.001)

print("FLAGS (printed values that differ from the recomputed ones; these are doubts, not failures):")
for f in FLAGS:
    print("  FLAG", f)
print("PASS (%d checks)" % N)
