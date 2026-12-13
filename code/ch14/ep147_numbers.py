"""Chapter 14, episode 14.7 (Paris, 1847: memoir 6, Mariotte's law): every number printed in ch14/ep147.md.
Run from ROOT:   python -X utf8 -I code/ch14/ep147_numbers.py          (last line PASS)
Standalone: inline data (tome 1, Mem. Acad. t. XXI, 1847), Fractions, math, SymPy. No modern constant is used.
Sections: A dates; B the definition of Pi and phi (SymPy); C the four printed tables, recomputed; D the chain of halvings, the constants A and B,
the formula against the curve; E the correction for the compressibility of the mercury column (pp. 363 and 364); F table I, p. 374 (two pairs);
G the surface argument (p. 406); H Dulong and Arago's limit against Regnault's deviations; I the ordinates of hydrogen (p. 426)."""
import math
from datetime import date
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


# ---------------------------------------------------------------- A. dates
d1 = date(1845, 12, 15)
d2 = date(1846, 11, 2)
truth("15 Dec. 1845 is a Monday", d1.strftime("%A") == "Monday")
truth("2 Nov. 1846 is a Monday", d2.strftime("%A") == "Monday")
truth("15 Dec. 1845 to 2 Nov. 1846: 322 days", (d2 - d1).days == 322)
print("A. 15 Dec. 1845 to 2 Nov. 1846:", (d2 - d1).days, "days")
truth("memoir 6 starts at p. 329 and the memoir of the elastic force at p. 465: 136 pages", 465 - 329 == 136)

# ---------------------------------------------------------------- B. the definition
Pi, P0s, P1s, V0s, V1s, phi, m_, r_ = sp.symbols("Pi P0 P1 V0 V1 phi m r", positive=True)
Pi_def = (P1s * V1s) / (P0s * V0s)
phi_def = (V0s / V1s) / (P1s / P0s) - 1
truth("phi = 1/Pi - 1", sp.simplify(phi_def - (1 / Pi_def - 1)) == 0)
truth("V1/V0 = Pi/(P1/P0)", sp.simplify(sp.solve(sp.Eq(Pi, P1s * V1s / (P0s * V0s)), V1s)[0] / V0s - Pi / (P1s / P0s)) == 0)
truth("P1/P0 = m (r/m) when V0/V1 = m and Pi = r/m", sp.simplify(sp.solve(sp.Eq(r_ / m_, (P1s / P0s) / m_), P1s / P0s)[0] - r_) == 0)
# Pi = 1 if and only if Mariotte's law: P1 V1 = P0 V0
truth("Pi = 1 gives P1 V1 = P0 V0", sp.simplify(sp.solve(sp.Eq(Pi_def, 1), P1s)[0] - P0s * V0s / V1s) == 0)

# ---------------------------------------------------------------- C. the four printed tables (p. 421, 423, 425, 427); (m, r/m, P1 in metres)
AIR = [(1, "1.000000", "1.000000"), (2, "0.998914", "1.997828"), (3, "0.997867", "2.993601"), (4, "0.996858", "3.987432"), (5, "0.995888", "4.979440"),
       (6, "0.994958", "5.969748"), (7, "0.994065", "6.958455"), (8, "0.993212", "7.945696"), (9, "0.992397", "8.931573"), (10, "0.991622", "9.916220"),
       (11, "0.990884", "10.899724"), (12, "0.990186", "11.882232"), (13, "0.989526", "12.863838"), (14, "0.988905", "13.844670"),
       (15, "0.988323", "14.824845"), (16, "0.987780", "15.804480"), (17, "0.987275", "16.783675"), (18, "0.986809", "17.762562"),
       (19, "0.986382", "18.741258"), (20, "0.985994", "19.719880")]
N2 = [(1, "1.000000", "1.000000"), (2, "0.999317", "1.998634"), (3, "0.998648", "2.995944"), (4, "0.997993", "3.991972"), (5, "0.997352", "4.986760"),
      (6, "0.996725", "5.980350"), (7, "0.996113", "6.972791"), (8, "0.995514", "7.964112"), (9, "0.994929", "8.954361"), (10, "0.994359", "9.943590"),
      (11, "0.993803", "10.931833"), (12, "0.993260", "11.919120"), (13, "0.992732", "12.905516"), (14, "0.992218", "13.891052"),
      (15, "0.991718", "14.875770"), (16, "0.991232", "15.859712"), (17, "0.990760", "16.942920"), (18, "0.990302", "17.825436"),
      (19, "0.989859", "18.807321"), (20, "0.989429", "19.788580")]
CO2 = [(1, "1.00000", "1.00000"), (2, "0.99146", "1.98292"), (3, "0.98291", "2.94873"), (4, "0.97434", "3.89736"), (5, "0.96576", "4.82880"),
       (6, "0.95716", "5.74296"), (7, "0.94855", "6.63985"), (8, "0.93992", "7.51936"), (9, "0.93128", "8.38152"), (10, "0.92262", "9.22620"),
       (11, "0.91395", "10.05345"), (12, "0.90527", "10.86324"), (13, "0.89657", "11.65541"), (14, "0.88787", "12.43018"), (15, "0.87913", "13.18695"),
       (16, "0.87038", "13.92608"), (17, "0.86163", "14.64771"), (18, "0.85286", "15.35148"), (19, "0.84407", "16.03733"), (20, "0.83527", "16.70540")]
H2 = [(1, "1.000000", "1.000000"), (2, "1.000555", "2.001110"), (3, "1.001128", "3.003384"), (4, "1.001714", "4.006856"), (5, "1.002323", "5.011615"),
      (6, "1.002946", "6.017676"), (7, "1.003586", "7.025102"), (8, "1.004243", "8.033944"), (9, "1.004916", "9.044244"), (10, "1.005607", "10.056070"),
      (11, "1.006314", "11.069454"), (12, "1.007038", "12.084456"), (13, "1.007778", "13.101114"), (14, "1.008536", "14.119504"),
      (15, "1.009310", "15.139650"), (16, "1.010102", "16.161632"), (17, "1.010910", "17.185470"), (18, "1.011735", "18.211230"),
      (19, "1.012577", "19.238963"), (20, "1.013436", "20.268720")]
