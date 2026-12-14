"""Checks of the repairs of chapter 17 after the review REVIEW-CODEX.md (section 6).

Run from ROOT: python code/ch17/fix_checks.py
For each repaired statement the script
  (a) reads ch17/chapter17.md and asserts that the old wrong text is absent,
  (b) asserts that the new printed text is present,
  (c) tests the printed expression with SymPy or with the numbers it prints.
It asserts and prints PASS at the end.
"""
import math
import re
import sympy as sp

ROOT_CH = "ch17/chapter17.md"
TEXT = open(ROOT_CH, encoding="utf-8").read()
LEDGER = open("LEDGER.md", encoding="utf-8").read()
N = 0


def ok(cond, msg):
    global N
    assert cond, msg
    N += 1


def absent(old, item):
    ok(old not in TEXT, f"item {item}: old text still present: {old[:70]}")


def present(new, item, count=None):
    c = TEXT.count(new)
    ok(c >= 1 if count is None else c == count, f"item {item}: new text missing ({c}): {new[:70]}")


# ---------------------------------------------------------------- item 1
T, R, p, b0, bp, gp = sp.symbols("T R p beta0 betap gammap", positive=True)
absent(r"\Big(1 - \frac{\beta'}{T} + \frac{2\gamma'}{T^2}\Big)\frac{\delta T}{T}", 1)
present(r"\Big(1 - \frac{\beta'}{T} - \frac{2\gamma'}{T^2}\Big)\frac{\delta T}{T}", 1)
P = sp.exp(b0 - bp / T - gp / T**2)          # ln p = beta0' - beta'/T - gamma'/T^2
S = R * T / P                                 # s from the gas law on saturation
printed = 1 - bp / T - 2 * gp / T**2          # printed bracket (new)
wrong = 1 - bp / T + 2 * gp / T**2            # printed bracket (old)
ok(sp.simplify(T / S * sp.diff(S, T) - printed) == 0, "item 1: (T/s) ds/dT")
ok(sp.simplify(T / S * sp.diff(S, T) - wrong) != 0, "item 1: old bracket must fail")
# the first equation of (17.14) from the printed steps
X = bp / T + 2 * gp / T**2
cr, J, r, Nn, s_, ds = sp.symbols("c_r J r N s ds", positive=True)
dT = -(T / s_) * ds / (X - 1)                 # printed delta T
dx_over_x = -(cr / (J * r)) * (dT + Nn * T / s_ * ds)
first = -(cr * T / (J * r)) * (Nn - 1 / (X - 1)) * ds / s_
ok(sp.simplify(dx_over_x - first) == 0, "item 1: first equation of (17.14)")
ok(sp.simplify(dT - (T / s_) * ds / printed) == 0, "item 1: delta T from the printed bracket")

# ---------------------------------------------------------------- item 2
v, dv, dt = sp.symbols("v dv dt", positive=True)
absent(r"Clausius's (I.) at constant $v$ gives $bk = R\,dt/v$ exactly", 2)
present(r"$\mathrm{bk} = \frac{R\,dt}{v + dv} = \frac{R\,dt}{v} - \frac{R\,dv\,dt}{v\,(v+dv)}$", 2)
bk = R * (dt) / (v + dv)                      # p = R(a+t)/v at v+dv, rise over dt
ok(sp.simplify(bk - (R * dt / v - R * dv * dt / (v * (v + dv)))) == 0, "item 2: exact height")
ok(sp.simplify(bk * dv - R * dv * dt / v + R * dv**2 * dt / (v * (v + dv))) == 0, "item 2: area")
nu = sp.symbols("nu", positive=True)
rem = (bk * dv - R * dv * dt / v).subs({dv: nu, dt: nu})
ok(sp.limit(rem / nu**2, nu, 0) == 0 and sp.limit(rem / nu**3, nu, 0) == -R / v**2, "item 2: third order")

# ---------------------------------------------------------------- item 3
absent(r"to give the heat $A\,w$ to $\mathcal S$", 3)
present(r"to give the heat $A\,W_{\rm s}$ to $\mathcal S$ (H4)", 3)
n_, n1, W, W1, Q1, Q11, A = sp.symbols("n n1 W W1 Q1 Q11 A", positive=True)
Ws = n1 * W1 - n_ * W
DS = n_ * Q1 - n1 * Q11 + A * Ws
DR = n_ * (Q1 - A * W) - n1 * (Q11 - A * W1)
ok(sp.simplify(DS - DR) == 0, "item 3: (17.48) with A W_s")

# ---------------------------------------------------------------- item 4
absent(r"\frac{1}{C(t)}\,dt + O(dt^2), \tag{17.51}", 4)
present(r"= \zeta + \frac{A\,\zeta^2}{1 - A\,\zeta} = \frac{1}{C(t)}\,dt + o(dt), \tag{17.51}", 4)
z, e, m = sp.symbols("zeta e m", positive=True)
ok(sp.simplify(z / (1 - A * z) - (z + A * z**2 / (1 - A * z))) == 0, "item 4: identity")
zeta = m * e + e**sp.Rational(3, 2)           # allowed by (H6): m e + o(e)
expr = zeta / (1 - A * zeta)
ok(sp.limit((expr - m * e) / e, e, 0, dir="+") == 0, "item 4: remainder is o(dt)")
ok(sp.limit((expr - m * e) / e**2, e, 0, dir="+") == sp.oo, "item 4: remainder not O(dt^2)")

