"""Numbers of section 32.4 (argon separated). Sources: Phil. Trans. A 186 (1895)."""
from math import sqrt, log, exp

bad = []
def near(got, want, tol, label):
    ok = abs(got - want) <= tol
    print("ok " if ok else "BAD", label, f"{got:.6g}", "vs", want)
    if not ok:
        bad.append(label)

# chemical and atmospheric nitrogen, globe weights (g), p. 221
WN, Wp = 2.2990, 2.3102
delta = Wp / WN - 1
near(delta, 0.0049, 5e-5, "delta")

# 1. pipes
MN, Mx = 28.01, 39.9
r = sqrt(Mx / MN); e = 1 / r - 1
near(r, 1.194, 5e-4, "r"); near(e, -0.162, 5e-4, "exponent")
D = 19.9 / 14.003
a0 = delta / (D - 1)
near(a0, 0.01156, 2e-5, "a0")
near(WN * (D - 1), 0.968, 5e-4, "WN(D-1)")

def pipe(f):
    R = f ** e
    q = a0 / (1 - a0) * R
    a = q / (1 + q)
    return R, a, (a - a0) * WN * (D - 1) * 1000
for f, R_, a_, mg_ in [(0.5, 1.119, 1.29, 1.3), (0.27, 1.237, 1.43, 2.6),
                       (0.1, 1.453, 1.67, 5.0), (0.019, 1.901, 2.18, 9.9)]:
    R, a, mg = pipe(f)
    near(R, R_, 6e-4, f"q/q0 f={f}"); near(100 * a, a_, 5e-3, f"a f={f}"); near(mg, mg_, 0.05, f"mg f={f}")

# fraction of nitrogen left when 2 per cent of the air is drawn off
lo, hi = 1e-6, 1.0
for _ in range(60):
    m = (lo + hi) / 2
    if 0.7909 * m + 0.2091 * m ** sqrt(28.01 / 31.999) > 0.02: hi = m
    else: lo = m
near(m, 0.019, 3e-4, "f at 2 per cent")

# pipe runs, pp. 207-208: weight of gas in the globe
runs12 = [2.31503, 2.31154, 2.31289, 2.31166]; runs8 = [2.31383, 2.31344]
ex = [(w - 2.31016) * 1000 for w in runs12 + runs8]
for got, want in zip(ex, [4.87, 1.38, 2.73, 1.50, 3.67, 3.28]): near(got, want, 1e-6, "excess mg")
near(sum(ex[:4]) / 4, 2.62, 5e-3, "mean 12"); near(sum(ex[1:4]) / 3, 1.87, 5e-3, "mean without first")
near(sum(ex[4:]) / 2, 3.475, 1e-3, "mean 8")
from statistics import mean, stdev
atm12 = [2.31035, 2.31026, 2.31024, 2.31012, 2.31027, 2.31017, 2.30986, 2.31010, 2.31001,
         2.31024, 2.31010, 2.31028]                     # ordinary air, section 32.2
near(1000 * stdev(atm12), 0.14, 5e-3, "SD of twelve fillings, mg")
near(1.38 / (1000 * stdev(atm12)), 10, 0.2, "smallest excess / SD")
near(stdev(ex), 1.3, 0.05, "SD of six excesses, mg")
near(4.87, 4.9, 0.05, "largest excess"); near(1.38, 1.4, 0.05, "smallest excess")
near(3.5 / pipe(0.019)[2], 0.35, 0.02, "about a third")

# 2. magnesium
near((19.086 - 0.154 * 14.014) / (1 - 0.154), 20.009, 1e-3, "correction 19.086")
near((100 - 4) * 285.15 / 293.15, 93.4, 0.05, "96 l at 20 deg, stated at 12 deg")
near(921 / 93400 * 100, 0.986, 5e-4, "yield"); near(1040 / 93400 * 100, 1.11, 5e-3, "yield with water")
n = 93.4 / (22.414 * 285.15 / 273.15) * (1 - a0)
near(n, 3.9, 0.05, "mol N2"); near(3 * n * 24.305, 288, 0.5, "g Mg")

