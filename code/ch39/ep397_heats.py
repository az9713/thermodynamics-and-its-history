"""Section 39.7: every computed number. Writes no file. Last line PASS."""
from itertools import permutations, product
from math import comb, exp, expm1, log, log1p, pi, sin, sqrt

R = 5.955 / 3          # cal/deg, the value behind Nernst's tables
h, k = 6.55e-27, 1.346e-16


def g(x):
    return 0.0 if x > 300 else x * x * exp(x) / expm1(x) ** 2


def one(theta, T):
    return 3 * R * g(theta / T)


def two(t1, t2, T):
    return 1.5 * R * (g(t1 / T) + g(t2 / T))


def salt(T):            # average of the two-term formula over the two optical values
    return (two(232.4, 116.2, T) + two(203.2, 101.6, T)) / 2


# part 1: copper, single term, theta = 240 (p. 260)
cu = {T: one(240, T) for T in (88, 33.4, 22.5, 23.5)}
print("copper:", [round(v, 4) for v in cu.values()])
assert round(cu[88], 2) == 3.32 and round(cu[33.4], 3) == 0.233
assert round(cu[22.5], 4) == 0.0158 and round(cu[23.5], 4) == 0.0228
assert round(0.538 / cu[33.4], 1) == 2.3

# part 1: silver, two terms, theta = 221, A = 2.5e-5 (p. 265): T, Cv, Cp calc, Cp measured
ag = [(35.0, 1.59, 1.59, 1.58), (39.1, 1.92, 1.92, 1.90), (42.9, 2.22, 2.22, 2.26),
      (45.5, 2.43, 2.44, 2.47), (51.4, 2.81, 2.82, 2.81), (53.8, 2.97, 2.98, 2.90),
      (77.0, 4.07, 4.11, 4.07), (100, 4.72, 4.77, 4.86), (200, 5.60, 5.77, 5.78),
      (273, 5.77, 6.02, 6.00), (331, 5.82, 6.12, 6.01), (535, 5.90, 6.45, 6.46),
      (589, 5.92, 6.57, 6.64)]
dv = max(abs(two(221, 110.5, T) - cv) for T, cv, _, _ in ag)
dp = max(abs(two(221, 110.5, T) + cm * cm * T * 2.5e-5 - cp) for T, _, cp, cm in ag)
dm = max(abs(cp - cm) for _, _, cp, cm in ag)
print("silver: max Cv diff %.5f, max Cp diff %.5f, max calc-measured %.2f" % (dv, dp, dm))
assert round(dv, 5) == 0.01516 and round(dp, 5) == 0.01703 and round(dm, 2) == 0.11

# part 1: potassium chloride, theta = 232.4 and 203.2, each with its half (p. 266)
kcl = [(22.8, .61, .58), (26.9, .70, .76), (30.1, 1.23, .98), (33.7, 1.53, 1.25),
       (39.0, 1.98, 1.83), (48.3, 2.66, 2.85), (52.8, 2.96, 2.80), (57.6, 3.25, 3.06),
       (63.2, 3.57, 3.36), (70, 3.85, 3.79), (76.6, 4.10, 4.11), (86.0, 4.40, 4.36)]
off = [(T, round(salt(T), 2), cv) for T, cv, _ in kcl
       if abs(salt(T) - cv) > 0.03]
print("kcl rows off:", off)
assert off == [(26.9, 0.95, 0.70)]
print("kcl 30.1, 33.7 minus measured:", [round(salt(T) - m, 2) for T, _, m in kcl[2:4]])

# part 2: melting formula, m, Ts, V, nu from melting (printed), nu from heats (printed)
melt = {"Al": (27.1, 930, 10.0, 7.6, 8.3), "Cu": (63.6, 1357, 7.1, 6.8, 6.6),
        "Zn": (65.4, 692, 9.2, 4.4, 4.8), "Ag": (107.9, 1234, 10.3, 4.4, 4.5),
        "Pb": (206.9, 600, 18.3, 1.8, 1.9), "I": (127, 386, 25.7, 1.7, 2.0),
        "NaCl": (29.2, 1083, 13.5, 7.2, 5.9), "KCl": (37.2, 1051, 18.9, 5.6, 4.5),
        "diamond": (12.0, 3600, 3.4, 32.5, 40)}


def root(el, m=None):
    mm, Ts, V = melt[el][:3]
    return sqrt(Ts / ((m or mm) * V ** (2 / 3)))


