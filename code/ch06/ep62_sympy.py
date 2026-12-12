"""Episode 6.2: SymPy checks of the derivations of ch06/ep62.md.
Run from ROOT:  python -X utf8 -I code/ch06/ep62_sympy.py
Checks: (6.41) the weight relation inside Watt's premises; (6.42) the model fixes no proportion; (6.43) Watt's chain from
twice the bulk and 1/9.6 to 1/4.8 and 120 grains; (6.44) the phlogiston per ounce; (6.46) Priestley's unit."""
import sympy as sp

n = 0


def ok(cond, name):
    global n
    n += 1
    assert cond, name


Mw, Mi, Md, P = sp.symbols("M_w M_i M_d P", positive=True)

# Premises (weights in grains; heat and light have no weight in the model, p. 333):
#   A: inflammable air is phlogiston:                    M_i = P
#   B: dephlogisticated air is the water less phlogiston: M_d = M_w - P   (the same P: the phlogiston that the deflagration gives back)
sol = sp.solve([sp.Eq(Mi, P), sp.Eq(Md, Mw - P)], [Mi, Md], dict=True)[0]
ok(sp.simplify(sol[Mi] + sol[Md] - Mw) == 0, "M_i + M_d = M_w for every P")
# the share of inflammable air in the sum of the two airs is P / M_w
share = sp.simplify(sol[Mi] / (sol[Mi] + sol[Md]))
ok(sp.simplify(share - P / Mw) == 0, "share = P / M_w")
ok(sp.simplify(sp.diff(share, P) - 1 / Mw) == 0, "d share / dP = 1 / M_w")
# every value s in (0,1) is reached by some P in (0, M_w): P = s M_w
s = sp.symbols("s", positive=True)
ok(sp.solve(sp.Eq(share, s), P)[0] == s * Mw, "P = s M_w gives share s")
ok(sp.simplify(share.subs(P, s * Mw) - s) == 0, "share(s M_w) = s")
# and P is within (0, M_w) exactly when s is within (0, 1)
ok(sp.solve(sp.Eq(share, 1), P)[0] == Mw, "share 1 at P = M_w")

# Watt's chain (p. 349): twice the bulk, weight ratio 1/9.6 per equal bulk -> 1/4.8; 576 grains of dephlogisticated air -> 120 grains
r_bulk, r_w = sp.Integer(2), sp.Rational(10, 96)
ratio = r_bulk * r_w
ok(ratio == sp.Rational(1, 1) / sp.Rational(48, 10), "2 x 1/9.6 = 1/4.8")
ok(sp.Integer(576) * ratio == 120, "576 / 4.8 = 120")
ok(sp.Rational(1) / (1 + sp.Rational(48, 10)) == sp.Rational(5, 29), "share 1/(4.8 + 1) = 5/29")
ok(abs(sp.N(sp.Rational(5, 29)) - 0.17241) < 1e-5, "5/29 = .17241")

# (6.44): phlogiston per ounce of dephlogisticated air when it turns into fixed air
fx, dp, oz = sp.symbols("f d o", positive=True)
ph = (fx - dp) / dp * oz
ok(sp.simplify(ph - (fx / dp - 1) * oz) == 0, "ph = (f/d - 1) o")
val = ph.subs({fx: sp.Rational(36715, 10000), dp: sp.Rational(33167, 10000), oz: 576})
ok(abs(sp.N(val) - 61.617) < 5e-4, "61.617")

# Priestley's unit: an ounce weight of air equals 800 ounce measures, so one ounce measure weighs 480/800 grain
um = sp.symbols("u_m", positive=True)
ok(sp.solve(sp.Eq(800 * um, 480), um)[0] == sp.Rational(3, 5), "0.6 grain per ounce measure")
ok(sp.Integer(6) / sp.Rational(3, 5) == 10, "printed 6 is ten times 0.6")
ok(sp.Rational(333, 378) == sp.Rational(37, 42), "333 : 378 = 37 : 42")
ok(sp.Rational(111, 126) == sp.Rational(37, 42), "111 : 126 = 37 : 42")

# The nitre proportion 352 : 120 :: 1395 : x
xx = sp.symbols("x", positive=True)
ok(sp.solve(sp.Eq(sp.Rational(352, 120), sp.Rational(1395) / xx), xx)[0] == sp.Rational(120 * 1395, 352), "x = 120 x 1395 / 352")
ok(abs(sp.N(sp.Rational(120 * 1395, 352)) - 475.568) < 5e-4, "475.568")

print("checks:", n)
print("PASS")
