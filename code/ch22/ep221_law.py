"""ep221_law.py: dates, the law of the speeds and the checks of episode 22.1 (ch22/ep221.md). Prints PASS on the last line.
Run from ROOT: python -X utf8 -I code/ch22/ep221_law.py   (sympy and the standard library).
Marks: dates PRINTED or RECOMPUTED as the text says; every integral is proved in the text and checked here by sympy; the numbers of (22.50) are RECOMPUTED."""
import datetime as dt
import sympy as sp

D = dt.date
N = 0


def ok(c, m=""):
    global N
    N += 1
    if not c:
        raise SystemExit("FAIL: %s" % (m,))


WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for d, w in [(D(1859, 9, 21), "Wed"), (D(1860, 9, 3), "Mon"), (D(1858, 3, 12), "Fri"), (D(1859, 5, 30), "Mon"), (D(1860, 4, 25), "Wed")]:
    ok(WD[d.weekday()] == w, (d, w))
for a, b, n in [(D(1859, 9, 21), D(1860, 9, 3), 348), (D(1858, 3, 12), D(1859, 9, 21), 558), (D(1859, 5, 30), D(1859, 9, 21), 114), (D(1859, 9, 21), D(1860, 4, 25), 217)]:
    ok((b - a).days == n, (a, b, n))                                                      # (22.1)

# (22.10) Prop. II: 2 r dr / s^2 with r = s sin(phi/2) is (1/2) sin(phi) dphi; divided by the zone 2 pi sin(phi) dphi it is 1/(4 pi)
s, phi = sp.symbols("s phi", positive=True)
r = s * sp.sin(phi / 2)
dens = sp.simplify(2 * r * sp.diff(r, phi) / s ** 2 - sp.sin(phi) / 2)
ok(dens == 0, dens)
ok(sp.simplify(sp.sin(phi) / 2 / (2 * sp.pi * sp.sin(phi)) - 1 / (4 * sp.pi)) == 0)

# (22.17) the functional equation: f(x) = C exp(A x^2) satisfies f(x)f(y)f(z) = phi(x^2+y^2+z^2) with phi(s) = C^3 exp(A s)
x, y, z, A, C = sp.symbols("x y z A C", real=True)
f = lambda t: C * sp.exp(A * t ** 2)
ok(sp.simplify(f(x) * f(y) * f(z) - C ** 3 * sp.exp(A * (x ** 2 + y ** 2 + z ** 2))) == 0)
g = sp.log(f(x)) if False else A * x ** 2                                                  # g' = 2 A x, so g'(x)/x is the constant 2 A
ok(sp.simplify(sp.diff(g, x) / x - 2 * A) == 0)

# (22.18) the Gauss integral and the constant
al = sp.symbols("alpha", positive=True)
I = sp.integrate(sp.exp(-x ** 2 / al ** 2), (x, -sp.oo, sp.oo))
ok(sp.simplify(I - al * sp.sqrt(sp.pi)) == 0, I)
rr = sp.symbols("rr", positive=True)
I2 = 2 * sp.pi * sp.integrate(rr * sp.exp(-rr ** 2 / al ** 2), (rr, 0, sp.oo))
ok(sp.simplify(I2 - sp.pi * al ** 2) == 0, I2)