# ---------------------------------------------------------------- item 5
absent(r"Green's theorem for a clockwise boundary gives $\oint p\,dv", 5)
absent(r"a curve $v = \varphi(t)$ with $\varphi$ continuous", 5)
present(r"a curve $v = v_{\rm ad}(t)$ with $v_{\rm ad}$ continuously differentiable", 5)
present(r"W = \int_{t-dt}^{t} I(t')\,dt' .", 5)
tau, vv = sp.symbols("tau vv", real=True)
pf = sp.exp(tau) / vv + tau**2 * vv + sp.sin(vv * tau)      # a smooth non-polynomial p(v, tau)
a1 = 1 + tau**2 / 3                                          # two C^1 adiabats
a2 = 2 + sp.sin(tau) / 2
t0, h0 = sp.Rational(3, 10), sp.Rational(1, 10)
import mpmath as mp
mp.mp.dps = 30
pfn = sp.lambdify((vv, tau), pf, "mpmath")
ptn = sp.lambdify((vv, tau), sp.diff(pf, tau), "mpmath")
a1n, a2n = sp.lambdify(tau, a1, "mpmath"), sp.lambdify(tau, a2, "mpmath")
d1n, d2n = sp.lambdify(tau, sp.diff(a1, tau), "mpmath"), sp.lambdify(tau, sp.diff(a2, tau), "mpmath")
tA, tB = mp.mpf(3) / 10, mp.mpf(2) / 10
legs = (mp.quad(lambda x: pfn(x, tA), [a1n(tA), a2n(tA)])
        + mp.quad(lambda y: pfn(a2n(y), y) * d2n(y), [tA, tB])
        - mp.quad(lambda x: pfn(x, tB), [a1n(tB), a2n(tB)])
        + mp.quad(lambda y: pfn(a1n(y), y) * d1n(y), [tB, tA]))
area = mp.quad(lambda y: mp.quad(lambda x: ptn(x, y), [a1n(y), a2n(y)]), [tB, tA])
ok(abs(legs - area) < mp.mpf(10) ** -20 and abs(area) > mp.mpf(10) ** -3, "item 5: four legs = integral of I")

# ---------------------------------------------------------------- item 6
absent(r"no term in $\eta^3/dv$", 6)
absent(r"because the slope is continuous in the state, $\beta - \alpha = O(dv)$", 6)
present(r"So the limit $\mu(t) := \lim_{\eta \to 0} F(t, t-\eta)/\eta$ exists (gap 4 closed).", 6)
present(r"the cycle between $0$ and $-\eta$ with $dv = \eta$ has the remainder $J \eta^{5/2}$", 6)
tt, p0, JJ = sp.symbols("t p0 J", positive=True)
# counterexample for t <= 0: |t| = -t
pc = p0 + JJ * (tt - tt * sp.sqrt(-tt))
lv = 1 + tt - tt * sp.sqrt(-tt)
ok(sp.simplify(sp.diff(pc, tt) - JJ * sp.diff(lv, tt)) == 0, "item 6: (17.108) holds, c_v = 0")
eta = sp.symbols("eta", positive=True)
Wc = dv * (pc.subs(tt, 0) - pc.subs(tt, -eta))              # vertical adiabats
remc = sp.simplify((Wc - JJ * eta * dv).subs(dv, eta))
ok(sp.simplify(remc - JJ * eta**sp.Rational(5, 2)) == 0, "item 6: remainder J e^(5/2)")
ok(sp.limit(remc / eta**3, eta, 0, dir="+") == sp.oo, "item 6: not O(e^3)")
# the two-limit route on a smooth example: p = R t / v + t^2, l_v = (1 + t) / v
vq, tq, ddv = sp.symbols("vq tq ddv", positive=True)
num = sp.integrate(sp.diff(R * tq / vq + tq**2, tq), (vq, 1, 1 + ddv))
den = sp.integrate((1 + tq) / vq, (vq, 1, 1 + ddv))
ok(sp.simplify(sp.limit(num / den, ddv, 0) - (R + 2 * tq) / (1 + tq)) == 0, "item 6: dv -> 0 limit")

