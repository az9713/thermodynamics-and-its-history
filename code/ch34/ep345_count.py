"""Section 34.5: every number of the text. Ends with PASS."""
from math import comb, lgamma, log, exp, pi, sqrt
from itertools import product

ok = True
def check(name, cond):
    global ok
    if not cond:
        ok = False
        print("FAIL", name)

def sig(x):
    return (1 + x) * log(1 + x) - x * log(x)

def lnJ(N, P):
    return lgamma(N + P) - lgamma(N) - lgamma(P + 1)

def lnshort(N, P):
    return (N + P) * log(N + P) - N * log(N) - P * log(P)

# 3 resonators, 4 elements
words = [w for w in product(range(5), repeat=3) if sum(w) == 4]
rows = {}
for w in words:
    r = tuple(sorted(w, reverse=True))
    rows[r] = rows.get(r, 0) + 1
check("15", len(words) == 15 == comb(6, 2))
check("rows", rows == {(4, 0, 0): 3, (3, 1, 0): 6, (2, 2, 0): 3, (2, 1, 1): 3})
print("rows", rows, "ln6, ln15, ratio", round(log(6), 3), round(log(15), 3), round(log(6) / log(15), 3))

# 10 resonators, 100 elements
table = [7, 38, 11, 0, 9, 2, 20, 4, 4, 5]
check("table", len(table) == 10 and sum(table) == 100)
J = comb(109, 100)
print("J(10,100)", J, "labelled N^P = 10^100")
short = 110**110 // (10**10 * 100**100)
print("short/J", short / J, "ln J", lnJ(10, 100), "ln short", lnshort(10, 100))
check("83.8", abs(short / J - 83.8) < 0.05)
e1000 = lnshort(1000, 3000) / lnJ(1000, 3000) - 1
print("rel err of log, N=1000 P=3000", e1000)
check("0.25pc", abs(e1000 - 0.0025) < 0.0002)

# sandwich: short/(N+P+1) <= C(N+P,P) <= short, exact integers
for N in range(1, 25):
    for P in range(1, 25):
        C = comb(N + P, P)
        a, b = (N + P) ** (N + P), N**N * P**P
        check("upper", C * b <= a)
        check("lower", a <= (N + P + 1) * C * b)
        check("factor", comb(N + P - 1, P) * (N + P) == N * C)
        t = [comb(N + P, i) * N**i * P ** (N + P - i) for i in range(N + P + 1)]
        check("largest term", max(t) == t[N])
        check("discrete slope", comb(N + P, P + 1) * (P + 1) == comb(N + P - 1, P) * (N + P))

# limit per resonator, x = 10
print("sigma(10)", sig(10))
for N in (10, 100, 1000, 10**4, 10**6):
    print(" N", N, "lnJ/N", round(lnJ(N, 10 * N) / N, 4), "short/N", round(lnshort(N, 10 * N) / N, 4))
check("conv", abs(lnJ(10**6, 10**7) / 10**6 - sig(10)) < 1e-4)

