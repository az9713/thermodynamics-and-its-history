"""Chapter 14, episode 14.9 (Paris, 1870; tome 3, pp. 555 to 575, 677 to 679): every number printed in ch14/ep149.md.
Run from ROOT:   python -X utf8 -I code/ch14/ep149_numbers.py          (last line PASS)
Standalone: inline data (Regnault, Relation des experiences, tome 3, 1870), Fractions, math, SymPy.
The modern constants are inlined from code/ch14/ch14_modern_values.py (NIST SP 811, Appendix B.8 and B.9, and G = 9.80665).
Sections: A the speed of sound and m; B the constants of p. 555 and the speed 279,955; C the closed rectangle (Layer 1, steps 1 to 4, worked example);
D Layer 2 (SymPy); E the value of E and its sensitivities; F the comparisons with other values of m and with the modern value;
G the intensity series of pp. 557 and 558; H the passage on Joule and Thomson (tables of Verdet)."""
import math
from fractions import Fraction as F
import sympy as sp

FAILS = []
N = 0


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def near(label, got, want, tol):
    truth(label + " (got %r, want %r)" % (got, want), abs(float(got) - float(want)) <= tol)


def pct(a, b):
    """a against b, in per cent."""
    return (float(a) / float(b) - 1) * 100


# printed constants (p. 555 and p. 574)
g, varpi, b, alpha, H, M, c = 9.8088, 13595.93, 1.293187, 0.00367, 10333, 1.293187, 0.2377
V06, V07, vN = 330.6, 330.7, 279.955
m_print, E_print = 1.3945, 436.08


def E_of(m, c=c, al=alpha, Hh=H, Mm=M):
    return Hh * al / (Mm * c * (1 - 1 / m))


# ---------------------------------------------------------------- A. the speed of sound and m
truth("A: tome 3 (1870) is 8 years after tome 2 (1862) and 17 years after the note of 1853", 1870 - 1862 == 8 and 1870 - 1853 == 17)
m_exact = (V06 / vN) ** 2
near("A: m = (330,6/279,955)^2 = 1,39453", m_exact, 1.39453, 5e-6)
truth("A: the print 1,3945 is m_exact rounded to four decimals", round(m_exact, 4) == m_print)
lo = ((V06 - 0.05) / (vN + 0.0005)) ** 2
hi = ((V06 + 0.05) / (vN - 0.0005)) ** 2
near("A: with the half-units 0,05 and 0,0005 m lies from 1,3941 ...", lo, 1.39411, 5e-6)
near("A: ... to 1,3950", hi, 1.39496, 5e-6)
truth("A: the print 1,3945 lies inside that interval", lo < m_print < hi)
near("A: the free-air mean 330,7 is 0,1 m/s (0.03 per cent) above the limit speed 330,6", pct(V07, V06), 0.0302, 0.001)
near("A: 330,7 in the same formula would give m = 1,3954", (V07 / vN) ** 2, 1.39538, 5e-6)
print("A. m = %.5f; half-unit interval %.5f to %.5f" % (m_exact, lo, hi))

# ---------------------------------------------------------------- B. the constants of p. 555
H_mercury = varpi * 0.760
near("B: H = 13595,93 x 0,760 = 10332,91, which the print writes 10333 k", H_mercury, 10332.9068, 5e-4)
truth("B: 10333 is 10332,91 rounded to the unit", round(H_mercury) == H)
vN_calc = math.sqrt(g * varpi * 0.760 / b)
near("B: sqrt(g varpi 0,760 / b) with the printed g, varpi, b is 279,9552", vN_calc, 279.9552, 5e-4)
near("B: it differs from the printed 279,955 by 0,0002", vN_calc - vN, 0.0002, 5e-4)
near("B: with g = 9,8087 (the value that 279,955 would imply with H = 10333) the root is 279,9538", math.sqrt(9.8087 * varpi * 0.760 / b), 279.9538, 5e-4)
near("B: with H = 10333 and g = 9,8088 the root is 279,9565", math.sqrt(g * 10333 / b), 279.9565, 5e-4)
near("B: with the standard g = 9,80665 and H = 10333 the root is 279,9258", math.sqrt(9.80665 * 10333 / b), 279.9258, 5e-4)
print("B. sqrt(g varpi 0,760/b) = %.4f" % vN_calc)

