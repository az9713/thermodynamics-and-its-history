"""James Thomson 1849 (Trans. RSE 16, art. XXXVII, pp. 575 to 580): arithmetic and algebra.
Printed values (page images, p. 579 and p. 580):
  ice volume 1.087 per 1 of water  (p. 579)   -> EF = .087 ft
  work of one stroke = .087 * p foot-pounds     (p. 580)
  heat to melt one cubic foot of ice = 4925 thermic units (p. 580)
  work of one thermic unit descending one degree about 0 C = 4.97 foot-pounds (p. 580; 'preceding paper')
  4925 x 4.97 x t = .087 x p ; t = .00000355 p (eq. 1) ; 1 atm = 2120 lb/sq ft ; t = .0075 ; t = .0075 n (eq. 2)
  footnote: atmosphere = 760 mm = 29.92 in
Account (ch16-account.md): 1 mm Hg = 2.7896 lb per sq ft (Account p. 558 sec. 35).
Table I first rows (code/ch16/step6-checks/account/table1.csv): 4.960 at 0.5 deg, 4.946 at 1.5 deg.
Agent's symbols are marked.
"""
from fractions import Fraction as F
import sympy as sp

flags = []

# 1. The printed arithmetic of p. 580
a = F(4925) * F("4.97")           # 24477.25
coef = F("0.087") / a
print("printed coefficient eq.(1): 0.00000355 ; recomputed:", float(coef))
if abs(float(coef) - 3.55e-6) > 0.005e-6:
    flags.append("coef eq1")
t1 = coef * 2120
print("t for 2120 lb/sq ft (printed 0.0075):", float(t1), "difference", float(t1) - 0.0075)
# the printed value has 2 figures (.0075): FLAG if more than 1 per cent from it? last digit counts +-1 in 4th decimal place
if abs(float(t1) - 0.0075) > 0.0001:
    flags.append("t1")
t_with_printed_coef = F("0.00000355") * 2120
print("using the printed coefficient 0.00000355 x 2120 =", float(t_with_printed_coef))
assert round(float(t_with_printed_coef), 4) == 0.0075

# 2. The pressure of one atmosphere in pounds on the square foot
p_atm = F(760) * F("2.7896")
print("1 atm = 760 mm x 2.7896 =", float(p_atm), "(printed 2120)")
if abs(float(p_atm) - 2120) > 1:
    flags.append("atm")

# 3. Volume: 1.087 ft^3 of ice -> 1 ft^3 of water ; EF
EF = F("1.087") - 1
print("EF =", EF, "(printed .087)")
assert EF == F("0.087")

# 4. mu at 0 degrees: 4.97 is not a row of Table I (rows are at 0.5, 1.5 ...): linear extrapolation
mu05, mu15 = F("4.960"), F("4.946")
mu0 = mu05 + (mu05 - mu15) / 2
print("Table I linear extrapolation to 0 deg:", float(mu0), "(print: 4.97)")
if abs(float(mu0) - 4.97) > 0.005:
    flags.append("mu0")
print("Table I first row (mean over 0 to 1 deg):", float(mu05))

# 5. 4925 thermic units per cubic foot of ice? agent's inference: weight of 1 ft^3 of water in lb is not printed
# 4925 / 79 = 62.34 ; 4925 / 80 = 61.56 ; (agent: the print gives neither the latent heat per lb nor the weight)
for L in (79, 79.25, 79.4, 80):
    print("agent: 4925 /", L, "=", 4925 / L, "lb per cubic foot")
# the cubic foot of water as ice; the print says 'rather more than a cubic foot'

# 6. SymPy: derivation of the formula (agent's version), steps from the printed cycle
t, p, dv, H, mu, Lw, w = sp.symbols("t p dv H mu L w", positive=True)
# cycle: Process 1 absorbs heat H (latent heat of a cubic foot of ice) at 0 deg, Process 3 gives H at -t deg;
# net work W = dv * p (area of the rectangle, p. 580): fm = p, ef = EF = dv.
W = dv * p
# Carnot (print, using the account's mu): work of H units of heat descending t degrees = H * mu * t
W_carnot = H * mu * t
sol = sp.solve(sp.Eq(W_carnot, W), t)[0]
print("symbolic result: t =", sol)
assert sp.simplify(sol - dv * p / (H * mu)) == 0
num = sol.subs({dv: sp.Rational(87, 1000), H: 4925, mu: sp.Rational(497, 100)})
print("t / p =", sp.N(num / p, 8))
n_atm = sp.symbols("n", positive=True)
res = sp.N(num.subs(p, 2120 * n_atm) / n_atm, 8)
print("t / n =", res, "degrees C per atmosphere")
assert abs(float(res) - 0.0075) < 0.0001

print("FLAGS:", flags)
print("PASS")
