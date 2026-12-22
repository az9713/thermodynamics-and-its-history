# Planck, Vorlesungen 1897: eqs (66), (70)-(76), (195)-(201), (209)-(218). Offline.
import sympy as sp
th, p, R, th1, th2, Q1 = sp.symbols('theta p R theta1 theta2 Q1', positive=True)
n = sp.symbols('n0:3', positive=True); cv = sp.symbols('c0:3', positive=True)
h = sp.symbols('h0:3'); k = sp.symbols('k0:3')
N = sum(n); c = [ni/N for ni in n]
S = sum(n[i]*(cv[i]*sp.log(th) + R*sp.log(th/(p*c[i])) + k[i]) for i in range(3))   # (197)
U = sum(n[i]*(cv[i]*th + h[i]) for i in range(3)); V = R*th*N/p
for x in (th, p):                                                                   # dS = (dU + p dV)/theta
    assert sp.simplify(S.diff(x) - (U.diff(x) + p*V.diff(x))/th) == 0
pure = sum(n[i]*(cv[i]*sp.log(th) + R*sp.log(th/p) + k[i]) for i in range(3))
mix = S - pure
assert sp.simplify(mix + R*sum(n[i]*sp.log(c[i]) for i in range(3))) == 0           # diffusion entropy
assert (-R*sum(n[i]*sp.log(c[i]) for i in range(3))).subs({n[0]: 1, n[1]: 2, n[2]: 3, R: 1}).evalf() > 0
# (199)-(201): the terms from d(log c) cancel
phi = sp.symbols('f0:3')
Phi = sum(n[i]*(phi[i] - R*sp.log(c[i])) for i in range(3))
for j in range(3):
    assert sp.simplify(Phi.diff(n[j]) - (phi[j] - R*sp.log(c[j]))) == 0
# (217)-(218): stoichiometry nu
nu = sp.symbols('nu0:3')
eq = sum(nu[j]*Phi.diff(n[j]) for j in range(3))
rhs = R*(sum(nu[j]*phi[j] for j in range(3))/R - sum(nu[j]*sp.log(c[j]) for j in range(3)))
assert sp.simplify(sp.expand(eq - rhs)) == 0
# (66): reversible Carnot: Q1/theta1 = Q2/theta2 and work = Q2 - Q1
Q2 = th2*Q1/th1
assert sp.simplify((Q2 - Q1) - (th2 - th1)*Q1/th1) == 0
# (74)-(75): F and Phi of one ideal gas
M, m, a, b, c_v, v = sp.symbols('M m a b c_v v', positive=True)
s = c_v*sp.log(th) + R/m*sp.log(v) + a
F = M*(c_v*th + b - th*s)
assert sp.simplify(-F.diff(v) - M*R*th/(m*v)) == 0 and sp.simplify(-F.diff(th) - M*s) == 0
print("PASS")
