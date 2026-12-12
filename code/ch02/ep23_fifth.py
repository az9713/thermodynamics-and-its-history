# code/ch02/ep23_fifth.py -- every number and derivation of episode 2.3 (ch02/ep23.md):
# Papin, Acta Eruditorum, September 1688, pp. 497 to 501, "the fifth of air".
# Exact arithmetic with fractions.Fraction; SymPy for the derivations (2.44) to (2.47), (2.49);
# float only for logarithms and square roots (marked).
# Data typed inline from EVIDENCE.md REPORT 7.1 (page map P1688, P1690) and from the page
# images read for this episode (s1id13206540 leaves 524 to 527; s1id13206560 leaf 436).
# Run from ROOT:  python -X utf8 code/ch02/ep23_fifth.py      (prints PASS at the end)
from fractions import Fraction as F
from math import log, sqrt
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


# ---------------------------------------------------------------------------
print("== A. Printed data (1688 pp. 498 to 500; 1690 p. 410) ==")
r_P = F(1, 5)            # "quintam circiter partem aeris" (1688 p. 499)
EFFECT = 150             # "circiter 150 librarum, ad altitudinem unius pedis" (1688 p. 500)
FULL = 300               # "300 librae debuissent attolli" (1690 p. 410; not printed in 1688)
START_MIN = 200          # "ducentarum & amplius librarum" (1688 p. 500)
GRANA = 15               # "15 granis pulveris pyrii" (1688 p. 499)
D_AA = 5                 # AA "diameter 5 digitorum" (1688 p. 498)
H_AA, H_BB = 16, 2       # AA "altitudo est 16"; BB "altitudo est 2 ferme dig." (p. 498)
NOV_LB, NOV_PES = 15, 16 # Novellae: "semuncia ... quindecim tantum libras ad altitudinem sedecim pedum"

# (2.41) the force at the start
start = (1 - r_P) * FULL
check(start == 240 and start >= START_MIN, "(2.41) 4/5 x 300 = 240 >= 200")
print("(2.41) force at the start (1 - 1/5) x 300 =", start, "lb; printed 'ducentarum & amplius'")

# (2.48) Papin's effect against the full effect
check(F(EFFECT, FULL) == F(1, 2), "(2.48) 150/300 = 1/2")
print("(2.48) 150/300 =", F(EFFECT, FULL))

# (2.52) the stroke cannot exceed the height of AA less the height of the piston BB
stroke_max = H_AA - H_BB
check(stroke_max == 14, "(2.52) 16 - 2 = 14 digiti")
print("(2.52) largest stroke 16 - 2 =", stroke_max, "digiti (reading 16 as digiti)")

# ---------------------------------------------------------------------------
print("\n== B. The lemma (2.44), (2.45) by SymPy ==")
r, u, s, h, Lam = sp.symbols("r u s h Lambda", positive=True)
# (2.44): air left at pressure p0*r/(1-u) by (H); net force Lambda*(1 - r/(1-u))
force = Lam * (1 - r / (1 - u))
# check the pressure of the air left: p*V = p0*(r*V0) with V = V0*(1-u)
p0, V0 = sp.symbols("p0 V0", positive=True)
p_left = sp.solve(sp.Eq(sp.Symbol("p") * V0 * (1 - u), p0 * r * V0), sp.Symbol("p"))[0]
check(sp.simplify(p_left - p0 * r / (1 - u)) == 0, "(2.44) p = p0 r/(1-u) by (H)")
check(sp.simplify(force.subs(u, 0) - Lam * (1 - r)) == 0, "(2.44) force at u = 0 is (1-r) Lambda")
# zero of the force
check(sp.solve(sp.Eq(force, 0), u) == [1 - r], "(2.44) force = 0 at u = 1 - r")
# (2.45): work = integral over the stroke, dx = h du
W_claim = Lam * h * (s + r * sp.log(1 - s))
# fundamental theorem: W(0) = 0 and dW/ds = h * force(s) on 0 <= s < 1
check(W_claim.subs(s, 0) == 0 and sp.simplify(sp.diff(W_claim, s) - h * force.subs(u, s)) == 0,
      "(2.45) W(s) = Lambda h [s + r ln(1-s)]")
