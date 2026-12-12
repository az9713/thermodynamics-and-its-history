# code/ch03/ep37_sympy.py -- the derivations (Layer 2) of episode 3.7, checked symbolically.
# Run from ROOT:  python -X utf8 code/ch03/ep37_sympy.py      (prints PASS at the end)
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def section(t):
    print("\n== " + t + " ==")


# ------------------------------------------------------------------------------------------------
section("S1. First experiment: L_f = Qdot tau - (t_x - 32) from heat conservation in the ice glass")
Lf, Qd, tau, tx, M = sp.symbols("L_f Qdot tau t_x M", positive=True)
# Heat that entered the glass of ice of mass M (per unit mass of water, degrees of mixture): M Qdot tau.
# It melted the ice (M L_f) and warmed the melt water from 32 to t_x (M (t_x - 32)). The vessel is neglected.
eq = sp.Eq(M * Qd * tau, M * Lf + M * (tx - 32))
sol = sp.solve(eq, Lf)[0]
check(sp.simplify(sol - (Qd * tau - (tx - 32))) == 0, "S1: L_f = Qdot tau - (t_x - 32)")
check(sol.subs({Qd: 7, tau: 21, tx: 40}) == 139, "S1: 7 x 21 - 8 = 139")
# propagation of a half-unit rounding in each printed number (method (d), first order)
dL = sp.Abs(sp.diff(sol, Qd)) * sp.Rational(1, 2) + sp.Abs(sp.diff(sol, tau)) * sp.Rational(1, 2) + sp.Abs(sp.diff(sol, tx)) * sp.Rational(1, 2)
print("S1 first-order method (d): +/- %s" % dL.subs({Qd: 7, tau: 21, tx: 40}))
check(dL.subs({Qd: 7, tau: 21, tx: 40}) == sp.Rational(1, 2) * (21 + 7 + 1), "S1: first-order half-width 14.5 = (21 + 7 + 1)/2")

# ------------------------------------------------------------------------------------------------
section("S2. The glass: L_f = (1 + g) x 139 when the glass of water equivalent G shares the rate and ends at t_x")
G, g = sp.symbols("G g", positive=True)
# Heat rate into the water glass in its first half hour: the glass and its water gain 7 degrees together, so heat in = (M + G) 7.
# Same rate in the ice glass. Total in = (M + G) Qdot tau; taken: M L_f + M (t_x - 32) + G (t_x - 32).
eq2 = sp.Eq((M + G) * Qd * tau, M * Lf + (M + G) * (tx - 32))
sol2 = sp.solve(eq2, Lf)[0]
check(sp.simplify(sol2 - (1 + G / M) * (Qd * tau - (tx - 32))) == 0, "S2: L_f = (1 + G/M)(Qdot tau - (t_x - 32))")
check(sol2.subs({G: sp.Rational(1, 2), M: 5, Qd: 7, tau: 21, tx: 40}) == sp.Rational(1529, 10), "S2: G/M = 1/10: 152.9")

# ------------------------------------------------------------------------------------------------
section("S3. Second experiment: the heat balance")
Mi, Mw, Gg, tw, tf = sp.symbols("M_i M_w G t_w t_f", positive=True)
eq3 = sp.Eq(Mi * Lf + Mi * (tf - 32), (Mw + Gg) * (tw - tf))
sol3 = sp.solve(eq3, Lf)[0]
check(sp.simplify(sol3 - ((Mw + Gg) * (tw - tf) / Mi - (tf - 32))) == 0, "S3: L_f = (M_w + G)(t_w - t_f)/M_i - (t_f - 32)")
v = {Mi: 119, Mw: 135, Gg: 8, tw: 190, tf: 53}
check(sp.nsimplify(sol3.subs(v)) == sp.Rational(143 * 137, 119) - 21, "S3: value 143 x 137/119 - 21")
print("S3 L_f = %s = %.4f" % (sol3.subs(v), float(sol3.subs(v))))
# Black's route: expected rise x = (t_w - 32)(M_w + G)/(M_w + G + M_i); lost = x - (t_f - 32); L = lost (M_w + G + M_i)/M_i
x = (tw - 32) * (Mw + Gg) / (Mw + Gg + Mi)
sol3b = (x - (tf - 32)) * (Mw + Gg + Mi) / Mi
check(sp.simplify(sol3b - sol3) == 0, "S3b: Black's route (expected rise, lost degrees, x 262/119) is the same balance")
print("S3b expected rise: %s = %.4f" % (x.subs(v), float(x.subs(v))))
check(sp.nsimplify(x.subs(v)) == sp.Rational(158 * 143, 262), "S3b: 158 x 143/262")
# sensitivity (first order) to each printed number
for s_, nm in [(Mi, "M_i"), (Mw, "M_w"), (Gg, "G"), (tw, "t_w"), (tf, "t_f")]:
    print("S3 d L_f / d %-3s = %.4f" % (nm, float(sp.diff(sol3, s_).subs(v))))
check(float(sp.diff(sol3, tf).subs(v)) < -1.2 and float(sp.diff(sol3, tw).subs(v)) > 1.2, "S3: L_f is most sensitive to the two thermometer readings (|dL| > 1.2 per degree)")
check(abs(float(sp.diff(sol3, tf).subs(v)) + 143 / 119 + 1) < 1e-9, "S3: dL/dt_f = -(M_w + G)/M_i - 1 = -2.2017")

