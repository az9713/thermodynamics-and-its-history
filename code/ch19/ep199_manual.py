"""Episode 19.9: Rankine's Manual (preface of 22 September 1859).

Every number printed in the Manual that the episode quotes is asserted here
against its own arithmetic. The three proofs of the episode are checked
numerically or symbolically. Numbers called printed were read on the page
image; where the print and the arithmetic differ, both are shown and the
difference is asserted, not hidden. Section numbers match ch19/ep199.md.
"""
import math
import random
from datetime import date

import sympy as sp

N = 0


def chk(name, cond):
    global N
    N += 1
    assert cond, "FAIL: " + name
    print("ok  ", name)


def close(x, y, tol):
    return abs(x - y) <= tol


WED, THU, MON = 2, 3, 0

# ---- §1 days (19.481) ---------------------------------------------------
seventh = date(1858, 3, 31)       # Seventh Meeting (19.8)
preface = date(1859, 9, 22)       # "GLASGOW, 22d September, 1859." p. vi
zurich = date(1865, 4, 24)        # reading of Clausius's paper (chapter 18)
glasgow53 = date(1853, 1, 5)      # "5th of January, 1853", p. 309
chk("31 Mar 1858 is a Wednesday", seventh.weekday() == WED)
chk("22 Sep 1859 is a Thursday", preface.weekday() == THU)
chk("540 days from 31 Mar 1858 to 22 Sep 1859", (preface - seventh).days == 540)
chk("24 Apr 1865 is a Monday", zurich.weekday() == MON)
chk("5 Jan 1853 is a Wednesday", glasgow53.weekday() == WED)

# ---- §2 scales and the zero (19.484, 19.487; pp. 227, 228) -----------------
K = 0.365          # printed p. 227: (p1 v1 - p0 v0)/(p0 v0) = 0.365 for 0 to 100 C
t0_C = 100 / K     # tau_0 on the Centigrade scale, p. 228 (1.)
t0_R = 80 / K
t0_F = 180 / K
chk("100/0.365 = 273.97 (printed 274)", close(t0_C, 273.97, 0.01) and round(t0_C) == 274)
chk("80/0.365 = 219.18 (printed 219.2)", close(t0_R, 219.18, 0.01) and round(t0_R, 1) == 219.2)
chk("180/0.365 = 493.15 (printed 493.2)", close(t0_F, 493.15, 0.01) and round(t0_F, 1) == 493.2)
chk("274 x 9/5 = 493.2", close(274 * 9 / 5, 493.2, 1e-9))
chk("493.2 - 32 = 461.2", close(493.2 - 32, 461.2, 1e-9))
chk("tau_1 = 1.365 tau_0: 1.365 x 274 = 374 (printed 374)", close(1.365 * 274, 374, 0.02))
chk("tau_1 on Fahrenheit = 493.2 + 180 = 673.2 (printed 673.2)", close(493.2 + 180, 673.2, 1e-9))
chk("tau_1 on Reaumur = 219.2 + 80 = 299.2 (printed 299.2)", close(219.2 + 80, 299.2, 1e-9))
# the three zeros of the series: Rankine 1853 (-272.5), Clausius 1854 ('nahe 273'), Thomson 273.7
chk("-274 against 273.7 differ by 0.3 and against 272.5 by 1.5",
    close(274 - 273.7, 0.3, 1e-9) and close(274 - 272.5, 1.5, 1e-9))

# ---- §3 J and its three forms (19.487; pp. xxxi, 300) ----------------------
J = 772                            # foot-pounds per pound per degree F
chk("772 x 9/5 = 1389.6 (printed on p. 300 and p. xxxi)", close(J * 9 / 5, 1389.6, 1e-9))
FOOT = 0.3048                      # metres per foot (the book's input)
chk("772 ft lb per lb per F = 423.55 kgm per kg per C (printed p. 300: 423.55)",
    close(J * FOOT * 9 / 5, 423.55, 0.005))
chk("1389.6 vs 'very nearly 1390' (p. 300)", round(1389.6, -1) == 1390)

# ---- §4 art. 244 theorem and the aliquot-part argument (19.486, 19.496) ---
# Layer 2 of the quadrilateral, tested on a fluid whose pressure is NOT linear in tau:
#   p = R tau/v + c tau^2/v^2 ;  dp/dtau = R/v + 2 c tau/v^2 ;  k(v, tau) = k0 - 2 c tau/v
#   dH = k dtau + tau (dp/dtau) dv ; dH/tau is exact (checked below), so the fluid obeys the second law.
R_, k0_, c_ = 1.0, 2.5, 0.1


