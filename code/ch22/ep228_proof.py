"""ep228_proof.py: the paper of 1867 (ch22/ep228.md): the proof of the law by the rotation of the relative velocity (R8), the volume element,
the moments, the relaxation time, the exponent of the temperature for a force r^-n (R9), the table of p. 61 and its quadratures,
the diffusion numbers, the conduction coefficient (149) from (147), the numbers of p. 88. Prints PASS on the last line.
Run from ROOT: python -X utf8 -I code/ch22/ep228_proof.py   (sympy, mpmath)"""
import datetime as dt
import math
import random
import sympy as sp
import mpmath as mp

N_ = 0
FLAGS = []


def ok(c, m=""):
    global N_
    N_ += 1
    if not c:
        import sys
        raise SystemExit("FAIL line %d: %s" % (sys._getframe(1).f_lineno, m))


D = dt.date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
ok(WD[D(1866, 5, 16).weekday()] == "Wed" and WD[D(1866, 5, 31).weekday()] == "Thu" and WD[D(1862, 4, 21).weekday()] == "Mon")
ok((D(1866, 5, 31) - D(1866, 5, 16)).days == 15 and (D(1866, 5, 31) - D(1862, 4, 21)).days == 1501)

# ================= R8: the proof of the law (pp. 62 to 64) =================
M1, M2 = sp.symbols("M1 M2", positive=True)
a1, a2, a3, b1, b2, b3, phi, c = sp.symbols("a1 a2 a3 b1 b2 b3 phi c", real=True)
Mt = M1 + M2
av = sp.Matrix([a1, a2, a3]); bv = sp.Matrix([b1, b2, b3])
v = (M1 * av + M2 * bv) / Mt                       # velocity of the centre of gravity: does not change in the encounter
r = av - bv                                         # relative velocity: turned, not changed in size
Rz = sp.Matrix([[sp.cos(phi), -sp.sin(phi), 0], [sp.sin(phi), sp.cos(phi), 0], [0, 0, 1]])
ap = v + (M2 / Mt) * Rz * r                         # velocities after the encounter
bp = v - (M1 / Mt) * Rz * r
s_, t_ = sp.symbols("s_ t_", positive=True)
h1 = sp.Function("h1"); h2 = sp.Function("h2")      # h1(s) = ln f1 as a function of s = a^2; h2(t) = ln f2 as a function of t = b^2
sp_ = (ap.T * ap)[0]; tp_ = (bp.T * bp)[0]
# energy and momentum are kept
ok(sp.simplify(M1 * sp_ + M2 * tp_ - M1 * (av.T * av)[0] - M2 * (bv.T * bv)[0]) == 0)
ok(sp.simplify(M1 * ap + M2 * bp - M1 * av - M2 * bv) == sp.zeros(3, 1))
# derivative of s' and t' with respect to the angle at phi = 0
ds = sp.simplify(sp.diff(sp_, phi).subs(phi, 0)); dtt = sp.simplify(sp.diff(tp_, phi).subs(phi, 0))
cross_z = a1 * b2 - a2 * b1
ok(sp.simplify(ds - 2 * M2 / Mt * cross_z) == 0)    # ds/dphi = (2 M2/M) (a x b)_z
ok(sp.simplify(dtt + 2 * M1 / Mt * cross_z) == 0)   # dt/dphi = -(2 M1/M) (a x b)_z
# so d/dphi [h1(s') + h2(t')] = (2/M) (M2 h1'(s) - M1 h2'(t)) (a x b)_z : zero for every non-parallel pair only if M2 h1' = M1 h2'
# the solution: h1' = -c M1, h2' = -c M2 (c constant): then M2 h1' - M1 h2' = -c M1 M2 + c M1 M2 = 0
ok(sp.simplify(M2 * (-c * M1) - M1 * (-c * M2)) == 0)
# finite check with random rotations about a random axis: f1 = C1 exp(-c M1 a^2), f2 = C2 exp(-c M2 b^2): g1(a) + g2(b) kept
random.seed(1)


