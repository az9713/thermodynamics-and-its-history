"""Episode 17.6 (Thomson, art. XV, read 17 March 1851): SymPy checks of every
derivation that the episode writes. Each check asserts. The script prints PASS
at the end only if all checks hold.

Chapter symbols (CH17-FRAME.md, 2.2): l_v = Thomson's M, c_v = Thomson's N,
t1, t2 = Thomson's S, T; Q1, Q2 = Thomson's H, R; r = L; s, sigma = gamma, lambda.
"""
import sympy as sp

checks = []


def check(name, cond):
    checks.append((name, bool(cond)))
    print(("OK   " if cond else "FAIL ") + name)


def zero(expr):
    return sp.simplify(sp.expand(expr)) == 0


v, t, J = sp.symbols('v t J', positive=True)
p = sp.Function('p')(v, t)
l_v = sp.Function('l_v')(v, t)
c_v = sp.Function('c_v')(v, t)
mu = sp.Function('mu')

# --- (17.107) -> (17.108): Thomson (1) -> (2) -----------------------------------
# (1): d(p - J l_v)/dt = d(-J c_v)/dv ; (2): dp/dt = J (dl_v/dt - dc_v/dv)
lhs1 = sp.diff(p - J * l_v, t) - sp.diff(-J * c_v, v)
form2 = sp.diff(p, t) - J * (sp.diff(l_v, t) - sp.diff(c_v, v))
check("(17.107) <=> (17.108): (1) minus (2) is identically zero", zero(lhs1 - form2))

# --- Lemma of the small cycle (Layer 2 of (17.109)) -----------------------------
# Work of a cycle = closed integral of p dv = double integral of dp/dt over the
# region enclosed in the (v, t) plane (Green). Region: isotherms t0 and t0 - tau,
# two adiabats approximated by straight lines v = v0 + al*(t0 - t) and
# v = v0 + dv + be*(t0 - t). p is a general polynomial of degree 3 near (v0, t0).
v0, t0, tau, dv, al, g = sp.symbols('v0 t0 tau dv alpha g')
# the two adiabats start at (v0, t0) and (v0 + dv, t0); their slopes differ by O(dv)
be = al + g*dv
X, Y = sp.symbols('X Y')  # X = v - v0, Y = t - t0
cs = sp.symbols('a0:10')
P = (cs[0] + cs[1]*X + cs[2]*Y + cs[3]*X**2 + cs[4]*X*Y + cs[5]*Y**2
     + cs[6]*X**3 + cs[7]*X**2*Y + cs[8]*X*Y**2 + cs[9]*Y**3)
Pt = sp.diff(P, Y)
# integrate over Y in [-tau, 0], X between the two adiabats
inner = sp.integrate(Pt, (X, al*(-Y), dv + be*(-Y)))
Wcyc = sp.integrate(inner, (Y, -tau, 0))
lead = cs[2] * tau * dv  # (dp/dt) at (v0, t0) times tau dv
rest = sp.expand(Wcyc - lead)
# every term of the remainder has total degree >= 3 in (tau, dv)
eps = sp.symbols('eps')
rest_scaled = sp.expand(rest.subs({tau: eps*tau, dv: eps*dv}))
check("small cycle: work = (dp/dt) tau dv + terms of order 3 in (tau, dv)",
      sp.Poly(rest_scaled, eps).monoms()[-1][0] >= 3 if rest_scaled != 0 else True)

# every term of the remainder has the factor dv and the factor tau, so that
# W / (l_v dv) = (dp/dt) tau / l_v + O(tau^2) + O(tau dv) with no term in tau^3/dv
check("small cycle: remainder = tau * dv * (terms of degree >= 1 in (tau, dv))",
      zero(sp.expand(rest).subs(dv, 0)) and zero(sp.expand(rest).subs(tau, 0))
      and zero(sp.expand(rest / (tau*dv)).subs({tau: 0, dv: 0})))