# 3. sparks
near(500 / 30, 17, 0.5, "arc / battery")
near(30 * 12 / 30, 12, 1e-9, "N2 per hour"); near(1 / (12 * 0.01) , 8, 0.4, "hours per cc Ar")
near((9137 + 500) / 7925, 1.216, 5e-4, "ratio"); near(96 / 79, 1.215, 5e-4, "96/79")
near(9250 - 1942, 7308, 0, "N of Jan"); near(10820 + 1942, 12762, 0, "O of Jan")

# 4. density by difference
a_sep = 65 / (0.79 * 7925); a_jan = 75.0 / 7308
near(a_sep, 0.0104, 5e-5, "a Sep"); near(a_jan, 0.0103, 5e-5, "a Jan")
d = 2.2990 + (2.3102 - 2.2990) / a_sep
near(d, 3.378, 1e-3, "d globe"); near(14 * d / 2.2990, 20.6, 0.05, "20.6 Sep")
near(14 * (1 + delta / a_jan), 20.6, 0.05, "20.6 Jan")
near(delta / (19.9 / 14.003 - 1) * 100, 1.16, 5e-3, "a for 19.9")
near(14.003 * (1 + delta / 0.00986), 20.9, 0.05, "d at 0.986"); near(14.003 * (1 + delta / 0.0111), 20.1, 0.05, "d at 1.11")
# direct weighing of the mixture
Wx = 2.6270 + (2.7315 - 2.6270) / 0.1845
near(Wx, 3.193, 1e-3, "Wx"); near(16 * Wx / 2.6270, 19.45, 5e-3, "19.45")
for b, want in [(0.04, 19.68), (0.05, 19.74)]:
    near((19.449 - b * 14) / (1 - b), want, 5e-3, f"b={b}")

def dens(mass, p, t, V=0.162843):
    rho = mass / V * 760 / p * (1 + t / 273)
    return rho, 16 * rho / 1.42961
rg, dg = dens(0.26915, 750, 15.62)
near(rg, 1.7707, 5e-5, "rho g"); near(dg, 19.82, 5e-3, "d g")
near((19.90 + 19.82 + 19.82) / 3, 19.85, 5e-3, "mean e f g")
table = [(0.2773, 767.7, 15.00, 19.904), (0.2757, 769.0, 16.00, 19.823), (0.26915, 750.1, 15.62, 19.816),
         (0.2808, 771.1, 13.45, 19.959), (0.2789, 768.2, 14.47, 19.969), (0.2738, 764.4, 17.85, 19.932)]
for i, (mass, p, t, want) in enumerate(table, 1):
    near(dens(mass, p, t)[1], want, 2e-3, f"row {i}")  # row 4 uses 0.2808, the probable weight
r4, d4 = dens(0.2818, 771.1, 13.45)
near(r4, 1.7896, 5e-5, "row4 printed weight rho"); near(d4, 20.03, 5e-3, "row4 printed weight d")
vals = [row[3] for row in table]
near(sum(vals) / 6, 19.900, 1e-3, "mean six"); near((vals[0] + sum(vals[3:])) / 4, 19.941, 1e-3, "mean four")
near(min(vals[3:]), 19.93, 5e-3, "February lowest"); near(max(vals[3:]), 19.97, 5e-3, "February highest")
near(max(vals) - min(vals), 0.15, 5e-3, "span"); near(100 * (max(vals) - min(vals)) / 19.9, 0.8, 0.05, "span pc")
near(2 * 19.90, 39.8, 1e-6, "abstract 39.8"); near(2 * 19.941, 39.88, 5e-3, "39.9")

# share of air
D99 = 19.9 / 14.003
near(D99, 1.421, 5e-4, "D"); near(delta / (D99 - 1) * 0.7909 * 100, 0.91, 5e-3, "air share")

# 5. controls
near(0.0116 * 15000, 174, 1.0, "Ar in 15 l"); near(174 / 3.5, 50, 0.5, "one fiftieth")

# exercise
for x, fwant in [(0.0026, 0.27), (0.0035, 0.18)]:
    a = a0 + x / (WN * (D - 1))
    R = (a / (1 - a)) / (a0 / (1 - a0))
    near(exp(log(R) / e), fwant, 5e-3, f"exercise {x}")
    if x == 0.0026:
        near(a, 0.01425, 5e-6, "exercise a"); near(R, 1.236, 1e-3, "exercise q ratio"); near(log(R) / e, -1.30, 5e-3, "exercise ln f")

print("PASS" if not bad else f"FAIL {bad}")
