"""ep225_apparatus.py: dates, the leading term of the decrement, the rule for the mean decrement, the edge net, and the units (ch22/ep225.md). Prints PASS on the last line.
Run from ROOT: python -X utf8 -I code/ch22/ep225_apparatus.py   (sympy and the standard library)."""
import datetime as dt
import sympy as sp
from sympy import Rational as R

N_ = 0


def ok(c, m=""):
    global N_
    N_ += 1
    if not c:
        raise SystemExit("FAIL: %s" % (m,))


D = dt.date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for d, w in [(D(1860, 1, 1), "Sun"), (D(1866, 2, 8), "Thu"), (D(1863, 11, 1), "Sun"), (D(1865, 1, 3), "Tue"), (D(1865, 1, 5), "Thu"),
             (D(1865, 5, 9), "Tue"), (D(1865, 11, 23), "Thu"), (D(1865, 12, 7), "Thu")]:
    ok(WD[d.weekday()] == w, (d, w))
for a, b, n in [(D(1860, 1, 1), D(1866, 2, 8), 2230), (D(1863, 11, 1), D(1865, 1, 5), 431), (D(1863, 11, 1), D(1866, 2, 8), 830),
                (D(1865, 5, 9), D(1865, 11, 23), 198), (D(1865, 1, 5), D(1865, 5, 9), 124), (D(1865, 11, 23), D(1865, 12, 7), 14), (D(1865, 12, 7), D(1866, 2, 8), 63)]:
    ok((b - a).days == n, (a, b, n))

# (22.241c) A = integral of 2 pi r'^3 dr' = pi r^4 / 2
r, rp = sp.symbols("r rp", positive=True)
ok(sp.simplify(sp.integrate(2 * sp.pi * rp ** 3, (rp, 0, r)) - sp.pi * r ** 4 / 2) == 0)
# linear profile: theta'' + (2k + N A mu/(I b)) theta' + omega^2 theta = 0 has amplitude exp(-l t) with l = k + N A mu / (2 I b)
t, k, Nn, A, mu, I, b, om = sp.symbols("t k N A mu I b omega", positive=True)
c1 = 2 * k + Nn * A * mu / (I * b)
lam = sp.symbols("lam")
roots = sp.solve(lam ** 2 + c1 * lam + om ** 2, lam)
ok(all(sp.simplify(sp.re(sp.simplify(rt.subs(om, 1).subs({k: R(1, 100), Nn: 6, A: 1, mu: R(1, 50), I: 3, b: 1}))) + (R(1, 100) + 6 * R(1, 50) / 6)) == 0 for rt in roots), roots)   # Re(root) = -(c1/2)
ok(sp.simplify(c1 / 2 - (k + Nn * A * mu / (2 * I * b))) == 0)
# two arrangements, one wire: the difference of decrements has no k
l1 = k + 2 * A * mu / (2 * I * 1)
l2 = k + 6 * A * mu / (2 * I * R(1, 2))
ok(sp.simplify(sp.diff(l1 - l2, k)) == 0)

# (22.241d) the least-squares slope and the printed rule
L = sp.symbols("L1:6")
ts = [-2, -1, 0, 1, 2]
slope = sum(ti * Li for ti, Li in zip(ts, L)) / sum(ti ** 2 for ti in ts)
ok(sp.simplify(-slope - (2 * (L[0] - L[4]) + (L[1] - L[3])) / 10) == 0)
logs = [R("4.4550886"), R("4.2963141"), R("4.1377970"), R("3.9790929"), R("3.8194123")]
fourth = (2 * (logs[0] - logs[4]) + (logs[1] - logs[3])) / 10
third = (2 * (logs[0] - logs[4]) + (logs[1] - logs[2])) / 10
ok(abs(float(fourth) - 0.1588574) < 5e-8, float(fourth))                                      # the printed mean: 0.1588574
ok(abs(float(third) - 0.1588574) > 1e-2, float(third))                                        # the printed words do not give it
ok(abs(float(third) - 0.14299) < 1e-5, float(third))
simple = sum(logs[i] - logs[i + 1] for i in range(4)) / 4
ok(abs(float(simple) - 0.1589191) < 5e-8, float(simple))                                      # the simple mean is not the printed mean
# log10 of the sums of Table II
import math
for s_, lg in [(28516, 4.4550886), (19784, 4.2963141), (13734, 4.1377970), (9530, 3.9790929), (6598, 3.8194123)]:
    ok(abs(math.log10(s_) - lg) < 3e-7, (s_, lg))
