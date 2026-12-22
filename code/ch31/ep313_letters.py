"""Numbers and checks for section 31.3 (the letters in Nature, 1894-1895)."""
import datetime as dt
import itertools
import math
import random
from fractions import Fraction as Fr

checks = []


def check(name, ok):
    checks.append(ok)
    print(("ok   " if ok else "FAIL ") + name)


# ---- 1. Reversal: (31.121)-(31.122) on a small reversible system ----
# States (position on a ring of L sites, direction). Motion: one step along the
# direction. Reversal flips the direction. Uniform measure; H depends on position.
random.seed(3)
L = 40
Hpos = [random.random() for _ in range(L)]
states = [(x, d) for x in range(L) for d in (1, -1)]
H = lambda z: Hpos[z[0]]
Phi = lambda z, t: ((z[0] + z[1] * t) % L, z[1])
R = lambda z: (z[0], -z[1])
check("R Phi_t = Phi_-t R", all(R(Phi(z, t)) == Phi(R(z), -t) for z in states for t in range(7)))
band = [z for z in states if H(z) > 0.7]
for tau in (1, 3, 7):
    fwd = sum(H(Phi(z, tau)) - H(z) for z in band)
    bwd = sum(H(Phi(z, -tau)) - H(z) for z in band)
    check(f"band change equal for +-{tau}", abs(fwd - bwd) < 1e-12)
    up = sum(H(Phi(z, tau)) > H(z) for z in states)
    check(f"as many rises as falls at {tau}", up == sum(H(Phi(z, tau)) < H(z) for z in states))
    check(f"whole-space change zero at {tau}", abs(sum(H(Phi(z, tau)) - H(z) for z in states)) < 1e-9)

# ---- 2. Spheres: uniform impact points give uniform outgoing directions ----
# Integral of cos(th) h(n') over the hemisphere of e equals (1/4) integral of h(n').
def sphere_int(fun, lo, hi, nt=400, np_=200):
    s = 0.0
    dth, dph = (hi - lo) / nt, 2 * math.pi / np_
    for i in range(nt):
        th = lo + (i + 0.5) * dth
        for j in range(np_):
            ph = (j + 0.5) * dph
            s += fun(th, ph) * math.sin(th) * dth * dph
    return s


h = lambda x, y, z: math.exp(0.7 * x - 0.3 * y + 0.5 * z * z)


def lhs(th, ph):
    e = (math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th))
    n = (0.0, 0.0, 1.0)
    c = e[2]
    np2 = tuple(n[k] - 2 * c * e[k] for k in range(3))
    return c * h(*np2)


a = sphere_int(lhs, 0, math.pi / 2)
b = 0.25 * sphere_int(lambda th, ph: h(math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)), 0, math.pi)
check(f"isotropy identity {a:.6f} = {b:.6f}", abs(a - b) / b < 1e-4)


# ---- 3. dH/dt: one-sided sum against the symmetric form (31.126) ----
# A finite set of directions with uniform outgoing weight stands for the sphere.
for trial in range(5):
    F = [math.exp(random.uniform(-3, 3)) for _ in range(60)]
    one = sum(x * (math.log(y) - math.log(x)) for x in F for y in F)
    two = -0.5 * sum((x - y) * (math.log(x) - math.log(y)) for x in F for y in F)
    check(f"symmetric form, trial {trial}: {one:.2f} <= 0", abs(one - two) < 1e-6 * abs(two) and one < 0)
check("zero when F is the same in every direction", sum(2.0 * (math.log(2.0) - math.log(2.0)) for _ in F) == 0)


# ---- 4. The dice ----
def comb(n, k):
    return math.comb(n, k) if 0 <= k <= n else 0


def dist_after(n, v):
    """Exact law of A after a shift of 6v throws, given A = 2n before."""
    N, K, d = 6 * n, 2 * n, 6 * (n - v)
    keep = {k: Fr(comb(K, k) * comb(N - K, d - k), comb(N, d)) for k in range(0, d + 1) if comb(K, k) * comb(N - K, d - k)}
    new = {m: Fr(comb(6 * v, m) * 5 ** (6 * v - m), 6 ** (6 * v)) for m in range(6 * v + 1)}
    out = {}
    for k, p in keep.items():
        for m, q in new.items():
            out[k + m] = out.get(k + m, 0) + p * q
    return out


for n, v in ((1, 1), (5, 2), (30, 3), (30, 30), (60, 10)):
    law = dist_after(n, v)
    mean = sum(a_ * p for a_, p in law.items())
    var = sum((a_ - mean) ** 2 * p for a_, p in law.items())
    Ey = sum((Fr(a_, n) - 1) ** 2 * p for a_, p in law.items())
    check(f"n={n} v={v}: E[A]=2n-v", mean == 2 * n - v)
    check(f"n={n} v={v}: Var = 8v(n-v)/(6n-1)+5v/6", var == Fr(8 * v * (n - v), 6 * n - 1) + Fr(5 * v, 6))
    check(f"n={n} v={v}: E[y] formula", Ey == (1 - Fr(v, n)) ** 2 + var / n ** 2)
    check(f"n={n} v={v}: slope of y at E[A]", ((Fr(mean, n) - 1) ** 2 - 1) / Fr(6 * v, n) == -Fr(1, 3) + Fr(v, 6 * n))

# Brute force, both directions, n = 1, v = 1: 18 throws, window = the middle six.
tot = [Fr(0), Fr(0)]
wsum = Fr(0)
for bits in itertools.product((0, 1), repeat=18):
    if sum(bits[6:12]) != 2:
        continue
    k = sum(bits)
    p = 5 ** (18 - k)
    wsum += p
    tot[0] += p * sum(bits[12:18])
    tot[1] += p * sum(bits[0:6])