def rot(axis, ang):
    n = math.sqrt(sum(x * x for x in axis)); x, y, z = [q / n for q in axis]
    ca, sa = math.cos(ang), math.sin(ang)
    return [[ca + x * x * (1 - ca), x * y * (1 - ca) - z * sa, x * z * (1 - ca) + y * sa],
            [y * x * (1 - ca) + z * sa, ca + y * y * (1 - ca), y * z * (1 - ca) - x * sa],
            [z * x * (1 - ca) - y * sa, z * y * (1 - ca) + x * sa, ca + z * z * (1 - ca)]]


def mv(R, u): return [sum(R[i][j] * u[j] for j in range(3)) for i in range(3)]


def dot(u, w): return sum(x * y for x, y in zip(u, w))


for _ in range(200):
    m1, m2, cc = random.uniform(.5, 5), random.uniform(.5, 5), random.uniform(.1, 2)
    A = [random.uniform(-3, 3) for _ in range(3)]; B = [random.uniform(-3, 3) for _ in range(3)]
    R = rot([random.uniform(-1, 1) for _ in range(3)], random.uniform(0, 6.28))
    vv = [(m1 * x + m2 * y) / (m1 + m2) for x, y in zip(A, B)]; rr = [x - y for x, y in zip(A, B)]; Rr = mv(R, rr)
    A2 = [x + m2 / (m1 + m2) * y for x, y in zip(vv, Rr)]; B2 = [x - m1 / (m1 + m2) * y for x, y in zip(vv, Rr)]
    g = lambda P, Q: -cc * (m1 * dot(P, P) + m2 * dot(Q, Q))
    ok(abs(g(A, B) - g(A2, B2)) < 1e-9)
# and the exponential with M1 alpha^2 != M2 beta^2 is not kept: g1 = -x a^2, g2 = -y b^2 with x*M2 != y*M1
m1, m2 = 1.0, 2.0
A = [1.0, 0.5, -0.3]; B = [-0.4, 1.1, 0.8]
R = rot([0.3, 0.5, 0.8], 1.1)
vv = [(m1 * x + m2 * y) / (m1 + m2) for x, y in zip(A, B)]; Rr = mv(R, [x - y for x, y in zip(A, B)])
A2 = [x + m2 / (m1 + m2) * y for x, y in zip(vv, Rr)]; B2 = [x - m1 / (m1 + m2) * y for x, y in zip(vv, Rr)]
gbad = lambda P, Q: -(1.0 * dot(P, P) + 1.0 * dot(Q, Q))                    # x = y = 1, M1 = 1, M2 = 2: M1 beta^2 ... not equal
ok(abs(gbad(A, B) - gbad(A2, B2)) > 1e-3)
# the print's relation (25): M1 alpha^2 = M2 beta^2 with alpha^2 = 1/(c M1), beta^2 = 1/(c M2)
al2 = 1 / (c * M1); be2 = 1 / (c * M2)
ok(sp.simplify(M1 * al2 - M2 * be2) == 0)

# the volume element of the four line ends: the map (a, b) -> (a', b') for a fixed rotation has determinant 1 (G-R8-1)
a_ = sp.Matrix(sp.symbols("x1:4")); b_ = sp.Matrix(sp.symbols("y1:4"))
Rn = sp.Matrix(rot([0.3, 0.5, 0.8], 1.1)).applyfunc(sp.nsimplify)
Rn = sp.Matrix(rot([0.3, 0.5, 0.8], 1.1))
J = sp.Matrix.vstack(sp.Matrix.hstack(M1 / Mt * sp.eye(3) + M2 / Mt * Rn, M2 / Mt * sp.eye(3) - M2 / Mt * Rn),
                     sp.Matrix.hstack(M1 / Mt * sp.eye(3) - M1 / Mt * Rn, M2 / Mt * sp.eye(3) + M1 / Mt * Rn))
Jn = J.subs({M1: 1.7, M2: 0.6})
ok(abs(float(Jn.det()) - 1.0) < 1e-9, float(Jn.det()))
# the reverse encounter has the same relative speed and the same b and theta (orbit symmetric about the line of apses): F = F' (G-R8-2): not computed, named in the text

