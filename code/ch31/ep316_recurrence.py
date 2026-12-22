"""Numbers and checks of section 31.6 (recurrence). Ends with PASS."""
import math
import random

# 1. Note of 1889: with neither form definite, a quadratic S can rise strictly.
#    E = p*s gives dp/dt = dE/ds = p, ds/dt = -dE/dp = -s; S = p^2 - s^2.
for p, s in [(1.0, 0.0), (0.0, 1.0), (0.3, -0.7), (-2.0, 5.0)]:
    dS = 2 * p * p - 2 * s * (-s)
    assert abs(dS - (2 * p * p + 2 * s * s)) < 1e-12 and dS > 0

#    tr(JA) = 0 for symmetric A (so det exp(tJA) = 1): random 4x4 checks.
random.seed(1)
for _ in range(100):
    a = [[0.0] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(i, 4):
            a[i][j] = a[j][i] = random.uniform(-1, 1)
    # J = [[0, I], [-I, 0]] in blocks of 2
    ja = [a[2], a[3], [-x for x in a[0]], [-x for x in a[1]]]
    assert abs(sum(ja[i][i] for i in range(4))) < 1e-12

# 2. Overlap count (31.304): smallest m with (m+1) v0 > mu(Gamma).
def m_overlap(v0, mu=1.0):
    m = 0
    while not (m + 1) * v0 > mu + 1e-12:
        m += 1
    return m

assert m_overlap(0.1) == 10  # 11 images of volume 0.1
assert m_overlap(0.3) == 3

# 3. Premises. A shift of the line keeps length, but the measure is infinite:
x = 0.5
assert all(not (0 <= x + n < 1) for n in range(1, 1000))
#    x -> x/2 on [0,1] has finite length but does not keep it: (1/2,1] never returns.
for x in [0.51, 0.75, 1.0]:
    y = x
    for n in range(200):
        y /= 2
        assert not (0.5 < y <= 1)

# 4. Open nested sets (0, 1/j) have no common point.
for x in [0.5, 1e-3, 1e-9]:
    j = math.floor(1 / x) + 1
    assert not (0 < x < 1 / j)

# 5. Corollary bound on a finite measure-preserving model (a permutation):
#    points of A with at most k visits at times 0..m are at most k*N/m.
for trial in range(200):
    N = 60
    perm = list(range(N))
    random.shuffle(perm)
    A = set(random.sample(range(N), 12))
    for k in (1, 2, 3):
        for m in (50, 200, 500):
            bad = 0
            for x in A:
                y, visits = x, 0
                for t in range(m + 1):
                    visits += y in A
                    y = perm[y]
                bad += visits <= k
            assert bad <= k * N / m

# 6. Rotation of the circle by alpha: first return to I = [0, eps).
alpha = (math.sqrt(5) - 1) / 2

def first_returns(eps):
    """{n: length of the part of I that first returns at step n}"""
    left = [(0.0, eps)]
    out = {}
    n = 0
    while sum(b - a for a, b in left) > 1e-12:
        n += 1
        shift = (n * alpha) % 1.0
        # x in I returns at step n if (x + shift) mod 1 lies in I
        hits = [(max(0.0, -shift), min(eps, eps - shift)),
                (max(0.0, 1 - shift), min(eps, 1 + eps - shift))]
        for h0, h1 in hits:
            if h1 - h0 <= 1e-12:
                continue
            new = []
            for a, b in left:
                c, d = max(a, h0), min(b, h1)
                if d - c > 1e-12:
                    out[n] = out.get(n, 0.0) + d - c
                    if c - a > 1e-12:
                        new.append((a, c))
                    if b - d > 1e-12:
                        new.append((d, b))
                else:
                    new.append((a, b))
            left = new
    return out

for eps in (0.1, 0.01):
    r = first_returns(eps)
    mean = sum(n * w for n, w in r.items()) / eps
    late = sum(w for n, w in r.items() if n > 1 / eps) / eps
    print("eps", eps, "return steps", {n: round(w, 6) for n, w in r.items()},
          "first", min(r), "last", max(r), "mean", round(mean, 6),
          "share later than 1/eps", round(late, 4))
    assert min(r) <= 1 / eps
    assert max(r) > 1 / eps
    assert abs(mean - 1 / eps) < 1e-6

r = first_returns(0.1)
assert sorted(r) == [5, 8, 13]
r2 = first_returns(0.01)
assert sorted(r2) == [55, 89, 144]
# the three sets for eps = 0.1: [0, e5) returns at 5, [b8, 0.1) at 8, the rest at 13
e5 = 0.1 - ((5 * alpha) % 1.0)
b8 = 1 - ((8 * alpha) % 1.0)
assert abs(r[5] - e5) < 1e-9 and abs(r[8] - (0.1 - b8)) < 1e-9
assert abs(r[13] - (b8 - e5)) < 1e-9
print("13-step set from", round(e5, 4), "to", round(b8, 4))

# 7. Exercise: the repaired construction for the rotation, nested closed intervals.
lo, hi, N_prev, Ns = 0.2, 0.3, 0, []
for stage in range(3):  # later steps exceed double precision
    step = N_prev + 1
    m = 0
    while True:
        m += 1
        n = m * step
        sh = (n * alpha) % 1.0
        if sh > 0.5:
            sh -= 1
        L = hi - lo
        if abs(sh) < L * 0.999:
            break
    # W = interior of B cut with its preimage; take the middle half as next B
    wlo, whi = max(lo, lo - sh), min(hi, hi - sh)
    w = whi - wlo
    nlo, nhi = wlo + w / 4, whi - w / 4
    assert lo < nlo < nhi < hi
    assert lo < nlo + sh and nhi + sh < hi
    lo, hi, N_prev = nlo, nhi, n
    Ns.append(n)
    if hi - lo < 1e-9:
        break
x = (lo + hi) / 2
assert all(0.2 < (x + n * alpha) % 1.0 < 0.3 for n in Ns)
assert Ns == sorted(set(Ns))
print("return steps built by the repair:", Ns)
# 8. Ages and intervals named in the text.
import datetime as dt
born = dt.date(1871, 7, 27)
assert 1895 - born.year == 24 and dt.date(1895, 12, 1) > born.replace(year=1895)
assert 1895 - 1889 == 6
assert dt.date(1889, 1, 21) < dt.date(1889, 3, 18)  # prize date on the title page of the memoir
print("PASS")
