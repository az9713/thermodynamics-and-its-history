# code/ch05/ep52_sympy.py -- SymPy checks of the derivations of episode 5.2 (Cavendish 1766, Parts II and III).
# Run from ROOT:  python -X utf8 code/ch05/ep52_sympy.py     (prints PASS at the end)
# Sections: S1 a gas heavier than common air by the bladder (5.43); S2 the weight fraction by the loss in effervescence (5.45);
#           S3 the moisture of the cylinder (5.46); S4 air per unit of acid (5.47) to (5.49); S5 the excess weight (5.50);
#           S6 the exclusion argument of p. 176 under assumption (C) (5.54); S7 the correction in a trial of fermentation (5.53).
import sympy as sp

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def section(t):
    print("\n== " + t + " ==")


R = sp.Rational

section("S1. Fixed air by the bladder, signed Delta_b (5.43)")
V, d, Db = sp.symbols("V d_a Delta_b", real=True)
wg = V / d - Db                      # (5.2), the same equation for both signs
N = V / wg
Nc = (V / d) / wg
v = {V: 48000, d: 800, Db: -34}
check(wg.subs(v) == 94, "w_g = 60 + 34 = 94 grains")
check(sp.nsimplify(N.subs(v)) == R(48000, 94), "N = 48 000 / 94")
print("N = %.4f ; 1/N_c = %.5f ; d_a/N = %.5f" % (float(N.subs(v)), float(1 / Nc.subs(v)), 800 / 511))
check(abs(float(N.subs(v)) - 510.6383) < 1e-3, "N = 510.64")
check(sp.nsimplify(1 / Nc.subs(v)) == R(94, 60), "1/N_c = 94/60")
check(sp.simplify(1 / Nc - (1 - Db * d / V)) == 0, "1/N_c = 1 - Delta_b d_a / V")
# for Delta_b < 0 the gas is heavier than common air: N < d_a, N_c < 1
check(bool(Nc.subs(v) < 1) and bool(N.subs(v) < 800), "heavy gas: N_c < 1 and N < d_a")
# bounds from +-1/2 grain on 34 (method (d))
lo = N.subs({V: 48000, d: 800, Db: -R(69, 2)})
hi = N.subs({V: 48000, d: 800, Db: -R(67, 2)})
print("N from %.2f to %.2f" % (float(lo), float(hi)))
check(abs(float(lo) - 508.0) < 0.1 and abs(float(hi) - 513.4) < 0.1, "N from 508.0 to 513.4")
# the elasticity of N with respect to d_a is N_c (same as in 5.1; here N_c < 1)
el = sp.simplify(sp.diff(sp.log(N), d) * d)
check(sp.simplify(el - Nc) == 0, "d ln N / d ln d_a = N_c, also for Delta_b < 0")

section("S2. Weight fraction by the loss in effervescence (5.45)")
ell, Ve, Nn, dd, m0, G, chi = sp.symbols("ell V_e N d_a m_0 G chi", positive=True)
Gexpr = ell - Ve * (1 / dd - 1 / Nn)                # (5.8)
check(sp.simplify(Gexpr - (ell + Ve * (1 / Nn - 1 / dd))) == 0, "G = ell + V_e (1/N - 1/d_a) for a heavy gas")
chi_expr = Gexpr / m0
vals = {ell: R(251, 2), Ve: 2700, Nn: 511, dd: 800, m0: R(623, 2)}
chi_comp = chi_expr.subs(vals)
print("with the computed excess: G = %.4f, chi = %.5f" % (float(Gexpr.subs(vals)), float(chi_comp)))
check(abs(float(Gexpr.subs(vals)) - 127.4088) < 1e-3 and abs(float(chi_comp) - 0.409018) < 1e-5, "G = 127.409, chi = 0.40902")
printed = (R(251, 2) + R(7, 4)) / R(623, 2)
check(printed == R(509, 4) / R(623, 2) and abs(float(printed) - 0.408507) < 1e-6, "with the printed 1 3/4: 127 1/4 / 311 1/2 = 0.40851")
check(abs(float(R(509, 4) / R(623, 2)) * 1000 - 408.5) < 0.01, "408.5 per 1000 (printed 407)")

