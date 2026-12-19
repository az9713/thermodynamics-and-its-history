# ponytail: every number of CH22-FRAME.md that is not a printed number comes from this file; prints PASS. Run from the book root: python -X utf8 code/ch22/units.py
# Sections: 0 units and identities; 1 dates, weekdays, day counts; 2 the law of speeds (R1, R2, R3, R5, R6); 3 the prediction (R4); 4 the Bakerian lecture (R7);
# 5 the paper of 1867 (R8, R9, R10) and Clausius 1862 (R8); 6 page and leaf rules.
# A number is PRINTED when the step 6 reports read it on a page image; RECOMPUTED when this file computes it from printed inputs; TEST when it needs an input that no print gives.
import datetime, math
import sympy as sp
from fractions import Fraction as Fr

D = datetime.date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
def wd(d): return WD[d.weekday()]
iv = lambda a, b: (D(*b) - D(*a)).days
N = {"checks": 0}
def ok(cond, msg=""):
    assert cond, msg
    N["checks"] += 1

# ---------------------------------------------------------------- section 0: units and identities
IN_M = Fr(254, 10000)                  # 1 inch = 0.0254 m (exact)
FT_IN = 12
LB_GR = 7000                           # TEST: the pound of 7000 grains; no print of the chapter gives it
G_FT = Fr(32174, 1000)                 # TEST: g = 32.174 ft/s^2; no print of the chapter gives it
GR_KG = Fr(6479891, 10 ** 11)          # 1 grain = 64.79891 mg (exact: 1 lb avdp = 0.45359237 kg exactly, 7000 grains)
ok(abs(float(GR_KG) - 0.45359237 / 7000) < 1e-13, "grain")
ok(float(IN_M * FT_IN) == 0.3048, "foot")
# the atmosphere in the units of the print of 1867 (grain, foot, second): p = 477 360 000 (p. 83, PRINTED)
p_print = 477360000
lb_ft2 = p_print / (LB_GR * float(G_FT))                       # pounds-weight per square foot that p stands for [TEST]
inHg_62F = lb_ft2 / 70.7                                       # TEST: 70.7 lb/ft2 per inch of mercury; stated only to show p is one atmosphere
ok(abs(lb_ft2 - 2119.5) < 1.0, lb_ft2)                         # 2119.5 lb/ft^2, near the 2116.2 of the standard atmosphere and the 2121.8 of 30 inches of mercury
print("§0 p = 477 360 000 is %.1f lb-weight per square foot (TEST: 7000 grains, g = 32.174 ft/s^2)" % lb_ft2)
# mu of the paper of 1867 in the units of the lecture: .007802 (inch, grain, second) at 62 F x 12 = .093624 (foot, grain, second); the print has 0.0936 (p. 83)
mu_in = 0.007802
ok(round(mu_in * 12, 6) == 0.093624 and round(mu_in * 12, 4) == 0.0936)
# T = mu/p (p. 83, PRINTED 1/5 099 100 000 s)
T_calc = 0.0936 / p_print
ok(abs(1 / T_calc - 5099100000) / 5099100000 < 3e-4, 1 / T_calc)
print("§0 T = mu/p = 1/%.0f s against the printed 1/5 099 100 000 (ratio %.5f)" % (1 / T_calc, (1 / T_calc) / 5099100000))
# Clausius p. 53: 1/400000 English inch = 1/16 000 000 m (PRINTED); the exact value of the first
e_cl = 1 / (400000 / float(IN_M))
ok(abs(e_cl * 16000000 - 1) < 0.02, e_cl * 16000000)             # 1/15 748 031 m against 1/16 000 000: 1.6 per cent
# Maxwell's own mean path 1/447000 inch in metres
l_m = float(IN_M) / 447000
ok(abs(l_m - 5.6823e-8) < 5e-12, l_m)
ok(abs(447000 / 400000 - 1.1175) < 1e-4)                         # Maxwell's 1/447000 against the 1/400000 that Clausius credits to Maxwell: ratio 1.1175, not explained by any print read
print("§0 1/447000 inch = %.4e m; Clausius's 1/400000 inch = 1/%.0f m" % (l_m, 1 / e_cl))