# largest row: maximize N!/prod w_j!  (dynamic programme over levels)
def largest_row(N, P):
    best = {(0, 0): 0.0}           # (resonators placed, elements placed) -> -sum ln w!
    for j in range(P + 1):
        new = {}
        for (n, s), v in best.items():
            wmax = N - n if j == 0 else min(N - n, (P - s) // j)
            for w in range(wmax + 1):
                key = (n + w, s + w * j)
                val = v - lgamma(w + 1)
                if val > new.get(key, -1e300):
                    new[key] = val
        best = new
    return lgamma(N + 1) + best[(N, P)]

def partitions(P, parts):
    f = [1] + [0] * P
    for m in range(1, parts + 1):   # conjugate: parts of size <= parts
        for s in range(m, P + 1):
            f[s] += f[s - m]
    return f[P]

for N, P in ((3, 4), (10, 100), (30, 300)):
    lm, lj, nr = largest_row(N, P), lnJ(N, P), partitions(P, N)
    print("N P", N, P, "lnM", round(lm, 3), "lnJ", round(lj, 3), "ratio", round(lm / lj, 3), "rows", nr)
    check("sandwich rows", lj - log(nr) - 1e-9 <= lm <= lj + 1e-9)
    check("row bound", log(nr) <= pi * sqrt(2 * P / 3))
check("M34", abs(largest_row(3, 4) - log(6)) < 1e-9)
for P in (1, 10, 100, 1000):
    check("p(P) bound", log(partitions(P, P)) <= pi * sqrt(2 * P / 3))
print("p(100)", partitions(100, 100), "bound", exp(pi * sqrt(200 / 3)))

# maximum over two classes, nu2 = 2 nu1, whole numbers
N1 = N2 = 1000
E0 = 5000                           # in units of h nu1
P1 = max(range(0, E0 + 1, 2), key=lambda p: lnJ(N1, p) + lnJ(N2, (E0 - p) // 2))
lo, hi = 1e-6, 50.0                 # lambda * h nu1
for _ in range(200):
    m = (lo + hi) / 2
    E = N1 / (exp(m) - 1) + 2 * N2 / (exp(2 * m) - 1)
    lo, hi = (m, hi) if E > E0 else (lo, m)
c1 = N1 / (exp(lo) - 1)
print("two classes: whole", P1, (E0 - P1) // 2, "continuous", c1, (E0 - c1) / 2, "lambda eps1", lo)
check("two classes", abs(P1 - c1) < 3)

# distribution of one resonator
def p(n, N, P):
    return comb(N + P - n - 2, N - 2) / comb(N + P - 1, N - 1)
for N, P in ((3, 4), (10, 100), (1000, 10000)):
    d = [p(n, N, P) for n in range(P + 1)]
    check("norm", abs(sum(d) - 1) < 1e-9)
    check("mean", abs(sum(n * q for n, q in enumerate(d)) - P / N) < 1e-9)
    print("N", N, "p0", d[0], "p1/p0", d[1] / d[0])
print("p(n) N=3 P=4", [p(n, 3, 4) for n in range(5)])
x = 10
geo = [x**n / (1 + x) ** (n + 1) for n in range(2000)]
check("geo entropy", abs(-sum(q * log(q) for q in geo if q > 0) - sig(x)) < 1e-6)
print("geo p0", geo[0], "ratio", x / (1 + x))

# numbers with the printed h and k
h, k, c = 6.55e-27, 1.346e-16, 3e10
nu = c / 51.2e-4
eps = h * nu
th = eps / (k * log(1.1))
print("51.2 mu: nu", nu, "eps", eps, "theta for x=10", th, "k theta/eps", 1 / log(1.1))
nu2 = c / 0.5e-4
y = h * nu2 / (k * 1000)
print("0.5 mu, 1000: eps", h * nu2, "eps/k theta", y, "x", 1 / (exp(y) - 1), "1/x", exp(y) - 1)

# repair pass: q = x/(1+x); the largest division against the sum over all divisions
qq = x / (1 + x)
check("ratio q", all(abs(geo[n + 1] / geo[n] - qq) < 1e-12 for n in range(50)))
check("row w0 q^j has mean x", abs(qq / (1 - qq) - x) < 1e-12)
for N in (10, 40, 120):
    for m in (2, 3):
        # classes i = 1..m of N resonators, element i units, total 5N units
        ways = {0: 1}
        best = {0: 1}
        nd = {0: 1}
        for i in range(1, m + 1):
            w2, b2, n2 = {}, {}, {}
            for used in ways:
                for P in range((5 * N - used) // i + 1):
                    e = used + P * i
                    J = comb(N + P - 1, P)
                    w2[e] = w2.get(e, 0) + ways[used] * J
                    b2[e] = max(b2.get(e, 0), best[used] * J)
                    n2[e] = n2.get(e, 0) + nd[used]
            ways, best, nd = w2, b2, n2
        E = 5 * N
        check("sum between largest and number times largest", best[E] <= ways[E] <= nd[E] * best[E])
        check("number of divisions", nd[E] <= (5 * N + 1) ** (m - 1))
        print("divisions m", m, "N", N, "(ln total - ln largest)/N", (log(ways[E]) - log(best[E])) / N)
print("PASS" if ok else "FAILED")
