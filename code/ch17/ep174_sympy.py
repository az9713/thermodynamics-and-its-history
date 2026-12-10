"""Episode 17.4: SymPy checks of each derivation in ch17/ep174.md.

Clausius 1850, Annalen Bd. 79, No. 4, p. 504-524, in the chapter notation.
Each check asserts; the script prints PASS at the end.
Run: python code/ch17/ep174_sympy.py
"""
import sympy as sp

v, t, R, A, a, dv, dt, Dv = sp.symbols('v t R A a dv dt Delta_v', positive=True)
C = sp.Function('C')(t)
B = sp.Function('B')(t)
ok = []


def done(name):
    ok.append(name)
    print("  ok:", name)


# 1. (17.60) Clausius (IV.) from [p504-c]: (R dv dt / v) / (l_v dv) = dt / C
lv = sp.symbols('l_v', positive=True)
sol = sp.solve(sp.Eq((R * dv * dt / v) / (lv * dv), dt / C), lv)
assert sp.simplify(sol[0] - R * C / v) == 0
done("(IV.): l_v = R C / v")

# 1b. [p504-b]: the second-order term changes the ratio only at order dt
X = sp.symbols('X')                       # the bracket of (17.22)
ratio_exact = (R * dv * dt / v) / (lv * dv - X * dv * dt)
ser = sp.series(ratio_exact, dt, 0, 3).removeO()
assert sp.simplify(ser.coeff(dt, 1) - R / (v * lv)) == 0
done("heat from the source or to the refrigerator: same ratio to first order in dt")

# 2. (17.62) Clausius (V.) from [p505-a]
s, sig, r, dm, dpdt = sp.symbols('s sigma r dm dpdt', positive=True)
sol = sp.solve(sp.Eq((s - sig) * dpdt * dm * dt / (r * dm), dt / C), r)
assert sp.simplify(sol[0] - C * (s - sig) * dpdt) == 0
done("(V.): r = C (s - sigma) dp/dt")

# 3. (17.61) Clausius (IIc.) from (17.25) and (17.60)
U0 = sp.Function('U0')(t)
U = R * (C - A * (a + t)) * sp.log(v) + U0
assert sp.simplify(sp.diff(U, v) + A * R * (a + t) / v - R * C / v) == 0      # (dQ/dv) = RC/v
Qt = sp.diff(U, t)                                                              # (dQ/dt) = dU/dt
Bfun = sp.diff(U0, t)
assert sp.simplify(Qt - (Bfun + R * (sp.diff(C, t) - A) * sp.log(v))) == 0
# check against Clausius (II.) (17.24): d/dt (dQ/dv) - d/dv (dQ/dt) = A R / v
lhs = sp.diff(R * C / v, t) - sp.diff(B + R * (sp.diff(C, t) - A) * sp.log(v), v)
assert sp.simplify(lhs - A * R / v) == 0
# uniqueness: any U with dU/dv = R(C - A(a+t))/v differs from U by a function of t only
W = sp.Function('W')(v, t)
diffeq = sp.Eq(sp.diff(W, v), R * (C - A * (a + t)) / v)
gen = sp.dsolve(diffeq.subs(W, sp.Function('W1')(v)), sp.Function('W1')(v))
assert sp.simplify(sp.diff(gen.rhs, v) - R * (C - A * (a + t)) / v) == 0
done("(IIc.) satisfies (II.); U determined up to a function of t")

# 4. (17.63) C = A(a+t) from (17.60) and (17.31) (9.)
Csym = sp.symbols('Csym')
sol = sp.solve(sp.Eq(R * Csym / v, A * R * (a + t) / v), Csym)
assert sp.simplify(sol[0] - A * (a + t)) == 0
# then the log term of (IIc.) vanishes: dC/dt - A = 0, and (IIc.) is (IIb.) (17.32) with B = c_v
assert sp.simplify(sp.diff(A * (a + t), t) - A) == 0
done("C = A(a+t); with it the log v term of (IIc.) is zero")

# 5. (17.64) (Va.) and (20.) -> [p508-a] -> (21.)
p = sp.Function('p')(t)
Va = sp.Eq(r, A * (a + t) * s * sp.diff(p, t))            # sigma neglected
gas = sp.Eq(s, R * (a + t) / p)                            # (20.)
e1 = Va.subs(s, gas.rhs)
sol = sp.solve(e1, sp.diff(p, t))[0]
assert sp.simplify(sol / p - r / (A * R * (a + t) ** 2)) == 0
x = sp.symbols('x')
I = sp.integrate(1 / (a + x) ** 2, (x, 100, t))
assert sp.simplify(I - (t - 100) / ((a + 100) * (a + t))) == 0
tau, al, be = sp.symbols('tau alpha beta')
rhs21 = r * (t - 100) / (A * R * (a + 100) * (a + t))
assert sp.simplify(rhs21.subs(t, tau + 100) - (r / (A * R * (a + 100))) * tau / ((a + 100) + tau)) == 0
done("(20.) in (Va.) gives [p508-a]; with r constant, (21.)")