# Table I sums
ok(8309 + 8071 + 7852 + 7650 + 7460 == 39342 and 1740 + 1968 + 2180 + 2377 + 2561 == 10826 and 39342 - 10826 == 28516)
ok(abs((28 * 60 + 18.8) - (27 * 60 + 42.4) - 36.4) < 1e-9)

# (22.242a) the elliptic coordinates x = cosh u cos v, y = sinh u sin v
u, v = sp.symbols("u v", positive=True)
x = sp.cosh(u) * sp.cos(v)
y = sp.sinh(u) * sp.sin(v)
r1 = sp.sqrt((x + 1) ** 2 + y ** 2)
r2 = sp.sqrt((x - 1) ** 2 + y ** 2)
for uu, vv in [(0.7, 0.4), (1.3, 2.1), (0.2, 3.0), (2.0, 1.0)]:
    sub = {u: uu, v: vv}
    ok(abs(float(r1.subs(sub)) - (math.cosh(uu) + math.cos(vv))) < 1e-9)
    ok(abs(float(r2.subs(sub)) - (math.cosh(uu) - math.cos(vv))) < 1e-9)
    w = 2 / math.pi * math.asin((float(r1.subs(sub)) - float(r2.subs(sub))) / 2)
    ok(abs(w - (1 - 2 * vv / math.pi)) < 1e-9, (uu, vv, w))                                    # w = 1 - 2v/pi on 0 <= v <= pi
    phi = 2 / math.pi * math.log(math.sqrt((float(r1.subs(sub)) + float(r2.subs(sub))) ** 2 - 4) + float(r1.subs(sub)) + float(r2.subs(sub)))
    ok(abs(phi - 2 / math.pi * (uu + math.log(2))) < 1e-9, (uu, vv, phi))                      # phi = (2/pi)(u + log 2)
# u and v are harmonic (real and imaginary part of arccosh(x+iy)); linear functions of them are harmonic; the Cauchy-Riemann pair for x + iy = cosh(u+iv)
X, Y = sp.symbols("X Y", real=True)
ok(sp.simplify(sp.diff(x, u) - sp.diff(y, v)) == 0 and sp.simplify(sp.diff(x, v) + sp.diff(y, u)) == 0)
# on y = 0, x > 1: v = 0, w = 1; x < -1: v = pi, w = -1; x = 0: v = pi/2, w = 0
ok(1 - 2 * 0 / math.pi == 1 and abs((1 - 2 * math.pi / math.pi) + 1) < 1e-12 and abs(1 - 2 * (math.pi / 2) / math.pi) < 1e-12)
# friction difference on y = 0: (2/pi) log(2x + 2 sqrt(x^2-1)) - (2/pi) log 2 at x = 1; large x: (2/pi) log 2x
xx = sp.symbols("xx", positive=True)
ok(sp.simplify(sp.limit(sp.log(2 * xx + 2 * sp.sqrt(xx ** 2 - 1)) - sp.log(4 * xx), xx, sp.oo)) == 0)
ok(abs(2 / math.pi * math.log(2 * 1 + 0) - 2 / math.pi * math.log(2)) < 1e-12)

# (22.246) the units
grain_g = R("0.06479891")                  # 1 grain = 64.79891 mg
inch_m = R("0.0254")
ok(abs(float(grain_g / inch_m) - 2.55114) < 5e-5, float(grain_g / inch_m))
mu62 = R("0.007802")
si62 = mu62 * grain_g / inch_m
ok(abs(float(si62) - 0.019904) < 5e-6, float(si62))
tc = (62 - 32) / 1.8
ok(abs(tc - 16.67) < 0.005)
metric62 = 0.01878 * (1 + 0.00365 * tc)
ok(abs(metric62 - 0.01992) < 5e-6, metric62)
ok(abs(metric62 / float(si62) - 1) < 0.001, metric62 / float(si62))                          # 0.09 per cent
ok(abs(float(mu62) * 12 - 0.093624) < 1e-9)
ok(abs((461 + 32) / 1.8 - 273.9) < 0.05 and abs(1 / 0.00365 - 273.97) < 0.01)
# the identity of p. 255: mu = eta*inch*second/grain, mu' = eta*foot*minute/pound
eta, grain, pound, inch, foot, sec, minute = sp.symbols("eta grain pound inch foot sec minute", positive=True)
mu_a = eta * inch * sec / grain
mu_b = eta * foot * minute / pound
correct = sp.simplify(mu_a / mu_b * foot / inch * grain / pound * minute / sec)
ok(correct == 1, correct)
printed = sp.simplify(mu_a / mu_b * foot / inch * pound / grain * minute / sec)
ok(printed != 1, printed)
print("PASS (%d checks)" % N_)