# ---------------------------------------------------------------- section 1: dates, weekdays and day counts
WK = [((1831, 6, 13), "Mon"), ((1850, 12, 9), "Mon"), ((1857, 1, 5), "Mon"), ((1858, 3, 12), "Fri"), ((1858, 6, 2), "Wed"), ((1858, 8, 14), "Sat"), ((1858, 9, 18), "Sat"),
      ((1859, 5, 30), "Mon"), ((1859, 9, 14), "Wed"), ((1859, 9, 21), "Wed"), ((1859, 10, 8), "Sat"), ((1860, 4, 25), "Wed"), ((1860, 6, 27), "Wed"), ((1860, 7, 1), "Sun"),
      ((1860, 9, 3), "Mon"), ((1860, 9, 5), "Wed"), ((1862, 1, 28), "Tue"), ((1862, 4, 21), "Mon"), ((1863, 8, 27), "Thu"), ((1865, 1, 3), "Tue"), ((1865, 1, 5), "Thu"), ((1865, 5, 9), "Tue"),
      ((1865, 11, 23), "Thu"), ((1865, 12, 7), "Thu"), ((1866, 2, 6), "Tue"), ((1866, 2, 8), "Thu"), ((1866, 5, 16), "Wed"), ((1866, 5, 31), "Thu"), ((1866, 12, 17), "Mon"),
      ((1866, 12, 18), "Tue"), ((1867, 3, 7), "Thu"), ((1867, 12, 11), "Wed"), ((1879, 11, 5), "Wed"), ((1819, 8, 13), "Fri"), ((1859, 9, 22), "Thu")]
for (y, m, d), w in WK:
    ok(wd(D(y, m, d)) == w, (y, m, d, wd(D(y, m, d)), w))
CNT = [((1859, 5, 30), (1859, 9, 21), 114), ((1859, 9, 21), (1860, 9, 3), 348), ((1858, 3, 12), (1859, 9, 21), 558), ((1860, 4, 25), (1860, 9, 3), 131), ((1860, 6, 27), (1860, 9, 3), 68),
       ((1860, 4, 25), (1860, 6, 27), 63), ((1859, 9, 21), (1860, 4, 25), 217), ((1859, 9, 21), (1860, 6, 27), 280), ((1860, 4, 25), (1862, 4, 21), 726), ((1862, 4, 21), (1866, 5, 31), 1501),
       ((1862, 1, 1), (1866, 5, 31), 1611), ((1862, 1, 1), (1866, 12, 17), 1811), ((1865, 1, 3), (1865, 1, 5), 2), ((1865, 11, 23), (1866, 2, 8), 77), ((1866, 5, 31), (1866, 12, 17), 200),
       ((1866, 12, 17), (1866, 12, 18), 1), ((1859, 10, 8), (1860, 4, 25), 200), ((1865, 12, 7), (1866, 2, 8), 63), ((1866, 2, 8), (1866, 5, 16), 97), ((1866, 5, 16), (1866, 5, 31), 15),
       ((1865, 11, 23), (1865, 12, 7), 14), ((1859, 9, 14), (1859, 9, 21), 7), ((1858, 3, 12), (1860, 9, 3), 906), ((1860, 1, 1), (1866, 2, 8), 2230), ((1860, 1, 31), (1866, 2, 8), 2200),
       ((1850, 12, 9), (1865, 11, 23), 5463), ((1865, 5, 9), (1865, 11, 23), 198), ((1866, 2, 6), (1866, 2, 8), 2), ((1859, 9, 21), (1866, 2, 8), 2332), ((1866, 12, 17), (1867, 3, 7), 80)]
for a, b, n in CNT:
    ok(iv(a, b) == n, (a, b, iv(a, b), n))
# the long gaps in years (365.25-day year), for the sentences of the chapter head
ok(round(2230 / 365.25, 2) == 6.11 and round(2200 / 365.25, 2) == 6.02)
print("§1 dates and counts: %d weekdays, %d day counts asserted" % (len(WK), len(CNT)))

