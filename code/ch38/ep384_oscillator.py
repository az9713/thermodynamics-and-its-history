"""Numbers and identities of section 38.4. Writes no file. Last line: PASS."""
from math import exp, isclose, pi, sqrt
import sympy as sp

BETA, C_UM = 4.86e-11, 3e14          # Einstein 1907: h/k in s K; speed of light in um per s
A = 5.94                              # Einstein's 3R in cal per degree and gram-atom


def near(name, value, target, rel=0.01):
    print(f"{name}: {value:.5g} (text {target})")
    assert isclose(value, target, rel_tol=rel), name


def solve(f, lo, hi):
    assert f(lo) * f(hi) < 0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    return lo


def g(u):
    return 1.0 if u < 1e-6 else u * u * exp(-u) / (1 - exp(-u)) ** 2


def one(th, T, top=A):
    return top * g(th / T)


def best(f, lo, hi):                  # golden section minimum
    r = (sqrt(5) - 1) / 2
    for _ in range(100):
        a, b = hi - r * (hi - lo), lo + r * (hi - lo)
        lo, hi = (lo, b) if f(a) < f(b) else (a, hi)
    return (lo + hi) / 2


# identities: derivative, sinh form, expansions, monotone fall
T, th, u, s, eps = sp.symbols("T theta u s epsilon", positive=True)
gs = u**2 * sp.exp(u) / (sp.exp(u) - 1) ** 2
d = sp.diff(th / (sp.exp(th / T) - 1), T) - gs.subs(u, th / T)
assert abs(d.subs({T: sp.Rational(73, 10), th: sp.Rational(311, 10)}).evalf(40)) < 1e-30
assert abs((gs - ((u / 2) / sp.sinh(u / 2)) ** 2).subs(u, sp.Rational(17, 7)).evalf(40)) < 1e-30
assert sp.series(gs, u, 0, 6).removeO() == 1 - u**2 / 12 + u**4 / 240
assert sp.limit(gs * sp.exp(u) / u**2, u, sp.oo) == 1
assert all(g(k / 10) > g((k + 1) / 10) for k in range(1, 400))
# faster than every power: g(theta/T)/T^20 falls toward zero as T/theta falls
v = [g(1 / x) / x**20 for x in (0.01, 0.005, 0.002)]
assert v[0] > v[1] > v[2] and v[2] < 1e-100

# the band of width alpha on each value: Z, mean energy, heat
alpha = sp.symbols("alpha", positive=True)
Z = (1 - sp.exp(-s * alpha)) / (s * alpha) / (1 - sp.exp(-s * eps))
U = eps / (sp.exp(s * eps) - 1) + 1 / s - alpha / (sp.exp(s * alpha) - 1)
assert abs((-sp.diff(sp.log(Z), s) - U).subs({s: sp.Rational(3, 2), eps: 5, alpha: sp.Rational(1, 3)}).evalf(40)) < 1e-30

# two counts: classical homogeneous energy, U = (3/2 + 3/m) R T, constant heat
x, m, k = sp.symbols("x m k", positive=True)
Zx = sp.integrate(sp.exp(-x**4 / (k * T)), (x, 0, sp.oo))
assert sp.simplify(k * T**2 * sp.diff(sp.log(Zx), T) - k * T / 4) == 0

# h/k and the frequency of diamond
near("h/k from the book's constants", 6.55e-27 / 1.346e-16, 4.866e-11)
th11 = BETA * C_UM / 11.0
near("theta at 11.0 um", th11, 1325.5, 1e-4)
thP = 331.3 / 0.2500
near("theta from the printed x at 331.3 K", thP, 1325.2, 1e-4)
thE = solve(lambda t: one(t, 331.3) - 1.838, 800, 2000)
near("theta from 1.838", thE, 1314, 0.001)
near("its wavelength", BETA * C_UM / thE, 11.09, 0.001)
near("formula at x = 0.25", A * g(4), 1.806, 0.001)

# the rule of p. 187
near("g at x = 0.9", g(1 / 0.9), 0.903, 0.002)
near("g at x = 0.1", g(10), 0.0045, 0.01)
near("wavelength at x = 0.1, 300 K", BETA * C_UM * 0.1 / 300, 4.86, 0.001)
near("wavelength at x = 1, 300 K", BETA * C_UM / 300, 48.6, 0.001)
near("wavelength at x = 0.9, 300 K", 0.9 * BETA * C_UM / 300, 43.7, 0.002)
near("x = 1 gives g", g(1), 0.921, 0.002)

# the table of p. 188
for c, printed, mine in [(5.4, 42, 45.2), (5.0, 33, 33.5), (4.0, 21, 21.9), (3.8, 20, 20.5),
                         (2.7, 15, 15.2), (2.3, 13, 13.8), (1.8, 12, 12.1)]:
    uu = solve(lambda w: A * g(w) - c, 1e-3, 40)
    near(f"table {c} (print {printed})", BETA * C_UM / (uu * 300), mine, 0.003)

