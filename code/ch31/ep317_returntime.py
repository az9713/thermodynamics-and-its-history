"""Section 31.7: every number of the text, checked. Standard library only."""
from fractions import Fraction as F
from itertools import product
from math import comb, e, gamma, isclose, lgamma, log, log10, pi

# --- 1. Boltzmann's estimate (Ann. 57, pp. 782-783): printed inputs ---
n = 10**18                      # "eine Trillion"
speed, z = 500, 4 * 10**9       # m/s; collisions of one molecule per second
b = n * z // 2
assert b == 2 * 10**27
a = 500 * 10**9                 # m/s, all kinetic energy on one molecule
assert a**2 == n * speed**2
assert isclose((1.0 / n) ** (1 / 3), 1e-6)              # neighbor distance in cm, 1 cm^3


def ball(d, r):
    return pi ** (d / 2) * r**d / gamma(d / 2 + 1)


for k in (3, 5, 7):             # printed formula, n odd
    fact = 1
    for j in range(2, 3 * (k - 1) // 2 + 1):
        fact *= j
    assert isclose(pi ** ((3 * k - 3) / 2) * 2.0 ** (3 * (k - 1)) / fact, ball(3 * (k - 1), 2.0))
for k in (2, 4, 6):             # printed formula, n even
    odd = 1
    for j in range(3, 3 * (k - 1) + 1, 2):
        odd *= j
    assert isclose(2 * (2 * pi) ** ((3 * k - 4) / 2) * 2.0 ** (3 * (k - 1)) / odd, ball(3 * (k - 1), 2.0))

d = 3 * (n - 1)
digits = d / 2 * log10(pi) + d * log10(a) - lgamma(d / 2 + 1) / log(10)
print("log10 N_cell = %.4e" % digits)
assert 9.22e18 < digits < 9.24e18
print("log10 b = %.2f" % log10(b))
assert abs(log10(b) - 27.3) < 0.01
per = 1.5 * log10(2 * pi * e * speed**2 / 3)            # large-n form, per molecule
print("digits per molecule = %.3f" % per)
assert abs(per - digits / n) < 0.001
positions = n * log10(1.0 / 1e-21)                      # 1 cm^3 in cubes of side 1e-7 cm
print("position digits = %.2e, ratio %.2f" % (positions, positions / digits))
assert isclose(positions, 2.1e19)
assert abs(positions / digits - 2.3) < 0.05
half = n * log10(2)
print("digits of 2^n = %.2e" % half)
assert 3.0e17 < half < 3.02e17
stars, planets, people, years = 1e9, 10, 1.5e9, 1e18    # first three are this book's
seconds = stars * planets * people * years * 3.156e7
print("stars comparison %.1e s, %d digits" % (seconds, int(log10(seconds)) + 1))
assert int(log10(seconds)) + 1 == 45
assert isclose(z * 1e-8, 40)
assert len(str(int(digits))) == 19                      # the count of digits has 19 digits
assert 30.5 < digits / half < 31                        # "about 31 times"
assert 2.0e17 < digits / 45 < 2.1e17                    # ratio to the 45-digit number
assert len(str(120**100)) == 208                        # ring of 12 cells, 100 balls

# --- 2. the urn ---
def chain(N):
    P = lambda i, j: F(i, N) if j == i - 1 else (F(N - i, N) if j == i + 1 else F(0))
    pi_k = [F(comb(N, k), 2**N) for k in range(N + 1)]
    return P, pi_k


def hitting(N, k):
    """Mean steps h[j] from j to k, by exact birth-death recursions; return time r."""
    r = F(1)
    if k < N:                                   # from k+1 down to k
        t = F(1)
        for m in range(N - 1, k, -1):
            t = (1 + F(N - m, N) * t) / F(m, N)
        r += F(N - k, N) * t
    if k > 0:                                   # from k-1 up to k
        t = F(1)
        for m in range(1, k):
            t = (1 + F(m, N) * t) / F(N - m, N)
        r += F(k, N) * t
    return r


for N in (4, 10, 50, 100):
    P, p = chain(N)
    assert sum(p) == 1
    for i in range(N):
        assert p[i] * P(i, i + 1) == p[i + 1] * P(i + 1, i)
    for k in range(N + 1):
        assert hitting(N, k) == 1 / p[k]
    assert sum(p[k] * (k - F(N, 2)) ** 2 for k in range(N + 1)) == F(N, 4)

P, p = chain(4)
assert p == [F(x, 16) for x in (1, 4, 6, 4, 1)]
assert [1 / x for x in p] == [16, 4, F(8, 3), 4, 16]
# exercise: first-step equations for N = 4, targets 2 and 4
h0, h1 = F(8, 3), F(5, 3)                               # target 2; h3 = h1 by symmetry
assert h0 == 1 + h1 and h1 == 1 + F(1, 4) * h0
assert 1 + F(1, 2) * h1 + F(1, 2) * h1 == 1 / p[2] == F(8, 3)
h = [F(64, 3), F(61, 3), F(56, 3), F(15), F(0)]          # target 4
assert h[0] == 1 + h[1]
for j in (1, 2, 3):
    assert h[j] == 1 + F(j, 4) * h[j - 1] + F(4 - j, 4) * h[j + 1]
assert 1 + h[3] == 16 == 1 / p[4]                        # from 4 the step goes to 3

# paths and their reverses have equal weight in the steady chain
P, p = chain(5)
for steps in product((-1, 1), repeat=4):
    for k0 in range(6):
        path = [k0]
        for s in steps:
            path.append(path[-1] + s)
        if min(path) < 0 or max(path) > 5:
            continue
        fw, bw = p[path[0]], p[path[-1]]
        for u, v in zip(path, path[1:]):
            fw *= P(u, v)
        for u, v in zip(path[::-1], path[::-1][1:]):
            bw *= P(u, v)
        assert fw == bw

N, k = 100, 75
down, up = F(k, N), F(N - k, N)
assert (down**2, up**2, 2 * down * up) == (F(9, 16), F(1, 16), F(6, 16))
P, p = chain(100)
print("return to k=100: %.4e steps; to k=50: %.2f steps" % (1 / p[100], 1 / p[50]))
assert 1 / p[100] == 2**100 and abs(float(1 / p[100]) / 1e30 - 1.27) < 0.005
assert abs(1 / p[50] - F(1257, 100)) < F(1, 100)
# Chebyshev-type tail bound, N = 100
for lam in (10, 25, 40):
    tail = sum(p[j] for j in range(101) if abs(j - 50) >= lam)
    assert tail <= F(100, 4 * lam**2)
    if lam == 25:
        print("N=100: chance |k-50|>=25 is %.1e, bound %.2f" % (tail, 100 / (4 * lam**2)))
assert isclose(1 / (4 * 1e-3**2 * n), 2.5e-13)
tail25 = sum(chain(100)[1][j] for j in range(101) if abs(j - 50) >= 25)
assert abs(float(tail25) / 5.6e-7 - 1) < 0.02
# k = 74 against k = 75: the chain is at 74 about 2.9 times as often; the two passages are equal
P, p = chain(100)
assert p[74] / p[75] == F(75, 26) and abs(float(p[74] / p[75]) - 2.9) < 0.05
assert (P(74, 75), P(75, 74)) == (F(26, 100), F(75, 100)) and p[74] * P(74, 75) == p[75] * P(75, 74)
# Boltzmann 1897, pp. 589-592: n = first whole number above V/gamma; (n-1) tau <= V tau/gamma < n tau
for ratio in (F(10), F(21, 2), F(999, 7)):
    n_b = ratio.numerator // ratio.denominator + 1
    assert n_b > ratio >= n_b - 1
# Ehrenfest 1907, eq. (7), at Delta/N = 1/2: peaks : up : down : troughs
r = F(100 + 50, 100 - 50)
assert [x * F(3, 1) for x in (r, 1, 1, 1 / r)] == [9, 3, 3, 1]
# arc 1/10 turned by 1/10: return after exactly 10 steps (equality in 31.363)
assert min(k for k in range(1, 20) if F(k, 10) % 1 == 0) == 10

# the bound (31.363) for a rotation: arc 0.01, step (sqrt5-1)/2; first returns
alpha, eps = (5**0.5 - 1) / 2, 0.01
late = total = 0
M = 100000
for i in range(M):                                      # sample the arc
    x = (i + 0.5) / M * eps
    y, k = (x + alpha) % 1.0, 1
    while y >= eps:
        y, k = (y + alpha) % 1.0, k + 1
    late += k > 100
    total += 1
    if i == 0:
        assert k in (55, 89, 144)
print("share with first return above 100 steps: %.1f percent" % (100 * late / total))
assert abs(100 * late / total - 31.6) < 0.2

# --- 3. the lottery of 1898 ---
def counts(w, M):
    """Mean number over M fair draws of (all-black windows of length w, separate runs)."""
    win = run = 0
    for s in product((0, 1), repeat=M):
        hit = [i for i in range(M - w + 1) if not any(s[i:i + w])]
        win += len(hit)
        run += sum(1 for i in hit if i - 1 not in hit)
    return F(win, 2**M), F(run, 2**M)


for w, M in ((3, 12), (4, 14)):
    win, run = counts(w, M)
    assert win == F(M - w + 1, 2**w)
    assert run == F(1, 2**w) + F(M - w, 2 ** (w + 1))
w = 60
M = 2 * 1000 * 2**w + 1
points = 2 * F(M - w + 1, 2**w)
humps = 2 * (F(1, 2**w) + F(M - w, 2 ** (w + 1)))
assert abs(points - 4000) < 1e-9 and abs(humps - 2000) < 1e-9
print("lottery: points %.1f, separate humps %.1f" % (float(points), float(humps)))
# mean of the signed ordinate 1 - 2a/w after l shifts: algebra for all a, l
w = 8
for a0 in range(w + 1):
    for l in range(w + 1):
        dropped = F(l * a0, w)          # mean white among the l draws that leave
        y0, y1 = 1 - F(2 * a0, w), 1 - F(2, w) * (a0 - dropped + F(l, 2))
        assert y1 == y0 * (1 - F(l, w))
# exchangeability: mean whites among the first l of a window with a0 whites
for l in range(w + 1):
    words = [s for s in product((0, 1), repeat=w) if sum(s) == 2]
    assert F(sum(sum(s[:l]) for s in words), len(words)) == F(2 * l, w)
print("PASS")
