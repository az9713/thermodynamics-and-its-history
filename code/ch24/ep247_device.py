# Episode 24.7: the device of discrete energies (Boltzmann 1872, pp. 307 to 324).
# Run from the book root:  python -X utf8 -I code/ch24/ep247_device.py    (prints PASS on the last line)
# Needs: sympy (and its mpmath). Sections: 1 class form and the systems (36), (37); 2 sums and dE/dt;
# 3 random rates; 4 the bound (39); 5 the root of (42); 6 a run of (36); 7 the limit eps -> 0.
import math, random
from fractions import Fraction as Fr
import sympy as sp
import mpmath

random.seed(247)
R2, R3 = sp.sqrt(2), sp.sqrt(3)


# ---- 1. the class form: sqrt(q) du_q/dt = sum_c B_c s_q^c (u_k u_l - u_m u_n), class c = {k,l} -> {m,n}
def system(p, classes, B, u):
    """classes: list of ((k,l),(m,n)); B: list of rates; u: list of values (index q-1). Returns D_q = sqrt(q) du_q/dt."""
    D = [0] * p
    for ((k, l), (m, n)), b in zip(classes, B):
        assert k + l == m + n and sorted((k, l)) != sorted((m, n))
        net = b * (u[k - 1] * u[l - 1] - u[m - 1] * u[n - 1])      # forward rate minus backward rate
        for q, s in ((k, -1), (l, -1), (m, 1), (n, 1)):
            D[q - 1] += s * net
    return D


u1, u2, u3, u4 = sp.symbols('u1 u2 u3 u4', positive=True)
B13, B14, B24 = sp.symbols('B13 B14 B24', positive=True)       # B14 stands for B^{14}_{23} + B^{14}_{32}
# (36) as printed on p. 316: du1/dt = B(u2^2-u1u3); sqrt2 du2/dt = 2B(u1u3-u2^2); sqrt3 du3/dt = B(u2^2-u1u3)
p36 = [B13 * (u2**2 - u1 * u3), 2 * B13 * (u1 * u3 - u2**2), B13 * (u2**2 - u1 * u3)]
c36 = system(3, [((1, 3), (2, 2))], [B13], [u1, u2, u3])
assert [sp.simplify(a - b) for a, b in zip(p36, c36)] == [0, 0, 0]
# (37) as printed on p. 318 (the left sides are sqrt(q) du_q/dt)
p37 = [B13 * (u2**2 - u1 * u3) + B14 * (u2 * u3 - u1 * u4),
       2 * B13 * (u1 * u3 - u2**2) + B14 * (u1 * u4 - u2 * u3) + B24 * (u3**2 - u2 * u4),
       B13 * (u2**2 - u1 * u3) + B14 * (u1 * u4 - u2 * u3) + 2 * B24 * (u2 * u4 - u3**2),
       B14 * (u2 * u3 - u1 * u4) + B24 * (u3**2 - u2 * u4)]
c37 = system(4, [((1, 3), (2, 2)), ((1, 4), (2, 3)), ((2, 4), (3, 3))], [B13, B14, B24], [u1, u2, u3, u4])
assert [sp.simplify(a - b) for a, b in zip(p37, c37)] == [0, 0, 0, 0]
print("1 the class form reproduces (36) (p. 316) and (37) (p. 318) as printed (sympy, exact)")

# ---- 2. sums and dE/dt, exact, for p = 3 and p = 4
for name, D, us, wts in (("p=3", p36, [u1, u2, u3], [1, R2, R3]), ("p=4", p37, [u1, u2, u3, u4], [1, R2, R3, 2])):
    ks = range(1, len(us) + 1)
    assert sp.simplify(sum(D)) == 0                                       # d/dt sum sqrt(k) u_k = sum D_q
    assert sp.simplify(sum(k * d for k, d in zip(ks, D))) == 0            # d/dt sum k sqrt(k) u_k = sum k D_k
    E = sum(w * u * sp.log(u) for w, u in zip(wts, us))
    dE = sum(sp.diff(E, u) * d / w for u, d, w in zip(us, D, wts))        # du_q/dt = D_q / sqrt(q)
    # step (b) of the text: the terms with +1 vanish, dE/dt = sum log(u_q) D_q
    assert sp.simplify(sp.expand_log(dE - sum(sp.log(u) * d for u, d in zip(us, D)), force=True)) == 0
    if name == "p=3":
        printed = B13 * (u2**2 - u1 * u3) * sp.log(u1 * u3 / u2**2)                   # p. 317
    else:
        printed = (B13 * (u2**2 - u1 * u3) * sp.log(u1 * u3 / u2**2) + B24 * (u3**2 - u2 * u4) * sp.log(u2 * u4 / u3**2)
                   + B14 * (u2 * u3 - u1 * u4) * sp.log(u1 * u4 / (u2 * u3)))          # p. 318
    assert sp.simplify(sp.expand_log(dE - printed, force=True)) == 0
