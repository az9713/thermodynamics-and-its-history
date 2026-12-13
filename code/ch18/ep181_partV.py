"""ep181_partV.py: checks of episode 18.1 (Thomson, Part V (vol. 20), read Monday 15 December 1851).
Run: python -X utf8 code/ch18/ep181_partV.py   (from the book root).  The last line is PASS.
Sections: A dates; B the chain (3) to (9), (11), (13), (14) and the cross-derivative identity (7);
C equation (10) with and without the factor 1/J, and (12); D (17) to (19) and the link with Part I (p. 357, 358);
E the sign of t' - t and the footnote of p. 482 (TEST: inputs that the print does not give are marked)."""
import math
from datetime import date

import sympy as sp

N = 0
FLAGS = []


def chk(label, cond):
    global N
    N += 1
    assert cond, "FAIL: " + label


def near(label, a, b, tol):
    chk("%s: %r vs %r (tol %r)" % (label, a, b, tol), abs(a - b) <= tol)


# ---------------------------------------------------------------- A dates
d = {"1850-08-15": date(1850, 8, 15), "1851-04-21": date(1851, 4, 21), "1851-12-15": date(1851, 12, 15),
     "1852-04-19": date(1852, 4, 19), "1852-12-11": date(1852, 12, 11), "1854-05-01": date(1854, 5, 1),
     "1853-06-15": date(1853, 6, 15), "1853-06-16": date(1853, 6, 16)}
chk("A.1 Monday 15 December 1851", d["1851-12-15"].strftime("%a") == "Mon")
chk("A.2 Monday 21 April 1851", d["1851-04-21"].strftime("%a") == "Mon")
chk("A.3 238 days", (d["1851-12-15"] - d["1851-04-21"]).days == 238)
chk("A.4 126 days to 19 April 1852", (d["1852-04-19"] - d["1851-12-15"]).days == 126)
chk("A.5 362 days to 11 December 1852", (d["1852-12-11"] - d["1851-12-15"]).days == 362)
chk("A.6 868 days to 1 May 1854", (d["1854-05-01"] - d["1851-12-15"]).days == 868)
chk("A.7 487 days from Thursday 15 August 1850", (d["1851-12-15"] - d["1850-08-15"]).days == 487
    and d["1850-08-15"].strftime("%a") == "Thu")
chk("A.8 Part I received Wednesday 15, read Thursday 16 June 1853",
    d["1853-06-15"].strftime("%a") == "Wed" and d["1853-06-16"].strftime("%a") == "Thu")
chk("A.9 549 days from 15 December 1851 to 16 June 1853", (d["1853-06-16"] - d["1851-12-15"]).days == 549)

# ---------------------------------------------------------------- B the chain
v, t, v0, p0, J, E = sp.symbols("v t v0 p0 J E", positive=True)
mu = sp.Function("mu")(t)
N0 = sp.Function("N0")(t)
tau = sp.symbols("tau", positive=True)
p = p0 * v0 * (1 + E * t) / v                                            # (18.2), p. 479 (the gaseous laws)
dedv_second8 = J / mu * sp.diff(p, t) - p                                # the second printed (8)
e9 = p0 * v0 * (J * E / mu - (1 + E * t)) * sp.log(v / v0) + J * sp.Integral(N0.subs(t, tau), (tau, 0, t))
chk("B.1 (9) satisfies the second (8)", sp.simplify(sp.diff(e9, v) - dedv_second8) == 0)
# (3) to (6) from the definitions: M, N from de = J(M dv + N dt) - p dv
M, Nn = sp.symbols("M N")
ee = sp.Function("e")(v, t)
pf = sp.Function("p")(v, t)
Mexpr = (sp.diff(ee, v) + pf) / J                                         # (4)
Nexpr = sp.diff(ee, t) / J                                                # (5)
chk("B.2 (3) is the total differential of e when (4) and (5) hold",
    sp.simplify(J * (Mexpr * sp.Symbol("dv") + Nexpr * sp.Symbol("dt")) - pf * sp.Symbol("dv")
                - (sp.diff(ee, v) * sp.Symbol("dv") + sp.diff(ee, t) * sp.Symbol("dt"))) == 0)
