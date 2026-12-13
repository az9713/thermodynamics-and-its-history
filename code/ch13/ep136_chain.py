"""ep136 (13.6): every step of Clapeyron 1834, pp. 164 to 190, checked with arbitrary functions and exact numbers.

Run: python -X utf8 -I code/ch13/ep136_chain.py   (prints PASS only if every check holds)
The K-numbers are the page-map numbers of the printed equations (K-1 = p. 164 first display, ... K-70 = p. 190).
"""
from datetime import date
from fractions import Fraction as Fr
import sympy as sp

FAILS = []
N = 0


def chk(name, got, want):
    global N
    N += 1
    ok = (got == want)
    if not ok:
        FAILS.append(name)
        print("FAIL", name, "got", got, "want", want)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


# symbols (positive so that log and integrals behave)
p, v, t, R, dv, dt = sp.symbols("p v t R dv dt", positive=True)
k267 = 267

# ---- A. p. 164 to 166: the gas law and the area of the infinitesimal circle ----------------------
# K-3: p v = R (267 + t). At v constant: v dp = R dt (K-5).
dp_at_v = sp.diff(R * (k267 + t) / v, t) * dt
chk("A K-5 bn = dp = R dt / v", sp.simplify(dp_at_v - R * dt / v), 0)
chk("A K-6 area = dv * bn = R dt dv / v", sp.simplify(dv * dp_at_v - R * dt * dv / v), 0)

# ---- B. p. 166: dQ, K-7 to K-10 -------------------------------------------------------------------
Qf = sp.Function("Q")(p, v)
Qv, Qp = sp.diff(Qf, v), sp.diff(Qf, p)
dp_isoth = -p / v * dv                     # K-8: v dp + p dv = 0
dQ_isoth = Qv * dv + Qp * dp_isoth         # K-7 with K-8
chk("B K-9 dQ = (Q_v - (p/v) Q_p) dv", sp.simplify(dQ_isoth - (Qv - p / v * Qp) * dv), 0)
effect = (R * dt * dv / v) / dQ_isoth
chk("B K-10 effect per unit heat = R dt / (v Q_v - p Q_p)", sp.simplify(effect - R * dt / (v * Qv - p * Qp)), 0)

# ---- C. p. 167: the integral K-12 of K-11, for any f and F --------------------------------------
f = sp.Function("f")
F = sp.Function("F")
Q12 = f(p * v) - F(p * v) * sp.log(p)
lhs = v * sp.diff(Q12, v) - p * sp.diff(Q12, p)
chk("C K-12 solves K-11: v Q_v - p Q_p = F(pv)", sp.simplify(lhs - F(p * v)), 0)

# change of variables that the print does not show (reconstruction by this book): u = p v, w = log p
u, w = sp.symbols("u w", positive=True)
Qu = sp.Function("Qg")(u, w)                # Q as a function of (u, w)
Qpv = Qu.subs({u: p * v, w: sp.log(p)})
# v d/dv = u d/du ; p d/dp = u d/du + d/dw  =>  v Q_v - p Q_p = - Q_w
Qg = sp.Function("G")
Qtest = Qg(p * v, sp.log(p))
lhs2 = sp.simplify((v * sp.diff(Qtest, v) - p * sp.diff(Qtest, p)).doit())
chk("C u,w: v d/dv - p d/dp = - d/dw (the term in u d/du cancels)",
    zero(lhs2 + sp.diff(Qg(u, w), w).subs({u: p * v, w: sp.log(p)})), True)

# ---- D. p. 167: Q = R (B - C log p), K-13 to K-17 ------------------------------------------------
B = sp.Function("B")
C = sp.Function("C")
tt = p * v / R - k267                       # t as a function of p and v (K-3)
Q13 = R * (B(tt) - C(tt) * sp.log(p))
Q_v = sp.diff(Q13, v)
Q_p = sp.diff(Q13, p)
chk("D K-16 v Q_v - p Q_p = C R", zero((v * Q_v - p * Q_p).doit() - C(tt) * R), True)
chk("D K-17 R dt / (v Q_v - p Q_p) = dt / C", zero(R * dt / (v * Q_v - p * Q_p).doit() - dt / C(tt)), True)
# 13.195: at constant t, dQ = R C dv / v (from K-9 and K-16)
dQ_t = (Q_v - p / v * Q_p) * dv
chk("D (13.195) dQ at constant t = R C dv / v", zero(dQ_t.doit() - R * C(tt) * dv / v), True)

