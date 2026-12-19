# ponytail: P1 section II (Boltzmann 1868, Wien. Ber. 58 (II) pp. 544 to 553): n points on the shell of equal total vis viva. Run from the book root:
#   python -X utf8 -I code/ch24/ep242_shell.py   ; prints PASS on the last line.
# Sections: 1 the print's own count (p. 548); 2 stars and bars, exact fractions; 3 the continuous marginal and its mean; 4 the limit exp(-k/kappa);
# 5 space: the Gamma marginal and its limit; 6 the uniform density in k that follows from the collision rule (p. 547).
from fractions import Fraction as F
import math
import sympy as sp

def comp(total, parts):
    return math.comb(total + parts - 1, parts - 1)

# ---------------------------------------------------------------- 1 the count of the print (p. 548 to 549): intervals of width n kappa/p
# n = 3: k1 in the q-th interval from the top: q cases (k2 in one of q intervals; k3 is fixed); in all 1 + 2 + ... + p = p(p+1)/2
# n = 4: k1 in the q-th interval from the top: q(q+1)/2 cases; in all p(p+1)(p+2)/6
for p in range(1, 13):
    tot3 = 0; tot4 = 0
    for q in range(1, p + 1):
        c3 = sum(1 for i2 in range(1, q + 1))                                              # i2 = 1..q, i3 determined
        c4 = sum(1 for i2 in range(1, q + 1) for i3 in range(1, q + 1) if i2 + i3 <= q + 1)  # pairs of intervals with i2 + i3 <= q + 1
        assert c3 == q and c4 == q * (q + 1) // 2
        tot3 += c3; tot4 += c4
    assert tot3 == p * (p + 1) // 2 and tot4 == p * (p + 1) * (p + 2) // 6
print("1 print's count: 1+2+...+p = p(p+1)/2 for n = 3 and q(q+1)/2 cases per interval, p(p+1)(p+2)/6 in all for n = 4, checked for p = 1 to 12")

# the print's count in general: k1 in the q-th interval from the top: C(q+n-3, n-2) cases (positive (n-2)-tuples with sum <= q+n-3); in all C(p+n-2, n-1)
from itertools import product
for n in (3, 4, 5, 6):
    for p in (1, 2, 3, 4, 5, 6, 7):
        tot = 0
        for q in range(1, p + 1):
            cnt = sum(1 for tup in product(range(1, q + n - 2), repeat=n - 2) if sum(tup) <= q + n - 3)
            assert cnt == math.comb(q + n - 3, n - 2)
            tot += cnt
        assert tot == math.comb(p + n - 2, n - 1)
print("1b general count: C(q+n-3, n-2) cases for the q-th interval, C(p+n-2, n-1) in all, checked for n = 3..6, p = 1..7")

# ---------------------------------------------------------------- 2 stars and bars, exact
for n in range(2, 8):
    for p in (10, 40, 120):
        tot = F(0); mean = F(0)
        for j in range(p + 1):
            w = F(comp(p - j, n - 1), comp(p, n))        # j of the p parts on point 1, the other p - j parts on n - 1 points
            tot += w; mean += w * j
        assert tot == 1 and mean == F(p, n)               # the marginal sums to 1; the mean is p/n parts, that is kappa
dens = lambda n, p, j, kap=1.0: comp(p - j, n - 1) / comp(p, n) / (n * kap / p)
form = lambda n, k, kap=1.0: (n - 1) * (n * kap - k) ** (n - 2) / (n * kap) ** (n - 1)
d600 = dens(3, 600, 200); f3 = form(3, 1.0)
assert abs(d600 - 0.44334) < 5e-6 and abs(f3 - 4 / 9) < 1e-12 and abs(f3 - 0.44444) < 5e-6
assert abs(dens(3, 6000, 2000) - f3) < abs(d600 - f3) / 5            # the difference falls with p
assert abs(2 * 400 / (600 * 601) * 200 - 0.44370) < 5e-6                    # the count of the print (positive intervals), 2q/(p(p+1)) with q = 400, in units of 1/kappa
print("2 stars and bars: marginal exact for n = 2..7, p = 10, 40, 120 (sum 1, mean p/n); n = 3, p = 600, k = kappa: %.5f against %.5f" % (d600, f3))

# ---------------------------------------------------------------- 3 the continuous marginal (uniform density on the simplex k1 + ... + kn = n kappa)
k, kap = sp.symbols('k kappa', positive=True)
for n in range(2, 8):
    marg = (n - 1) * (n * kap - k) ** (n - 2) / (n * kap) ** (n - 1)
    assert sp.simplify(sp.integrate(marg, (k, 0, n * kap)) - 1) == 0
    assert sp.simplify(sp.integrate(k * marg, (k, 0, n * kap)) - kap) == 0
    # volume argument: the simplex of n-1 free variables with sum <= s has volume s^(n-1)/(n-1)!; fixing k1 = k leaves s = n kappa - k and n-2 free variables
    vol_rest = (n * kap - k) ** (n - 2) / sp.factorial(n - 2); vol_all = (n * kap) ** (n - 1) / sp.factorial(n - 1)
    assert sp.simplify(vol_rest / vol_all - marg) == 0
    u = sp.Symbol('u', positive=True)
    surv = sp.integrate(marg.subs(k, u), (u, k, n * kap))
    assert sp.simplify(surv - (1 - k / (n * kap)) ** (n - 1)) == 0     # p. 549: the probability between k and the maximum n kappa