cross = sp.diff(J * Mexpr - pf, t) - sp.diff(J * Nexpr, v)                # d(de/dv)/dt - d(de/dt)/dv
# (7): J dM/dt - J dN/dv equals dp/dt plus the difference of the two mixed derivatives of e; that difference is 0
chk("B.3 J dM/dt - J dN/dv = dp/dt + (d2e/dtdv - d2e/dvdt), and the bracket is 0 for a smooth e, which is (7)",
    sp.simplify(J * sp.diff(Mexpr, t) - J * sp.diff(Nexpr, v) - (sp.diff(pf, t) + sp.diff(ee, t, v) - sp.diff(ee, v, t))) == 0
    and sp.simplify(sp.diff(ee, t, v) - sp.diff(ee, v, t)) == 0)
# (4) with M = (dp/dt)/mu from (6) gives the second (8); the substitution is one line
Msub, dpdt_s, mu_s, p_s = sp.symbols("Msub dpdt_s mu_s p_s", positive=True)
chk("B.4 (4) with (6): J M - p with M = (dp/dt)/mu is (J/mu) dp/dt - p",
    sp.simplify((J * (dpdt_s / mu_s) - p_s) - ((J / mu_s) * dpdt_s - p_s)) == 0)
N13 = N0 + (1 / J) * p0 * v0 * sp.log(v / v0) * sp.diff(J * E / mu - (1 + E * t), t)
chk("B.5 (13): N = (1/J) de/dt from (9)", sp.simplify(sp.diff(e9, t) / J - N13) == 0)
# (11) second line: K = (1/J) de/dt + (1/J)(de/dv + p) (dp/dt)/(-dp/dv); then (14)
K11 = sp.diff(e9, t) / J + (1 / J) * (sp.diff(e9, v) + p) * sp.diff(p, t) / (-sp.diff(p, v))
K14 = N13 + E**2 * p0 * v0 / (mu * (1 + E * t))
chk("B.6 (14): K", sp.simplify(K11 - K14) == 0)
# (1) K = N + (dp/dt)/(-dp/dv) M, with M = (de/dv + p)/J, is the second line of (11)
K1 = Nexpr + (sp.diff(pf, t) / (-sp.diff(pf, v))) * Mexpr
chk("B.7 (1) with (4) and (5) is the second line of (11)",
    sp.simplify(K1 - (sp.diff(ee, t) / J + (1 / J) * (sp.diff(ee, v) + pf) * sp.diff(pf, t) / (-sp.diff(pf, v)))) == 0)
# the integral of the second (8) over v from v0 to v (p. 479) and the energy (9) at v = v0
vv = sp.symbols("vv", positive=True)
integral = sp.integrate((J / mu * sp.diff(p, t) - p).subs(v, vv), (vv, v0, v))
chk("B.8 the integral printed before (9)",
    sp.simplify(integral - p0 * v0 * (J * E / mu - (1 + E * t)) * sp.log(v / v0)) == 0)

# the remark on (13): N independent of v does not force Mayer's hypothesis (JE/mu - (1+Et) = k, a constant, k != 0)
k_ = sp.Symbol("k", positive=True)
mu_k = J * E / (1 + k_ + E * t)                                          # then J E/mu - (1 + E t) = k
e_k = p0 * v0 * (J * E / mu_k - (1 + E * t)) * sp.log(v / v0)
chk("B.9 with mu = J E/(1 + k + E t): N = N0 (independent of v) while de/dv = p0 v0 k/v is not 0",
    sp.simplify(sp.diff(N13.subs(mu, mu_k), v)) == 0 and sp.simplify(sp.diff(e_k, v) - p0 * v0 * k_ / v) == 0)
# Mayer's hypothesis (de/dv = 0 for all v) iff J E/mu = 1 + E t, i.e. mu = J/(1/E + t)
chk("B.10 de/dv = 0 iff mu = J E/(1 + E t) = J/(1/E + t)",
    sp.simplify(sp.diff(e9, v).subs(mu, J * E / (1 + E * t))) == 0)