# moments of the law (26), (28) to (32)
al = sp.symbols("alpha", positive=True)
xi, eta, zeta = sp.symbols("xi eta zeta", real=True)
w = sp.exp(-(xi ** 2 + eta ** 2 + zeta ** 2) / al ** 2) / (al ** 3 * sp.pi ** sp.Rational(3, 2))
I1 = lambda e: sp.simplify(sp.integrate(sp.integrate(sp.integrate(e * w, (xi, -sp.oo, sp.oo)), (eta, -sp.oo, sp.oo)), (zeta, -sp.oo, sp.oo)))
ok(I1(1) == 1)
ok(sp.simplify(I1(xi ** 2) - al ** 2 / 2) == 0)
ok(sp.simplify(I1(xi ** 4) - 3 * al ** 4 / 4) == 0)
ok(sp.simplify(I1(xi ** 2 * eta ** 2) - al ** 4 / 4) == 0)
ok(sp.simplify(I1(xi ** 2 + eta ** 2 + zeta ** 2) - sp.Rational(3, 2) * al ** 2) == 0)
vr = sp.symbols("vr", positive=True)
ok(sp.simplify(sp.integrate(vr * 4 * sp.pi * vr ** 2 * sp.exp(-vr ** 2 / al ** 2) / (al ** 3 * sp.pi ** sp.Rational(3, 2)), (vr, 0, sp.oo)) - 2 * al / sp.sqrt(sp.pi)) == 0)   # (28)
ok(sp.simplify(I1(xi ** 4) - 3 * I1(xi ** 2) ** 2) == 0)        # (144): mean xi^4 = 3 (mean xi^2)^2 = 3 p^2 / rho^2 with p = rho mean xi^2
ok(sp.simplify(I1(xi ** 2 * eta ** 2) - I1(xi ** 2) ** 2) == 0)  # (145)
# equal living force of the two systems: (3/2) M1 alpha^2 = (3/2) M2 beta^2
ok(sp.simplify(sp.Rational(3, 2) * M1 * al2 - sp.Rational(3, 2) * M2 * be2) == 0)

# equal volumes (pp. 54, 77 to 78): p_i = rho_i mean xi^2 = N_i M_i alpha_i^2 / 2; with M1 alpha1^2 = M2 alpha2^2 equal pressures give N1 = N2
N1s, N2s = sp.symbols("N1s N2s", positive=True)
pr1 = N1s * M1 * al2 / 2; pr2 = N2s * M2 * be2 / 2
ok(sp.simplify(pr1 / pr2 - N1s / N2s) == 0)

# the box of p. 53: p_x proportional to 1/(a b c) times 1/a^2 (the speed along x goes as 1/a); rigidity p and cubical elasticity 5p/3 (p. 82)
la, lb, lc, e_ = sp.symbols("la lb lc e", real=True)
lnp = -3 * la - lb - lc                                               # ln p_x = const - 3 ln a - ln b - ln c
ok(sp.simplify(lnp.subs({la: e_, lb: -e_, lc: 0}) + 2 * e_) == 0)     # volume kept: dp_x/p = -2 e (longitudinal coefficient 2p); dp_y/p = +2 e: p_x - p_y = -4 p e, rigidity p
ok(sp.simplify(lnp.subs({la: e_, lb: e_, lc: e_}) + 5 * e_) == 0)     # uniform: dp/p = -5 e for dV/V = 3 e: cubical elasticity 5p/3
ok(sp.Rational(5, 3) == sp.Rational(2 + 3, 3))                         # = gamma of (114) for beta = 1: gamma = (2 + 3 beta)/(3 beta)

