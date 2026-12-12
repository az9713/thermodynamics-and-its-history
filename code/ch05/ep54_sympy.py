# code/ch05/ep54_sympy.py -- SymPy checks of the derivations written in ch05/ep54.md (episode 5.4).
# Each block checks one derivation of the text; ep54_numbers.py checks the numbers.
# Run from ROOT:  python -X utf8 code/ch05/ep54_sympy.py      (prints PASS at the end)
import sympy as sp
from sympy.stats import Normal, variance

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


u, a, dm, W1, W2, O1, O2, E = sp.symbols("u a Delta_m W_1 W_2 O_1 O_2 E", real=True)

# 1. (1.104): W2 - W1 = u and Delta_m = u + a give u = W2 - W1 and a = Delta_m - (W2 - W1)
sol = sp.solve([sp.Eq(W2 - W1, u), sp.Eq(dm, u + a)], [u, a], dict=True)[0]
check(sp.simplify(sol[u] - (W2 - W1)) == 0 and sp.simplify(sol[a] - (dm - (W2 - W1))) == 0, "(1.104) solved for u and a")

# 2. the weighing after opening, under (C). Definitions (the memoir's own words, pp. 356 and 358):
#    O1 = W1 + E : open before the fire = sealed before the fire + the air driven out by the heat (E = 5,63 in Exp. 1)
#    the sealed vessel gains u through the glass (C); the metal takes a from inside; Delta_m = u + a
#    on opening, air enters until the inside is again at room density: the air that enters is E + a
#    (the air inside the sealed vessel was A - E before the fire and A - E - a after; the open vessel holds A)
A = sp.symbols("A", positive=True)
air_before_fire = A - E
air_after_fire = A - E - a
air_entering = A - air_after_fire
check(sp.simplify(air_entering - (E + a)) == 0, "air that enters on opening = E + a")
O1_expr = W1 + E
W2_expr = W1 + u
O2_expr = W2_expr + air_entering
check(sp.simplify((O2_expr - O1_expr) - (u + a)) == 0, "O2 - O1 = u + a = Delta_m under (C): E cancels")
sub = {a: dm - u}
check(sp.simplify((O2_expr - O1_expr).subs(sub) - dm) == 0, "O2 - O1 = Delta_m for every pair (u, a) with u + a = Delta_m")
check(sp.simplify((O2_expr - W2_expr) - (E + a)) == 0 and sp.simplify((O2_expr - W2_expr).subs(sub) - (E + dm - u)) == 0, "O2 - W2 = E + a = E + Delta_m - u")
# the identity of (5.105): O2 - W2 = (O2 - O1) + (O1 - W1) + (W1 - W2)
ident = (O2_expr - O1_expr) + (O1_expr - W1) + (W1 - W2_expr)
check(sp.simplify(ident - (O2_expr - W2_expr)) == 0, "telescoping: O2 - W2 = (O2 - O1) + (O1 - W1) + (W1 - W2)")
check(sp.simplify(ident.subs(sub) - (dm + E - u)) == 0, "(O2 - O1) + (O1 - W1) + (W1 - W2) = Delta_m + E - u")
vals = {dm: sp.Rational(312, 100), E: sp.Rational(563, 100), u: -sp.Rational(27, 100)}
check(sp.simplify((dm + E - u).subs(vals) - sp.Rational(902, 100)) == 0, "with 3,12 the identity gives 9.02; with 3,13 (the opening gain) 9.03")
check(sp.Rational(313, 100) + sp.Rational(563, 100) + sp.Rational(27, 100) == sp.Rational(903, 100), "3,13 + 5,63 + 0,27 = 9,03")