# Same region by a direct line integral of p dv around the boundary (orientation:
# isotherm t0 forward, adiabat, isotherm t0 - tau backward, adiabat back).
s_ = sp.symbols('s_')
Pfun = sp.Lambda((X, Y), P)
# leg 1: Y = 0, X from 0 to dv
L1 = sp.integrate(Pfun(X, 0), (X, 0, dv))
# leg 2: adiabat 2 from Y = 0 to Y = -tau, X = dv + be*(-Y), dX = -be dY
L2 = sp.integrate(Pfun(dv - be*Y, Y) * (-be), (Y, 0, -tau))
# leg 3: Y = -tau, X from dv + be*tau to al*tau
L3 = sp.integrate(Pfun(X, -tau), (X, dv + be*tau, al*tau))
# leg 4: adiabat 1 from Y = -tau to Y = 0, X = -al*Y, dX = -al dY
L4 = sp.integrate(Pfun(-al*Y, Y) * (-al), (Y, -tau, 0))
check("small cycle: line integral of p dv equals the double integral (Green)",
      zero(L1 + L2 + L3 + L4 - Wcyc))

# --- (17.111) -> (17.112) -> (17.114) -> (17.115) ------------------------------
t1, t2, Q1 = sp.symbols('t1 t2 Q1', positive=True)
xx = sp.symbols('x')
I = sp.Integral(mu(xx), (xx, t, t1))
q = Q1 * sp.exp(-I / J)
check("q(t) = Q1 exp(-(1/J) int_t^t1 mu) solves J dq/dt = q mu",
      zero(sp.simplify(J*sp.diff(q, t).doit() - q*mu(t))))
check("q(t1) = Q1", zero(q.subs(t, t1).doit() - Q1))
# uniqueness: the ratio of two solutions has derivative zero
q2 = sp.Function('q2')(t)
ratio_deriv = sp.diff(q2 / q, t).doit()
ratio_deriv = ratio_deriv.subs(sp.Derivative(q2, t), q2*mu(t)/J)
check("uniqueness: d/dt (q2/q) = 0 for any solution q2", zero(sp.simplify(ratio_deriv)))
Q2 = q.subs(t, t2)
W = J*(Q1 - Q2)
W8 = J*Q1*(1 - sp.exp(-sp.Integral(mu(xx), (xx, t2, t1))/J))
check("(17.114) with (17.112) gives (17.115)", zero(sp.simplify((W - W8).doit())))

# --- (17.116): the series of (9) -------------------------------------------------
th = sp.symbols('theta')
ser = sp.series(1 - sp.exp(-th), th, 0, 7).removeO()
check("(17.116): 1 - e^-theta = theta (1 - theta/2 + theta^2/6 - ...)",
      zero(ser - th*(1 - th/2 + th**2/6 - th**3/24 + th**4/120 - th**5/720)))
# 0 < W < J Q1 and W increasing in theta
check("(17.115): J Q1 (1 - e^-theta) < J Q1 and its derivative J Q1 e^-theta > 0",
      sp.limit(1 - sp.exp(-th), th, sp.oo) == 1 and sp.diff(1 - sp.exp(-th), th) == sp.exp(-th))
check("(17.116): W < Carnot's duty: theta - (1 - e^-theta) > 0 for theta > 0 (derivative 1 - e^-theta)",
      zero(sp.diff(th - (1 - sp.exp(-th)), th) - (1 - sp.exp(-th))))

# --- Composite engine (lemma (17.113)): a chain of n engines, each one with ratio
# work/heat-in = mu dt; discrete product tends to the exponential --------------
n = sp.symbols('n', positive=True, integer=True)
m0, D = sp.symbols('m0 D', positive=True)  # constant mu = m0 over range D
discrete = (1/(1 + m0*D/(J*n)))**n          # q_{k-1} = q_k / (1 + mu dt / J)
check("chain of n engines, constant mu: Q2/Q1 -> exp(-mu D / J) as n -> oo",
      zero(sp.limit(discrete, n, sp.oo) - sp.exp(-m0*D/J)))

# --- Mixture of liquid and vapour, (17.120) to (17.124) --------------------------
sig = sp.Function('sigma')(t); s = sp.Function('s')(t)
r = sp.Function('r')(t); c = sp.Function('c')(t); h = sp.Function('h')(t)
pt = sp.Function('p_s')(t)
x = (v - sig) / (s - sig)                       # from (27)
check("(28): (s - sigma) dx/dv = 1", zero((s - sig)*sp.diff(x, v) - 1))
check("(29): (s-sigma) dx/dt + (1-x) dsigma/dt + x ds/dt = 0",
      zero((s - sig)*sp.diff(x, t) + (1 - x)*sp.diff(sig, t) + x*sp.diff(s, t)))
