# Smallest cases for the H-theorem (task htheorem). Run: python -X utf8 -I htheorem_discrete.py
# (a) three energies, one collision type; (c) the discrete device of Boltzmann 1872 (pp. 312-323).
import random, math
import sympy as sp
from fractions import Fraction as Fr

# ---- (a) occupation numbers f1,f2,f3 at energies 1,2,3; collision (1,3) <-> (2,2), sum 4 conserved
f1, f2, f3, K = sp.symbols('f1 f2 f3 K', positive=True)
net = K * (f1 * f3 - f2**2)               # forward rate minus backward rate
df = [-net, 2 * net, -net]                # (1,3)->(2,2) removes one of 1 and one of 3, adds two of 2
assert sp.simplify(sum(df)) == 0                                  # number kept
assert sp.simplify(1*df[0] + 2*df[1] + 3*df[2]) == 0              # energy sum kept
E = sum(f * sp.log(f) for f in (f1, f2, f3))
dE = sum(sp.diff(E, f) * d for f, d in zip((f1, f2, f3), df))
target = -K * (f1 * f3 - f2**2) * (sp.log(f1 * f3) - sp.log(f2**2))
assert sp.simplify(sp.expand_log(dE - target, force=True)) == 0   # dE/dt = -K (x-y)(log x - log y)
x, y, t = sp.symbols('x y t', positive=True)
# (x-y)(log x - log y) >= 0: log x - log y = integral of 1/t from y to x = (x-y)/xi, xi between y and x
assert sp.simplify(sp.integrate(1 / t, (t, y, x)) - (sp.log(x) - sp.log(y))) == 0
for _ in range(20000):
    a, b = random.uniform(1e-6, 1e3), random.uniform(1e-6, 1e3)
    assert (a - b) * (math.log(a) - math.log(b)) >= 0
# stationary state: f1 f3 = f2^2 -> f_k = f1 g^(k-1); mean energy (1+2g+3g^2)/(1+g+g^2) rises with g from 1 to 3
m = lambda g: (1 + 2*g + 3*g*g) / (1 + g + g*g)
gs = [i / 100 for i in range(1, 2000)]
assert all(m(a) < m(b) for a, b in zip(gs, gs[1:])) and m(1e-9) < 1.0001 and m(1e9) > 2.999
# trajectory with RK4: E falls monotonically to the stationary state with the same N and energy sum
def rhs(v, k=1.0):
    n = k * (v[0] * v[2] - v[1]**2)
    return [-n, 2 * n, -n]
def rk4(v, h):
    k1 = rhs(v); k2 = rhs([a + h/2*b for a, b in zip(v, k1)])
    k3 = rhs([a + h/2*b for a, b in zip(v, k2)]); k4 = rhs([a + h*b for a, b in zip(v, k3)])
    return [a + h/6*(p + 2*q + 2*r + s) for a, p, q, r, s in zip(v, k1, k2, k3, k4)]
v = [0.7, 0.05, 0.25]; N0 = sum(v); U0 = v[0] + 2*v[1] + 3*v[2]
Es = []
for _ in range(4000):
    Es.append(sum(a * math.log(a) for a in v)); v = rk4(v, 0.01)
assert all(b <= a + 1e-12 for a, b in zip(Es, Es[1:]))
assert abs(sum(v) - N0) < 1e-9 and abs(v[0] + 2*v[1] + 3*v[2] - U0) < 1e-9
assert abs(v[0] * v[2] - v[1]**2) < 1e-6
print("(a) 3 levels: number and energy sum kept; dE/dt = -K(x-y)(log x - log y) <= 0; E falls from %.5f to %.5f; stationary f1 f3 = f2^2" % (Es[0], Es[-1]))

