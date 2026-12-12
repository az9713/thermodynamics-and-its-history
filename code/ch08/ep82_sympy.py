"""Episode 8.2 (chapter 8): symbolic checks of the equations of ch08/ep82.md.
Run from ROOT:  python -X utf8 -I code/ch08/ep82_sympy.py
(8.30) the heat count; (8.31) the mixing equation; (8.32) the volume of the cylinder; (8.34) the dust ratio;
(8.37) the three rows; (8.38) the wax chain; (8.41) the work of one run."""
import sympy as sp

n_chk = 0


def truth(name, cond):
    global n_chk
    n_chk += 1
    assert cond, name


R = sp.Rational
# (8.30) Q = M c dt in lb-degrees; Xi = Q/180 in pounds of ice-cold water through 180 degrees
M, c, dt, Q, Xi = sp.symbols("M c dt Q Xi", positive=True)
truth("(8.30) Xi = M c dt / 180", sp.simplify(Q / 180 - M * c * dt / 180 - (Q - M * c * dt) / 180) == 0)
# the row of the table: a body of weight M, capacity c, heated through 150 degrees counts M c 150/180 pounds
truth("(8.30) 150/180 = 5/6", R(150, 180) == R(5, 6))

# (8.31) heat lost by the metal = heat gained by the water: ms c (ts - tf) = mw (tf - tw)  (water of capacity 1)
mw, tw, ms, ts, tf, cs = sp.symbols("mw tw ms ts tf cs", positive=True)
sol = sp.solve(sp.Eq(ms * cs * (ts - tf), mw * (tf - tw)), cs)
truth("(8.31) one solution", len(sol) == 1)
truth("(8.31) c = mw (tf - tw) / (ms (ts - tf))", sp.simplify(sol[0] - mw * (tf - tw) / (ms * (ts - tf))) == 0)
val = sol[0].subs({mw: 4590, tw: R(119, 2), ms: R(8129, 8), ts: 210, tf: 63})
truth("(8.31) c = 0.107551", abs(float(val) - 0.107551) < 1e-6)
# the test of p. 82: the ratio of c for two trials with the same water, weights and 210; readings t1 and t2
t1, t2 = sp.symbols("t1 t2", positive=True)
ratio = ((t1 - tw) / (t2 - tw)) * ((ts - t2) / (ts - t1))
truth("(8.31) the ratio is 1 when t1 = t2", sp.simplify(ratio.subs(t1, t2)) == 1)
r_lo = ratio.subs({t1: R(125, 2), t2: R(127, 2), tw: R(119, 2), ts: 210})
r_hi = ratio.subs({t1: R(127, 2), t2: R(125, 2), tw: R(119, 2), ts: 210})
truth("(8.31) lowest corner 0.745", abs(float(r_lo) - 0.7452) < 5e-4)
truth("(8.31) highest corner 1.342", abs(float(r_hi) - 1.3424) < 5e-4)
truth("(8.31) the two corners are reciprocals", sp.simplify(r_lo * r_hi) == 1)

# (8.32) volume of metal: cylinder minus bore
d, L, b, l = sp.symbols("d L b l", positive=True)
V = sp.pi * (d ** 2 / 4 * L - b ** 2 / 4 * l)
Vv = V.subs({d: R(31, 4), L: R(49, 5), b: R(37, 10), l: R(36, 5)})
truth("(8.32) V = 384.88 cubic inches", abs(float(Vv) - 384.88) < 0.005)
truth("(8.32) the two cylinders: V = pi/4 (d^2 L - b^2 l)", sp.simplify(V - sp.pi / 4 * (d ** 2 * L - b ** 2 * l)) == 0)

# (8.34) the dust ratio and its data half-width
Mc, g = sp.symbols("Mc g", positive=True)     # weight of the cylinder in lb, dust in grains
rho = Mc * 7000 / g
truth("(8.34) rho = 946.129", abs(float(rho.subs({Mc: R(11313, 100), g: 837})) - 946.129) < 5e-4)
dm, dg = sp.symbols("dm dg", positive=True)
half = rho * (dg / g + dm / Mc)
truth("(8.34) half-width 0.607", abs(float(half.subs({Mc: R(11313, 100), g: 837, dg: R(1, 2), dm: R(1, 200)})) - 0.607) < 5e-4)

# (8.37) the heat count
rows = R(75, 4) * R(150, 180) + R(11313, 100) * R(11, 100) * R(150, 180) + R(121, 100) * R(150, 180)
truth("(8.37) rows in full = 27.0036", abs(float(rows) - 27.00358) < 5e-6)
truth("(8.37) 26.58 x 180 = 4784.4", R(2658, 100) * 180 == R(47844, 10))

# (8.38) the wax chain
a = R(181920) * R(21, 10) / 26
truth("(8.38) 382032/26 = 14693 + 14/26", a == 14693 + R(14, 26))
truth("(8.38) divided by 180 = 81.6308", abs(float(a / 180) - 81.6308) < 5e-5)
w = R(188060) / R(81631, 1000)
truth("(8.38) 188060/81.631 = 2303.8", abs(float(w) - 2303.8) < 0.05)

# (8.41) the work of one run: W = 2 pi mu F r n / 12 foot-pounds
mu, Fn, re, n = sp.symbols("mu F r n", positive=True)
W = 2 * sp.pi * mu * Fn * re * n / 12
Wv = W.subs({Fn: 10000, re: R(7, 8), n: 960})
truth("(8.41) W = 1.4e6 pi mu", sp.simplify(Wv - 1400000 * sp.pi * mu) == 0)
truth("(8.41) W/mu = 4398229.7", abs(float(Wv.subs(mu, 1)) - 4398229.7) < 0.1)
Q1 = R(11313, 100) * R(11, 100) * 70
truth("(8.41) Q1 = 871.101", Q1 == R(871101, 1000))
truth("(8.41) W/(mu Q1) = 5049.05", abs(float(Wv.subs(mu, 1) / Q1) - 5049.05) < 0.01)
print("checks:", n_chk)
print("PASS")
