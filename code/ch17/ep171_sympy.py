"""Episode 17.1: SymPy checks of every derivation written in ch17/ep171.md.

Rankine's symbols are mapped to the chapter symbols of CH17-FRAME.md:
tau -> T, C -> a, n -> nR, mu -> mR, M -> MR, b -> bR, k -> kR,
P -> p, V -> v, Q (actual heat) -> Qa, U -> Ur, Q' -> Qp, Pi -> W,
k-fraktur -> cr, 1/(C n M) -> R. Output is ASCII only; the script asserts
each identity and prints PASS. Run: python code/ch17/ep171_sympy.py
"""
import sympy as sp

ok = []


def zero(name, expr):
    e = sp.simplify(expr)
    good = e == 0
    ok.append(good)
    print("%-66s %s" % (name, "ok" if good else "FAIL: " + str(e)))


T, v, a, nR, mR, MR, bR, kR, g, w, kap = sp.symbols(
    'T v a n_R m_R M_R b_R k_R g w kappa', positive=True)

# 1. (XII.) from (IX.), (X.), (XI.), p. 152-153
w2 = sp.solve(sp.Eq(T, a * nR * mR * bR * (w**2 / (3 * g * bR) + 1)), w**2)[0]
v2 = kR * w2                       # (X.)
Qa = v2 / (2 * g)                  # (XI.), unit weight
zero("(XII.): Q = 3k/(2 C n mu) (T - C n mu b)",
     Qa - 3 * kR / (2 * a * nR * mR) * (T - a * nR * mR * bR))
cr = sp.diff(Qa, T)
zero("(XIII.): real specific heat dQ/dT = 3k/(2 C n mu)", cr - 3 * kR / (2 * a * nR * mR))
R = 1 / (a * nR * MR)
N = 2 * mR / (3 * kR * MR)          # (14.)
zero("(14.): c_r = 1/(C n M N), so N = R/c_r", cr - R / N)

# 2. [p159-d] -> [p160-a], p. 159-160
Rr, u, D, psi, dR, du, dD, Qs = sp.symbols('Rr u D psi dR du dD Qs', positive=True)
lhs = -8 * sp.pi * Rr**2 * mR / (kR * MR) * Qs * D * u * psi * (u * dR + Rr * du)
lhs = lhs.subs(dR, -Rr * dD / (3 * D))                 # dR/R = -dD/(3D)
rhs = Qs * MR * 2 * mR / (kR * MR) * psi * u**2 * (dD / D - 3 * du / u)
zero("[p160-a] with dR/R = -dD/(3D), M = 4 pi R^3 D/3",
     (lhs - rhs).subs(MR, 4 * sp.pi * Rr**3 * D / 3))

# 3. (6.) from (2.), (3.), [p160-b], [p161-b], p. 160-161
dT_, dD_, UD, UT = sp.symbols('dT dD U_D U_T')
Q3 = 3 * kR / (2 * a * nR * mR) * (T - kap)            # (3.)
dQp = 2 * Q3 * mR / (kR * MR) * (dD_ / D * sp.Rational(1, 3)
                                 + sp.Rational(1, 3) * (dT_ * UT + dD_ * UD))
six = (T - kap) / (a * nR * MR) * (dD_ * (1 / D + UD) + dT_ * UT)
zero("(6.), first form", dQp - six)
dV_, UV = sp.symbols('dV U_V')
# D = 1/V: dD = -dV/V^2 ; U_D dD = U_V dV
six_V = -(T - kap) / (a * nR * MR) * (dV_ * (1 / v - UV) - dT_ * UT)
zero("(6.), second form (V = 1/D)",
     six.subs({D: 1 / v, dD_: -dV_ / v**2, UD: UV * (-v**2)}) - six_V)

# 4. (9.) from the small cycle (8.), p. 162-163
U = sp.Function('U')(T, v)
p = sp.Function('p')(T, v)
heat_T = cr - (T - kap) * R * sp.diff(U, T)               # coefficient of dT in heat received
heat_v = (T - kap) * R * (1 / v - sp.diff(U, v))          # coefficient of dv
green = sp.diff(heat_v, T) - sp.diff(heat_T, v)
zero("Green: curl of the heat form = R (1/v - dU/dv)", green - R * (1 / v - sp.diff(U, v)))
# Rankine's four legs, expanded to second order (Layer 1). U and p are taken as
# general cubic polynomials in (T, v) with symbolic coefficients, so that the
# expansion is a polynomial identity.
e = sp.symbols('e')
dT, dv = sp.symbols('delta_T delta_v')
cu = sp.symbols('u0:10')
cp = sp.symbols('q0:10')
mons = [1, T, v, T**2, T*v, v**2, T**3, T**2*v, T*v**2, v**3]
Upol = sum(ci * mi for ci, mi in zip(cu, mons))
ppol = sum(ci * mi for ci, mi in zip(cp, mons))
hT = (cr - (T - kap) * R * sp.diff(Upol, T))
hv = (T - kap) * R * (1 / v - sp.diff(Upol, v))
f = lambda expr, TT, vv: expr.subs({T: TT, v: vv}, simultaneous=True)
leg_heat = (f(hT, T, v) * dT + f(hv, T + dT, v) * dv
            - f(hT, T, v + dv) * dT - f(hv, T, v) * dv)