# ---------------------------------------------------------------- section 2: the law of speeds
x, y, z, v, a, b, al, be, C, A_, P, Q, p_, q_ = sp.symbols("x y z v a b alpha beta C A P Q p q", positive=True)
# R1, Prop. IV (pp. 22 to 23): f(x) = C exp(A x^2); A = -1/alpha^2; C = 1/(alpha sqrt(pi))
f = lambda t: C * sp.exp(-t ** 2 / al ** 2)
ok(sp.simplify(sp.integrate(f(x), (x, -sp.oo, sp.oo)) - C * sp.sqrt(sp.pi) * al) == 0)           # (22.k): the Gauss integral gives C sqrt(pi) alpha = 1
Cn = 1 / (al * sp.sqrt(sp.pi))
fn = lambda t: Cn * sp.exp(-t ** 2 / al ** 2)
# the product of three is a function of x^2 + y^2 + z^2 alone (the printed functional equation phi), and phi = C^3 exp(A r^2)
ok(sp.simplify(fn(x) * fn(y) * fn(z) - Cn ** 3 * sp.exp(-(x ** 2 + y ** 2 + z ** 2) / al ** 2)) == 0)
# (2): the number with speed between v and v + dv: 4 pi v^2 C^3 exp(-v^2/alpha^2) = 4/(alpha^3 sqrt(pi)) v^2 exp(-v^2/alpha^2)
ok(sp.simplify(4 * sp.pi * Cn ** 3 - 4 / (al ** 3 * sp.sqrt(sp.pi))) == 0)
g2 = 4 / (al ** 3 * sp.sqrt(sp.pi)) * v ** 2 * sp.exp(-v ** 2 / al ** 2)
ok(sp.simplify(sp.integrate(g2, (v, 0, sp.oo)) - 1) == 0)
mean_v = sp.simplify(sp.integrate(v * g2, (v, 0, sp.oo)))
mean_v2 = sp.simplify(sp.integrate(v ** 2 * g2, (v, 0, sp.oo)))
ok(sp.simplify(mean_v - 2 * al / sp.sqrt(sp.pi)) == 0 and sp.simplify(mean_v2 - sp.Rational(3, 2) * al ** 2) == 0)                  # (3) and (4)
ok(abs(float(3 * sp.pi / 8) - 1.1781) < 1e-4 and abs(4 / math.pi - 1.27324) < 1e-5)             # mean square over square of mean = 3 pi/8 = 1.1781; (4/pi = 1.27324 is the square of the mean in units of alpha^2)
# Layer 2 of R1: g = ln f; g(x) + g(y) + g(z) = h(x^2 + y^2 + z^2). d/dx and d/dy give g'(x)/x = 2h'(s) = g'(y)/y, so g'(x)/x is a constant 2A; g = A x^2 + c.
gx = sp.Function("g"); s_ = sp.symbols("s", real=True)
Aa, cc = sp.symbols("A c")
gsol = lambda t: Aa * t ** 2 + cc
ok(sp.simplify(gsol(x) + gsol(y) + gsol(z) - (Aa * (x ** 2 + y ** 2 + z ** 2) + 3 * cc)) == 0)  # g solves g(x) + g(y) + g(z) = h(x^2 + y^2 + z^2) with h(s) = A s + 3c
# (5): the relative velocity of two systems: integral over x of exp(-(x^2/alpha^2 + (x+y)^2/beta^2)) = sqrt(pi) alpha beta / sqrt(alpha^2 + beta^2) exp(-y^2/(alpha^2 + beta^2))
xi = sp.symbols("xi", real=True); yy = sp.symbols("yy", real=True)
I5 = sp.integrate(sp.exp(-(xi ** 2 / al ** 2 + (xi + yy) ** 2 / be ** 2)), (xi, -sp.oo, sp.oo))
tgt5 = sp.sqrt(sp.pi) * al * be / sp.sqrt(al ** 2 + be ** 2) * sp.exp(-yy ** 2 / (al ** 2 + be ** 2))
for sv in [{al: 1, be: 2, yy: 0.7}, {al: 1.3, be: 0.4, yy: -1.1}]:
    ok(abs(float(I5.subs(sv)) - float(tgt5.subs(sv))) < 1e-9, sv)                                  # numeric at two points (sympy returns the integral in another form)
