"""ep229_addition.py: the Addition of 17 December 1866 (ch22/ep229.md): equation (147) from (143), the three results for a column of gas,
the condition on the fourth moment, the argument of the second law, the note of 7 March 1867, the dates. Prints PASS on the last line.
Run from ROOT: python -X utf8 -I code/ch22/ep229_addition.py   (sympy)"""
import datetime as dt
import math
import sympy as sp

N_ = 0


def ok(c, m=""):
    global N_
    N_ += 1
    if not c:
        import sys
        raise SystemExit("FAIL line %d: %s" % (sys._getframe(1).f_lineno, m))


D = dt.date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for d, w in [(D(1866, 5, 31), "Thu"), (D(1866, 12, 17), "Mon"), (D(1866, 12, 18), "Tue"), (D(1867, 3, 7), "Thu"), (D(1865, 10, 12), "Thu")]:
    ok(WD[d.weekday()] == w, d)
ok((D(1866, 12, 17) - D(1866, 5, 31)).days == 200 and (D(1866, 12, 18) - D(1866, 12, 17)).days == 1)
ok((D(1867, 3, 7) - D(1866, 12, 17)).days == 80 and (D(1866, 5, 31) - D(1865, 10, 12)).days == 231)

# ================= (143) with (144) to (146) gives (147) =================
x = sp.symbols("x", real=True)
beta, g, Rg, gam = sp.symbols("beta g R gamma", positive=True)
rho = sp.Function("rho")(x); th = sp.Function("theta")(x)
p = Rg * rho * th                                                    # the law of gases of the print: p proportional to rho theta (R = p/(rho theta))
m2 = p / rho                                                         # mean xi^2 = p/rho
S4 = rho * (3 * m2 ** 2 + m2 ** 2 + m2 ** 2)                          # rho (mean xi^4 + mean xi^2 eta^2 + mean xi^2 zeta^2), (144) to (146)
lhs_correct = beta * sp.diff(S4, x) - beta * (3 * m2) * sp.diff(p, x) - 2 * beta * m2 * sp.diff(p, x)       # (143) without the time term
lhs_sent = beta * sp.diff(S4, x) - beta * (3 * m2) * sp.diff(p, x) - 2 * m2 * sp.diff(p, x)                 # the last term not multiplied by beta
ok(sp.simplify(lhs_correct - 5 * beta * p ** 2 / (rho * th) * sp.diff(th, x)) == 0)                       # (147): 5 beta p^2/(rho theta) d theta/dx
ok(sp.simplify(lhs_sent - lhs_correct - 2 * (beta - 1) * m2 * sp.diff(p, x)) == 0)                       # the term of the Addition: 2 (beta - 1) (p/rho) dp/dx

# ================= a column of gas in equilibrium: no flow of heat, dp/dx = -g rho =================
thp = sp.symbols("thp", real=True)                                   # d theta/dx
rp = sp.symbols("rp", real=True)                                      # d rho/dx
# hydrostatics: dp/dx = -g rho  with p = R rho theta: R (rho' theta + rho theta') = -g rho  =>  rho' = -(g rho/(R theta)) - rho theta'/theta
def grad(lhs):
    rt, tt = sp.symbols("rt tt", positive=True)
    e = lhs.doit().subs({sp.Derivative(th, x): thp, sp.Derivative(rho, x): rp}).subs({rho: rt, th: tt})
    rp_h = -(g * rt / (Rg * tt)) - rt * thp / tt
    e = e.subs(rp, rp_h)
    return sp.simplify(sp.solve(sp.Eq(e, 0), thp)[0])
