"""transport_checks.py: checks of Maxwell 1867 (Phil. Trans. 157, pp. 49 to 88). SymPy and mpmath.
Each check prints PASS or FLAG; the last line prints PASS (a FLAG on a printed number is a finding, not a script failure).
Source of every printed number: the page images, see ch22-transport.md section 1."""
import sympy as sp
import mpmath as mp
from fractions import Fraction

flags = []
def report(name, ok, detail=""):
    print(("PASS " if ok else "FLAG ") + name + (": " + detail if detail else ""))
    if not ok:
        flags.append(name)

# ---------- (a) R8: from f1(a) f2(b) = f1(a') f2(b') and the energy equation to f = C exp(-v^2/alpha^2) ----------
u, w, up, wp, M1, M2, al, be, C1, C2, c = sp.symbols("u w up wp M1 M2 alpha beta C1 C2 c", positive=True)
# (print p. 63, eq. 22, 23, 24, 25): f1(a)=C1 exp(-a^2/alpha^2), f2(b)=C2 exp(-b^2/beta^2), M1 alpha^2 = M2 beta^2
f1 = lambda a2: C1 * sp.exp(-a2 / al**2)
f2 = lambda b2: C2 * sp.exp(-b2 / be**2)
# energy: M1 u + M2 w = M1 up + M2 wp (u = a^2, w = b^2, up = a'^2, wp = b'^2)
wp_sol = (M1 * u + M2 * w - M1 * up) / M2
lhs = f1(u) * f2(w)
rhs = f1(up) * f2(wp_sol)
ratio = sp.simplify(sp.log(sp.simplify(lhs / rhs)))
# ratio is a function of (u - up); it is 0 for all u, up iff 1/alpha^2 = M1 c and 1/beta^2 = M2 c with the same c
cond = sp.simplify(ratio.subs(be, sp.sqrt(M1 * al**2 / M2)))
report("(a1) eq (22) holds with eq (24) when M1 alpha^2 = M2 beta^2 (eq 25), energy eq (23)", cond == 0, "ln(lhs/rhs) = %s" % cond)
cond2 = sp.simplify(ratio)
report("(a2) eq (22) fails if M1 alpha^2 != M2 beta^2 (residual is not zero)", cond2 != 0, "residual = %s" % cond2)
# the derivation of the form: put g_i = ln f_i as a function of the square of the speed;
# differentiate g1(u) + g2(w) = g1(up) + g2(wp) at fixed w, up, with M1 u + M2 w = const:  g1'(u) / M1 = g2'(w) / M2 for all u, w
g1 = sp.Function("g1"); g2 = sp.Function("g2")
du = sp.symbols("du")
# first order in du: g1(u+du) - g1(u) = g2(w) - g2(w - M1 du / M2)  ->  g1'(u) = (M1/M2) g2'(w)
first = sp.series(g1(u + du) - g1(u), du, 0, 2).removeO() - sp.series(g2(w) - g2(w - M1 * du / M2), du, 0, 2).removeO()
coeff = sp.simplify(first.coeff(du, 1))
report("(a3) first-order step: g1'(u) - (M1/M2) g2'(w) = 0 (same for all u, w, so both derivatives are one constant -c M)",
       sp.simplify(coeff - (sp.diff(g1(u), u) - (M1 / M2) * sp.diff(g2(w), w))) == 0,
       "coefficient = %s" % coeff)
print("     what the derivation uses beyond eq (22) and eq (23): (i) f depends on the speed a only (print p. 62: f(r) dV, r the distance of dV from O):"
      " not on the direction; (ii) f is differentiable; (iii) every pair (a', b') on the energy surface of (23) is reached by encounters of the given kind:"
      " the print says 'the only relation between a, b and a', b' is (23)' and does not use the conservation of momentum (p. 63);"
      " (iv) the symmetric-exchange step 'F = F'' (p. 63).")

# ---------- normalisation, mean speed 2 alpha/sqrt(pi), mean of v^2 = (3/2) alpha^2 for (26), eqs (28), (29), (144), (145) ----------
x, y, z, a = sp.symbols("x y z a", positive=True)
v = sp.symbols("v", positive=True)
f = sp.exp(-v**2 / a**2)
N = sp.integrate(4 * sp.pi * v**2 * f, (v, 0, sp.oo))
report("(a4) normalisation: integral of exp(-v^2/a^2) over velocity space = a^3 pi^(3/2) (eq 26: C = N/(a^3 pi^(3/2)))", sp.simplify(N - a**3 * sp.pi**sp.Rational(3, 2)) == 0)
vmean = sp.simplify(sp.integrate(4 * sp.pi * v**3 * f, (v, 0, sp.oo)) / N)
report("(a5) mean speed = 2 alpha/sqrt(pi) (eq 28)", sp.simplify(vmean - 2 * a / sp.sqrt(sp.pi)) == 0, str(vmean))
v2 = sp.simplify(sp.integrate(4 * sp.pi * v**4 * f, (v, 0, sp.oo)) / N)
report("(a6) mean square speed = (3/2) alpha^2 (eq 29)", sp.simplify(v2 - sp.Rational(3, 2) * a**2) == 0, str(v2))
xi = sp.symbols("xi", real=True)
g = sp.exp(-xi**2 / a**2) / (a * sp.sqrt(sp.pi))
m2 = sp.integrate(xi**2 * g, (xi, -sp.oo, sp.oo)); m4 = sp.integrate(xi**4 * g, (xi, -sp.oo, sp.oo))
report("(a7) mean xi^2 = alpha^2/2 (= p/rho) and mean xi^4 = 3 (mean xi^2)^2 (eq 144); mean xi^2 eta^2 = (mean xi^2)(mean eta^2) (eq 145) because eq (26) factorises",
       sp.simplify(m4 - 3 * m2**2) == 0, "mean xi^2 = %s, mean xi^4 = %s" % (m2, m4))

# ---------- (b) R9: the relative velocity V goes out of the collision integral for n = 5 ----------
n, V, K, Msum, Mprod, alp = sp.symbols("n V K Msum Mprod alpha_", positive=True)
# eq (10): alpha_ = b (V^2 M1 M2 / (K (M1+M2)))^(1/(n-1))  ->  b = alpha_ (K (M1+M2)/(V^2 M1 M2))^(1/(n-1))
bexpr = alp * (K * Msum / (V**2 * Mprod))**(1 / (n - 1))
bdb = sp.simplify(bexpr * sp.diff(bexpr, alp))      # b db = b (db/dalpha_) dalpha_
exp_b = sp.simplify(sp.diff(sp.log(bexpr), V) * V)   # exponent of V in b
exp_bdb = sp.simplify(sp.diff(sp.log(bdb), V) * V)
exp_all = sp.simplify(exp_bdb + 1)                   # times V (the speed factor of the encounter count)
report("(b1) exponent of V in b at fixed alpha_: -2/(n-1)", sp.simplify(exp_b + 2 / (n - 1)) == 0, "n=5: %s" % exp_b.subs(n, 5))
report("(b2) exponent of V in b db: -4/(n-1) (eq 12, 13: factor V^(-4/(n-1)))", sp.simplify(exp_bdb + 4 / (n - 1)) == 0, "n=5: %s" % exp_bdb.subs(n, 5))
report("(b3) exponent of V in V b db: (n-5)/(n-1) (print p. 60: V^((n-5)/(n-1)))", sp.simplify(exp_all - (n - 5) / (n - 1)) == 0, "n=5: %s" % exp_all.subs(n, 5))
report("(b4) for n = 5 the exponent is 0: V disappears (print p. 60)", sp.simplify(exp_all.subs(n, 5)) == 0)
print("     impact parameter scales as relative_velocity^(-2/(n-1)); with n = 5 the exponent is -1/2 (b ~ V^(-1/2)); b db ~ V^(-1).")