def p_(v, t):
    return R_ * t / v + c_ * t * t / (v * v)


def dpdt_(v, t):
    return R_ / v + 2 * c_ * t / (v * v)


def kk_(v, t):
    return k0_ - 2 * c_ * t / v


vs, ts = sp.symbols("v t", positive=True)
chk("dH/tau is an exact differential for this fluid: d(k/tau)/dv = d(dp/dtau)/dtau",
    sp.simplify(sp.diff((k0_ - 2 * c_ * ts / vs) / ts, vs) - sp.diff(R_ / vs + 2 * c_ * ts / vs ** 2, ts)) == 0)


def simpson(f, lo, hi, n=2000):
    h = (hi - lo) / n
    s = f(lo) + f(hi)
    for i in range(1, n):
        s += f(lo + i * h) * (4 if i % 2 else 2)
    return s * h / 3


def adiabat_work(v0, t_from, t_to, n=400):
    """Integrate dv/dtau = -k/(tau dp/dtau) from t_from to t_to; return (v end, integral of p dv)."""
    h = (t_to - t_from) / n
    v, W, t = v0, 0.0, t_from

    def f(vv, tt):
        d = -kk_(vv, tt) / (tt * dpdt_(vv, tt))
        return d, p_(vv, tt) * d

    for _ in range(n):
        a1, w1 = f(v, t)
        a2, w2 = f(v + h * a1 / 2, t + h / 2)
        a3, w3 = f(v + h * a2 / 2, t + h / 2)
        a4, w4 = f(v + h * a3, t + h)
        v += h * (a1 + 2 * a2 + 2 * a3 + a4) / 6
        W += h * (w1 + 2 * w2 + 2 * w3 + w4) / 6
        t += h
    return v, W


def quad_areas(dtau, t1=3.0, vA=1.0, vB=2.5):
    """area A1B1B2A2; the strip between the two isotherms over [vA1, vB1]; dtau * integral dp/dtau dv."""
    t2 = t1 - dtau
    vA2, WA = adiabat_work(vA, t1, t2)
    vB2, WB = adiabat_work(vB, t1, t2)
    # closed path A1 -> B1 (isotherm t1) -> B2 (adiabat B) -> A2 (isotherm t2) -> A1 (adiabat A, backwards)
    w = simpson(lambda v: p_(v, t1), vA, vB) + WB + simpson(lambda v: p_(v, t2), vB2, vA2) - WA
    strip = simpson(lambda v: p_(v, t1) - p_(v, t2), vA, vB)
    integral = simpson(lambda v: dpdt_(v, t1), vA, vB)
    return w, strip, dtau * integral


res = {d: quad_areas(d) for d in (0.3, 0.03, 0.003)}
chk("quadrilateral area / (dtau * integral dp/dtau dv at tau1) = 1 for every dtau (theorem (1) with H1 = tau1 x integral)",
    all(abs(w / ref - 1) < 1e-6 for w, s_, ref in res.values()))
q1, q2, q3 = [abs(w / s_ - 1) for w, s_, ref in res.values()]
chk("quadrilateral / strip between the isotherms tends to 1; departures %.2e %.2e %.2e" % (q1, q2, q3),
    q1 > q2 > q3 and q3 < 1e-3)
chk("the departure is of first order in dtau (successive ratios about 10)",
    7 < q1 / q2 < 13 and 7 < q2 / q3 < 13)

# ---- §5 existence of phi from the theorem (19.498): symbolic check -------
tau1, tau2, phiA, phiB = sp.symbols("tau1 tau2 phiA phiB", positive=True)
H1 = tau1 * (phiB - phiA)
H2 = tau2 * (phiB - phiA)
chk("work = H1 - H2 = (tau1-tau2)(phiB-phiA)", sp.simplify((H1 - H2) - (tau1 - tau2) * (phiB - phiA)) == 0)
chk("work/H1 = (tau1-tau2)/tau1", sp.simplify((H1 - H2) / H1 - (tau1 - tau2) / tau1) == 0)

# ---- §6 a perfect gas (19.485; art. 251, pp. 319, 320) ---------------------
t, v, Rg, kg = sp.symbols("tau v R k", positive=True)
dHdt, dHdv = kg, Rg * t / v                # dH = k dtau + p dv, p = R tau / v
chk("dH/tau is exact: d(k/tau)/dv = d(R/v)/dtau",
    sp.diff(dHdt / t, v) == sp.diff(dHdv / t, t))
