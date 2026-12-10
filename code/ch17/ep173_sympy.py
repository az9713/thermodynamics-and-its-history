"""Episode 17.3 (Clausius 1850, Annalen Bd. 79, No. 4, p. 500-503): SymPy checks of
the algebra of ch17/ep173.md: Layer 1 (net heat of p. 502-503), proof 2 (17.47) to (17.49), the
lemma (17.50) and the heat to the refrigerator (17.51).
Run: python code/ch17/ep173_sympy.py   (prints PASS at the end)"""
import sympy as sp

ok = []
def check(name, cond):
    ok.append((name, bool(cond)))
    print(('ok   ' if cond else 'FAIL ') + name)

A = sp.symbols('A', positive=True)

# Layer 1 (p. 502-503): work W per unit of transferred heat w1 > w2; q1 = W/w1, q2 = W/w2
W, w1, w2 = sp.symbols('W w1 w2', positive=True)
diff44 = W/w2 - W/w1
check("Layer 1 (p. 502-503): q2 - q1 = W (w1 - w2)/(w1 w2)", sp.simplify(diff44 - W*(w1 - w2)/(w1*w2)) == 0)
check("Layer 1 (p. 502-503): q2 - q1 > 0 when w1 > w2",
      sp.simplify(diff44.subs(w1, w2 + sp.Symbol('d', positive=True))).is_positive)

# proof 2: engine E (reversible) Q1, Q2, W; engine E' Q1p, Q2p, Wp; first law A W = Q1 - Q2
Q1, Q1p, Wp, n, npr = sp.symbols('Q1 Q1p Wp n npr', positive=True)
Q2 = Q1 - A*W
Q2p = Q1p - A*Wp
w = npr*Wp - n*W                                # surplus work, spent on S by friction
qS = n*Q1 - npr*Q1p + A*w                       # heat into S
qR = n*Q2 - npr*Q2p                             # heat out of R
check("(17.48): heat out of R = heat into S", sp.simplify(qS - qR) == 0)
eta, etap, rho = sp.symbols('eta etap rho', positive=True)
# Q1 = W/eta, Q1p = Wp/etap, n' Wp = rho n W
expr = (n*Q1 - npr*Q1p).subs({Q1: W/eta, Q1p: Wp/etap}).subs(npr, rho*n*W/Wp)
check("(17.49): n Q1 - n' Q1' = n W (1/eta - rho/eta')",
      sp.simplify(expr - n*W*(1/eta - rho/etap)) == 0)
# with 1 <= rho < eta'/eta the bracket is positive
k = sp.symbols('k', positive=True)       # eta' = eta*(rho + k)
check("(17.49): bracket > 0 if rho < eta'/eta",
      sp.simplify((1/eta - rho/etap).subs(etap, eta*(rho + k)) - k/(eta*(rho + k))) == 0)

# (17.47): an example with an irrational ratio: integers n, n' with 1 <= n'W'/(nW) < eta'/eta
import math
from fractions import Fraction
Wn, Wpn, etan, etapn = 1.0, math.sqrt(2), 0.10, 0.11       # numbers for the example only
lo, hi = Wn/Wpn, (Wn/Wpn)*(etapn/etan)
found = None
for nn in range(1, 1000):
    m = math.ceil(lo*nn)
    if m/nn < hi:
        found = (nn, m); break
check("(17.47): integers exist (example W'/W = sqrt 2, eta'/eta = 1.1): n=%d, n'=%d"
      % found, found is not None and 1 <= found[1]*Wpn/(found[0]*Wn) < etapn/etan)

# (17.50) lemma: single reservoir, W > 0 spent on a warmer body gives heat A W to it
Wq = sp.symbols('Wq', positive=True)
check("(17.50): heat taken from the reservoir = A W (first law with Q2 = 0)",
      sp.solve(sp.Eq(A*Wq, sp.Symbol('Qtaken') - 0), sp.Symbol('Qtaken'))[0] == A*Wq)

# (17.43) and (17.51): eta = (1/C) dt + o(dt); W/Q2 = eta/(1 - A eta)
C, dt = sp.symbols('C dt', positive=True)
et = dt/C
ratio2 = et/(1 - A*et)
check("(17.51): W/Q2 = W/Q1 / (1 - A W/Q1)",
      sp.simplify((W/(Q1 - A*W)) - (W/Q1)/(1 - A*W/Q1)) == 0)
check("(17.51): W/Q2 = (1/C) dt + O(dt^2)",
      sp.simplify(sp.series(ratio2, dt, 0, 2).removeO() - dt/C) == 0)

bad = [nm for nm, o in ok if not o]
print('%d checks, %d failed' % (len(ok), len(bad)))
assert not bad, bad
print('PASS')