leg_work = f(ppol, T + dT, v) * dv - f(ppol, T, v) * dv
tot = sp.expand((leg_heat - leg_work).subs({dT: e * dT, dv: e * dv}))
second = sp.series(tot, e, 0, 3).removeO().coeff(e, 2)
target = (R * (1 / v - sp.diff(Upol, v)) - sp.diff(ppol, T)) * dT * dv
zero("four legs of p. 162-163 to second order give (9.)", sp.expand(second - target))
third = sp.series(tot, e, 0, 4).removeO().coeff(e, 3)
print("   third-order remainder is not zero in general (dropped by Rankine):", sp.simplify(third) != 0)

# 5. (13.)-(20.) for a perfect gas, U = kappa/T, dU/dv = 0, p v = R T
dvdT = sp.symbols('dvdT')
K = cr + (T - kap) * R * (dvdT * (1 / v - 0) - sp.diff(kap / T, T))  # (15.) in chapter symbols
KP = K.subs(dvdT, v / T)
KV = K.subs(dvdT, 0)
zero("(18.): K_P = c_r {1 + N (1 - kappa^2/T^2)}", KP - cr * (1 + N * (1 - kap**2 / T**2)))
zero("(18.): K_V = c_r {1 + N (kappa/T - kappa^2/T^2)}", KV - cr * (1 + N * (kap / T - kap**2 / T**2)))
pgas = R * T / v
zero("(20.): kappa -> 0 gives K = c_r + p dv/dT", K.subs(kap, 0) - (cr + pgas * dvdT))
zero("(21.): K_P/K_V = 1 + N at kappa = 0", (KP / KV).subs(kap, 0) - (1 + N))

# 6. (30.): K_S along saturation, p = exp(alpha' - beta'/T - gamma'/T^2), p v = R T
al, be, ga = sp.symbols("alpha' beta' gamma'", positive=True)
psat = sp.exp(al - be / T - ga / T**2)
vsat = R * T / psat
KS1 = cr + psat * sp.diff(vsat, T)
KS2 = cr * (1 + N * T / vsat * sp.diff(vsat, T))
KS3 = cr * (1 + N * (1 - T / psat * sp.diff(psat, T)))
KS4 = R * (1 / N + 1 - be / T - 2 * ga / T**2)
zero("(30.) form 1 = form 2", KS1 - KS2)
zero("(30.) form 2 = form 3", KS2 - KS3)
zero("(30.) form 3 = form 4", KS3 - KS4)
zero("(29.): (T/p) dp/dT = beta'/T + 2 gamma'/T^2", T / psat * sp.diff(psat, T) - (be / T + 2 * ga / T**2))

# 7. (43.), (44.), p. 177-178
L, m, X = sp.symbols('L m X', positive=True)     # X = beta'/T + 2 gamma'/T^2
dTs, dVs = sp.symbols('dTs dVs')
# along saturation: dv/v = (1 - X) dT/T  (from (17.) with T p'/p = X)
dT_sat = sp.solve(sp.Eq(dVs / v, (1 - X) * dTs / T), dTs)[0]
zero("[p178-a]: dT = -(T/v) dv / (X - 1)", dT_sat - (-(T / v) * dVs / (X - 1)))
KSdT = cr * (dT_sat + N * T / v * dVs)           # [p177-b]
dm_over_m = -KSdT / L                            # [p177-a]
zero("(43.)", dm_over_m - (-(cr * T / L) * (N - 1 / (X - 1)) * dVs / v))
nu = (cr * T / L) * (N - 1 / (X - 1))
dlogV_dlogP = ((1 - X) / X)
zero("(44.): dlog v/dlog p = -1 + 1/X", dlogV_dlogP - (-1 + 1 / X))
zero("(44.): dlog m/dlog p = nu (1 - 1/X)", (-nu) * dlogV_dlogP - nu * (1 - 1 / X))
zero("(44.): dlog S/dlog p = -(1-nu)(1-1/X)", (1 - nu) * dlogV_dlogP + (1 - nu) * (1 - 1 / X))