# (22.20) to (22.22): the speed law, its normalisation, the mean and the mean square
c = sp.symbols("c", positive=True)
law = 4 / (al ** 3 * sp.sqrt(sp.pi)) * c ** 2 * sp.exp(-c ** 2 / al ** 2)
ok(sp.simplify(sp.integrate(law, (c, 0, sp.oo)) - 1) == 0)
mean = sp.simplify(sp.integrate(c * law, (c, 0, sp.oo)))
ok(sp.simplify(mean - 2 * al / sp.sqrt(sp.pi)) == 0, mean)                                  # (22.21)
msq = sp.simplify(sp.integrate(c ** 2 * law, (c, 0, sp.oo)))
ok(sp.simplify(msq - sp.Rational(3, 2) * al ** 2) == 0, msq)                                 # (22.22)
ok(abs(float(3 * sp.pi / 8) - 1.1781) < 1e-4)
ok(sp.simplify(sp.Rational(3, 2) * al ** 2 / mean ** 2 - 3 * sp.pi / 8) == 0)
ok(sp.simplify(sp.integrate(c ** 3 * sp.exp(-c ** 2 / al ** 2), (c, 0, sp.oo)) - al ** 4 / 2) == 0)
ok(sp.simplify(sp.integrate(c ** 4 * sp.exp(-c ** 2 / al ** 2), (c, 0, sp.oo)) - 3 * sp.sqrt(sp.pi) * al ** 5 / 8) == 0)

# (22.25) Prop. V: the integral over x
a1, a2, yy = sp.symbols("a1 a2 yy", positive=True)
sig = a1 ** 2 + a2 ** 2
expo = -(x ** 2) / a1 ** 2 - (x + yy) ** 2 / a2 ** 2
completed = -(sig / (a1 ** 2 * a2 ** 2)) * (x + yy * a1 ** 2 / sig) ** 2 - yy ** 2 / sig
ok(sp.simplify(sp.expand(expo - completed)) == 0, "completed square")
for vals in [{a1: 1.0, a2: 2.0, yy: 0.7}, {a1: 1.3, a2: 0.4, yy: -1.1}]:
    num = sp.N(sp.Integral(sp.exp(expo.subs(vals)), (x, -sp.oo, sp.oo)))
    form = sp.N((sp.sqrt(sp.pi) * a1 * a2 / sp.sqrt(sig) * sp.exp(-yy ** 2 / sig)).subs(vals))
    ok(abs(num - form) < 1e-9, (vals, num, form))
ok(sp.simplify(1 / (sp.pi * a1 * a2) * sp.sqrt(sp.pi) * a1 * a2 / sp.sqrt(sig) - 1 / sp.sqrt(sp.pi * sig)) == 0)
ok(sp.simplify((2 / sp.sqrt(sp.pi)) * sp.sqrt(a1 ** 2 + a2 ** 2) - sp.sqrt((2 * a1 / sp.sqrt(sp.pi)) ** 2 + (2 * a2 / sp.sqrt(sp.pi)) ** 2)) == 0)   # (22.26)

# (22.27), (22.28) Prop. VI, the printed geometry
P, Q, p, q = sp.symbols("P Q p q", positive=True)
OG2 = (P ** 2 * p ** 2 + Q ** 2 * q ** 2) / (P + Q) ** 2
AB2 = p ** 2 + q ** 2
p1sq = OG2 + (Q / (P + Q)) ** 2 * AB2
q1sq = OG2 + (P / (P + Q)) ** 2 * AB2
ok(sp.simplify(P * p1sq - Q * q1sq - ((P - Q) / (P + Q)) ** 2 * (P * p ** 2 - Q * q ** 2)) == 0)
ok(sp.simplify(((P - Q) / (P + Q)) ** 2 - sp.Rational(1, 9)).subs({P: 2, Q: 1}) == 0)
# the numerator collection of (22.28)
ok(sp.expand(P ** 3 + P * Q ** 2 - 2 * P ** 2 * Q - P * (P - Q) ** 2) == 0)
ok(sp.expand(2 * P * Q ** 2 - Q ** 3 - P ** 2 * Q + Q * (P - Q) ** 2) == 0)

