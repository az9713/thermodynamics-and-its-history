"""Numbers of section 34.2 (Lummer and Pringsheim, long waves). Ends with PASS."""
from math import exp, log, expm1, gamma
from statistics import median

ok = True


def show(name, value, target, tol):
    global ok
    good = abs(value - target) <= tol
    ok &= good
    print(f"{'ok  ' if good else 'FAIL'} {name}: {value:.6g}")


def true(name, cond):
    global ok
    ok &= bool(cond)
    print(f"{'ok  ' if cond else 'FAIL'} {name}")


LAM = (12.3, 13.25, 15.0, 16.5, 17.9)
TS = (287, 373, 700, 1095, 1200, 1492, 1650)
LMT = 2940
# Table III, p. 178: observed, (4; 1,3), Thiesen, Wien
RAW = """
.040 .038 .030 .023 .020|.040 .037 .031 .026 .022|.040 .037 .032 .028 .024|.039 .036 .030 .026 .022
.099 .088 .066 .050 .041|.104 .090 .070 .055 .045|.107 .095 .074 .060 .049|.107 .094 .074 .060 .049
.49 .40 .26 .18 .14|.51 .41 .27 .18 .15|.57 .45 .31 .22 .17|.47 .36 .23 .16 .12
1.11 .87 .52 .37 .27|1.11 .86 .56 .40 .29|1.24 .95 .60 .42 .30|.85 .63 .38 .26 .18
1.29 1.00 .59 .42 .31|1.28 .99 .63 .45 .33|1.41 1.08 .68 .47 .34|.93 .69 .42 .28 .19
1.78 1.35 .80 .56 .41|1.75 1.34 .85 .60 .43|1.87 1.41 .87 .60 .43|1.11 .81 .48 .31 .22
1.96 1.52 .92 .63 .46|2.01 1.53 .96 .67 .48|2.11 1.58 .97 .66 .48|1.23 .89 .52 .34 .23
"""
TAB = [[[float(x) for x in b.split()] for b in row.split("|")] for row in RAW.strip().split("\n")]
OBS = {T: TAB[i][0] for i, T in enumerate(TS)}


def cst(mu, nu):
    return mu / nu * LMT**nu


def E(mu, nu, l, T):
    return T**(5 - mu) * l**-mu * exp(-cst(mu, nu) / (l * T)**nu)


FAM = {"Wien": (5, 1), "Thiesen": (4.5, 1), "Rayleigh": (4, 1), "LJ": (4, 1.3)}

# maximum: c = (mu/nu)(lm T)^nu puts the maximum at lm T = 2940
for name, (mu, nu) in FAM.items():
    f = lambda x: x**-mu * exp(-cst(mu, nu) / x**nu)
    true(f"{name}: maximum at lambda T = 2940", f(2940) > f(2930) and f(2940) > f(2950))
show("Wien c", cst(5, 1), 14700, 0)
show("Thiesen c", cst(4.5, 1), 13230, 0)
show("Rayleigh c", cst(4, 1), 11760, 0)
show("lambda_m at 287", LMT / 287, 10.24, .01)


# total energy: integral = T^4 Gamma((mu-1)/nu) c^(-(mu-1)/nu) / nu (C = 1)
def total(mu, nu, T):
    c, s, h, lo, hi = cst(mu, nu), 0.0, 0.002, log(100.0) - log(T), log(1e9) - log(T)
    u = lo
    while u < hi:
        s += E(mu, nu, exp(u), T) * exp(u) * h
        u += h
    return s


for name, (mu, nu) in FAM.items():
    c = cst(mu, nu)
    closed = lambda T: T**4 * gamma((mu - 1) / nu) * c**(-(mu - 1) / nu) / nu
    show(f"{name}: total, numeric over closed form", total(mu, nu, 1000) / closed(1000), 1, .002)