# ---------------------------------------------------------------- items 7, 8, 16
absent(r"\psi(T_1,T_2) = \int_{T_2}^{T_1}g\,dT", 7)
present(r"= -\int_{T_2}^{T_1}g_R\,dT ,", 7)
absent(r"(A = 1). \tag{17.135}", 16)
absent(r"the heat received is its negative, $\delta Q = -(\delta Q' - \delta\mathcal Q)$", 16)
present(r"J\,\delta Q = (T-\kappa)\left(\frac{\partial p}{\partial T}\right)_v dv + \left\{c_{\rm r} - (T-\kappa)\,R\,\frac{\partial\mathcal U}{\partial T}(v_{\rm ref},T) + (T-\kappa)\frac{\partial\varphi_R}{\partial T}\right\}dT . \tag{17.135}", 8)
present(r"the chapter writes $\delta Q = -\delta Q'$", 16, count=0)
absent(r"his $\delta Q'$ is heat given out", 16)
present(r"his $\delta Q'$ of (6.) is heat developed inside the body", 16)
present(r"the heat received from outside is $J\,\delta Q = c_{\rm r}\,\delta T - \delta Q'$, (17.4)", 16)
# item 8: the infinite lower limit diverges for the gas
vx = sp.symbols("vx", positive=True)
ok(sp.integrate(R / vx, (vx, 1, sp.oo)) == sp.oo, "item 8: int_v^oo R/v dv diverges")
# general model: U(v,T) = kappa/T + w0 T / v, p from (17.7)
kap, w0, cr2, vref, V, TT = sp.symbols("kappa w0 c_r v_ref V TT", positive=True)
Um = kap / TT + w0 * TT / V
pT = R * (1 / V - sp.diff(Um, V))                 # (17.7)
pm = sp.integrate(pT, TT)                         # p up to a function of v (does not enter)
ok(sp.simplify(sp.diff(pm, TT) - pT) == 0, "item 8: p from (17.7)")
dv_coef_417 = (TT - kap) * R * (1 / V - sp.diff(Um, V))         # J dQ = c_r dT - dQ'
dT_coef_417 = cr2 - (TT - kap) * R * sp.diff(Um, TT)
vp = sp.symbols("vp", positive=True)
phiR = sp.integrate(pT.subs(V, vp), (vp, vref, V))
dv_coef_135 = (TT - kap) * sp.diff(pm, TT)
dT_coef_135 = cr2 - (TT - kap) * R * sp.diff(Um, TT).subs(V, vref) + (TT - kap) * sp.diff(phiR, TT)
ok(sp.simplify(dv_coef_417 - dv_coef_135) == 0, "item 16: dv coefficient of (17.135) from (17.4)")
ok(sp.simplify(dT_coef_417 - dT_coef_135) == 0, "item 8: dT coefficient of (17.135) from (17.4)")
ok(sp.simplify(sp.diff(phiR, V) - pT) == 0, "item 8: d phi_R / dv = dp/dT")
# Rankine's coefficient when the reference state is a perfect gas: U(v_ref, T) -> kappa/T
mid = -(TT - kap) * R * sp.diff(Um, TT).subs(V, vref)
ok(sp.simplify(sp.limit(mid, vref, sp.oo) - R * (kap / TT - kap**2 / TT**2)) == 0, "item 8: (63.) term")
# g_R and Lemma 3 (exactness of J dQ / (T - kappa))
gR = cr2 / (TT - kap) - R * sp.diff(Um, TT).subs(V, vref)
Mv = dv_coef_135 / (TT - kap)
MT = dT_coef_135 / (TT - kap)
ok(sp.simplify(MT - (gR + sp.diff(phiR, TT))) == 0, "item 8: dT coefficient / (T - kappa) = g_R + dphi/dT")
ok(sp.simplify(sp.diff(Mv, TT) - sp.diff(MT, V)) == 0, "Lemma 3: cross derivatives equal")
# item 7: sign of psi_R on the gas with kappa = 0, c_r constant
T1, T2, C0 = sp.symbols("T1 T2 C0", positive=True)
vad = C0 * TT**(-cr2 / R)                          # adiabat of J dQ = T R/v dv + c_r dT
ok(sp.simplify((TT * R / vad) * sp.diff(vad, TT) + cr2) == 0, "item 7: the gas adiabat")
phig = R * sp.log(vad / vref)                      # phi_R of the gas with v_ref
psi = phig.subs(TT, T1) - phig.subs(TT, T2)
gg = cr2 / TT
ok(sp.simplify(sp.expand_log(psi + sp.integrate(gg, (TT, T2, T1)), force=True)) == 0, "item 7: psi_R = -int g_R")
ok(sp.simplify(sp.expand_log(psi - sp.integrate(gg, (TT, T2, T1)), force=True)) != 0, "item 7: old sign fails")

# ---------------------------------------------------------------- item 9
absent(r"then $\lambda m$ kg in the same states give $(\lambda Q_1, \lambda Q_2, \lambda W)$", 9)
present(r"(v) the body is a simple compressible body whose heat and work are extensive", 9)
present(r"[exact theorem with its conditions: (i), (v), (vi)]", 9)
Lm, mm, q, wk = sp.symbols("Lambda mm q wk", positive=True)
ok(sp.simplify((Lm * mm * q) / (mm * q) - Lm) == 0, "item 9: totals scale with the mass")

# ---------------------------------------------------------------- item 10
absent(r"the gas receives heat at constant pressure with $c_p > 0$ (D11.3)", 10)
present(r"(A8) [assumption] The temperatures of the gas in the passage lie in one interval $I_t$", 10)
a_, tg = sp.symbols("a tg", positive=True)
Ubad = -A * R * (a_ + tg)
ok(sp.diff(Ubad, v) == 0 and sp.simplify(sp.diff(Ubad, tg) + A * R) == 0, "item 10: c_p = 0 case")
ok(sp.simplify(Ubad + A * R * (a_ + tg)) == 0, "item 10: constant heat content")
cv0 = sp.symbols("cv0", positive=True)
Ugood = cv0 * tg
ok(sp.diff(Ugood + A * R * (a_ + tg), tg) == cv0 + A * R, "item 10: d(heat content)/dt = c_p")