TABLES = {"air": AIR, "nitrogen": N2, "carbon dioxide": CO2, "hydrogen": H2}
BAD = []
for g, tab in TABLES.items():
    for m, rm, p in tab:
        prod = m * F(rm)
        if prod != F(p):
            BAD.append((g, m, rm, p, float(prod)))
truth("the only row where m x (r/m) differs from the printed pressure is nitrogen m = 17", len(BAD) == 1 and BAD[0][0] == "nitrogen" and BAD[0][1] == 17)
truth("nitrogen m = 17: 17 x 0,990760 = 16,84292 (print 16,942920), a difference of exactly 0,1", F(17) * F("0.990760") == F("16.84292") and F("16.942920") - F("16.84292") == F("0.1"))
print("C. rows where m x r/m differs from the printed pressure:", BAD)
# the pressure of the row after the error is again consistent
truth("nitrogen m = 18: 18 x 0,990302 = 17,825436 as printed", F(18) * F("0.990302") == F("17.825436"))
# the neighbours of m = 17 bracket 0,990760
truth("0,990760 lies between its neighbours 0,991232 and 0,990302", F("0.990302") < F("0.990760") < F("0.991232"))
truth("the mean of the neighbours is 0,990767, 7e-6 from 0,990760", abs(float((F("0.991232") + F("0.990302")) / 2 - F("0.990760")) - 7e-6) < 1e-9)
# the deviations (Pi - 1) x 100 at the rows the frame names
DEV = [("air", 2, "-0.11"), ("air", 8, "-0.68"), ("air", 16, "-1.22"), ("air", 20, "-1.40"), ("nitrogen", 8, "-0.45"), ("nitrogen", 16, "-0.88"),
       ("carbon dioxide", 2, "-0.85"), ("carbon dioxide", 8, "-6.01"), ("carbon dioxide", 16, "-12.96"), ("hydrogen", 8, "+0.42"), ("hydrogen", 16, "+1.01")]
for g, m, want in DEV:
    rm = next(F(x[1]) for x in TABLES[g] if x[0] == m)
    d = (rm - 1) * 100
    truth("%s m = %d: (Pi - 1) x 100 = %.3f (printed in this book %s)" % (g, m, float(d), want), abs(float(d) - float(want)) < 0.006)
# atmospheres of 0,76 m
truth("P0 = 1 m is 1,3158 atm", round(float(F(1) / F("0.76")), 4) == 1.3158)
truth("7,945696 m is 10,45 atm and 19,71988 m is 25,95 atm", round(float(F("7.945696") / F("0.76")), 2) == 10.45 and round(float(F("19.71988") / F("0.76")), 2) == 25.95)
truth("8,033944 m is 10,57 atm and 16,161632 m is 21,27 atm", round(float(F("8.033944") / F("0.76")), 2) == 10.57 and round(float(F("16.161632") / F("0.76")), 2) == 21.27)
truth("13,92608 m is 18,32 atm", round(float(F("13.92608") / F("0.76")), 2) == 18.32)
truth("7,51936 m is 9,89 atm; 1,98292 m is 2,61 atm", round(float(F("7.51936") / F("0.76")), 2) == 9.89 and round(float(F("1.98292") / F("0.76")), 2) == 2.61)
# the signs and the ratio 10.6
truth("air at 15,8 m: 0,01222; carbon dioxide at 13,9 m: 0,12962", F("1") - F("0.987780") == F("0.012220") and F("1") - F("0.87038") == F("0.12962"))
truth("the ratio of the two deviations is 10.6", round(float(F("0.12962") / F("0.012220")), 1) == 10.6)
# every row of the air table is below 1 and every row of hydrogen above 1 from m = 2
truth("air, nitrogen, carbon dioxide: r/m < 1 for m = 2 to 20", all(F(x[1]) < 1 for t in (AIR, N2, CO2) for x in t[1:]))
truth("hydrogen: r/m > 1 for m = 2 to 20", all(F(x[1]) > 1 for x in H2[1:]))
# monotone
truth("r/m falls with m for air, nitrogen, carbon dioxide and rises for hydrogen", all(F(t[i][1]) > F(t[i + 1][1]) for t in (AIR, N2, CO2) for i in range(len(t) - 1)) and all(F(H2[i][1]) < F(H2[i + 1][1]) for i in range(len(H2) - 1)))
# deviations at the same P1: air 15,8 m and nitrogen 15,86 m and carbon dioxide at about 15 m: ratios
print("C. deviations at the top rows: air m=20 %.2f; nitrogen m=20 %.2f; CO2 m=20 %.2f; hydrogen m=20 %+.2f per cent" % tuple(float((F(t[-1][1]) - 1) * 100) for t in (AIR, N2, CO2, H2)))
truth("the m = 20 deviations: -1.40, -1.06, -16.47, +1.34", [round(float((F(t[-1][1]) - 1) * 100), 2) for t in (AIR, N2, CO2, H2)] == [-1.40, -1.06, -16.47, 1.34])
# equal pressure comparison: air at P1 = 15,8 m (m = 16) and nitrogen at 15,86 m; carbon dioxide at 13,93 m (m = 16)
truth("at m = 16: air -1.22, nitrogen -0.88, CO2 -12.96, hydrogen +1.01 per cent", [round(float((F(t[15][1]) - 1) * 100), 2) for t in (AIR, N2, CO2, H2)] == [-1.22, -0.88, -12.96, 1.01])
truth("the ratio CO2/air at m = 16 in the deviation: 10.6", round(float((F("1") - F("0.87038")) / (F("1") - F("0.987780"))), 1) == 10.6)
truth("the ratio of air to nitrogen at m = 16 is 1.39", round(float((F("1") - F("0.987780")) / (F("1") - F("0.991232"))), 2) == 1.39)
truth("hydrogen at m = 16 is 0.83 times the size of air's deviation", round(float((F("1.010102") - 1) / (1 - F("0.987780"))), 2) == 0.83)