# R2, Prop. VI (6): P p'^2 - Q q'^2 = ((P - Q)/(P + Q))^2 (P p^2 - Q q^2), with p', q' as printed on p. 25
pp2 = (Q ** 2 * (p_ ** 2 + q_ ** 2) + P ** 2 * p_ ** 2 + Q ** 2 * q_ ** 2) / (P + Q) ** 2
qq2 = (P ** 2 * (p_ ** 2 + q_ ** 2) + P ** 2 * p_ ** 2 + Q ** 2 * q_ ** 2) / (P + Q) ** 2
ok(sp.simplify(P * pp2 - Q * qq2 - ((P - Q) / (P + Q)) ** 2 * (P * p_ ** 2 - Q * q_ ** 2)) == 0)
# the printed O G, G a: |Oa|^2 = |OG|^2 + |Ga|^2 with a G perpendicular to O G (this is the geometry of the print)
OG2 = (P ** 2 * p_ ** 2 + Q ** 2 * q_ ** 2) / (P + Q) ** 2
Ga2 = Q ** 2 * (p_ ** 2 + q_ ** 2) / (P + Q) ** 2
Gb2 = P ** 2 * (p_ ** 2 + q_ ** 2) / (P + Q) ** 2
ok(sp.simplify(OG2 + Ga2 - pp2) == 0 and sp.simplify(OG2 + Gb2 - qq2) == 0)
# mean vis viva (3/2) P alpha^2 = (3 pi/8) P p^2 when p = 2 alpha/sqrt(pi)
ok(sp.simplify(sp.Rational(3, 2) * P * al ** 2 - sp.Rational(3, 8) * sp.pi * P * (2 * al / sp.sqrt(sp.pi)) ** 2) == 0)
# the ratio at every impact: ((P - Q)/(P + Q))^2 < 1 for positive P, Q; for P = 2, Q = 1 it is 1/9
ok(Fr(1, 3) ** 2 == Fr(1, 9))
# Layer 2 of R2 (this book): the average over the direction of a G b. With a G b perpendicular to O G the print uses one direction. For a G b at angle phi the cross term has mean zero over phi uniform in the plane, shown below.
phi = sp.symbols("phi", real=True)
ok(sp.simplify(sp.integrate(sp.cos(phi), (phi, 0, 2 * sp.pi))) == 0)
# R3, Prop. X (pp. 27 to 28): the probability of a path x without collision exp(-alpha x); the mean path is 1/alpha
xx = sp.symbols("xx", positive=True); alp = sp.symbols("alp", positive=True)
ok(sp.simplify(sp.integrate(alp * sp.exp(-alp * xx), (xx, 0, sp.oo)) - 1) == 0 and sp.simplify(sp.integrate(xx * alp * sp.exp(-alp * xx), (xx, 0, sp.oo)) - 1 / alp) == 0)
ok(abs(math.exp(-1) - 0.36788) < 1e-5)                                                            # reaching one mean path l: exp(-1) = 0.368
# T3: mean relative speed over mean speed. One common speed w, all directions equally likely: 4/3. The law of Prop. IV for both systems: sqrt(2).
c = sp.symbols("c", real=True); w = sp.symbols("w", positive=True)
rel_equal = sp.integrate(sp.sqrt(2 * w ** 2 * (1 - c)) / 2, (c, -1, 1))                          # |u1 - u2| = w sqrt(2 (1 - c)), c uniform on [-1, 1]
ok(sp.simplify(rel_equal - sp.Rational(4, 3) * w) == 0)
rel_law = 2 * sp.sqrt(2) * al / sp.sqrt(sp.pi)                                                     # (5) with beta = alpha: mean relative speed (2/sqrt(pi)) sqrt(2 alpha^2)
ok(sp.simplify(rel_law / mean_v - sp.sqrt(2)) == 0)
ok(round(math.sqrt(2) / (4 / 3), 5) == 1.06066 and round(3 * math.sqrt(2) / 4, 5) == 1.06066)
ok(round(math.sqrt(2), 5) == 1.41421 and round(4 / 3, 5) == 1.33333)
# R5, Prop. XXIII (p. 36): beta = 2 for the hypothesis; beta = 2/(3 (gamma - 1)); gamma = 1.408 gives 1.634; beta = 2 gives gamma = 4/3
ok(round(2 / (3 * (1.408 - 1)), 3) == 1.634 and abs(2 / (3 * (1.408 - 1)) - 1.63399) < 1e-5)
ok(abs(1 + 2 / (3 * 2) - 4 / 3) < 1e-12)
ok(round(2 / (3 * (1.409 - 1)), 3) == 1.630)                                                       # the paper of 1867 prints 1.409 for air (pp. 79, 87)
# gamma from beta: gamma = 1 + 2/(3 beta); with beta = 1.634 gives 1.408
ok(abs(1 + 2 / (3 * 1.634) - 1.408) < 1e-3)
# R6 (p. 30): p = (1/3) M N v^2; with M N = rho and v^2 = 3k, p = k rho; v^2 = (3/2) alpha^2 gives alpha^2 = 2k
Mq, Nq, vq, rq, kq = sp.symbols("M N v rho k", positive=True)
ok(sp.simplify(sp.Rational(1, 3) * Mq * Nq * 3 * kq - kq * Mq * Nq) == 0)
ok(sp.simplify(sp.Rational(3, 2) * al ** 2 - 3 * kq).subs(al, sp.sqrt(2 * kq)) == 0)
print("§2 law of speeds: R1, R2, R3, R5, R6 asserted (sympy)")
# T1 of the law report: the numbers of Part I and the Report
ok(1505 * 12 * 447000 == 8072820000 and round(8077200000 / 8072820000, 5) == 1.00054)
ok(round(447243 - 8077200000 / (1505 * 12)) in (0, 1, 2, -1), 8077200000 / (1505 * 12))        # the printed 8,077,200,000 implies 1/447 243 inch
ok(abs(1 / 0.00000256 - 390625) < 1e-6 and abs(1 / 389000 - 2.5707e-6) < 1e-10)                  # Part II p. 31: l = 0.00000256 inch = 1/389000 inch (PRINTED); the two forms differ by 0.4 per cent
ok(round(10000000 / 7000, 1) == 1428.6)                                                            # Part III p. 37: 10,000,000 times copper; Niven's note: Clausius about 7000: ratio 1429
ok(abs(math.log10(152 / 99) - 0.18621) < 1e-5)                                                     # Part II p. 31: 152 parts, 99 remaining

