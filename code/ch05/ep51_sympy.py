# code/ch05/ep51_sympy.py -- SymPy checks of the derivations of episode 5.1 (Cavendish 1766, Part I).
# Run from ROOT:  python -X utf8 code/ch05/ep51_sympy.py     (prints PASS at the end)
# Sections: S1 bladder rule (5.2); S2 density and sensitivities (5.3), (5.6), (5.6a); S3 loss of weight (5.8), (5.9);
#           S4 density rule (5.16); S5 Hawksbee's argument (5.15); S6 the premise d_a seen through N.
from fractions import Fraction as F

import sympy as sp

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def section(t):
    print("\n== " + t + " ==")


section("S1. Bladder rule (5.2): weighings in common air")
# B = weight of the bladder with its wooden cap and cock (the same at both weighings: assumption (B));
# b = weight of common air displaced by the skin of the bladder (the same at both weighings: assumption (B));
# V = volume of the gas in the full bladder, in grain measures; d = d_a; w_g = weight of that gas.
B, b, V, d, wg, wa = sp.symbols("B b V d_a w_g w_a", positive=True)
w_air = V / d                                   # weight of common air of volume V (grain; water of volume V weighs V grains)
W_full = B + wg - (w_air + b)                   # apparent weight, full bladder: its gas, less the buoyancy of V + skin
W_empty = B - b                                 # apparent weight, gas pressed out: only the skin displaces air
Delta_b = sp.simplify(W_empty - W_full)         # emptied minus full: the definition of Delta_b
check(sp.simplify(Delta_b - (w_air - wg)) == 0, "Delta_b = V/d_a - w_g (5.2)")
check(sp.simplify(sp.solve(sp.Eq(sp.Symbol("D"), Delta_b), wg)[0] - (V / d - sp.Symbol("D"))) == 0, "w_g = V/d_a - Delta_b (5.2), both signs of Delta_b")

section("S2. Density and sensitivities (5.3), (5.6), (5.6a)")
D = sp.symbols("Delta_b", real=True)
w_g = V / d - D
N = V / w_g
Nc = (V / d) / w_g
check(sp.simplify(Nc - N / d) == 0, "N_c = N/d_a")
check(sp.simplify(sp.diff(sp.log(N), D) - 1 / w_g) == 0, "d ln N / d Delta_b = 1/w_g (5.6)")
# elasticity of N with respect to d_a at fixed Delta_b and V: d ln N / d ln d_a = N_c (5.6a)
el = sp.simplify(sp.diff(sp.log(N), d) * d)
check(sp.simplify(el - Nc) == 0, "d ln N / d ln d_a = N_c (5.6a)")
# numeric values at V = 38400, Delta_b = 41
vals = {V: 38400, D: 41}
for dv, Nc_exp in ((800, F(48, 7)), (850, None)):
    nn = sp.nsimplify(N.subs(vals).subs(d, dv))
    print("d_a = %d: N = %s = %.4f ; N_c = %.4f ; elasticity = %.4f" % (dv, nn, float(nn), float(Nc.subs(vals).subs(d, dv)), float(el.subs(vals).subs(d, dv))))
check(abs(float(N.subs(vals).subs(d, 800)) - 5485.714) < 0.001, "N(800) = 38400/7")
check(sp.nsimplify(N.subs(vals).subs(d, 800)) == sp.Rational(38400, 7), "N(800) exactly 38400/7")
check(abs(float(el.subs(vals).subs(d, 800)) - 6.857143) < 1e-5, "elasticity at 800 = 48/7 = 6.857")
check(abs(float(el.subs(vals).subs(d, 850)) - 10.8169) < 1e-3, "elasticity at 850 = 10.817")
# finite change 800 -> 850 (6.25 per cent in d_a)
ratio = float(N.subs(vals).subs(d, 850) / N.subs(vals).subs(d, 800))
check(abs(ratio - 1.67596) < 1e-4, "N(850)/N(800) = 1.676")
check(abs(float(F(850, 800)) - 1 - 0.0625) < 1e-12, "850/800 = 1.0625")
# the bladder gain at which w_g = 0 at d_a = 800: Delta_b = V/d_a = 48 (the density would be unbounded)
check(sp.solve(sp.Eq(w_g.subs({V: 38400, d: 800}), 0), D)[0] == 48, "w_g = 0 at Delta_b = 48 for d_a = 800")