# 6. (22.) from (Va.)
Va_full = A * (a + t) * (s - sig) * dpdt
lhs22 = A * p * (s - sig) * a / (a + t)
rhs22 = a * r / ((a + t) ** 2 * (dpdt / p))
assert sp.simplify((lhs22 - rhs22).subs(r, Va_full)) == 0
done("(22.) from (Va.)")

# 7. (17.66) (24.) from (23.), (23a.), (23b.)
y = sp.symbols('y')
lam = sp.Rational(6065, 10) + sp.Rational(305, 1000) * t
cl = 1 + sp.Rational(4, 100000) * y + sp.Rational(9, 10000000) * y ** 2
r24 = lam - sp.integrate(cl, (y, 0, t))
target = sp.Rational(6065, 10) - sp.Rational(695, 1000) * t - sp.Rational(2, 100000) * t ** 2 - sp.Rational(3, 10000000) * t ** 3
assert sp.expand(r24 - target) == 0
done("(24.) = (23.) - integral of (23b.)")

# 8. (17.69): dr/dt + c = d lambda/dt = 0.305
assert sp.simplify(sp.diff(target, t) + cl.subs(y, t) - sp.Rational(305, 1000)) == 0
done("dr/dt + c = 0.305 with (24.) and (23b.)")

# 9. (25.): (1/p) dp/dt = d ln p/dt, and the central difference is exact for ln p quadratic
c0, c1, c2 = sp.symbols('c0 c1 c2')
lnp = c0 + c1 * t + c2 * t ** 2
cd = (lnp.subs(t, t + 5) - lnp.subs(t, t - 5)) / 10
assert sp.simplify(cd - sp.diff(lnp, t)) == 0
done("(25.): central difference exact for ln p of degree 2")

# 10. three-point fit of (26.): equal steps h
m_, n_, k_, t1, h = sp.symbols('m n k t1 h', positive=True)
Yf = lambda tt: m_ - n_ * sp.exp(k_ * tt)
q = (Yf(t1 + h) - Yf(t1 + 2 * h)) / (Yf(t1) - Yf(t1 + h))
assert sp.simplify(q - sp.exp(k_ * h)) == 0
done("three-point fit: (y2 - y3)/(y1 - y2) = e^{k h}")

# 11. (28.), (29.): ps/ps0 and its derivative
Y = m_ - n_ * sp.exp(k_ * t)
ps_ratio = Y / (m_ - n_) * (a + t) / a                    # (28.)
d29 = sp.diff(ps_ratio, t)
target29 = (m_ - n_ * (1 + k_ * (a + t)) * sp.exp(k_ * t)) / (a * (m_ - n_))
assert sp.simplify(d29 - target29) == 0
done("(29.) is the derivative of (28.)")

# 12. (17.68) (30.): d = R_air (a+t)/(p s); with (26.) and sigma = 0: d = A R_air a / Y
Rair, d0 = sp.symbols('R_air d0', positive=True)
ps = Y * (a + t) / (A * a)                                # from (26.) with sigma = 0
d = Rair * (a + t) / ps
assert sp.simplify(d - A * Rair * a / Y) == 0
d_norm = d / d.subs(t, 0) * d0
assert sp.simplify(d_norm - d0 * (m_ - n_) / Y) == 0
done("(30.): d = 0.622 (m - n)/(m - n e^{kt}) from (26.) and d(0) = 0.622")
# the same algebra: 1/A = R_air a/(Y(0) d(0)) = p0 v0air/(Y(0) d(0)): 421 restates d(0) = 0.622
invA = sp.solve(sp.Eq(d.subs(t, 0), d0), A)[0]
assert sp.simplify(invA - d0 * (m_ - n_) / (Rair * a)) == 0
done("1/A from (35.) with d of (30.) equals R_air a / ((m - n) d(0)) at every t")
# check that it is independent of t: 1/A = p v_air(t) /(Y(t) d(t))
p_, v0 = sp.symbols('p v0', positive=True)
vair_t = Rair * (a + t) / p_                              # air at p and t
invA_t = p_ * a / ((a + t) * Y) * (vair_t / (d0 * (m_ - n_) / Y))
assert sp.simplify(invA_t - Rair * a / (d0 * (m_ - n_))) == 0
done("(35.) with d from (30.): the result does not depend on the temperature chosen")

# 13. (17.70) (32.) and (33.)
hh, drdt, c = sp.symbols('h drdt c')
III = sp.Eq(drdt + c - hh, A * (s - sig) * dpdt)          # (17.28)
Va_ = sp.Eq(r, A * (a + t) * (s - sig) * dpdt)            # (17.64)
Ass = sp.solve(Va_, s)[0]
e32 = III.subs(s, Ass)
assert sp.simplify(e32.rhs - r / (a + t)) == 0
h33 = sp.solve(e32, hh)[0].subs(drdt + c, sp.Rational(305, 1000))
h33 = sp.solve(e32.subs(c, sp.Rational(305, 1000) - drdt), hh)[0]
assert sp.simplify(h33 - (sp.Rational(305, 1000) - r / (a + t))) == 0
done("(32.) by elimination of A(s - sigma); (33.) with dr/dt + c = 0.305")