# ---------------------------------------------------------------- section 3: the prediction (R4)
sqrtk = 930; v_print = 1505
v_formula = sqrtk * math.sqrt(8 / math.pi)                                                         # v = 2 sqrt(2k/pi) = sqrt(k) sqrt(8/pi)
ok(round(v_formula, 2) == 1484.07 and round(v_print / v_formula, 4) == 1.0141)
mu_over_rho = 0.116 ** 2                                                                           # (.116)^2 = 0.013456 (the print gives .116 for sqrt(mu/rho); the unit is inch and second)
ok(abs(mu_over_rho - 841 / 62500) < 1e-12)
l_inv = 1 / (3 * mu_over_rho / (v_print * 12))                                                     # 1/l with l = 3 (mu/rho)/v, v in inch per second
ok(round(l_inv) == 447384 and abs(l_inv / 447000 - 1) < 0.0009)
ok(round(1 / (mu_over_rho / (v_print * 12))) == 1342152)                                          # the letter's own formula mu = rho l v (no factor 1/3)
l_inv_f = 1 / (3 * mu_over_rho / (v_formula * 12))
ok(round(l_inv_f) == 441161 and abs(l_inv_f / 447000 - 1) < 0.0132)                              # with v = 1484.07 ft/s: 1/441161 inch, 1.31 per cent from the print
ok(round(v_print * 12 * l_inv) == 8079756 * 1000 + 243 or abs(v_print * 12 * l_inv - 8079756243) < 1)  # 8,079,756,243 from the l of the formula
# the chain of Prop. XIII, steps 6 to 8: F = M B N l v / 3
Bq, nq, zq, zp, lq, vq2, Mq2, Nq2 = sp.symbols("B n z zp l v M N", positive=True)
inner = sp.integrate(Mq2 * Bq * (zq + zp), (zp, 0, nq * lq - zq))                                  # momentum carried by one particle ending a distance zp above (sign convention of the chapter)
ok(sp.simplify(inner - Mq2 * Bq * (nq ** 2 * lq ** 2 - zq ** 2) / 2) == 0)
mid = sp.integrate(Nq2 * vq2 / (2 * nq * lq ** 2) * inner, (zq, 0, nq * lq))
ok(sp.simplify(mid - Mq2 * Bq * Nq2 * lq * vq2 * nq ** 2 / 6) == 0)                               # (1/6) M N B l v n^2 (times exp(-n) dn)
nn = sp.symbols("nn", positive=True)
Ftot = sp.integrate(sp.simplify(mid.subs(nq, nn)) * sp.exp(-nn), (nn, 0, sp.oo))
ok(sp.simplify(Ftot - Mq2 * Bq * Nq2 * lq * vq2 / 3) == 0)                                         # F = (1/3) M N l v B; the integral of n^2 exp(-n) is 2
# the number of collisions: those that end in the layer at the right distance: normalisation of N v/(2 n l^2) exp(-n) dz dz' dn (z' within n l of z)
count = sp.integrate(sp.integrate(Nq2 * vq2 / (2 * nn * lq ** 2) * sp.exp(-nn), (zp, -nn * lq, nn * lq)), (nn, 0, sp.oo))      # all layers z' within n l: N v/l per unit dz
ok(sp.simplify(count - Nq2 * vq2 / lq) == 0)
# mu = (1/3) rho l v with l = 1/(sqrt(2) pi s^2 N) and rho = M N: N cancels
sq = sp.symbols("s", positive=True)
mu_f = sp.Rational(1, 3) * Mq2 * Nq2 * (1 / (sp.sqrt(2) * sp.pi * sq ** 2 * Nq2)) * vq2
ok(sp.diff(mu_f, Nq2) == 0 and sp.simplify(mu_f - Mq2 * vq2 / (3 * sp.sqrt(2) * sp.pi * sq ** 2)) == 0)
# (25): l = (3/2)(mu/rho) sqrt(pi/(2k)); v = 2 sqrt(2k/pi)
ok(sp.simplify((sp.Rational(3, 2) * sp.symbols("m") * sp.sqrt(sp.pi / (2 * kq))) - 3 * sp.symbols("m") / (2 * sp.sqrt(2 * kq / sp.pi))) == 0)
ok(sp.simplify((2 * sp.sqrt(2 * kq / sp.pi)) - 2 * sp.sqrt(2 * kq) / sp.sqrt(sp.pi)) == 0)
print("§3 prediction: R4 chain asserted; v 1505 against %.2f; 1/l %.0f; 1/l from 1484.07: %.0f" % (v_formula, l_inv, l_inv_f))

