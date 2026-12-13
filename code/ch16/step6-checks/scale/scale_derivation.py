"""Agent's derivation of the scale of 1848 from its definition (print p. 316 Phil. Mag.), with SymPy. The print has no formula: every line is 'agent'.
Definition (print): a unit of heat descending from T deg to (T-1) deg of the new scale gives the same mechanical effect for every T.
Agent's symbols: t = reading of the air-thermometer; mu(t) = mechanical effect per unit of heat descending one air degree at t (the print's 'value of a degree');
T(t) = reading of the new scale; w = the common value of a degree of the new scale.
"""
import sympy as sp
t, E, a = sp.symbols("t E a", positive=True)
mu = sp.Function("mu")
# (1) w dT = mu(t) dt ; T(0) = 0 ; T(100) = 100  =>  w = (1/100) Int_0^100 mu
s = sp.symbols("s")
w = sp.Symbol("w", positive=True)
T = sp.Function("T")
# (2) the solution T(t) = (1/w) Int_0^t mu ; the fixed points fix w
Tt = sp.Integral(mu(s), (s, 0, t)) / w
print("(agent) T(t) = (1/w) Int_0^t mu ds ;  w = (1/100) Int_0^100 mu ds  ->  T(t) = 100 Int_0^t mu / Int_0^100 mu")
# (3) the print's 'sum of the first hundred entries' = 135.7 means: 100 w (sum of mu over 100 degrees = work from 100 to 0 of one unit of heat)
S = sp.Rational(1357, 10)
print("(agent) 100 w = 135.7 m-kg per unit of heat -> w = %s = %.4f m-kg per degree of the new scale and per unit of heat" % (S/100, float(S/100)))
# (4) with mu = c/(1+E t) (NOT in the print of 1848; the form in which the note of 1881 relates the scales)
c = sp.symbols("c", positive=True)
muE = c/(1+E*t)
Tex = 100*sp.integrate(muE, (t, 0, t)) / sp.integrate(muE, (t, 0, 100))
Tex = sp.simplify(Tex)
print("(agent) mu = c/(1+E t):  T(t) =", Tex)
# check: the value of a degree is constant
dT = sp.simplify(sp.diff(Tex, t))
print("(agent) dT/dt =", sp.simplify(dT), " ; mu/dT/dt =", sp.simplify(muE/dT), " (constant in t: the definition holds)")
assert sp.simplify(sp.diff(muE/dT, t)) == 0
assert sp.simplify(Tex.subs(t, 0)) == 0 and sp.simplify(Tex.subs(t, 100) - 100) == 0
# (5) E = 1/273: log form and limit at t -> -273
T273 = Tex.subs(E, sp.Rational(1, 273))
print("(agent) E = 1/273:  T(t) =", sp.simplify(T273))
print("(agent) limit t -> -273 (from above):", sp.limit(T273, t, -273, '+'))
# (6) the note of 1881 (print, reprint p. 106): theta = 100 (log T2 - log 273)/(log 373 - log 273); with T2 = 273 + t_air (agent's identification, not the print's) this is the same function
T2 = sp.symbols("T2", positive=True)
theta = 100*(sp.log(T2) - sp.log(273))/(sp.log(373) - sp.log(273))
same = sp.simplify(sp.expand_log(theta.subs(T2, 273 + t), force=True) - sp.expand_log(T273, force=True))
print("(agent) note of 1881 with T2 = 273 + t minus E = 1/273 form: ", same)
assert same == 0
# (7) numbers: footnote -100/.366
print("-100/0.366 = %.4f (print: -273)" % (-100/0.366))
# (8) value of 273-ish steps of the scale at 0, 50, 100, 230 for E = 1/273 and E = 0.00366 (illustration of the agent's form; not the table of the paper, which is not printed)
import math
for E_ in (1/273, 0.00366):
    vals = [100*math.log(1+E_*x)/math.log(1+100*E_) for x in (0, 50, 100, 230)]
    print("E=%.6f: T(0,50,100,230) = %s (agent's illustration; the table of the paper is not printed)" % (E_, [round(v, 3) for v in vals]))
print("PASS")
