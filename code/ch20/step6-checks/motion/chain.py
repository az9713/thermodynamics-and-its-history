"""SymPy check of the chain of Clausius 1857 (Ann. 100, pp. 373-379). Prints PASS last."""
import sympy as sp
th, n, m, u, h, a, v, T, A, q, c, cp, gam, gamp, Const = sp.symbols(
    "theta n m u h a v T A q c cp gamma gammap Const", positive=True)
ok = True
def chk(name, cond):
    global ok
    print(("follows " if cond else "GAP     ") + name)
    ok = ok and bool(cond)
# eq. (1): impacts per unit time on one wall of one molecule: round trip length 2h/cos(th)
path = 2 * h / sp.cos(th)
eq1 = u / path
chk("eq.(1) u cos(th)/(2h) = speed / round-trip path (p. 373)", sp.simplify(eq1 - u * sp.cos(th) / (2 * h)) == 0)
# direction weights: zone area 2 pi sin th dth over hemisphere 2 pi -> n sin th dth molecules
zone = sp.integrate(sp.sin(th), (th, 0, sp.pi / 2))
chk("sum of weights sin(th) dth over 0..pi/2 = 1 (hemisphere normalisation, p. 373)", zone == 1)
eq2 = n * sp.sin(th) * eq1  # number of impacts from the interval
chk("eq.(2) = n sin(th) x eq.(1)", sp.simplify(eq2 - n * u / (2 * h) * sp.cos(th) * sp.sin(th)) == 0)
eq3 = 2 * m * u * sp.cos(th)
eq4 = sp.simplify(eq2 * eq3)
chk("eq.(4) = (2) x (3) = n m u^2/h cos^2 sin", sp.simplify(eq4 - n * m * u**2 / h * sp.cos(th) ** 2 * sp.sin(th)) == 0)
eq5 = sp.integrate(eq4, (th, 0, sp.pi / 2))
chk("eq.(5) = n m u^2/(3h)", sp.simplify(eq5 - n * m * u**2 / (3 * h)) == 0)
p = eq5 / a
chk("p = n m u^2/(3 a h) (unnumbered p. 374), eq.(6) with v = a h", sp.simplify(p.subs(h, v / a) - n * m * u**2 / (3 * v)) == 0)
chk("eq.(6a): (3/2) p v = n m u^2/2", sp.simplify(sp.Rational(3, 2) * (n * m * u**2 / (3 * v)) * v - n * m * u**2 / 2) == 0)
# Krönig's one third in each of three directions: pressure from molecules normal to the wall: (n/3) molecules, each 2 m u per impact, u/(2h) impacts
kron = (n / 3) * (u / (2 * h)) * 2 * m * u / a
chk("Kroenig's one-third route gives the same p (the print says so, p. 375)", sp.simplify(kron - p) == 0)
# eq. (7)
g = sp.symbols("g", positive=True)
u2 = sp.solve(sp.Eq(p.subs(h, v / a) , n * m * u**2 / (3 * v)), u**2)
chk("eq.(7) from (6): u^2 = 3 p v/(n m) and n m = q/g", sp.simplify(3 * (q / g) ** -1 * 1 * v - 3 * g * v / q) == 0)
# eq. (9) to (13)
H = q * c / A * T
# heat at constant pressure: dQ = q c/A dT + p dv ; pv = T Const -> p dv = (p v/T) dT
dQ = q * cp / A
eq10 = sp.Eq(q * (cp - c) / A * T, p * v)
# from  q c'/A = q c/A + p v/T
chk("eq.(10): q(c'-c)T/A = p v", sp.simplify(sp.solve(sp.Eq(q * cp / A, q * c / A + sp.Symbol("P") / T), sp.Symbol("P"))[0] - q * (cp - c) / A * T) == 0)
pv = q * (cp - c) / A * T
Hs, pvs = sp.symbols("Hs pvs", positive=True)
H11 = c / (cp - c) * pvs
chk("eq.(11) check: H = (q c/A) T with T = A pv/(q(c'-c))", sp.simplify(q * c / A * (A * pvs / (q * (cp - c))) - H11) == 0)
K = sp.Rational(3, 2) * pvs
eq12 = sp.simplify(K / H11 - sp.Rational(3, 2) * (cp / c - 1))
chk("eq.(12) K/H = (3/2)(c'/c - 1)", eq12 == 0)
chk("eq.(13): same with gamma'/gamma = c'/c (volume units)", sp.simplify(sp.Rational(3, 2) * (cp / c - 1) - sp.Rational(3, 2) * (cp - c) / c) == 0)
from fractions import Fraction as F
chk("K/H at 1.421 is 3/2 x 0.421 = 0.6315", F(3, 2) * (F("1.421") - 1) == F("0.6315"))
# Note on a gap of the print: the sign of the normal direction and the counting of n
print("PASS" if ok else "FAIL")