# (22.29a) Prop. VI without the right angles: vectors u, v, mean over the direction e of the rebound, then <u.v> = 0
u1, u2, u3, v1, v2, v3 = sp.symbols("u1 u2 u3 v1 v2 v3", real=True)
u = sp.Matrix([u1, u2, u3])
v = sp.Matrix([v1, v2, v3])
w = (P * u + Q * v) / (P + Q)
rel2 = (u - v).dot(u - v)
m1 = w.dot(w) + (Q / (P + Q)) ** 2 * rel2            # mean over e of |w + Q/(P+Q) e |u-v||^2
m2 = w.dot(w) + (P / (P + Q)) ** 2 * rel2
lhs = sp.simplify(P * m1 - Q * m2)
uv = u.dot(v)
rhs = (P - Q) * ((P - Q) * (P * u.dot(u) - Q * v.dot(v)) + 4 * P * Q * uv) / (P + Q) ** 2
ok(sp.simplify(lhs - rhs) == 0, "22.29a identity")
ok(sp.simplify(rhs.subs(uv, 0) - ((P - Q) / (P + Q)) ** 2 * (P * u.dot(u) - Q * v.dot(v))) == 0)
# the mean over a direction e of a unit vector of the cross term is zero: check by a Monte Carlo-free exact integral over the sphere
th, ph = sp.symbols("th ph", real=True)
e = sp.Matrix([sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)])
for k in range(3):
    ok(sp.integrate(sp.integrate(e[k] * sp.sin(th), (th, 0, sp.pi)), (ph, 0, 2 * sp.pi)) == 0)

# (22.31) Prop. X
om, xx = sp.symbols("omega xx", positive=True)
ok(sp.simplify(sp.integrate(xx * om * sp.exp(-om * xx), (xx, 0, sp.oo)) - 1 / om) == 0)
ok(abs(float(sp.exp(-1)) - 0.368) < 5e-4)

# (22.33), (22.34)
ok(abs(3 * 2 ** 0.5 / 4 - 1.0607) < 1e-4)
t = sp.symbols("t", positive=True)
mean_rel = sp.Rational(1, 2) * sp.integrate(sp.sqrt(2 * t), (t, 0, 2))
ok(sp.simplify(mean_rel - sp.Rational(4, 3)) == 0, mean_rel)
cbar = 2 * al / sp.sqrt(sp.pi)
ok(sp.simplify(2 / sp.sqrt(sp.pi) * sp.sqrt(2 * al ** 2) - sp.sqrt(2) * cbar) == 0)

# (22.35) Prop. XII: p = M N <xi^2> = (1/3) M N <c^2>, alpha^2 = 2 p / rho
xi = sp.symbols("xi", real=True)
fx = sp.exp(-xi ** 2 / al ** 2) / (al * sp.sqrt(sp.pi))
xi2 = sp.simplify(sp.integrate(xi ** 2 * fx, (xi, -sp.oo, sp.oo)))
ok(sp.simplify(xi2 - al ** 2 / 2) == 0, xi2)
ok(sp.simplify(2 * sp.integrate(xi ** 2 * fx, (xi, -sp.oo, 0)) - xi2) == 0)
ok(sp.simplify(sp.Rational(1, 3) * sp.Rational(3, 2) * al ** 2 - xi2) == 0)

# (22.37) Meyer's ratio: P a1^2 = Q a2^2 gives the ratio of the mean speeds = ratio of the roots of the mean squares = sqrt(Q/P)
a1v, a2v = sp.sqrt(Q / P) * a2, a2
ok(sp.simplify((2 * a1v / sp.sqrt(sp.pi)) / (2 * a2v / sp.sqrt(sp.pi)) - sp.sqrt(Q / P)) == 0)
ok(sp.simplify(sp.sqrt(sp.Rational(3, 2)) * a1v / (sp.sqrt(sp.Rational(3, 2)) * a2v) - sp.sqrt(Q / P)) == 0)

# (22.50) the product in the abstract
v_in = 1505 * 12
ok(v_in == 18060)
ok(v_in * 447000 == 8072820000)
ok(abs(8077200000 / (v_in * 447000) - 1.00054) < 5e-6, 8077200000 / (v_in * 447000))
ok(abs(8077200000 / v_in - 447242.5) < 0.5)
print("PASS (%d checks)" % N)
