# code/ch03/ep31_sympy.py -- SymPy checks of every derivation of episode 3.1.
# Run from ROOT:  python -X utf8 code/ch03/ep31_sympy.py      (prints PASS at the end)
# Each check below matches a step that the text writes out by hand; the script does not replace the hand proof.
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1
    print("ok:", label)


tau, kappa, t0, ta, z, h, T = sp.symbols("tau kappa t0 t_a z h T", positive=True, real=True)
t = sp.Function("t")

# ---- 1. The whole-heat form (p. 827), equation (3.11): dt/dtau = -kappa t, t(0) = t0
ode_whole = sp.Eq(t(tau).diff(tau), -kappa * t(tau))
sol_whole = sp.dsolve(ode_whole, t(tau), ics={t(0): t0})
check(sp.simplify(sol_whole.rhs - t0 * sp.exp(-kappa * tau)) == 0, "(3.11) dsolve: t = t0 exp(-kappa tau)")
# the hand proof: u = t exp(kappa tau) has u' = (t' + kappa t) exp(kappa tau) = 0
tt = sp.Function("tt")
u = tt(tau) * sp.exp(kappa * tau)
du = sp.diff(u, tau)
check(sp.simplify(du - (tt(tau).diff(tau) + kappa * tt(tau)) * sp.exp(kappa * tau)) == 0, "(3.11) step: u' = (t' + kappa t) e^{kappa tau}")
check(sp.simplify(du.subs(tt(tau).diff(tau), -kappa * tt(tau))) == 0, "(3.11) step: u' = 0 when t' = -kappa t")
check(sp.simplify(t0 * sp.exp(-kappa * tau) * sp.exp(kappa * tau) - t0) == 0, "(3.11) step: u = t0 at tau = 0 and u is the constant t0")
check(sp.diff(t0 * sp.exp(-kappa * tau), tau) + kappa * (t0 * sp.exp(-kappa * tau)) == 0, "(3.11) check by substitution")

# ---- 2. The excess form (p. 828), equation (3.2): d(eps)/dtau = -kappa eps, eps = t - t_a, t_a constant
eps = sp.Function("eps")
sol_exc = sp.dsolve(sp.Eq(eps(tau).diff(tau), -kappa * eps(tau)), eps(tau), ics={eps(0): t0 - ta})
check(sp.simplify(sol_exc.rhs - (t0 - ta) * sp.exp(-kappa * tau)) == 0, "(3.2) dsolve: eps = eps0 exp(-kappa tau)")
t_exc = ta + (t0 - ta) * sp.exp(-kappa * tau)
check(sp.simplify(sp.diff(t_exc, tau) + kappa * (t_exc - ta)) == 0, "(3.2) t = t_a + (t0 - t_a) e^{-kappa tau} satisfies dt/dtau = -kappa (t - t_a)")
check(sp.simplify(t_exc.subs(tau, 0) - t0) == 0, "(3.2) initial value")
# d(eps)/dtau = dt/dtau because t_a is constant
check(sp.diff(t_exc - ta, tau) == sp.diff(t_exc, tau), "(3.2) step: eps' = t' for constant t_a")

# ---- 3. "totus" against "excessus" (3.3)
t_whole = t0 * sp.exp(-kappa * tau)
diff_forms = sp.simplify(t_exc - t_whole)
check(sp.simplify(diff_forms - ta * (1 - sp.exp(-kappa * tau))) == 0, "(3.3) difference of the two solutions = t_a (1 - e^{-kappa tau})")
check(sp.simplify(diff_forms.subs(ta, 0)) == 0, "(3.3) zero when t_a = 0")
check(sp.simplify(diff_forms.subs({ta: 2, kappa: 1, tau: 1})) != 0, "(3.3) not zero for t_a = 2 at tau = 1")
check(sp.limit(diff_forms, tau, sp.oo) == ta, "(3.3) the difference tends to t_a as tau grows")
check(sp.limit(t_exc, tau, sp.oo) == ta and sp.limit(t_whole, tau, sp.oo) == 0, "(3.3) the excess form tends to the air, the whole form to the zero of the scale")
# shift of the zero: s = t + z
s_ = t_exc + z
check(sp.simplify(sp.diff(s_, tau) + kappa * (s_ - (ta + z))) == 0, "(3.3) s = t + z obeys ds/dtau = -kappa (s - (t_a + z))")
check(sp.simplify((s_ - (ta + z)) - (t_exc - ta)) == 0, "(3.3) the excess is the same on every scale (invariant under t -> t + z)")
# the scale whose zero is at the air: z = -t_a
check(sp.simplify(sp.diff(t_exc - ta, tau) + kappa * (t_exc - ta)) == 0, "(3.3) with the zero at the air the excess law is the whole law")