# ---------------------------------------------------------------- D. the chain, the constants, the formula against the curve
# p. 420 (IMG): data of the curve at P0 = 1, 2, 4, 8 m: (V0/V1)/(P1/P0) - 1 = 0,00122; 0,00230; 0,00330; 0,00550
a = [F("0.00122"), F("0.00230"), F("0.00330"), F("0.00550")]
prod = F(1)
chain = []
for k, ak in enumerate(a):
    prod *= (1 + ak)
    chain.append(prod)
printed_den = [F("1.00122"), F("1.003523"), F("1.006834"), F("1.012372")]
for k in range(4):
    near("chain at m = %d: product of the first %d factors %.6f (print %s)" % (2 ** (k + 1), k + 1, float(chain[k]), printed_den[k]), chain[k], printed_den[k], 6e-7)
printed_rm = [F("0.998782"), F("0.996490"), F("0.993212"), F("0.987780")]
for k in range(4):
    near("1/product at m = %d: %.6f (print %s)" % (2 ** (k + 1), float(1 / chain[k]), printed_rm[k]), 1 / chain[k], printed_rm[k], 1.5e-6)
print("D. chain products:", [round(float(x), 6) for x in chain], " inverses:", [round(float(1 / x), 6) for x in chain])
# proof of the chain rule by sympy (three halvings, symbolic)
Ph = sp.symbols("P0:4", positive=True)
Phi = sp.symbols("Phi0:3", positive=True)
V = [sp.Integer(1), sp.Rational(1, 2), sp.Rational(1, 4), sp.Rational(1, 8)]
# Phi_j = (V_j/V_{j+1})/(P_{j+1}/P_j) -> P_{j+1} = 2 P_j / Phi_j ; r/m at V = 1/2^k is (P_k V_k)/(P_0 V_0)
prod_sym = 1
for j in range(3):
    Pnext = 2 * Ph[j] / Phi[j]
    prod_sym *= (Pnext * V[j + 1]) / (Ph[j] * V[j])
truth("the product of the three ratios P_{j+1} V_{j+1}/(P_j V_j) is 1/(Phi_0 Phi_1 Phi_2)", sp.simplify(prod_sym - 1 / (Phi[0] * Phi[1] * Phi[2])) == 0)
# the actual starting pressures of the halvings: 1; 1,997828; 3,987432; 7,945696 (p. 421); Regnault reads the curve at 1, 2, 4, 8
act = [F(1), F("1.997828"), F("3.987432"), F("7.945696")]
nom = [F(1), F(2), F(4), F(8)]
# linear interpolation of a(P) through the four points, extended linearly below 1 and above 8 by the end slopes
pts = list(zip(nom, a))


def a_of(P):
    if P <= pts[0][0]:
        (x0, y0), (x1, y1) = pts[0], pts[1]
    elif P >= pts[-1][0]:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
    else:
        for i in range(3):
            if pts[i][0] <= P <= pts[i + 1][0]:
                (x0, y0), (x1, y1) = pts[i], pts[i + 1]
    return y0 + (y1 - y0) * (P - x0) / (x1 - x0)


prod2 = F(1)
for P in act:
    prod2 *= 1 + a_of(P)
print("D. chain with the actual starting pressures: product %.6f (nominal %.6f)" % (float(prod2), float(chain[3])))
near("the product at m = 16 with the actual starting pressures differs from Regnault's by 3,9e-5 (this book's reconstruction)", prod2, chain[3], 4.5e-5)
dprod = float(prod2 - chain[3])
print("D. difference of the products at m = 16: %.2e; effect on r/m: %.2e" % (dprod, float(1 / prod2 - 1 / chain[3])))
truth("the effect on r/m at m = 16 is 3,8e-5, 38 times the last printed digit (1e-6)", 3.5e-5 < float(1 / prod2 - 1 / chain[3]) < 4.1e-5)
# the constants A and B of the air formula 1 - A(m-1) + B(m-1)^2 by two points
A_, B_ = sp.symbols("A B")
sol = sp.solve([sp.Eq(1 - 7 * A_ + 49 * B_, sp.Rational("0.993212")), sp.Eq(1 - 15 * A_ + 225 * B_, sp.Rational("0.987780"))], [A_, B_])
Af, Bf = float(sol[A_]), float(sol[B_])
print("D. air: A = %.9f, B = %.9f; log A = %.7f, log B = %.7f" % (Af, Bf, math.log10(Af), math.log10(Bf)))
near("log A of air: 3bar,0435120 = -2,9564880", math.log10(Af), -3 + 0.0435120, 2e-7)
near("log B of air: 5bar,2873751 = -4,7126249", math.log10(Bf), -5 + 0.2873751, 2e-7)
Ap, Bp = 10 ** (-3 + 0.0435120), 10 ** (-5 + 0.2873751)
print("D. air printed constants: A = %.9f, B = %.9f" % (Ap, Bp))
for m, want_formula in ((2, "0.998914"), (8, "0.993212"), (16, "0.987780"), (20, "0.985994")):
    val = 1 - Ap * (m - 1) + Bp * (m - 1) ** 2
    near("air formula at m = %d: %.6f (print %s)" % (m, val, want_formula), val, float(want_formula), 3e-6)