# ================= relaxation (pp. 52 to 53, 82 to 83) =================
tt, E_, T_, Sdot, F0, Fc = sp.symbols("t E T Sdot F0 Fc", positive=True)
Ff = sp.Function("F")
sol = sp.dsolve(sp.Eq(Ff(tt).diff(tt), E_ * Sdot - Ff(tt) / T_), Ff(tt))
Fsol = sol.rhs
ok(sp.simplify(Fsol.subs(sp.Symbol("C1"), 0) - E_ * T_ * Sdot) == 0)                        # F -> E T dS/dt
ok(sp.simplify(sp.limit(Fsol.subs(sp.Symbol("C1"), 1), tt, sp.oo) - E_ * T_ * Sdot) == 0)
mu_, p_ = 0.0936, 477360000.0
Tn = mu_ / p_
ok(abs(1 / Tn - 5.1e9) < 1.0 and abs((1 / Tn) / 5099100000 - 1) < 1.8e-4 + 1e-5, 1 / Tn)    # printed 1/5 099 100 000
grain, foot, lbf_ft2 = 6.479891e-5, 0.3048, 47.88026
unit_pa = grain * foot / foot ** 2                                                          # (grain ft/s^2) per ft^2, in pascal
p_pa = p_ * unit_pa
ok(abs(p_pa - 101484) < 5, p_pa)
ok(abs(p_pa / 101325 - 1.0016) < 5e-4 and abs(p_pa / (30 * 3386.389) - 0.9989) < 5e-4)
mu_si = mu_ * grain / foot
ok(abs(mu_si - 1.9899e-5) < 2e-9, mu_si)
ok(abs(0.007802 * 12 - 0.093624) < 1e-9)

# ================= exponent of the temperature (p. 60, p. 83) =================
n, s = sp.symbols("n s", positive=True)
Vexp = (n - 5) / (n - 1)                                       # exponent of V in V b db
ok(Vexp.subs(n, 5) == 0)
ok(sp.simplify(-4 / (n - 1) + 1 - Vexp) == 0)                   # b db ~ V^(-4/(n-1)), times V
# 1/T proportional to rho times the mean of V^((n-5)/(n-1)), V proportional to sqrt(theta): 1/T ~ rho theta^((n-5)/(2(n-1)))
# mu = p T, p ~ rho theta: mu ~ theta^(1 - (n-5)/(2(n-1)))
ex = sp.simplify(1 - (n - 5) / (2 * (n - 1)))
ok(sp.simplify(ex - (n + 3) / (2 * (n - 1))) == 0)
ok(ex.subs(n, 5) == 1 and sp.limit(ex, n, sp.oo) == sp.Rational(1, 2) and ex.subs(n, 3) == sp.Rational(3, 2) and ex.subs(n, 7) == sp.Rational(5, 6))
nfun = sp.solve(sp.Eq((n + 3) / (2 * (n - 1)), s), n)[0]
ok(sp.simplify(nfun - (2 * s + 3) / (2 * s - 1)) == 0)
ok(sp.diff(nfun, s).subs(s, 1) == -8)
s_est = math.log(1.2624) / math.log(646 / 512)               # the viscosity ratio and the temperature ratio of episode 22.6
ok(abs(s_est - 1.0023) < 0.0001, s_est)
n_est = (2 * s_est + 3) / (2 * s_est - 1)
ok(abs(n_est - 4.98) < 0.01, n_est)
ds_1pc = math.log(1.01) / math.log(646 / 512)
ok(abs(ds_1pc - 0.0428) < 0.0005 and abs(8 * ds_1pc - 0.343) < 0.005)
ok(abs(math.log(646 / 512) - 0.2324) < 1e-3)

# ================= the table of p. 61 (n = 5) =================
mp.mp.dps = 30
printed = [  # phi deg, b, apse, theta (deg, min), col1, col2
    (5, 2381, 2391, (0, 31), .00270, .01079), (10, 1658, 1684, (1, 53), .01464, .03689), (15, 1316, 1366, (4, 47), .02781, .11048),
    (20, 1092, 1172, (8, 45), .05601, .21885), (25, 916, 1036, (14, 15), .10325, .38799), (30, 760, 931, (21, 42), .18228, .62942),
    (35, 603, 845, (31, 59), .31772, .71433), (40, 420, 772, (47, 20), .55749, 1.02427), (41, 374, 758, (51, 32), .62515, .96763),
    (42, 324, 745, (56, 26), .70197, .85838), (43, 264, 732, (62, 22), .78872, .67868), (44, 187, 719, (70, 18), .88745, .40338),
    (44.5, 132, 713, (76, 1), .94190, .21999), (45, 0, 707, (90, 0), 1.00000, 0.0)]


