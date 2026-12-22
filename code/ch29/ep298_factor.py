"""Chapter 29.8: the factor i, the weighted equilibrium law, its seven comparisons. PASS."""
from datetime import date
from math import log, isclose


def near(a, b, tol):
    assert abs(a - b) <= tol, (a, b)


# dates
assert (date(1887, 12, 27) - date(1887, 10, 21)).days == 67

# Stockholm pp. 25-26: m, delta, i by vapour (printed), i by freezing
salts = [("NaCl", 58.5, 0.00604, 1.98, 1.89), ("KCl", 74.5, 0.0045, 1.88, 1.82),
         ("NH4Cl", 53.5, 0.00565, 1.70, 1.88), ("KI", 166, 0.00225, 2.09, 1.90),
         ("NaNO3", 85, 0.0038, 1.81, 1.82), ("K2SO4", 174, 0.00201, 1.97, 2.11),
         ("ZnSO4", 161.5, 0.00125, 1.12, 0.98), ("CuSO4", 159.5, 0.00114, 1.02, 0.98)]
ratios = []
recomputed = [1.98, 1.88, 1.69, 2.09, 1.81, 1.96, 1.13, 1.02]  # printed constant 5.6
for (name, m, d, vap, frz), mine_table in zip(salts, recomputed):
    mine = 5.6 * m * d
    print(f"{name:6s} printed {vap} recomputed {mine:.2f} freezing {frz}")
    assert round(mine, 2) == mine_table, (name, mine)
    ratios.append(max(vap, frz) / min(vap, frz))
near(max(ratios), 1.12 / 0.98, 1e-12)
# the other eleven of the nineteen rows, pp. 25-26: (vapour, freezing)
rest = [(2.07, 1.9), (1.22, 1.11), (0.87, 0.95), (1.59, 1.66), (1.63, 1.73), (1.54, 1.6), (2.01, 2.19),
        (2.05, 2.02), (1.65, 1.78), (1.88, 1.91), (2.33, 2.1)]
assert len(rest) + len(salts) == 19
assert max(max(p) / min(p) for p in rest) < 1.12 / 0.98
assert round(100 * (2.73 / 2.11 - 1)) == 29
near(100 * (max(ratios) - 1), 14, 0.5)
near(100 * (1 - 1.6 / 1.89), 15.3, 0.1)  # below freezing value

# coefficients of cases 1, 2, 5, 3, 6, 7
near(2.26 / 2.11, 1.071, 5e-4)
near(2.18 / 1.91, 1.141, 5e-4)
comp = {"Ca": (1 / 2.56, 0.37866), "Ba": (1 / 2.66, 0.38045), "Mg": (1 / 2.64, 0.37),
        "CuNH4": (0.98 / 2, 0.438), "Hg": (2 * 2.06 / (3 * 0.98), 1.58)}
pct = {k: 100 * (c / f - 1) for k, (c, f) in comp.items()}
for k in comp:
    print(k, round(comp[k][0], 3), comp[k][1], f"{pct[k]:+.1f} %")
assert [round(pct[k]) for k in comp] == [3, -1, 2, 12, -11]
# memoir p. 26: isotonic values of malic and tartaric acid are quotients by 1.88, not by 2
assert [round(x / 1.88, 2) for x in (1.98, 2.02)] == [1.05, 1.07]
assert [round(x / 2, 2) for x in (1.98, 2.02)] == [0.99, 1.01]
assert [round(x / 1.82, 2) for x in (1.91, 1.94, 1.88, 1.82)] == [1.05, 1.07, 1.03, 1.0]
assert [round(x / 1.91, 2) for x in (1.91, 3.88, 2.06, 3.64)] == [1.0, 2.03, 1.08, 1.91]
assert max(1.94 / 1.82, 2.06 / 1.91, abs(3.88 / 1.91 - 2) / 2 + 1, abs(3.64 / 1.91 - 2) / 2 + 1) < 1.09

# case 1, Stockholm p. 30: Q, Q1, x, printed quotient without and with the factor
runs = [(3.5, 0, .719, 3.87, 4.16), (2.5, 0, .5, 4, 4.2), (2, 0, .395, 4.07, 4.2), (1, 0, .176, 4.68, 4.62),
        (2, .25, .2, 4, 4.17), (2.5, .25, .3, 4, 4.23), (3, .25, .408, 3.94, 4.21),
        (3.8, .25, .593, 3.8, 4.13), (2, .5, 0, 4, 4.2)]
for k, col in ((1, 3), (1.07, 4)):
    v = [(r[0] - r[2]) ** k / (r[1] + r[2]) for r in runs]
    for value, r in zip(v, runs):
        near(value, r[col], 0.0101)
    rest = [value for value, r in zip(v, runs) if r[0] != 1]
    spread = (round(max(v) / min(v), 2), round(max(rest) / min(rest), 2))
    print("BaCO3", k, spread)
    assert spread == ((1.23, 1.07) if k == 1 else (1.12, 1.02))