# and a numerical quadrature at r = 1/5, s = 4/5 (float)
num = sp.Integral((1 - sp.Rational(1, 5) / (1 - u)), (u, 0, sp.Rational(4, 5))).evalf(20)
check(close(num, 0.8 - log(5) / 5, 1e-12), "(2.45) quadrature agrees at r = 1/5, s = 4/5")
dW = sp.diff(W_claim, s)
check(sp.simplify(dW - Lam * h * (1 - r / (1 - s))) == 0, "(2.45) W'(s)")
check(sp.solve(sp.Eq(dW, 0), s) == [1 - r], "(2.45) W'(s) = 0 at s* = 1 - r")
d2W = sp.diff(W_claim, s, 2)
check(sp.simplify(d2W + Lam * h * r / (1 - s) ** 2) == 0, "(2.45) W'' = -Lambda h r/(1-s)^2 < 0")
Wmax = sp.simplify(W_claim.subs(s, 1 - r) / (Lam * h))
check(sp.simplify(Wmax - (1 - r + r * sp.log(r))) == 0, "(2.45) Wmax/(Lambda h) = 1 - r + r ln r")
# W -> -infinity as s -> 1
check(sp.limit(s + r * sp.log(1 - s), s, 1, "-") == -sp.oo, "(2.45) W -> -oo as s -> 1")
# 1 - r + r ln r is positive and below 1 for 0 < r < 1: g(r) = 1 - r + r ln r, g(1) = 0, g'(r) = ln r < 0
g = 1 - r + r * sp.log(r)
check(sp.simplify(sp.diff(g, r) - sp.log(r)) == 0 and g.subs(r, 1) == 0, "g'(r) = ln r, g(1) = 0")
check(sp.limit(g, r, 0, "+") == 1, "g(0+) = 1")
print("W(s) = Lambda h [s + r ln(1-s)]; s* = 1 - r; Wmax = Lambda h (1 - r + r ln r)")

# ---------------------------------------------------------------------------
print("\n== C. (2.46) Papin's fifth; (2.47) Huygens's sixth; (2.51) the other reading ==")
W5 = float(sp.Rational(4, 5) - sp.log(5) / 5)          # float: log
check(close(W5, 0.4781, 0.00005), "(2.46) 4/5 - (1/5) ln 5 = 0.4781")
print("(2.46) r = 1/5: s* = 4/5; Wmax/(Lambda h) =", round(W5, 5))
tab = {}
for x in (F(1, 2), F(3, 5), F(7, 10), F(3, 4), F(4, 5)):
    tab[x] = float(x) + 0.2 * log(1 - float(x))          # float: log
check(close(tab[F(1, 2)], 0.3614, 0.00005) and close(tab[F(3, 5)], 0.4167, 0.00005)
      and close(tab[F(7, 10)], 0.4592, 0.00005) and close(tab[F(3, 4)], 0.4727, 0.00005)
      and close(tab[F(4, 5)], 0.4781, 0.00005), "(2.46) table at s = .5, .6, .7, .75, .8")
print("     table:", {str(k): round(v, 4) for k, v in tab.items()})
# the force fraction along the stroke, 1 - r/(1-u), r = 1/5
ff = {x: 1 - F(1, 5) / (1 - x) for x in (F(0), F(1, 4), F(1, 2), F(3, 4), F(4, 5))}
check(ff[F(0)] == F(4, 5) and ff[F(1, 2)] == F(3, 5) and ff[F(3, 4)] == F(1, 5) and ff[F(4, 5)] == 0,
      "(2.44) force fractions 4/5, 3/5, 1/5, 0 at u = 0, 1/2, 3/4, 4/5")
check(ff[F(1, 4)] == F(11, 15), "(2.44) 11/15 at u = 1/4")
print("     force fraction at u = 0, 1/4, 1/2, 3/4, 4/5:", [str(v) for v in ff.values()])
work_lbft = W5 * FULL
check(close(work_lbft, 143.4, 0.05), "(2.46) 0.4781 x 300 = 143.4 lb pes")
mean_force = W5 / 0.8 * FULL
check(close(mean_force, 179.3, 0.05), "(2.46) mean force over the best stroke 179.3 lb")
rel = (0.5 - W5) / 0.5
check(close(rel, 0.0438, 0.00005), "(2.46) 0.4781 is 4.38 % below 1/2")
check(close((0.5 - W5) / W5, 0.0458, 0.00005), "Fig. 2.12 caption: 1/2 is 4.58 % above 0.4781")
print("     x 300 lb x 1 pes =", round(work_lbft, 1), "; mean force over 4/5 pes =", round(mean_force, 1),
      "lb; below 1/2 by", round(100 * rel, 2), "%")