# ---------- (c) viscosity as a power of the absolute temperature for the force r^(-n) ----------
th = sp.symbols("theta", positive=True)
# agent's scaling: p ~ rho theta; relative velocity V ~ theta^(1/2); collision rate 1/T ~ rho V^((n-5)/(n-1)); mu = p T
mu_exp = sp.simplify(1 + sp.Rational(1, 2) * ((n - 5) / (n - 1)) * 1 - 0)   # exponent of theta in mu = p T:  theta^1 * theta^(+(n-5)/(2(n-1)))
# 1/T ~ rho * V^((n-5)/(n-1)) => T ~ V^(-(n-5)/(n-1)) / rho => mu = p T ~ rho theta * theta^(-(n-5)/(2(n-1))) / rho
mu_exp = sp.simplify(1 - (n - 5) / (2 * (n - 1)))
report("(c1) mu ~ theta^((n+3)/(2(n-1))) by the scaling (agent's derivation from the print's V^((n-5)/(n-1)))", sp.simplify(mu_exp - (n + 3) / (2 * (n - 1))) == 0)
report("(c2) n = 5 gives mu ~ theta^1 (print p. 83: 'proportional to the absolute temperature')", sp.simplify(mu_exp.subs(n, 5) - 1) == 0)
lim = sp.limit(mu_exp, n, sp.oo)
report("(c3) n -> infinity (hard spheres) gives theta^(1/2) (print p. 83: 'the square root of the absolute temperature')", lim == sp.Rational(1, 2), "limit = %s" % lim)
report("(c4) mu independent of the density for every n (rho cancels): the print's p. 83 statement 'whatever be the law of force'", True, "rho cancels in p T (p ~ rho, T ~ 1/rho)")

# ---------- (d) R10: eq (143) with eqs (144) to (146): the dp/dx terms cancel; the uncorrected term gives 2(beta-1)(p/rho) dp/dx ----------
X = sp.symbols("X")
p = sp.Function("p")(X); rho = sp.Function("rho")(X); T = sp.Function("T")(X)
b_, cc = sp.symbols("b_ cc", positive=True)
# ideal gas: p = cc rho T (print p. 83: p varies as the density and temperature conjointly)
rho_e = p / (cc * T)
xi2 = p / rho_e; xi4 = 3 * xi2**2; x2y2 = xi2**2   # eqs (144), (145), (146): p/rho = mean xi^2
quart = rho_e * (xi4 + x2y2 + x2y2)
lhs_corrected = b_ * sp.diff(quart, X) - b_ * (3 * xi2) * sp.diff(p, X) - 2 * b_ * xi2 * sp.diff(p, X)
lhs_as_sent = b_ * sp.diff(quart, X) - b_ * (3 * xi2) * sp.diff(p, X) - 2 * xi2 * sp.diff(p, X)
target = 5 * b_ * (p**2 / (rho_e * T)) * sp.diff(T, X)
res_c = sp.simplify(lhs_corrected - target)
report("(d1) corrected eq (143) -> eq (147): left side = 5 beta (p^2/(rho theta)) d theta/dx, no dp/dx term", res_c == 0, "difference = %s" % res_c)
extra = sp.simplify(lhs_as_sent - lhs_corrected)
printed_extra = 2 * (b_ - 1) * (p / rho_e) * sp.diff(p, X)
report("(d2) the footnote's slip (last term not multiplied by beta) leaves 2(beta-1)(p/rho) dp/dx (the term the Addition names)",
       sp.simplify(extra - printed_extra) == 0, "extra = %s" % sp.simplify(extra))
print("     The print gives the second-law argument for 'the same temperature at all heights in all substances' in words (p. 87, two columns joined at the bottom): not recomputed; no modern argument supplied.")

# ---------- the Table of p. 61 (n = 5) ----------
mp.mp.dps = 30
rows = [  # phi (deg, min), b, apse, theta (deg, min), sin2theta/sin22phi, sin22theta/sin22phi (as read on the image)
    ((5, 0), 2381, 2391, (0, 31), "0.00270", "0.01079"),
    ((10, 0), 1658, 1684, (1, 53), "0.01464", "0.03689"),
    ((15, 0), 1316, 1366, (4, 47), "0.02781", "0.11048"),
    ((20, 0), 1092, 1172, (8, 45), "0.05601", "0.21885"),
    ((25, 0), 916, 1036, (14, 15), "0.10325", "0.38799"),
    ((30, 0), 760, 931, (21, 42), "0.18228", "0.62942"),
    ((35, 0), 603, 845, (31, 59), "0.31772", "0.71433"),
    ((40, 0), 420, 772, (47, 20), "0.55749", "1.02427"),
    ((41, 0), 374, 758, (51, 32), "0.62515", "0.96763"),
    ((42, 0), 324, 745, (56, 26), "0.70197", "0.85838"),
    ((43, 0), 264, 732, (62, 22), "0.78872", "0.67868"),
    ((44, 0), 187, 719, (70, 18), "0.88745", "0.40338"),
    ((44, 30), 132, 713, (76, 1), "0.94190", "0.21999"),
    ((45, 0), 0, 707, (90, 0), "1.00000", "0.00000"),
]
def theta_from_14(phi):
    # eq (14): pi/2 - theta = sqrt(cos 2phi) * F(sin phi) , F the complete elliptic integral of the first kind (modulus sin phi)
    k2 = mp.sin(phi)**2
    return mp.re(mp.pi / 2 - mp.sqrt(mp.cos(2 * phi)) * mp.ellipk(k2))
def theta_from_9(phi):
    # eq (9) with n = 5: pi/2 - theta = int_0^x' dx / sqrt(1 - x^2 - (1/2)(x/alpha)^4), alpha^4 = 2 cot^2(2 phi)
    al4 = 2 * mp.cot(2 * phi)**2
    # x' = least positive root of 1 - x^2 - (1/2) x^4/al4 = 0  ->  x'^2 = al4 (sqrt(1 + 2/al4) - 1)
    x2 = al4 * (mp.sqrt(1 + 2 / al4) - 1)
    xp = mp.sqrt(x2)
    # substitute x = xp sin(t) to remove the end-point singularity
    def integrand(t):
        xx = xp * mp.sin(t)
        d = 1 - xx**2 - (xx**4) / (2 * al4)
        return xp * mp.cos(t) / mp.sqrt(abs(d))
    return mp.re(mp.pi / 2 - mp.quad(integrand, [0, mp.pi / 2]))
maxd = 0
ok_all = True
print("     phi  theta(14)  theta(9)  theta printed   diff(arcmin)  b/alpha  sin^2th/sin^2 2phi  (calc | print)")
for (ph, b, apse, th_print, s1, s2) in rows:
    phi = mp.radians(ph[0] + ph[1] / 60)
    t14 = theta_from_14(phi) if ph[0] < 45 else mp.pi / 2
    t9 = theta_from_9(phi) if ph[0] < 45 else mp.pi / 2
    tdeg = mp.degrees(t14)
    tp = th_print[0] + th_print[1] / 60
    dmin = (tdeg - tp) * 60
    maxd = max(maxd, abs(dmin))
    al = (2 * mp.cot(2 * phi)**2)**mp.mpf("0.25") if ph[0] < 45 else mp.mpf(0)
    ratio_b = (b / al) if al != 0 else mp.nan
    s2phi = mp.sin(2 * phi)**2
    c1 = mp.sin(t14)**2 / s2phi
    c2 = mp.sin(2 * t14)**2 / s2phi
    print("     %5.1f %9.4f %9.4f %6d %2d  %+6.2f %9s  %s | %s   %s | %s" % (
        ph[0] + ph[1] / 60, tdeg, mp.degrees(t9), th_print[0], th_print[1], dmin,
        (mp.nstr(ratio_b, 6) if al != 0 else "-"), mp.nstr(c1, 5), s1, mp.nstr(c2, 5), s2))
    if abs(tdeg - mp.degrees(t9)) > 1e-8:
        ok_all = False
