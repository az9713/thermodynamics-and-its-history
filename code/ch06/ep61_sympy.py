"""Episode 6.1: SymPy checks of the derivations of ch06/ep61.md.
Run from ROOT:  python -X utf8 -I code/ch06/ep61_sympy.py
Checks: (6.1) the weighing of a closed vessel from (1.104); (6.4) the buoyancy volume; (6.8) the rule of p. 112 and the exact
proportional correction; (6.9) the short method of p. 113; (6.11) the standard of a mixture, p. 130 to 131."""
import sympy as sp

n = 0


def ok(cond, name):
    global n
    n += 1
    assert cond, name


# ---- (6.1) (1.104): W2 - W1 = u and dm = u + a.  Closed vessel: (C) gives u = 0.
W1, W2, u, a, dm = sp.symbols("W1 W2 u a dm")
sol = sp.solve([sp.Eq(W2 - W1, u), sp.Eq(dm, u + a)], [u, a], dict=True)[0]
ok(sp.simplify(sol[u] - (W2 - W1)) == 0, "u = W2 - W1")
ok(sp.simplify(sol[a] - (dm - (W2 - W1))) == 0, "a = dm - (W2 - W1)")
ok(sp.simplify(sol[u].subs(u, 0)) == W2 - W1, "closed vessel: u = 0 means W2 = W1")
ok(sp.solve(sp.Eq(W2 - W1, 0), W2)[0] == W1, "W2 = W1 when u = 0")

# ---- (6.4) buoyancy: reading = W - rho*V.  If V grows by dV, the reading falls by rho*dV.
Wt, rho, V, dV, ell = sp.symbols("Wt rho V dV ell", positive=True)
reading = lambda vol: Wt - rho * vol
fall = sp.simplify(reading(V) - reading(V + dV))
ok(sp.simplify(fall - rho * dV) == 0, "fall = rho dV")
ok(sp.solve(sp.Eq(fall, ell), dV)[0] == ell / rho, "dV = ell / rho")

# ---- (6.8) correction.  Observed diminution d_o = kappa * d_t (the respirable air used is kappa of a measure).
do, kap = sp.symbols("d_o kappa", positive=True)
dt_exact = do / kap
eps_exact = sp.simplify(dt_exact - do)
eps_rule = do * (1 - kap)
ok(sp.simplify(eps_exact - do * (1 - kap) / kap) == 0, "exact correction = d_o (1-k)/k")
gap = sp.simplify(eps_exact - eps_rule)
ok(sp.simplify(gap - do * (1 - kap) ** 2 / kap) == 0, "exact - rule = d_o (1-k)^2/k")
# the rule is the first-order term in e = 1 - kappa:  d_o/(1-e) = d_o (1 + e + e^2/(1-e))
e = sp.symbols("e", positive=True)
ser = sp.series(do / (1 - e), e, 0, 2).removeO()
ok(sp.simplify(ser - do * (1 + e)) == 0, "first-order term is d_o (1 + e)")
vals = {do: sp.Rational(2353, 1000), kap: sp.Rational(985, 1000)}
ok(sp.N(eps_rule.subs(vals), 8) == sp.Float("0.035295", 8), "rule value .035295")
ok(abs(sp.N(gap.subs(vals)) - 0.000537) < 5e-7, "gap .000537")

# ---- (6.9) the short method.  Test d (diminution for exactly one measure); c measures of common air used.
d, c = sp.symbols("d c", positive=True)
# diminution scales with the air used: D(c) = d*c/1.  Bottle M gains weight D(c) - c.
gain = d * c - c
ok(sp.simplify(gain - c * (d - 1)) == 0, "gain = c (d - 1)")
ok(sp.simplify(sp.diff(gain, c) - (d - 1)) == 0, "d gain / d c = d - 1")
ok(gain.subs({d: sp.Rational(108, 100), c: sp.Rational(102, 100)}) == sp.Rational(816, 10000), "gain .0816")
err = sp.simplify(gain - (d - 1))
ok(sp.simplify(err - (c - 1) * (d - 1)) == 0, "error = (c-1)(d-1)")
ok(sp.simplify(err / (d - 1) - (c - 1)) == 0, "relative error = c - 1")
# the test read as 1 + gain: error against d is the same (c-1)(d-1)
ok(sp.simplify((1 + gain) - d - (c - 1) * (d - 1)) == 0, "1 + gain - d = (c-1)(d-1)")

# ---- (6.11) the standard.  Model premise (p. 130): standard is proportional to the share of pure dephlogisticated air.
D, P, dl, ph, k = sp.symbols("D P delta phi k", positive=True)
# common air = D parts of dephlogisticated + P of phlogisticated: standard 1.
k_sol = sp.solve(sp.Eq(k * D / (D + P), 1), k)[0]
ok(sp.simplify(k_sol - (D + P) / D) == 0, "k = (D+P)/D")
s_good = k_sol                      # the good air is pure: share 1, standard k
s_mix = sp.simplify(k_sol * dl / (dl + ph))
ok(sp.simplify(s_mix - (D + P) / D * dl / (dl + ph)) == 0, "mixture standard (D+P)/D * d/(d+phi)")
x = sp.symbols("x", positive=True)
common_plus = sp.simplify(sp.Integer(1) * 1 / (1 + x))   # one part of common air and x of phlogisticated: delta = 1, s = 1
# special case: the good air is common air itself (k = 1), delta = 1, phi = x: standard 1/(1+x), as on p. 130\nok(sp.simplify(s_mix.subs({D: 1, P: 0}).subs({dl: 1, ph: x}) - 1 / (1 + x)) == 0, "1/(1+x)")
ok(sp.Rational(1) / sp.Rational(48, 10) == sp.Rational(5, 24), "1/4.8 = 5/24")
ok(abs(sp.N(sp.Rational(5, 24)) - 0.208333) < 1e-6, "5/24 = .208333")

print("checks:", n)
print("PASS")