# ---------------------------------------------------------------- C equation (10) and (12)
phi = sp.Function("phi")(t)                      # phi = (1/J) int_0^t mu dt, so phi' = mu/J
Dsym = sp.Function("D")(t)                       # D = de/dv at fixed v, a function of t
psi = sp.Symbol("psi")                           # psi(v), constant in t
G = sp.Function("G")(t)
# printed (10): p = e^phi { int_0^t mu D e^-phi dt + psi }  (no 1/J);  with the factor: int (mu/J) D e^-phi dt
dphi = sp.Symbol("dphi")                         # phi'
# Write p = e^phi (G + psi); then dp/dt = phi' p + e^phi G'. e^phi G' = c D with c the factor in the integrand.
pS = sp.Symbol("pS")
muS, JS, DS = sp.symbols("muS JS DS", positive=True)
ph = muS / JS                                    # phi'
dp_printed = ph * pS + muS * DS                  # integrand mu D e^-phi (the print)
dp_fixed = ph * pS + (muS / JS) * DS             # integrand (mu/J) D e^-phi
needed = ph * (pS + DS)                          # second (8): dp/dt = (mu/J)(p + de/dv)
chk("C.1 with the factor 1/J, (10) satisfies the second (8)", sp.simplify(dp_fixed - needed) == 0)
chk("C.2 as printed, (10) differs from the second (8) by (J - 1)(mu/J) D",
    sp.simplify(dp_printed - needed - (JS - 1) * ph * DS) == 0 and sp.simplify(dp_printed - needed) != 0)
FLAGS.append("C.3 eq. (10) of Part V (vol. 20), p. 479: the integrand lacks the factor 1/J")
# (12) from (10) with the factor, general mu(t): p = (p0 v0/v)(1+Et) + chi e^phi
phi_g = sp.Function("Phi")(t)                    # phi_g' = mu/J, general
Dg = (p0 * v0 / v) * (J * E / mu - (1 + E * t))  # de/dv from (9)
integrand = (mu / J) * Dg * sp.exp(-phi_g)
anti = (p0 * v0 / v) * (1 + E * t) * sp.exp(-phi_g)
chk("C.4 d/dt[(p0 v0/v)(1+Et) e^-phi] equals the integrand with the factor 1/J (phi' = mu/J)",
    sp.simplify(sp.diff(anti, t).subs(sp.diff(phi_g, t), mu / J) - integrand) == 0)
chi = sp.Symbol("chi")
p12 = (p0 * v0 / v) * (1 + E * t) + chi * sp.exp(phi_g)
p12_ode = sp.diff(p12, t).subs(sp.diff(phi_g, t), mu / J) - (mu / J) * (p12 + Dg)
chk("C.5 (12) satisfies dp/dt = (mu/J)(p + de/dv) for general mu(t)", sp.simplify(p12_ode) == 0)
# with the factor, (10) gives p = e^phi [ (p0 v0/v)((1+Et) e^-phi - 1) + psi ] = (p0 v0/v)(1+Et) + (psi - p0 v0/v) e^phi
psi_s = sp.Symbol("psi_s")
p10 = sp.exp(phi_g) * ((p0 * v0 / v) * ((1 + E * t) * sp.exp(-phi_g) - 1) + psi_s)
chk("C.6 (10) with the factor gives (12) with chi = psi - p0 v0/v (p. 480)",
    sp.simplify(sp.expand(p10 - p12.subs(chi, psi_s - p0 * v0 / v))) == 0)

# ---------------------------------------------------------------- D (17) to (19), Part I
P = sp.symbols("P", positive=True)
u, u1 = sp.symbols("u u1", positive=True)
pu = p0 * v0 * (1 + E * t)                                                # p u at the temperature t
phi_ut = lambda x: (p0 * v0 * (J * E / mu - (1 + E * t)) * sp.log(x / v0))   # (9) without the N0 term, same t
# (18): phi(u',t) = phi(u,t) - (J H + S), S = 0, p'u' - pu = 0 (Boyle's law); N0 term is the same on both sides
H = sp.symbols("H")
sol = sp.solve(sp.Eq(phi_ut(u1), phi_ut(u) - J * H), H)[0]
H19 = (1 / J - E / (mu * (1 + E * t))) * pu * sp.log(u1 / u)
chk("D.1 (19) follows from (18) and (9)", sp.simplify(sp.expand_log(sol - H19, force=True)) == 0)
Kd = sp.symbols("Kd")
sol1 = sp.solve(sp.Eq(1 / mu, (1 / E + t) / J + Kd / (E * p0 * v0 * sp.log(P))), Kd)[0]
H19P = H19.subs(u1 / u, P)
H19P = (1 / J - E / (mu * (1 + E * t))) * pu * sp.log(P)
chk("D.2 Part I p. 357 formula and (19) agree if K delta = -H", sp.simplify(sol1 + H19P) == 0)
# the proof of K delta = -H (the energy of the three states A, B, C of the plug; see the episode)
phiA, phiB, phiC, Ksd, pA, pB, uA, uB, uC = sp.symbols("phiA phiB phiC Ksd pA pB uA uB uC")
eqB = sp.Eq(phiB, phiA - (pB * uB - pA * uA))                           # (17)
eqC = sp.Eq(phiC, phiB + J * Ksd - pB * (uC - uB))                      # (3) at constant pressure p', B to C
sC = sp.solve([eqB, eqC], [phiB, phiC])
chk("D.3 energy of C: phi_C = phi_A + p A uA - pB uC + J K delta",
    sp.simplify(sC[phiC] - (phiA + pA * uA - pB * uC + J * Ksd)) == 0)