# the twelve points
D = [(222.4, .762, .1679), (262.4, 1.146, .1980), (283.7, 1.354, .2141), (306.4, 1.582, .2312),
     (331.3, 1.838, .2500), (358.5, 2.118, .2705), (413.0, 2.661, .3117), (479.2, 3.280, .3615),
     (520.0, 3.631, .3924), (879.7, 5.290, .6638), (1079.7, 5.387, .8147), (1258.0, 5.507, .9493)]
rms = lambda f: sqrt(sum((c - f(t)) ** 2 for t, c, _ in D) / len(D))
res = [c - one(thP, t) for t, c, _ in D]
for (t, c, xp), r in zip(D, res):
    print(f"  {t:7.1f}  data {c:.3f}  formula {one(thP, t):.3f}  diff {r:+.3f}  x {t / thP:.4f} print {xp}"
          f"  theta of point {solve(lambda q: one(q, t) - c, 300, 3000):.0f}")
    assert abs(t / thP - xp) < 2e-4
near("rms", rms(lambda t: one(thP, t)), 0.145)
near("low point", one(thP, 222.4), 0.548, 0.001)
near("low point short by", 1 - one(thP, 222.4) / 0.762, 0.28, 0.01)
thb = best(lambda q: rms(lambda t: one(q, t)), 900, 1800)
near("best single theta", thb, 1293, 0.002)
near("its rms", rms(lambda t: one(thb, t)), 0.123)
near("its difference at 222.4", .762 - one(thb, 222.4), 0.158, 0.01)

# the label 247 (257) and the sum 46.57 (46.54)
near("printed quotient", 12 * (61.70 - 46.57) / 50, 3.631, 0.001)
near("repaired quotient", 12 * (61.70 - 46.54) / 50, 3.638, 0.001)
near("residual at 520 as printed", 3.631 - one(thP, 520), 0.0805, 0.01)
near("residual, label only", 3.631 - one(thP, 530), 0.0147, 0.01)
near("residual, label and sum", 3.638 - one(thP, 530), 0.0217, 0.01)

# scatter of the coldest value, from 2.4 % and 1.3 % spread of repeated runs
dc = 12 * sqrt((0.024 * 5.736) ** 2 + (0.013 * 2.024) ** 2) / 58.5
near("scatter of the coldest value", dc, 0.029, 0.03)
# midpoint reading for the coldest interval, computed with the formula
n = 2000
lo, hi = 193.3, 251.8
mean = sum(one(thP, lo + (i + .5) * (hi - lo) / n) for i in range(n)) / n
mid = one(thP, (lo + hi) / 2)
near("interval mean minus midpoint value", mean - mid, 0.0096, 0.02)


# bands of width a on each value
def band(q, a, t):
    return A * (g(q / t) + 1 - g(a / t))


near("added heat at 222.4 K, a = 100 K", A * (1 - g(100 / 222.4)), 0.100, 0.01)
fit = lambda a: best(lambda q: rms(lambda t: band(q, a, t)), 900, 2000)
ab = best(lambda a: rms(lambda t: band(fit(a), a, t)), 1, 300)
qb = fit(ab)
near("best width a", ab, 124.3, 0.01)
near("best theta with width", qb, 1317, 0.002)
near("rms with width", rms(lambda t: band(qb, ab, t)), 0.115, 0.01)
near("width over step", ab / qb, 0.094, 0.01)
near("its value at 222.4", band(qb, ab, 222.4), 0.713, 0.01)
near("its value at 1 K", band(qb, ab, 1.0), A, 0.001)
print("ladder at 23 K:", one(thP, 23.0))
near("band model at 23 K", band(qb, ab, 23.0), 5.15, 0.01)
near("diamond at 100 K", one(thP, 100), 0.0018, 0.03)
near("exercise g", 1.146 / A, 0.1929, 0.001)
near("exercise u", solve(lambda w: A * g(w) - 1.146, 1, 20), 4.798, 0.001)
near("exercise g at 4.7", g(4.7), 0.2046, 0.001)
near("exercise g at 4.8", g(4.8), 0.1928, 0.001)
near("exercise theta", 4.798 * 262.4, 1259, 0.001)
# After review: rigid pairs, and the temperatures of the table of twelve points
near("rigid pairs: 5 coordinates and 5 momenta per 2 atoms, heat in R", (10 / 2) / 2, 2.5, 1e-9)
near("as a share of 6N", (10 / 2) / 6, 5 / 6, 1e-9)
MID = [-50.5, -10.6, 10.7, 33.4, 58.3, 85.5, 140.0, 206.1, 247.0, 606.7, 806.7, 985.0]
off = [round(t - (m + 273), 1) for (t, _, _), m in zip(D, MID)]
print("table T minus midpoint+273:", off)
assert [(D[i][0], abs(o)) for i, o in enumerate(off) if o] == [(222.4, 0.1), (479.2, 0.1)]

print("PASS")