def theta_of(ph):                                             # eq. (14): pi/2 - theta = sqrt(cos 2phi) K(sin phi)
    ph = mp.radians(ph)
    return mp.pi / 2 - mp.sqrt(mp.cos(2 * ph)) * mp.ellipk(mp.sin(ph) ** 2)


# eq. (9) by quadrature equals eq. (14) at phi = 20 degrees
ph = mp.radians(20); alpha = (2 * mp.cot(2 * ph) ** 2) ** mp.mpf(0.25)
xp = mp.sqrt(1 - mp.tan(ph) ** 2)
ok(abs(1 - xp ** 2 - xp ** 4 / (2 * alpha ** 4)) < 1e-20)                       # x' = sqrt(1 - tan^2 phi) is the root of (11) for n = 5
I9 = mp.quad(lambda x: 1 / mp.sqrt(1 - x ** 2 - (x / alpha) ** 4 / 2), [0, xp])
ok(abs(I9 - (mp.pi / 2 - theta_of(20))) < 1e-15)
ok(abs(alpha ** 4 - 2 * mp.cot(2 * ph) ** 2) < 1e-20)
rows = []
bad = []
for (phd, bp_, apse_p, (dg, mi), c1p, c2p) in printed:
    th = theta_of(phd); phr = mp.radians(phd)
    th_deg = mp.degrees(th)
    if phd == 45:
        c1 = mp.mpf(1); c2 = mp.mpf(0); b_calc = 0; ap_calc = 1000 / mp.sqrt(2)
    else:
        c1 = mp.sin(th) ** 2 / mp.sin(2 * phr) ** 2; c2 = mp.sin(2 * th) ** 2 / mp.sin(2 * phr) ** 2
        b_calc = 1000 * mp.sqrt(mp.cot(2 * phr)); ap_calc = b_calc / mp.sqrt(1 - mp.tan(phr) ** 2)
    ok(abs(b_calc - bp_) < 1.0 and abs(ap_calc - apse_p) < 1.0, (phd, b_calc, ap_calc))     # columns b and apse: b = 1000 sqrt(cot 2phi), apse = b / x'
    dth = abs(float(th_deg) - (dg + mi / 60)) * 60                                        # difference in arc minutes
    rows.append((phd, float(th_deg), dth, float(c1), c1p, float(c2), c2p))
    if dth > 1.0 or abs(float(c1) - c1p) > 2e-3 or abs(float(c2) - c2p) > 2e-3:
        bad.append(phd)
ok(bad == [10, 35], bad)                                                                  # the rows that differ: phi = 10 and phi = 35 degrees
r10 = [r for r in rows if r[0] == 10][0]; r35 = [r for r in rows if r[0] == 35][0]
ok(abs(r10[1] - 2.08695) < 5e-4 and abs(r10[3] - .011337) < 2e-6 and abs(r10[5] - .045287) < 2e-6, r10)
ok(abs(r35[5] - .91452) < 2e-5, r35)
ok(max(r[2] for r in rows if r[0] not in (10, 35)) < 0.6, max(r[2] for r in rows if r[0] not in (10, 35)))
# quadratures: A1 = 4 sqrt2 pi int col1 dphi, A2 = sqrt2 pi int col2 dphi (from alpha d alpha = - sqrt2 dphi / sin^2 2phi, alpha^2 = sqrt2 cot 2phi)
al2f = lambda x: mp.sqrt(2) * mp.cot(2 * x)
ok(abs(mp.diff(al2f, 0.3) + 2 * mp.sqrt(2) / mp.sin(0.6) ** 2) < 1e-15)