check("brute force forward E[A]=1", tot[0] / wsum == 1)
check("brute force backward E[A]=1", tot[1] / wsum == 1)

# One throw: n large, move the window by one.
down, up = Fr(1, 3) * Fr(5, 6), Fr(2, 3) * Fr(1, 6)
same = 1 - down - up
check(f"one throw: down {down}, up {up}, same {same}", (down, up, same) == (Fr(5, 18), Fr(1, 9), Fr(11, 18)))
for n in (10, 1000):
    y = lambda A: (Fr(A, n) - 1) ** 2
    slopes = [(y(2 * n + s) - 1) * n for s in (1, 0, -1)]
    check(f"one-throw slopes n={n}", slopes == [2 + Fr(1, n), 0, -2 + Fr(1, n)])
    mean = up * slopes[0] + down * slopes[2]
    check(f"one-throw mean slope n={n}", mean == -Fr(1, 3) + Fr(7, 18 * n))

n = 1000
lc = lambda a_, b_: math.lgamma(a_ + 1) - math.lgamma(b_ + 1) - math.lgamma(a_ - b_ + 1)
for v in (1, 10, 100):
    N, K, d = 6 * n, 2 * n, 6 * (n - v)
    keep = [(k, math.exp(lc(K, k) + lc(N - K, d - k) - lc(N, d))) for k in range(max(0, d - (N - K)), min(K, d) + 1)]
    new = [(m, math.exp(lc(6 * v, m) + m * math.log(1 / 6) + (6 * v - m) * math.log(5 / 6))) for m in range(6 * v + 1)]
    law = [0.0] * (6 * n + 1)
    for k, p in keep:
        if p > 1e-30:
            for m, q in new:
                law[k + m] += p * q
    pu, pd = sum(law[2 * n + 1:]), sum(law[:2 * n])
    mean = sum(a_ * p for a_, p in enumerate(law))
    var = sum((a_ - mean) ** 2 * p for a_, p in enumerate(law))
    Ey = sum((a_ / n - 1) ** 2 * p for a_, p in enumerate(law))
    print(f"     n=1000 v={v}: P(up)={pu:.4g} P(down)={pd:.4g} P(same)={law[2*n]:.4g} slope of E[y]={(Ey-1)/(6*v/n):.6f} sd(A)={var**.5:.3f}")
    check(f"n=1000 v={v}: total 1 and mean 2n-v", abs(sum(law) - 1) < 1e-9 and abs(mean - (2 * n - v)) < 1e-6)

# y = 1 means A = 2n or A = 0.
r0 = 6 * math.log(6 / 5)
kl = (1 / 3) * math.log(2) + (2 / 3) * math.log((2 / 3) / (5 / 6))
r2 = 6 * kl
print(f"     rates: A=0 {r0:.4f}, A=2n {r2:.4f}, difference {r0-r2:.4f}")
for n in (10, 100, 1000):
    l0 = 6 * n * math.log(5 / 6)
    l2 = math.lgamma(6 * n + 1) - math.lgamma(2 * n + 1) - math.lgamma(4 * n + 1) + 2 * n * math.log(1 / 6) + 4 * n * math.log(5 / 6)
    print(f"     n={n}: ln P(A=0)={l0:.2f}  ln P(A=2n)={l2:.2f}  P(A=2n)={math.exp(l2):.3g}")
check("rates 1.09 and 0.49", round(r0, 2) == 1.09 and round(r2, 2) == 0.49)
check("second exponent is -6n[..]", round(-6 * (math.log(2) / 3 + 2 / 3 * math.log(4 / 5)), 2) == -0.49)

# ---- 5. Dates ----
W = lambda y, m, d: dt.date(y, m, d).strftime("%A")
for label, y, m, d in (("Oxford degree", 1894, 8, 15), ("N1 dated", 1894, 10, 12), ("N1 issue", 1894, 10, 25),
                       ("N2 issue", 1894, 11, 22), ("N12 issue", 1895, 2, 28), ("N13 dated", 1895, 3, 6),
                       ("N14 dated", 1895, 4, 6), ("N13 issue", 1895, 4, 18), ("N16 issue", 1895, 5, 30),
                       ("N18 dated", 1895, 6, 20), ("N18 issue", 1895, 7, 4), ("N20 issue", 1895, 8, 1)):
    print(f"     {label}: {W(y, m, d)} {d}/{m}/{y}")
check("weeks N1 issue to N18 issue = 36", (dt.date(1895, 7, 4) - dt.date(1894, 10, 25)).days == 252)

# ---- 6. Worked exercise: n=100, v=10 ----
ex = dist_after(100, 10)
m = sum(a_ * p for a_, p in ex.items())
r1 = float(((Fr(m, 100) - 1) ** 2 - 1) / Fr(60, 100))
r2_ = float((sum((Fr(a_, 100) - 1) ** 2 * p for a_, p in ex.items()) - 1) / Fr(60, 100))
var = float(sum((a_ - m) ** 2 * p for a_, p in ex.items()))
print(f"     exercise: E[A]={m} ratio(31.130)={r1:.4f} Var={var:.2f} ratio(31.132)={r2_:.4f}")
check("exercise numbers", m == 190 and round(r1, 4) == -0.3167 and round(var, 2) == 20.35 and round(r2_, 4) == -0.3133)

print("PASS" if all(checks) else "FAIL")