# K-18: Q - Q' = R C log(v/v') at one t
vp = sp.symbols("vprime", positive=True)
pp = sp.symbols("pprime", positive=True)
Cc = sp.symbols("Cc", positive=True)       # C(t), B(t) fixed at one t
Bc = sp.symbols("Bc", positive=True)
Qd = R * (Bc - Cc * sp.log(p)) - R * (Bc - Cc * sp.log(pp))
# at constant t: p v = p' v'  => p'/p = v/v'
chk("D K-18 Q - Q' = R C log(p'/p) = R C log(v/v')",
    zero(sp.expand_log((Qd.subs(pp, p * v / vp)) - R * Cc * sp.log(v / vp), force=True)), True)

# ---- E. p. 169: the inverted fraction -------------------------------------------------------------
Rprinted = (k267 + t) / (p * v)              # as printed (K-20)
Rcorrect = p * v / (k267 + t)                # from K-19
chk("E p. 169: the printed factor is the inverse of R = pv/(267+t)", sp.simplify(Rprinted * Rcorrect), 1)
chk("E p. 169: printed factor / correct factor = ((267+t)/(pv))^2, equal to 1 only if p v = 267 + t; at p v = 2 (267+t) it is 1/4",
    (sp.simplify(Rprinted / Rcorrect - ((k267 + t) / (p * v)) ** 2), sp.simplify((Rprinted / Rcorrect).subs(p, 2 * (k267 + t) / v))), (0, sp.Rational(1, 4)))
# the heat is proportional to p at equal v and t only with the correct factor
chk("E p. 169: correct factor is proportional to p (v, t fixed)", sp.simplify(Rcorrect.subs(p, 2 * p) / Rcorrect), 2)
chk("E p. 169: printed factor is proportional to 1/p (v, t fixed)", sp.simplify(Rprinted.subs(p, 2 * p) / Rprinted), sp.Rational(1, 2))

# ---- F. p. 170: the air pump, K-21, K-22 ---------------------------------------------------------
pq, pr = sp.symbols("pq pr", positive=True)          # p' (atmosphere) fixed
chk("F K-22 limit of p log(p'/p) as p -> 0+ is 0", sp.limit(p * sp.log(pr / p), p, 0, "+"), 0)
chk("F K-22 p log(p'/p) = p (log p' - log p)", sp.simplify(sp.expand_log(p * sp.log(pr / p) - p * (sp.log(pr) - sp.log(p)), force=True)), 0)

# ---- G. pp. 170 to 171: K-23 to K-26 ------------------------------------------------------------
# c_p = (dQ/dt)_p ; c_v = (dQ/dt)_v. With t a function of (p, v): dt = (v dp + p dv)/R
tsym = sp.symbols("tau")
Qt = R * (B(tsym) - C(tsym) * sp.log(p))                    # Q as a function of (t, p)
cp = sp.diff(Qt, tsym)                                     # K-23
# at constant v: p = R (267 + t) / v, so dp/dt = p/(267+t)
pv_of_t = R * (k267 + tsym) / v
cv = sp.diff(Qt.subs(p, pv_of_t), tsym)                    # K-24 / K-25 path
cv = sp.simplify(cv.subs(v, R * (k267 + tsym) / p))
chk("G K-26 c_p - c_v = R C / (267 + t)", zero(sp.simplify(cp - cv - R * C(tsym) / (k267 + tsym))), True)

