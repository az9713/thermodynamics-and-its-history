"""ep222_letter.py: dates, the integral of the letter of Clausius, the double mean over the law, and the numbers of Part II (ch22/ep222.md). Prints PASS on the last line.
Run from ROOT: python -X utf8 -I code/ch22/ep222_letter.py   (sympy, mpmath and the standard library)."""
import datetime as dt
import mpmath as mp
import sympy as sp

D = dt.date
N = 0


def ok(c, m=""):
    global N
    N += 1
    if not c:
        raise SystemExit("FAIL: %s" % (m,))


WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for d, w in [(D(1860, 4, 25), "Wed"), (D(1859, 9, 21), "Wed"), (D(1860, 9, 3), "Mon"), (D(1860, 6, 27), "Wed"), (D(1860, 7, 1), "Sun"), (D(1862, 4, 21), "Mon")]:
    ok(WD[d.weekday()] == w, (d, w))
for a, b, n in [(D(1860, 4, 25), D(1860, 9, 3), 131), (D(1859, 9, 21), D(1860, 4, 25), 217), (D(1860, 4, 25), D(1860, 6, 27), 63),
                (D(1860, 6, 27), D(1860, 9, 3), 68), (D(1860, 4, 25), D(1862, 4, 21), 726), (D(1859, 9, 21), D(1860, 1, 1), 102), (D(1859, 9, 21), D(1860, 7, 1), 284)]:
    ok((b - a).days == n, (a, b, n))                                                      # (22.61), (22.69)

# (22.64) the integral of the letter
u, v, c, th = sp.symbols("u v c theta", positive=True)
a_, b_ = u ** 2 + v ** 2, 2 * u * v
anti = -sp.Rational(2, 3) / b_ * (a_ - b_ * c) ** sp.Rational(3, 2)
ok(sp.simplify(sp.diff(anti, c) - sp.sqrt(a_ - b_ * c)) == 0)                               # the antiderivative
# substitution c = cos(theta): (1/2) sin(theta) dtheta = -(1/2) dc, limits pi -> -1 and 0 -> 1
ok(sp.simplify(sp.diff(sp.cos(th), th) + sp.sin(th)) == 0)
ok(sp.simplify(sp.Rational(1, 2) * sp.integrate(sp.sin(th), (th, 0, sp.pi)) - 1) == 0)       # density 1/2 sin(theta) has total 1
# closed form for u < v, u > v, u = v with numbers
def r_exact(uu, vv):
    return mp.quad(lambda cc: mp.sqrt(uu ** 2 + vv ** 2 - 2 * uu * vv * cc), [-1, 1]) / 2
def r_closed(uu, vv):
    return ((uu + vv) ** 3 - abs(uu - vv) ** 3) / (6 * uu * vv)
for uu, vv in [(1.0, 2.0), (3.0, 1.0), (1.0, 1.0), (0.5, 0.7)]:
    ok(abs(r_exact(uu, vv) - r_closed(uu, vv)) < 1e-12, (uu, vv))
    if uu < vv:
        ok(abs(r_closed(uu, vv) - (vv + uu ** 2 / (3 * vv))) < 1e-12)
    elif uu > vv:
        ok(abs(r_closed(uu, vv) - (uu + vv ** 2 / (3 * uu))) < 1e-12)
ok(sp.expand((v + u) ** 3 - (v - u) ** 3 - (6 * v ** 2 * u + 2 * u ** 3)) == 0)
ok(abs(r_closed(1.0, 1.0) - 4 / 3) < 1e-14)

# (22.64a) the value of Maxwell is the relative speed at a right angle
ok(abs(mp.sqrt(2) - 1.4142) < 1e-4)
ok(abs(3 * 2 ** 0.5 / 4 - 1.0607) < 1e-4)

# (22.64b) the double mean over the law with alpha = 1
mp.mp.dps = 20
f = lambda x: 4 / mp.sqrt(mp.pi) * x ** 2 * mp.exp(-x ** 2)
cbar = 2 / mp.sqrt(mp.pi)
inner = lambda vv: mp.quad(lambda uu: f(uu) * f(vv) * (vv + uu ** 2 / (3 * vv)), [0, vv])
mean_r = 2 * mp.quad(inner, [0, 2, 4, 8])
ok(abs(mean_r - mp.sqrt(2) * cbar) < 1e-8, (mean_r, mp.sqrt(2) * cbar))
ok(abs(float(cbar) - 1.128379) < 1e-6)
ok(abs(float(mp.sqrt(2) * cbar) - 1.59577) < 1e-5)
ok(abs(float(4 * cbar / 3) - 1.50451) < 1e-5)
ok(abs(float(mp.sqrt(2) / (mp.mpf(4) / 3)) - 1.0607) < 1e-4)

# (22.66b) the stratum, the mean of 1/c
n, dn, al, cc = sp.symbols("n dn alpha cc", positive=True)
ok(sp.simplify(sp.limit((sp.exp(-n) - sp.exp(-(n + dn))) / dn, dn, 0) - sp.exp(-n)) == 0)    # e^-n dn
law = 4 / (al ** 3 * sp.sqrt(sp.pi)) * cc ** 2 * sp.exp(-cc ** 2 / al ** 2)
inv = sp.simplify(sp.integrate(law / cc, (cc, 0, sp.oo)))
ok(sp.simplify(inv - 2 / (al * sp.sqrt(sp.pi))) == 0, inv)

# (22.66c) Graham: M1 v1^2 = M2 v2^2 gives v2/v1 = sqrt(M1/M2)
M1, M2, v1 = sp.symbols("M1 M2 v1", positive=True)
v2 = v1 * sp.sqrt(M1 / M2)
ok(sp.simplify(M1 * v1 ** 2 - M2 * v2 ** 2) == 0)

# (22.66d) the number of Graham's experiment
ok(abs(1 / 0.00000256 - 390625) < 1e-6)
ok(abs(390625 / 389000 - 1.00418) < 5e-6, 390625 / 389000)
print("PASS (%d checks)" % N)
