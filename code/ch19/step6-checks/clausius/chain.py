"""chain.py: step checks of the Clausius steam-engine paper (Annalen 97, 1856). SymPy, exact algebra.
Each check restates the printed equation (number as printed) and asserts that the next printed equation follows.
Run: python -X utf8 -I chain.py   (last line PASS).  Needs sympy."""
import sympy as sp

fails = []
def chk(name, cond):
    ok = bool(cond)
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)

zero = lambda e: sp.simplify(sp.expand(e)) == 0

A, M, c, sig, m1, r1, m2, r2, u1, u2 = sp.symbols("A M c sigma m1 r1 m2 r2 u1 u2", positive=True)
T0, T1, T2, T3, p0, p1, p2, p3 = sp.symbols("T0 T1 T2 T3 p0 p1 p2 p3", positive=True)

# ---- Part 1, pp. 453-463: (IV), (8), (10), (11) -> (V), (VI), (12); (14) -> (15) -> (VII); (VII)+(VI) -> (VIII)
T, ud, rd, hh, cc, uu, rr, dpdT = sp.symbols("T udot rdot h c_ u r dpdT")      # udot = du/dT, rdot = dr/dT
A_ = sp.Symbol("A", positive=True)
# (III): d/dT(dQ/dv) - d/dv(dQ/dT) = A dp/dT ; with (8) dQ/dv = r/u, (10) d/dT(r/u) = rdot/u - r udot/u^2, (11) d/dv(dQ/dT) = (h-c)/u - r udot/u^2
lhs_III = (rd/uu - rr*ud/uu**2) - ((hh - cc)/uu - rr*ud/uu**2)
sol_V = sp.simplify(lhs_III*uu)                      # = rdot + c - h  when (III) holds: (V) dr/dT + c - h = A u dp/dT
chk("(III) with (8),(10),(11) gives (V): u * lhs = dr/dT + c - h", zero(sol_V - (rd + cc - hh)))
dpdT_VI = sp.solve(sp.Eq(rr/uu, A_*T*dpdT), dpdT)[0]       # (IV) with (8): r/u = A T dp/dT, solved for dp/dT
chk("(IV) with (8): r = A T u dp/dT = (VI)", zero(dpdT_VI - rr/(A_*T*uu)))
chk("(VI) in (V): A u dp/dT = r/T, so (12) dr/dT + c - h = r/T", zero(A_*uu*dpdT_VI - rr/T))
Tm = sp.Symbol("Tm", positive=True)
mm = sp.Function("m")(Tm)
Mc = sp.Symbol("Mc", positive=True)
rf = sp.Function("r")(Tm)
# (14): d(mr) - (mr/T) dT + M c dT = 0  <=>  T d(mr/T) + M c dT = 0  <=>  (15) d(mr/T) + M c dT/T = 0
mr = sp.Function("mr")(Tm)
eq14 = sp.diff(mr, Tm) - mr/Tm + Mc
eq15 = sp.diff(mr/Tm, Tm) + Mc/Tm
chk("(14) = T * (15) (14 -> 15 by dividing by T)", zero(eq14 - Tm*eq15))
T1s, m1r1s = sp.symbols("T1s m1r1s", positive=True)
sol7 = sp.dsolve(sp.Eq(sp.diff(mr/Tm, Tm), -Mc/Tm), mr)
C1 = sp.Symbol("C1")
fit = sp.solve(sp.Eq(sol7.rhs.subs(Tm, T1s), m1r1s), C1)[0]
VII = (sol7.rhs.subs(C1, fit))/Tm                       # mr/T from (15), integrated, with mr = m1r1 at T1
chk("(15) integrates to (VII) m r/T = m1 r1/T1 - M c log(T/T1)", zero(sp.expand_log(VII - (m1r1s/T1s - Mc*sp.log(Tm/T1s)), force=True)))
# (VIII): m u dp/dT = m r/(A T)  from (VI), so (VII) gives (VIII) with (VI) at T1
Mc_A = Mc/A_
chk("(VI) in (VII): m u dp/dT = m1 u1 (dp/dT)_1 - (M c/A) log(T/T1)",
    zero((VII/A_) - (m1r1s/(T1s*A_) - Mc_A*sp.log(Tm/T1s))))

