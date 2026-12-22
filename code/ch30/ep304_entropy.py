"""Section 30.4: every number of the text. Run: python -X utf8 ep304_entropy.py"""
import math

ok = []
def chk(name, value, expected, tol):
    good = abs(value - expected) <= tol
    ok.append(good)
    print(f"{'ok ' if good else 'BAD'} {name}: {value:.6g} (text {expected})")

# --- Planck's age in July 1887 (born 23 April 1858)
chk("age", 1887 - 1858, 29, 0)

# --- Second memoir: N2O4, eq. (30.187)-(30.188), x = 1/sqrt(1 + a b^(1/T) p / T)
LA, LB, P = 0.4210 - 9, 2869.0, 755.5
def x_of(T, p=P, la=LA, lb=LB):
    X = 10 ** (la + lb / T) * p / T
    return 1 / math.sqrt(1 + X)
ROWS = [(26.7, .1996, .1996), (35.4, .2711, .2565), (39.8, .3131, .2923),
        (49.6, .4187, .4004), (60.2, .5441, .5284), (70.0, .6575, .6557),
        (80.6, .7633, .7661), (90.0, .8361, .8483), (100.1, .8922, .8922),
        (111.3, .9331, .9267), (121.5, .9566, .9623), (135.0, .9751, .9869)]
worst = 0
for t, cal, obs in ROWS:
    v = x_of(273.4 + t)
    worst = max(worst, abs(v - cal))
    print(f"    t={t:6.1f} recomputed {v:.4f} printed {cal:.4f} obs {obs:.4f}")
chk("max |recomputed - printed| N2O4", worst, 0.0, 0.0003)
res = [obs - cal for _, cal, obs in ROWS]
chk("largest |obs-calc|", max(abs(r) for r in res), 0.0208, 1e-6)
rms = math.sqrt(sum(r * r for r in res) / len(res))
chk("rms printed differences", rms, 0.0115, 5e-5)
chk("rms of the ten rows not used for the constants",
    math.sqrt(sum(r * r for r in res) / 10), 0.0126, 5e-5)

# the constants follow from x = 0.8923 (p. 201), not from the 0.8922 of the table (p. 202)
def two_rows(x2):
    T1, T2 = 273.4 + 26.7, 273.4 + 100.1
    A, B = (math.log10((1 - x * x) / x ** 2 * T / P) for x, T in ((0.1996, T1), (x2, T2)))
    lb = (A - B) / (1 / T1 - 1 / T2)
    return A - lb / T1, lb
chk("log10 a from x = 0.8923", two_rows(0.8923)[0], LA, 5e-4)
chk("log10 b from x = 0.8923", two_rows(0.8923)[1], LB, 0.5)
chk("x = 0.8922 does not give log10 a", float(abs(two_rows(0.8922)[0] - LA) > 0.0015), 1, 0)

# this book's least-squares constants (nested golden-section search, unweighted in x)
def rms_of(la, lb):
    return math.sqrt(sum((obs - x_of(273.4 + t, la=la, lb=lb)) ** 2 for t, _, obs in ROWS) / len(ROWS))
def gold(f, lo, hi):
    g = (math.sqrt(5) - 1) / 2
    for _ in range(80):
        c, d = hi - g * (hi - lo), lo + g * (hi - lo)
        if f(c) < f(d):
            hi = d
        else:
            lo = c
    return (lo + hi) / 2
best_la = lambda lb: gold(lambda la: rms_of(la, lb), -12, -6)
lb = gold(lambda b: rms_of(best_la(b), b), 2500, 3500)
la = best_la(lb)
print(f"    fitted log a = {la:.4f}, log b = {lb:.1f}, rms = {rms_of(la, lb):.5f}")
chk("fitted log10 a", la, -8.945, 5e-4)
chk("rms with the constants of the text", rms_of(-8.945, 2998), 0.0071, 5e-5)
chk("rms with fitted constants", rms_of(la, lb), 0.0071, 5e-5)
chk("fitted log10 b", lb, 2998, 0.5)
chk("x at 101 mm, 22.5 C", x_of(273.4 + 22.5, p=101), 0.428, 0.001)
chk("observed - that value", 0.390 - x_of(273.4 + 22.5, p=101), -0.038, 0.001)

# iodine vapor
def x_i(t, la=0.6306 - 4, lb=6380.0, p=727.7):
    T = 273 + t
    return 1 / math.sqrt(1 + 10 ** (la + lb / T) * p / T)
for t, cal in [(855, .089), (940, .145), (1043, .238), (1275, .523), (1390, .662), (1468, .740)]:
    chk(f"I2 {t}", x_i(t), cal, 0.0007)

# constant-volume form: x = 2/(1+sqrt(1+4K)) solves (1-x)/x^2 = K; printed p.201 has an extra 1/T
K = 0.7
x = 2 / (1 + math.sqrt(1 + 4 * K))
chk("constant volume root", (1 - x) / x ** 2, K, 1e-12)