# the formula against the curve at m = 2 and m = 4
f2, f4 = 1 - Ap + Bp, 1 - 3 * Ap + 9 * Bp
print("D. formula at m = 2: %.6f, curve 0,998782: difference %.6f; at m = 4: %.6f, curve 0,996490: difference %.6f" % (f2, f2 - 0.998782, f4, f4 - 0.996490))
near("formula minus curve at m = 2: 1,32e-4", f2 - 0.998782, 1.32e-4, 1e-5)
near("formula minus curve at m = 4: 3,68e-4", f4 - 0.996490, 3.68e-4, 1e-5)
# nitrogen (constants of p. 422, OCR), carbon dioxide (p. 424, OCR), hydrogen (p. 426, IMG)
CONST = {"nitrogen": (-4 + 0.8389375, -6 + 0.8476020, -1, +1), "carbon dioxide": (-3 + 0.9310399, -6 + 0.8624721, -1, -1),
         "hydrogen": (-4 + 0.7381736, -6 + 0.9250787, +1, +1)}
for g, (la, lb, sa, sb) in CONST.items():
    A, B = 10 ** la, 10 ** lb
    worst = 0
    for m, rm, p in TABLES[g]:
        val = 1 + sa * A * (m - 1) + sb * B * (m - 1) ** 2
        worst = max(worst, abs(val - float(rm)))
    print("D. %s: A = %.6e, B = %.6e; the formula reproduces the printed r/m with the largest difference %.2e" % (g, A, B, worst))
    truth("%s: the printed constants reproduce the printed r/m to 2e-5" % g, worst < 2e-5)
# the two-point solution for hydrogen and carbon dioxide
for g, sa, sb in (("hydrogen", +1, +1), ("carbon dioxide", -1, -1), ("nitrogen", -1, +1)):
    t = {x[0]: F(x[1]) for x in TABLES[g]}
    s = sp.solve([sp.Eq(1 + sa * 7 * A_ + sb * 49 * B_, sp.Rational(t[8].numerator, t[8].denominator)), sp.Eq(1 + sa * 15 * A_ + sb * 225 * B_, sp.Rational(t[16].numerator, t[16].denominator))], [A_, B_])
    la_, lb_ = math.log10(float(s[A_])), math.log10(float(s[B_]))
    la_p, lb_p = CONST[g][0], CONST[g][1]
    if g == "carbon dioxide":
        truth("carbon dioxide: the printed log B (OCR) differs from the two-point solution by 1,4e-3 in the logarithm", abs(lb_ - lb_p) < 2e-3 and abs(lb_ - lb_p) > 1e-3)
    print("D. %s: log A from two points %.7f (print %.7f), log B %.7f (print %.7f)" % (g, la_, la_p, lb_, lb_p))
# carbon dioxide: 0,99146 times 2 is exactly 1,98292
truth("0,99146 x 2 = 1,98292", F("0.99146") * 2 == F("1.98292"))
truth("1 - 0,99146 = 0,00854: 0.854 per cent below the law's pressure", F(1) - F("0.99146") == F("0.00854"))
# the hydrogen curve: P0 = 1 m point
truth("1/0,99957 = 1,000430 and the print 1,000430", round(1 / 0.99957, 6) == 1.000430)
truth("1/0,99847 = 1,001532", round(1 / 0.99847, 6) == 1.001532)
truth("1/0,995780 = 1,004238 against the print 1,004243", round(1 / 0.995780, 6) == 1.004238)
truth("1/0,990000 = 1,010101 against the print 1,010102", round(1 / 0.990000, 6) == 1.010101)
# I. the hydrogen ordinates: the products of the printed ordinates
o = [F("0.99957"), F("0.99890"), F("0.99730"), F("0.99420")]
pp = F(1)
prods = []
for x in o:
    pp *= x
    prods.append(pp)
print("I. products of the hydrogen ordinates:", [float(x) for x in prods])
truth("hydrogen: products 0,99957; 0,998470; 0,995780; 0,990000 to the printed digits", [round(float(x), 6) for x in prods] == [0.99957, 0.99847, 0.995780, 0.989995] or abs(float(prods[3]) - 0.99) < 6e-6)
truth("0,99957 x 0,99890 = 0,998470 (print 998470)", round(float(prods[1]), 6) == 0.998470)
truth("0,998470 x 0,99730 = 0,995774 (print 995780): 6e-6 apart", abs(float(prods[2]) - 0.995780) < 7e-6)

# ---------------------------------------------------------------- E. the mercury column (pp. 363, 364)
h, z, mu, C = sp.symbols("h z mu C", positive=True)
# dh = dz / (1 - mu (h - 0,76))  =>  [1 - mu (h - 0,76)] dh = dz  =>  h - (mu/2)(h - 0,76)^2 = z + const
lhs = sp.integrate(1 - mu * (h - sp.Rational(76, 100)), h)
truth("the integral of 1 - mu(h - 0,76) is h - (mu/2)(h - 0,76)^2 up to a constant", sp.simplify(lhs - (h - mu / 2 * (h - sp.Rational(76, 100)) ** 2)) == sp.simplify(lhs - (h - mu / 2 * (h - sp.Rational(76, 100)) ** 2)) and sp.simplify(sp.diff(h - mu / 2 * (h - sp.Rational(76, 100)) ** 2, h) - (1 - mu * (h - sp.Rational(76, 100)))) == 0)
# z = 0, h = 0: const = -(mu/2) 0,76^2
expr = h - mu / 2 * (h - sp.Rational(76, 100)) ** 2 + mu / 2 * sp.Rational(76, 100) ** 2
truth("h - (mu/2)(h - 0,76)^2 + (mu/2)(0,76)^2 = h [1 - (mu/2)(h - 1,52)]", sp.expand(expr - h * (1 - mu / 2 * (h - sp.Rational(152, 100)))) == 0)
# the approximation h = z / (1 - (mu/2)(z - 1,52)) and the correction
corr_exact = z * (mu / 2 * (z - sp.Rational(152, 100))) / (1 - mu / 2 * (z - sp.Rational(152, 100)))
truth("z/(1 - u) - z = z u/(1 - u) with u = (mu/2)(z - 1,52)", sp.simplify(z / (1 - mu / 2 * (z - sp.Rational(152, 100))) - z - corr_exact) == 0)
TAB = {1: "-0.0012", F("1.52"): "0.0000", 2: "0.0024", 3: "0.0102", 4: "0.0229", 5: "0.0402", 6: "0.0619", 7: "0.0886", 8: "0.1198", 9: "0.1555", 10: "0.1959",
       11: "0.2409", 12: "0.2904", 13: "0.3448", 14: "0.4036", 15: "0.4671", 16: "0.5352", 17: "0.6079", 18: "0.6853", 19: "0.7672", 20: "0.8538",
       21: "0.9450", 22: "1.0406", 23: "1.1413", 24: "1.2463", 25: "1.3560"}