# ---------------------------------------------------------------- C. the closed rectangle (Layer 1)
# the gas of weight M occupies 1 m3 at 0 degrees under H; A=(p,v), D=(p',v), B=(p',v'), C=(p,v'); p v = H (1 + alpha t)
Hf, al, Mf, cf = F(10333), F("0.00367"), F("1.293187"), F("0.2377")
mf = F("1.3945")
cp_ = cf / mf                      # c' = c / m
p, p2 = Hf, Hf * F(6, 5)           # p' = 1,2 H
v, v2 = F(1), F(11, 10)            # v' = 1,1 m3
temp = lambda pp, vv: (pp * vv / Hf - 1) / al
tA, tD, tB, tC = temp(p, v), temp(p2, v), temp(p2, v2), temp(p, v2)
truth("C: A is at 0 degrees (p = H, v = 1)", tA == 0)
near("C: t' = (1,2 - 1)/alpha = 54,50 at D", float(tD), 54.4959, 1e-3)
near("C: t'' = 0,32/alpha = 87,19 at B", float(tB), 87.1935, 1e-3)
near("C: t''' = 0,1/alpha = 27,25 at C", float(tC), 27.2480, 1e-3)
q1 = Mf * cp_ * (tD - tA)          # step 1, heat given, equation (3)
q2 = Mf * cf * (tB - tD)           # step 2, equation (4)
q3 = Mf * cp_ * (tB - tC)          # step 3, heat taken away, equation (5)
q4 = Mf * cf * (tC - tA)           # step 4, equation (6)
truth("C: (3) q = (M/(H alpha)) c' v (p'-p)", q1 == Mf / (Hf * al) * cp_ * v * (p2 - p))
truth("C: (4) q' = (M/(H alpha)) c p' (v'-v)", q2 == Mf / (Hf * al) * cf * p2 * (v2 - v))
truth("C: (5) q'' = (M/(H alpha)) c' v' (p'-p)", q3 == Mf / (Hf * al) * cp_ * v2 * (p2 - p))
truth("C: (6) q''' = (M/(H alpha)) c p (v'-v)", q4 == Mf / (Hf * al) * cf * p * (v2 - v))
Q = q1 + q2 - q3 - q4              # equation (7)
truth("C: (7) Q = M (c - c') (p'-p)(v'-v) / (H alpha)", Q == Mf * (cf - cp_) * (p2 - p) * (v2 - v) / (Hf * al))
T = p2 * (v2 - v) - p * (v2 - v)   # work out minus work back, equation (8)
truth("C: (8) T = (p'-p)(v'-v)", T == (p2 - p) * (v2 - v))
near("C: area of the rectangle (p'-p)(v'-v) = 206,66 kg m", float(T), 206.66, 1e-3)
near("C: Q = q + q' - q'' - q''' = 0,47390 kcal, positive", float(Q), 0.47390, 5e-5)
for lab, q in (("q", q1), ("q'", q2), ("q''", q3), ("q'''", q4)):
    print("C.", lab, "= %.5f" % float(q))
near("C: q = 12,0126 kcal given at step 1", float(q1), 12.0126, 5e-4)
near("C: q' = 10,0509 kcal given at step 2", float(q2), 10.0509, 5e-4)
near("C: q'' = 13,2138 kcal taken away at step 3", float(q3), 13.2138, 5e-4)
near("C: q''' = 8,3758 kcal taken away at step 4", float(q4), 8.3758, 5e-4)
truth("C: q + q' - q'' - q''' = Q (signs of p. 564)", q1 + q2 - q3 - q4 == Q)
E_rect = float(T / Q)
near("C: T/Q = 436,0874 for this rectangle", E_rect, 436.0874, 5e-4)
near("C: the same ratio for a second rectangle (p' = 1,5 H, v' = 1,3 m3)", float(((F(3, 2) * Hf - Hf) * (F(13, 10) - 1)) /
     (Mf * (cf - cp_) * (F(3, 2) * Hf - Hf) * (F(13, 10) - 1) / (Hf * al))), 436.0874, 5e-4)