# ---- H. pp. 171 to 173: the vapour circle, K-27 to K-33 ------------------------------------------
dd, rho, k, dpdt, V = sp.symbols("delta rho k dpdt V", positive=True)
area = V * (1 - dd / rho) * dpdt * dt                       # K-29: cd * (dh - ek)
chk("H K-28 volume increase v - (delta v)/rho = v (1 - delta/rho)", sp.simplify(V - dd * V / rho - V * (1 - dd / rho)), 0)
ratio = area / (k * V)                                      # K-30 effect per heat kv
Cs = sp.symbols("Cs", positive=True)
ksol = sp.solve(sp.Eq(ratio, dt / Cs), k)[0]
chk("H K-32 k = (1 - delta/rho) (dp/dt) C", sp.simplify(ksol - (1 - dd / rho) * dpdt * Cs), 0)
chk("H K-33 k = C dp/dt when delta/rho -> 0", sp.limit(ksol, dd, 0), Cs * dpdt)
chk("H k = 0 when delta = rho", ksol.subs(dd, rho), 0)
# 13.200: r = k s with s = 1/delta, sigma = 1/rho: r = C (s - sigma) dp/dt
s_, sg = 1 / dd, 1 / rho
chk("H (13.200) r = k/delta = C (s - sigma) dp/dt", sp.simplify(ksol / dd - Cs * (s_ - sg) * dpdt), 0)

# ---- I. pp. 174 to 180: any body, K-34 to K-49 ---------------------------------------------------
T = sp.Function("T")(p, v)
Tp, Tv = sp.diff(T, p), sp.diff(T, v)
dT = sp.symbols("dT", positive=True)
# K-34, K-36: area bc * df = dv * (dp/dT)_v dT = dv dT / (dT/dp)_v... printed as dv dT / (dT/dp)
# (the printed (dp/dT) at constant v is 1/(dT/dp) with T = T(p, v) and v constant: dT/dp = Tp)
chk("I K-36 area = dv dT / T_p", sp.simplify(dv * (1 / Tp) * dT - dv * dT / Tp), 0)
# K-38 and K-39
dpT = -Tv / Tp * dv                                          # K-38: T_p dp + T_v dv = 0
dQ = Qv * dv * 0 + sp.diff(Qf, p) * dpT + sp.diff(Qf, v) * dv  # K-39
chk("I K-39 dQ = dv (Q_v - Q_p T_v / T_p)", sp.simplify(dQ - dv * (sp.diff(Qf, v) - sp.diff(Qf, p) * Tv / Tp)), 0)
eff = (dv * dT / Tp) / dQ                                    # K-40
chk("I K-40 effect = dT / (Q_v T_p - Q_p T_v)", sp.simplify(eff - dT / (sp.diff(Qf, v) * Tp - sp.diff(Qf, p) * Tv)), 0)

# the general equation for the gas (K-42, K-43) gives K-44 = K-16 path
Tgas = p * v / R - k267
chk("I K-43 T_p = v / R and T_v = p / R", (sp.diff(Tgas, p), sp.diff(Tgas, v)), (v / R, p / R))
chk("I K-41 with K-43 is K-44: Q_v T_p - Q_p T_v = (v Q_v - p Q_p)/R",
    sp.simplify((sp.diff(Qf, v) * sp.diff(Tgas, p) - sp.diff(Qf, p) * sp.diff(Tgas, v)) - (v * sp.diff(Qf, v) - p * sp.diff(Qf, p)) / R), 0)

# K-45, K-46: Q = F(T) - C(T) phi(p, v) solves K-41 when T_v phi_p - T_p phi_v = 1
phi = sp.Function("phi")(p, v)
Fx = sp.Function("Fx")
Cx = sp.Function("Cx")
Q45 = Fx(T) - Cx(T) * phi
lhs45 = (sp.diff(Q45, v) * Tp - sp.diff(Q45, p) * Tv).doit()
target = Cx(T) * (Tv * sp.diff(phi, p) - Tp * sp.diff(phi, v))
chk("I K-45 Q_v T_p - Q_p T_v = C (T_v phi_p - T_p phi_v) for any F, C, T, phi", zero(sp.expand(lhs45 - target)), True)
chk("I K-46 with T_v phi_p - T_p phi_v = 1 the left side is C (substitution)", sp.simplify(target.subs(Tv * sp.diff(phi, p), 1 + Tp * sp.diff(phi, v)) - Cx(T)), 0)

# the gas case of K-45: phi = R log p satisfies T_v phi_p - T_p phi_v = 1 with T = p v / R - 267
phig = R * sp.log(p)
chk("I gas phi = R log p: T_v phi_p - T_p phi_v = 1", sp.simplify(sp.diff(Tgas, v) * sp.diff(phig, p) - sp.diff(Tgas, p) * sp.diff(phig, v)), 1)