# (2.51) the other reading: compare with the void over the same stroke s* (not the whole stroke)
other = W5 / 0.8
check(close(other, 0.5976, 0.00005), "(2.51) 0.4781/0.8 = 0.5976")
print("(2.51) over the same stroke 4/5:", round(other, 4))
W6 = float(sp.Rational(5, 6) + sp.log(sp.Rational(1, 6)) / 6)   # float: log
check(close(W6, 0.5347, 0.00005), "(2.47) r = 1/6: 0.5347")
check(1 - F(1, 6) == F(5, 6), "(2.47) s* = 5/6")
print("(2.47) r = 1/6: s* = 5/6; Wmax/(Lambda h) =", round(W6, 5), "; over the stroke 5/6:", round(W6 / (5 / 6), 4))
check(close(W6 / (5 / 6), 0.6416, 0.00005), "(2.47) 0.5347/(5/6) = 0.6416")

# ---------------------------------------------------------------------------
print("\n== C2. (2.53) how the best work depends on r ==")
# g(r) = 1 - r + r ln r; g'(r) = ln r (checked above). At r = 1/5: ln(1/5) = -1.6094
check(close(log(0.2), -1.6094, 0.00005), "(2.53) g'(1/5) = ln(1/5) = -1.6094")
# the r for which g(r) = 1/2 exactly ("subduplum" read as exact), by bisection on (0.1, 0.3); g decreasing
lo, hi = 0.1, 0.3
for _ in range(100):
    mid = (lo + hi) / 2
    if 1 - mid + mid * log(mid) > 0.5:      # float: log
        lo = mid
    else:
        hi = mid
check(close(lo, 0.1867, 0.00005), "(2.53) g(r) = 1/2 at r = 0.1867")
check(close(1 / lo, 5.357, 0.0005), "(2.53) 1/0.1867 = 5.357")
g15 = 1 - 0.15 + 0.15 * log(0.15); g25 = 1 - 0.25 + 0.25 * log(0.25)
check(close(g15, 0.5654, 0.00005) and close(g25, 0.4034, 0.00005), "(2.53) g(0.15) = 0.5654, g(0.25) = 0.4034")
print("(2.53) g'(1/5) =", round(log(0.2), 4), "; g(r) = 1/2 at r =", round(lo, 4), "= 1/", round(1 / lo, 3),
      "; g(0.15) =", round(g15, 4), "; g(0.25) =", round(g25, 4))

print("\n== D. (2.49) 'decuplum' and (2.50) Papin's units ==")
S = sp.symbols("S", positive=True)    # grana in one semuncia
ratio = (sp.Rational(EFFECT * 1, GRANA)) / (sp.Rational(NOV_LB * NOV_PES) / S)
check(sp.simplify(ratio - S / 24) == 0, "(2.49) ratio = S/24")
check(sp.solve(sp.Eq(ratio, 10), S) == [240], "(2.49) ratio 10 iff S = 240 grana")
check(F(EFFECT, GRANA) == 10 and NOV_LB * NOV_PES == 240, "(2.49) 10 libra-pes a granum; 240 libra-pes a semuncia")
check(8 * 60 / 2 == 240, "(2.49) apothecaries: 8 drachms x 60 grains / 2 = 240 grains in half an ounce")
print("(2.49) Papin 150 x 1 / 15 =", F(EFFECT, GRANA), "libra-pes a granum; Novellae 15 x 16 =", NOV_LB * NOV_PES,
      "libra-pes a semuncia; ratio S/24 = 10 iff S = 240")
D300 = D_AA * sqrt(2000 / 300)                                 # float: sqrt
check(close(D300, 12.91, 0.005), "(2.50) 5 sqrt(2000/300) = 12.91")
print("(2.50) 1 pes = 5 sqrt(2000/300) =", round(D300, 3), "digiti")
check(close(stroke_max / D300, 1.084, 0.0005), "(2.52) 14 digiti = 1.084 pes at 12.91")
print("(2.52) 14 digiti at 12.91 digiti a pes =", round(stroke_max / D300, 3), "pes")

print("\n== E. Numbers stated in the text of ep23.md ==")
check(close(1 - 0.47811, 0.5219, 0.00005), "1 - 0.4781 = 0.5219 of the work lost")
check(close(abs(log(0.2)) * 0.01, 0.016, 0.0005), "dr = 0.01 changes Wmax/(Lambda h) by 0.016")
check(close(0.2 - 0.18668, 0.0133, 0.00005), "1/5 - 0.1867 = 0.0133")
print("1 - 0.4781 = 0.5219 ; 1.6094 x 0.01 = 0.016 ; 0.2 - 0.1867 = 0.0133")

print("\n", N, "checks.  PASS")
