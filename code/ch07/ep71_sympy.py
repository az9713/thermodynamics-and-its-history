"""Episode 7.1: SymPy checks of the derivations (7.7) to (7.10). Run from ROOT: python -X utf8 -I code/ch07/ep71_sympy.py
Last line: PASS."""
import sympy as sp

N = 0


def ok(label, cond):
    global N
    N += 1
    assert cond, label


Ff, Fc, C, dt = sp.symbols("F_free F_comb C dt", real=True)
dFf, dFc = sp.symbols("dF_free dF_comb", real=True)

# (7.7) conservation (F1) and capacity (F2): dF_free = C dt  =>  dF_comb = - C dt
sol = sp.solve([sp.Eq(dFf + dFc, 0), sp.Eq(dFf, C * dt)], [dFf, dFc], dict=True)[0]
ok("7.7 dF_comb = -C dt", sp.simplify(sol[dFc] + C * dt) == 0)
ok("7.7 dF_free = C dt", sp.simplify(sol[dFf] - C * dt) == 0)
# sign: C > 0 and dt < 0  =>  dF_comb > 0 (cooling)
Cp = sp.Symbol("Cp", positive=True)
dtn = sp.Symbol("dtn", negative=True)
ok("7.7 cooling means more combined fire (C > 0, dt < 0)", sp.ask(sp.Q.positive(-Cp * dtn)) is True)
ok("7.7 heating means less combined fire (C > 0, dt > 0)", sp.ask(sp.Q.negative(-Cp * sp.Symbol("dtp", positive=True))) is True)

# (7.8) the ratio of two experiments
Cj, Ck, tj, tk = sp.symbols("C_j C_k dt_j dt_k", positive=True)
ratio_fire = (Cj * tj) / (Ck * tk)
ratio_read = tj / tk
ok("7.8 ratio of fires = ratio of readings x C_j/C_k", sp.simplify(ratio_fire - ratio_read * Cj / Ck) == 0)
ok("7.8 the two ratios are equal if and only if C_j = C_k",
   sp.solve(sp.Eq(ratio_fire, ratio_read), Cj) == [Ck])

# (7.9) the reciprocal rule: reacting matter R inside the closed system R + B. B cools by b > 0 (dF_free,B = -b)
b = sp.Symbol("b", positive=True)
dFfR, dFcR = sp.symbols("dF_freeR dF_combR", real=True)
dFcR_expr = sp.solve(sp.Eq(dFcR + dFfR + (-b), 0), dFcR)[0]
ok("7.9 dF_comb,R = b - dF_free,R", sp.simplify(dFcR_expr - (b - dFfR)) == 0)
ok("7.9 dF_comb,R > 0 iff dF_free,R < b", sp.solve_univariate_inequality(dFcR_expr > 0, dFfR, relational=False) == sp.Interval.open(-sp.oo, b))

# (7.10) premise (F3): the fire set free Phi = phi mu is proportional to the base fixed mu (a premise of this book, not a test)
phi, mu, t = sp.symbols("phi mu t", positive=True)
mut = sp.Function("mu")(t)
Phi = phi * mut
ok("7.10 rate of fire released = phi x rate of fixation", sp.simplify(sp.diff(Phi, t) - phi * sp.diff(mut, t)) == 0)
ok("7.10 the ratio fire / base fixed is the constant phi", sp.simplify(Phi / mut - phi) == 0)
# the memoir prints the monotone form (p. 596): more fixation at once, more fire at once
ok("7.10 phi > 0 makes the rate of fire increase with the rate of fixation", sp.ask(sp.Q.positive(sp.diff(phi * sp.Symbol("r", positive=True), sp.Symbol("r", positive=True)))) is True)

print("checks:", N)
print("PASS")