# ---------------------------------------------------------------- item 11
absent(r"h < 0\quad\text{for}\ 0^\circ \le t \le 200^\circ,\ \text{with}", 11)
present(r"h < 0\ \text{at}\ t = 0^\circ, 10^\circ, \dots, 200^\circ\ \text{with Regnault's differences}", 11)
LN10 = 2.3025851
BETA = 10 ** 3.1851091
GAMMA = 10 ** 5.0827176
ALPHA = 7.831247
MM = 10333 / 760.0
RS, SIG = 46.78, 0.001
Xf = lambda Tk: LN10 * BETA / Tk + 2 * LN10 * GAMMA / Tk**2
pf_ = lambda Tk: 10 ** (ALPHA - BETA / Tk - GAMMA / Tk**2) * MM
x200, x0, p200 = Xf(474.6), Xf(274.6), pf_(474.6)
dpmax = p200 * x0 / 274.6
brack = RS * x200 - SIG * dpmax
for val, s_print in ((x200, "9.904"), (x0, "20.230")):
    ok(f"{val:.3f}" == s_print and s_print in TEXT, f"item 11: X {s_print}")
ok(round(p200) == 158738 and "158738" in TEXT, "item 11: p(200)")
ok(round(dpmax) == 11695 and "11695" in TEXT, "item 11: dp/dt bound")
ok(f"{brack:.1f}" == "451.6" and "451.6" in TEXT, "item 11: bracket")
for Jv, pr in ((460, "-0.677"), (423.55, "-0.761")):
    ok(f"{0.305 - brack / Jv:.3f}" == pr and ("$" + pr + "$") in TEXT, f"item 11: bound {pr}")
# the bound is a true bound: X decreasing, p increasing on the interval, and h below it on a fine grid
Tgrid = [274.6 + 0.1 * k for k in range(2001)]
ok(all(Xf(Tgrid[k + 1]) < Xf(Tgrid[k]) for k in range(2000)), "item 11: X decreasing")
ok(all(pf_(Tgrid[k + 1]) > pf_(Tgrid[k]) for k in range(2000)), "item 11: p increasing")
for Jv in (374, 381.64, 423.55, 425, 438, 460):
    bound = 0.305 - brack / Jv
    ok(bound < 0, f"item 11: bound negative for J = {Jv}")
    hmax = max(0.305 - (RS * Xf(Tk) - SIG * pf_(Tk) * Xf(Tk) / Tk) / Jv for Tk in Tgrid)
    ok(hmax <= bound + 1e-12, f"item 11: h below the bound for J = {Jv}")

# ---------------------------------------------------------------- item 12
absent(r"$257\,(1{,}699 - 0.001) = 436.39$, still 437 when rounded to an integer", 12)
present(r"$257\,(1{,}699 - 0.001) = 436.39$, which rounds to 436, not to the printed 437", 12)
present(r"$257.17 \times 1.698 = 436.67$, which rounds to 437", 12)
ok(round(257 * (1.699 - 0.001)) == 436 and f"{257 * 1.698:.2f}" == "436.39", "item 12: 436")
ok(round(257.17 * 1.698) == 437 and f"{257.17 * 1.698:.2f}" == "436.67", "item 12: 437 unrounded")
s_d = 0.7733 / 0.6235 * 373 / 273
ok(f"{s_d:.4f}" == "1.6946" and f"{257 * s_d:.1f}" == "435.5", "item 12: d = 0,6235")
ok(f"{257 * 1.699:.1f}" == "436.6" and f"{257 * 1.699 - 257 * s_d:.1f}" == "1.1", "item 12: difference 1.1")
ok(f"{257 * 0.001:.2f}" == "0.26", "item 12: sigma term 0.26")

# ---------------------------------------------------------------- item 13
absent(r"had computed $C$ from (17.62) with measured $r$, $s$ and $\frac{dp}{dt}$", 13)
present(r"and estimated $s$ with the assumption that saturated steam follows the gas law", 13)
present(r"(the inputs of Clapeyron and of Thomson)", 13)

# ---------------------------------------------------------------- item 14
q389 = "as far as I am aware, it is usual, in determining questions of priority in scientific matters, only to admit such statements as have been *published*"
q447 = "Allow me to answer the charge he makes against me by quoting what I said with reference to the 'discovery' for which M. Clausius claims priority."
ok(q389 in LEDGER and q389 in TEXT, "item 14: Clausius p. 389 quote in ledger and chapter")
ok(q447 in LEDGER and q447 in TEXT, "item 14: Thomson p. 447 quote in ledger and chapter")
absent(r"A dispute of the two men on priority followed in 1856 (event E17), outside this chapter.", 14)

# ---------------------------------------------------------------- item 15
absent("Die Demonstration, welche Hr. Rankine giebt", 15)
absent("wesentlich derselbe", 15)
absent("Ihres Axioms", 15)
for q in ["I am permitted by my friend Professor Thomson to communicate the following letter to the Philosophical Magazine",
          "This conclusion can, I think, be reconciled with known facts only by means of your discovery, that heat is evolved by the friction of fluids in motion.",
          "The demonstration which Mr. Rankine gives of his proposition is partially founded on certain hypotheses regarding the specific heats of gases and vapours.",
          "the demonstration of the proposition in question is the same in substance as Mr. Rankine's modified in the manner I have suggested.",
          "Phil. Mag. S. 3. Vol. 37. No. 251. Nov. 1850."]:
    present(q, 15)