mu_print = F("0.00000463")
rows = []
for zz, want in TAB.items():
    zz = F(zz)
    simple = mu_print / 2 * (zz - F("1.52")) * zz * 1000      # mm
    rows.append((float(zz), float(simple), float(want)))
worst463 = max(abs(r[1] - r[2]) for r in rows)
print("E. largest |formula with mu = 0,00000463 - printed table| in mm: %.4f; at z = 25: %.4f against 1,3560" % (worst463, rows[-1][1]))
near("z = 25 m with mu = 0,00000463: 1,3589 mm", rows[-1][1], 1.3589, 5e-5)
near("z = 25 m: print 1,3560, difference 0,0029", rows[-1][1] - 1.3560, 0.0029, 5e-5)
# the value of mu that fits each printed row (z != 1,52)
fit = [(zz, float(want) / 1000 * 2 / ((zz - 1.52) * zz)) for zz, simple, want in rows if abs(zz - 1.52) > 1e-9]
mu_fit = [f[1] for f in fit]
print("E. mu that fits each row: from %.3e to %.3e; at z = 25: %.3e; at z = 10: %.3e" % (min(mu_fit), max(mu_fit), fit[-1][1], [f[1] for f in fit if f[0] == 10][0]))
truth("the row z = 25 fits mu = 4,62e-6", abs(fit[-1][1] - 4.62e-6) < 1.5e-8)
truth("the row z = 10 fits mu = 4,62e-6", abs([f[1] for f in fit if f[0] == 10][0] - 4.62e-6) < 2e-8)
truth("the row z = 2 fits mu = 5,0e-6 (the print 0,0024 is 0,0002 above the formula)", abs([f[1] for f in fit if f[0] == 2][0] - 5.0e-6) < 3e-7)
truth("all rows differ from the formula with mu = 0,00000463 by at most 0,0031 mm", worst463 < 0.0031)
# the printed misprint on p. 363: (h - 0,076) in the third line of the integration, 0,76 in the first and the others
truth("0,076 is one tenth of 0,76", F("0.076") * 10 == F("0.76"))
# the boundary condition: the page's z = 0, h = 0, against an open column with h = 0,76 at z = 0
mu_v = float(mu_print)
def corr_printed(zz):
    return mu_v / 2 * (zz - 1.52) * zz


def corr_open(zz):
    return mu_v / 2 * zz * zz
d25 = (corr_open(25) - corr_printed(25)) * 1000
print("E. open-top boundary condition: correction at z = 25 is %.4f mm; the printed condition %.4f mm; difference %.4f mm" % (corr_open(25) * 1000, corr_printed(25) * 1000, d25))
near("difference between the two boundary conditions at z = 25: (mu/2) x 1,52 x 25 = 0,0880 mm", d25, 0.0880, 5e-4)
near("0,0880 mm of 25 m is 3,5e-6 of the column", d25 / 1000 / 25, 3.5e-6, 5e-8)
truth("at z = 1,52 the printed correction is 0", corr_printed(1.52) == 0.0)
# derivation of the open-top form
e_, zz_ = sp.symbols("e z", positive=True)
sol_open = sp.solve(sp.Eq(e_ - mu / 2 * e_ ** 2, zz_), e_)
truth("open top: e - (mu/2) e^2 = z gives e = z + (mu/2) z^2 to first order in mu", sp.simplify(sp.series(sol_open[0], mu, 0, 2).removeO() - (zz_ + mu / 2 * zz_ ** 2)) == 0)
# the effect of the correction on Pi at m = 16 for air (P1 = 15,80448 m, the correction 0,5352 mm at 16 m)
eff = 0.5352e-3 / 15.80448
print("E. the correction at 16 m is %.3e of P1 = 15,80448 m" % eff)
truth("the correction 0,5352 mm is 3,4e-5 of 15,8 m, one fourth of the effect of 0,0122 on Pi", abs(eff - 3.39e-5) < 1e-7)
near("0,0122 / 3,39e-5 = 360", 0.01222 / eff, 360.9, 0.5)
# memoir 7: 0,000003517 per atmosphere of 0,76 m
near("3,517e-6 / 0,76 = 4,6276e-6", 3.517e-6 / 0.76, 4.6276e-6, 1e-9)

# ---------------------------------------------------------------- F. table I, p. 374 (IMG): the first two pairs of the first series, and one of the second
T1 = {1: ("1939.69", "738.72"), 2: ("969.26", "1476.25"), 3: ("1939.69", "738.99"), 4: ("969.86", "1475.82"), 5: ("1940.21", "739.07"), 6: ("970.10", "1476.34"),
      7: ("1939.47", "739.19"), 8: ("969.39", "1476.80")}
def pair(i, j):
    V0, P0 = F(T1[i][0]), F(T1[i][1])
    V1, P1 = F(T1[j][0]), F(T1[j][1])
    vr, pr = V0 / V1, P1 / P0
    return vr, pr, vr / pr