phi = kg * sp.log(t) + Rg * sp.log(v)
chk("phi = k ln tau + R ln v gives dphi = dH/tau",
    sp.simplify(sp.diff(phi, t) - dHdt / t) == 0 and sp.simplify(sp.diff(phi, v) - dHdv / t) == 0)
chk("phi constant: tau v^(R/k) constant (exponent R/k = gamma - 1)",
    sp.simplify(sp.exp(phi / kg) - t * v ** (Rg / kg)) == 0)
# print values, air (p. 320)
g = 1.408
chk("air: 1/(g-1) = 2.451, g/(g-1) = 3.451, 1/g = 0.71, (g-1)/g = 0.29",
    round(1 / (g - 1), 3) == 2.451 and round(g / (g - 1), 3) == 3.451
    and round(1 / g, 2) == 0.71 and round((g - 1) / g, 2) == 0.29)
# steam as gas
Kp = 772 * 0.475
p0v0, tau0 = 42141, 493.2
Rst = p0v0 / tau0
Kv = Kp - Rst
gam = Kp / Kv
chk("K_p of steam = 772 x 0.475 = 366.7 (printed 366.7)", round(Kp, 1) == 366.7)
chk("p0 v0/tau0 = 85.44; K_v = 281.26; gamma = 1.304 (printed 1.304)",
    close(Rst, 85.44, 0.005) and close(Kv, 281.26, 0.005) and round(gam, 3) == 1.304)
chk("steam: 1/(g-1) = 3.29, g/(g-1) = 4.29, 1/g = 0.767, (g-1)/g = 0.233",
    round(1 / (gam - 1), 2) == 3.29 and round(gam / (gam - 1), 2) == 4.29
    and round(1 / gam, 3) == 0.767 and round((gam - 1) / gam, 3) == 0.233)
chk("the print's (g-1) in art. 251 (4.) agrees with R/k", close(Rst / (Kv), gam - 1, 1e-9))

# ---- §7 efficiency of an elementary engine and the bound (19.484, 19.499) --
chk("Fahrenheit form: (T1-T2)/(T1+461.2) equals (tau1-tau2)/tau1",
    close((212 - 104) / (212 + 461.2), (673.2 - 565.2) / 673.2, 1e-12))
chk("computed illustration: T1 = 212, T2 = 100 gives 112/673.2 = 0.1664 (not printed)",
    round(112 / 673.2, 4) == 0.1664)
chk("same two temperatures, 1854 zero 272.5: 100/412.5 = 0.2424 ; art. 201 zero 274: 100/414 = 0.2415 (computed)",
    round(100 / 412.5, 4) == 0.2424 and round(100 / 414, 4) == 0.2415)
# the bound for a general closed cycle: random closed curves in the (phi, tau) plane
random.seed(19)


def cycle_efficiency(coef, n=4000):
    """phi = cos(s) + c1 cos(2s), tau = T0 + A sin(s) + c2 sin(2 s + c3), s over one turn."""
    A1, A2, c1, c2, c3 = coef
    pts = []
    for i in range(n + 1):
        s = 2 * math.pi * i / n
        pts.append((math.cos(s) + c1 * math.cos(2 * s), 5.0 + A1 * math.sin(s) + A2 * math.sin(2 * s + c3)))
    Hin = Hout = 0.0
    tmin = min(p[1] for p in pts)
    tmax = max(p[1] for p in pts)
    for i in range(n):
        dphi = pts[i + 1][0] - pts[i][0]
        tm = (pts[i + 1][1] + pts[i][1]) / 2
        if dphi > 0:
            Hin += tm * dphi
        else:
            Hout += tm * (-dphi)
    return (Hin - Hout) / Hin, 1 - tmin / tmax


ok_all = True
for _ in range(300):
    coef = (random.uniform(0.2, 2.0), random.uniform(0, 1.0), random.uniform(-0.4, 0.4),
            random.uniform(-0.4, 0.4), random.uniform(0, 6))
    eff, bound = cycle_efficiency(coef)
    if eff > bound + 1e-9:
        ok_all = False
chk("300 random closed cycles: efficiency never exceeds 1 - tau_min/tau_max", ok_all)
# equality for the elementary engine
t1_, t2_, d = 673.2, 565.2, 1.7
chk("the elementary engine reaches the bound exactly",
    close((t1_ * d - t2_ * d) / (t1_ * d), 1 - t2_ / t1_, 1e-12))