# the first line of dE/dt on p. 316 omits the factors sqrt(2), sqrt(3): (log u_k + 1) du_k/dt for E = sum sqrt(k) u_k log u_k
E3 = u1 * sp.log(u1) + R2 * u2 * sp.log(u2) + R3 * u3 * sp.log(u3)
assert sp.simplify(sp.diff(E3, u2) - R2 * (sp.log(u2) + 1)) == 0 and sp.simplify(sp.diff(E3, u2) - (sp.log(u2) + 1)) != 0
print("2 p=3 and p=4: both sums constant (exact); dE/dt equals the printed form (pp. 317, 318); print slip p. 316 line 1 confirmed")

# ---- 3. general p, random symmetric rates
def trial(p, rng):
    classes = []
    for k in range(1, p + 1):
        for l in range(k, p + 1):
            for m in range(1, p + 1):
                for n in range(m, p + 1):
                    if k + l == m + n and (k, l) < (m, n):
                        classes.append(((k, l), (m, n)))
    B = [rng.uniform(0, 1) for _ in classes]
    u = [rng.uniform(0.01, 2) for _ in range(p)]
    D = system(p, classes, B, u)
    N = sum(D)                                                     # d/dt of sum sqrt(k) u_k
    V = sum(k * d for k, d in enumerate(D, 1))                     # d/dt of sum k sqrt(k) u_k
    dE = sum(math.log(x) * d for x, d in zip(u, D))
    # dE/dt must equal -sum B_c (x-y)(log x - log y)
    formula = -sum(b * (u[k - 1] * u[l - 1] - u[m - 1] * u[n - 1]) * (math.log(u[k - 1] * u[l - 1]) - math.log(u[m - 1] * u[n - 1]))
                   for ((k, l), (m, n)), b in zip(classes, B))
    return len(classes), N, V, dE, formula

rng = random.Random(24)
out = []
for p in (3, 4, 5, 8):
    worst = [0.0, 0.0, 0.0, -1e9]
    for _ in range(200):
        nc, N, V, dE, f = trial(p, rng)
        assert abs(N) < 1e-9 and abs(V) < 1e-9 and dE <= 1e-12 and abs(dE - f) < 1e-9
        worst = [max(worst[0], abs(N)), max(worst[1], abs(V)), max(worst[2], abs(dE - f)), max(worst[3], dE)]
    out.append("p=%d (%d classes): max|N|=%.1e max|V|=%.1e max|dE-formula|=%.1e max dE/dt=%.3f" % (p, nc, worst[0], worst[1], worst[2], worst[3]))
print("3 200 trials each: " + "; ".join(out))

# ---- 4. the bound u log u >= -1/e (39)
u = sp.symbols('u', positive=True)
f = u * sp.log(u)
crit = sp.solve(sp.diff(f, u), u)
assert crit == [sp.exp(-1)] and sp.simplify(f.subs(u, sp.exp(-1)) + sp.exp(-1)) == 0 and sp.simplify(sp.diff(f, u, 2).subs(u, sp.exp(-1))) == sp.E
assert sp.limit(f, u, 0, '+') == 0
assert min(x * math.log(x) for x in [10**(-i / 50) for i in range(1, 1000)] + [i / 100 for i in range(1, 1000)]) >= -1 / math.e - 1e-15
for p in (3, 4, 10):
    bound = -sum(math.sqrt(k) for k in range(1, p + 1)) / math.e
    for _ in range(2000):
        us = [math.exp(rng.uniform(-8, 3)) for _ in range(p)]
        assert sum(math.sqrt(k) * x * math.log(x) for k, x in enumerate(us, 1)) >= bound - 1e-12
for p in (10, 100, 1000, 10000):                                   # footnote 8: the sum is of order p^(3/2)
    s = sum(math.sqrt(k) for k in range(1, p + 1))
    assert (2 / 3) * p**1.5 <= s <= (2 / 3) * ((p + 1)**1.5 - 1)
print("4 u log u >= -1/e (minimum at u = 1/e); E >= -(1+sqrt2+...+sqrt p)/e on 6000 random states; (2/3)p^1.5 <= sum sqrt k <= (2/3)((p+1)^1.5-1)")

# ---- 5. the root of (42)
def poly(p, kappa, g):
    return sum(math.sqrt(k) * (k - kappa) * g**(k - 1) for k in range(1, p + 1))