# --- eq. (30.194): d Phi / d n_i = phi_i - ln C_i
phi = [2.0, -1.0, 0.5]
def Phi(n):
    N = sum(n)
    return sum(ni * (f - math.log(ni / N)) for ni, f in zip(n, phi))
n0 = [55.0, 0.3, 0.7]
for i in range(3):
    h = 1e-5
    up = n0[:]; dn = n0[:]; up[i] += h; dn[i] -= h
    d = (Phi(up) - Phi(dn)) / (2 * h)
    chk(f"dPhi/dn{i}", d - (phi[i] - math.log(n0[i] / sum(n0))), 0.0, 1e-6)

# --- Planck's units and water (pp. 479, 499)
R_P = 828e5
chk("H2 molecular weight in his unit, 1e-10", 2 / R_P * 1e10, 242, 0.5)
Q0 = 80 * 42800 * 981 * 18 / R_P
chk("Q0 water", Q0, 730.2, 0.05)
chk("theta0^2/Q0", 273 ** 2 / Q0, 102.1, 0.05)
chk("102/5.6", 102 / 5.6, 18.2, 0.05)
chk("102/(100/18)", 102 / (100 / 18), 18.4, 0.05)
chk("R in cal from his numbers", R_P / (42800 * 981), 1.972, 0.0005)
R = 8.314462618
chk("modern R in cal", R / 4.184, 1.987, 0.0005)
chk("R_P/R - 1 percent", (R_P / (R * 1e7) - 1) * 100, -0.41, 0.005)

# modern freezing constant and Planck's
T0, Mw, L = 273.15, 0.018015, 6010.0
Kf = R * T0 ** 2 * Mw / L
chk("Kf modern", Kf, 1.860, 0.001)
Kf_P = (273 ** 2 / Q0) * 0.018
chk("Kf from Planck's numbers", Kf_P, 1.837, 0.001)
chk("Planck Kf below modern, percent", (1 - Kf_P / Kf) * 100, 1.2, 0.1)

# --- ZPC table p. 581: T norm = 0.0197 theta^2/q
TAB = [("acetic", 290.2, 44.34, 37.5), ("formic", 281.9, 58.44, 26.8),
       ("benzene", 278.4, 29.09, 52.5), ("nitrobenzene", 278.7, 22.30, 68.7),
       ("water", 273.4, 79.58, 18.5)]
rec = [37.42, 26.79, 52.49, 68.62, 18.50]
for (nm, th, q, pr), r in zip(TAB, rec):
    v = 0.0197 * th ** 2 / q
    chk("Tnorm " + nm, v, r, 0.005)
    print(f"    printed {pr}, difference {pr - v:.3f}")
chk("largest difference printed-recomputed", max(abs(pr - 0.0197 * th ** 2 / q) for _, th, q, pr in TAB), 0.08, 0.005)
chk("BaCl2 i = 50/18.5", 50 / 18.5, 2.70, 0.005)
chk("alpha for g=3", (50 / 18.5 - 1) / 2, 0.85, 0.005)
chk("i low water 33/18.5", 33 / 18.5, 1.78, 0.005)
chk("i high water 43/18.5", 43 / 18.5, 2.32, 0.005)
chk("i usual 37/18.5", 37 / 18.5, 2.0, 1e-9)

# --- modern proof: first order against the ideal-solution form
def lowering_first(ms):     # ms = mol of particles per kg water
    return (R * T0 ** 2 / L) * ms * Mw
def lowering_ideal(ms):
    xw = (1 / Mw) / (1 / Mw + ms)
    return T0 - 1 / (1 / T0 - R * math.log(xw) / L)
chk("first order, 0.2 mol/kg particles", lowering_first(0.2), 0.372, 0.0005)
chk("ideal form, 0.2", lowering_ideal(0.2), 0.371, 0.0005)
chk("first order, 1 mol/kg", lowering_first(1.0), 1.860, 0.001)
chk("ideal form, 1", lowering_ideal(1.0), 1.831, 0.001)

# --- exercise: 0.100 mol/kg BaCl2, i = 2.70; theta0-theta from phi'-phi
m, i = 0.100, 2.70
ratio = i * m * Mw
chk("exercise ns/nw", ratio, 0.004864, 5e-7)
dT = ratio * T0 ** 2 / (L / R)
chk("exercise lowering", dT, 0.502, 0.0005)
chk("exercise lowering unsplit", dT / i, 0.186, 0.0005)
chk("exercise full split g=3", dT / i * 3, 0.558, 0.0005)
chk("exercise L/R", L / R, 722.8, 0.05)
chk("phi'-phi per kelvin", L / R / T0 ** 2, 0.009688, 5e-7)

print("PASS" if all(ok) else "FAIL")