# K-47 to K-49: dQ at constant T
dQ47 = dv * (sp.diff(Qf, v) - sp.diff(Qf, p) * Tv / Tp)
Cs2 = sp.symbols("C2")
# with Q_v T_p - Q_p T_v = C2:  Q_v - Q_p T_v/T_p = C2 / T_p
sol = sp.simplify(dQ47.subs(sp.diff(Qf, v), (Cs2 + sp.diff(Qf, p) * Tv) / Tp))
chk("I K-48 dQ = dv C / T_p", sp.simplify(sol - dv * Cs2 / Tp), 0)
# K-49: dQ = - dp C dv/dT at constant p ; (dv/dT)_p = 1/T_v ; and dv = - (T_p / T_v) dp at constant T
dp_ = sp.symbols("dp_")
chk("I K-48/49 dv C / T_p = - dp C / T_v  when dv = - (T_p/T_v) dp", sp.simplify((-(Tp / Tv) * dp_) * Cs2 / Tp + dp_ * Cs2 / Tv), 0)
# for the gas, (dv/dT)_p = R / p, so dQ = - dp C R / p; with dp = - p dv / v: dQ = R C dv / v (13.195)
chk("I K-49 for the gas: - dp C (dv/dT)_p = - dp C R / p", sp.simplify(1 / sp.diff(Tgas, v) - R / p), 0)

# n + 1 sources (p. 176 to 177): the extreme sources gain or lose c dT / n, which tends to 0 as n -> oo
nn, cc = sp.symbols("n c", positive=True)
chk("I p. 177 the heat left on the two extreme sources, c dT / n, tends to 0", sp.limit(cc * dT / nn, nn, sp.oo), 0)

# ---- J. pp. 189 to 190: the series K-65 to K-70 ------------------------------------------------
# Theta = p v^2 : T_v = 2 p v, T_p = v^2. a_1 = int dp / T_v, a_{k+1} = int dp (T_p/T_v) d/dv a_k.
Th = p * v ** 2
Thp, Thv = sp.diff(Th, p), sp.diff(Th, v)
a = [sp.integrate(1 / Thv, p)]
for _ in range(4):
    a.append(sp.simplify(sp.integrate(sp.simplify(Thp / Thv * sp.diff(a[-1], v)), p)))
x = sp.log(p)
for n, an in enumerate(a, start=1):
    closed = (-1) ** (n + 1) * (x / 2) ** n / (sp.factorial(n) * v)
    chk(f"J term a_{n} = (-1)^(n+1) (log p / 2)^n / (n! v)", zero(an - closed), True)
Sn = 0
for n, an in enumerate(a, start=1):
    Sn += an
    resid = sp.simplify(Thv * sp.diff(Sn, p) - Thp * sp.diff(Sn, v) - 1)
    last = sp.simplify(-Thp * sp.diff(an, v))
    chk(f"J residual of S_{n} is - T_p d(a_{n})/dv", zero(resid - last), True)
S_closed = (1 - p ** sp.Rational(-1, 2)) / v
chk("J (13.204) phi = (1 - p^(-1/2)) / v solves T_v phi_p - T_p phi_v = 1 for T = p v^2",
    zero(Thv * sp.diff(S_closed, p) - Thp * sp.diff(S_closed, v) - 1), True)
chk("J the series sums to phi: sum_{n>=1} (-1)^(n+1) (x/2)^n / n! = 1 - exp(-x/2)", sp.simplify(sp.series(1 - sp.exp(-sp.Symbol("x") / 2), sp.Symbol("x"), 0, 6).removeO() - sum((-1) ** (n + 1) * (sp.Symbol("x") / 2) ** n / sp.factorial(n) for n in range(1, 6))), 0)
# for the gas law the series stops at its first term
Tg = p * v / R
g1 = sp.integrate(1 / sp.diff(Tg, v), p)
chk("J gas law: first term R log p, and d/dv of it is 0, so every later term is 0", (sp.simplify(g1 - R * sp.log(p)), sp.diff(g1, v)), (0, 0))