g_corr = grad(lhs_correct); g_sent = grad(lhs_sent)
ok(sp.simplify(g_corr) == 0)                                          # the corrected equation: the same temperature throughout
ok(sp.simplify(g_sent - 2 * (beta - 1) * g / (5 * beta * Rg)) == 0)  # as sent: theta' = + 2(beta - 1) g / (5 beta R): warmer above
# the first result: xi^4 taken as the square of xi^2 (reconstruction): rho (xi^4 + xi^2 eta^2 + xi^2 zeta^2) = 3 p^2/rho
S4w = rho * 3 * m2 ** 2
lhs_v1b = beta * sp.diff(S4w, x) - beta * (3 * m2) * sp.diff(p, x) - 2 * beta * m2 * sp.diff(p, x)          # beta present
lhs_v1a = beta * sp.diff(S4w, x) - beta * (3 * m2) * sp.diff(p, x) - 2 * m2 * sp.diff(p, x)                # beta missing too
g_v1b = grad(lhs_v1b); g_v1a = grad(lhs_v1a)
ok(sp.simplify(lhs_v1b - beta * p ** 2 / rho * (sp.diff(th, x) / th - 2 * sp.diff(rho, x) / rho)) == 0)                  # the left sides printed in the table of 22.485a
ok(sp.simplify(lhs_v1a - p ** 2 / rho * ((3 * beta - 2) * sp.diff(th, x) / th - 2 * sp.diff(rho, x) / rho)) == 0)
ok(sp.simplify(lhs_sent - lhs_correct - 2 * (beta - 1) * (p / rho) * sp.diff(p, x)) == 0)
ok(sp.simplify(g_v1b + sp.Rational(2, 3) * g / Rg) == 0)
ok(sp.simplify(g_v1a + 2 * g / (3 * beta * Rg)) == 0)
# the fall of temperature by expansion of air carried up in mass: -(gamma - 1)/gamma g/R, with beta = (2/3)/(gamma - 1) (115)
g_ad = -(gam - 1) / gam * g / Rg
g_ad_b = sp.simplify(g_ad.subs(gam, 1 + sp.Rational(2, 3) / beta))
ok(sp.simplify(g_ad_b + 2 * g / ((3 * beta + 2) * Rg)) == 0)
ok(sp.simplify(g_v1a / g_ad_b - (3 * beta + 2) / (3 * beta)) == 0)       # both first results fall faster than the expansion does
ok(sp.simplify(g_v1b / g_ad_b - (3 * beta + 2) / 3) == 0)
# numbers for air with the inputs of the print: gamma = 1.409, sqrt(p/rho) = 918.6 ft/s at 274.6, g = 32.174 ft/s^2
R_air = 918.6 ** 2 / 274.6; gam_n = 1.409; b_n = (2 / 3) / (gam_n - 1); gg = 32.174
per_km = lambda v: v * 3280.84                                         # K per foot -> K per km
ok(abs(R_air - 3072.9) < 0.1 and abs(b_n - 1.6300) < 5e-4)
G = gg / R_air
ok(abs(per_km(G) - 34.35) < 0.02)
ad = per_km(2 / (3 * b_n + 2) * G); sent = per_km(2 * (b_n - 1) / (5 * b_n) * G); v1a = per_km(2 / (3 * b_n) * G); v1b = per_km(2 / 3 * G)
ok(abs(ad - 9.97) < 0.02 and abs(sent - 5.31) < 0.02 and abs(v1a - 14.05) < 0.05 and abs(v1b - 22.90) < 0.05, (ad, sent, v1a, v1b))
# the second law: two gases must have the same function of height. Result as sent: the gradient 2(beta - 1) g/(5 beta R) depends on beta and R
sent_gas = lambda be, Rr: 2 * (be - 1) * gg / (5 * be * Rr)
ok(sent_gas(1.0, R_air) == 0 and sent_gas(b_n, R_air) > 0 and abs(sent_gas(b_n, R_air * 14.4) / sent_gas(b_n, R_air) - 1 / 14.4) < 1e-12)   # gases differ: air and a gas of 1/14.4 of its density

