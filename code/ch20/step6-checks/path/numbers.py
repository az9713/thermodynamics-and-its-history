"""Exact-fraction check of the example of Clausius 1858, p. 250 (eq. (8) to (10)) and p. 251. Prints PASS last; FLAG for a printed value that differs.
Inputs as printed: filling 1/1000 (p. 250), eq. (7a), (6), (7)."""
from fractions import Fraction
import math
fill = Fraction(1, 1000)                       # printed: "nur ein Tausendstel"
R = 1 / fill                                    # lambda^3 / ((4/3) pi rho^3) = 1000 (printed)
pi = math.pi
lam_over_rho = (R * 4 * pi / 3) ** (1 / 3)      # from (4/3) pi rho^3 = lambda^3 / 1000
l_over_rho = float(R)                           # (7a): l/rho = lambda^3/((4/3) pi rho^3) = 1000
lp_over_rho = float(R * Fraction(4, 3))         # (6) = (4/3) l: l'/rho = 4000/3
rows = [
    ("lambda/rho", 16.12, lam_over_rho, "(8) p. 250"),
    ("l'/rho", 1333, lp_over_rho, "(9) p. 250"),
    ("l'/lambda", 83, lp_over_rho / lam_over_rho, "(9) p. 250 and p. 251"),
    ("l/rho", 1000, l_over_rho, "(10) p. 250"),
    ("l/lambda", 61, l_over_rho / lam_over_rho, "(10) p. 250 prints 61; p. 251 prints 62"),
    ("l/lambda (p. 251)", 62, l_over_rho / lam_over_rho, "p. 251: '83 lambda und 62 lambda'"),
]
for name, printed, mine, where in rows:
    diff = mine - printed
    # tolerance: the last printed digit counts as +-1 (BRIEF-paper.md B); for 61 and 62 that is 1 in the units
    unit = 0.01 if isinstance(printed, float) else 1
    flag = "FLAG" if abs(diff) > unit * 0.5 + 1e-9 else "ok"
    print(f"{name:20s} printed {printed!s:8s} mine {mine:12.6f} diff {diff:+.6f} {flag} {where}")
print("1000/16.12 =", 1000 / 16.12, "; 1000/16.119 =", 1000 / lam_over_rho, "; (3/4) x 83 =", 0.75 * 83, "; (3/4) x 82.7 =", 0.75 * 82.7)
print("cube root of (4000 pi/3) =", lam_over_rho)
# the table (11), (12)
for k, printed in ((1, 0.3679), (2, None), (3, None), (10, 0.000045)):
    print(f"e^-{k} = {math.exp(-k):.6f}" + (f" (printed {printed})" if printed else ""))
print(f"1 - e^-1 = {1 - math.exp(-1):.4f} (printed 0,6321)")
assert abs(lam_over_rho - 16.1199) < 1e-3
assert abs(l_over_rho / lam_over_rho - 62.03) < 0.01
print("PASS")