# ---- (c) the print's device: u_k, E1 = sum sqrt(k) u_k log(u_k/eps^(3/2)); p = 3 system (36) exact check
u1, u2, u3, B = sp.symbols('u1 u2 u3 B', positive=True)
d1 = B * (u2**2 - u1*u3); d2 = 2*B*(u1*u3 - u2**2) / sp.sqrt(2); d3 = B * (u2**2 - u1*u3) / sp.sqrt(3)
assert sp.simplify(d1 + sp.sqrt(2)*d2 + sp.sqrt(3)*d3) == 0                                   # number sum sqrt(k) u_k
assert sp.simplify(1*d1 + 2*sp.sqrt(2)*d2 + 3*sp.sqrt(3)*d3) == 0                             # vis viva sum k sqrt(k) u_k
E3 = u1*sp.log(u1) + sp.sqrt(2)*u2*sp.log(u2) + sp.sqrt(3)*u3*sp.log(u3)
dE3 = sp.diff(E3, u1)*d1 + sp.diff(E3, u2)*d2 + sp.diff(E3, u3)*d3
printed = B * (u2**2 - u1*u3) * sp.log(u1*u3 / u2**2)                                         # print p. 317
assert sp.simplify(sp.expand_log(dE3 - printed, force=True)) == 0
# p = 4 system (37): dE/dt as printed (p. 318), with B13_22 = a, B14 = b (sum of both), B24_33 = c
a_, b_, c_ = sp.symbols('a b c', positive=True); u4 = sp.symbols('u4', positive=True)
e1 = a_*(u2**2-u1*u3) + b_*(u2*u3-u1*u4)
e2 = (2*a_*(u1*u3-u2**2) + b_*(u1*u4-u2*u3) + c_*(u3**2-u2*u4)) / sp.sqrt(2)
e3 = (a_*(u2**2-u1*u3) + b_*(u1*u4-u2*u3) + 2*c_*(u2*u4-u3**2)) / sp.sqrt(3)
e4 = (b_*(u2*u3-u1*u4) + c_*(u3**2-u2*u4)) / 2
uu = [u1, u2, u3, u4]; dd = [e1, e2, e3, e4]; wk = [sp.sqrt(k) for k in (1, 2, 3, 4)]
assert sp.simplify(sum(w*d for w, d in zip(wk, dd))) == 0
assert sp.simplify(sum(k*w*d for k, w, d in zip((1, 2, 3, 4), wk, dd))) == 0
E4 = sum(w*u*sp.log(u) for w, u in zip(wk, uu))
dE4 = sum(sp.diff(E4, u)*d for u, d in zip(uu, dd))
pr4 = a_*(u2**2-u1*u3)*sp.log(u1*u3/u2**2) + c_*(u3**2-u2*u4)*sp.log(u2*u4/u3**2) + b_*(u2*u3-u1*u4)*sp.log(u1*u4/(u2*u3))
assert sp.simplify(sp.expand_log(dE4 - pr4, force=True)) == 0
# general p: random symmetric rates for every collision (k,l)->(m,n), k+l=m+n; E1 falls, number and vis viva kept
def general(p, trials=200):
    pairs = [(k, l) for k in range(1, p+1) for l in range(k, p+1)]
    for _ in range(trials):
        u = [random.uniform(0.01, 2) for _ in range(p)]
        rate = {}
        for (k, l) in pairs:
            for (m, n) in pairs:
                if k + l == m + n and (k, l) < (m, n):
                    rate[((k, l), (m, n))] = random.uniform(0, 1)
        du = [0.0]*p
        for ((k, l), (m, n)), r in rate.items():
            net = r * (u[k-1]*u[l-1] - u[m-1]*u[n-1])
            for q, s in ((k, -1), (l, -1), (m, 1), (n, 1)):
                du[q-1] += s * net / math.sqrt(q)
        N = sum(math.sqrt(k+1)*d for k, d in enumerate(du)); V = sum((k+1)*math.sqrt(k+1)*d for k, d in enumerate(du))
        dEdt = sum(math.sqrt(k+1)*d*(math.log(u[k]) + 1) for k, d in enumerate(du))
        assert abs(N) < 1e-9 and abs(V) < 1e-9 and dEdt <= 1e-12, (N, V, dEdt)
for p in (3, 4, 5, 8):
    general(p)
print("(c) p=3 and p=4 systems of the print: number, vis viva kept; dE/dt equals the printed form; p=3,4,5,8 random rates: dE/dt <= 0")

# stationary state is unique: sum sqrt(k)(k - kappa) g^(k-1) has one sign change (Descartes) for 1 < kappa < p
for p in (3, 4, 6):
    for kappa in (1.2, 1.9, 2.5, p - 0.2):
        if not (1 < kappa < p): continue
        c = [math.sqrt(k)*(k - kappa) for k in range(1, p+1)]
        s = [x > 0 for x in c if x != 0]
        assert sum(1 for a, b in zip(s, s[1:]) if a != b) == 1

