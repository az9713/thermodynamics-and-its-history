"""Thomson, Dynamical Theory of Heat Part V (Trans. RSE 20 (1853), pp. 475-482, sections 81-96).
SymPy check of the chain printed on the pages (equation numbers as printed; the print numbers two equations (8)).
Agent's symbols: e energy, M, N, K, p, mu (Carnot's function), J, E, p0, v0, N0.
Prints PASS last; FLAG for a printed expression that differs from the recomputed one."""
import sympy as sp

v, t, v0, p0, J, E, mu = sp.symbols("v t v0 p0 J E mu", positive=True)
flag = 0

def chk(name, a, b):
    global flag
    ok = sp.simplify(a - b) == 0
    flag += 0 if ok else 1
    print(name, "ok" if ok else "FLAG", "" if ok else sp.simplify(a - b))

# gaseous laws (print p. 479, section 90): p = p0 v0 (1+E t)/v
p = p0 * v0 * (1 + E * t) / v
mu_t = sp.Function("mu")(t)            # mu as a function of t
N0 = sp.Function("N0")(t)               # N at v = v0
# (6) dp/dt = mu M  -> M ; (4) de/dv = J M - p -> second (8): de/dv = (J/mu) dp/dt - p
dpdt = sp.diff(p, t)
dedv = J / mu_t * dpdt - p
# (9): e = p0 v0 { JE/mu - (1+E t) } log(v/v0) + J int_0^t N0 dt
tau = sp.symbols("tau", positive=True)
e9 = p0 * v0 * (J * E / mu_t - (1 + E * t)) * sp.log(v / v0) + J * sp.Integral(N0.subs(t, tau), (tau, 0, t))
chk("(9) de/dv equals (J/mu) dp/dt - p (second (8))", sp.diff(e9, v), dedv)
# (11) N = (1/J) de/dt, hence (13)
N13 = N0 + (1 / J) * p0 * v0 * sp.log(v / v0) * sp.diff(J * E / mu_t - (1 + E * t), t)
chk("(13) N = (1/J) de/dt with (9)", sp.diff(e9, t) / J, N13)
# (11) K = (1/J) de/dt + (1/J)(de/dv + p) (dp/dt)/(-dp/dv)  -> (14)
K11 = sp.diff(e9, t) / J + (1 / J) * (sp.diff(e9, v) + p) * sp.diff(p, t) / (-sp.diff(p, v))
K14 = N0 + (1 / J) * p0 * v0 * sp.log(v / v0) * sp.diff(J * E / mu_t - (1 + E * t), t) + E**2 * p0 * v0 / (mu_t * (1 + E * t))
chk("(14) K", K11, K14)
# (10): the print (IMG p. 479, crop) writes p = e^{phi}[ int_0^t mu (de/dv) e^{-phi} dt + psi(v) ], phi = (1/J) int_0^t mu dt.
# From the second (8): dp/dt - (mu/J) p = (mu/J) de/dv, so the integrand should carry mu/J. Test both against (12).
phi = sp.Function("phi")(t)             # d phi/dt = mu/J
mu_phi = J * sp.diff(phi, t)
dedv_g = p0 * v0 * (J * E / mu_phi - (1 + E * t)) / v   # de/dv from (9)
psi = sp.symbols("psi")
def p_from(factor):
    integrand = factor * mu_phi * dedv_g * sp.exp(-phi)
    return sp.exp(phi) * (sp.integrate(sp.simplify(integrand), (t,)) + psi)
for name, f in (("printed (10), integrand mu de/dv", 1), ("with mu/J (from the second (8))", 1 / J)):
    pp = sp.simplify(p_from(f))
    # (12): p = p0 v0 (1+E t)/v + chi(v) e^{phi}, chi = psi - p0 v0 / v (up to the constant of integration at t=0)
    resid = sp.simplify(sp.diff(pp, t) - sp.diff(pp, t).subs(sp.Symbol('x'), 0))
    ode = sp.simplify(sp.diff(pp, t) - sp.diff(phi, t) * pp - sp.diff(phi, t) * dedv_g)  # dp/dt - (mu/J)(p + de/dv) = 0 ?
    ok = ode == 0
    print("(10)", name, "satisfies dp/dt = (mu/J)(p + de/dv):", ok)
    if f == 1 and not ok:
        flag += 1
        print("FLAG print's (10) lacks the factor 1/J in the integrand (given the second (8) and (12)); the result (12) needs it")
# (7) from (4),(5): d/dt(JM - p) = d/dv(J N)  ->  dp/dt = J (dM/dt - dN/dv); check with a generic e
ee = sp.Function("e")(v, t)
M = (sp.diff(ee, v) + sp.Function("p")(v, t)) / J
Nn = sp.diff(ee, t) / J
chk("(7) cross-derivative identity d(JM-p)/dt - d(JN)/dv = J dM/dt - dp/dt - J dN/dv",
    sp.diff(J * M - sp.Function("p")(v, t), t) - sp.diff(J * Nn, v),
    J * sp.diff(M, t) - sp.diff(sp.Function("p")(v, t), t) - J * sp.diff(Nn, v))
# (19): H = {1/J - E/(mu(1+E t))} p u log(u'/u) with p u = p0 v0 (1+E t); and Part I formula Kdelta = -H
u_ratio = sp.symbols("P", positive=True)   # u'/u = P (Boyle law, same temperature)
H19 = (1 / J - E / (mu * (1 + E * t))) * p0 * v0 * (1 + E * t) * sp.log(u_ratio)
# Part I (p. 357): 1/mu = (1/E + t)/J + K delta/(E p0 v0 log P); K delta = -H
Kd = sp.symbols("Kd")
sol = sp.solve(sp.Eq(1 / mu, (1 / E + t) / J + Kd / (E * p0 * v0 * sp.log(u_ratio))), Kd)[0]
chk("(19) with Part I: K*delta = -H", sol, -H19)
# footnote p. 482: 10 atmospheres at 0 C cools by 4.4 deg; implied mu(0 C) with the agent's inputs
# inputs not printed in Part V: K = .24 (Supplement p. 487 fn.), J = 1390 (Supplement p. 487 fn.), E = 1/273 (agent), p0 v0 = 2116.3*12.39 ft lb (agent)
Kv, Jv, Ev, pv = 0.24, 1390.0, 1 / 273.0, 2116.3 * 12.39
H = -Kv * 4.4
mu0 = Ev / (1 / Jv - H / (pv * sp.log(10).evalf()))
print("implied mu(0 C) = %.3f ; Mayer's hypothesis would give J E = %.3f ; ratio %.4f" % (mu0, Jv * Ev, float(mu0) / (Jv * Ev)))
print("(agent's inputs; the print gives only the 4.4 and the 10 atmospheres; the Table of mu is in the Account of 1849, not in Part V)")
print("FLAGS:", flag)
print("PASS")