# 3. the two predictions of the memoir (pp. 352-353) as values of u, and what each gives on opening
fire = {u: dm, a: 0}
fixation = {u: 0, a: dm}
check(sp.simplify((W2_expr - W1).subs(fire) - dm) == 0 and sp.simplify((W2_expr - W1).subs(fixation)) == 0, "fire matter: W2 - W1 = Delta_m; fixation: W2 - W1 = 0")
check(sp.simplify((O2_expr - O1_expr).subs(fire) - (O2_expr - O1_expr).subs(fixation)) == 0, "both predictions give the same O2 - O1: the two open weighings cannot separate them")
check(sp.simplify((O2_expr - W2_expr).subs(fire) - E) == 0 and sp.simplify((O2_expr - W2_expr).subs(fixation) - (E + dm)) == 0, "gain on opening: E (fire matter) and E + Delta_m (fixation)")

# 4. double weighing: the load M in pan 1 is balanced by w1 = M r, in pan 2 by w2 = M / r, r = l1 / l2 (arm ratio)
M, r, l1, l2, d, m = sp.symbols("M r l_1 l_2 d m", positive=True)
w1 = M * l1 / l2
w2 = M * l2 / l1
check(sp.simplify(sp.sqrt(w1 * w2) - M) == 0, "sqrt(w1 w2) = M exactly: the geometric mean of the two pans is the load")
mean = (w1 + w2) / 2
check(sp.simplify(mean - M - M * (l1 - l2) ** 2 / (2 * l1 * l2)) == 0, "arithmetic mean - M = M (l1 - l2)^2 / (2 l1 l2) >= 0")
# with the printed mean m and the pan difference d = w1 - w2 the load is sqrt(m^2 - d^2/4)
M_from = sp.sqrt(m ** 2 - d ** 2 / 4)
check(sp.simplify(((w1 + w2) / 2) ** 2 - ((w1 - w2) / 2) ** 2 - w1 * w2) == 0, "m^2 - (d/2)^2 = w1 w2")
err = m - M_from
ser = sp.series(err, d, 0, 5).removeO()
check(sp.simplify(ser - (d ** 2 / (8 * m) + d ** 4 / (128 * m ** 3))) == 0, "m - sqrt(m^2 - d^2/4) = d^2/(8 m) + d^4/(128 m^3) + ...")
check(sp.N((d ** 2 / (8 * m)).subs({d: sp.Rational(17, 2), m: sp.Rational(1200375, 100)})) < sp.Rational(8, 10000), "largest pair of p. 360: d = 8.5, m = 12003.75 grains: error 0.00075 grain")

# 5. variances: two independent double weighings x, y of one load; W1 = (x1 + x2)/2, W2 = z, all with variance s^2
s = sp.symbols("s", positive=True)
x, y, z = Normal("x", 0, s), Normal("y", 0, s), Normal("z", 0, s)
check(sp.simplify(variance(x - y) - 2 * s ** 2) == 0, "Var(x - y) = 2 s^2, so E[(x - y)^2 / 2] = s^2: the pooled estimator of the scatter")
check(sp.simplify(variance(z - (x + y) / 2) - sp.Rational(3, 2) * s ** 2) == 0, "Exp. 1: Var(W2 - W1) = (3/2) s^2 (W1 a mean of two double weighings)")
check(sp.simplify(variance(z - x) - 2 * s ** 2) == 0, "Exp. 2: Var(W2 - W1) = 2 s^2 (one double weighing each)")

# 6. buoyancy: weight of the displaced air is rho V; a fractional change k of the air density changes it by k rho V
rho, V, k = sp.symbols("rho V k", positive=True)
check(sp.simplify(sp.diff(rho * V * (1 + k), k) - rho * V) == 0, "d(weight displaced)/dk = rho V")
check(sp.simplify((rho * V).subs({rho: sp.Rational(48, 100), V: 250}) / 100 - sp.Rational(12, 10)) == 0, "1 per cent of rho V = 1.2 grains at V = 250, rho = 0,48")
check(sp.simplify((rho * V).subs({rho: sp.Rational(48, 100), V: 43}) / 100 - sp.Rational(2064, 10000)) == 0, "1 per cent of rho V = 0.2064 grain at V = 43")

print("PASS ep54_sympy.py: %d checks" % N)
print("PASS")