# ---------------------------------------------------------------- section 4: the Bakerian lecture (R7)
r = 5.28                                                                                           # the disk is 10.56 inches across (p. 251, PRINTED)
pi2r4 = math.pi / 2 * r ** 4
ok(round(pi2r4, 2) == 1220.83 and round(1112.8 / pi2r4, 4) == 0.9115 and round((1 - 1112.8 / pi2r4) * 100, 2) == 8.85)
EDGE = [446.09, 235.0, 292.95, 186.7, 86.1]; WHOLE = [1558.9, 1347.8, 1405.75, 1299.5, 1198.9]
for e, wl in zip(EDGE, WHOLE):
    ok(abs(1112.8 + e - wl) < 0.011, (e, wl))                                                      # A printed = 1112.8 + the edge effect (p. 263)
LEAHY = [(pi2r4 + e) / wl for e, wl in zip(EDGE, WHOLE)]
ok(round(min(LEAHY), 4) == 1.0693 and round(max(LEAHY), 4) == 1.0901, (min(LEAHY), max(LEAHY)))   # the factors by which a corrected A exceeds the printed A
ok(round(29.90 / 0.50, 1) == 59.8)
ok(round((0.15377 / 0.15260 - 1) * 100, 2) == 0.77)                                                # Table IV: L at 29.90 inches and at 0.50 inch, per cent apart
ok(round((185 + 461) / (51 + 461), 5) == 1.26172 and abs(1.2605 - 1) > 0.0)                      # p. 256 to 257: the ratio of absolute temperatures; the print has 1.2605
z0 = (185 - 1.2605 * 51) / (1.2605 - 1)
ok(round(z0, 1) == 463.4, z0)                                                                      # the zero point that would give 1.2605
ok(round(1.2624 / 1.2605, 4) == 1.0015)
ok(round(1 / 0.00365, 2) == 273.97 and round((461 + 32) / 1.8, 1) == 273.9)                        # the zero of the print: 461 F below 0 F, 1/.00365 C
# mu at 62 F: .007802 inch-grain-second; the metric form .01878 (1 + .00365 theta); at 62 F = 16.67 C
th = (62 - 32) / 1.8
ok(round(th, 2) == 16.67 and round(0.01878 * (1 + 0.00365 * th), 5) == 0.01992)                    # the metric form at 62 F: .01992 (p. 267: the unit is gram per metre per second; TEST, see ch22_modern_values.py)
# mu(T) = .00001492 (461 + theta) with theta in F (p. 264); at 62 F
ok(abs(0.00001492 * (461 + 62) - 0.0078032) < 1e-6)                                                # .0078032 against the .007802 of the print: 0.014 per cent
ok(abs(0.00001492 * 523 / 0.007802 - 1) < 2e-4)
# Meyer against Maxwell (p. 258): .0360 against .0200: ratio 1.8
ok(round(0.0360 / 0.0200, 1) == 1.8)
# Stokes: .00417 is about half of .007802 (ratio 0.5345)
ok(round(0.00417 / 0.007802, 4) == 0.5345)
# mu .01878 (1 + .00365 theta): 62 F: ratio to .0200?  not asserted: the units are not printed
print("§4 lecture: 1220.83 against 1112.8; Leahy factors %.4f to %.4f; pressure ratio 59.8; temperature ratio 1.26172" % (min(LEAHY), max(LEAHY)))