truth("C: Q > 0 while p' > p and v' > v, and Q is zero when either side is zero", Q > 0 and Mf * (cf - cp_) * 0 * (v2 - v) / (Hf * al) == 0)
near("C: the net heat 0,4739 is 3,9 per cent of the heat given at leg 1 (12,0126)", float(Q / q1) * 100, 3.945, 0.005)
near("C: the four heats run from 8,38 to 13,21 units of heat", float(min(q1, q2, q3, q4)), 8.3758, 5e-4)
near("C:   13,21", float(max(q1, q2, q3, q4)), 13.2138, 5e-4)
Q_c1 = Mf * (cf - cp_ * F("1.01")) * (p2 - p) * (v2 - v) / (Hf * al)
near("C: a rise of 1 per cent in c' alone changes Q by -2,5 per cent", float(Q_c1 / Q - 1) * 100, -2.535, 0.005)
near("C: c' = c/m = 0,17046", float(cp_), 0.17046, 5e-6)
near("C: the table of the worked example: p' = 1,2 H = 12 399,6", float(p2), 12399.6, 1e-9)
print("C. T = %.2f kg m, Q = %.5f kcal, T/Q = %.4f" % (float(T), float(Q), E_rect))

# ---------------------------------------------------------------- D. Layer 2 (SymPy): the same Q, and E as c_p - c_v = R/J
Ms, cs, cps, Hs, als, pa, pb, va, vb = sp.symbols("M c cprime H alpha p pp v vv", positive=True)
tt = lambda P, V_: (P * V_ / Hs - 1) / als
Q_sym = (Ms * cps * (tt(pb, va) - tt(pa, va)) + Ms * cs * (tt(pb, vb) - tt(pb, va))
         - Ms * cps * (tt(pb, vb) - tt(pa, vb)) - Ms * cs * (tt(pa, vb) - tt(pa, va)))
truth("D: SymPy: Q = M(c - c')(p'-p)(v'-v)/(H alpha)", sp.simplify(Q_sym - Ms * (cs - cps) * (pb - pa) * (vb - va) / (Hs * als)) == 0)
ms = sp.symbols("m", positive=True)
E_sym = ((pb - pa) * (vb - va)) / Q_sym
truth("D: SymPy: T/Q = H alpha / (M c (1 - 1/m)) when c' = c/m",
      sp.simplify(E_sym.subs(cps, cs / ms) - Hs * als / (Ms * cs * (1 - 1 / ms))) == 0)
# first law, reading E as J: for an ideal gas with u = M c' T, the rectangle has dU = 0, so Q = W, and c - c' = (p v / T) / (J M ...)
R_m = Hf * al / Mf                 # kg m per kg per degree, p v / (M T') with T' = 1/alpha + t
near("D: R = H alpha / M = 29,3245 kg m per kg per degree", float(R_m), 29.3245, 5e-4)
near("D: c - c' = c (1 - 1/m) = 0,06724 kcal per kg per degree", float(cf * (1 - 1 / mf)), 0.067244, 5e-6)
near("D: R / (c - c') = 436,0874 kg m per kcal", float(R_m / (cf * (1 - 1 / mf))), 436.0874, 5e-4)
near("D: 1/alpha = 272,48 degrees", 1 / float(al), 272.4796, 5e-4)
print("D. R = %.4f, c - c' = %.6f" % (float(R_m), float(cf * (1 - 1 / mf))))

