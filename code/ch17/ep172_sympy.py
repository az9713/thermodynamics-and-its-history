"""Episode 17.2 (Clausius 1850, Annalen Bd. 79, No. 3, p. 368-397): SymPy checks.

Each derivation of ch17/ep172.md is checked here. Chapter notation (CH17-FRAME.md):
  heat received   dQ = l_v dv + c_v dt      (Clausius: (dQ/dv) dv + (dQ/dt) dt)
  vapour fraction x (unit total mass)       (Clausius: vapour mass m, liquid mass mu)
  c_liq = specific heat of the liquid        (Clausius: c)
Proof 1 (17.26) is checked with GENERAL symbolic Taylor coefficients of order 0, 1
and 2 (no random numbers), so the second-order result holds for every C^2 form:
the Taylor terms of order 3 and higher change only terms of order e^3.
Run: python code/ch17/ep172_sympy.py   (prints PASS at the end)
"""
import sympy as sp

e = sp.symbols('e', positive=True)          # size parameter of the small cycle
al, be = sp.symbols('alpha beta', positive=True)   # dv = e*alpha, dt = e*beta
x, y = sp.symbols('x y')                    # x = v - v0, y = t - t0 (local coordinates)

def taylor2(name):
    """General polynomial of order 2 in (x, y) with free symbolic coefficients."""
    c = sp.symbols(name + '0 ' + name + 'x ' + name + 'y ' + name + 'xx ' + name + 'xy ' + name + 'yy')
    f = c[0] + c[1]*x + c[2]*y + c[3]*x**2/2 + c[4]*x*y + c[5]*y**2/2
    return f, c

def ser2(E):
    """Series in e up to and including e^2."""
    return sp.expand(sp.series(E, e, 0, 3).removeO())

def adiabat(L, K, x0):
    """Curve L dx + K dy = 0 through (x0, 0), as a series in y to order y^2.
    dx/dy = phi = -K/L; x(y) = x0 + phi*y + (phi_y + phi*phi_x)/2 * y^2."""
    phi = -K / L
    a1 = phi.subs({x: x0, y: 0})
    a2 = (sp.diff(phi, y) + phi*sp.diff(phi, x)).subs({x: x0, y: 0}) / 2
    # y is of order e: keep a1 to order e^1 and a2 to order e^0. The dropped terms are
    # of order e^3 in x(y); they change each isothermal heat (and each cycle
    # integral) only at order e^3, beyond the order e^2 that is checked; this keeps the
    # integrands polynomial, so SymPy integrates them quickly.
    a1 = sp.series(a1, e, 0, 2).removeO()
    a2 = sp.series(a2, e, 0, 1).removeO()
    return x0 + a1*y + a2*y**2

def cycle(F, G, L, K):
    """Integral of the form F dx + G dy around the small cycle a->b->c->d->a:
    a=(0,0); ab: isotherm y=0 to x=dv; bc: adiabat of (L,K) from b down to y=-dt;
    cd: isotherm y=-dt back to the adiabat through a; da: that adiabat up to a.
    Returns (value, xc, xd), with xc, xd the volumes of c and d."""
    dv, dt = e*al, e*be
    Xb = adiabat(L, K, dv)            # adiabat through b, as x(y)
    Xa = adiabat(L, K, 0)             # adiabat through a
    xc, xd = Xb.subs(y, -dt), Xa.subs(y, -dt)
    ab = sp.integrate(F.subs(y, 0), (x, 0, dv))
    bc = sp.integrate((F.subs(x, Xb)*sp.diff(Xb, y) + G.subs(x, Xb)), (y, 0, -dt))
    cd = sp.integrate(F.subs(y, -dt), (x, xc, xd))
    da = sp.integrate((F.subs(x, Xa)*sp.diff(Xa, y) + G.subs(x, Xa)), (y, -dt, 0))
    return ab + bc + cd + da, xc, xd

ok = []
def check(name, cond):
    ok.append((name, bool(cond)))
    print(('ok   ' if cond else 'FAIL ') + name)

# ---------------------------------------------------------------- proof 1, gas form
L, Lc = taylor2('L')        # l_v (heat per unit volume at constant t)
K, Kc = taylor2('K')        # c_v (heat per degree at constant v)
P, Pc = taylor2('P')        # p (pressure)
L0, Lx, Ly = Lc[0], Lc[1], Lc[2]
K0, Kx, Ky = Kc[0], Kc[1], Kc[2]
dv, dt = e*al, e*be