# case 4: zinc sulphide, hydrochloric acid; every i = 1 gives x/(1-x) = const
xs = [0.0411, 0.038, 0.0345, 0.0317]
r = round(3.96 / 3.57, 2)
w = [x * 2 ** (j * (r - 1)) / (1 - x) ** r for j, x in enumerate(xs)]
u = [x / (1 - x) for x in xs]
assert [round(v, 4) for v in w] == [0.0431, 0.0428, 0.0418, 0.0413]
assert [round(v, 4) for v in u] == [0.0429, 0.0395, 0.0357, 0.0327]
assert round(100 * (max(w) / min(w) - 1)) == 4 and round(100 * (max(u) / min(u) - 1)) == 31

# case 4: sulphuric acid; 1 acid gives 2 bodies, every i = 1 gives x/sqrt((1-x)V) = const
V, xs = [2, 4, 8, 16], [0.0238, 0.0237, 0.0240, 0.0241]
r = round(2.06 / 2.02, 2)
w = [x * v ** (r - 1) / (1 - x) ** r for v, x in zip(V, xs)]
u = [x / ((1 - x) * v) ** 0.5 for v, x in zip(V, xs)]
print("H2SO4", [f"{a:.5f}" for a in u], [f"{a:.4f}" for a in w], max(u) / min(u), max(w) / min(w))
assert [round(a, 4) for a in w] == [0.0247, 0.0250, 0.0256, 0.0261]
assert [round(u[0], 4), round(u[1], 4), round(u[2], 5), round(u[3], 4)] == [0.0170, 0.0120, 0.00859, 0.0061]
assert round(max(u) / min(u), 1) == 2.8 and round(100 * (max(w) / min(w) - 1)) == 6
assert max(xs) / min(xs) < 1.02

# every i = 1 against the found coefficients (cases 2, 2, 5, 6, 7)
assert [round(1 / f, 1) for f in (0.37866, 0.38045, 0.37, 0.438)] == [2.6, 2.6, 2.7, 2.3]
assert round((2 / 3) / 1.58, 2) == 0.42

# cycle with variable i: equilibria defined by sum nu int V dPi = 0, V = 1/c (per mole)
def i_of(c, a, b):
    return a + b * c


def bracket(c, a, b):  # i + int i dln c for i = a + b c
    return i_of(c, a, b) + a * log(c) + b * c


def integral(cA, cB, a, b, n=20000):  # int dPi/c with Pi = i c (RT = 1), midpoint
    tot = 0.0
    for s in range(n):
        lo, hi = cA + (cB - cA) * s / n, cA + (cB - cA) * (s + 1) / n
        tot += (hi * i_of(hi, a, b) - lo * i_of(lo, a, b)) / ((lo + hi) / 2)
    return tot


for a, b in [(2.0, 0.0), (2.0, 0.6)]:
    cA, cB = 0.1, 0.9
    I = integral(cA, cB, a, b)
    near(I, bracket(cB, a, b) - bracket(cA, a, b), 1e-7)
    # one product (nu=+1) and one reactant (nu=-1) with constant i0 = 1: solve reactant y_B
    lo, hi = 1e-9, 1e9
    for _ in range(300):
        mid = (lo * hi) ** 0.5
        if log(mid / 0.2) > I:
            hi = mid
        else:
            lo = mid
    yA, yB = 0.2, lo
    drift = (i_of(cB, a, b) * log(cB) - log(yB)) - (i_of(cA, a, b) * log(cA) - log(yA))
    # predicted: the term i(c) ln c differs from bracket(c) by b c ln c - 2 b c - a
    pred = b * (cB * log(cB) - cA * log(cA) - 2 * (cB - cA))
    near(drift, pred, 1e-7)
    print(f"i = {a} + {b} c: drift of sum nu i ln c = {drift:.6f}")
    assert isclose(drift, 0, abs_tol=1e-7) == (b == 0)

# stroke sum for one body: ([PiV]_A + int Pi dV - [PiV]_B) = -int V dPi
a, b, cA, cB = 2.0, 0.6, 0.1, 0.9
n = 20000
vol = [1 / (cA + (cB - cA) * s / n) for s in range(n + 1)]
work = sum((i_of(1 / v, a, b) / v + i_of(1 / w, a, b) / w) / 2 * (w - v) for v, w in zip(vol, vol[1:]))
strokes = i_of(cA, a, b) + work - i_of(cB, a, b)
near(strokes, -integral(cA, cB, a, b), 1e-6)

print("PASS")