section("S3. Moisture of the cylinder (5.46)")
gc, Vc, M = sp.symbols("g_c V_c M", positive=True)
# the cylinder gains the moisture M and the excess of the weight of fixed air over common air in its empty space
Msol = sp.solve(sp.Eq(gc, M + Vc * (1 / Nn - 1 / dd)), M)[0]
mv = Msol.subs({gc: R(7, 4), Vc: 1160, Nn: 511, dd: 800})
print("M = %.4f (printed 1 = 1 3/4 - 3/4); excess = %.4f" % (float(mv), float(R(1160) * (R(1, 511) - R(1, 800)))))
check(abs(float(mv) - 0.9299) < 1e-3, "M = 0.930 grain with the computed excess 0.820")
check(R(7, 4) - R(3, 4) == 1, "1 3/4 - 3/4 = 1 (printed)")
check(abs(float(R(1) / R(509, 4)) - 0.0078585) < 1e-6 and abs(1 / float(R(509, 4)) - 1 / 127.25) < 1e-12, "1 / 127.25 = 1/127")
check(abs(float(R(1, 125)) - 0.008) < 1e-12 and abs(float(R(1, 127)) - 0.007874) < 1e-6, "1/125 = 0.0080; 1/127 = 0.0079")

section("S4. Air per unit of acid (5.47) to (5.49)")
s, chi_s, chi_m, r = sp.symbols("s chi_s chi_m r", positive=True)
# 1000 grains of marble hold 1000 chi_m of air and saturate one measure of acid; s grains of the salt saturate the same acid
rexpr = (s * chi_s) / (1000 * chi_m)
rn = rexpr.subs({s: 1661, chi_s: R(533, 1000), chi_m: R(4075, 10000)})
print("sal ammoniac: r = %.4f" % float(rn))
check(abs(float(rn) - 2.17253) < 1e-4, "1661 x 0.533 / 407.5 = 2.1725 (885/407.5 = 2.1718; printed 217 to 100)")
check(abs(float(rexpr.subs({s: 1558, chi_s: R(2855, 10000), chi_m: R(4075, 10000)})) - 1.09165) < 1e-4, "pearl ashes 1.092 (printed 109)")
check(abs(float(rexpr.subs({s: 2035, chi_s: R(423, 1000), chi_m: R(4075, 10000)})) - 2.11248) < 1e-4, "crystals 2.112 (printed 211)")

section("S5. Excess weight of fixed air over common air (5.50)")
ex = sp.simplify(Ve * (1 / Nn - 1 / dd))
check(sp.simplify(ex - Ve * (dd - Nn) / (Nn * dd)) == 0, "excess = V_e (d_a - N)/(N d_a)")
check(abs(float(ex.subs({Ve: 2700, Nn: 511, dd: 800})) - 1.9088) < 1e-3, "2700 (1/511 - 1/800) = 1.909")
check(abs(float(ex.subs({Ve: 1160, Nn: 511, dd: 800})) - 0.8201) < 1e-3, "1160 (1/511 - 1/800) = 0.820")

section("S6. The exclusion argument of p. 176 under (C) (5.54)")
# (C): the weight of the bottle with its contents changes only by the weight that crosses its wall.
A, L, P, X, ell_ = sp.symbols("A L P X ell", nonnegative=True)   # air stream, liquid that ran over, vapour that left, other
cross = A + L + P + X
loss = sp.Symbol("ell", nonnegative=True)
check(sp.simplify(sp.solve(sp.Eq(loss, cross), A)[0] - (loss - L - P - X)) == 0, "A = ell - L - P - X under (C)")
check(sp.simplify(sp.solve(sp.Eq(loss, cross), A)[0].subs({L: 0, P: 0, X: 0}) - loss) == 0, "A = ell if L = P = X = 0")
# the part of the loss that is not air is at least zero and at most the loss
check(bool(sp.simplify(loss - A - (L + P + X)).subs(A, loss - L - P - X) == 0), "ell - A = L + P + X")

section("S7. The correction (5.8) in the fermentation trial (5.53)")
Gs = (ell + Ve * (1 / Nn - 1 / dd)).subs({ell: 412, Ve: 1920, Nn: 554, dd: 800})
print("G = %.4f" % float(Gs))
check(abs(float(Gs) - 413.0658) < 1e-3, "G = 413.07 with d_a = 800 and N = 554")
check(abs(float(Gs - 412) / 412 - 0.002587) < 1e-5, "the correction is 0.26 per cent of 412")

print("\nep52_sympy.py: %d checks" % N_CHECKS)
print("PASS")