# heat of the cycle: on the adiabats L dx + K dy = 0 to the order kept, so the cycle
# integral of the heat form is (heat in on ab) - (heat out on cd).
Qcyc, xc, xd = cycle(L, K, L, K)
check("(17.22)/(17.26): heat consumed = (dl_v/dt - dc_v/dv) dv dt + O(e^3)",
      sp.simplify(ser2(Qcyc) - (Ly - Kx)*dv*dt) == 0)

Qin = sp.integrate(L.subs(y, 0), (x, 0, dv))
Qout = sp.integrate(L.subs(y, -dt), (x, xd, xc))
check("heat in - heat out on the two isotherms = cycle integral (to e^2)",
      sp.simplify(ser2(Qin - Qout) - ser2(Qcyc)) == 0)
check("[p504-b] in chapter form: heat out = heat in - (dl_v/dt - dc_v/dv) dv dt (to e^2)",
      sp.simplify(ser2(Qout) - (ser2(Qin) - (Ly - Kx)*dv*dt)) == 0)

# Clausius's auxiliary volumes, first and second order
delta_v = xd                # e h = delta v
dpv = xc - xd               # h g = d'v
deltap_v = xc - dv          # f g = delta' v
check("delta v = (c_v/l_v) dt + O(e^2)  [p383-b]",
      sp.simplify(sp.expand(sp.series(delta_v, e, 0, 2).removeO()) - K0/L0*dt) == 0)
check("delta'v - delta v = d(c_v/l_v)/dv * dv dt + O(e^3) (adiabat curvature cancels)",
      sp.simplify(ser2(deltap_v - delta_v) - sp.diff(K/L, x).subs({x: 0, y: 0})*dv*dt) == 0)
check("d'v = dv + d(c_v/l_v)/dv * dv dt + O(e^3)  [p383-a]",
      sp.simplify(ser2(dpv) - (dv + sp.diff(K/L, x).subs({x: 0, y: 0})*dv*dt)) == 0)
# Clausius's (2.): first-order heats on each isotherm; the half-terms cancel to e^2
clausius2 = L0*dv - (L0 + Lx*sp.expand(sp.series(delta_v, e, 0, 2).removeO()) - Ly*dt)*dpv
check("Clausius (2.) with these volumes = (17.22) to e^2",
      sp.simplify(ser2(clausius2) - (Ly - Kx)*dv*dt) == 0)
check("true heat in - Clausius's first-order heat in = (1/2) dl_v/dv dv^2 (cancels in the cycle)",
      sp.simplify(ser2(Qin) - L0*dv - Lc[1]*dv**2/2) == 0)

# work of the cycle: integral of p dv (form F = p, G = 0)
Wcyc, _, _ = cycle(P, sp.Integer(0), L, K)
check("(17.26): work = dp/dt dv dt + O(e^3) (clockwise cycle, Green's theorem sign)",
      sp.simplify(ser2(Wcyc) - Pc[2]*dv*dt) == 0)

# gas: p = R(a+t)/v; bk exact; (17.21)
R, a, v, t, A = sp.symbols('R a v t A', positive=True)
pg = R*(a + t)/v
check("(17.21): bk = p(v,t) - p(v,t-dt) = R dt / v exactly",
      sp.simplify(pg - pg.subs(t, t - sp.Symbol('dt')) - R*sp.Symbol('dt')/v) == 0)
check("(17.21): dp/dt * dv dt = R dv dt / v", sp.simplify(sp.diff(pg, t) - R/v) == 0)

# (17.23) -> (17.24): ratio of (17.22) to (17.21) equals A
lv = sp.Function('l_v')(v, t); cv = sp.Function('c_v')(v, t)
consumed = sp.diff(lv, t) - sp.diff(cv, v)
eq24 = sp.Eq(consumed / (R/v), A)
check("(17.24): from (17.23): dl_v/dt - dc_v/dv = A R / v",
      sp.simplify(sp.solve(eq24, sp.diff(lv, t))[0] - (sp.diff(cv, v) + A*R/v)) == 0)

# (17.25) => (17.24) for every U
U = sp.Function('U')(v, t)
lvU = sp.diff(U, v) + A*R*(a + t)/v
cvU = sp.diff(U, t)
check("(17.25) => (17.24) for each U(v,t) of class C^2",
      sp.simplify(sp.diff(lvU, t) - sp.diff(cvU, v) - A*R/v) == 0)