for el, row in melt.items():
    nu = 2.8 * root(el)
    print("melting %-7s %.2f (printed %.1f)" % (el, nu, row[3]))
    assert abs(nu - row[3]) < 0.1 or el == "diamond"
assert round(2.8 * root("diamond"), 1) == 32.3
assert round(2.8 * root("Al", 23.1), 1) == 8.2
ein = {"Pb": 1.4, "Ag": 3.3, "Zn": 3.3, "Cu": 5.1, "Al": 5.8, "I": 1.4}   # p. 415
for el, v in ein.items():
    print("p415 %-3s %.2f (printed %.1f)" % (el, 2.12 * root(el), v))
assert all(abs(2.12 * root(e) - v) < 0.06 for e, v in ein.items() if e != "I")
assert round(2.12 * root("I"), 2) == 1.25
assert round(2.8 / 2.12, 2) == 1.32
for single, el in ((4.93, "Cu"), (3.3, "Ag"), (1.44, "Pb")):     # p. 415 over p. 283
    assert 0.72 < single / melt[el][4] < 0.77


def solve(f, lo, hi):
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo


ratios = []
for y in (0.25, 0.5, 0.75):                       # C/3R
    x1 = solve(lambda x: g(x) - y, 1e-3, 40)
    x2 = solve(lambda x: (g(x) + g(x / 2)) / 2 - y, 1e-3, 80)
    ratios.append(x2 / x1)
print("theta(two)/theta(one) at C/3R = .25 .5 .75:", [round(r, 2) for r in ratios])
assert [round(r, 2) for r in ratios] == [1.5, 1.38, 1.31]

# part 3: dV/dT = (nu'/nu) Cp from the theorem, checked by quadrature
nu0, kap, T = 240.0, 0.01, 60.0


def S(p, n=4000):
    th = nu0 * (1 + kap * p)
    return sum(3 * R * g(th / t) / t * (T / n) for t in (T * (i + .5) / n for i in range(n)))


lhs = -(S(1e-3) - S(-1e-3)) / 2e-3
assert abs(lhs - kap * 3 * R * g(nu0 / T)) < 1e-5

# part 5: two neighbouring atoms: matrix [[a+b,-b],[-b,a+b]] has eigenvalues a, a+2b
a, b = 3.0, 1.0
for v, lam in (((1, 1), a), ((1, -1), a + 2 * b)):
    assert ((a + b) * v[0] - b * v[1], -b * v[0] + (a + b) * v[1]) == (lam * v[0], lam * v[1])

# part 6: cube symmetry leaves a quadratic form proportional to the unit form
M = [[2, .3, -.7], [.3, 5, 1.1], [-.7, 1.1, -1]]
avg = [[0.0] * 3 for _ in range(3)]
for p in permutations(range(3)):
    for s in product((1, -1), repeat=3):
        for i in range(3):
            for j in range(3):
                avg[i][j] += s[i] * s[j] * M[p[i]][p[j]] / 48
for i in range(3):
    for j in range(3):
        assert abs(avg[i][j] - (2 if i == j else 0)) < 1e-12

# part 6: three degrees of freedom with weight E^2 (p. 293) and with the count of triples
for x in (0.001, 0.1, 0.5, 0.9, 0.99):
    N = 6000
    m = sum(n ** 3 * x ** n for n in range(N)) / sum(n * n * x ** n for n in range(N))
    assert abs(m / ((1 + 4 * x + x * x) / (1 - x * x)) - 1) < 1e-9
    assert abs(m - 3 * x / (1 - x)) > 0.49
    w = [(n + 1) * (n + 2) / 2 * x ** n for n in range(N)]
    assert abs(sum(n * v for n, v in enumerate(w)) / sum(w) / (3 * x / (1 - x)) - 1) < 1e-9

# part 7: heat T*dS against the thermal energy, theta = 240 K, T = 10 K
x = 24.0
U = 3 * R * 240 / expm1(x)
q = R * log(2) * 10
print("U-U0 = %.2e cal, T dS = %.1f cal, ratio %.2e" % (U, q, q / U))
assert 2.4e8 < q / U < 2.7e8
for x in (10.0, 24.0, 60.0):                      # one frequency, S(0)=0: ratio -> 1
    TS = 3 * R * (240 / x) * (x / expm1(x) - log1p(-exp(-x)))
    r = TS / (3 * R * 240 / expm1(x))
    assert abs(r - 1 - 1 / x) < 0.01 / x + exp(-x)