# ---------------------------------------------------------------- E. the value of E and its sensitivities
near("E: E = H alpha/(M c (1-1/m)) with the printed constants and m = 1,3945 is 436,0874", E_of(m_print), 436.0874, 5e-4)
truth("E: 436,0874 rounds to 436,09, not to the printed 436,08 (they differ by 0,0074)", round(E_of(m_print), 2) == 436.09 and abs(E_of(m_print) - E_print) < 0.0075 + 1e-9)
near("E: with m = 1,39453 (not rounded) E is 436,0601, which rounds to 436,06", E_of(m_exact), 436.0601, 5e-4)
near("E: with c = 0,2375 (1862) E is 436,4546, 0,3673 above", E_of(m_print, c=0.2375), 436.4546, 5e-4)
near("E:   that is 0,084 per cent", pct(E_of(m_print, c=0.2375), E_of(m_print)), 0.0842, 5e-4)
near("E: with c = 0,23771 E is 436,0690", E_of(m_print, c=0.23771), 436.0690, 5e-4)
near("E: with alpha = 0,003665 E is 435,4932, 0,14 per cent below", E_of(m_print, al=0.003665), 435.4932, 5e-4)
near("E:   that is 0,136 per cent below", pct(E_of(m_print, al=0.003665), E_of(m_print)), -0.136, 5e-4)
near("E: with alpha = 1/273,15 = 0,0036610 (the ideal gas) E is 435,0170", E_of(m_print, al=1 / 273.15), 435.0170, 5e-4)
near("E:   that is 0,25 per cent below", pct(E_of(m_print, al=1 / 273.15), E_of(m_print)), -0.2457, 5e-4)
near("E: d ln E / d ln m = -1/(m - 1) = -2,535", -1 / (m_print - 1), -2.5349, 5e-4)
near("E: d ln E / d ln V0 = -2/(m - 1) = -5,070 (m is the square of the speed)", -2 / (m_print - 1), -5.0697, 5e-4)
near("E: with V0 = 330,5 (0,1 m/s lower) E is 436,7300", E_of((330.5 / vN) ** 2), 436.7300, 5e-4)
near("E: with V0 = 330,7 (0,1 m/s higher; the free-air mean) E is 435,3928", E_of((330.7 / vN) ** 2), 435.3928, 5e-4)
near("E: 0,1 m/s in V0 moves E by +0,64 (lower speed)", E_of((330.5 / vN) ** 2) - E_of(m_print), 0.6426, 5e-4)
near("E:   and by -0,69 (higher speed)", E_of(m_print) - E_of((330.7 / vN) ** 2), 0.6946, 5e-4)
print("E. E(low m) = %.3f, E(high m) = %.3f" % (E_of(lo), E_of(hi)))
near("E: changes in the table: c = 0,2375 gives +0,3672", E_of(m_print, c=0.2375) - E_of(m_print), 0.3672, 5e-4)
near("E:   c = 0,23771 gives -0,0183", E_of(m_print, c=0.23771) - E_of(m_print), -0.0183, 5e-4)
near("E:   m not rounded gives -0,0273", E_of(m_exact) - E_of(m_print), -0.0273, 5e-4)
near("E:   alpha = 0,003665 gives -0,5941", E_of(m_print, al=0.003665) - E_of(m_print), -0.5941, 5e-4)
near("E:   alpha = 1/273,15 gives -1,0704", E_of(m_print, al=1 / 273.15) - E_of(m_print), -1.0704, 5e-4)
near("E:   low m gives +0,3113", E_of(lo) - E_of(m_print), 0.3113, 5e-4)
near("E:   high m gives -0,3653", E_of(hi) - E_of(m_print), -0.3653, 5e-4)
near("E: 1 per cent of V0 is 5,07 per cent of E, 22,1 kg m", 436.0874 * 0.0507, 22.1, 0.05)
near("E: 0,1 m/s is 0,147 and 0,159 per cent of E", (E_of((330.5 / vN) ** 2) - E_of(m_print)) / E_of(m_print) * 100, 0.147, 0.001)
near("E:   0,159", (E_of(m_print) - E_of((330.7 / vN) ** 2)) / E_of(m_print) * 100, 0.159, 0.001)
near("E: the effect of c (0,3672) is 0,57 of the effect of 0,1 m/s lower (0,6426)", 0.3672 / 0.6426, 0.571, 0.001)
near("E: the 0,0074 between the computed and the printed E is 0,0017 per cent", 0.0074 / 436.08 * 100, 0.0017, 0.0001)
near("E: the 436,1 of p. 888 is 0,02 above the 436,08 of p. 574", 436.1 - E_print, 0.02, 1e-9)
near("E: at the low end of m (1,39411) E is 436,3987", E_of(lo), 436.3987, 5e-4)
near("E: at the high end of m (1,39496) E is 435,7221", E_of(hi), 435.7221, 5e-4)
near("E: the interval of m of A therefore gives E from 435,72 to 436,40 (a width of 0,68 kg m)", E_of(lo) - E_of(hi), 0.6765, 5e-4)