# converse on a rectangle: U from the path integral is a potential (example form)
v0, t0, vv, tt = sp.symbols('v0 t0 vv tt', positive=True)
Phi = v**2*t + sp.sin(t)*sp.log(v) + t**3          # any C^2 function
g = sp.diff(Phi, v); k = sp.diff(Phi, t)              # closed form g dv + k dt
lv_ex = g + A*R*(a + t)/v; cv_ex = k                  # satisfies (17.24)
check("example form satisfies (17.24)",
      sp.simplify(sp.diff(lv_ex, t) - sp.diff(cv_ex, v) - A*R/v) == 0)
Ucon = (sp.integrate((lv_ex - A*R*(a + t)/v).subs(v, vv), (vv, v0, v))
        + sp.integrate(cv_ex.subs({v: v0, t: tt}), (tt, t0, t)))
check("converse: U_v = l_v - A R (a+t)/v", sp.simplify(sp.diff(Ucon, v) - (lv_ex - A*R*(a + t)/v)) == 0)
check("converse: U_t = c_v", sp.simplify(sp.diff(Ucon, t) - cv_ex) == 0)

# ---------------------------------------------------------------- proof 1, vapour form
# coordinates (x, y) = (vapour fraction - x0, t - t0); heat form
#   dQ = r(t) dx + [(1 - X) c_liq(t) + X h(t)] dt,  X = x0 + x
x0 = sp.symbols('x0', positive=True)
r0, r1, r2, c0, c1, c2, h0, h1, h2 = sp.symbols('r0 r1 r2 c0 c1 c2 h0 h1 h2')
rr = r0 + r1*y + r2*y**2/2
cl = c0 + c1*y + c2*y**2/2
hh = h0 + h1*y + h2*y**2/2
Lvap = rr
Kvap = (1 - (x0 + x))*cl + (x0 + x)*hh
Qv, _, _ = cycle(Lvap, Kvap, Lvap, Kvap)
check("(17.27): vapour heat consumed = (dr/dt + c_liq - h) dx dt + O(e^3)",
      sp.simplify(ser2(Qv) - (r1 + c0 - h0)*dv*dt) == 0)
# work: V = sigma(t) + X (s(t) - sigma(t)), p = p(t); form p dV = p (s-sigma) dx + p (sigma' + X(s'-sigma')) dt
p0, p1, p2, s0, s1, s2, g0, g1, g2 = sp.symbols('p0 p1 p2 s0 s1 s2 g0 g1 g2')
pp = p0 + p1*y + p2*y**2/2
ss = s0 + s1*y + s2*y**2/2           # s
sg = g0 + g1*y + g2*y**2/2           # sigma
Fw = pp*(ss - sg)
Gw = pp*(sp.diff(sg, y) + (x0 + x)*(sp.diff(ss, y) - sp.diff(sg, y)))
Wv, _, _ = cycle(Fw, Gw, Lvap, Kvap)
check("(17.27): vapour work = (s - sigma) dp/dt dx dt + O(e^3)",
      sp.simplify(ser2(Wv) - (s0 - g0)*p1*dv*dt) == 0)

# Clausius's own elimination p. 389 (Layer 1), chapter symbols: dx, dx' (= d'm), etc.
r, rp, c, h, mu, m, dm, d = sp.symbols('r rp c h mu m dm d')
dlm, dlpm, dpm = sp.symbols('dlm dlpm dpm')
sol = sp.solve([sp.Eq(dm + dlpm, dpm + dlm),
                sp.Eq(r*dlm - mu*c*d - m*h*d, 0),
                sp.Eq(r*dlpm - (mu - dm)*c*d - (m + dm)*h*d, 0)], [dlm, dlpm, dpm], dict=True)[0]
check("Layer 1, p. 389: d'm = dm + (h - c)/r dm dt exactly from [p389-a..c]",
      sp.simplify(sol[dpm] - (dm + (h - c)/r*dm*d)) == 0)
k_ = sp.symbols('k_')
tr = lambda E: sp.series(sp.expand(E.subs({dm: k_*dm, d: k_*d})), k_, 0, 3).removeO().subs(k_, 1)
check("Layer 1, (6.) -> (7.): r dm - (r - r' dt) d'm = (r' + c - h) dm dt to 2nd order",
      sp.simplify(tr(r*dm - (r - rp*d)*sol[dpm]) - (rp + c - h)*dm*d) == 0)

