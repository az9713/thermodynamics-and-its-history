"""Numbers and algebra of section 33.1. Run: python -X utf8 ep331_cavity.py"""
import random
from datetime import date
from math import sin, cos, pi, sqrt

random.seed(1)

# Kirchhoff's age on 15 December 1859
born, day = date(1824, 3, 12), date(1859, 12, 15)
age = day.year - born.year - ((day.month, day.day) < (born.month, born.day))
assert age == 35

# 1859 two plates: (33.2)-(33.4), series against closed form
for _ in range(500):
    a, A, E = [random.uniform(0.05, 0.95) for _ in range(3)]
    k = (1 - A) * (1 - a)
    e = a * E / A                                    # (33.4)
    taken = sum((a * E + a * (1 - A) * e) * k**n for n in range(2000))
    assert abs(taken - e) < 1e-9                     # (33.3) holds by the series
    assert abs((1 - k - a * (1 - A)) - A) < 1e-12

# 1860 step 3: sin^4 identity, second derivative, alpha = 2/lambda
for _ in range(300):
    p, l = random.uniform(0.1, 5), random.uniform(0.3, 3)
    x, al = p / l, 2 / l
    assert abs(sin(x)**4 - (cos(4*x) - 4*cos(2*x) + 3) / 8) < 1e-12
    g = lambda q: sin(q / l)**4
    h = 1e-4
    d2 = (g(p+h) - 2*g(p) + g(p-h)) / h**2
    assert abs(d2 - (2 / l**2) * (cos(2*x) - cos(4*x))) < 1e-5
    assert abs(cos(4*p/l) - cos(2*p*al)) < 1e-12 and abs(cos(2*p/l) - cos(p*al)) < 1e-12
# h(alpha)=1/alpha obeys (33.10) and is not zero, but is unbounded at 0
for al in (0.01, 1.0, 7.0):
    assert abs(1/(al/2) - 2/al) < 1e-9
# substitution alpha -> alpha/2 in the cos(2 p alpha) integral, test function exp(-alpha)
def quad(f, a, b, n=20000):
    d = (b - a) / n
    return d * sum(f(a + (i + 0.5) * d) for i in range(n))
for p in (0.3, 1.7):
    lhs = quad(lambda t: pow(2.718281828459045, -t) * cos(2*p*t), 0, 40)
    rhs = 0.5 * quad(lambda t: pow(2.718281828459045, -t/2) * cos(p*t), 0, 80, 40000)
    assert abs(lhs - rhs) < 1e-5

# (33.16): a reciprocal reflecting wall gives E = A B, direction by direction
N = 12
th = [(i + 0.5) * (pi/2) / N for i in range(N)]
w = [2*pi*cos(t)*sin(t)*(pi/2)/N for t in th]       # cos(theta) dOmega
beta = [[0.0]*N for _ in range(N)]
for i in range(N):
    for j in range(i, N):
        beta[i][j] = beta[j][i] = random.uniform(0, 0.9/sum(w))
A = [1 - sum(beta[i][j]*w[j] for j in range(N)) for i in range(N)]   # absorbed
B = 2.7
for o in range(N):
    reflected = B * sum(beta[i][o]*w[i] for i in range(N))
    E = B - reflected
    assert 0 <= A[o] <= 1 and abs(E - A[o]*B) < 1e-12

# (33.17), (33.18)
full = quad(lambda t: 2*pi*sin(t), 0, pi)
half = quad(lambda t: 2*pi*cos(t)*sin(t), 0, pi/2)
assert abs(full - 4*pi) < 1e-6 and abs(half - pi) < 1e-6
c = 2.99792458e8
u = full * B / c
assert abs(half*B - c*u/4) < 1e-5

# sphere: chord angle and uniform view factor
def unit():
    while True:
        v = [random.uniform(-1, 1) for _ in range(3)]
        n = sqrt(sum(x*x for x in v))
        if 0.1 < n <= 1:
            return [x/n for x in v]
R = 1.7
for _ in range(500):
    n1, n2 = unit(), unit()
    d = [R*(b - a) for a, b in zip(n1, n2)]
    L = sqrt(sum(x*x for x in d))
    if L < 1e-3:
        continue
    c1 = -sum(x*y for x, y in zip(d, n1)) / L
    c2 = sum(x*y for x, y in zip(d, n2)) / L
    assert abs(c1 - L/(2*R)) < 1e-9 and abs(c2 - L/(2*R)) < 1e-9
    assert abs(c1*c2/(pi*L*L) - 1/(4*pi*R*R)) < 1e-9

# (33.19)
def P(al, s):
    return al / (al + s*(1 - al))
def P_series(al, s):
    return sum(al * ((1-al)*(1-s))**n for n in range(5000))
for al in (0.5, 0.1):
    assert abs(P(al, 0.01) - P_series(al, 0.01)) < 1e-12
assert round(P(0.5, 0.01), 3) == 0.990 and round(P(0.1, 0.01), 3) == 0.917
assert P(0.1, 1e-9) > 0.99999999 and P(0.0, 1e-9) == 0.0
print("P(0.5)=%.6f P(0.1)=%.6f age=%d" % (P(0.5, 0.01), P(0.1, 0.01), age))
# exercise 1, parts (c) and (d)
s_c = 0.1*0.01/(0.99*0.9)
A_d = 0.99*0.01/(1 - 0.99 + 0.99*0.01)
assert abs(P(0.1, s_c) - 0.99) < 1e-12 and round(s_c, 5) == 0.00112
assert abs(P(A_d, 0.01) - 0.99) < 1e-12 and round(A_d, 3) == 0.497
print("PASS")