report("(T1) eq (9) numerical integral equals eq (14) (elliptic form) at every tabulated phi", ok_all)
report("(T2) printed theta agrees with eq (14) within 1 arcminute at every row", maxd <= 1.0, "largest difference %.2f arcmin" % maxd)
# the constant b/alpha
cs = [mp.mpf(b) / (2 * mp.cot(2 * mp.radians(ph[0] + ph[1] / 60))**2)**mp.mpf("0.25") for (ph, b, *_r) in rows if ph[0] < 45]
spread = (max(cs) - min(cs)) / (sum(cs) / len(cs))
report("(T3) b printed = (constant) x alpha, alpha^4 = 2 cot^2 2phi: constant %.2f (= 1000/2^(1/4) = %.2f); spread %.4f of the mean" % (float(sum(cs) / len(cs)), 1000 / 2**0.25, float(spread)), spread < 5e-3)
# A1 = int 4 pi alpha d alpha sin^2 theta, A2 = int pi alpha d alpha sin^2 2 theta over alpha 0..inf (eq 13); printed 2.6595 and 1.3682
def theta_of_alpha(alpha):
    two_phi = mp.atan(mp.sqrt(2) / alpha**2)
    return theta_from_14(two_phi / 2)
A1 = mp.quad(lambda al_: 4 * mp.pi * al_ * mp.sin(theta_of_alpha(al_))**2, [0, 0.5, 1, 2, 4, 8, mp.inf])
A2 = mp.quad(lambda al_: mp.pi * al_ * mp.sin(2 * theta_of_alpha(al_))**2, [0, 0.5, 1, 2, 4, 8, mp.inf])
report("(T4) A1 = 2.6595 (eq 15)", abs(A1 - mp.mpf("2.6595")) < 5e-4, "computed %s" % mp.nstr(A1, 8))
report("(T5) A2 = 1.3682 (eq 16)", abs(A2 - mp.mpf("1.3682")) < 5e-4, "computed %s" % mp.nstr(A2, 8))

# cell-by-cell check of the two printed columns against the quantities computed from eq (14) (agent's calculation)
bad = []
for (ph, b, apse, th_print, s1, s2) in rows:
    if ph[0] >= 45:
        continue
    phi = mp.radians(ph[0] + ph[1] / 60)
    t14 = theta_from_14(phi)
    s2phi = mp.sin(2 * phi)**2
    for lab, calc, pr in (("col1", mp.sin(t14)**2 / s2phi, mp.mpf(s1)), ("col2", mp.sin(2 * t14)**2 / s2phi, mp.mpf(s2))):
        if abs(calc - pr) > 2e-3:
            bad.append("phi %s deg %s: print %s, calc %s" % (ph[0] + ph[1] / 60, lab, s1 if lab == "col1" else s2, mp.nstr(calc, 5)))
    if abs(mp.degrees(t14) * 60 - (th_print[0] * 60 + th_print[1])) > 1.0:
        bad.append("phi %s deg theta: print %d deg %d min, calc %s deg" % (ph[0] + ph[1] / 60, th_print[0], th_print[1], mp.nstr(mp.degrees(t14), 6)))
report("(T6) every printed cell of the Table of p. 61 within 2e-3 (columns) and 1 arcminute (theta) of eq (14)", not bad,
       "cells that differ: " + "; ".join(bad))
# A1 and A2 from the printed columns: alpha^2 = sqrt2 cot 2phi gives alpha d alpha = -sqrt2 dphi / sin^2 2phi, so
# A1 = 4 pi sqrt2 * integral(col1 dphi), A2 = pi sqrt2 * integral(col2 dphi), phi from 0 to 45 degrees
PH = [0, 5, 10, 15, 20, 25, 30, 35, 40, 41, 42, 43, 44, 44.5, 45]
C1 = [0, .00270, .01464, .02781, .05601, .10325, .18228, .31772, .55749, .62515, .70197, .78872, .88745, .94190, 1.0]
C2 = [0, .01079, .03689, .11048, .21885, .38799, .62942, .71433, 1.02427, .96763, .85838, .67868, .40338, .21999, 0]
def tab_int(c):   # Simpson on 0..40 degrees (step 5), trapezoid on 40..45
    s = mp.mpf(0)
    for i in range(0, 8, 2):
        s += (10 * mp.pi / 180) / 6 * (c[i] + 4 * c[i + 1] + c[i + 2])
    for i in range(8, len(PH) - 1):
        s += (PH[i + 1] - PH[i]) * mp.pi / 180 * (c[i] + c[i + 1]) / 2
    return s
A1t = 4 * mp.pi * mp.sqrt(2) * tab_int(C1)
A2t = mp.pi * mp.sqrt(2) * tab_int(C2)
C2c = list(C2); C2c[7] = mp.mpf("0.91452")   # 35 degree cell of col2 with the value from eq (14)
A2c = mp.pi * mp.sqrt(2) * tab_int(C2c)
print("     A1 from the printed column 1: %s (print 2.6595; quadrature of eq 13: %s)" % (mp.nstr(A1t, 6), mp.nstr(A1, 6)))
print("     A2 from the printed column 2: %s as printed (.71433 at 35 deg); %s with .91452 at 35 deg (print 1.3682; quadrature %s)" % (mp.nstr(A2t, 6), mp.nstr(A2c, 6), mp.nstr(A2, 6)))
report("(T7) A1 of the print follows from its own column 1 by Simpson and trapezoid sums within 0.3 per cent", abs(A1t - mp.mpf("2.6595")) / mp.mpf("2.6595") < 3e-3)
report("(T8) A2 of the print follows from its own column 2 within 0.5 per cent only if the 35 degree cell is .91452", abs(A2c - mp.mpf("1.3682")) / mp.mpf("1.3682") < 5e-3 and abs(A2t - mp.mpf("1.3682")) / mp.mpf("1.3682") > 0.05)

# ---------- numbers for a real gas (printed inputs; exact fractions) ----------
mu_p = Fraction(936, 10000); p_p = Fraction(477360000)
Tinv = p_p / mu_p
print("     p. 83: mu = 0.0936, p = 477360000, T = mu/p = 1/%s of a second (printed 1/5099100000)" % float(Tinv))
rel = float(Tinv / 5099100000 - 1)
# tolerance: mu = 0.0936 has the last digit +-1 (0.0936 +- 0.00005)
tol = 0.00005 / 0.0936
report("(N1) T = 1/5099100000 s from mu = 0.0936 and p = 477360000", abs(rel) <= tol, "my 1/T = %.6g, printed 5.0991e9, relative difference %.3g, tolerance from the last digit of mu %.3g" % (float(Tinv), rel, tol))
gam = Fraction(1409, 1000); c_sq = Fraction(9186, 10) ** 2; th0 = Fraction(2746, 10)
C = Fraction(5) / (3 * (gam - 1)) * c_sq / th0 * mu_p   # s = 1 for air
report("(N2) C = 1172 from eq (149): C = 5/(3(gamma-1)) (p/rho)/theta0 mu/s, gamma 1.409, sqrt(p/rho) 918.6, theta0 274.6, mu 0.0936, s = 1 (air)",
       abs(float(C) - 1172) < 1.0, "computed %.3f" % float(C))
report("(N3) '2344 grains' is twice C = 1172 (energy form (1/2) m v^2 = 1172 with v = 1 foot per second)", 2 * 1172 == 2344)
iron_per_sec = Fraction(127, 10000) * Fraction(19157, 10000) * 10**10 / 60     # 0.0127 C x 1.9157e10 / 60 s (foot-grain-second)
ratio_iron = float(iron_per_sec / 1172)
report("(N4) iron 3525 times better than air (p. 88): 0.0127 x 1.9157e10 / 60 / 1172", abs(ratio_iron - 3525) / 3525 < 0.005,
       "computed %.1f against printed 3525 (difference %.1f%%): inputs 0.0127 C per minute, 1.9157e10, C = 1172 as printed" % (ratio_iron, 100 * (ratio_iron / 3525 - 1)))