# ------------------------------------------------------------------------------------------------
section("S4. Cooling-law reconstruction (Newton rule as the model of the diminishing rate, p. 122)")
t, kap, ta, ts0, ts1, H = sp.symbols("t kappa t_a T_0 T_1 H", positive=True)
# water glass: excess eps = t_a - T, d eps/dt = -kappa eps (Newton); heat in = integral of kappa eps dt = eps0 - eps1
eps0, eps1, h = sp.symbols("eps0 eps1 h", positive=True)
eps = eps0 * sp.exp(-kap * t)
heat_in = sp.integrate(kap * eps, (t, 0, h))
check(sp.simplify(heat_in - (eps0 - eps.subs(t, h))) == 0, "S4: heat in over (0, h) = eps(0) - eps(h)")
kap_val = sp.solve(sp.Eq(heat_in.subs({eps0: 14, h: sp.Rational(1, 2)}), 7), kap)[0]
check(sp.simplify(kap_val - 2 * sp.log(2)) == 0, "S4: kappa = 2 ln 2 per hour")
print("S4 kappa = %s = %.4f" % (kap_val, float(kap_val)))
# ice glass: heat in = kappa integral (t_a - T_s(t)) dt with T_s the water at the glass wall
Ts = ts0 + (ts1 - ts0) * t / H
Qlin = sp.integrate(kap * (ta - Ts), (t, 0, H))
check(sp.simplify(Qlin - kap * H * (ta - (ts0 + ts1) / 2)) == 0, "S4: linear rise of the wall water: Q = kappa H (t_a - mean T_s)")
Qn = Qlin.subs({kap: kap_val, ta: 47, ts0: 32, ts1: 40, H: sp.Rational(21, 2)})
print("S4 Q (linear) = %.3f" % float(Qn))
check(abs(float(Qn) - 160.12) < 0.01, "S4: 160.12")
Tm = sp.symbols("T_m")
Tm_sol = sp.solve(sp.Eq(kap_val * sp.Rational(21, 2) * (47 - Tm), 147), Tm)[0]
check(abs(float(Tm_sol) - 36.90) < 0.01, "S4: the mean wall temperature that reproduces 147 is 36.90")

# ------------------------------------------------------------------------------------------------
section("S5. Capacity: heat conservation in a mixture, and Richmann's rule as the equal-capacity case")
m1, m2, c1, c2, T1, T2, Tx = sp.symbols("m_1 m_2 c_1 c_2 T_1 T_2 T_x", positive=True)
Tx_sol = sp.solve(sp.Eq(m1 * c1 * (Tx - T1), m2 * c2 * (T2 - Tx)), Tx)[0]
check(sp.simplify(Tx_sol - (m1 * c1 * T1 + m2 * c2 * T2) / (m1 * c1 + m2 * c2)) == 0, "S5: T_x = (m1 c1 T1 + m2 c2 T2)/(m1 c1 + m2 c2)")
check(sp.simplify(Tx_sol.subs(c2, c1) - (m1 * T1 + m2 * T2) / (m1 + m2)) == 0, "S5: c1 = c2 gives Richmann's mean (3.83)")
# the capacity ratio from a measured mixture (Black p. 80-81; Robison p. 506)
kap2, W, B, w, b, m = sp.symbols("kappa_c W B w b m", positive=True)
cB = sp.solve(sp.Eq(W * (m - w), B * kap2 * (b - m)), kap2)[0]
check(sp.simplify(cB - W * (m - w) / (B * (b - m))) == 0, "S5: c_B = W (m - w)/(B (b - m))")
check(cB.subs({W: 1, B: 1, w: 100, b: 150, m: 120}) == sp.Rational(2, 3), "S5: Black's 100/150/120: 2/3")
check(cB.subs({W: 1, B: 1, w: 50, b: 150, m: 55}) == sp.Rational(1, 19), "S5: Robison's gold: 1/19")
# the three predictions
thm = sp.symbols("theta")
for (wm, mm, tw_, tm_, want) in [(1, 1, 150, 100, 130), (1, 1, 100, 150, 120), (2, 3, 100, 150, 125)]:
    r = sp.solve(sp.Eq(wm * (tw_ - thm) if tw_ > tm_ else wm * (thm - tw_),
                       (mm * sp.Rational(2, 3) * (thm - tm_)) if tw_ > tm_ else (mm * sp.Rational(2, 3) * (tm_ - thm))), thm)[0]
    check(r == want, "S5: prediction %d" % want)
# the fraction of the way from the water's degree to the mercury's: kappa/(kappa+1) (3.24)
k_ = sp.symbols("k", positive=True)
frac = sp.simplify(((k_ * 150 + 100) / (k_ + 1) - 100) / 50)
check(sp.simplify(frac - k_ / (k_ + 1)) == 0, "S5: fraction of the way = k/(k+1)")
check(frac.subs(k_, sp.Rational(2, 3)) == sp.Rational(2, 5) and frac.subs(k_, 1) == sp.Rational(1, 2), "S5: 2/5 and 1/2")
check(abs(float(frac.subs(k_, sp.Rational(13575, 1000))) - 0.9314) < 0.0001, "S5: 0.9314")
# uncertainty of kappa from one mixture reading with a thermometer of half-degree reading error
dk = sp.Abs(sp.diff(cB, m)) * sp.Rational(1, 2)
val = dk.subs({W: 1, B: 1, w: 100, b: 150, m: 120})
print("S5 method (d) on kappa = 20/30 with m = 120 +/- 1/2: +/- %s = %.4f" % (val, float(val)))
check(val == sp.Rational(1, 36), "S5: +/- 1/36 = 0.0278 in kappa from the mixture degree alone")

print("\nPASS  ep37_sympy.py  (%d checks)" % N)