# ---- 4. The interval form and the functional equation (3.12)
c = sp.symbols("c", positive=True)
# loss in an interval proportional to the heat at its start, loss fraction c(h): t_{n+1} = (1 - c) t_n
c_of_h = 1 - sp.exp(-kappa * h)           # the exact fraction lost in an interval h under (3.11)
check(sp.simplify(c_of_h.subs(h, 2 * h) - (2 * c_of_h - c_of_h ** 2)) == 0, "(3.12) chi(2h) = 2 chi(h) - chi(h)^2 under (3.11)")
check(sp.simplify((c_of_h.subs(h, 2 * h) - 2 * c_of_h) + c_of_h ** 2) == 0, "(3.12) chi(2h) - 2 chi(h) = - chi(h)^2: the loss is not proportional to the interval")
check(sp.series(c_of_h, h, 0, 3).removeO() == kappa * h - kappa ** 2 * h ** 2 / 2, "(3.12) chi(h) = kappa h - (kappa h)^2/2 + O(h^3)")
check(sp.limit(c_of_h / h, h, 0) == kappa, "(3.12) chi(h)/h -> kappa as h -> 0")
# the three readings of 'the whole heat of the interval': start, end, mean
rho_start = 1 - c
rho_end = 1 / (1 + c)
rho_mean = (1 - c / 2) / (1 + c / 2)
cval = sp.Rational(1, 5)
print("   ratios per interval for c = 1/5: start", rho_start.subs(c, cval), " end", rho_end.subs(c, cval), " mean", rho_mean.subs(c, cval))
check(rho_start.subs(c, cval) == sp.Rational(4, 5) and rho_end.subs(c, cval) == sp.Rational(5, 6) and rho_mean.subs(c, cval) == sp.Rational(9, 11),
      "(3.12) 'whole heat' at the start, the end, the mean of the interval give 4/5, 5/6, 9/11 for c = 1/5")
check(len({sp.Rational(4, 5), sp.Rational(5, 6), sp.Rational(9, 11)}) == 3, "(3.12) the three readings give three different ratios")
# exponential solves rho(a+b) = rho(a) rho(b)
a_, b_ = sp.symbols("a b", positive=True)
check(sp.simplify(sp.exp(-kappa * (a_ + b_)) - sp.exp(-kappa * a_) * sp.exp(-kappa * b_)) == 0, "(3.12) rho(h) = e^{-kappa h} satisfies rho(a+b) = rho(a) rho(b)")
# the Cauchy step: f(h) = -kappa h is additive and f(1/n) = f(1)/n
n_ = sp.symbols("n", positive=True, integer=True)
f = lambda x: -kappa * x
check(sp.simplify(f(a_ + b_) - f(a_) - f(b_)) == 0 and sp.simplify(n_ * f(1 / n_) - f(1)) == 0, "(3.12) f = ln rho = -kappa h is additive and n f(1/n) = f(1)")