# ---------------------------------------------------------------- (17.28) to (17.30)
tt_ = sp.symbols('t')
rf = sp.Function('r')(tt_); cf = sp.Function('c_liq')(tt_)
sf = sp.Function('s')(tt_); sgf = sp.Function('sigma')(tt_); pf = sp.Function('p')(tt_)
hf = sp.Function('h')(tt_)
u = sp.symbols('u')
lam = rf + sp.Integral(cf.subs(tt_, u), (u, 0, tt_))
h_III = sp.solve(sp.Eq(sp.diff(rf, tt_) + cf - hf, A*(sf - sgf)*sp.diff(pf, tt_)), hf)[0]
h_15 = sp.diff(lam, tt_).doit() - A*(sf - sgf)*sp.diff(pf, tt_)
check("(17.28) with lambda = r + int_0^t c_liq dt is (17.15)", sp.simplify(h_III - h_15) == 0)
check("(17.29): consumed heat (7.) = 0 gives r' + c_liq - h = 0",
      sp.solve(sp.Eq(sp.diff(rf, tt_) + cf - hf, 0), hf)[0] == sp.diff(rf, tt_) + cf)
h_30 = sp.Rational(305, 1000) - A*(sf - sgf)*sp.diff(pf, tt_)
check("(17.30): with r' + c_liq = 0.305, h = 0.305 - A(s - sigma) dp/dt",
      sp.simplify(h_III.subs(sp.diff(rf, tt_), sp.Rational(305, 1000) - cf) - h_30) == 0)

# ---------------------------------------------------------------- (17.31) to (17.35)
cgas = sp.symbols('c_v', positive=True)
Ut = sp.Function('U')(t)
# (17.31) in (17.25): dU/dv = 0, so U = U(t) and c_v = U'(t)
lv25 = sp.diff(U, v) + A*R*(a + t)/v
check("(17.31) in (17.25) gives dU/dv = 0",
      sp.solve(sp.Eq(lv25, A*R*(a + t)/v), sp.diff(U, v))[0] == 0)
# (17.33): constant p: dv/dt = R/p = v/(a+t)
pconst = sp.symbols('p', positive=True)
vp = R*(a + t)/pconst
dQdt_p = cgas + A*R*(a + t)/vp*sp.diff(vp, t)
check("(17.33): c_p = c_v + A R", sp.simplify(dQdt_p - (cgas + A*R)) == 0)
# (17.34): adiabat c_v dt + A R (a+t)/v dv = 0  ->  v^(AR/c_v) (a+t) = const
F34 = (A*R/cgas)*sp.log(v) + sp.log(a + t)
tv = sp.Function('T')(v)        # a + t as a function of v along the adiabat
ode = sp.Eq(cgas*sp.diff(tv, v) + A*R*tv/v, 0)
solT = sp.dsolve(ode, tv).rhs
check("(17.34): solution of (13) is (a+t) = C1 v^(-AR/c_v)",
      sp.simplify(solT*v**(A*R/cgas) - solT.subs(v, 1)) == 0)
kk = sp.symbols('k', positive=True)
t0s, v0s, p0s = sp.symbols('t_0 v_0 p_0', positive=True)
# with AR/c_v = k - 1: (14.), and with (I.) p v = R(a+t): (15.), (16.)
Tratio = (v0s/v)**(kk - 1)                   # (a+t)/(a+t0) by (14.)
pratio = Tratio*v0s/v                         # p/p0 = (a+t)/(a+t0) * v0/v
check("(17.34): (16.) p/p0 = (v0/v)^k", sp.simplify(pratio - (v0s/v)**kk) == 0)
check("(17.34): (15.) ((a+t)/(a+t0))^k = (p/p0)^(k-1)",
      sp.simplify(sp.expand_power_base(Tratio**kk, force=True)
                  - sp.expand_power_base(pratio**(kk - 1), force=True)) == 0)
check("(17.34): AR/c_v = c_p/c_v - 1 by (17.33)",
      sp.simplify(A*R/cgas - ((cgas + A*R)/cgas - 1)) == 0)
# (17.35): isothermal: dQ = A R (a+t) dv / v; (18.), (19.)
Q18 = A*R*(a + t0s)*sp.log(v/v0s)
check("(17.35): (18.) is the integral of (17.) at t = t0",
      sp.simplify(sp.diff(Q18, v) - A*R*(a + t0s)/v) == 0 and Q18.subs(v, v0s) == 0)
check("(17.35): (19.) with R = p0 v0/(a+t0)",
      sp.simplify(Q18.subs(R, p0s*v0s/(a + t0s)) - A*p0s*v0s*sp.log(v/v0s)) == 0)

print()
bad = [n for n, o in ok if not o]
print('%d checks, %d failed' % (len(ok), len(bad)))
assert not bad, bad
print('PASS')