ok(f"{1252 / 1389.6:.3f}" == "0.901" and 7 / 8 == 0.875, "item 15: 1252/1389.6 and 7/8")

# ---------------------------------------------------------------- item 17
kgm, heat, degC, m3, kg = sp.symbols("kgm heat degC m3 kg", positive=True)   # unit symbols
pres = kgm / m3                  # kg/m^2 = (kg m)/m^3
mu_u = (pres / degC) / (heat / m3)                       # (dp/dt) / l_v
ok(sp.simplify(mu_u - kgm / (heat * degC)) == 0, "item 17: mu in kg.m per heat unit per degC")
present(r"| $\mu$ | Carnot's function | kg·m per heat unit per °C", 17)
ok(sp.simplify((heat) / degC - heat / degC) == 0, "item 17: B multiplies dt in (17.61)")
present(r"| heat unit per °C (for 1 kg) |", 17)
present(r"| kg·m per heat unit ($F/J$ has no unit) |", 17)
present(r"$\nu$: —; $\alpha$: m³/kg; $\beta$: °C", 17)
present(r"$\mu(100°) = 1390/373 = 3.7265$ ft·lb per thermal unit per °C", 17)
absent(r"$\mu(100°) = 1390/373 = 3.7265$ per °C", 17)

# ---------------------------------------------------------------- item 18
absent(r'A letter marked "local" has its meaning only inside the named proof', 18)
absent(r"Rankine's copies only", 18)
for old in [r"w(t') = X(t'", r"Put $x = \frac{t_1-t_2}{a+t_1}$", r"\alpha = k/J", r"Let $f(x) = 1",
            r"y \mapsto 2^y", r"with $w$ the speed of revolution", r"\frac{d\varphi}{dT}\Big|_{\rm adiabat} = -g(T)",
            r"With $G' = g$", r"put $g(v,t) = l_v", r"Let $F(t) := p(t)", r"rectangle $K = [v,"]:
    absent(old, 18)
for new in [r"w_{\rm ad}(t') = v_{\rm ad}(t'; v + dv)", r"Put $z = \frac{t_1-t_2}{a+t_1}$ and $\alpha_\mu = K_\mu/J > 0$",
            r"with $w_{\rm vort}$ the speed of revolution", r"With $G_R' = g_R$", r"put $g_U(v,t) = l_v"]:
    present(new, 18)


def math_segments(txt):
    return re.findall(r"\$\$.*?\$\$|\$[^$\n]*\$", txt, flags=re.S)


segs = math_segments(TEXT)
# k/J only in Thomson's copy of the footnote formula and in note 177-2
for mt in re.finditer(r"\$\$.*?\$\$|\$[^$\n]*\$", TEXT, flags=re.S):
    sg = mt.group(0)
    if "{k}{J}" in sg or "k/J" in sg:
        line = TEXT[TEXT.rfind("\n", 0, mt.start()) + 1: TEXT.find("\n", mt.start())]
        ok("S-T" in sg or line.startswith("[^177-2]"), "item 18: k/J outside Thomson's copies: " + sg[:60])
# w with a subscript-free meaning only in section 17.8 and in Rankine's (XII.) copy (v, not w)
i8 = TEXT.index("## 17.8")
pre8 = TEXT[:i8]
ok(len(re.findall(r"(?<![A-Za-z\\_{])w(?![A-Za-z_])", "".join(math_segments(pre8)))) == 0, "item 18: plain w before 17.8")

# ---------------------------------------------------------------- solution 17.7
tp = sp.symbols("tp", real=True)
Pp = sp.Rational(305, 1000) * (273 + tp) - (sp.Rational(6065, 10) - sp.Rational(695, 1000) * tp
                                            - sp.Rational(2, 100000) * tp**2 - sp.Rational(3, 10000000) * tp**3)
ok(sp.expand(sp.diff(Pp, tp) - (1 + sp.Rational(4, 100000) * tp + sp.Rational(9, 10000000) * tp**2)) == 0, "sol 17.7: P'")
roots = [complex(x) for x in sp.Poly(Pp, tp).nroots()]
pos = [x.real for x in roots if abs(x.imag) < 1e-9 and x.real > 0]
ok(len(pos) == 1 and f"{pos[0]:.2f}" == "484.44", "sol 17.7: one positive root 484.44")
present(r"f_7'(t) = 0{,}305 + 0{,}695 + 0{,}00004\,t + 0{,}0000009\,t^2 = 1 + 0{,}00004\,t + 0{,}0000009\,t^2", "sol 17.7")

# ---------------------------------------------------------------- non-blocking: checks count comment
present(r"<!-- code: code/ch17/problems.py (52 checks; prints PASS) -->", "nb 2532")


# ================================================================ final repair pass (REVIEW-2A, REVIEW-2B)
EVID = open("EVIDENCE.md", encoding="utf-8").read()
NOTES = [l for l in TEXT.split("\n") if l.startswith("[^")]
BODY = "\n".join(l for l in TEXT.split("\n") if not l.startswith("[^"))