# local constant c_loc = -lambda d ln E / d(1/T) = (5-mu) lambda T + c nu (lambda T)^(1-nu)
def cloc(mu, nu, x):
    return (5 - mu) * x + cst(mu, nu) * nu * x**(1 - nu)


for name, (mu, nu) in FAM.items():
    l, s, d = 12.3, 1 / 1000, 1e-9
    num = -l * (log(E(mu, nu, l, 1 / (s + d))) - log(E(mu, nu, l, 1 / (s - d)))) / (2 * d)
    show(f"{name}: local constant, numeric over formula", num / cloc(mu, nu, 12300), 1, 1e-4)
for name, T, target in (("LJ", 287, 14677), ("LJ", 1430, 24460), ("Thiesen", 1430, 22025), ("Rayleigh", 1430, 29349), ("Wien", 1430, 14700), ("Rayleigh", 287, 15290)):
    show(f"{name}: local constant at 12.3, {T}", cloc(*FAM[name], 12.3 * T), target, 30)
show("LJ: minimum of local constant at lambda T", 1.2**(1 / 1.3) * LMT, 3382, 2)
true("data range starts above that minimum", 12.3 * 287 > 3382)


def secant(l, E1, E2, T1, T2):
    return l * log(E2 / E1) / (1 / T1 - 1 / T2)


# 12.3 mu: constant from three temperature intervals, with the rounding bounds of the print
def bounds(l, a, b, T1, T2, half=(.005, .005)):
    return (secant(l, a + half[0], b - half[1], T1, T2), secant(l, a - half[0], b + half[1], T1, T2))


for (T1, T2, a, b, ha, target, lo, hi) in ((287, 700, .040, .49, .0005, 14991, 14855, 15127),
                                          (700, 1200, .49, 1.29, .005, 20003, 19713, 20295),
                                          (1200, 1650, 1.29, 1.96, .005, 22639, 22291, 22987)):
    show(f"12.3: constant {T1}-{T2}", secant(12.3, a, b, T1, T2), target, 3)
    l_, h_ = bounds(12.3, a, b, T1, T2, (ha, .005))
    show("  low bound", l_, lo, 3)
    show("  high bound", h_, hi, 3)
show("ratio 1650/287 observed", 1.96 / .040, 49.0, .01)
show("  lowest within rounding", 1.955 / .0405, 48.27, .01)
show("  highest", 1.965 / .0395, 49.75, .01)
show("ratio Wien c=14700", E(5, 1, 12.3, 1650) / E(5, 1, 12.3, 287), 31.1, .2)
show("ratio LJ", E(4, 1.3, 12.3, 1650) / E(4, 1.3, 12.3, 287), 50.7, .1)
show("Wien limit T->inf over 287, 12.3", exp(14700 / (12.3 * 287)), 64.3, .1)
# temperature that Wien with c = 14700 would need to give 1.96 in place of 1.23 at 1650
show("temperature needed", 1 / (1 / 1650 - 12.3 * log(1.96 / 1.23) / 14700), 4625, 10)

# constant between 1200 and 1650 for the five wavelengths; printed (1193-1638); LJ (1193-1638)
BOOK, PRINTED, LJS = (22639, 24411, 29321, 29437, 31083), (24800, 25300, 28600, 30400, 31700), []
for j, l in enumerate(LAM):
    show(f"book constant {l}", secant(l, OBS[1200][j], OBS[1650][j], 1200, 1650), BOOK[j], 3)
    LJS.append(secant(l, E(4, 1.3, l, 1193), E(4, 1.3, l, 1638), 1193, 1638))
    print(f"     bounds {bounds(l, OBS[1200][j], OBS[1650][j], 1200, 1650)}")
    print(f"     LJ 1193-1638: {LJS[-1]:.0f}; over printed {LJS[-1] / PRINTED[j] - 1:+.1%}")
for v, t in zip(LJS, (24065, 25235, 27423, 29326, 31122)):
    show("LJ secant", v, t, 3)