# limit eps -> 0: E1 = sum sqrt(k) u_k log(u_k/eps^1.5) with u_k = eps^1.5 C exp(-h k eps) -> a log C - b h
C, h = 1.7, 0.9
a_exact = 0.5 * math.sqrt(math.pi / h**3) * C
b_exact = 3 * a_exact / (2 * h)
assert abs(sp.integrate(sp.sqrt(sp.Symbol('s', positive=True)) * sp.exp(-sp.Symbol('s', positive=True)), (sp.Symbol('s', positive=True), 0, sp.oo)) - sp.sqrt(sp.pi)/2) < 1e-12
assert sp.gamma(sp.Rational(5, 2)) == 3*sp.sqrt(sp.pi)/4
limit = a_exact * math.log(C) - b_exact * h
assert abs(limit - 0.5 * math.sqrt(math.pi / h**3) * C * (math.log(C) - 1.5)) < 1e-12
errs = []
for eps in (0.4, 0.2, 0.1, 0.05, 0.025):
    P = int(40 / (h * eps)); S = 0.0
    for k in range(1, P+1):
        uk = eps**1.5 * C * math.exp(-h*k*eps)
        S += math.sqrt(k) * uk * math.log(uk / eps**1.5)
    errs.append(abs(S - limit))
assert all(b < a for a, b in zip(errs, errs[1:])) and errs[-1] < 0.05
print("(c) limit: E1(eps) -> a log C - b h = %.6f; errors for eps = 0.4 ... 0.025: %s" % (limit, ", ".join("%.4f" % e for e in errs)))
print("    the passage assumes: f continuous (Riemann sum), p*eps -> infinity (tail), collision coefficients B converge to the kernel, the limits eps -> 0 and tau -> 0 commute (the print p. 322 says it does not discuss this)")

# E* of Boltzmann p. 367: -N log[V (4 pi T/3m)^(3/2)] - 3N/2 with <v^2> = 2T/m; and E* - E = -N log N
m_, T_, V_, N_ = sp.symbols('m T V N', positive=True)
u, v_, w_ = sp.symbols('u v w', real=True)
fs = sp.exp(-3*m_/(4*T_) * (u**2 + v_**2 + w_**2)) / (V_ * (4*sp.pi*T_/(3*m_))**sp.Rational(3, 2))
norm = sp.integrate(sp.integrate(sp.integrate(fs, (u, -sp.oo, sp.oo)), (v_, -sp.oo, sp.oo)), (w_, -sp.oo, sp.oo)) * V_
assert sp.simplify(norm - 1) == 0
Estar = sp.simplify(V_ * sp.integrate(sp.integrate(sp.integrate(fs * sp.log(fs), (u, -sp.oo, sp.oo)), (v_, -sp.oo, sp.oo)), (w_, -sp.oo, sp.oo)))
assert sp.simplify(sp.expand_log(Estar - (-sp.log(V_ * (4*sp.pi*T_/(3*m_))**sp.Rational(3, 2)) - sp.Rational(3, 2)), force=True)) == 0
# (95) with chi = 0, r = 1: log A - 3/2 with A = 1/((2 pi/(m h))^(3/2) V), h = 3/(2T): same value
hh = 3 / (2*T_)
A = 1 / ((2*sp.pi/(m_*hh))**sp.Rational(3, 2) * V_)
assert sp.simplify(sp.expand_log(sp.log(A) - sp.Rational(3, 2) - Estar, force=True)) == 0
print("E* (p. 367) and (95) (p. 368) agree for chi = 0, r = 1; E* - E = -N log N by log(f/N) = log f - log N")

# printed number check (p. 328 note): 5/(16 h^2 T A k) = 5 p^2/(4 rho^2 T A k) with p/rho = 1/(2h)
hs, pp, rho, TA = sp.symbols('h p rho TA', positive=True)
expr = 5 / (16 * hs**2 * TA)
assert sp.simplify(expr.subs(hs, rho / (2*pp)) - 5*pp**2 / (4*rho**2*TA)) == 0
print("PASS")