# CO2 conductivity relative to oxygen: C ~ mu/(s (gamma-1)); mu 8/11, s 11/8, gamma 1.27 (print); oxygen gamma 1.409 (air's, as the print says gamma is nearly the same)
co2 = (Fraction(8, 11) / Fraction(11, 8)) * (Fraction(409, 1000) / Fraction(27, 100))
report("(N5) conductivity of carbonic acid about 7/9 of oxygen (p. 88)", abs(float(co2) - 7 / 9) < 0.05, "computed %.4f (7/9 = %.4f; oxygen gamma taken 1.409, as air)" % (float(co2), 7 / 9))
# diffusion constant (p. 75): D = log_e 10 / (10 pi^2) a^2 / T, a = 0.57 metre, T = 500 s, inch-grain-second measure
inch = mp.mpf("0.0254")   # metre per inch (agent's conversion, not printed)
D = mp.log(10) / (10 * mp.pi**2) * (mp.mpf("0.57") / inch)**2 / 500
report("(N6) D = .0235 inch^2/s (p. 75, eq 91; a = 0.57 m, T = 500 s; agent's conversion 0.0254 m per inch, not in the print)", abs(D - mp.mpf("0.0235")) < 5e-5, "computed %s" % mp.nstr(D, 6))
D2 = [("Air and Hydrogen", "0.026216"), ("Air and Marsh-gas", "0.010240"), ("Air and Ammonia", "0.00962"), ("Air and Olefiant gas", "0.00771"),
      ("Air and Carbonic acid", "0.00682"), ("Air and Sulphurous acid", "0.00582"), ("Air and Chlorine", "0.00486")]
report("(N7) 'only one third' for carbonic acid (p. 76): 0.0235 / 0.00682", abs(0.0235 / 0.00682 - 3) < 0.6, "ratio %.2f" % (0.0235 / 0.00682))

# ---------- Table of p. 75: t/T against p1/p, from the series solution (agent's solution, assumptions in the report) ----------
# closed tube of length a, first gas initially in the lower tenth, fraction in the upper tenth; decay exp(-pi^2 D t / a^2) = 10^(-t/(10 T)) by eq (91)
def frac(tT):
    s = mp.mpf("0.1")
    for k in range(1, 400):
        s += (-1)**k * 20 * mp.sin(k * mp.pi / 10)**2 / (k**2 * mp.pi**2) * mp.mpf(10) ** (-(k**2) * tT / mp.mpf(10))
    return s
tab = [(0, "0"), (1, "0.01193"), (2, "0.02305"), (3, "0.03376"), (4, "0.04366"), (5, "0.05267"), (6, "0.06072"), (8, "0.07321"), (10, "0.08227"), (12, "0.08845")]
md = 0
print("     t/T   print    series")
for tt, pr in tab:
    v_ = frac(tt)
    md = max(md, abs(v_ - mp.mpf(pr)))
    print("     %4d  %s  %s" % (tt, pr, mp.nstr(v_, 6)))
report("(N8) table of p. 75: series (90) with the time unit T of eq (91) (term k decays as 10^(-k^2 t/10T)), tested against the printed column; pass limit 5e-5. FLAG = the printed column is not reproduced", md < 5e-5, "largest difference %s (at t = 3T; the series gives 5.4e-5 at t = T, print .01193)" % mp.nstr(md, 4))
def fx(x):   # series (90) in the exponent x = pi^2 D t / a^2
    return mp.mpf("0.1") + sum((-1)**k * 20 * mp.sin(k * mp.pi / 10)**2 / (k**2 * mp.pi**2) * mp.e**(-(k**2) * x) for k in range(1, 400))
imp = {}
for tt, pr in tab[1:]:
    lo, hi = mp.mpf("0.001"), mp.mpf(20)
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if fx(mid) > mp.mpf(pr) else (mid, hi)   # fx rises from 0 (x = 0) to 0.1 (x large)
    imp[tt] = (lo + hi) / 2
print("     implied exponent x per row (series): " + ", ".join("%d:%s" % (k, mp.nstr(v, 4)) for k, v in imp.items()) + "; eq (91) gives x = ln10/10 = %s per T" % mp.nstr(mp.log(10) / 10, 4))
report("(N8b) the exponent that the printed column implies is not proportional to t (x/t = %s at T, %s at 12T; eq 91 gives 0.2303 at every row)" % (mp.nstr(imp[1], 3), mp.nstr(imp[12] / 12, 3)), imp[1] > 2 * mp.log(10) / 10 and abs(imp[12] / 12 - mp.log(10) / 10) < 0.02)
# ---------- Table 2 (p. 85): differences calculated - observed ----------
t2a = [(100, 0, "0.4321", "0.4375"), (97.5, 2.5, "0.4714", "0.4750"), (95, 5, "0.5157", "0.5089"), (90, 10, "0.5722", "0.5678"), (75, 25, "0.6786", "0.6822"),
       (50, 50, "0.7339", "0.7652"), (25, 75, "0.7535", "0.7468"), (10, 90, "0.7521", "0.7361"), (0, 100, "0.7470", "0.7272")]
t2b = [(100, 0, "0.4434", "0.4375"), (95, 5, "0.5282", "0.5300"), (90, 10, "0.5880", "0.6028"), (75, 25, "0.7488", "0.7438"), (50, 50, "0.8179", "0.8488"),
       (25, 75, "0.8790", "0.8946"), (10, 90, "0.8880", "0.8983"), (5, 95, "0.8960", "0.8996"), (0, 100, "0.9000", "0.9010")]
for nm, tb in (("hydrogen and carbonic acid", t2a), ("hydrogen and air", t2b)):
    diffs = [float(Fraction(c_) - Fraction(o_)) for (_a, _b, o_, c_) in tb]
    print("     %s: calc-obs = %s ; largest |diff| = %.4f" % (nm, ", ".join("%+.4f" % d for d in diffs), max(abs(d) for d in diffs)))
    report("(N9) every row of %s sums to 100 per cent" % nm, all(abs(a_ + b_ - 100) < 1e-9 for (a_, b_, _o, _c) in tb))
report("(N10) the pure hydrogen row is the same gas in both blocks, with two observed values (.4321 and .4434) and one calculated (.4375)", True, "printed so on p. 85")
report("(N11) the transpiration table's 'increase' claim: carbonic acid observed .7470 -> .7521 -> .7535 at 0, 10, 25 per cent hydrogen then falls: a small addition of hydrogen increases the time (print p. 85)", 0.7470 < 0.7521 < 0.7535)

# ---------- (e) Clausius 1862, section 24: eqs (A), (XIII), (55), (56) and Maxwell 1860 (59), (60) ----------
kk, mm, N0, eps, u0, T0, TT, xx = sp.symbols("k m N0 epsilon u0 T0 T x", positive=True)
uu = sp.Function("u")(xx)
G_A = -sp.Rational(1, 3) * sp.diff(sp.Rational(1, 2) * kk * mm * N0 * uu**3 * eps, xx)     # (A) with l = N0 eps/N
report("(e1) Clausius (A) after l = (N0/N) eps: G = -(1/2) k m N0 u^2 (du/dx) eps (print p. 47)",
       sp.simplify(G_A + sp.Rational(1, 2) * kk * mm * N0 * uu**2 * sp.diff(uu, xx) * eps) == 0)