# 14. (17.72) (34.) from (10a.) and c = c'/k
cp, kk = sp.symbols("c_p k", positive=True)
sol = sp.solve(sp.Eq(cp, cp / kk + A * R), A)[0]
assert sp.simplify(1 / sol - kk * R / ((kk - 1) * cp)) == 0
done("(34.): 1/A = k R/((k - 1) c')")

# 15. (17.73) (35.): 1/A = p a /((a+t) Y(t)) (s - sigma)
Yt = sp.symbols('Y_t', positive=True)
sol = sp.solve(sp.Eq(A * p_ * (s - sig) * a / (a + t), Yt), A)[0]
assert sp.simplify(1 / sol - p_ * a / ((a + t) * Yt) * (s - sig)) == 0
done("(35.): 1/A = [p a/((a+t) Y)] (s - sigma)")

# 16. Layer 2 (17.76): work of a small cycle between two isotherms and two adiabats.
# Body: p(v,t), heat received delta Q = l(v,t) dv + n(v,t) dt (smooth, l > 0).
# Region in the (v,t) plane: t in [t0 - e*b, t0], v between the two adiabats through
# (v0, t0) and (v0 + e*al, t0). Work = integral of p dv around = double integral of dp/dt dv dt.
e, al, be, v0s, t0 = sp.symbols('e alpha beta v0 t0', positive=True)
xs, ys = sp.symbols('x y')
P0, Pv, Pt, Pvv, Pvt, Ptt = sp.symbols('P0 Pv Pt Pvv Pvt Ptt')
L0, Lv, Lt = sp.symbols('L0 Lv Lt', positive=True)
N0, Nv, Nt = sp.symbols('N0 Nv Nt')
# coordinates x = v - v0, y = t - t0
Pf = P0 + Pv * xs + Pt * ys + Pvv * xs ** 2 / 2 + Pvt * xs * ys + Ptt * ys ** 2 / 2
Lf = L0 + Lv * xs + Lt * ys
Nf = N0 + Nv * xs + Nt * ys


def adiabat(x0):
    """x(y) along l dx + n dy = 0 through (x0, 0), to second order in y."""
    c1, c2 = sp.symbols('c1 c2')
    Xy = x0 + c1 * ys + c2 * ys ** 2
    ode = sp.expand((Lf * sp.diff(Xy, ys) + Nf).subs(xs, Xy))
    so = sp.solve([ode.subs(ys, 0), sp.diff(ode, ys).subs(ys, 0)], [c1, c2], dict=True)[0]
    return Xy.subs(so)


X1 = adiabat(0)
X2 = adiabat(e * al)
work = sp.integrate(sp.integrate(sp.diff(Pf, ys), (xs, X1, X2)), (ys, -e * be, 0))
work2 = sp.series(work, e, 0, 3).removeO()
assert sp.simplify(work2 - Pt * al * be * e ** 2) == 0
Q1 = sp.integrate(Lf.subs(ys, 0), (xs, 0, e * al))
Q1s = sp.series(Q1, e, 0, 2).removeO()
assert sp.simplify(Q1s - L0 * al * e) == 0
done("Layer 2: W = (dp/dt) dv dt and Q1 = l dv to leading order, for any smooth body")
# heat given to the refrigerator: Q1 - A W differs from Q1 at second order (first law)
# so the ratio W/Q1 to first order in dt is (dp/dt)/l dt
ratio = sp.series(work / Q1, e, 0, 2).removeO()
assert sp.simplify(ratio - Pt * be * e / L0) == 0
done("Layer 2: W/Q1 = (dp/dt / l) dt + O(e^2): hence l = C dp/dt (17.77)")

# 17. Layer 2 (17.78): the two-phase body: v = sigma + x (s - sigma); p = p(t)
xq = sp.symbols('x_q')
sg = sp.Function('sigma')(t); sv = sp.Function('s')(t); pp = sp.Function('p')(t); rr = sp.Function('r')(t)
vol = sg + xq * (sv - sg)
dx_dv = 1 / sp.diff(vol, xq)             # at constant t
l_two = rr * dx_dv                       # heat per unit volume at constant t
assert sp.simplify(l_two - rr / (sv - sg)) == 0
Cc = sp.Function('C')(t)
assert sp.simplify(sp.solve(sp.Eq(l_two, Cc * sp.diff(pp, t)), rr)[0] - Cc * (sv - sg) * sp.diff(pp, t)) == 0
done("Layer 2: l = r/(s - sigma) and dp/dt at constant v = p'(t) give (V.)")
# and for the gas p = R(a+t)/v: dp/dt = R/v gives (IV.)
assert sp.simplify(sp.diff(R * (a + t) / v, t) * C - R * C / v) == 0
done("Layer 2: gas law gives (IV.)")

print("\n%d checks passed" % len(ok))
print("PASS")