# ---- §8 Table IV spot checks (19.488; p. 560) ------------------------------
A_, B_, C_ = 8.2591, 10 ** 3.43642, 10 ** 5.59873       # art. 206, p. 237
a_s, b_s = 1109550, 540.4


def Pv(tt):
    return 10 ** (A_ - B_ / tt - C_ / tt ** 2)


def dPv(tt, h=1e-3):
    return (Pv(tt + h) - Pv(tt - h)) / (2 * h)


for T, P_print, L_print, D_print in [(140, 414.3, 6430, 0.008194), (176, 987.6, 14200, 0.01855),
                                      (212, 2116.4, 28310, 0.03797), (248, 4152, 51920, 0.07153)]:
    tt = T + 461.2
    Lc = tt * dPv(tt)
    Dc = Lc / (a_s - b_s * tt)
    chk("Table IV T=%d: P %.1f/%.1f, L %.0f/%.0f, D %.5f/%.5f within 0.1 per cent"
        % (T, Pv(tt), P_print, Lc, L_print, Dc, D_print),
        close(Pv(tt), P_print, 0.001 * P_print) and close(Lc, L_print, 0.001 * L_print)
        and close(Dc, D_print, 0.001 * D_print))
chk("log P at 212 F = 3.3256 (printed) ; 10^3.3256 = 2116.4",
    close(math.log10(Pv(212 + 461.2)), 3.3256, 1e-4) and close(10 ** 3.3256, 2116.4, 0.2))

# ---- §9 words and counts that the episode states ---------------------------
chk("half a pound per square inch = 72 pounds per square foot (p. 404)", 0.5 * 144 == 72)
chk("art. 206 (p. 237): to change pounds per square foot to pounds per square inch subtract log 144 = 2.1584 from A",
    close(math.log10(144), 2.1584, 1e-4))

# ---- §10 art. 283 (p. 386): liquefied fraction on expansion (19.489, 19.511) -
# Layer 2: wet steam, dry fraction x, expands with no heat taken in: integral dH/tau = 0 (phi constant).
# dH = d(x H')/... : on the saturation line the heat of the mixture is  x H'/tau  + J ln(tau) (water, c = 1)
tau_, tau1_, Jsym, ap, bp, xs = sp.symbols("tau tau1 J a b x", positive=True)
Hp = ap - bp * tau_
x_expr = (tau_ / Hp) * (Jsym * sp.log(tau1_ / tau_) + (ap - bp * tau1_) / tau1_)
phi_mix = xs * Hp / tau_ + Jsym * sp.log(tau_)          # phi of x lb of vapour with the rest water
chk("(2.) of p. 386 follows from phi constant: phi(x_expr, tau) = phi(1, tau1)",
    sp.simplify(phi_mix.subs(xs, x_expr) - (Hp.subs(tau_, tau1_) / tau1_ + Jsym * sp.log(tau1_))) == 0)
slope = sp.simplify(sp.diff(x_expr, tau_).subs(tau_, tau1_))
chk("dx/dtau at tau1 = (a - J tau1)/(tau1 H'1): positive (liquefaction on expansion) iff tau1 < a/J",
    sp.simplify(slope - (ap - Jsym * tau1_) / (tau1_ * (ap - bp * tau1_))) == 0)
chk("a/J = 1437.2 = 461.2 + 976 (printed on p. 386)", close(a_s / 772, 1437.24, 0.005) and 461.2 + 976 == 1437.2)
okk = True
for t1v in (600.0, 673.2, 800.0, 1000.0, 1300.0):
    for k in range(1, 100):
        tv = t1v * (1 - 0.005 * k)
        xv = (tv / (a_s - b_s * tv)) * (772 * math.log(t1v / tv) + (a_s - b_s * t1v) / t1v)
        if not (0 < xv < 1):
            okk = False
chk("sample: for tau1 = 600 to 1300 and tau down to 0.5 tau1, the liquefied fraction 1 - x lies between 0 and 1", okk)
x_ex = (600 / (a_s - b_s * 600)) * (772 * math.log(673.2 / 600) + (a_s - b_s * 673.2) / 673.2)
print("liquefied fraction from tau1 = 673.2 to tau = 600: %.4f" % (1 - x_ex))
chk("liquefied fraction from 673.2 to 600 is 0.0857 (computed from (2.) with the print's a, b, J = 772)",
    round(1 - x_ex, 4) == 0.0857)

print("PASS", N)