def col1(x): th = mp.pi / 2 - mp.sqrt(mp.cos(2 * x)) * mp.ellipk(mp.sin(x) ** 2); return mp.sin(th) ** 2 / mp.sin(2 * x) ** 2
def col2(x): th = mp.pi / 2 - mp.sqrt(mp.cos(2 * x)) * mp.ellipk(mp.sin(x) ** 2); return mp.sin(2 * th) ** 2 / mp.sin(2 * x) ** 2


pts = [mp.mpf('1e-6'), mp.pi / 16, mp.pi / 8, 3 * mp.pi / 16, mp.pi / 4 - mp.mpf('1e-12')]
A1 = 4 * mp.sqrt(2) * mp.pi * mp.quad(col1, pts); A2 = mp.sqrt(2) * mp.pi * mp.quad(col2, pts)
ok(abs(A1 - 2.6511) < 6e-4 and abs(A2 - 1.3703) < 6e-4, (A1, A2))
ok(abs(float(A1) / 2.6595 - 1 + 0.0032) < 1e-4 and abs(float(A2) / 1.3682 - 1 - 0.0015) < 1e-4)          # -0.32 and +0.15 per cent
# the quadrature of the printed columns (trapezoid on the printed rows, as the print could have done): A2 with the cell .71433 and with .91452
import bisect
ph_list = [p[0] for p in printed]
c1_print = [p[4] for p in printed]; c2_print = [p[5] for p in printed]
c2_fix = [x if p != 35 else .91452 for x, p in zip(c2_print, ph_list)]
def trap(xs, ys):
    return sum((xs[i + 1] - xs[i]) * (ys[i] + ys[i + 1]) / 2 for i in range(len(xs) - 1))
xs_rad = [0.0] + [math.radians(p) for p in ph_list]
A2_print = math.sqrt(2) * math.pi * trap(xs_rad, [0.0] + c2_print)
A2_fixed = math.sqrt(2) * math.pi * trap(xs_rad, [0.0] + c2_fix)
ok(A2_print < 1.30 and 1.34 < A2_fixed < 1.39 and abs(A2_fixed - 1.3682) < abs(A2_print - 1.3682), (A2_print, A2_fixed))

ok(abs(((273 + 100) / 273) ** 0.5 - 1.1688) < 1e-3 and abs((273 + 100) / 273 - 1.3663) < 1e-3)     # conduction from 0 to 100 C: Clausius sqrt(T), Maxwell 1867 T
ok(abs(1.3663 / 1.1688 - 1.169) < 2e-3)

# ================= diffusion (pp. 73 to 76) =================
a_in = 0.57 / 0.0254
Dd = math.log(10) / (10 * math.pi ** 2) * a_in ** 2 / 500
ok(abs(Dd - 0.0235) < 5e-5, Dd)
ok(abs(0.0235 / 0.00682 - 3.446) < 0.01 and abs(.4434 / .4321 - 1.0262) < 1e-3)
ok(abs(1e-4 / (0.0936 / 477360000) - 510000) < 1500)                       # T against the period of a note of 10 000 vibrations per second


def far_end(tmul, K=3000):                                    # closed tube, heavy gas first in the tenth next to x = 0, value at x = a; x = pi^2 D t/a^2 = (ln10/10) t/T
    x = math.log(10) / 10 * tmul
    return 0.1 + sum(2 / (k * math.pi) * math.sin(k * math.pi / 10) * (-1) ** k * math.exp(-k * k * x) for k in range(1, K))


ok(far_end(0.0) < 1e-3 and abs(far_end(60.0) - 0.1) < 1e-6)
ok(far_end(1) < 1e-4 and abs(far_end(12) - 0.0876) < 1e-3)                     # against the printed .01193 and .08845
ok(abs(math.log(10) / 10 - 0.2303) < 1e-4)


def at_pos(y, tmul, K=80):
    x = math.log(10) / 10 * tmul
    return 0.1 + sum(2 / (k * math.pi) * math.sin(k * math.pi / 10) * math.cos(k * math.pi * y) * math.exp(-k * k * x) for k in range(1, K))


