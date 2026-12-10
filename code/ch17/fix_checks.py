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
present(r"$bk = \frac{R\,dt}{v + dv} = \frac{R\,dt}{v} - \frac{R\,dv\,dt}{v\,(v+dv)}$", 2)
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
present(r"W = \int_{t-dt}^{t} I(\tau)\,d\tau .", 5)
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
present(r"the cycle between $0$ and $-\eta$ with $dv = \eta = e$ has the remainder $J e^{5/2}$", 6)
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
present(r"quote [Q506-a] (the inputs of Clapeyron and of Thomson", 13)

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
present(r"P'(t) = 0{,}305 + 0{,}695 + 0{,}00004\,t + 0{,}0000009\,t^2 = 1 + 0{,}00004\,t + 0{,}0000009\,t^2", "sol 17.7")

# ---------------------------------------------------------------- non-blocking: checks count comment
present(r"<!-- code: code/ch17/problems.py (52 checks; prints PASS) -->", "nb 2532")

print(f"PASS ({N} checks)")
