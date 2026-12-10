"""Episode 17.8: SymPy checks of the derivations (Clausius 1851, proof 8).

Chapter symbols: t, T = a + t, p(t), s(t), sigma, h, r, lam, c_liq, A, U, H = U + A p v,
w speed of the steam at a section, g acceleration of gravity, x fraction of vapour.
Run: python code/ch17/ep178_sympy.py   -> prints PASS.
"""
import sympy as sp

t, t1, t2, a, A, sig, g, R = sp.symbols('t t_1 t_2 a A sigma g R', positive=True)
p = sp.Function('p')(t)
s = sp.Function('s')(t)
r = sp.Function('r')(t)
lam = sp.Function('lam')(t)
cl = sp.Function('c_liq')(t)
x = sp.Function('x')(t)
T = a + t
res = []


def ok(name, expr):
    e = sp.simplify(expr)
    good = (e == 0)
    res.append(good)
    print("  %-64s %s" % (name, "ok" if good else "FAIL: %s" % e))


print("1. [p268-a]: integration by parts with sigma constant")
ok("d/dt[p (s - sigma)] = p ds/dt + (s - sigma) dp/dt",
   sp.diff(p * (s - sig), t) - (p * sp.diff(s, t) + (s - sig) * sp.diff(p, t)))

print("2. (3.) from (2.): the terms outside the integral")
p1, p2, s1, s2 = sp.symbols('p_1 p_2 s_1 s_2', positive=True)
outside = A * p2 * (s2 - s1) - A * (p2 * (s2 - sig) - p1 * (s1 - sig))
ok("= A p1 (s1 - sigma)(1 - p2/p1)", outside - A * p1 * (s1 - sig) * (1 - p2 / p1))

print("3. (6.) from (5.): the term that Clausius drops")
out5 = A * (p2 * s2 - p1 * s1) - A * (p2 * (s2 - sig) - p1 * (s1 - sig))
ok("= A sigma (p2 - p1)", out5 - A * sig * (p2 - p1))

print("4. (5.) is H_v(t2) - H_v(t1) on the saturation line")
h = sp.Function('h')(t)
dU = h - A * p * sp.diff(s, t)                  # first law on the saturated path
dH = dU + sp.diff(A * p * s, t)
ok("dH_v/dt = h + A s dp/dt", dH - (h + A * s * sp.diff(p, t)))
h15 = sp.diff(lam, t) - A * (s - sig) * sp.diff(p, t)     # (17.15)
ok("with (17.15): dH_v/dt = dlam/dt + A sigma dp/dt",
   dH.subs(h, h15) - (sp.diff(lam, t) + A * sig * sp.diff(p, t)))

print("5. (17.155): steady flow, the balance rearranged")
U1, U2, v1, v2, w1, w2, Q = sp.symbols('U_1 U_2 v_1 v_2 w_1 w_2 Q')
bal = (U2 + A * w2**2 / (2 * g)) - (U1 + A * w1**2 / (2 * g)) + A * (p2 * v2 - p1 * v1)
H1, H2 = U1 + A * p1 * v1, U2 + A * p2 * v2
ok("Q = H2 - H1 + A (w2^2 - w1^2)/2g", bal - (H2 - H1 + A * (w2**2 - w1**2) / (2 * g)))

print("6. dH = delta Q + A v dp (so dH = delta Q at constant p)")
dUs, dv, dp_, v_ = sp.symbols('dU dv dp v')
dQ = dUs + A * p1 * dv                           # first law (17.6) form, delta Q = dU + A p dv
ok("dU + A(p dv + v dp) - (dQ + A v dp)", (dUs + A * (p1 * dv + v_ * dp_)) - (dQ + A * v_ * dp_))

print("7. The reversible adiabatic of the mixture: ODE and the constant function")
h33 = cl + sp.diff(r, t) - r / T                 # (32.)/(33.) with (23a.)
S = x * r / T + sp.Integral(cl.subs(t, sp.Symbol('u')) / (a + sp.Symbol('u')), (sp.Symbol('u'), 0, t))
dS = sp.diff(S, t).doit()
ode = sp.diff(x, t) + ((1 - x) * cl + x * h33) / r
ok("T dS/dt = r * [ODE]", sp.expand(T * dS - r * ode))

print("8. A perfect gas through the orifice: H depends on t alone iff dU/dv = 0")
v = sp.symbols('v', positive=True)
Ufun = sp.Function('U')(t, v)
pgas = R * T / v
H = Ufun + A * pgas * v
ok("dH/dv at constant t = dU/dv", sp.diff(H, v) - sp.diff(Ufun, v))
Ut = sp.Function('U0')(t)
Hm = Ut + A * R * T
ok("with (17.31), U = U(t): dH/dv = 0", sp.diff(Hm, v))

print()
print("PASS" if all(res) else "FAIL")
assert all(res)