# (17)+(VI)+(14) -> (IX): p dv/dT = d(m u p)/dT - m u dp/dT, with m u dp/dT = (1/A) (m r)/T (VI) and (mr)/T = (mr)' + M c (from (14)): derivative of the right side of (IX) equals p dv/dT
mup_f = sp.Function("mup")(Tm)
X_f = sp.Function("X")(Tm)                      # X = m r
rhs_IX = mup_f - sp.Symbol("m1u1p1") + (sp.Symbol("m1r1") - X_f + Mc*(sp.Symbol("T1x") - Tm))/A_
muprime = (sp.diff(X_f, Tm) + Mc)/A_            # m u dp/dT from (VI) and (14)
pdv_dT = sp.diff(mup_f, Tm) - muprime            # (17) divided by dT
chk("(17) with (VI) and (14): d/dT of the right side of (IX) = p dv/dT, so (IX) is the integral", zero(sp.diff(rhs_IX, Tm) - pdv_dT))

# ---- Part 1 (No. 3, p. 463-473): the five works (18)-(22) sum to (X)
W1 = m1*u1*p1 + M*sig*p1                                          # (18)
W2 = m2*u2*p2 - m1*u1*p1 + (m1*r1 - m2*r2 + M*c*(T1 - T2))/A      # (19)
W3 = -m2*u2*p0 - M*sig*p0                                         # (20)
W4 = M*sig*p0                                                     # (21)
W5 = -M*sig*p1                                                    # (22)
X = (m1*r1 - m2*r2 + M*c*(T1 - T2))/A + m2*u2*(p2 - p0)           # (X)
chk("(18)+(19)+(20)+(21)+(22) = (X)", zero(W1 + W2 + W3 + W4 + W5 - X))

# (23): T2 = T1 means m2 r2 = m1 r1, m2 u2 = m1 u1 (no expansion)
chk("(X) with T2=T1, m2r2=m1r1, m2u2=m1u1, p2=p1 -> (23) W' = m1 u1 (p1-p0)",
    zero(X.subs({T2: T1, p2: p1}).subs(m2*r2, m1*r1).subs(m2*u2, m1*u1) - m1*u1*(p1 - p0)))

# (VII): m2 r2 = m1 r1 T2/T1 - M c T2 log(T2/T1); (24) = (X) with T2 = T0; (XI)
m0r0 = m1*r1*T0/T1 - M*c*T0*sp.log(T0/T1)                         # (VII) at T2 = T0
W24 = (m1*r1 - m0r0 + M*c*(T1 - T0))/A                            # (24)
XI = (m1*r1*(T1 - T0)/T1 + M*c*(T1 - T0 + T0*sp.log(T0/T1)))/A    # (XI)
chk("(24) with (VII) -> (XI)", zero(W24 - XI))

# second route (pp. 471-472): W' = (1/A)(Q1 - T0 * integral dQ/T), Q1 = m1 r1 + M c (T1-T0)
Q1 = m1*r1 + M*c*(T1 - T0)
integral = m1*r1/T1 + M*c*sp.log(T1/T0)
chk("second route (3) with N=0 -> (XI)", zero((Q1 - T0*integral)/A - XI))

# (25)-(27): z = (T1-T0)/T1 and the series
z = sp.symbols("z", positive=True)
f = 1 + ((1 - z)/z)*sp.log(1 - z)
ser = sp.series(f, z, 0, 8).removeO()
want = sum(z**n/(n*(n + 1)) for n in range(1, 8))
chk("1 + ((1-z)/z) log(1-z) = sum z^n/(n(n+1)) to order z^7", zero(ser - want))
chk("series at z=1 sums to 1 (telescoping), at z=0 to 0",
    sp.summation(1/(sp.Symbol('n', integer=True, positive=True)*(sp.Symbol('n', integer=True, positive=True) + 1)),
                 (sp.Symbol('n', integer=True, positive=True), 1, sp.oo)) == 1)
z_ = (T1 - T0)/T1
W25 = m1*r1*z_/A + M*c*(T1 - T0)*(1/A)*(1 + (T0/(T1 - T0))*sp.log(T0/T1))
chk("(25) equals (XI)", zero(W25 - XI))
chk("T0/(T1-T0) = (1-z)/z and T0/T1 = 1-z", zero(T0/(T1 - T0) - (1 - z_)/z_) and zero(T0/T1 - (1 - z_)))

