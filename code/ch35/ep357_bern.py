"""Numbers and identities of section 35.7 (Einstein 1902). Standard library only."""
import math
from datetime import date

def close(a, b, tol=1e-6):
    assert abs(a - b) <= tol * max(1.0, abs(b)), (a, b)

def simpson(f, a, b, n=4000):
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += f(a + i * h) * (4 if i % 2 else 2)
    return s * h / 3

# life: ages and marks
assert date(1895, 10, 1).year - 1879 - 0 == 16
assert (date(1902, 6, 26) - date(1879, 3, 14)).days // 365 == 23
for total, mean in [(54, 4.91), (57.5, 5.23), (60, 5.45), (56.5, 5.14), (44, 4.00)]:
    assert round(total / 11 + 1e-9, 2) == mean, (total, mean)
assert 10 + 10 + 11 + 5 + 18 == 54

# bath error: exact ratio omega(E-eps)/omega(E) = (1-1/a)^a at beta*eps = 1
for n, printed, digits in [(10, 0.3164, 4), (1000, 0.36751, 5), (100000, 0.367876, 6)]:
    a = n / 2 - 1
    v = math.exp(a * math.log1p(-1 / a))
    assert round(v, digits) == printed, (n, v)
assert round(math.exp(-1), 6) == 0.367879
a = 1e6
close(a * (math.log1p(-1 / a) + 1 / a) * 2 * a, -1, 1e-5)   # leading term -(beta eps)^2/(2a)

# h = omega'/2 omega and kappa T = x/(n-2) for n squares
for n in (3, 6, 10, 1000):
    x, d = 2.7, 1e-6
    w = lambda y: y ** (n / 2 - 1)
    h = (w(x + d) - w(x - d)) / (2 * d) / (2 * w(x))
    close(1 / (4 * h), x / (n - 2), 1e-6)
assert round(1000 / 998, 3) == 1.002

# lemma: shell volume of a sphere in n variables scales as alpha^(n-2)
def shell(n, y, dy):
    V = lambda r2: math.pi ** (n / 2) / math.gamma(n / 2 + 1) * r2 ** (n / 2)
    return V(y + dy) - V(y)
for n in (1, 2, 3, 7):
    for al in (0.5, 2.0):
        y, dy = 3.0, 1e-7
        close(shell(n, y, dy), al ** (n - 2) * shell(n, y / al ** 2, dy), 1e-5)
assert shell(3, 2.0, 1e-7) > shell(3, 1.0, 1e-7)
assert shell(1, 2.0, 1e-7) < shell(1, 1.0, 1e-7)          # n <= 2 does not increase
# with 0 < alpha < 1 and n > 2 the ratio z(y)/z(y/alpha^2) is below 1
assert shell(3, 1.0, 1e-7) / shell(3, 1.0 / 0.25, 1e-7) < 1

# omega(E) formula for one coordinate block check: n=3, V=0 on a box of volume 1, M=1
n = 3
cn = (2 * math.pi) ** (n / 2) / math.gamma(n / 2 + 1)
E = 1.7
VE = cn * E ** (n / 2)                       # volume of p^2/2 < E
close(VE, 4 / 3 * math.pi * (2 * E) ** 1.5)
close(cn * n / 2 * E ** (n / 2 - 1), (4 / 3 * math.pi * 2 ** 1.5) * 1.5 * E ** 0.5)

# two baths: mean, mode, standard deviation; h equal at the mode
for a1, a2, mode, sd, rd in [(3, 9, 0.2, 0.120, 3), (3000, 9000, 0.249958, 0.0040, 4)]:
    mean = a1 / (a1 + a2)
    close(mean, 0.25)
    mo = (a1 - 1) / (a1 + a2 - 2)
    assert round(mo, 6) == mode
    s = math.sqrt(a1 * a2 / ((a1 + a2) ** 2 * (a1 + a2 + 1)))
    assert round(s, rd) == sd, s
    close((a1 - 1) / (2 * mo), (a2 - 1) / (2 * (1 - mo)))

# equipartition: with the factor 1/2 the mean is 1/(4h); printed exponent gives 1/(8h)
h, al = 0.8, 1.9
def mean_half(c):
    w = lambda r: math.exp(-2 * h * c * al * r * r)
    f = lambda r: al * r * r / 2 * w(r)
    return simpson(f, -8, 8) / simpson(w, -8, 8)
close(mean_half(0.5), 1 / (4 * h))
close(mean_half(1.0), 1 / (8 * h))

# beta dQ = d(ln Z + beta U) for H = p^2/2 + a q^4/4, by quadrature
def lnZU(beta, a):
    Lq = (80 / (beta * a)) ** 0.25
    Lp = math.sqrt(80 / beta)
    wq = lambda q: math.exp(-beta * a * q ** 4 / 4)
    wp = lambda p: math.exp(-beta * p * p / 2)
    zq, zp = simpson(wq, -Lq, Lq), simpson(wp, -Lp, Lp)
    U = simpson(lambda q: a * q ** 4 / 4 * wq(q), -Lq, Lq) / zq + \
        simpson(lambda p: p * p / 2 * wp(p), -Lp, Lp) / zp
    da = simpson(lambda q: q ** 4 / 4 * wq(q), -Lq, Lq) / zq
    return math.log(zq * zp), U, da

beta, a = 1.3, 0.7
db, dA = 1e-5, 2e-5
Z0, U0, F0 = lnZU(beta - db / 2, a - dA / 2)
Z1, U1, F1 = lnZU(beta + db / 2, a + dA / 2)
_, _, Fm = lnZU(beta, a)
lhs = (Z1 + (beta + db / 2) * U1) - (Z0 + (beta - db / 2) * U0)
rhs = beta * ((U1 - U0) - Fm * dA)
close(lhs, rhs, 1e-7)

# entropy condition: with E* = E + E0, int exp(-2h(E+E0)) = N gives E0 = ln(Z/N)/(2h)
kappa, h, Z, N = 0.5, 0.9, 3.3, 10.0
T = 1 / (4 * kappa * h)
E0 = math.log(Z / N) / (2 * h)
close(math.exp(-2 * h * E0) * Z, N)
close(E0 / T, 2 * kappa * math.log(Z / N))

# two oscillators: on the whole shell the kinetic energy of one of them has the mean E/4, not E/2
import random
rng = random.Random(4)
tot, N = 0.0, 200000
for _ in range(N):
    z = [rng.gauss(0, 1) for _ in range(4)]          # uniform on the sphere sum z^2 = E = 1
    tot += z[0] ** 2 / sum(v * v for v in z)
close(tot / N, 0.25, 1e-2)

print("PASS")