section("S3. Loss of weight (5.8), (5.9)")
B0, Ve, G, ell, dd, NN = sp.symbols("B_0 V_e G ell d_a N", positive=True)
before = B0 + Ve / dd            # solids, liquid and vessel; common air fills the empty space
after = B0 - G + Ve / NN         # G left the solids; Ve/N of gas stays in the empty space
Gsol = sp.solve(sp.Eq(before - after, ell), G)[0]
check(sp.simplify(Gsol - (ell - Ve * (1 / dd - 1 / NN))) == 0, "G = ell - V_e (1/d_a - 1/N) (5.8)")
# the sign: for N > d_a (a lighter gas) the correction reduces ell; for N < d_a it increases it
check(sp.simplify((Gsol - ell).subs({Ve: 980, dd: 800, NN: 8760})) < 0, "light gas: G < ell")
check(sp.simplify((Gsol - ell).subs({Ve: 2700, dd: 800, NN: 511})) > 0, "heavy gas: G > ell")
m0, y = sp.symbols("m_0 y", positive=True)
N_loss = m0 * y / G
check(sp.simplify(N_loss.subs({m0: 254, y: 356, G: sp.Rational(43, 4)}) - sp.Rational(90424 * 4, 43)) == 0, "N = m_0 y/G = 90424/10.75 (5.9)")
# propagation: d ln N = - d ln G for fixed m_0 y
check(sp.simplify(sp.diff(sp.log(N_loss), G) * G + 1) == 0, "d ln N / d ln G = -1")

section("S4. Density rule (5.16) [reconstruction by this book]")
T, Bar = sp.symbols("T B", positive=True)
d_rule = 800 * (sp.Rational(119, 4) / Bar) * (1 + (T - 50) / sp.Integer(500))
check(d_rule.subs({T: 50, Bar: sp.Rational(119, 4)}) == 800, "d_a(50, 29 3/4) = 800")
v62 = d_rule.subs({T: 62, Bar: sp.Rational(59, 2)})
print("d_a(62, 29 1/2) =", float(v62))
check(abs(float(v62) - 826.14237) < 1e-4, "d_a(62, 29 1/2) = 826.14 (printed 826)")
check(sp.simplify(sp.diff(d_rule, T).subs({T: 50, Bar: sp.Rational(119, 4)}) - sp.Rational(800, 500)) == 0, "slope in T at 50 deg: 800/500 = 1.6 per degree")
# Peru rule: 798 at 45 deg, 29 3/4 in against the rule's 800 moved to 45 deg
v45 = d_rule.subs({T: 45, Bar: sp.Rational(119, 4)})
check(abs(float(v45) - 792.0) < 1e-9, "the rule gives 792 at 45 deg (printed Peru 798)")

section("S5. Hawksbee's argument (5.15)")
# air exhausted weighs v/800 of a bottle of volume v; compressing the bottle by v/12000 adds v/12000 to its weight in water
vv, c = sp.symbols("v c", positive=True)
air = vv / 800
comp = vv * c           # c = 1/12000
share = sp.simplify((comp / air).subs(c, sp.Rational(1, 12000)))
check(share == sp.Rational(1, 15), "compression 1/12000 is 1/15 of the weight of the air exhausted")
check(800 * sp.Rational(15, 14) == sp.Rational(6000, 7) and abs(float(800 * sp.Rational(15, 14)) - 857.142857) < 1e-6, "800 x 15/14 = 857.14 (Cavendish: more than 857)")

print("\nep51_sympy.py: %d checks" % N_CHECKS)
print("PASS")