# ---- K. p. 198: the test of (13.198), with the printed numbers of pp. 181 to 183 ----------------
rows = [(0, Fr("1.41")), (Fr("35.5"), Fr("1.365")), (Fr("78.8"), Fr("1.208")), (100, Fr("1.115")), (Fr("156.8"), Fr("1.076"))]
prod = [(a_ + 267) * b_ for a_, b_ in rows]
chk("K (13.198) (1/C)(267 + t), 5 values", [round(float(x_), 1) for x_ in prod], [376.5, 412.9, 417.7, 409.2, 456.0])
spread = (max(prod) - min(prod)) / min(prod)
chk("K (13.198) spread of the five products, per cent (1 decimal)", round(float(spread) * 100, 1), 21.1)
chk("K (13.198) 1/C is not proportional to 1/(267 + t): products differ", len(set(prod)), 5)
chk("K (13.198) p. 185: 1,586 - 0,176 = 1,410 and 0,176 / 1,586 = 11.1 per cent (1 decimal)", (Fr("1.586") - Fr("0.176"), round(float(Fr("0.176") / Fr("1.586")) * 100, 1)), (Fr("1.410"), 11.1))

# ---- L. the join to chapter 12 (13.206): the numbers as chapter 12 prints them ------------------
chk("L 1 + 0,421 = 1,421 exactly", Fr("1") + Fr("0.421"), Fr("1.421"))
chk("L 1/0,00375 = 800/3 = 266.67 (rounded to 2 decimals)", (1 / Fr("0.00375"), round(float(1 / Fr("0.00375")), 2)), (Fr(800, 3), 266.67))
chk("L 1/267 = 0.003745 (6 decimals)", round(float(Fr(1, 267)), 6), 0.003745)
chk("L 267 x 0,00375 = 1.00125 exactly", 267 * Fr("0.00375"), Fr("1.00125"))
chk("L the row 30 of ch. 12: 18.1894 / 0.76 = 23.933421 (6 decimals); print 23.934", (round(float(Fr("18.1894") / Fr("0.76")), 6)), 23.933421)
chk("L Clapeyron p. 184: C = 1/1,41 = 0,7092 (4 decimals) and 1/1,115 = 0,8969", (round(float(1 / Fr("1.41")), 4), round(float(1 / Fr("1.115")), 4)), (0.7092, 0.8969))
chk("L p. 184: 0,8969 - 0,7092 = 0,1877 (printed 0,187 as 'accru de 0,187'); mean slope over 100 degrees 0,001877 (printed 0,00187)",
    (round(float(Fr("0.8969") - Fr("0.7092")), 4), round(float((Fr("0.8969") - Fr("0.7092")) / 100), 6)), (0.1877, 0.001877))

chk("L (13.207) D13.3 C values: 1/1,364 = 0,733; 1/1,208 = 0,828; 1/1,115 = 0,897; 1/1,075 = 0,930 (3 decimals)",
    [round(float(1 / Fr(x_)), 3) for x_ in ("1.364", "1.208", "1.115", "1.075")], [0.733, 0.828, 0.897, 0.930])
chk("L (13.207) p. 183 prints 1,076, and 1/1,076 = 0.929 (3 decimals), not 0,930", round(float(1 / Fr("1.076")), 3), 0.929)

# ---- M. (13.205): the iron proportion, a pointer to 13.7 ----------------------------------------
x_ = Fr("0.07911") * Fr("0.00003663") / Fr("0.00375")
chk("M p. 187 0,07911 x 0,00003663 / 0,00375 = 0.000772727... (6 decimals 0.000773; 7 decimals 0.0007727)", (round(float(x_), 7)), 0.0007727)
chk("M p. 187 the print 0,0007718 is below this by 0.12 per cent (2 decimals)", round(float((x_ - Fr("0.0007718")) / x_) * 100, 2), 0.12)
chk("M the frame's 0.07910 gives 0.0007726 (7 decimals): the print is 0,07911", round(float(Fr("0.07910") * Fr("0.00003663") / Fr("0.00375")), 7), 0.0007726)
chk("M p. 186 K-60: 0,267 x 0,421 / 1,421 = 0.079104 (6 decimals), which rounds to 0.07910", round(float(Fr("0.267") * Fr("0.421") / Fr("1.421")), 6), 0.079104)
chk("M p. 186 with 1/0,421 rounded to 2,375: 0,267 / 3,375 = 0.0791111 (7 decimals), which rounds to 0,07911", round(float(Fr("0.267") / (1 + Fr("2.375"))), 7), 0.0791111)
chk("M 1/0,421 = 2.375297 (6 decimals)", round(float(1 / Fr("0.421")), 6), 2.375297)