# ---- 5. Column 2 as time in half-lives (3.13)
g0 = sp.symbols("g0", real=True)
Thalf = sp.log(2) / kappa
t_of_tau = 12 * 2 ** (g0 - 1) * sp.exp(-kappa * tau)
g_of_tau = 1 + sp.log(t_of_tau / 12, 2)
check(sp.simplify(sp.expand_log(g_of_tau, force=True) - (g0 - tau / Thalf)) == 0, "(3.13) g = 1 + log2(t/12) = g0 - tau/T with T = ln 2 / kappa")
check(sp.simplify((t_of_tau.subs(tau, Thalf)) - t_of_tau.subs(tau, 0) / 2) == 0, "(3.13) the heat halves in the time T = ln 2 / kappa")
check(sp.simplify((12 * 2 ** (sp.Symbol("g") - 1)).subs(sp.Symbol("g"), 1 + sp.log(sp.Symbol("x") / 12, 2)) - sp.Symbol("x")) == 0, "(3.13) the inverse of g = 1 + log2(t/12) is t = 12 * 2^(g-1)")
# step of 1/4 in g is T/4 in time
check(sp.simplify((g_of_tau.subs(tau, 0) - g_of_tau.subs(tau, Thalf / 4)) - sp.Rational(1, 4)) == 0, "(3.13) a step of 1/4 in g is T/4 of time")
# Amontons's ratio 1/2 per interval: rho = 1/2 iff h = T
check(sp.simplify(sp.exp(-kappa * Thalf) - sp.Rational(1, 2)) == 0, "(3.16) rho = 1/2 exactly when h = ln 2 / kappa")

# ---- 6. Two anchors (3.14)
t1, t2, s = sp.symbols("t1 t2 s", positive=True)
whole_s = t1 * (t2 / t1) ** s
exc_s = ta + (t1 - ta) * ((t2 - ta) / (t1 - ta)) ** s
check(sp.simplify(whole_s.subs(s, 0) - t1) == 0 and sp.simplify(whole_s.subs(s, 1) - t2) == 0, "(3.14) whole form through both anchors")
check(sp.simplify(exc_s.subs(s, 0) - t1) == 0 and sp.simplify(exc_s.subs(s, 1) - t2) == 0, "(3.14) excess form through both anchors")
# the time between two degrees from the whole form: tau = ln(t1/t2)/kappa
check(sp.simplify(sp.solve(sp.Eq(t1 * sp.exp(-kappa * T), t2), T)[0] - sp.log(t1 / t2) / kappa) == 0, "(3.14) tau = (1/kappa) ln(t1/t2)")
check(sp.simplify(sp.solve(sp.Eq(ta + (t1 - ta) * sp.exp(-kappa * T), t2), T)[0] - sp.log((t1 - ta) / (t2 - ta)) / kappa) == 0, "(3.14) tau = (1/kappa) ln((t1 - t_a)/(t2 - t_a))")
# base change of logarithms: log_rho x = ln x / ln rho (3.16)
x_, r_ = sp.symbols("x r", positive=True)
check(sp.simplify(sp.log(x_, r_) - sp.log(x_) / sp.log(r_)) == 0, "(3.16) log_rho x = ln x / ln rho: one table of logarithms serves every ratio")
# the number n of equal intervals between t0 and t_n = t0 rho^n
nn, tn = sp.symbols("nn t_n", positive=True)
check(sp.simplify(sp.solve(sp.Eq(t0 * r_ ** nn, tn), nn)[0] - sp.log(tn / t0) / sp.log(r_)) == 0, "(3.16) n = ln(t_n/t0)/ln(rho)")

# ---- 7. Three readings at equal steps (3.9)
e0, r = sp.symbols("e0 r", positive=True)
x0, x1, x2 = ta + e0, ta + e0 * r, ta + e0 * r ** 2
ta_est = sp.simplify((x0 * x2 - x1 ** 2) / (x0 + x2 - 2 * x1))
check(sp.simplify(ta_est - ta) == 0, "(3.9) (x0 x2 - x1^2)/(x0 + x2 - 2 x1) = t_a")
check(sp.simplify((x2 - x1) / (x1 - x0) - r) == 0, "(3.9) (x2 - x1)/(x1 - x0) = r")
check(sp.simplify((x0 + x2 - 2 * x1) - e0 * (1 - r) ** 2) == 0, "(3.9) the denominator x0 + x2 - 2 x1 = e0 (1 - r)^2")
check(sp.simplify(x0 * x2 - x1 ** 2 - ta * e0 * (1 - r) ** 2) == 0, "(3.9) numerator = t_a e0 (1-r)^2")

# ---- 8. The oil thermometer (3.4)
V, V0, Vb = sp.symbols("V V0 V_b")
deg = 12 * (V - V0) / (Vb - V0)
check(sp.simplify(deg.subs(V, V0)) == 0 and sp.simplify(deg.subs(V, Vb)) == 12, "(3.4) the degree is 0 at melting snow and 12 at body heat")
check(sp.diff(12 * (V - 10000) / 256, V) == sp.Rational(3, 64), "(3.4) 12/256 = 3/64 degree per part of oil volume")
check(sp.Rational(1, 2) * sp.Rational(3, 64) == sp.Rational(3, 128), "(3.4) half a part is 3/128 = 0.0234 degree")