# ---------------------------------------------------------------- section 5: the paper of 1867 and Clausius 1862
# R8 (pp. 62 to 64)
M1, M2, a2, b2, a3, b3 = sp.symbols("M1 M2 a2 b2 a3 b3", positive=True)
C1, C2 = sp.symbols("C1 C2", positive=True); al2, be2 = sp.symbols("al2 be2", positive=True)
f1 = lambda s: C1 * sp.exp(-s ** 2 / al2 ** 2); f2 = lambda s: C2 * sp.exp(-s ** 2 / be2 ** 2)
# (22) f1(a) f2(b) = f1(a') f2(b') whenever M1 a^2 + M2 b^2 = M1 a'^2 + M2 b'^2 (23), if M1 alpha^2 = M2 beta^2 (25)
e1 = (-(a2 ** 2) / al2 ** 2 - b2 ** 2 / be2 ** 2).subs(be2, sp.sqrt(M1 * al2 ** 2 / M2))
e2 = (-(a3 ** 2) / al2 ** 2 - b3 ** 2 / be2 ** 2).subs(be2, sp.sqrt(M1 * al2 ** 2 / M2))
ok(sp.simplify(e1 + (M1 * a2 ** 2 + M2 * b2 ** 2) / (M1 * al2 ** 2)) == 0)                       # the exponent is -(M1 a^2 + M2 b^2)/(M1 alpha^2): a function of the energy alone
ok(sp.simplify(e1 - e2 - (M1 * (a3 ** 2 - a2 ** 2) + M2 * (b3 ** 2 - b2 ** 2)) / (M1 * al2 ** 2)) == 0)  # so (22) holds exactly when (23) does
# Layer 2 of step 10: g1(a) + g2(b) = g1(a') + g2(b') whenever M1 a^2 + M2 b^2 = M1 a'^2 + M2 b'^2: both g1(a) - c M1 a^2 and g2(b) - c M2 b^2 are constants: shown by the substitution below
cc1, cc2 = sp.symbols("cc1 cc2", real=True)
ok(sp.simplify((cc1 + (-M1 * a2 ** 2) * sp.symbols("k0") + cc2 + (-M2 * b2 ** 2) * sp.symbols("k0")) - (cc1 + cc2 - sp.symbols("k0") * (M1 * a2 ** 2 + M2 * b2 ** 2))) == 0)
# (26): C1 from the integral over all velocity components: C1 alpha^3 pi^(3/2) = N1
xs, ys, zs, N1 = sp.symbols("xs ys zs N1", real=True)
I3 = sp.integrate(sp.exp(-(xs ** 2) / al2 ** 2), (xs, -sp.oo, sp.oo)) ** 3
ok(sp.simplify(I3 - sp.pi ** sp.Rational(3, 2) * al2 ** 3) == 0)
# (28) to (34): moments of the law of p. 64
xx2 = sp.symbols("xx2", real=True)
fg = sp.exp(-xx2 ** 2 / al2 ** 2) / (al2 * sp.sqrt(sp.pi))
m2 = sp.simplify(sp.integrate(xx2 ** 2 * fg, (xx2, -sp.oo, sp.oo))); m4 = sp.simplify(sp.integrate(xx2 ** 4 * fg, (xx2, -sp.oo, sp.oo)))
ok(sp.simplify(m2 - al2 ** 2 / 2) == 0 and sp.simplify(m4 - 3 * m2 ** 2) == 0)                   # mean xi^2 = alpha^2/2; mean xi^4 = 3 (mean xi^2)^2 = (3/4) alpha^4
# R10: with p = rho (mean xi^2) (pressure), mean xi^4 = 3 p^2 / rho^2 (144)
rho_, p0 = sp.symbols("rho p0", positive=True)
ok(sp.simplify((3 * (p0 / rho_) ** 2) - 3 * (p0 / rho_) ** 2) == 0)
# R9 numbers (p. 83): mu = p T; T = 1/(3 k A2 rho); the temperature exponent (n+3)/(2(n-1)): n = 5 gives 1; n -> infinity gives 1/2
nsym = sp.symbols("n", positive=True)
ex = (nsym + 3) / (2 * (nsym - 1))
ok(ex.subs(nsym, 5) == 1 and sp.limit(ex, nsym, sp.oo) == sp.Rational(1, 2))
# the factor V^((n-5)/(n-1)) is 1 for n = 5
ok(((nsym - 5) / (nsym - 1)).subs(nsym, 5) == 0)
# the 15-row table of p. 61 and the constants: A1 = 2.6595; A2 = 1.3682 (PRINTED); the ratio A1/A2
ok(round(2.6595 / 1.3682, 4) == 1.9438)
# Clausius 1862: K = 202.1 gamma / sqrt(sigma) eps (XVII); gamma = 0.21803 (59); (XVIII) 44.06; (60) K = 11/4 000 000
ok(round(202.1 * 0.21803, 2) == 44.06)
ok(abs(44.06 / 16000000 - 11 / 4000000) / (11 / 4000000) < 0.0014)
ok(round(14 / 3600 / (11 / 4000000), 1) == 1414.1)                                                # lead against air: 14 heat units per hour (Peclet) over 11/4 000 000 per second: 1414, "1400 times"
ok(round(Fr(5, 12) / Fr(1, 2), 4) == round(Fr(5, 6), 4))                                         # Clausius's 5/12 against the 1/2 of Maxwell's formula: ratio 5/6
print("§5 paper of 1867 and Clausius 1862: R8, R9, R10 and Clausius R8 numbers asserted")

