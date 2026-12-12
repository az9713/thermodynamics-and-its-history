# code/ch03/ep39_sympy.py -- SymPy checks of the derivations of episode 3.9 (Wilcke's rule, the fall U/(k+1),
# the zero condition, the boiling-water bound, the error carried to the unit, Cavendish's mixing rule).
# Run from ROOT:  python -X utf8 code/ch03/ep39_sympy.py      (prints PASS at the end)
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


M, n, c, x, U, k, t_h, t_c, M_h, M_c, G = sp.symbols("M n c x U k t_h t_c M_h M_c G", positive=True)
xs = sp.symbols("x_s")

# S1. Wilcke's rule from conservation of heat: water M at reading c falls to x and gives M (c - x);
#     snow n at 0 takes n x to reach x and n U to melt (U per unit mass of snow).  (3.202)
sol = sp.solve(sp.Eq(M * (c - xs), n * (xs + U)), xs)[0]
check(sp.simplify(sol - (M * c - U * n) / (M + n)) == 0, "S1: x = (M c - U n)/(M + n)")
# Wilcke p. 102 prints (m.c - 72 n)/(m + n) with the snow mass n and the water mass m: same form, U = 72.
check(sp.simplify(sol.subs({M: sp.Symbol("m")}) - (sp.Symbol("m") * c - U * n) / (sp.Symbol("m") + n)) == 0, "S1b: Wilcke's printed form")
# Wilcke p. 102 first form, snow mass 1: (m c - 72)/(m + 1)
check(sp.simplify(sol.subs({n: 1, U: 72}) - (M * c - 72) / (M + 1)) == 0, "S1c: n = 1, U = 72")

# S2. Richmann's rule, as Wilcke p. 93 prints it (m c + M C)/(m + M), is the rule with no melting (U = 0). (3.202)
check(sp.simplify(sol.subs(U, 0) - (M * c + n * 0) / (M + n)) == 0, "S2: U = 0 and snow at 0 gives M c/(M + n)")
mix = (M_h * t_h + M_c * t_c) / (M_h + M_c)
check(sp.simplify(sp.solve(sp.Eq(M_h * (t_h - xs), M_c * (xs - t_c)), xs)[0] - mix) == 0, "S2b: Cavendish's and Richmann's mixing rule")
# with the vessel: water equivalent G added to the cold side
mix_G = (M_h * t_h + (M_c + G) * t_c) / (M_h + M_c + G)
check(sp.simplify(sp.solve(sp.Eq(M_h * (t_h - xs), (M_c + G) * (xs - t_c)), xs)[0] - mix_G) == 0, "S2c: vessel of water equivalent G on the cold side")

# S3. The fall: for water:snow = k:1 (M = k n), the no-melting value is c k/(k+1) and
#     c k/(k+1) - x = U/(k+1).  (3.215)  This is the column "D = C - B" of Wilcke's tables.
x_k = sol.subs(M, k * n)
fall = sp.simplify(c * k / (k + 1) - x_k)
check(sp.simplify(fall - U / (k + 1)) == 0, "S3: c k/(k+1) - x = U/(k+1)")
check([sp.Rational(72, kk + 1) for kk in range(1, 7)] == [36, 24, 18, sp.Rational(72, 5), 12, sp.Rational(72, 7)], "S3b: 72/(k+1) for k = 1..6")
# Wilcke's unit from a table: U = (fall) (k+1); the units column of p. 100 is B (k+1).
check(sp.simplify(fall * (k + 1) - U) == 0, "S3c: U = fall x (k+1)")
# the fractions of the unit: 1/2, 1/3, 1/4, ...  (p. 99: "in der Ordnung 1/2, 1/3, 1/4, 1/5")
check([sp.Rational(1, kk + 1) for kk in range(1, 5)] == [sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(1, 4), sp.Rational(1, 5)], "S3d: the order 1/2, 1/3, 1/4, 1/5")

# S4. The zero condition (p. 103 Zusatz): x = 0 exactly when m c = 72 n, i.e. m : n = 72 : c.  (3.207)
check(sp.solve(sp.Eq(sol, 0), c)[0] == U * n / M, "S4: x = 0 when c = U n/M")
check(sp.simplify(sp.solve(sp.Eq(M * c, 72 * n), M)[0] - 72 * n / c) == 0, "S4b: M = 72 n/c")
# the series 72/m (n = 1... c = 72/m for M = m n ... Kastner's table: c = 72, 36, 24, 18, 14.4 for m = 1..5 with n = 1)
check([sp.Rational(72, m_) for m_ in range(1, 10)] == [72, 36, 24, 18, sp.Rational(72, 5), 12, sp.Rational(72, 7), 9, 8], "S4c: 72/m, m = 1..9")
# S5. Boiling water (c = 100): the snow melted per unit mass of water, n/M, cannot exceed 100/72 = 1 7/18.  (3.207)
nb = sp.solve(sp.Eq(M * 100, 72 * n), n)[0]
check(sp.simplify(nb / M - sp.Rational(100, 72)) == 0 and sp.Rational(100, 72) == 1 + sp.Rational(7, 18), "S5: n/M = 100/72 = 1 7/18")
# S6. Error carried to the unit: for n = 1, U = k c - (k+1) x, so dU = -(k+1) dx.  (3.216)
U_of_x = sp.solve(sp.Eq(sp.Symbol("x"), (k * c - U) / (k + 1)), U)[0]
check(sp.simplify(sp.diff(U_of_x, sp.Symbol("x")) + (k + 1)) == 0, "S6: dU/dx = -(k+1)")
# S7. Kastner's conversion: 72 Swedish degrees (100 between ice and boiling) = 72 x 180/100 Fahrenheit degrees.
check(sp.Rational(72) * sp.Rational(180, 100) == sp.Rational(648, 5) and sp.Rational(648, 5) == sp.Rational("129.6"), "S7: 72 x 9/5 = 129.6")
# S8. Wilcke's 1:1 example, p. 95: 98 gives 49; the printed found value 13 1/2 gives a loss 49 - 13 1/2 = 35 1/2.
check(sp.Rational(98, 2) == 49 and 49 - sp.Rational(27, 2) == sp.Rational(71, 2), "S8: 49 - 13 1/2 = 35 1/2")

print("\nPASS (%d checks)" % N)
