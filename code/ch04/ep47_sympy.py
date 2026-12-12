# code/ch04/ep47_sympy.py -- SymPy checks of the derivations of ch04/ep47.md. Run from ROOT:  python -X utf8 code/ch04/ep47_sympy.py
import sympy as sp

# S1: the horse of the note. A mile of m feet, a speed of s miles an hour, a load of W lb: rating = W * s * m / 60 ft lb a minute.
m, s, W = sp.symbols("m s W", positive=True)
rating = W * s * m / 60
assert sp.simplify(rating.subs({m: 5280, s: sp.Rational(5, 2), W: 150}) - 33000) == 0
assert sp.simplify(sp.diff(rating, m) - W * s / 60) == 0          # the rating is linear in the mile, slope W s / 60 = 6.25 ft lb per foot of mile
assert sp.diff(rating, m).subs({s: sp.Rational(5, 2), W: 150}) == sp.Rational(25, 4)
# the mile that gives exactly 33000: m = 33000 * 60 / (150 * 5/2) = 5280
m0 = sp.solve(sp.Eq(rating.subs({s: sp.Rational(5, 2), W: 150}), 33000), m)[0]
assert m0 == 5280

# S2: the formula H = N p A l k / 33000 is linear in the stroke factor k (1: every stroke works; 2: double strokes).
Nn, p, A, l, k = sp.symbols("N p A l k", positive=True)
H = Nn * p * A * l * k / 33000
assert sp.simplify(sp.diff(H, k) - Nn * p * A * l / 33000) == 0
assert sp.simplify(sp.diff(H, k, 2)) == 0
assert sp.simplify(H.subs(k, 2) - 2 * H.subs(k, 1)) == 0
# also linear in the load p: 10 lb against 7 lb multiplies H by 10/7
assert sp.simplify(H.subs(p, 10) / H.subs(p, 7) - sp.Rational(10, 7)) == 0

# S3: the engine of 1784: a cylinder of diameter d and stroke L. Power P = 480 lb ft per second at a piston speed v; the force is P / v.
d, L, P, v = sp.symbols("d L P v", positive=True)
Acyl = sp.pi * d ** 2 / 4
F1 = P / v
# 60 single strokes of 1 ft a minute: v = 1 ft/s; 60 double strokes: v = 2 ft/s
F_single = F1.subs({P: 480, v: 1})
F_double = F1.subs({P: 480, v: 2})
assert F_single == 480 and F_double == 240 and F_double == F_single / 2
pr = sp.N((F_double / Acyl).subs(d, 7), 6)
assert abs(float(pr) - 6.2358) < 1e-3
# steam: volume of one stroke V = A L, per minute n single strokes: n V; the double-stroke reading doubles it.
n = sp.symbols("n", positive=True)
steam = lambda strokes: strokes * Acyl * L / 1728
assert abs(float(steam(60).subs({d: 7, L: 12})) - 16.0357) < 1e-3
assert abs(float(steam(120).subs({d: 7, L: 12})) - 32.0714) < 1e-3
print("PASS ep47_sympy.py")
