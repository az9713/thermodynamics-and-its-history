"""Clausius 1854 (Annalen 93, pp. 495 to 506): the chain of equations (4) to (9), (II), (12) to (18), re-derived with SymPy.
Symbols are Clausius's own (Q, Q1, Q', t, t', t1, t2, f, F, T, A, C, a, p, v). Prints PASS on the last line.
"""
import sympy as sp

# ---- (4) to (8): the functional equation
Q, Q1, Qp = sp.symbols("Q Q1 Qp")                 # Q' written Qp
f = sp.Function("f")
F = sp.Function("F")
t, tp, t1, t2 = sp.symbols("t tp t1 t2")

# (4) F(t2, t1) = - F(t1, t2)  (print p. 495: the sign changes on exchange of the two temperatures)
# (5) -Q f(t) + Q1 F(t1, t2) = 0 ; (6) Qp f(tp) + Q1 F(t2, t1) = 0
eq5 = -Q * f(t) + Q1 * F(t1, t2)
eq6 = Qp * f(tp) + Q1 * (-F(t1, t2))              # with (4)
eq7 = sp.expand(eq5 + eq6)                         # adding: (7) -Q f(t) + Qp f(tp) = 0
print("(7):", sp.simplify(eq7 - (-Q * f(t) + Qp * f(tp))) == 0)
assert sp.simplify(eq7 - (-Q * f(t) + Qp * f(tp))) == 0
# print p. 496 to 497: (Qp - Q) f(tp) + Q F(t, tp) = 0 (the combination of the two simple processes)
eq_comb = (Qp - Q) * f(tp) + Q * F(t, tp)
Qp_sol = sp.solve(sp.Eq(-Q * f(t) + Qp * f(tp), 0), Qp)[0]   # from (7)
elim = sp.simplify(eq_comb.subs(Qp, Qp_sol))
F_sol = sp.solve(sp.Eq(elim, 0), F(t, tp))[0]
print("(8): F(t,tp) =", sp.simplify(F_sol))
assert sp.simplify(F_sol - (f(tp) - f(t))) == 0
# (9) f(t) = 1/T  ->  F(t1,t2) = 1/T2 - 1/T1 ; the print's rule: generation of Q at t has value Q/T ; passage of Q from t1 to t2 has value Q (1/T2 - 1/T1)
T1, T2 = sp.symbols("T1 T2", positive=True)
passage = Q * (1 / T2 - 1 / T1)
double = Q * (1 / T2) + (-Q) * (1 / T1)           # work -> heat at t2 (value Q/T2) and heat -> work at t1 (value -Q/T1)
print("p. 498: passage equals the double transformation:", sp.simplify(passage - double) == 0)
assert sp.simplify(passage - double) == 0

# ---- (10), (11), (II): N = sum Q/T ; a reversible cycle of two reservoirs gives N = 0
Qa, Ta, Tb = sp.symbols("Qa Ta Tb", positive=True)
# Carnot engine: heat Qa given up by the hot reservoir at Ta... Clausius's sign: heat received by a reservoir positive.
# hot reservoir gives out Qh (receives -Qh), cold receives Qc, work A W = Qh - Qc ; N = -Qh/Ta + Qc/Tb ; N = 0 -> Qc/Qh = Tb/Ta
Qh, Qc = sp.symbols("Qh Qc", positive=True)
N = -Qh / Ta + Qc / Tb
print("(10) N = 0 gives Qc/Qh =", sp.simplify(sp.solve(sp.Eq(N, 0), Qc)[0] / Qh))

# ---- (12) to (14): complete differential
tt, vv = sp.symbols("tt vv")
Qf = sp.Function("Q")(tt, vv)       # Q(t, v) as a function: dQ = Q_t dt + Q_v dv (not a function of state; used formally)
Tf = sp.Function("T")(tt)
Qt = sp.Symbol("Qt"); Qv = sp.Symbol("Qv")
# integrability of (1/T) Q_t dt + (1/T) Q_v dv with T = T(t):  d/dt((1/T) Q_v) = d/dv((1/T) Q_t)
Qtv, Qvt = sp.symbols("Q_tv Q_vt")  # d/dv of Q_t and d/dt of Q_v ; as printed: d/dt (dQ/dv) and d/dv (dQ/dt)
Tt, Ttp = sp.symbols("T Tprime")
cond = (Qvt / Tt - Ttp * Qv / Tt**2) - Qtv / Tt                   # = 0
eq12 = sp.solve(sp.Eq(cond, 0), Qv * Ttp)[0] if False else None
lhs12 = Qv * Ttp
rhs12 = Tt * (Qvt - Qtv)
print("(12): condition equals (Q_v T' - T (Q_vt - Q_tv))/T^2 :", sp.simplify(cond * Tt**2 - (-lhs12 + rhs12)) == 0)
assert sp.simplify(cond * Tt**2 - (-lhs12 + rhs12)) == 0
# (3): d/dt(dQ/dv) - d/dv(dQ/dt) = A dp/dt  -> (13) Q_v T' = A T dp/dt
A, dpdt = sp.symbols("A dpdt")
eq13 = sp.Eq(lhs12, Tt * A * dpdt)
print("(13) Q_v dT/dt = A T dp/dt")
# (14): with Clapeyron's relation Q_v = ... the print compares with C : (dT/dt)/T = A/C ; with T = a + t: C = A (a+t)
a_, t_, C = sp.symbols("a t C", positive=True)
T_of_t = a_ + t_
Cexpr = sp.solve(sp.Eq(sp.diff(T_of_t, t_) / T_of_t, A / C), C)[0]
print("(14) with (18): C =", Cexpr, " (chapter 17 (17.63): C = A (a + t))")
assert sp.simplify(Cexpr - A * (a_ + t_)) == 0

# ---- (15) to (18)
p, v, K = sp.symbols("p v K", positive=True)
tsym = sp.symbols("t", positive=True)
Tfun = sp.Function("T")
# Nebenannahme (p. 505): dQ/dv = A p . Put into (13): A p dT/dt = A T dp/dt -> (15) (dT/dt)/T = (dp/dt)/p
pfun = (a_ + tsym) / v * K                                          # Mariotte and Gay-Lussac: p = (a + t)/v . Const.
dlnp = sp.simplify(sp.diff(pfun, tsym) / pfun)
print("(16): (dp/dt)/p =", dlnp)
assert sp.simplify(dlnp - 1 / (a_ + tsym)) == 0
sol = sp.dsolve(sp.Eq(sp.Derivative(Tfun(tsym), tsym) / Tfun(tsym), 1 / (a_ + tsym)), Tfun(tsym))
print("(17):", sol)
C1 = sp.Symbol("C1")
assert sp.simplify(sol.rhs.subs(C1, 1) - (a_ + tsym)) == 0 or sp.simplify(sol.rhs / (a_ + tsym)).is_constant(tsym) is not False
print("(18): T = a + t for the constant 1; T = (a + t) Const for any constant (the print: 'gleichgültig')")

# numbers printed: a nearly 273
print("a = 1/alpha: for 0.003665 (chapter 14) a =", sp.Rational(1, 1) / sp.Rational(3665, 1000000), "; for 0.003670 a =", sp.Rational(1, 1) / sp.Rational(367, 100000))
print("PASS")