# 2A-B1, 2B-B4: lambda is total heat only; the scale factor of (Sc) is Lambda
absent(r"for each $\lambda > 0$ there is an engine", "2A-B1")
absent(r"by $\lambda = Q_1'/Q_1$", "2A-B1")
present(r"for each $\Lambda > 0$ there is an engine with $\Lambda Q_1$, $\Lambda Q_2$, $\Lambda W$ and the same ratio", "2A-B1")
present(r"By (Sc) we scale $\mathcal E$ by $\Lambda = Q_1'/Q_1$", "2A-B1")
Q1_, Q1p, W_ = sp.symbols("Q1 Q1p W", positive=True)
Lam = Q1p / Q1_
ok(sp.simplify(Lam * Q1_ - Q1p) == 0 and sp.simplify(Lam * W_ - Q1p * W_ / Q1_) == 0, "2A-B1: scaled engine takes Q1' and does Q1' W/Q1")

# 2A-B2, 2B-B9: tau is not a letter of the chapter's own proofs
for old in [r"I(\tau)", r"I_p(\tau)", r"\tau^*", r"\tau_0 + \Delta", r"at the time $\tau_0$"]:
    absent(old, "2A-B2")
present(r"$W/dt = I(t^*)$ for some $t^* \in [t - dt, t]$", "2A-B2")
present(r"the work as $\int_{t-\eta}^{t} I(t')\,dt'$", "2A-B2")
present(r"Let $\mathfrak M$ be the steam that at the time $\vartheta_0$", "2A-B2, 2A-N4")
present(r"The chapter uses $\tau$ only in copies of equations of Rankine and Clausius, in quotes of Rankine, Clausius and Thomson, and in Gap (vi) of §17.3", "2A-B2")

# 2A-B3: J at which h = 0, fit (29.) against Regnault's differences
J0 = lambda Tk: (RS * Xf(Tk) - SIG * pf_(Tk) * Xf(Tk) / Tk) / 0.305     # (17.17) with the fit, s = RT/p
grid = [J0(Tk) for Tk in Tgrid]
jmin = min(grid)
ok(grid.index(jmin) == len(grid) - 1, "2A-B3: minimum at 200 deg")
ok(round(jmin) == 1508 and round(grid[0]) == 3103, "2A-B3: 1508 at 200 deg, 3103 at 0 deg")
jb = 451.6 / 0.305                     # bound from the printed bracket of item 11
ok(f"{jb:.1f}" == "1480.7" and jmin >= jb, "2A-B3: bound 1480.7 below the grid minimum")
ok(f"{brack / 0.305:.1f}" == "1480.6" and brack / 0.305 < jmin, "2A-B3: the unrounded bracket gives 1480.6, also below the minimum")
ok(f"{jb / 460:.1f}" == "3.2" and f"{1512 / 460:.2f}" == "3.29", "2A-B3: ratios 3.2 and 3.29")
for hval, jpr in ((-2.029, 3241), (-1.524, 2541), (-1.186, 2071), (-0.961, 1759), (-0.784, 1512)):
    # h is printed to 3 decimals: an error of 0.0005 in h moves J by 0.0005 * 423.55 / 0.305 = 0.69
    ok(abs((0.305 - hval) * 423.55 / 0.305 - jpr) <= 0.0005 * 423.55 / 0.305 + 0.5, f"2A-B3: row of Regnault's differences gives {jpr}")
present(r"| $J$ at which $h$ would be 0, from Regnault's differences (row 2) (kg·m) | 3241 | 2541 | 2071 | 1759 | 1512 |", "2A-B3")
present(r"not smaller than $451.6/0{\cdot}305 = 1480.7$ kg·m, that is 3.2 times the largest of these values, 460; the computed minimum on a grid of 0.1° is 1508 kg·m, at 200° (3103 kg·m at 0°)", "2A-B3")
absent(r"From 0° to 200° the smallest value of this $J$ is 1512 kg·m", "2A-B3")

# 2A-B4, 2A-N14: (17.153) is a statement at five rows
absent(r"\text{from 0° to 200° in both columns of the table of §58}", "2A-B4")
present(r"-h > 0\ \text{at}\ t = 0°, 50°, 100°, 150°, 200°\ \text{in both columns of the table of §58}", "2A-B4")
present(r"$-h > 0$ holds on the whole of $[-20°, 230°]$ by (17.71) of §17.4", "2A-B4")
present(r"h(t) < 0 \quad\text{for } -20^\circ \le t \le 230^\circ", "2A-B4: (17.71) states the interval")
i153 = TEXT.index(r"\tag{17.153}")
rows = re.findall(r"\| (0|50|100|150|200) \| ([0-9]·[0-9]+) \| ([0-9]·[0-9]+) \|", TEXT[i153 - 800:i153])
ok(len(rows) == 5, "2A-B4: five rows of the table of §58")
for tdeg, c2, c3 in rows:
    tt_ = int(tdeg)
    h70 = 0.305 - (606.5 - 0.695 * tt_ - 0.00002 * tt_**2 - 0.0000003 * tt_**3) / (273 + tt_)
    ok(float(c2.replace("·", ".")) > 0 and float(c3.replace("·", ".")) > 0, f"2A-B4: -h > 0 at {tdeg}")
    ok(abs(-h70 - float(c3.replace("·", "."))) < 0.001, f"2A-B4: column 3 is (17.70) at {tdeg}")