chk("D.4 with p'u'' = pu (Boyle, same t) phi_C - phi_A = J K delta; (18) gives phi_C - phi_A = - J H, so K delta = -H",
    sp.simplify((sC[phiC] - phiA).subs(pB * uC, pA * uA) - J * Ksd) == 0)

# ---------------------------------------------------------------- E sign of t' - t and the footnote of p. 482
# Table I of the Account (Phil. Mag. 1849 as read in chapter 16), rows used here: row n is mu at t = n - 1/2
ROWS = {0.5: 4.960, 1.5: 4.946, 22.5: 4.672, 23.5: 4.659, 24.5: 4.646, 25.5: 4.634, 26.5: 4.621, 27.5: 4.609, 28.5: 4.596, 29.5: 4.584, 30.5: 4.572, 31.5: 4.559, 32.5: 4.547, 33.5: 4.535,
        34.5: 4.522, 35.5: 4.510, 36.5: 4.498, 37.5: 4.486, 38.5: 4.474, 39.5: 4.462, 40.5: 4.450, 41.5: 4.438,
        99.5: 3.837, 100.5: 3.829}
mu0_acct = (3 * ROWS[0.5] - ROWS[1.5]) / 2                                # extrapolation of chapter 16 (not printed)
mu100_acct = (ROWS[99.5] + ROWS[100.5]) / 2
near("E.1 mu(0) by extrapolation of rows 4.960 and 4.946", mu0_acct, 4.967, 0.0005)
near("E.2 mu(100) by the mean of rows 99.5 and 100.5", mu100_acct, 3.833, 0.0005)
FLAGS.append("E.3 the value 4.967 is chapter 16's extrapolation; the first printed row is 4.960")
Jv = 1390.0                                                                # TEST input (Part II); not in Part V
Kv = 0.24                                                                  # TEST input (not in Part V)
Ev = 1 / 273.0                                                             # TEST input
pv0 = 2116.3 * 12.39                                                       # TEST input, p0 v0 of one pound of air at 0 C
near("E.4 p0 v0 = 26 221 against H = 26224 of Part II", pv0, 26224, 5)
# the sign of t' - t: t' < t iff mu(t) (1/E + t) < J
f = lambda tt, mm: mm * (1 / Ev + tt) - Jv
chk("E.5 at 0 C the sign is t' < t", f(0, mu0_acct) < 0)
chk("E.6 at 100 C the sign is t' > t", f(100, mu100_acct) > 0)
tt_rows = sorted(k for k in ROWS if 22 < k < 42)
cross = None
for a_, b_ in zip(tt_rows, tt_rows[1:]):
    fa, fb = f(a_, ROWS[a_]), f(b_, ROWS[b_])
    if fa < 0 <= fb:
        cross = a_ + (b_ - a_) * (-fa) / (fb - fa)
chk("E.7 the sign changes between 32 and 36 C", cross is not None and 32 < cross < 36)
near("E.8 crossing of mu (1/E + t) = J with E = 1/273, J = 1390 (TEST), by linear interpolation", cross, 33.6, 0.3)


def crossing(Jx, Ex):
    g = lambda tt, mm: mm * (1 / Ex + tt) - Jx
    for a_, b_ in zip(tt_rows[:-1], tt_rows[1:]):
        ga, gb = g(a_, ROWS[a_]), g(b_, ROWS[b_])
        if ga < 0 <= gb:
            return a_ + (b_ - a_) * (-ga) / (gb - ga)
    return None


c_lo, c_hi = crossing(Jv - Jv / 300, Ev), crossing(Jv + Jv / 300, Ev)
chk("E.9 for J within 1/300 (section 87) the crossing is between 27 and 41 C, and 30 is inside",
    c_lo is not None and c_hi is not None and c_lo < 30 < c_hi and 26 < c_lo < 29 and 39 < c_hi < 42)