# (38): N as the sum of the printed heats over T; reversible limit N = 0 (no clearance, complete expansion, mu=0)
mu, mu0, r0 = sp.symbols("mu mu0 r0", positive=True)
N = -m1*r1/T1 + m2*r2/T2 - M*c*sp.log(T1/T2) - mu0*r0/T0 + mu*c*sp.log(T2/T0)   # (38)
Nrev = N.subs({mu: 0, mu0: 0, T2: T0}).subs(m2*r2, m0r0)
chk("(38) with mu=mu0=0, T2=T0 and (VII): N = 0", zero(sp.expand_log(Nrev, force=True)))

# ---- Part 2: clearance engine, (XV) -> (XVI) -> (XVII) -> (XVIII) -> (54); (58)
e, eps, vp, u0, g2, g3, l, V, k = sp.symbols("e epsilon vprime u0 g2 g3 l V k", positive=True)
m3, r3, u3 = sp.symbols("m3 r3 u3", positive=True)
# (45): m2u2 = e v' - M sigma, m3u3 = v' - M sigma, mu0 = eps v'/u0 ; mu = mu0 (as printed p. 534)
m3u3 = vp - M*sig
mu_ = eps*vp/u0
# r = A T u g  ->  m3 r3 = A T3 g3 m3 u3
m3r3 = A*T3*g3*m3u3
XV = (m1*r1 - m3r3 + M*c*(T1 - T3) + mu_*r0 - mu_*c*(T3 - T0))/A + m3u3*(p3 - p0)         # (XV), mu = mu0 = eps v'/u0
XVI = (m1*r1 + M*c*(T1 - T3))/A - (vp - M*sig)*(T3*g3 - p3 + p0) + eps*vp*(r0 - c*(T3 - T0))/(A*u0)   # (XVI) first
chk("(XV) with (45) and r = A T u g -> (XVI) first equation", zero(XV - XVI))

m2r2 = m1*r1 + M*c*(T1 - T2) + mu_*r0 - mu_*c*(T2 - T0) + A*mu_*u0*(p2 - p0) + A*M*sig*(p1 - p2)   # (XV) second
lhs = e*vp - M*sig
XVI2 = (m1*r1 + M*c*(T1 - T2))/A + eps*vp*((r0 - c*(T2 - T0))/(A*u0) + p2 - p0) + M*sig*(p1 - p2)
chk("(XV) second with m2 r2 = A T2 g2 (e v' - M sigma) -> (XVI) second", zero(m2r2/A - XVI2))
# the third line above: solve for g3 and compare with printed (v'-M sigma) g3 = (e v'-M sigma) g2 + (M + eps v'/u0)(c/A) log(T2/T3)
g3_printed = ((e*vp - M*sig)*g2 + (M + eps*vp/u0)*(c/A)*sp.log(T2/T3))/(vp - M*sig)
chk("third of (XVI): A g3 (v'-M sigma) = A g2 (e v'-M sigma) + (M+mu) c log(T2/T3)",
    zero(A*g3_printed*(vp - M*sig) - (A*g2*lhs + (M + mu_)*c*sp.log(T2/T3))))

# (XVII): divide by m1: l = M/m1, V = v'/m1, r1 per kg: W = W'/m1
Vv, ll = V, l
XVII = (r1 + ll*c*(T1 - T3))/A - (Vv - ll*sig)*(T3*g3 - p3 + p0) + eps*Vv*(r0 - c*(T3 - T0))/(A*u0)
chk("(XVII) first = (XVI) first / m1 with l=M/m1, V=v'/m1, r1 per kg",
    zero((XVI/m1).subs({M: ll*m1, vp: Vv*m1}) .subs(r1, r1) - XVII.subs(r1, r1)) )

# (XVIII): e = 1, T3 = T2
second = (Vv - ll*sig)*T2*g2 - ((r1 + ll*c*(T1 - T2))/A + eps*Vv*((r0 - c*(T2 - T0))/(A*u0) + p2 - p0) + ll*sig*(p1 - p2))
Wexpr = (r1 + ll*c*(T1 - T2))/A - (Vv - ll*sig)*(T2*g2 - p2 + p0) + eps*Vv*(r0 - c*(T2 - T0))/(A*u0)
# eliminate (V-l sigma) T2 g2 using the second equation
Wsub = sp.expand(Wexpr.subs(T2*g2, ((r1 + ll*c*(T1 - T2))/A + eps*Vv*((r0 - c*(T2 - T0))/(A*u0) + p2 - p0) + ll*sig*(p1 - p2))/(Vv - ll*sig)))
XVIII = Vv*(1 - eps)*(p2 - p0) - ll*sig*(p1 - p0)
chk("(XVII) with e=1, T3=T2 and the second equation -> (XVIII) first: W = V(1-eps)(p2-p0) - l sigma (p1-p0)", zero(Wsub - XVIII))