print("3 continuous: (n-1)(n kappa - k)^(n-2)/(n kappa)^(n-1) sums to 1 with mean kappa for n = 2..7; the tail is (1 - k/(n kappa))^(n-1)")

# ---------------------------------------------------------------- 4 the limit for n large (kappa = 1)
rows = []
for n in (10, 100, 1000, 10**5):
    err = []
    for kk in (0.5, 1.0, 2.0, 4.0):
        val = math.exp(math.log(n - 1) + (n - 2) * math.log(n - kk) - (n - 1) * math.log(n))
        err.append(abs(val - math.exp(-kk)))
    rows.append((n, max(err)))
assert all(b[1] < a[1] for a, b in zip(rows, rows[1:])) and rows[-1][1] < 1e-3 and rows[-1][1] < 1e-4
tail = lambda n, kk: (1 - kk / n) ** (n - 1)
assert abs(tail(10**5, 1.0) - math.exp(-1)) < 1e-4
print("4 limit: largest difference from exp(-k) over k = 0.5, 1, 2, 4: " + ", ".join("n=%d: %.2e" % r for r in rows))

# ---------------------------------------------------------------- 5 space (p. 552 to 553): density sqrt(k1 ... kn) on the shell
def marg3(n, kk, kp=1.0):
    lg = math.lgamma(1.5 * n) - math.lgamma(1.5) - math.lgamma(1.5 * n - 1.5)
    return math.exp(lg + 0.5 * math.log(kk) + 0.5 * (3 * n - 5) * math.log(n * kp - kk) - 0.5 * (3 * n - 2) * math.log(n * kp))
for n in (2, 3):
    nn = sp.Integer(n)
    G = sp.gamma(sp.Rational(3, 2) * nn) / (sp.gamma(sp.Rational(3, 2)) * sp.gamma(sp.Rational(3, 2) * nn - sp.Rational(3, 2)))
    mg = G * sp.sqrt(k * (nn * kap - k) ** (3 * nn - 5) / (nn * kap) ** (3 * nn - 2))
    assert sp.simplify(sp.integrate(mg.subs(kap, 1), (k, 0, nn)) - 1) == 0
    assert sp.simplify(sp.integrate((k * mg).subs(kap, 1), (k, 0, nn)) - 1) == 0               # the mean is kappa = 1
    assert abs(float(mg.subs({kap: 1, k: 0.7})) - marg3(n, 0.7)) < 1e-12
lim = lambda kk, kp=1.0: 3 * math.sqrt(3 * kk / (2 * math.pi * kp**3)) * math.exp(-3 * kk / (2 * kp))
errs3 = []
for n in (10, 100, 1000, 10**6):
    errs3.append(max(abs(marg3(n, kk) - lim(kk)) for kk in (0.25, 0.5, 1.0, 2.0)))
assert all(b < a for a, b in zip(errs3, errs3[1:])) and errs3[-1] < 1e-5
# the limit itself is the Maxwell density in k: sqrt(k) exp(-3k/2kappa) normalised, with mean kappa
kv = sp.symbols('kv', positive=True)
assert sp.simplify(sp.integrate(3 * sp.sqrt(3 * kv / (2 * sp.pi)) * sp.exp(-3 * kv / 2), (kv, 0, sp.oo)) - 1) == 0
assert sp.simplify(sp.integrate(kv * 3 * sp.sqrt(3 * kv / (2 * sp.pi)) * sp.exp(-3 * kv / 2), (kv, 0, sp.oo)) - 1) == 0
# p. 553 "also mit dem fruher gefundenen identisch": the law of p. 534 in k = c^2/2 (mass 1) with h = 3/(2 kappa) is the limit
hh_, kk_, kp_ = sp.symbols('hh kk kp', positive=True)
cvar = sp.sqrt(2 * kk_)
law534 = sp.sqrt(2 * hh_**3 / sp.pi) * cvar**2 * sp.exp(-hh_ * cvar**2 / 2) / cvar                   # phi(c) dc/dk with c = sqrt(2k): dc/dk = 1/c
assert sp.simplify(law534.subs(hh_, sp.Rational(3, 2) / kp_) - 3 * sp.sqrt(3 * kk_ / (2 * sp.pi * kp_**3)) * sp.exp(-3 * kk_ / (2 * kp_))) == 0
print("5 space: Gamma marginal sums to 1 with mean kappa for n = 2, 3; largest difference from the limit: " + ", ".join("n=%d: %.2e" % (n, e) for n, e in zip((10, 100, 1000, 10**6), errs3)))

# ---------------------------------------------------------------- 6 the uniform density in k (p. 547): for the plane, k = m c^2/2 gives dk = m c dc, so a velocity plane uniform in area is uniform in k
mm, cc = sp.symbols('mm cc', positive=True)
assert sp.simplify(sp.diff(mm * cc**2 / 2, cc) - mm * cc) == 0
# p. 547: phi1(c2 ... cn) dc2 ... dcn = m2 ... mn h c2 ... cn dc2 ... dcn is the same statement: the density h in the k's carries the factor prod(m c)
print("6 plane: dk = m c dc, so the density h dk2 ... dkn is m2...mn h c2...cn dc2...dcn")
print("PASS")