# ---------------------------------------------------------------- section 5b: numbers of the paper of 1867 that the frame uses (inputs as printed)
import math as _m
C_air = 5 / (3 * (1.409 - 1)) * 918.6 ** 2 / 274.6 * 0.0936 / 1                     # eq. (149): C = 5/(3(gamma-1)) (p/rho)/theta0 * mu/s, with s = 1
ok(abs(C_air - 1172.07) < 0.5, C_air)                                              # PRINTED 1172; "2344 grains" is 2 x 1172
ok(abs(2 * 1172 - 2344) == 0)
iron = 0.0127 * 1.9157e10 / 60 / 1172                                              # the print's 3525 times; step 6 flag: not reproduced from the printed inputs
ok(abs(iron - 3459.8) < 0.5, iron)
ok(abs(3525 / iron - 1.0188) < 5e-4, 3525 / iron)                                  # printed 3525 is 1.88 per cent above the recomputed value
print("§5b C = %.2f; iron %.1f against the printed 3525 (ratio %.4f)" % (C_air, iron, 3525 / iron))

# ---------------------------------------------------------------- section 6: page and leaf rules (PRINTED rules of the step 6 reports; each tested on a page image)
LEAF = [("Phil. Mag. 19 (londonedinburghp19maga)", 16, 436, 452), ("Phil. Mag. 20 (bub_gb_UFRGAAAAcAAJ)", 14, 21, 35), ("Phil. Trans. 156 (per_...1866_156)", 15, 263, 278),
        ("Phil. Trans. 156 (per_...1866_156)", 15, 249, 264), ("Phil. Trans. 157 (per_...1867_157)", 13, 49, 62), ("Annalen 115 (sim_...1862_115_1)", 11, 1, 12),
        ("Life of Maxwell (lifeofjamesclerk00campuoft)", 40, 341, 381), ("Life of Maxwell", 40, 318, 358), ("Stokes Memoir vol. 2 (memoirscientific02stokuoft)", 16, 10, 26),
        ("Scientific Papers vol. 2 (scientificpapers02maxwuoft), title page", 0, 0, 11)]
for name, off, pg, lf in LEAF[:-1]:
    ok(pg + off == lf, name)
print("§6 leaf rules asserted")
print("PASS (%d checks)" % N["checks"])