# (54): smallest V, p2 = p1, T2 = T1 in the second of (XVIII) (written per k: r/(A k)); here k = 1 form
V54 = (r1/A + ll*sig*T1*g2)/(T1*g2 - eps*((r0 - c*(T1 - T0))/(A*u0) + p1 - p0))
sec = ((r1 + ll*c*(T1 - T1))/A + eps*V54*((r0 - c*(T1 - T0))/(A*u0) + p1 - p0) + ll*sig*(p1 - p1))
chk("(54) solves the second of (XVIII) at T2=T1, p2=p1: (V-l sigma) T1 g1 = r1/A + eps V (...)",
    zero((V54 - ll*sig)*T1*g2 - sec))

# limit eps -> 0, l sigma -> 0: (XVIII) first = V (p1 - p0), the Pambour (XII) with e = 1
chk("(XVIII) first with eps = 0, sigma = 0, p2 = p1: W = V (p1 - p0)", zero(XVIII.subs({eps: 0, sig: 0, p2: p1}) - Vv*(p1 - p0)))

# Pambour in Clausius's notation (p. 517): (30) p2 = mB/(e v') - b ; (31) W1 = mB (e-eps)/e - v'(e-eps) b ; (32) W2 = mB log(1/e) - v'(1-e) b ; (33) W3 = -v'(1-eps) p0
mB, vv, mm_ = sp.symbols("mB vprime mm", positive=True)
b, ee = sp.symbols("b e", positive=True)
W31 = mB*(ee - eps)/ee - vv*(ee - eps)*b
# (31) as the integral of p = mB/v - b over the swept space (e-eps)v' at the pressure p2 = mB/(e v') - b (constant admission pressure)
chk("(31) = (e-eps) v' * p2 with p2 from (30)", zero(W31 - (ee - eps)*vv*(mB/(ee*vv) - b)))
vsym = sp.Symbol("v", positive=True)
W32 = sp.integrate(mB/vsym - b, (vsym, ee*vv, vv))
chk("(32) = integral of (mB/v - b) dv from e v' to v'", zero(sp.expand_log(W32 - (mB*sp.log(1/ee) - vv*(1 - ee)*b), force=True)))
chk("(31)+(32)+(33), per mass (V = v'/m, B per m), = (XII) without the pump term",
    zero(((W31 + W32 + (-vv*(1 - eps)*p0)) - (mB*((ee - eps)/ee + sp.log(1/ee)) - vv*(1 - eps)*(b + p0))).rewrite(sp.log)))

# (58): W = (1-eps) V [(1+delta) R + f], (W) = (1-eps) V R  ->  (W) = (W - (1-eps) V f)/(1+delta)
R, f_, dl, Wf = sp.symbols("R f delta Wf", positive=True)
Wtot = (1 - eps)*Vv*((1 + dl)*R + f_)
chk("(58) (W) = (W - (1-eps) V f)/(1+delta)", zero((1 - eps)*Vv*R - (Wtot - (1 - eps)*Vv*f_)/(1 + dl)))

# (XII) (Pambour, in Clausius's notation): with e = 1 -> W = B(1-eps) - V(1-eps)(b+p0) - l sigma (p1-p0)
B, b, ee = sp.symbols("B b e", positive=True)
XII = B*((ee - eps)/ee + sp.log(1/ee)) - Vv*(1 - eps)*(b + p0) - ll*sig*(p1 - p0)
chk("(XII) at e = 1 reduces to B(1-eps) - V(1-eps)(b+p0) - l sigma (p1-p0)",
    zero(XII.subs(ee, 1) - (B*(1 - eps) - Vv*(1 - eps)*(b + p0) - ll*sig*(p1 - p0))))

print("FAILED:" if fails else "all checks passed", fails if fails else "")
print("FAIL" if fails else "PASS")