# ---------------------------------------------------------------- F. comparisons
G = 9.80665
KCAL = {"IT": 4186.8, "th": 4184.0, "mean": 4190.02}
kgm = {k: v_ / G for k, v_ in KCAL.items()}
near("F: modern kg m per unit of heat (IT) 426,93", kgm["IT"], 426.935, 5e-3)
near("F: (thermochemical) 426,65", kgm["th"], 426.649, 5e-3)
near("F: (mean) 427,26", kgm["mean"], 427.263, 5e-3)
for k, want in (("IT", 2.14), ("th", 2.21), ("mean", 2.06)):
    near("F: 436,08 is %.2f per cent above the modern %s value" % (want, k), pct(E_print, kgm[k]), want, 0.006)
near("F: Mayer's 365 is 14,51 per cent below the modern (IT) value", pct(365, kgm["IT"]), -14.51, 0.006)
near("F: Joule's 425 is 0,45 per cent below", pct(425, kgm["IT"]), -0.45, 0.006)
near("F: Carnot's 370,37 is 13,25 per cent below", pct(1000 / 2.70, kgm["IT"]), -13.25, 0.006)
near("F: 436,08 is 11,08 above 425 and 71,08 above 365", E_print - 425, 11.08, 1e-9)
near("F:   71,08", E_print - 365, 71.08, 1e-9)
near("F: 436,08 is 2,61 per cent above 425 (Dumas 1881: 'un peu plus fort')", pct(E_print, 425), 2.607, 0.005)
near("F: 436,08 is 17,7 per cent above 370,37 and 19,5 per cent above 365", pct(E_print, 1000 / 2.70), 17.74, 0.01)
near("F:   19,47", pct(E_print, 365), 19.47, 0.01)
mm_need = {k: 1 / (1 - H * alpha / (M * c * kgm[k])) for k in kgm}
near("F: the m that would give the modern (IT) value with the same c, alpha, M, H is 1,4064", mm_need["IT"], 1.40639, 5e-5)
near("F:   thermochemical 1,4068; mean 1,4060", mm_need["th"], 1.40678, 5e-5)
near("F:   mean", mm_need["mean"], 1.40596, 5e-5)
near("F: 1,4064 is 0,0119 above the print's 1,3945 (0,85 per cent)", mm_need["IT"] - m_print, 0.0119, 5e-4)
near("F:   0,85 per cent", pct(mm_need["IT"], m_print), 0.853, 0.005)
others = {"Clement and Desormes": 1.35, "Gay-Lussac and Welter": 1.37, "Masson": 1.42, "Cazin": 1.41}
want_pct = {"Clement and Desormes": 3.30, "Gay-Lussac and Welter": 1.79, "Masson": -1.80, "Cazin": -1.10}
want_E = {"Clement and Desormes": 475.85, "Gay-Lussac and Welter": 456.79, "Masson": 417.10, "Cazin": 424.27}
for k, mv in others.items():
    near("F: p. 557: %s m = %.2f; 1,3945 is %.2f per cent from it" % (k, mv, want_pct[k]), pct(m_print, mv), want_pct[k], 0.006)
    near("F:   E with m = %.2f is %.2f" % (mv, want_E[k]), E_of(mv), want_E[k], 0.006)