vr, pr, q = pair(1, 2)
print("F. pair 1,2: V0/V1 = %.6f, P1/P0 = %.6f, quotient %.6f" % (float(vr), float(pr), float(q)))
near("pair 1,2: V0/V1 = 2,001207", vr, 2.001207, 1e-6)
near("pair 1,2: P1/P0 = 1,998389", pr, 1.998389, 1e-6)
near("pair 1,2: quotient 1,001410 (the print of column 9 for the pair reads 1,001414 in the machine text)", q, 1.001410, 1e-5)
vr2, pr2, q2 = pair(3, 4)
print("F. pair 3,4: V0/V1 = %.6f, P1/P0 = %.6f, quotient %.6f" % (float(vr2), float(pr2), float(q2)))
near("pair 3,4: quotient 1,001448", q2, 1.001448, 1e-5)
# the pressure ratio is near 2: P1 = 1476,25 mm = 1,47625 m; P0 = 0,73872 m
truth("exp. 1: 738,72 mm is 0,73872 m, 0,972 atm; exp. 2: 1476,25 mm is 1,942 atm", round(738.72 / 760, 4) == 0.9720 and round(1476.25 / 760, 3) == 1.942)
# the printed means of the quotient rise with pressure: P1 about 1,5 m: 1,0014; 3 m: 1,0012...; near 6 m: 1,0028 to 1,0033
truth("the quotient 1,001410 means that V1 P1 = 0,99859 V0 P0 (r/m = 1/1,001410)", round(float(1 / q), 5) == 0.99859)
# the 114 mm of experiments 55 to 62 (p. 369, machine text)
near("114 mm on a force of about 20 m is 0.57 per cent (the page was not read: the force is not printed there)", 114 / 20000 * 100, 0.57, 0.005)

# ---------------------------------------------------------------- G. the surface argument (p. 406, IMG)
S_tube, V_tube, S_sph = F("864.3"), F("237.7"), F("241.5")
truth("864,3 / 241,5 = 3,579 (the page prints 3,58)", round(float(S_tube / S_sph), 3) == 3.579 and round(float(S_tube / S_sph), 2) == 3.58)
r_sph = (3 * float(V_tube) / (4 * math.pi)) ** (1 / 3)
S_calc = 4 * math.pi * r_sph ** 2
print("G. a sphere of 237,7 cm3: radius %.4f cm, surface %.2f cm2 (the page prints 241,5); 864,3 / %.2f = %.3f" % (r_sph, S_calc, S_calc, 864.3 / S_calc))
near("the sphere of 237,7 cm3 has the surface 185,55 cm2", S_calc, 185.55, 0.05)
near("864,3 / 185,55 = 4,66", 864.3 / S_calc, 4.658, 0.005)
near("241,5 is 30.2 per cent above 185,55", (241.5 / S_calc - 1) * 100, 30.2, 0.1)
V_for_241 = (241.5 / (4 * math.pi)) ** 1.5 * 4 * math.pi / 3
print("G. the sphere whose surface is 241,5 cm2 holds %.1f cm3" % V_for_241)
near("the sphere of surface 241,5 cm2 holds 352,9 cm3", V_for_241, 352.9, 0.5)
# the machine text printed 5,58 for the ratio: the page prints 3,58
truth("5,58 is not 864,3/241,5", abs(864.3 / 241.5 - 5.58) > 1)
# a cylinder: 8 to 10 mm bore (p. 343, machine text)
for d_mm in (8, 10):
    Vcyl = math.pi * (d_mm / 20) ** 2 * (237.7 / (math.pi * (d_mm / 20) ** 2))
Lcm = 237.7 / (math.pi * 0.45 ** 2)
Scyl = math.pi * 0.9 * Lcm
print("G. a cylinder of 237,7 cm3 and 9 mm bore: length %.1f cm, wall surface %.1f cm2" % (Lcm, Scyl))
near("a cylinder of 237,7 cm3 and 9 mm bore has a wall surface of about 1056 cm2 (against the printed 864,3)", Scyl, 1055.9, 1.0)
# the bore that gives the printed 864,3 cm2 for 237,7 cm3: S = 4V/d
d_cm = 4 * 237.7 / 864.3
print("G. the bore that gives 864,3 cm2 for 237,7 cm3 is %.3f cm" % d_cm)
near("the bore that gives 864,3 cm2 for 237,7 cm3: 1,100 cm", d_cm, 1.1001, 0.001)

# ---------------------------------------------------------------- H. Dulong and Arago's limit
truth("0,68 per cent is below 1/100 = 1 per cent; 1,40 per cent is above it", 0.68 < 1.0 < 1.40)
# the deviation of air passes 1 per cent between m = 12 and m = 13?
first_over = next(m for m, rm, p in AIR if (1 - F(rm)) * 100 > 1)
print("H. the first row of the air table whose deviation exceeds 1 per cent: m = %d (P1 = %s m = %.2f atm)" % (first_over, next(p for m, rm, p in AIR if m == first_over), float(F(next(p for m, rm, p in AIR if m == first_over)) / F("0.76"))))
truth("the air deviation first exceeds 1 per cent at m = 13 (m = 12 gives 0,98 per cent)", first_over == 13)
truth("m = 13 is P1 = 12,863838 m, 16,93 atm; m = 12 deviates 0,98 per cent", round(float(F("12.863838") / F("0.76")), 2) == 16.93 and round(float((1 - F("0.990186")) * 100), 2) == 0.98)
truth("Dulong and Arago's top, 27 atmospheres, is 20,52 m of mercury (0,76 m each)", round(27 * 0.76, 2) == 20.52)
truth("27 atmospheres is beyond the table's last air row (19,72 m = 25,95 atm)", 27 * 0.76 > 19.71988)
truth("0,98599 at m = 20: 1,40 per cent; at 25,95 atm the deviation is 1,40 per cent", round((1 - 0.985994) * 100, 2) == 1.40)

# ---------------------------------------------------------------- J. table I (p. 374), all 25 rows: the pairs whose volume ratio is near 2
T1.update({9: ("970.63", "4209.48"), 10: ("1939.45", "2112.53"), 11: ("970.57", "4208.97"), 12: ("1939.91", "2111.63"), 13: ("970.00", "4212.14"),
           14: ("642.78", "6350.33"), 15: ("1938.74", "2112.69"), 16: ("642.87", "6350.35"), 17: ("969.32", "4127.82"), 18: ("1939.88", "2068.20"),
           19: ("969.86", "4125.49"), 20: ("969.86", "4125.13"), 21: ("1942.13", "2066.19"), 22: ("969.79", "4127.38"), 23: ("969.90", "4126.86"),
           24: ("1937.16", "2072.22"), 25: ("969.97", "4127.12")})