true("LJ secants within 5 percent of the printed constants", all(abs(v / p - 1) < .05 for v, p in zip(LJS, PRINTED)))

# Table II from Table III at 1650
for j, t in enumerate((37, 41, 43, 46, 50)):
    show("Wien shortfall at 1650, percent", 100 * (TAB[6][0][j] - TAB[6][3][j]) / TAB[6][0][j], t, .6)

# flap correction: size of E(85 K) against E(287 K)
for mu, nu, l, t in ((5, 1, 12.3, 5e-5), (5, 1, 17.9, 1.1e-3), (4, 1.3, 12.3, 1.5e-4), (4, 1.3, 17.9, 2.5e-3)):
    v = E(mu, nu, l, 85) / E(mu, nu, l, 287)
    print(f"     E(85)/E(287) mu={mu} nu={nu} {l}: {v:.3g}")
    true("  below 0.4 percent", v < .004)


# fits against the observed values, one free scale each
def med(mu, nu):
    r = [E(mu, nu, l, T) / o for T in TS for l, o in zip(LAM, OBS[T])]
    s = exp(median(map(log, r)))
    d = [x / s - 1 for x in r]
    return 100 * median(map(abs, d)), 100 * min(d), 100 * max(d)


for name, m, lo, hi in (("LJ", 2.99, -8.3, 8.8), ("Thiesen", 3.72, -10.2, 13.8), ("Wien", 22.2, -29.6, 56.1), ("Rayleigh", 15.1, -41.3, 23.8)):
    got = med(*FAM[name])
    print(f"     {name}: median {got[0]:.3g}, deviation (formula over observed) {got[1]:+.1f} to {got[2]:+.1f} percent")
    show(f"{name} median", got[0], m, .1)
    show("  low end of range", got[1], lo, .1)
    show("  high end of range", got[2], hi, .1)


# the same with the factor from least squares on the intensities
def med_lsq(mu, nu):
    p = [(E(mu, nu, l, T), o) for T in TS for l, o in zip(LAM, OBS[T])]
    s = sum(a * o for a, o in p) / sum(a * a for a, _ in p)
    return 100 * median(abs(s * a / o - 1) for a, o in p)


show("Thiesen median, least squares", med_lsq(*FAM["Thiesen"]), 3.5, .05)
show("(4;1.3) median, least squares", med_lsq(*FAM["LJ"]), 4.2, .05)
# short waves: smallest local constant of (4;1.3) over all lambda T, against 13,510 at 1.21 mu (1899)
xmin = 1.2**(1 / 1.3) * LMT
show("LJ: smallest local constant", cloc(*FAM["LJ"], xmin), 14660, 5)
true("it is a minimum", all(cloc(*FAM["LJ"], xmin * f) > cloc(*FAM["LJ"], xmin) for f in (.1, .5, .99, 1.01, 2, 10)))
true("above 13510", cloc(*FAM["LJ"], xmin) > 13510)
# limited range: x = lambda T of all readings, with the reference at 85 degrees
true("lowest x above 1000", 1000 < 12.3 * 85)
show("highest x", 17.9 * 1772, 31700, 50)

# printed cell 700 K, 16.5 mu of the (4; 1,3) column
r = [log(TAB[i][1][j] / E(4, 1.3, l, T)) for i, T in enumerate(TS) for j, l in enumerate(LAM)]
show("(4;1.3) formula at 700, 16.5 on the column's own scale", exp(median(r)) * E(4, 1.3, 16.5, 700), .20, .005)
# exercise
show("exercise: Wien factor, c = 14455", exp(14455 / 12.3 * (1 / 1200 - 1 / 1650)), 1.306, .001)
show("exercise: observed factor", 1.96 / 1.29, 1.519, .001)
show("exercise: constant", secant(12.3, 1.29, 1.96, 1200, 1650), 22640, 3)
print("PASS" if ok else "FAIL")