# 8. Proof 6: the saturation cycle (Rankine (31.), p. 173) with the premise (17.6)
t, t0, t1, A, tt = sp.symbols('t t0 t1 A tt')
P = sp.Function('p')(t)
s_ = sp.Function('s')(t)
sg = sp.Function('sigma')(t)
r = sp.Function('r')(t)
c = sp.Function('c')(t)
h = sp.Function('h')(t)
Fw = P * (s_ - sg)
# work of the four legs from t0 to t1:
#   liquid: int p dsigma ; evaporation at t1: F(t1) ; vapour back: -int p ds ; condensation at t0: -F(t0)
W_cycle = Fw.subs(t, t1) - Fw.subs(t, t0) - sp.Integral((P * sp.diff(s_ - sg, t)).subs(t, tt), (tt, t0, t1))
W_claim = sp.Integral((sp.diff(P, t) * (s_ - sg)).subs(t, tt), (tt, t0, t1))
zero("Lemma: work of the saturation cycle = int (s - sigma) dp/dt dt",
     sp.diff(W_cycle - W_claim, t1).doit())
zero("Lemma at t1 = t0: both sides vanish", (W_cycle - W_claim).subs(t1, t0).doit())
Q_cycle = sp.Integral(c.subs(t, tt), (tt, t0, t1)) + r.subs(t, t1) - sp.Integral(h.subs(t, tt), (tt, t0, t1)) - r.subs(t, t0)
first_law = Q_cycle - A * W_claim                     # = 0 for every t1, by (17.6)
d1 = sp.diff(first_law, t1).doit().subs(t1, t)
zero("d/dt1 of the cycle equation: dr/dt + c - h - A (s-sigma) dp/dt",
     d1 - (sp.diff(r, t) + c - h - A * (s_ - sg) * sp.diff(P, t)))
lam = r + sp.Integral(c.subs(t, tt), (tt, 0, t))
h_solved = sp.solve(sp.Eq(d1, 0), h)[0]
zero("(17.15): h = dlambda/dt - A (s - sigma) dp/dt",
     h_solved - (sp.diff(lam, t).doit() - A * (s_ - sg) * sp.diff(P, t)))

# 9. Rankine's (31.) -> (32.) for a perfect-gas vapour (used for c_r and N of steam)
Vs = sp.Function('V')(t)          # vapour volume on saturation
vl = sp.Function('vl')(t)         # liquid volume
crs, Rs, KL = sp.symbols('c_r R_s K_L')
Ps = Rs * (t) / Vs                 # p V = R T with T written t here (absolute)
# heat of leg 3 with K_S = c_r + p dV/dT, from t1 down to t0:
leg3 = -sp.Integral((crs + Ps * sp.diff(Vs, t)).subs(t, tt), (tt, t0, t1))
lhs31 = sp.Function('L')(t1) - sp.Function('L')(t0) + KL * (t1 - t0) + leg3
rhs31 = (Ps * (Vs - vl)).subs(t, t1) - (Ps * (Vs - vl)).subs(t, t0) \
    + sp.Integral((Ps * sp.diff(vl, t)).subs(t, tt), (tt, t0, t1)) \
    - sp.Integral((Ps * sp.diff(Vs, t)).subs(t, tt), (tt, t0, t1))
# (32.): L1 - L0 + (K_L - c_r(1+N))(t1-t0) = -p1 v1 + p0 v0 + int p dv,  with c_r N = R_s
lhs32 = sp.Function('L')(t1) - sp.Function('L')(t0) + (KL - crs - Rs) * (t1 - t0)
rhs32 = -(Ps * vl).subs(t, t1) + (Ps * vl).subs(t, t0) + sp.Integral((Ps * sp.diff(vl, t)).subs(t, tt), (tt, t0, t1))
zero("(31.) -> (32.) for p V = R T", sp.diff((lhs31 - rhs31) - (lhs32 - rhs32), t1).doit())
zero("(31.) -> (32.) at t1 = t0", ((lhs31 - rhs31) - (lhs32 - rhs32)).subs(t1, t0).doit())

# 10. (17.16): A s dp/dt = A R_s x when s = R_s T/p and x = (T/p) dp/dT
Tq, pq, xq, RSq = sp.symbols('Tq pq xq RSq', positive=True)
zero("A s dp/dT = A R_s x", (RSq * Tq / pq) * (pq * xq / Tq) - RSq * xq)

print()
if all(ok):
    print("PASS (%d identities)" % len(ok))
else:
    print("FAIL: %d of %d" % (ok.count(False), len(ok)))
    raise SystemExit(1)