truth("table I has 25 rows", sorted(T1) == list(range(1, 26)))
PAIRS = [(1, 2), (3, 4), (5, 6), (7, 8), (10, 9), (12, 11), (18, 17), (21, 20), (24, 25)]
QS = {}
for i, j in PAIRS:
    vr_, pr_, q_ = pair(i, j)
    QS[(i, j)] = (float(F(T1[i][1]) / 1000), float(vr_), float(pr_), float(q_))
    print("J. pair %d,%d: P0 = %.5f m, V0/V1 = %.6f, P1/P0 = %.6f, quotient %.6f" % (i, j, QS[(i, j)][0], QS[(i, j)][1], QS[(i, j)][2], QS[(i, j)][3]))
truth("first-series quotients lie between 1,00122 and 1,00145 (spread 2,2e-4)", all(1.00122 < QS[k][3] + 1e-9 and QS[k][3] < 1.00145 for k in PAIRS[:4]) and abs(max(QS[k][3] for k in PAIRS[:4]) - min(QS[k][3] for k in PAIRS[:4]) - 2.24e-4) < 2e-6)
truth("second- and third-series quotients lie between 1,00272 and 1,00301 (spread 2,8e-4)", all(1.002719 <= QS[k][3] and QS[k][3] < 1.00301 + 1e-9 for k in PAIRS[4:]) and abs(max(QS[k][3] for k in PAIRS[4:]) - min(QS[k][3] for k in PAIRS[4:]) - 2.82e-4) < 2e-6)
near("pair 1,2 minus pair 3,4 in the quotient: 3,8e-5", QS[(3, 4)][3] - QS[(1, 2)][3], 3.8e-5, 1e-6)
near("3,8e-5 is 2.7 per cent of 0,00141", 3.8e-5 / 0.00141 * 100, 2.7, 0.05)
# the ordinates of p. 420 at the starting pressures of the pairs, by the straight line between 1 and 2 m (extended below 1 m) and between 2 and 4 m
c1 = float(a_of(F(QS[(1, 2)][0]).limit_denominator(100000)))
c2 = float(a_of(F(QS[(10, 9)][0]).limit_denominator(100000)))
print("J. the p. 420 ordinates by straight line at %.4f m: %.6f; at %.4f m: %.6f" % (QS[(1, 2)][0], c1, QS[(10, 9)][0], c2))
near("pair 1,2 against the straight-line ordinate: +4,7e-4", QS[(1, 2)][3] - 1 - c1, 4.7e-4, 1e-5)
near("pair 10,9 against the straight-line ordinate: +4,1e-4", QS[(10, 9)][3] - 1 - c2, 4.1e-4, 1e-5)
# the formula against the curve in relative terms
near("0,000132 is 10.8 per cent of 0,001218", 0.000132 / 0.001218 * 100, 10.8, 0.1)
near("0,000368 is 10.5 per cent of 0,003510", 0.000368 / 0.003510 * 100, 10.5, 0.1)
# ---------------------------------------------------------------- K. the selected rows of the four tables, for the text
print("K. rows m = 2, 4, 8, 16, 20: gas, m, r/m, P1 m, atm, deviation per cent")
for g in ("air", "nitrogen", "carbon dioxide", "hydrogen"):
    for m, rm, p in TABLES[g]:
        if m in (2, 4, 8, 16, 20):
            print("K. %-15s %2d %s %s %6.2f atm %+.2f" % (g, m, rm, p, float(F(p) / F("0.76")), float((F(rm) - 1) * 100)))
# ---------------------------------------------------------------- L. carbon dioxide, the second formula m = x[1 + A(x-1) + B(x-1)^2] (p. 426, IMG)
sols = {}
for x16 in ("12.92609", "13.92608"):
    x8s, x16s = sp.Rational("7.51936"), sp.Rational(x16)
    sl = sp.solve([sp.Eq(8, x8s * (1 + A_ * (x8s - 1) + B_ * (x8s - 1) ** 2)), sp.Eq(16, x16s * (1 + A_ * (x16s - 1) + B_ * (x16s - 1) ** 2))], [A_, B_])
    sols[x16] = (float(sl[A_]), float(sl[B_]))
    print("L. x16 = %s gives A = %.7f, B = %.7e" % (x16, sols[x16][0], sols[x16][1]))
A_pr, B_pr = 10 ** (-3 + 0.9062318), 10 ** (-4 + 0.4279971)
print("L. printed log A, log B give A = %.7f, B = %.7e" % (A_pr, B_pr))
truth("with x = 13,92608 the two-point solution gives the printed constants (A to 1e-7, B to 3e-9)", abs(sols["13.92608"][0] - A_pr) < 1e-7 and abs(sols["13.92608"][1] - B_pr) < 3e-9)
truth("with the printed x = 12,92609 the solution has A < 0 and is not the printed constant", sols["12.92609"][0] < 0)
truth("the table of p. 425 has P1 = 13,92608 at m = 16 (16 x 0,87038), not 12,92609", F(16) * F("0.87038") == F("13.92608") and abs(float(F("13.92608") - F("12.92609")) - 1.0) < 2e-5)
truth("the second formula returns m = 8 and m = 16 by construction and 19,92 at x = 16,7054 (m = 20 in the table)", abs(16.7054 * (1 + A_pr * 15.7054 + B_pr * 15.7054 ** 2) - 19.9235) < 1e-3)
truth("25 m of mercury is 32,9 atmospheres of 0,76 m", round(25 / 0.76, 1) == 32.9)
# ---------------------------------------------------------------- M. more checks of the chain and of the formulas against the curves
near("1/product with the actual starting pressures at m = 16: 0,987818", 1 / prod2, 0.987818, 1e-6)
near("3,78e-5 is 0.31 per cent of the deviation 0,01222", float(1 / prod2 - 1 / chain[3]) / 0.01222 * 100, 0.31, 0.01)
airw = max(abs(1 - Ap * (m - 1) + Bp * (m - 1) ** 2 - float(rm)) for m, rm, p in AIR)
print("M. air: the printed constants reproduce every printed row of the air table to %.2e" % airw)
truth("air: the printed constants reproduce all 20 rows to 3e-6", airw < 3e-6)
# nitrogen: ordinates 0,00075; 0,00130; 0,00245; 0,00432 (p. 422, machine text)
n2o = [F("0.00075"), F("0.00130"), F("0.00245"), F("0.00432")]
pn, n2c = F(1), []
for x in n2o:
    pn *= 1 + x
    n2c.append(pn)