ok(not any(abs(at_pos(i / 100, 1) - .01193) < .002 and abs(at_pos(i / 100, 12) - .08845) < .002 for i in range(101)))   # no position matches both printed values

# ================= mixtures: Table 2 (p. 85) =================
tab = [(100, .4321, .4375, 100, .4434, .4375), (97.5, .4714, .4750, 95, .5282, .5300), (95, .5157, .5089, 90, .5880, .6028),
       (90, .5722, .5678, 75, .7488, .7438), (75, .6786, .6822, 50, .8179, .8488), (50, .7339, .7652, 25, .8790, .8946),
       (25, .7535, .7468, 10, .8880, .8983), (10, .7521, .7361, 5, .8960, .8996), (0, .7470, .7272, 0, .9000, .9010)]
d1 = [abs(r[2] - r[1]) for r in tab]; d2 = [abs(r[5] - r[4]) for r in tab]
ok(abs(max(d1) - 0.0313) < 5e-5 and abs(max(d2) - 0.0309) < 5e-5 and d1.index(max(d1)) == 5 and d2.index(max(d2)) == 4)
ok(abs(0.0313 / 0.7339 - 0.0427) < 5e-4 and abs(0.0309 / 0.8179 - 0.0378) < 5e-4)

# ================= conduction: (149) from (147) =================
beta, rho, th, pp, k1, A2s, mu_s, gam, mu = sp.symbols("beta rho theta p k1 A2 mu_s gamma mu", positive=True)
dth, Ssum = sp.symbols("dth S", real=True)
Sval = sp.solve(sp.Eq(5 * beta * pp ** 2 / (rho * th) * dth, -3 * k1 * rho ** 2 * A2s * beta * Ssum), Ssum)[0]          # (147)
flux = sp.Rational(1, 2) * beta * rho * Sval                                                                              # (71): heat carried = (1/2) beta rho S
Cc = sp.simplify(-flux / dth)
ok(sp.simplify(Cc - sp.Rational(5, 6) * beta / (k1 * A2s) * pp ** 2 / (rho ** 2 * th)) == 0)                            # (148)
Tr = 1 / (3 * k1 * A2s * rho)                                                                                             # (130)
sub = Cc.subs(k1, 1 / (3 * rho * Tr * A2s)).subs(beta, sp.Rational(2, 3) / (gam - 1)).subs(Tr, mu / pp)                     # T = mu/p, (115)
ok(sp.simplify(sub - 5 / (3 * (gam - 1)) * pp * mu / (rho * th)) == 0)                                                      # (149) with s = 1
cv = (pp / (rho * th)) / (gam - 1)
ok(sp.simplify(sub - sp.Rational(5, 3) * mu * cv) == 0)                                                                   # C = (5/3) mu c_v
Cn = 5 / (3 * (1.409 - 1)) * 918.6 ** 2 / 274.6 * 0.0936
ok(abs(Cn - 1172.07) < 0.05 and 2 * 1172 == 2344, Cn)
cvn = 918.6 ** 2 / 274.6 / (1.409 - 1)
ok(abs(Cn / (0.0936 * cvn) - 5 / 3) < 1e-9)
iron = 0.0127 * 1.9157e10 / 60 / 1172
ok(abs(iron - 3459.8) < 0.5 and abs(3525 / iron - 1.0188) < 5e-4, iron)
ok(abs(3525 * 60 * 1172 / 1.9157e10 - 0.012939) < 1e-6)          # the 0.0127 that would give 3525 with C = 1172
ok(abs(3525 / 2 / 1400 - 1.259) < 1e-3 and abs(3525 / 2 / 1414 - 1.2465) < 5e-3)
print("PASS (%d checks); rows that differ from eq. (14): %s; A1 = %.4f, A2 = %.4f; A2 from the printed column %.4f, with .91452 %.4f; n_est %.3f" %
      (N_, bad, A1, A2, A2_print, A2_fixed, n_est))