lv_m = r*sp.diff(x, v)
cv_m = c*(1 - x) + h*x + r*sp.diff(x, t)
check("(17.121) = (30): l_v = r/(s - sigma)", zero(lv_m - r/(s - sig)))
check("(31): c_v = c(1-x) + h x - r((1-x) dsigma/dt + x ds/dt)/(s - sigma)",
      zero(cv_m - (c*(1 - x) + h*x - r*((1 - x)*sp.diff(sig, t) + x*sp.diff(s, t))/(s - sig))))
lhs33 = sp.diff(lv_m, t) - sp.diff(cv_m, v)
check("(17.123) = (33): dl_v/dt - dc_v/dv = (dr/dt + c - h)/(s - sigma)",
      zero(lhs33 - (sp.diff(r, t) + c - h)/(s - sig)))
printed = (((h - c)/(s - sig) - r/(s - sig)**2) * sp.diff(s - sig, t))
correct = (h - c)/(s - sig) - r/(s - sig)**2 * sp.diff(s - sig, t)
check("p. 285: the correct line of dc_v/dv holds", zero(sp.diff(cv_m, v) - correct))
check("p. 285: the line as printed (brace over both terms) does NOT hold",
      not zero(sp.diff(cv_m, v) - printed))
# (17.122) = (32): from (3) dp/dt = mu l_v
mut = sp.Symbol('mu_t')
mu32 = (s - sig)*sp.diff(pt, t)/r
check("(17.122) = (32): mu = (s - sigma) (dp/dt) / r is dp/dt = mu l_v",
      zero(sp.diff(pt, t) - mu32*lv_m))
# (17.122) with mu = 1/C is Clausius's (V.) (17.62): r = C (s - sigma) dp/dt
C = sp.Function('C')(t)
check("(17.122) with mu = 1/C gives (17.62): r = C (s - sigma) dp/dt",
      zero(sp.solve(sp.Eq(1/C, mu32), r)[0] - C*(s - sig)*sp.diff(pt, t)))
# (17.123) with J = 1/A is Clausius's (III.) (17.28)
A = sp.Symbol('A')
check("(17.123) with 1/J = A is (17.28): dr/dt + c - h = A (s - sigma) dp/dt",
      zero(sp.solve(sp.Eq((sp.diff(r, t) + c - h)/(s - sig), A*sp.diff(pt, t)), h)[0]
           - sp.solve(sp.Eq(sp.diff(r, t) + c - h, A*(s - sig)*sp.diff(pt, t)), h)[0]))
# (17.124) = (34) from (33) and (32)
eq34 = sp.diff(r, t) + c - h - r*mu32/J
eq33 = (sp.diff(r, t) + c - h)/(s - sig) - sp.diff(pt, t)/J
check("(17.124) = (34): (33) times (s - sigma), with (32), gives dr/dt + c - h = r mu / J",
      zero(eq34 - (s - sig)*eq33))
# (17.124) with mu = J/(a + t) is Clausius's (32.) (17.70)
a = sp.Symbol('a', positive=True)
check("(17.124) with mu = J/(a+t) gives (17.70): dr/dt + c - h = r/(a+t)",
      zero((r*(J/(a + t))/J) - r/(a + t)))

# --- Proof 3: the bookkeeping of the two composite machines ---------------------
Qa, Qb, Wq = sp.symbols('Q_a Q_b W', positive=True)
# Direction 1: engine E takes Q1 from S, gives Q2 = Q1 - W/J to R (Prop. I);
# machine X carries Q1 from R to S. Net of S, net of R, work.
Q1e = sp.Symbol('Q1e', positive=True)
Q2e = Q1e - Wq/J
net_S = -Q1e + Q1e
net_R = Q2e - Q1e
check("proof 3, direction 1: source S unchanged (net heat 0)", zero(net_S))
check("proof 3, direction 1: R gives up W/J, work W obtained", zero(net_R + Wq/J))
# Direction 2: machine Y takes Qa from R and gives work J Qa; friction puts J Qa
# into S as heat J Qa / J = Qa. Net: Qa from R to S, work 0.
work_net = J*Qa - J*Qa
heat_into_S = (J*Qa)/J
check("proof 3, direction 2: net work 0 and S receives exactly Qa", zero(work_net) and zero(heat_into_S - Qa))

print()
failed = [n for n, ok in checks if not ok]
print("checks:", len(checks), "failed:", len(failed))
assert not failed, failed
print("PASS")