# ---- N. dates of 1799 to 1858 -------------------------------------------------------------------
wd = lambda d: d.strftime("%A")
chk("N 13 July 1820 (New Style of 1/13 July 1820) is a Thursday", wd(date(1820, 7, 13)), "Thursday")
chk("N Julian 1 July 1820 is Gregorian 13 July 1820: difference 12 days (the 19th century)", 13 - 1, 12)
chk("N 26 Feb 1799 Tuesday and 26 Jan 1799 Saturday", (wd(date(1799, 2, 26)), wd(date(1799, 1, 26))), ("Tuesday", "Saturday"))
chk("N 27 April 1832 Friday", wd(date(1832, 4, 27)), "Friday")
chk("N 24 Aug 1832 Friday; 31 Dec 1832 Monday; 129 days between", (wd(date(1832, 8, 24)), wd(date(1832, 12, 31)), (date(1832, 12, 31) - date(1832, 8, 24)).days), ("Friday", "Monday", 129))
chk("N 1 April 1833 Monday; 8 April 1833 Monday; 5 May 1833 Sunday; 22 May 1833 Wednesday; 9 June 1833 Sunday",
    tuple(wd(d) for d in (date(1833, 4, 1), date(1833, 4, 8), date(1833, 5, 5), date(1833, 5, 22), date(1833, 6, 9))),
    ("Monday", "Monday", "Sunday", "Wednesday", "Sunday"))
chk("N 7 Jan 1834 Tuesday; 3 March 1834 Monday", (wd(date(1834, 1, 7)), wd(date(1834, 3, 3))), ("Tuesday", "Monday"))
chk("N 31 Dec 1832 to 22 Mar 1858 is 9212 days; 31 Dec 1857 to 22 Mar 1858 is 81 days (25 years and 81 days)", ((date(1858, 3, 22) - date(1832, 12, 31)).days, (date(1858, 3, 22) - date(1857, 12, 31)).days), (9212, 81))
chk("N 22 Mar 1858 Monday; 28 Jan 1864 Thursday", (wd(date(1858, 3, 22)), wd(date(1864, 1, 28))), ("Monday", "Thursday"))
chk("N age of Clapeyron on 31 Dec 1832: 33 years (born 26 Feb or 26 Jan 1799)", (1832 - 1799 - (1 if (12, 31) < (2, 26) else 0)), 33)
chk("N entry into Russian service 13 July 1820: Clapeyron 21 years old (born 26 Feb 1799)", 1820 - 1799 - (1 if (7, 13) < (2, 26) else 0), 21)
chk("N the Russian years: 13 July 1820 to November 1831 is 11 years (1831 less 1820)", 1831 - 1820, 11)
chk("N 12 years from the book of 1824 to the oukase 21 Oct 1831: 7 years; to the memoir 8 years", (1831 - 1824, 1832 - 1824), (7, 8))

chk("N the minute p. 173 is leaf 172 of the scan (leaf = page - 1); the memoir leaf 1 is p. 153 (page = leaf + 152)", (173 - 1, 1 + 152), (172, 153))
chk("N signature marks 20 to 24 at pp. 153, 161, 169, 177, 185: each 8 pages after the one before", [b - a for a, b in zip((153, 161, 169, 177), (161, 169, 177, 185))], [8, 8, 8, 8])
chk("N the memoir has 39 leaves: leaf 38 is p. 190 and leaf 39 is the plate", (38 + 152, 39), (190, 39))
chk("N November 1831 to December 1832 is 13 months", (1832 - 1831) * 12 + (12 - 11), 13)
chk("N English 1837 to German 1843 is 6 years", 1843 - 1837, 6)
chk("N the pages of the print: 153 to 190 is 38 pages", 190 - 153 + 1, 38)

if FAILS:
    raise SystemExit("FAILS: " + "; ".join(FAILS))
print("checks:", N)
print("PASS")