for p in (3, 4, 6, 9):
    for kap in (Fr(11, 10), Fr(3, 2), Fr(2), Fr(5, 2), Fr(p) - Fr(1, 5)):
        if not (1 < kap < p):
            continue
        signs = [(k - kap) > 0 for k in range(1, p + 1) if k != kap]         # exact signs with Fractions
        assert sum(1 for a, b in zip(signs, signs[1:]) if a != b) == 1       # one change of sign
        kf = float(kap); j = math.ceil(kf) - 1                              # j < kappa <= j+1
        h = lambda g: poly(p, kf, g) / g**j                                   # h = P / gamma^j
        grid = [10**(i / 100) for i in range(-600, 601)]
        vals = [h(g) for g in grid]
        assert all(b > a for a, b in zip(vals, vals[1:]))                    # h strictly increasing: at most one positive root
        assert poly(p, kf, 1e-9) < 0 < poly(p, kf, 1e9)                      # P(0+) = c_1 < 0, P(+inf) > 0: one root exists
        lo, hi = 1e-9, 1e9
        for _ in range(300):
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if poly(p, kf, mid) < 0 else (lo, mid)
        g0 = lo
        # round trip: u_k = g^(k-1) u_1 with sum sqrt(k) u_k = a gives sum k sqrt(k) u_k = kappa a
        a = 1.0; u1v = a / sum(math.sqrt(k) * g0**(k - 1) for k in range(1, p + 1))
        bE = sum(k * math.sqrt(k) * u1v * g0**(k - 1) for k in range(1, p + 1))
        assert abs(bE - kf * a) < 1e-8 * p
# derivative of h: sum c_k (k-1-j) g^(k-2-j) has every term >= 0 (checked on the exact signs)
for p in (3, 4, 6, 9):
    for kap in (Fr(3, 2), Fr(5, 2), Fr(2), Fr(p) - Fr(1, 3)):
        if not (1 < kap < p):
            continue
        j = math.ceil(kap) - 1
        for k in range(1, p + 1):
            ck = k - kap                                                       # sign of c_k (the factor sqrt k > 0)
            assert ck * (k - 1 - j) >= 0
        assert any((k - kap) * (k - 1 - j) > 0 for k in range(1, p + 1))
print("5 (42): one change of sign of sqrt(k)(k-kappa); h = P/gamma^j strictly increasing; exactly one positive root; round trip a, b/eps for p=3,4,6,9")

# ---- 6. a run of (36), RK4
def rhs(v, B=1.0):
    n = B * (v[0] * v[2] - v[1]**2)
    return [-n, 2 * n / R2f, -n / R3f]
R2f, R3f = math.sqrt(2), math.sqrt(3)
def rk4(v, h):
    k1 = rhs(v); k2 = rhs([a + h / 2 * b for a, b in zip(v, k1)]); k3 = rhs([a + h / 2 * b for a, b in zip(v, k2)]); k4 = rhs([a + h * b for a, b in zip(v, k3)])
    return [a + h / 6 * (p1 + 2 * p2 + 2 * p3 + p4) for a, p1, p2, p3, p4 in zip(v, k1, k2, k3, k4)]
Ef = lambda v: v[0] * math.log(v[0]) + R2f * v[1] * math.log(v[1]) + R3f * v[2] * math.log(v[2])
v = [0.1, 0.9, 0.9]
n0 = v[0] + R2f * v[1] + R3f * v[2]; V0 = v[0] + 2 * R2f * v[1] + 3 * R3f * v[2]
E0 = Ef(v); Es = [E0]
for _ in range(4000):
    v = rk4(v, 0.01); Es.append(Ef(v))
assert all(b <= a + 1e-12 for a, b in zip(Es, Es[1:]))
assert abs(v[0] + R2f * v[1] + R3f * v[2] - n0) < 1e-10 and abs(v[0] + 2 * R2f * v[1] + 3 * R3f * v[2] - V0) < 1e-10
assert abs(v[2] - v[1]**2 / v[0]) < 1e-6                                # (38): u3 = u2^2/u1
print("6 (36) with B=1 from u=(0.1, 0.9, 0.9), RK4, step 0.01, 4000 steps: E %.5f -> %.5f; number sum %.6f, vis viva sum %.6f kept; end u=(%.5f, %.5f, %.5f), u3-u2^2/u1=%.1e"
      % (E0, Es[-1], n0, V0, v[0], v[1], v[2], v[2] - v[1]**2 / v[0]))