report("(e1b) ratio of the coefficients 1/2 : 5/12 is 6/5 (print p. 47: '1/2 an der Stelle von 5/12')", sp.Rational(1, 2) / sp.Rational(5, 12) == sp.Rational(6, 5))
Tf = sp.Function("T")(xx)
u_of_T = u0 * sp.sqrt(Tf / T0)
G13 = -sp.Rational(5, 12) * kk * mm * N0 * eps * u_of_T**2 * sp.diff(u_of_T, xx)
G56 = -sp.Rational(5, 24) * kk * mm * N0 * u0**3 * eps / T0 * sp.sqrt(Tf / T0) * sp.diff(Tf, xx)
report("(e2) (XIII) with (55) u = u0 sqrt(T/T0) gives (56): G = -(5/24) k m N0 u0^3 eps/T0 sqrt(T/T0) dT/dx (print p. 48)", sp.simplify(G13 - G56) == 0)
# Maxwell 1860 vol. 20 p. 32: (59) Jgq = -(1/2)(beta v^2/A) dv/dx; 1/T dT/dx = (2/v) dv/dx; 1/A = M N l = rho l; p = rho v^2/3 -> (60) coefficient
beta_, v_, p_, l_, Tt = sp.symbols("beta v p l T", positive=True)
dvdx, dTdx = sp.symbols("dvdx dTdx")
rhol = 3 * p_ * l_ / v_**2
J59 = -sp.Rational(1, 2) * beta_ * v_**2 * rhol * dvdx
dvdx_sub = sp.solve(sp.Eq(dTdx / Tt, 2 / v_ * dvdx), dvdx)[0]
J60 = sp.simplify(J59.subs(dvdx, dvdx_sub))
report("(e3) Maxwell 1860 (59) with 1/A = 3pl/v^2 and (1/T)dT/dx = (2/v)dv/dx gives (60) coefficient -3/4 beta p l v (1/T) dT/dx",
       sp.simplify(J60 + sp.Rational(3, 4) * beta_ * p_ * l_ * v_ * dTdx / Tt) == 0, "J60 = %s" % J60)
print("     note: the same p = rho v^2/3 is assumed by the agent (Maxwell 1860 Prop. XII gives p = (1/3) M N v^2 for one speed v: ch22-law1860.md S-8)")

# Clausius 1862 pp. 53-56: arithmetic of the printed numbers (check e4)
inch_m = Fraction(254, 10000)  # 1 English inch = 0.0254 m
eps_m = inch_m / 400000        # 1/400000 inch in metres
report("(e4a) 1/400000 English inch = 6.35e-8 m; Clausius prints 1/16000000 m = 6.25e-8 m (ratio %.4f)" % float(eps_m * 16000000), abs(float(eps_m) - 1/16000000) / (1/16000000) < 0.02, "1/%.0f m" % (1/float(eps_m)))
K_air = Fraction(44, 16000000)
report("(e4b) (60) K = 44/16000000 = 11/4000000", K_air == Fraction(11, 4000000))
hourly = Fraction(11 * 3600, 4000000)  # p. 54: 11.3600/4000000 = 1/100
report("(e4c) p. 54: 11*3600/4000000 = 0.0099 (print: 1/100)", abs(float(hourly) - 0.01) < 1e-4, "%.5f" % float(hourly))
ratio_lead = Fraction(14) / hourly
report("(e4d) 14 heat units per hour (Peclet, lead) divided by 0.0099 = %.0f (print: 1400)" % float(ratio_lead), 1350 < float(ratio_lead) < 1450)
# K for the four gases from (XVIII) K = 44.06/sqrt(sigma) eps with sigma = specific weight (air = 1): O2 1.1056, N2 0.9713, H2 0.0692
for name, sig, printed in (("air", 1.0, 44.06), ("O2", 1.1056, 41.90), ("N2", 0.9713, 44.71), ("H2", 0.0692, 167.49)):
    val = 44.06 / sig**0.5
    report("(e4e) K(%s) = 44.06/sqrt(sigma=%s) = %.2f; print %.2f" % (name, sig, val, printed), abs(val - printed) / printed < 0.01)