# cooling at 0 C and 10 atmospheres from Part I's formula, natural logarithm
lnP = math.log(10)
delta = lambda mm, tt: pv0 * lnP * (Ev / mm - (1 + Ev * tt) / Jv) / Kv       # K delta = -H, H from (19) with p u = p0 v0 (1 + E t)
d0_acct = delta(mu0_acct, 0)
mu_impl0 = Ev / ((1 / Jv) + Kv * 4.4 / (pv0 * lnP))                        # implied mu(0) for delta = 4.4
near("E.10 TEST: delta(0 C) with mu(0) = 4.967 (cooling in degrees)", d0_acct, 4.55, 0.05)
near("E.11 TEST: mu(0) implied by 4.4 degrees", mu_impl0, 4.97, 0.005)
near("E.12 TEST: J E", Jv * Ev, 5.0916, 0.0005)
near("E.13 TEST: ratio mu(0) implied / (J E)", mu_impl0 / (Jv * Ev), 0.976, 0.001)
chk("E.14 the natural logarithm is the one that gives 4 to 5 degrees; log10 would give about 2",
    4 < d0_acct < 5 and delta(mu0_acct, 0) * math.log10(10) / lnP < 2.1)
dm = lambda J_, K_, mm: pv0 * lnP * (Ev / mm - 1 / J_) / K_
near("E.15 TEST sensitivity: a change of 1/300 in J moves the cooling at 0 C by 0.6 degree",
     abs(dm(Jv * (1 + 1 / 300), Kv, mu0_acct) - dm(Jv, Kv, mu0_acct)), 0.6, 0.05)
d100 = delta(mu100_acct, 100)
chk("E.17 TEST: at 100 C the same formula gives a heating (delta < 0)", d100 < 0)
near("E.18 TEST: heating at 100 C with mu(100) = 3.833 (degrees; printed 5.2)", -d100, 6.8, 0.15)
mu_impl100 = Ev / ((1 + Ev * 100) / Jv + Kv * (-5.2) / (pv0 * lnP))
near("E.19 TEST: mu(100) implied by 5.2 degrees of heating", mu_impl100, 3.807, 0.005)
near("E.20 TEST: the ratio implied to the Account value at 100 C", mu_impl100 / mu100_acct, 0.993, 0.002)
near("E.21 1390/300 = 4.63", Jv / 300, 4.633, 0.001)
near("E.22 772 x 1.8 = 1389.6", 772 * 1.8, 1389.6, 1e-9)

near("E.23 TEST: the cooling at 0 C with K = .238 (Part II) instead of .24", pv0 * lnP * (Ev / mu0_acct - 1 / Jv) / 0.238, 4.58, 0.02)
J_impl0 = 1 / (Ev / mu0_acct - Kv * 4.4 / (pv0 * lnP))                     # J that gives 4.4 degrees with mu(0) = 4.967
J_impl100 = (1 + Ev * 100) / (Ev / mu100_acct + Kv * 5.2 / (pv0 * lnP))    # J that gives 5.2 degrees of heating with mu(100) = 3.833
near("E.24 TEST: J implied by 4.4 degrees at 0 C (mu = 4.967)", J_impl0, 1388.9, 0.5)
near("E.25 TEST: J implied by 5.2 degrees at 100 C (mu = 3.833)", J_impl100, 1399.3, 0.5)
chk("E.26 the two implied values of J differ by more than 1/300 of J (4.63)", abs(J_impl100 - J_impl0) > Jv / 300)
near("E.27 TEST: mu(t)(1/E + t)/J at 0 C", mu0_acct * (1 / Ev) / Jv, 0.976, 0.001)
near("E.28 TEST: mu(t)(1/E + t)/J at 100 C", mu100_acct * (1 / Ev + 100) / Jv, 1.029, 0.001)
chk("E.29 the print's order of signs: cooling below the crossing, heating above (a = 1/E)",
    mu0_acct * (1 / Ev) / Jv < 1 < mu100_acct * (1 / Ev + 100) / Jv)
for line in FLAGS:
    print("FLAG", line)
print("values: mu(0)=%.4f mu(100)=%.4f crossing=%.2f (J-1/300: %.2f, J+1/300: %.2f) delta0=%.3f delta100=%.3f impl mu0=%.4f impl mu100=%.4f"
      % (mu0_acct, mu100_acct, cross, c_lo, c_hi, d0_acct, d100, mu_impl0, mu_impl100))
print("PASS (%d checks)" % N)