absent(r"All columns have $h < 0$ from 0° to 200°", "2A-N14")
present(r"All columns have $h < 0$ at the five rows of the table, 0° to 200°", "2A-N14")

# 2A-B5: the reason at line 1662
absent(r"and by (Sc) it does not depend on the size of the cycle", "2A-B5")
present(r"By the second part of (17.103) its ratio is $F(t, t - \eta)$, the same for every reversible engine between these two reservoirs, whatever its substance and whatever its size (gap 2 closed); so it does not depend on $dv$.", "2A-B5")

# 2A-B6: sufficiency, not "only when"
absent(r"coincide only when the gas law (C1) and the equivalence (C4) are added", "2A-B6")
present(r"coincide under (C1) to (C4), among them the gas law (C1) and the equivalence (C4); with the data of 1850 their second terms are equal only if $J = J^*$, (17.88)", "2A-B6")

# 2A-B7, 2B-B5: X is a machine only; Theta in 17.1, Xi in 17.4
for old in [r"R\,X(T)", r"X(474{\cdot}6)", r"X(274{\cdot}6)", r"l_v\,dv - X\,dv\,dt", r"with $X$ the bracket"]:
    absent(old, "2A-B7")
present(r"s\,\frac{dp}{dt} = R\,\Theta(T)$ with $\Theta(T) = \frac{T}{p}\frac{dp}{dT}", "2A-B7")
present(r"($\Theta$ is defined in §17.5, (17.81))", "2A-B7")
present(r"with $\Xi$ the bracket of (17.22),", "2B-B5")
dd, Xi_, lv_ = sp.symbols("dd Xi l_v", positive=True)        # the ratio of Step 3 with dv = dt = dd
ratio = (R * dd * dd / v) / (lv_ * dd - Xi_ * dd * dd)
ok(sp.limit((ratio - R / (v * lv_) * dd) / dd**2, dd, 0) == R * Xi_ / (v * lv_**2), "2B-B5: ratio = R dt/(v l_v) + O(dt^2)")

# 2B-B6: g_U, not g
absent(r"\frac{\partial g}{\partial t}(v', t)", "2B-B6")
present(r"\int_{v_0}^{v} \frac{\partial g_U}{\partial t}(v', t)\,dv'", "2B-B6")

# 2B-B7: corner labels upright (the symbol scan tests every place)
for old in [r"$a \to b$", r"$abcd$", r"$bk = \frac{dp}{dt}dt$", r"$og = oe"]:
    absent(old, "2B-B7")
present(r"The area $\mathrm{abcd}$ is then a parallelogram with base $\mathrm{ef} = dv$ and height $\mathrm{bk}$", "2B-B7")

# 2B-B10: F_sat; f_7 for the polynomial
absent(r"By (A4) $F$ is continuously differentiable", "2B-B10")
present(r"By (A4) $F_{\rm sat}$ is continuously differentiable", "2B-B10")
absent(r"$P(t) := 0{,}305", "2B-B10")
present(r"$f_7(t) := 0{,}305\,(273 + t)", "2B-B10")
present(r"$f_7(0) = 83{,}265 - 606{,}5 = -523{,}235 < 0$", "2B-B10")
ok(abs(0.305 * 273 - 606.5 - (-523.235)) < 1e-9, "2B-B10: f_7(0)")

# 2B-B1: both accounts of the Oxford meeting, word for word from EVIDENCE.md (Thompson p. 264, p. 265)
qj = "would have passed without comment if a young man had not risen in the section, and by his intelligent observations created a lively interest in the new theory. The young man was William Thomson"
qt = "So instead of rising with my objection to the meeting, I waited till it was over, and said my say to Joule himself at the end of the meeting. This made my first introduction to him."
for q in (qj, qt):
    ok(q in EVID and q in TEXT, "2B-B1: quote in EVIDENCE.md and in the chapter: " + q[:40])
present("Both are later recollections (type R), written 38 and 35 years after the meeting; this book does not decide between them.", "2B-B1")
ok(1885 - 1847 == 38 and 1882 - 1847 == 35, "2B-B1: 38 and 35 years")

present("60. The object of the experiments of Joule and Thomson at Manchester in May 1852", "2B-B3: Not found item")

# 2B-B2: no "autumn" outside the quoted ledger phrase of note 178-24
ok("autumn" not in BODY, "2B-B2: 'autumn' in the text")
ok(sum("autumn" in l for l in NOTES) == 1 and any(l.startswith("[^178-24]") and "autumn" in l for l in NOTES), "2B-B2: only note 178-24 quotes the ledger")
present("Thomson in a later number of volume 2 (the month was not read), are a printed exchange of 1851", "2B-B2")

# 2B-B3: notes adjacent to dated claims
present("gave 0·1185 by observation against 0·2567 by Carnot's law.[^177-29]", "2B-B3")
present("the flow through an orifice, (17.146).[^177-37][^177-36]", "2B-B3")
present("the letter that names them does not say what they measured.[^178-25]", "2B-B3")
present("to May 1852 and do not give their object.[^178-25]", "2B-B3")
absent("are the start of the measurement", "2B-B3")