# ---- 7. the limit eps -> 0
C, h = 1.7, 0.9
a_ex = 0.5 * math.sqrt(math.pi / h**3) * C
b_ex = 3 * a_ex / (2 * h)
assert sp.gamma(sp.Rational(5, 2)) == 3 * sp.sqrt(sp.pi) / 4 and sp.gamma(sp.Rational(3, 2)) == sp.sqrt(sp.pi) / 2
s, hs = sp.symbols('s hs', positive=True)
assert sp.simplify(sp.integrate(sp.sqrt(s) * sp.exp(-hs * s), (s, 0, sp.oo)) - sp.sqrt(sp.pi) / (2 * hs**sp.Rational(3, 2))) == 0
assert sp.simplify(sp.integrate(s**sp.Rational(3, 2) * sp.exp(-hs * s), (s, 0, sp.oo)) - 3 * sp.sqrt(sp.pi) / (4 * hs**sp.Rational(5, 2))) == 0
limit = a_ex * math.log(C) - b_ex * h
assert abs(limit - a_ex * (math.log(C) - 1.5)) < 1e-12 and abs(b_ex - 3 * a_ex / (2 * h)) < 1e-15
# E1 on the stationary state equals E' = (b/eps) log g + a log(u1/(g eps^1.5)), exactly (random g, u1, p)
for _ in range(50):
    p = rng.randint(3, 12); eps = rng.uniform(0.05, 1); g = rng.uniform(0.2, 3); u1v = rng.uniform(0.1, 2)
    uk = [u1v * g**(k - 1) for k in range(1, p + 1)]
    a_ = sum(math.sqrt(k) * x for k, x in enumerate(uk, 1)); bE = sum(k * math.sqrt(k) * x for k, x in enumerate(uk, 1))   # bE = b/eps
    E1 = sum(math.sqrt(k) * x * math.log(x / eps**1.5) for k, x in enumerate(uk, 1))
    Ep = bE * math.log(g) + a_ * math.log(u1v / (g * eps**1.5))
    assert abs(E1 - Ep) < 1e-10 * (1 + abs(E1))
errs, ratios, sa, lead = [], [], [], []
zeta = float(mpmath.zeta(-0.5))
for eps in (0.4, 0.2, 0.1, 0.05, 0.025):
    P = int(40 / (h * eps)); S = 0.0; Sa = 0.0
    for k in range(1, P + 1):
        uk = eps**1.5 * C * math.exp(-h * k * eps)
        S += math.sqrt(k) * uk * math.log(uk / eps**1.5); Sa += math.sqrt(k) * uk
    errs.append(abs(S - limit)); sa.append((Sa - a_ex) / (C * eps**1.5)); lead.append((S - limit) / (zeta * C * eps**1.5 * math.log(C)))
assert [round(e, 4) for e in errs] == [0.0409, 0.0157, 0.0057, 0.0021, 0.0007], errs
ratios = [x / y for x, y in zip(errs, errs[1:])]
assert all(2.4 < r < 3.2 for r in ratios)                                  # about 2^1.5 = 2.83
assert abs(lead[-1] - 1) < 0.02 and all(b > a for a, b in zip(lead, lead[1:]))   # (E1 - limit) / (zeta(-1/2) C eps^1.5 log C) -> 1
assert abs(sa[-1] / zeta - 1) < 0.05                                        # (sum - integral) / (C eps^1.5) -> zeta(-1/2) = -0.2079
print("7 limit E1 -> a log C - b h = a (log C - 3/2) = %.6f for C=1.7, h=0.9 (a=%.6f, b=%.6f); errors for eps=0.4,0.2,0.1,0.05,0.025: %s"
      % (limit, a_ex, b_ex, ", ".join("%.4f" % e for e in errs)))
print("  ratios of successive errors: %s (2^1.5 = 2.83); (sum-integral)/(C eps^1.5) at eps=0.025: %.4f, zeta(-1/2) = %.4f"
      % (", ".join("%.2f" % r for r in ratios), sa[-1], zeta))
print("  (E1 - limit) / (zeta(-1/2) C eps^1.5 log C) for eps = 0.4 ... 0.025: %s" % ", ".join("%.3f" % x for x in lead))
# the print's (43) read literally: u_1 = eps^1.5 C, so u_k = eps^1.5 C exp(-h (k-1) eps); the amplitude is larger by exp(h eps) -> 1
errs2 = []
for eps in (0.4, 0.2, 0.1, 0.05, 0.025):
    P = int(40 / (h * eps)); S = 0.0
    for k in range(1, P + 1):
        uk = eps**1.5 * C * math.exp(-h * (k - 1) * eps)
        S += math.sqrt(k) * uk * math.log(uk / eps**1.5)
    errs2.append(abs(S - limit))
assert [round(e, 4) for e in errs2] == [0.0667, 0.0175, 0.0053, 0.0020, 0.0009], errs2
assert all(b < a for a, b in zip(errs2, errs2[1:]))
print("  (43) read literally (u_1 = eps^1.5 C): errors %s; the same limit" % ", ".join("%.4f" % e for e in errs2))
print("  the passage assumes: f continuous (Riemann sum), p eps -> infinity (tail), the B converge to the kernel, the limits eps -> 0 and tau -> 0 commute; the print (p. 322) says it does not discuss the last")
print("PASS")