near("F: m = 1,3748 (Laplace 1822 and 1823, chapter 11) is 1,43 per cent below 1,3945; E with it is 452,52", pct(m_print, 1.3748), 1.433, 0.006)
near("F:   E", E_of(1.3748), 452.52, 0.006)
near("F: Dulong's printed 1,421 (chapter 12): 1,3945 is 1,86 per cent below; E with it is 416,40", pct(m_print, 1.421), -1.865, 0.006)
near("F:   E", E_of(1.421), 416.40, 0.006)
near("F: the 0,0197 and 0,0265 of the frame: 1,3945 - 1,3748 = 0,0197; 1,421 - 1,3945 = 0,0265", m_print - 1.3748, 0.0197, 1e-9)
near("F:   0,0265", 1.421 - m_print, 0.0265, 1e-9)
near("F: the spread of the m of the table, 1,35 to 1,421, is 0,071, which is 5,09 per cent of 1,3945", (1.421 - 1.35) / m_print * 100, 5.09, 0.005)
near("F: the spread of E, 475,85 to 416,40, is 59,45 kg m", E_of(1.35) - E_of(1.421), 59.45, 0.01)
near("F:   13,63 per cent of 436,08", (E_of(1.35) - E_of(1.421)) / E_print * 100, 13.63, 0.01)
near("F: 436,08 is 17,74 per cent above 370,37", pct(E_print, 1000 / 2.70), 17.74, 0.01)
print("F. E(1,35) = %.2f, E(1,37) = %.2f, E(1,41) = %.2f, E(1,42) = %.2f" % (E_of(1.35), E_of(1.37), E_of(1.41), E_of(1.42)))

# ---------------------------------------------------------------- G. the series of pp. 555 to 558
c1 = lambda m: m * (m + 1) / 2 - 1
c2 = lambda m: m * (m + 1) * (m + 2) / 6 - 1
near("G: with m = 1,3945 the first coefficient m(m+1)/2 - 1 is 0,6696 (the print has 0,668)", c1(m_print), 0.6696, 5e-5)
near("G: the second coefficient m(m+1)(m+2)/6 - 1 is 0,8891 (the print has 0,886)", c2(m_print), 0.8891, 5e-5)
near("G: the first differs from the print by 0,0016", c1(m_print) - 0.668, 0.0016, 5e-5)
near("G: the second differs from the print by 0,0031", c2(m_print) - 0.886, 0.0031, 5e-5)
near("G: with m = 1,3935 the coefficients are 0,6677 and 0,8864, which round to 0,668 and 0,886", c1(1.3935), 0.66767, 5e-5)
near("G:   second", c2(1.3935), 0.88641, 5e-5)
truth("G: 1,3935 gives both printed coefficients to three decimals", round(c1(1.3935), 3) == 0.668 and round(c2(1.3935), 3) == 0.886)
# the interval of m for each printed coefficient (half-unit 0,0005)
solve_m = lambda f, y: next(r for r in [sp.nsolve(f(ms) - y, ms, 1.4)])
m1lo, m1hi = [float(sp.nsolve(ms * (ms + 1) / 2 - 1 - y, ms, 1.4)) for y in (0.6675, 0.6685)]
m2lo, m2hi = [float(sp.nsolve(ms * (ms + 1) * (ms + 2) / 6 - 1 - y, ms, 1.4)) for y in (0.8855, 0.8865)]
near("G: the first printed coefficient holds for m from 1,39341", m1lo, 1.39341, 1e-5)
near("G:   to 1,39394", m1hi, 1.39394, 1e-5)
near("G: the second holds for m from 1,39316", m2lo, 1.39316, 1e-5)
near("G:   to 1,39353", m2hi, 1.39353, 1e-5)
truth("G: the two intervals overlap from 1,39341 to 1,39353, and 1,3935 is inside both", max(m1lo, m2lo) < 1.3935 < min(m1hi, m2hi))
truth("G: 1,3945 is outside both intervals, 0,0006 above the first and 0,0010 above the second", m_print > m1hi and m_print > m2hi)
near("G:   0,0006", m_print - m1hi, 0.00056, 1e-5)
near("G:   0,0010", m_print - m2hi, 0.00097, 1e-5)
vs1 = 279.95 * 0.5 / math.sqrt(m_print) * 0.668
near("G: p. 558: 279,95 x (1/2) x 0,668 / sqrt(1,3945) = 79,18", vs1, 79.18, 0.005)
near("G: p. 558: 279,95 x sqrt(1,3945) = 330,59 (the print has 330,60)", 279.95 * math.sqrt(m_print), 330.59, 0.005)
near("G: the series of 14.494: the first row (intensity 0,04496) moves the speed by 0,0085 m/s when 0,6696 replaces 0,668", 279.955 * 0.5 / math.sqrt(m_print) * (c1(m_print) - 0.668) * 0.04496, 0.0085, 5e-4)
near("G: 279,955 x sqrt(1,3945) = 330,5959", vN * math.sqrt(m_print), 330.5959, 5e-4)
rows = [(334.16, 0.04496, 34.20), (333.20, 0.03283, 24.90), (332.50, 0.02399, 18.24), (331.72, 0.01414, 10.75),
        (331.24, 0.00808, 6.14), (330.87, 0.00341, 2.57), (330.68, 0.00101, 0.77)]