# part 8: resistance formula, the reading that rises with T
W = [sqrt(T * 60 / expm1(60 / T)) for T in (3, 4.25, 20, 273)]
assert W == sorted(W)

# part 9: fluctuations
n, nu, T = 1.0, 5e12, 100.0
N = 8.315e7 / k
x = h * nu / (k * T)
E = 3 * n * N * h * nu / expm1(x)
C = 3 * n * N * k * g(x)
assert abs(k * C * T * T / E ** 2 / (h * nu / E + 1 / (3 * N * n)) - 1) < 1e-12
c, f, t, dnu = 3e10, 1e-4, 1e-9, 1e10
u = 8 * pi * h * nu ** 3 / c ** 3 / expm1(x) * dnu
S1 = c / 4 * u * f * t
gm = 2 * pi * nu ** 2 * f * t * dnu / c ** 2
assert abs(S1 / (gm * h * nu / expm1(x)) - 1) < 1e-12
assert abs(gm / (8 * pi * nu ** 2 * dnu / c ** 3 * c * f * t / 4) - 1) < 1e-12
for r in (0.1, 0.5, 0.9):
    assert r * r + (1 - r) ** 2 < 1

# part 10: fingers slide down the thread, x'' = -(g / l(t)) x, keeps E/nu (p. 450)
def energy_ratio(total):                        # l from 1 m to 0.5 m in `total` s
    gr, dt, x, v, t = 9.81, 0.002, 0.01, 0.0, 0.0
    ln = lambda t: 1 - 0.5 * t / total
    for _ in range(int(total / dt)):
        v -= 0.5 * dt * gr / ln(t) * x
        x += dt * v
        t += dt
        v -= 0.5 * dt * gr / ln(t) * x
    l = ln(t)
    E = v * v / 2 + gr * x * x / (2 * l)
    return E * sqrt(l) / (gr * 1e-4 / 2)


r = energy_ratio(600.0)
print("E/nu at end over E/nu at start: %.4f" % r)
assert abs(r - 1) < 0.003
# at finite speed: the change of E/nu stays below the relative change of l in one swing
for total in (20.0, 40.0, 80.0, 160.0, 600.0):
    swing = 2 * pi * sqrt(0.5 / 9.81)                       # period at the end, l = 0.5 m
    assert abs(energy_ratio(total) - 1) < 0.5 / total * swing / 0.5

# part 9: crossing energy S = Z h nu/(e^x - 1) with kT^2 dS/dT gives h nu/S + 1/Z
T, Z = 300.0, 7.0


def crossing(t):
    return Z * h * nu / expm1(h * nu / (k * t))


var = k * T * T * (crossing(T + 1e-3) - crossing(T - 1e-3)) / 2e-3
assert abs(var / crossing(T) ** 2 / (h * nu / crossing(T) + 1 / Z) - 1) < 1e-6


# part 9: whole quanta, Poisson in both beams, reflected from one and transmitted from the other
def poisson(mean, K=60):
    p = [exp(-mean)]
    for i in range(1, K):
        p.append(p[-1] * mean / i)
    return p


lam, refl = 4.0, 0.3
pa, pb = poisson(refl * lam), poisson((1 - refl) * lam)
thin = [sum(poisson(lam)[n] * comb(n, m) * refl ** m * (1 - refl) ** (n - m)
            for n in range(m, 60)) for m in range(20)]
assert all(abs(thin[m] - pa[m]) < 1e-12 for m in range(20))      # thinning keeps Poisson
out = [sum(pa[i] * pb[n - i] for i in range(n + 1)) for n in range(20)]
assert all(abs(out[n] - poisson(lam)[n]) < 1e-12 for n in range(20))

# part 10: Hasenohrl's footnote (p. 448): phase volume 4 pi^2 E/C, then a sum over domains h
C, E_, K = 2.5, 3.0, 4000
vol = 2 * pi * sum(pi * E_ * sin((i + 0.5) * pi / K) / C * pi / K for i in range(K))
assert abs(vol / (4 * pi * pi * E_ / C) - 1) < 1e-6
step, Th = 0.8, 1.7                              # step = C h / (4 pi^2)
w = [exp(-n * step / Th) for n in range(400)]
mean = sum(n * step * v for n, v in enumerate(w)) / sum(w)
assert abs(mean / (step / expm1(step / Th)) - 1) < 1e-12        # the form c/(e^(c'/T) - 1)

print("PASS")
