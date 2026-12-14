"""Numbers of Clausius 1857 (Ann. 100): exact fractions; FLAG where printed and recomputed differ. Prints PASS last."""
from fractions import Fraction as F
import math
def rt(x):  # square root as float of a Fraction
    return math.sqrt(float(x))
rows = []
# (a) the constant of eq. (7) with the print's inputs (p. 376)
c7 = 3 * F("9.80896") * 10333 * F("0.7733")
print("3 g p v0 =", float(c7), " printed 235130 ; difference", float(c7 - 235130))
if abs(float(c7) - 235130) > 1:
    print("FLAG constant 235130 (p. 376): recomputed %.2f, difference %.2f (last printed digit is the tens digit)" % (float(c7), float(c7) - 235130))
# where could 235130 come from? v0 from Regnault's litre of air at Paris (ch14-air.md: 1,293187 g), and the atmosphere from mercury 13,59602 (ch14)
v_reg = 1 / F("1.293187")          # m3 per kg
print("1/1.293187 = %.6f m3/kg (print: 0.7733)" % float(v_reg))
print("3 g p v with v = 1/1.293187: %.2f (printed 235130)" % float(3 * F("9.80896") * 10333 * v_reg))
print("atmosphere from 0.76 m x 13596.02 kg/m3 = %.2f kg/m2 (print: 10333)" % float(F("0.76") * F("13596.02")))
assert abs(float(3 * F("9.80896") * 10333 * v_reg) - 235130) < 1  # agent's finding: the print's constant agrees with v0 unrounded
# u at the freezing point = sqrt(constant/273) / sqrt(rho)
k_exact = rt(c7)          # u = sqrt(c7) * sqrt(T/(273 rho)); at T = 273: u = sqrt(c7/rho)
k_print = rt(F(235130))
print("485 check: sqrt(c7) = %.4f ; sqrt(235130) = %.4f ; printed 485" % (k_exact, k_print))
assert round(k_exact) == 485 and round(k_print) == 485
# (b) speeds: densities against air from chapter 14 (Regnault; ch14-air.md lines 415-417 (OCR) and ch14-gases.md line 223 (IMG p. 303)); NOT printed in Clausius
dens = {
    "Sauerstoff (O)": (F("1.10563"), F("1.1056"), 461),
    "Stickstoff (N)": (F("0.97137"), F("0.9713"), 492),
    "Wasserstoff (H)": (F("0.06926"), F("0.0692"), 1844),
}
print("\nR2 table (T = 273, so u = k / sqrt(rho))")
print("gas | printed | 485/sqrt(rho4) | k_exact/sqrt(rho5) | k_exact/sqrt(rho4) | diff (exact5 - printed)")
flags = 0
for g, (r5, r4, pr) in dens.items():
    a = 485 / rt(r4)
    b = k_exact / rt(r5)
    c = k_exact / rt(r4)
    d = b - pr
    f = abs(d) > 1.0
    flags += f
    print("%s | %d | %.2f | %.2f | %.2f | %+.2f %s" % (g, pr, a, b, c, d, "FLAG" if f else ""))
# (c) K/H
print("\nR3: K/H = (3/2)(gamma'/gamma - 1)")
def kh(x):
    return F(3, 2) * (F(x) - 1)
print("1.421 ->", kh("1.421"), "=", float(kh("1.421")), " printed 0.6315 ; exact:", kh("1.421") == F("0.6315"))
print("sensitivity table (agent's table of sensitivity, not a claim about the past):")
for lab, x in [("print 1.421", "1.421"), ("ch11 Clement-Desormes 1.354", "1.354"), ("ch11 Laplace 1.3748", "1.3748"), ("ch11 Laplace 1.4254", "1.4254"),
               ("ch11 1.5 (Laplace's first value)", "1.5")]:
    print("  %-34s K/H = %s = %.5f" % (lab, kh(x), float(kh(x))))
# H/K and the share of inner motion
print("1 - K/H at 1.421 = %.4f ; H/K = %.4f" % (1 - 0.6315, 1 / 0.6315))
# (d) R4 arithmetic of p. 369: molecules per volume: 1 vol O2 + 2 vol N2 -> mixture 3 units; compound N2O: molecules halve? print says 3:2
n_mix = 1 + 2          # volume units of 2-atom molecules before
n_cmp = 2              # molecules of 3 atoms: atoms 2 + 4 = 6 atoms / 3 = 2 molecules per ... in volume units
atoms = 2 * 1 + 2 * 2  # 2 atoms O per vol O2, 2 atoms N per vol N2 x2 -> 2 + 4 = 6 atoms
print("\nR4 arithmetic p. 369: atoms = %d; molecules before = %d (2 atoms each) ; after = %d (3 atoms each); ratio %s" % (atoms, atoms // 2, atoms // 3, F(atoms // 2, atoms // 3)))
assert F(atoms // 2, atoms // 3) == F(3, 2)
# the p. 368 rule: 1:1 compound from 2-atom gases: molecules 2 atoms per molecule -> volume ratio 2:1 expected, none observed
print("p. 368: equal volumes combine without contraction; rule gives 2 : 1 ->", F(2, 1))
# (e) the unit: 1 At = 10333 kg/m^2 (print) ; p.376
print("PASS")