# ---- 9. Amontons's zero (3.8)
hf, hb, tf, tb, th = sp.symbols("h_f h_b t_f t_b theta", positive=True)
line = hf + (hb - hf) * (th - tf) / (tb - tf)
th0 = sp.solve(sp.Eq(line, 0), th)[0]
check(sp.simplify(th0 - (tf - hf * (tb - tf) / (hb - hf))) == 0, "(3.8) zero of the spring: theta0 = t_f - h_f (t_b - t_f)/(h_b - h_f)")
zint = hf / (hb - hf)
check(sp.simplify((tf - th0) / (tb - tf) - zint) == 0, "(3.8) distance below freezing in intervals = h_f/(h_b - h_f)")
check(zint.subs({hf: sp.Rational(103, 2), hb: 73}) == sp.Rational(103, 43), "(3.8) 51 1/2 / 21 1/2 = 103/43")
check(sp.simplify(sp.diff(zint, hf) - hb / (hb - hf) ** 2) == 0 and sp.simplify(sp.diff(zint, hb) + hf / (hb - hf) ** 2) == 0, "(3.8) dz/dh_f = h_b/(h_b - h_f)^2 > 0; dz/dh_b = -h_f/(h_b - h_f)^2 < 0")
check(zint.subs({hf: 51, hb: sp.Rational(147, 2)}) == sp.Rational(34, 15) and zint.subs({hf: 52, hb: sp.Rational(145, 2)}) == sp.Rational(104, 41),
      "(3.8) corners of the (d) bound: 51/(73.5 - 51) = 34/15 and 52/(72.5 - 52) = 104/41")
# the same line, read in pouces only: h = 0 is 51 1/2 pouces below freezing and the interval is 21 1/2 pouces
check(sp.Rational(103, 2) / sp.Rational(43, 2) == sp.Rational(103, 43), "(3.8) in pouces: 51 1/2 / 21 1/2")
# 51 1/2 : 73 = 103 : 146
check(sp.Rational(103, 2) / 73 == sp.Rational(103, 146), "(3.5) 51 1/2 : 73 = 103 : 146")
# Amontons's conversion of p. 200: 258 lignes / 34 1/2
check(sp.Rational(258) / sp.Rational(69, 2) == sp.Rational(172, 23), "(3.7) 258 / 34 1/2 = 172/23 = 7 11/23 lignes")

# ---- 10. The table (3.1)
g = sp.symbols("g")
f_g = 12 * 2 ** (g - 1)
check([f_g.subs(g, k) for k in (1, 2, 3, 4, 5)] == [12, 24, 48, 96, 192], "(3.1) 12*2^(g-1) at g = 1..5: 12, 24, 48, 96, 192")
check(sp.simplify(f_g.subs(g, g + 1) / f_g) == 2 and sp.simplify(f_g.subs(g, g + sp.Rational(1, 4)) / f_g - 2 ** sp.Rational(1, 4)) == 0, "(3.1) one step of g multiplies by 2; a quarter step by 2^(1/4)")
check(sp.simplify(12 * 2 ** (sp.Rational(3, 2) - 1) - 12 * sp.sqrt(2)) == 0, "(3.1) g = 3/2 gives 12 sqrt 2 = 16.97")

# ---- 11. Heat given to moving air (3.11, Layer 2: where the capacity enters)
C, k = sp.symbols("C k", positive=True)
Tt = sp.Function("T")
ode_cap = sp.Eq(C * Tt(tau).diff(tau), -k * (Tt(tau) - ta))
sol_cap = sp.dsolve(ode_cap, Tt(tau), ics={Tt(0): t0})
check(sp.simplify(sol_cap.rhs - (ta + (t0 - ta) * sp.exp(-k * tau / C))) == 0, "(3.11) C dT/dtau = -k (T - t_a) gives kappa = k/C")

print("\nep31_sympy: %d checks" % N)
print("PASS")
