# Modern derivation of the entropy principle from the Clausius inequality: the algebra and examples.
import sympy as sp
T, V, n, R, cv, TH, TC, QH = sp.symbols('T V n R c_v T_H T_C Q_H', positive=True)
# existence of S for an ideal gas: (dU + p dV)/T is exact
M, Nn = n*cv/T, n*R/V
assert sp.diff(M, V) == sp.diff(Nn, T)
S = n*cv*sp.log(T) + n*R*sp.log(V)
assert sp.diff(S, T) == M and sp.diff(S, V) == Nn
# two reservoirs: Clausius inequality Q_H/T_H - Q_C/T_C <= 0 gives efficiency <= 1 - T_C/T_H
QC = sp.symbols('Q_C', positive=True)
bound = sp.solve(sp.Eq(QH/TH - QC/TC, 0), QC)[0]
assert sp.simplify((QH - bound)/QH - (1 - TC/TH)) == 0
# isolated examples: free expansion and heat conduction raise S
r = sp.symbols('r', positive=True)
assert (n*R*sp.log(r)).subs({n: 1, R: 1, r: 2}) > 0
dq = sp.symbols('dq', positive=True)
assert (dq/TC - dq/TH).subs({dq: 1, TH: 400, TC: 300}) > 0
print("PASS")
