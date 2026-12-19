# ep246_threelevels.py  -  episode 24.6. Run: python -X utf8 -I ep246_threelevels.py   (last line: PASS)
# Three energies 1, 2, 3; one collision type (1,3) <-> (2,2); n = K (f1 f3 - f2^2); E3 = sum f log f.
import math
import sympy as sp

f1, f2, f3, K = sp.symbols('f1 f2 f3 K', positive=True)
n = K * (f1 * f3 - f2**2)
df = [-n, 2 * n, -n]
E3 = sum(f * sp.log(f) for f in (f1, f2, f3))
dE = sum(sp.diff(E3, f) * dd for f, dd in zip((f1, f2, f3), df))
x, y = f1 * f3, f2**2
# s1: dE3/dt = -K (x - y)(log x - log y)  (the "+1" of d(f log f)/df drops because the number is kept)
assert sp.simplify(sp.expand_log(dE + K * (x - y) * (sp.log(x) - sp.log(y)), force=True)) == 0
assert sp.simplify(sum(df)) == 0 and sp.simplify(df[0] + 2 * df[1] + 3 * df[2]) == 0
# s2: log x - log y = integral of dt/t from y to x = (x - y)/xi, xi between y and x (mean value theorem); so the product is (x-y)^2/xi >= 0
t, a, b = sp.symbols('t a b', positive=True)
assert sp.simplify(sp.integrate(1 / t, (t, b, a)) - (sp.log(a) - sp.log(b))) == 0
import random
random.seed(3)
for _ in range(20000):
    X = random.uniform(1e-3, 5); Y = random.uniform(1e-3, 5)
    if X == Y: continue
    xi = (X - Y) / (math.log(X) - math.log(Y))         # the value of xi that the mean value theorem gives
    assert min(X, Y) < xi < max(X, Y)
    assert abs((X - Y) * (math.log(X) - math.log(Y)) - (X - Y)**2 / xi) < 1e-9
    assert (X - Y) * (math.log(X) - math.log(Y)) > 0
# s3: trajectory, RK4, step 0.01, 4000 steps, start (0.7, 0.05, 0.25), K = 1
def rhs(v):
    n_ = v[0] * v[2] - v[1]**2
    return [-n_, 2 * n_, -n_]
def rk4(v, h):
    k1 = rhs(v); k2 = rhs([p + h / 2 * q for p, q in zip(v, k1)]); k3 = rhs([p + h / 2 * q for p, q in zip(v, k2)]); k4 = rhs([p + h * q for p, q in zip(v, k3)])
    return [p + h / 6 * (q1 + 2 * q2 + 2 * q3 + q4) for p, q1, q2, q3, q4 in zip(v, k1, k2, k3, k4)]
v = [0.7, 0.05, 0.25]; Es = []; N0 = sum(v); U0 = v[0] + 2 * v[1] + 3 * v[2]
for _ in range(4000):
    Es.append(sum(p * math.log(p) for p in v)); v = rk4(v, 0.01)
E_end = sum(p * math.log(p) for p in v)
assert all(q <= p + 1e-12 for p, q in zip(Es, Es[1:]))
assert abs(Es[0] - (-0.74603)) < 1e-4 and abs(E_end - (-0.94041)) < 1e-4 and abs(Es[-1] - E_end) < 1e-3
assert abs(sum(v) - N0) < 1e-12 and abs(v[0] + 2 * v[1] + 3 * v[2] - U0) < 1e-12
assert abs(v[0] * v[2] - v[1]**2) < 1e-6
print("s3 RK4 step 0.01, 4000 steps from (0.7, 0.05, 0.25): E3 falls monotonically from %.5f to %.5f; end f = (%.5f, %.5f, %.5f); f1 f3 - f2^2 = %.2e; number %.6f and energy sum %.6f kept" % (Es[0], E_end, v[0], v[1], v[2], v[0] * v[2] - v[1]**2, sum(v), v[0] + 2 * v[1] + 3 * v[2]))
# s4: stationary state f_k = f1 g^(k-1); the mean energy (1 + 2g + 3g^2)/(1 + g + g^2) rises from 1 to 3 with g, so number and energy fix g
g = sp.symbols('g', positive=True)
mean_e = (1 + 2 * g + 3 * g**2) / (1 + g + g**2)
assert sp.simplify(sp.diff(mean_e, g) - (1 + 4 * g + g**2) / (1 + g + g**2)**2) == 0   # positive for g > 0
vals = [float(mean_e.subs(g, q)) for q in (1e-6, 0.5, 1, 2, 1e6)]
assert vals == sorted(vals) and abs(vals[0] - 1) < 1e-4 and abs(vals[-1] - 3) < 1e-4
gend = v[1] / v[0]
assert abs(v[2] / v[1] - gend) < 1e-3                      # the end of the run is a geometric sequence
assert abs((v[0] + 2 * v[1] + 3 * v[2]) / sum(v) - float(mean_e.subs(g, gend))) < 1e-3
print("s4 mean energy of f_k = f1 g^(k-1): %s for g = 1e-6, 0.5, 1, 2, 1e6; the run ends at g = %.5f (f2/f1) and %.5f (f3/f2)" % (", ".join("%.4f" % q for q in vals), gend, v[2] / v[1]))
print("PASS")