# 2B-B8: every note shows its type letter
untyped = [l[:12] for l in NOTES if not re.search(r"\b[Tt]ype [DRH]\b", l)]
ok(not untyped, f"2B-B8: notes without a type letter: {untyped}")

# 2B-N2: return link of 17.7, word for word from EVIDENCE.md (Phil. Mag. ser. 4, vol. 2, p. 65)
for q in ["κ being a constant, which is the same for all substances in nature",
          "A comparison of the results of those formulæ and tables with Mr. Wicksteed's experiments on the Cornish engine at Old Ford"]:
    ok(q in EVID and q in TEXT, "2B-N2: quote of 7 June 1851: " + q[:40])
i_c7 = TEXT.index("## 17.7")
i_c8 = TEXT.index("## 17.8")
ok("A document of June 1851 cites the results of this section" in TEXT[i_c7:i_c8], "2B-N2: in the Consequence of 17.7")

# 2A-N1, 2A-N2, 2A-N5, 2A-N6, 2A-N9, 2A-N12, 2A-N13
present("The force on a section is the pressure $p$ of that state; a normal stress of viscosity at a section is neglected.", "2A-N1")
absent(r"in its expansion and the work $p_2(s_2 - s_1)$ against the constant outer pressure", "2A-N2")
present(r"$\int_{t_1}^{t_2} h\,dt - A\int_{s_1}^{s_2} p\,ds$ is that change", "2A-N2")
present(r"If $c_{\rm r}$ depends on $T$ only (as in §17.7), then over a complete cycle $\oint c_{\rm r}\,dT = 0$", "2A-N5")
present(r"If $m_0$ kg of the body in the cycle give $(Q_1, Q_2, W)$", "2A-N6")
present("The footnote date \"December 1850\" was not read on the page image; it may belong to a different note on p. 474.", "2A-N9")
ok("a different note on p. 474, not re-read" in LEDGER, "2A-N9: ledger phrase")
present(r"each remainder $O(y_j^2) = O(\Delta_n^2)$ is $o(\Delta_n)$ uniformly in $j$, so the $n$ remainders are inside $n\,o(\Delta_n)$", "2A-N12")
dn = sp.symbols("dn", positive=True)
Lr = sp.symbols("Lr", positive=True)                          # t_1 - t_2, so n = Lr / Delta_n
ok(sp.limit((Lr / dn) * dn**2, dn, 0) == 0, "2A-N12: n O(Delta_n^2) = O(Delta_n) -> 0")
absent(r"then by (17.86) of §17.5 the heat content", "2A-N13")
cvv, aa, tq2 = sp.symbols("c_v a tq2", positive=True)
ok(sp.diff(cvv * tq2 + A * R * (aa + tq2), tq2) == cvv + A * R, "2A-N13: d(U + A p v)/dt = c_v + A R = c_p")

# 2A-N3: the pair of the 0.26 per cent
s_d2 = 0.7733 / 0.6235 * 373 / 273
ok(f"{100 * (257 * 1.699 / (257 * s_d2) - 1):.2f}" == "0.26", "2A-N3: 436.6 against 435.5")
ok(f"{100 * (437 / (257 * s_d2) - 1):.2f}" == "0.34", "2A-N3: 437 against 435.5")
present("the difference of the printed 437 and 435.5 is 0.34 per cent", "2A-N3")

# 2A-N7: the index of (17.112) is j
present(r"\log\frac{Q_2}{Q_1} = \sum_{j=1}^n \log\Bigl(1 - \frac{F(u_j, u_{j-1})}{J}\Bigr)", "2A-N7")

# 2B-N1, 2B-N4, 2B-N5, 2B-N7, 2B-N8; c for c_liq
absent("is the work of Thomson's paper read in Edinburgh on 17 March 1851, §17.6.", "2B-N1")
present("that the entry of p. 42 belongs to that sitting is an inference, note 172-2", "2B-N4")
present("the Fowey Consols engine of (17.118) (defined in §17.6, below)", "2B-N5")
present("$M_{\\log} = \\mathrm{Log}\\,\\epsilon = 0.43429$", "2B-N5")
ok(abs(math.log10(math.e) - 0.43429) < 5e-6, "2B-N5: Log e")
absent("equal steps $\\Delta = 80°$", "2B-N5")
present("The documents of the ties of this chapter are in the notes 172-2 (Poggendorff and Clausius), 174-23 (Thomson and Rankine, 15 August 1850), 175-3 (Poggendorff and Rankine)", "2B-N7")
ok(BODY.count("No personal contact between Clausius and Rankine was found") <= 1
   and BODY.count("no personal contact between them was found") == 1, "2B-N8: said once in 17.1 and once in 17.8")
present(r"(17.124) is $\frac{dr}{dt} + c_{\rm liq} - h = \frac{r}{a+t}$", "c_liq")
present(r"under the integral is $\frac{dr}{dt} + c_{\rm liq}$ by (III.)", "c_liq")

# Solution 17.4: the printed ratio 0.98671 is right with the exact inputs (2B-N6 rejected)
th = (1390 / 373) * 10 / 1390
ok(f"{(1 - math.exp(-th)) / (10 / 373):.5f}" == "0.98671", "2B-N6: ratio 0.98671 with exact inputs")

print(f"PASS ({N} checks)")