worst_x, worst_p = 0.0, 0.0
for V_, x, ex in rows:
    worst_x = max(worst_x, abs((V_ - 330.60) / 79.18 - x))
    worst_p = max(worst_p, abs(760 * x - ex))
near("G: p. 558, 7 rows: (V - 330,60)/79,18 reproduces the printed intensity to 0,00002 at most", worst_x, 0.000014, 1.5e-5)
near("G: p. 558: 760 x (the intensity) differs from the printed excess of pressure by 0,05 mm at most (row 2: 24,95 against 24,90)", worst_p, 0.0508, 1e-3)
near("G: the last three rows of p. 558 (330,56; 330,50; 330,52) are 0,04, 0,10 and 0,08 below 330,60", 330.60 - 330.50, 0.10, 1e-9)
print("G. coefficients %.4f %.4f; m intervals %.5f..%.5f, %.5f..%.5f" % (c1(m_print), c2(m_print), m1lo, m1hi, m2lo, m2hi))

# ---------------------------------------------------------------- H. the passage on Joule and Thomson (pp. 678 and 679)
t1 = [(8.4, 22.0, 8.58, 13.42), (4.9, 22.0, 11.65, 10.35), (2.1, 22.0, 16.25, 5.75)]
t2 = [(8.4, 22.0, 45.75, 23.75), (4.8, 22.0, 39.23, 17.23), (2.1, 22.0, 26.2, 4.20)]
for a, b0, c0, d in t1:
    near("H: p. 679, first table, %.1f atm: 22,0 - %.2f = %.2f" % (a, c0, d), b0 - c0, d, 1e-9)
for a, b0, c0, d in t2:
    near("H: p. 679, second table, %.1f atm: %.2f - 22,0 = %.2f" % (a, c0, d), c0 - b0, d, 1e-9)
near("H: the cooling at 8,4 atm (13,42) is 2,3 times that at 2,1 atm (5,75); the heating (23,75) is 5,7 times that at 2,1 atm (4,20)", 13.42 / 5.75, 2.334, 0.001)
near("H:   5,65", 23.75 / 4.20, 5.655, 0.001)
near("H: the pressures 8,4 and 2,1 atm differ by a factor 4", 8.4 / 2.1, 4.0, 1e-9)
near("H: Regnault's own air at 8 m of mercury (p. 677) is 8/0,760 = 10,5 atmospheres", 8 / 0.760, 10.526, 0.001)
near("H: 8,4 atm is 6,38 m of mercury", 8.4 * 0.760, 6.384, 0.001)
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("checks:", N)
print("PASS")