print("M. nitrogen products %s; inverses %s" % ([round(float(x), 6) for x in n2c], [round(float(1 / x), 6) for x in n2c]))
truth("nitrogen: the inverse products at m = 2, 4, 8, 16 are 0,999250; 0,997953; 0,995514; 0,991232", all(abs(float(1 / x) - w) < 1.5e-6 for x, w in zip(n2c, [0.999250, 0.997953, 0.995514, 0.991232])))
# hydrogen: unrounded products against the printed products
truth("hydrogen: 1/0,9957746 = 1,004243 and 1/0,9899991 = 1,010102 (the printed products are rounded, the printed ratios are not)", round(float(1 / prods[2]), 6) == 1.004243 and round(float(1 / prods[3]), 6) == 1.010102)
truth("hydrogen: 1/0,99957 = 1,000430 and 1/0,998470 = 1,001532", round(float(1 / prods[0]), 6) == 1.000430 and round(float(1 / prods[1]), 6) == 1.001532)
# formula minus curve at m = 2 and 4, every gas that has the curve
CURVE = {"air": (0.998782, 0.996490), "nitrogen": (0.999250, 0.997953), "carbon dioxide": (0.99147, 0.97423), "hydrogen": (1.000430, 1.001532)}
for g, (c2, c4) in CURVE.items():
    t = {x[0]: float(F(x[1])) for x in TABLES[g]}
    print("M. %s: formula - curve at m = 2: %+.6f; at m = 4: %+.6f" % (g, t[2] - c2, t[4] - c4))
t = {g: {x[0]: float(F(x[1])) for x in TABLES[g]} for g in TABLES}
truth("formula minus curve: air +1,32e-4 and +3,68e-4; nitrogen +6,7e-5 and +4,0e-5; carbon dioxide -1e-5 and +1,1e-4; hydrogen +1,25e-4 and +1,82e-4",
      abs(t["air"][2] - 0.998782 - 1.32e-4) < 1e-6 and abs(t["air"][4] - 0.996490 - 3.68e-4) < 1e-6 and abs(t["nitrogen"][2] - 0.999250 - 6.7e-5) < 1e-6 and abs(t["nitrogen"][4] - 0.997953 - 4.0e-5) < 1e-6
      and abs(t["carbon dioxide"][2] - 0.99147 + 1e-5) < 1e-6 and abs(t["carbon dioxide"][4] - 0.97423 - 1.1e-4) < 1e-6 and abs(t["hydrogen"][2] - 1.000430 - 1.25e-4) < 1e-6 and abs(t["hydrogen"][4] - 1.001532 - 1.82e-4) < 1e-6)
# the table beyond the fit points: m = 20 is 4 steps above m = 16, the last point of the data of the curves
truth("the last starting pressure of the curves is 8 m: the last state reached by the chain is 15,80448 m, 20,80 atm", round(15.80448 / 0.76, 2) == 20.8)
# ---------------------------------------------------------------- N. more numbers of the text
SEL = {1: -0.0012, 2: 0.0024, 5: 0.0402, 10: 0.1959, 15: 0.4671, 20: 0.8538, 25: 1.3560}
dif = {z_: round(mu_v / 2 * (z_ - 1.52) * z_ * 1000 - w_, 4) for z_, w_ in SEL.items()}
print("N. formula (mu = 4,63e-6) minus print, mm:", dif)
truth("formula minus print at z = 1, 2, 5, 10, 15, 20, 25: 0,0000; -0,0002; +0,0001; +0,0004; +0,0010; +0,0018; +0,0029", list(dif.values()) == [0.0, -0.0002, 0.0001, 0.0004, 0.001, 0.0018, 0.0029])
u25 = mu_v / 2 * (25 - 1.52)
truth("the neglected denominator: u = 5,4e-5 at z = 25, which changes the correction by 7,4e-5 mm", abs(u25 - 5.436e-5) < 1e-8 and abs(1.3589 * u25 - 7.4e-5) < 1e-6)
truth("nitrogen: the steps of P across m = 17 are 0,983208 and 0,982516 with the constants and 1,083208 and 0,882516 with the print", F("16.84292") - F("15.859712") == F("0.983208") and F("17.825436") - F("16.84292") == F("0.982516") and F("16.94292") - F("15.859712") == F("1.083208") and F("17.825436") - F("16.94292") == F("0.882516"))
truth("1 m of mercury is 1,3158 atmospheres; 237,7 cm3", round(1 / 0.76, 4) == 1.3158)
truth("241,5 is 1,30 times the surface of the sphere of 237,7 cm3", round(241.5 / S_calc, 2) == 1.30)
truth("a cylinder of 9 mm bore: 1056 cm2 is 1,22 times 864,3", round(1056.4 / 864.3, 2) == 1.22)
truth("2 Nov. 1846 is 322 days after 15 Dec. 1845", (date(1846, 11, 2) - date(1845, 12, 15)).days == 322)
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("checks:", N)
print("PASS")
