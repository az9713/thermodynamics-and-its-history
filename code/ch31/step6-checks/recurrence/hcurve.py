"""Boltzmann's lottery H-curve, Math. Ann. 50 (1898) 325-332: exact checks."""
from fractions import Fraction
from itertools import product

def counts(n, M):
    """Expected number, over M fair draws, of (all-black windows, maximal all-black runs >= n)."""
    win = run = 0
    for s in product((0, 1), repeat=M):          # 0 = black
        w = [i for i in range(M - n + 1) if not any(s[i:i + n])]
        win += len(w)
        run += sum(1 for i in w if i - 1 not in w)
    return Fraction(win, 2 ** M), Fraction(run, 2 ** M)

for n, M in ((3, 12), (4, 14)):
    win, run = counts(n, M)
    assert win == Fraction(M - n + 1, 2 ** n)
    assert run == Fraction(1, 2 ** n) + Fraction(M - n, 2 ** (n + 1))
    print(f"n={n} M={M}: windows {win}, separate runs {run}")

# p.327: N = 1000*2^n, M = 2N+1 draws
n = 60
M = 2 * 1000 * 2 ** n + 1
points_both = 2 * Fraction(M - n + 1, 2 ** n)
humps_both = 2 * (Fraction(1, 2 ** n) + Fraction(M - n, 2 ** (n + 1)))
assert abs(points_both - 4000) < 1e-9 and abs(humps_both - 2000) < 1e-9
print("points with y=1:", float(points_both), " separate humps:", float(humps_both))

# p.328: mean change of the ordinate after l steps, window with a white draws (a < n/2)
# dropped draws are exchangeable (mean l*a/n white), added draws are new (mean l/2 white)
n, a, l = 1000, 100, 50
y0 = 1 - Fraction(2 * a, n)
y1 = 1 - 2 * (a - Fraction(l * a, n) + Fraction(l, 2)) / n
slope = (y1 - y0) / Fraction(l, n)
assert slope == -y0
print("slope of the quasi-tangent from y0 =", float(y0), "is", float(slope))
print("PASS")