# ================= the condition on the fourth moment =================
rr = sp.symbols("r", positive=True)                                   # r = mean xi^4 / (mean xi^2)^2
# isotropy: mean xi^4 = <v^4>/5, mean xi^2 eta^2 = <v^4>/15, so mean xi^2 eta^2 = (1/3) mean xi^4
th_, ph_ = sp.symbols("th_ ph_", real=True)
ang = lambda e: sp.integrate(sp.integrate(e * sp.sin(th_), (th_, 0, sp.pi)), (ph_, 0, 2 * sp.pi)) / (4 * sp.pi)
cx = sp.sin(th_) * sp.cos(ph_); cy = sp.sin(th_) * sp.sin(ph_)
ok(sp.simplify(ang(cx ** 4) - sp.Rational(1, 5)) == 0 and sp.simplify(ang(cx ** 2 * cy ** 2) - sp.Rational(1, 15)) == 0)
S4r = rho * (rr * m2 ** 2) * (1 + sp.Rational(2, 3))                  # rho (xi^4 + xi^2 eta^2 + xi^2 zeta^2) = (5/3) r p^2 / rho
lhs_r = beta * sp.diff(S4r, x) - beta * (3 * m2) * sp.diff(p, x) - 2 * beta * m2 * sp.diff(p, x)
e = lhs_r.doit().subs({sp.Derivative(th, x): thp, sp.Derivative(rho, x): rp})
rt, tt = sp.symbols("rt tt", positive=True)
e = sp.expand(e.subs({rho: rt, th: tt}))
coef_rp = sp.simplify(e.coeff(rp) / (beta * Rg ** 2 * tt ** 2 * rt))
coef_th = sp.simplify(e.coeff(thp) / (beta * Rg ** 2 * tt ** 2 * rt))
# written as beta p^2/rho [ a theta'/theta + b rho'/rho ]: a = (10 r/3 - 5), b = (5 r/3 - 5)
ok(sp.simplify(coef_th * tt - (10 * rr / 3 - 5)) == 0 and sp.simplify(coef_rp * rt - (5 * rr / 3 - 5)) == 0)
ok(sp.solve(sp.Eq(5 * rr / 3 - 5, 0), rr) == [3])                     # the density term vanishes only for r = 3
al = sp.symbols("alpha", positive=True)
vv = sp.symbols("vv", positive=True)
w = 4 * sp.pi * vv ** 2 * sp.exp(-vv ** 2 / al ** 2) / (al ** 3 * sp.pi ** sp.Rational(3, 2))
v2 = sp.integrate(vv ** 2 * w, (vv, 0, sp.oo)); v4 = sp.integrate(vv ** 4 * w, (vv, 0, sp.oo))
ok(sp.simplify((sp.Rational(9, 5)) * v4 / v2 ** 2 - 3) == 0 and sp.simplify(v4 / v2 ** 2 - sp.Rational(5, 3)) == 0)   # r = (9/5) <v^4>/<v^2>^2 = 3 for the law of p. 64
ok(sp.Rational(9, 5) < 3 and 1 < sp.Rational(9, 5))                    # any isotropic distribution has r >= 9/5 (Cauchy-Schwarz): r = 1 is the moment of none

# the printed (54): delta_3 (xi V^2)/delta t = 2 xi (xi X + eta Y + zeta Z) + X V^2 (47) equals X(3 xi^2 + eta^2 + zeta^2) + 2 Y xi eta + 2 Z xi zeta
xi_, eta_, zeta_, X_, Y_, Z_ = sp.symbols("xi_ eta_ zeta_ X_ Y_ Z_", real=True)
V2 = xi_ ** 2 + eta_ ** 2 + zeta_ ** 2
ok(sp.expand(2 * xi_ * (xi_ * X_ + eta_ * Y_ + zeta_ * Z_) + X_ * V2 - (X_ * (3 * xi_ ** 2 + eta_ ** 2 + zeta_ ** 2) + 2 * Y_ * xi_ * eta_ + 2 * Z_ * xi_ * zeta_)) == 0)
# the print's (105) and (108) give the fall by expansion: dtheta/theta = (2/(3 beta)) drho/rho, dp/p = ((2+3beta)/(3beta)) drho/rho, dp = -g rho dx, p = R rho theta
drho = sp.symbols("drho", real=True)
dth_ = th * 2 / (3 * beta) * drho / rho
dp_ = p * (2 + 3 * beta) / (3 * beta) * drho / rho
dx_ = sp.solve(sp.Eq(dp_, -g * rho * sp.Symbol("dx")), sp.Symbol("dx"))[0]
ok(sp.simplify(dth_ / dx_ + 2 * g / ((3 * beta + 2) * Rg)) == 0)

# ================= the note of 7 March 1867 =================
sg, E_ = sp.symbols("sigma E", positive=True)
n_rig = E_ / (2 * (1 + sg)); K_cub = E_ / (3 * (1 - 2 * sg))
ok(sp.simplify(n_rig / K_cub - 3 * (1 - 2 * sg) / (2 * (1 + sg))) == 0)
ok(sp.solve(sp.Eq(3 * (1 - 2 * sg) / (2 * (1 + sg)), sp.Rational(3, 5)), sg) == [sp.Rational(1, 4)])
ok(sp.diff(3 * (1 - 2 * sg) / (2 * (1 + sg)), sg).subs(sg, sp.Rational(1, 4)) < 0)     # n/K falls as sigma rises: n/K above 3/5 means sigma below 1/4
print("PASS (%d checks); gradients in K per km upward: corrected 0, as sent %+.2f, first result %.2f to %.2f fall, expansion %.2f fall" % (N_, sent, v1a, v1b, ad))