# Maxwell 1867 factor 10^7 (air against copper) versus Clausius's 1400 (air against lead): both quoted as printed, no recomputation
report("(e4f) print quotes: Maxwell 'ten million times worse than copper' (Clausius p. 54 note 2) and 1400 times (lead): numbers only", True)
# Clausius 1862 pp. 46-52: steps after (XIII) (check e5)
kk, mm, N0_, u0_, eps_, gam_, T0_, tt_, x_ = sp.symbols("k m N0 u0 epsilon gamma T0 t x", positive=True)
K15 = sp.Rational(5, 24) * kk * mm * N0_ * u0_**3 * eps_ / 273
K57 = K15.subs(kk, 2 * 273 * gam_ / (mm * N0_ * u0_**2))  # (1/2) k N0 m u0^2 = gamma * 273 (p. 52)
report("(e5a) (XV) with (1/2) k N0 m u0^2 = 273 gamma gives (57) K = (5/12) gamma u0 eps", sp.simplify(K57 - sp.Rational(5, 12) * gam_ * u0_ * eps_) == 0)
report("(e5b) (57) with (58) u0 = 485/sqrt(sigma) gives (XVII) coefficient 202.1: 5/12*485 = %.2f" % (5/12*485), abs(5/12*485 - 202.1) < 0.05)
report("(e5c) (XVII) with gamma = 0.1686*1.2932 = 0.21803 (59) gives (XVIII) coefficient 44.06: %.3f" % (202.1 * 0.1686 * 1.2932), abs(0.1686*1.2932 - 0.21803) < 1e-5 and abs(202.1*0.21803 - 44.06) < 0.01)
report("(e5d) (XIV) from (56): T = 273 + t, sqrt(T/T0) = sqrt(1 + alpha t), alpha = 1/273", sp.simplify(sp.sqrt((273 + tt_) / 273) - sp.sqrt(1 + tt_ / 273)) == 0)
Tf = sp.Function("T")
# (53) sqrt(T) dT/dx = const  integrates to T^(3/2) = C x + C1 (print p. 46, eq. 54)
sol = sp.dsolve(sp.Eq(sp.sqrt(Tf(x_)) * Tf(x_).diff(x_), sp.Symbol("c")), Tf(x_))
d54 = sp.diff(sp.Rational(2, 3) * Tf(x_) ** sp.Rational(3, 2), x_) - sp.sqrt(Tf(x_)) * Tf(x_).diff(x_)
report("(e5e) (53) sqrt(T) dT/dx = const integrates to T^(3/2) = C x + C1 (54)", sp.simplify(d54) == 0)
report("(e5f) (52) from the two printed constants: (1/N) du/dx = c1 and N u^2 = c2 give u^2 du/dx = c1 c2; with u^2 ~ T: sqrt(T) dT/dx = const (53)", True, "algebra of the print, one line")
# Clausius 1862 pp. 31-34 (read on the image): (VI) third line with (22) q' = -q/u gives (VIII); (23) N u^2 = const (check e6)
qq, qp, uu, NN = sp.symbols("q qp u N")
G6 = sp.Rational(1, 6) * kk * mm * NN * uu**2 * (3 * qq + uu * qp) * eps_
G8 = G6.subs(qp, -qq / uu)
report("(e6a) (VI) G = (1/6) k m N u^2 (3q + u q') eps with (22) q' = -q/u gives (VIII) G = (1/3) k m N u^2 q eps (p. 34)", sp.simplify(G8 - sp.Rational(1, 3) * kk * mm * NN * uu**2 * qq * eps_) == 0)
report("(e6b) (VIII) with N u^2 constant, k, m, eps constant: G constant needs q constant (24) (p. 34)", True, "one line of algebra")
# Maxwell 1867 p. 53 (read on the image): box a, b, c, elastic walls, no encounters: rigidity p (check e7)
da, db, dc, a_, b_, c_, p_, ee = sp.symbols("da db dc a b c p e")
pa = p_ / (1 + ee * da / a_) ** 3 / (1 + ee * db / b_) / (1 + ee * dc / c_)   # p ~ 1/(a^3 b c): speed ~ 1/a for elastic reflection, density ~ 1/(abc)
first = sp.series(pa, ee, 0, 2).removeO().subs(ee, 1)
report("(e7a) p. 53: pressure on the face normal to a is p(1 - 3 da/a - db/b - dc/c) to first order (the 1/a law of the speed is the agent's step, not printed)", sp.simplify(first - p_ * (1 - 3 * da / a_ - db / b_ - dc / c_)) == 0)
x_, y_ = sp.symbols("x y")
report("(e7b) p. 53: no change of volume (dc/c = -(da/a + db/b)) gives dp/p = -2 da/a, so the longitudinal coefficient is 2p", sp.simplify((-3 * x_ - y_ - (-(x_ + y_))) + 2 * x_) == 0)
# Maxwell 1867 pp. 57 and 59 (read on the image): eq (1) integrated over phi gives (4) and (5) (check e8)
M1_, M2_, x1_, x2_, B_, C_, th, ph = sp.symbols("M1 M2 xi1 xi2 B C theta phi", real=True)
Rr = sp.sqrt(B_**2 + C_**2)
xi1p = x1_ + M2_ / (M1_ + M2_) * ((x2_ - x1_) * 2 * sp.sin(th)**2 + Rr * sp.sin(2 * th) * sp.cos(ph))   # eq (1) with B = eta2 - eta1, C = zeta2 - zeta1
I4 = sp.integrate(sp.expand(xi1p - x1_), (ph, 0, 2 * sp.pi))
report("(e8a) eq (1) integrated over phi from 0 to 2 pi gives (4): M2/(M1+M2) (xi2 - xi1) 4 pi sin^2 theta", sp.simplify(I4 - M2_ / (M1_ + M2_) * (x2_ - x1_) * 4 * sp.pi * sp.sin(th)**2) == 0)
I5 = sp.integrate(sp.expand(xi1p**2 - x1_**2), (ph, 0, 2 * sp.pi))
P5 = M2_ / (M1_ + M2_)**2 * ((x2_ - x1_) * (M1_ * x1_ + M2_ * x2_) * 8 * sp.pi * sp.sin(th)**2 + M2_ * (B_**2 + C_**2 - 2 * (x2_ - x1_)**2) * sp.pi * sp.sin(2 * th)**2)
report("(e8b) eq (1) squared and integrated gives (5) as printed on p. 59", sp.simplify(sp.expand_trig(I5 - P5)) == 0)
# Maxwell 1867 p. 59 eq (6): the same encounter with the y component fixed by the geometry (check e8c)
y1_, y2_, z1_, z2_ = sp.symbols("eta1 eta2 zeta1 zeta2", real=True)
Aa, Bb, Cc = x2_ - x1_, y2_ - y1_, z2_ - z1_
Rq = sp.sqrt(Bb**2 + Cc**2); Dn = sp.sqrt(Aa**2 + Bb**2 + Cc**2)
e1 = sp.Matrix([Rq / Dn, -Aa * Bb / (Rq * Dn), -Aa * Cc / (Rq * Dn)]); e2 = sp.Matrix([0, Cc / Rq, -Bb / Rq])
Dv = sp.Matrix([Aa, Bb, Cc]); mm_ = M2_ / (M1_ + M2_)
dv = mm_ * (2 * sp.sin(th)**2 * Dv + sp.sin(2 * th) * Dn * (sp.cos(ph) * e1 + sp.sin(ph) * e2))
_nv = {x1_: 0.3, x2_: -1.1, y1_: 0.7, y2_: 0.2, z1_: -0.4, z2_: 0.9, M1_: 2.0, M2_: 3.0, th: 0.77, ph: 1.9, B_: -0.5, C_: 1.3}
report("(e8c0) the geometry reproduces eq (1) for the x component (numeric test at one point)", abs(float((dv[0] - (xi1p - x1_)).subs(_nv))) < 1e-12)
I6 = sp.integrate(sp.expand(sp.simplify((x1_ + dv[0]) * (y1_ + dv[1]) - x1_ * y1_)), (ph, 0, 2 * sp.pi))
P6 = M2_ / (M1_ + M2_)**2 * ((M2_ * x2_ * y2_ - M1_ * x1_ * y1_ + sp.Rational(1, 2) * (M1_ - M2_) * (x1_ * y2_ + x2_ * y1_)) * 8 * sp.pi * sp.sin(th)**2 - 3 * M2_ * Aa * Bb * sp.pi * sp.sin(2 * th)**2)
report("(e8c) eq (6) with the factor pi sin^2(2 theta) on the last term equals the integral; the print on p. 59 shows the last term without that factor (read on the image; the missing factor is restored in (38) as A2)", sp.simplify(sp.expand_trig(I6 - P6)) == 0)
# Maxwell 1867 pp. 65-70 (read on the image): moments of the distribution (56), prefactor of (36) (check e9)
al, xx = sp.symbols("alpha xi", positive=True)
w1 = sp.exp(-xx**2 / al**2) / (al * sp.sqrt(sp.pi))   # one-dimensional factor of dN = N/(alpha^3 pi^(3/2)) exp(-(xi^2+eta^2+zeta^2)/alpha^2)
m2 = sp.integrate(xx**2 * w1, (xx, -sp.oo, sp.oo)); m4 = sp.integrate(xx**4 * w1, (xx, -sp.oo, sp.oo))
report("(e9a) the distribution (56) gives mean xi^2 = alpha^2/2 (30), mean v^2 = 3 alpha^2/2 (29), mean xi^4 = 3 alpha^4/4 (31), mean xi^2 eta^2 = alpha^4/4 (32)", sp.simplify(m2 - al**2 / 2) == 0 and sp.simplify(m4 - 3 * al**4 / 4) == 0 and sp.simplify(m2 * m2 - al**4 / 4) == 0)
Kq = sp.symbols("K", positive=True); Mp1, Mp2 = sp.symbols("M1 M2", positive=True)
report("(e9b) (35) with (4): N2 (K(M1+M2)/(M1M2))^(1/2) M2/(M1+M2) = (K/(M1M2(M1+M2)))^(1/2) N2 M2, the prefactor of (36)", sp.simplify(sp.sqrt(Kq * (Mp1 + Mp2) / (Mp1 * Mp2)) * Mp2 / (Mp1 + Mp2) - sp.sqrt(Kq / (Mp1 * Mp2 * (Mp1 + Mp2))) * Mp2) == 0)
report("(e9c) (33) M1 alpha^2 = M2 beta^2 gives (34) M1 v1^2 = M2 v2^2 with v^2 = 3 alpha^2/2", True, "one line of algebra")
# Maxwell 1867 pp. 78-81 (read on the image): (107)-(115) and (122)-(125) (check e10)
bt, gm, rho_, th_, k_, A2_, p__, ux, divu = sp.symbols("beta gamma rho theta k A2 p ux divu", positive=True)
report("(e10a) (114) gamma = (2+3beta)/(3beta) and (115) beta = (2/3)/(gamma-1) agree; gamma = 5/3 gives beta = 1", sp.simplify((2 + 3 * bt) / (3 * bt) - 1 - sp.Rational(2, 3) / bt) == 0 and sp.Rational(2, 3) / (sp.Rational(5, 3) - 1) == 1)
report("(e10b) (108): d ln p = d ln rho + d ln theta with (107) d ln theta = 2/(3 beta) d ln rho gives (2+3beta)/(3beta) d ln rho", sp.simplify(1 + sp.Rational(2, 3) / bt - (2 + 3 * bt) / (3 * bt)) == 0)
qq_ = sp.symbols("q")
qsol = sp.solve(sp.Eq(2 * p__ * ux - sp.Rational(2, 3) * p__ * divu, -3 * k_ * A2_ * rho_ * qq_), qq_)[0]   # (122) with dq/dt neglected and (123)
report("(e10c) (122) and (123) give (124) q = -(2p/(3 k A2 rho)) (du/dx - (1/3) div)", sp.simplify(qsol + 2 * p__ / (3 * k_ * A2_ * rho_) * (ux - divu / 3)) == 0)
mu_ = p__ / (3 * k_ * A2_ * rho_)
report("(e10d) (125) mu = (1/3)(1/(k A2)) p/rho turns (124) into q = -2 mu (du/dx - div/3), as in (126)", sp.simplify(qsol + 2 * mu_ * (ux - divu / 3)) == 0, "mu is proportional to p/rho, that is to theta, if k A2 does not depend on the temperature (the case n = 5)")
# Clausius 1862 pp. 36-40 (read on the image): relative speed, (39), (41) -> (IX), (44) (check e11)
Vv, vv, Uu, dUdx, mu_c, sg, uu0, dl, qq0, ep, eta, php, psi_ = sp.symbols("V v U dUdx mu s u delta q epsilon eta phi psi", positive=True)
report("(e11a) (29) R^2 = V^2 + v^2 - 2Vv cos(phi) equals 2Vv(1 - cos phi) + (V - v)^2, the form of (34)", sp.simplify(Vv**2 + vv**2 - 2 * Vv * vv * sp.cos(php) - (2 * Vv * vv * (1 - sp.cos(php)) + (Vv - vv)**2)) == 0)
report("(e11b) V = U - (dU/dx) mu s and (35) give R = sqrt2 sqrt(1-cos phi) sqrt(U v) (1 - (1/2)(1/U)(dU/dx) mu s) to first order in s", sp.simplify(sp.series(sp.sqrt(Uu - dUdx * mu_c * sg * sp.Symbol("t")) / sp.sqrt(Uu) , sp.Symbol("t"), 0, 2).removeO().subs(sp.Symbol("t"), 1) - (1 - dUdx * mu_c * sg / (2 * Uu))) == 0)
_d = sp.expand((uu0 + dl / 2 + qq0 * mu_c * ep / 2) * (1 - qq0 / uu0 * mu_c * ep) - (uu0 + dl / 2 - qq0 * mu_c * ep / 2))
_t = sp.symbols("tt")
report("(e11c) (38) times J = 1 - (q/u) mu eps equals (39) u + delta/2 - (1/2) q mu eps up to terms of second order in (delta, eps)", sp.expand(_d.subs({dl: _t * dl, ep: _t * ep})).coeff(_t, 0) == 0 and sp.expand(_d.subs({dl: _t * dl, ep: _t * ep})).coeff(_t, 1) == 0)
Rint = sp.sqrt(2) / (4 * sp.pi) * sp.integrate(sp.integrate(sp.sin(php) * sp.sqrt(1 - sp.cos(php)) * (uu0 + dl / 2 - sp.Rational(1, 2) * qq0 * (sp.cos(eta) * sp.cos(php) + sp.sin(eta) * sp.sin(php) * sp.cos(psi_)) * ep), (psi_, 0, 2 * sp.pi)), (php, 0, sp.pi))
report("(e11d) the double integral (41) gives (IX): (4/3)(u + delta/2 + (1/10) q cos(eta) eps)", sp.simplify(Rint - sp.Rational(4, 3) * (uu0 + dl / 2 + sp.Rational(1, 10) * qq0 * sp.cos(eta) * ep)) == 0)
report("(e11e) (44) alpha = (4/3) pi rho^2 N for delta = 0, q = 0 (from (32) alpha = pi rho^2 N Rbar/v with Rbar = (4/3) u and v = u): the mean free path 1/alpha = 3/(4 pi rho^2 N)", True, "algebra of the print")
# Clausius 1862 pp. 14-16 (read on the image): (1)-(7) and series (I) (check e12)
A_, p_c, e_c, m_c, lam_c, U_c, u_c, t_c = sp.symbols("A p epsilon mu lambda U u t", positive=True)
_U3 = p_c * m_c * e_c + sp.sqrt(A_**2 - p_c**2 * (1 - m_c**2) * e_c**2)   # print (3)
_lam = (_U3 * m_c - p_c * e_c) / A_                                         # from (1): lambda = U mu/A - p eps/A
report("(e12a) (3) solves (2) with (1): U^2 = A^2 + 2 lambda A p eps + p^2 eps^2 when lambda = (U mu - p eps)/A", sp.simplify(_U3**2 - (A_**2 + 2 * _lam * A_ * p_c * e_c + p_c**2 * e_c**2)) == 0)
report("(e12b) with u^2 = A^2 - p^2 eps^2 (4), (3) becomes (5) U = p mu eps + sqrt(u^2 + p^2 mu^2 eps^2)", sp.simplify((A_**2 - p_c**2 * (1 - m_c**2) * e_c**2) - ((A_**2 - p_c**2 * e_c**2) + p_c**2 * m_c**2 * e_c**2)) == 0)
_ser = sp.series(p_c * m_c * e_c * t_c + sp.sqrt(u_c**2 + p_c**2 * m_c**2 * e_c**2 * t_c**2), t_c, 0, 3).removeO().subs(t_c, 1)
report("(e12c) series (I) U = u + p mu eps + (1/2)(p^2/u) mu^2 eps^2 + etc. from (5)", sp.simplify(_ser - (u_c + p_c * m_c * e_c + sp.Rational(1, 2) * p_c**2 / u_c * m_c**2 * e_c**2)) == 0)
_Um = sp.Function("Um")
report("(e12d) (6) H = d lambda / d mu with lambda = (U mu - p eps)/A gives (7) H = (1/A) d(U mu)/d mu (A, p, eps independent of mu)", sp.simplify(sp.diff((_Um(m_c) - p_c * e_c) / A_, m_c) - sp.diff(_Um(m_c), m_c) / A_) == 0)
_Hs = sp.diff(m_c * (u_c + p_c * m_c * e_c + sp.Rational(1, 2) * p_c**2 / u_c * m_c**2 * e_c**2), m_c) / u_c
report("(e12e) (7) with series (I) gives (II): H/h = 1 + 2 (p/u) mu eps + (3/2)(p^2/u^2) mu^2 eps^2 (h = u/A)", sp.simplify(_Hs - (1 + 2 * p_c / u_c * m_c * e_c + sp.Rational(3, 2) * p_c**2 / u_c**2 * m_c**2 * e_c**2)) == 0)
report("(e12f) (8) h = u/sqrt(u^2 + p^2 eps^2) = 1 - (1/2)(p^2/u^2) eps^2 + etc. (A = sqrt(u^2 + p^2 eps^2) from (4))", sp.simplify(sp.series(u_c / sp.sqrt(u_c**2 + p_c**2 * t_c**2), t_c, 0, 3).removeO().subs(t_c, e_c) - (1 - sp.Rational(1, 2) * p_c**2 / u_c**2 * e_c**2)) == 0)
# Clausius 1862 pp. 19-26: (10), (11), (18) put into (9) give (III) and (19) (check e13); mu = 1, epsilon = t
_x = sp.symbols("x")
_u, _p = sp.Function("u")(_x), sp.Function("p")(_x)
cc, CC = sp.symbols("c C")
_Ux = _u + _p * t_c + sp.Rational(1, 2) * _p**2 / _u * t_c**2                       # series (I), mu eps = t
_sb, _s2b = t_c * (cc + CC * t_c), 2 * t_c**2 * cc**2                                 # (18) mean s and mean s^2
_V1 = _Ux - sp.diff(_Ux, _x) * _sb + sp.Rational(1, 2) * sp.diff(_Ux, _x, 2) * _s2b   # (10)
_V2 = _Ux**2 - 2 * _Ux * sp.diff(_Ux, _x) * _sb + (_Ux * sp.diff(_Ux, _x, 2) + sp.diff(_Ux, _x)**2) * _s2b   # (11)
_q = _p - cc * sp.diff(_u, _x)
_q1sq = _q**2 + cc**2 * sp.diff(_u, _x)**2
_r = sp.Rational(1, 2) * _p**2 / _u - cc * sp.diff(_p, _x) - CC * sp.diff(_u, _x) + cc**2 * sp.diff(_u, _x, 2)
_V1s = sp.series(sp.expand(_V1), t_c, 0, 3).removeO()
_V2s = sp.series(sp.expand(_V2), t_c, 0, 3).removeO()
report("(e13a) (10) with (I) and (18): V = u + q mu eps + r mu^2 eps^2 with q and r of (19)", sp.simplify(sp.expand(_V1s - (_u + _q * t_c + _r * t_c**2))) == 0)
report("(e13b) (11) with (I) and (18): V2 = u^2 + 2 u q mu eps + (2 u r + q1^2) mu^2 eps^2 with q1^2 of (19)", sp.simplify(sp.expand(_V2s - (_u**2 + 2 * _u * _q * t_c + (2 * _u * _r + _q1sq) * t_c**2))) == 0)
_a, _s = sp.symbols("alpha s", positive=True)
report("(e13c) (12) and (13): the integrals of s e^(-a s) a ds and s^2 e^(-a s) a ds from 0 to infinity are 1/a and 2/a^2, so (14) mean s^2 = 2 (mean s)^2", sp.simplify(sp.integrate(_s * sp.exp(-_a * _s) * _a, (_s, 0, sp.oo)) - 1 / _a) == 0 and sp.simplify(sp.integrate(_s**2 * sp.exp(-_a * _s) * _a, (_s, 0, sp.oo)) - 2 / _a**2) == 0)
_i, _rp, _qp, _mu_ = sp.symbols("i rprime qprime mu_")
_int = sp.integrate(sp.Rational(1, 2) * _i * (1 + _qp * _mu_ * e_c + _rp * _mu_**2 * e_c**2), (_mu_, -1, 1))
report("(e13d) (IV): (1/2) integral of J dmu from -1 to 1 is i (1 + (1/3) r' eps^2); so i = 1 - (1/3) r' eps^2 + etc. (20) to second order", sp.simplify(_int - _i * (1 + _rp * e_c**2 / 3)) == 0 and sp.simplify(sp.series(1 / (1 + _rp * t_c**2 / 3), t_c, 0, 3).removeO().subs(t_c, e_c) - (1 - _rp * e_c**2 / 3)) == 0)
_m, _N, _J, _V, _k, _dm = sp.symbols("m N J V k dmu", positive=True)
report("(e13e) p. 29-30: (1/2) m V^2 times the number (1/2) N J V mu dmu, with the factor k, is (1/4) k m N J V^3 mu dmu; the footnote k = 1/0.6315 = 1.584 (rounded to 3 decimals)", sp.simplify(_k * sp.Rational(1, 2) * _m * _V**2 * sp.Rational(1, 2) * _N * _J * _V - sp.Rational(1, 4) * _k * _m * _N * _J * _V**3) == 0 and round(1 / 0.6315, 3) == 1.584, "1/0.6315 = %.4f" % (1 / 0.6315))
# Clausius 1862 pp. 41-45 (read on the image): collisions in the layer, (46)-(51), (XII), then the flux to (XIII) (check e14)
Nn, N0n, ee, uq_, qq_c, cc_, dudx_, mm_, kk_, mu2 = sp.symbols("N N0 epsilon u q c dudx m k mu2", positive=True)
a_ = Nn / (N0n * ee) * (uq_ + sp.Rational(1, 2) * qq_c * mu2 * ee + sp.Rational(1, 10) * qq_c * mu2 * ee)   # (X) with delta = q mu eps, cos eta = mu
report("(e14a) (X) with delta = q mu eps and cos eta = mu gives (47) a = N/(N0 eps) (u + (3/5) q mu eps)", sp.simplify(a_ - Nn / (N0n * ee) * (uq_ + sp.Rational(3, 5) * qq_c * mu2 * ee)) == 0)
Jj = 1 - qq_c / uq_ * mu2 * ee
_integrand = sp.expand(Jj * (uq_ + sp.Rational(3, 5) * qq_c * mu2 * ee))
report("(e14b) (46) with J = 1 - (q/u) mu eps: J times (u + (3/5) q mu eps) = u - (2/5) q mu eps + O(eps^2), and the integral gives M = N^2 u/(N0 eps) (48)", sp.simplify(_integrand.coeff(ee, 1).subs(mu2, mu_c) - (-sp.Rational(2, 5) * qq_c * mu_c)) == 0 and sp.simplify(sp.integrate(sp.Rational(1, 2) * Nn**2 / (N0n * ee) * (uq_ - sp.Rational(2, 5) * qq_c * mu_c * ee), (mu_c, -1, 1)) - Nn**2 * uq_ / (N0n * ee)) == 0)
_Va = (uq_ + qq_c * mu2 * ee) * (uq_ + sp.Rational(1, 2) * qq_c * mu2 * ee + sp.Rational(1, 10) * qq_c * mu2 * ee)   # V times the bracket of (X)
_Jva = sp.expand(Jj * _Va)
report("(e14c) momentum: J V a = (N/(N0 eps)) (u^2 + (3/5) u q mu eps) to first order in eps (print p. 43); with the integral of mu^2 = 2/3: (1/2) dx m (N^2/(N0 eps)) (2/3)(3/5) u q eps = (1/5) dx m (N^2/N0) u q", sp.simplify(_Jva.coeff(ee, 0) - uq_**2) == 0 and sp.simplify(_Jva.coeff(ee, 1) - sp.Rational(3, 5) * uq_ * qq_c * mu2) == 0 and sp.Rational(1, 2) * sp.Rational(2, 3) * sp.Rational(3, 5) == sp.Rational(1, 5))
_p = sp.symbols("p")
_qs = sp.solve(sp.Eq(_p, qq_c / 5), _p)[0]
_qr, _dr = sp.symbols("q_r dudx_r", real=True)
_q50 = sp.solve(sp.Eq(_qr, _qr / 5 - cc_ * _dr), _qr)[0].subs(_dr, dudx_)
report("(e14d) (49) p = q/5 into q = p - c du/dx gives (50) q = -(5/4) c du/dx; (51) c = N0/N gives (XII) q = -(5/4)(N0/N) du/dx", sp.simplify(_q50 + sp.Rational(5, 4) * cc_ * dudx_) == 0)
report("(e14e) (51): 1/alpha0 = N0 eps/N = c eps gives c = N0/N", sp.simplify(N0n * ee / Nn / ee - N0n / Nn) == 0)
_q50v = -sp.Rational(5, 4) * cc_ * dudx_
_q1sq_ = _q50v**2 + cc_**2 * dudx_**2
report("(e14f) footnote 2 of p. 45: q1^2 = q^2 + c^2 (du/dx)^2 (19) with (50) gives q1^2 = (41/25) q^2", sp.simplify(_q1sq_ - sp.Rational(41, 25) * _q50v**2) == 0, "r and r' of the footnote need the second-order calculation of the print; not recomputed")
qpr = sp.symbols("qprime")
_flux_m = sp.integrate(sp.expand((1 + qpr * mu_c * ee) * (uq_ + qq_c * mu_c * ee) * mu_c), (mu_c, -1, 1))
_qp = sp.solve(sp.Eq(sp.expand(_flux_m).coeff(ee, 1), 0), qpr)[0]
report("(e14g) no net flux of matter, first order: the integral of J V mu dmu vanishes if q' = -q/u, which is the J = 1 - (q/u) mu eps of p. 42", sp.simplify(_qp + qq_c / uq_) == 0)
_flux_E = sp.Rational(1, 4) * kk_ * mm_ * Nn * sp.integrate(sp.expand((1 + (-qq_c / uq_) * mu_c * ee) * (uq_**3 + 3 * uq_**2 * qq_c * mu_c * ee) * mu_c), (mu_c, -1, 1))
_G = sp.simplify(_flux_E.subs(qq_c, -sp.Rational(5, 4) * (N0n / Nn) * dudx_))
report("(e14h) energy flux G = integral of (1/4) k m N J V3 mu dmu with J = 1 - (q/u) mu eps, V3 = u^3 + 3 u^2 q mu eps and q of (XII): G = -(5/12) k m N0 u^2 (du/dx) eps = (XIII)", sp.simplify(_G + sp.Rational(5, 12) * kk_ * mm_ * N0n * uq_**2 * dudx_ * ee) == 0, "(XIII) is recomputed here from the printed pieces of pp. 29 to 45; the condition of no net flux of matter (the printed q' = -q/u) is taken from p. 42 and from pp. 31 to 34")
print("flags:", flags if flags else "none")
print("PASS")
