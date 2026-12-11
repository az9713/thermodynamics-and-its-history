# code/ch02/ep29_sympy.py -- SymPy checks of the derivations of episode 2.9 (ch02/ep29.md).
#   S1. Newcomen's rule (2.181): N(d) = (112 q + 10 rho)/d^2 = 11.2 - 1.2 rho/d^2 with d^2 = 10 q + rho;
#       N <= 11.2, equality iff rho = 0; N > 11 iff d^2 > 6 rho; a 100-lb hundred gives 10 for all d;
#       general c: N = c/10 - (c/10 - 10) rho/d^2; c = 120 gives 5800 lb at 22 in (p. 468).
#   S2. Beighton's measurement equation (2.184): beta = n V_c / (m v_p); the printed proportion
#       (one pint in place of m pints) is m times beta.
#   S3. Beighton's table (2.187): G(d) = (pi/4) d^2 36/282; the row columns are 2G, G w, 32 G, 1920 G.
#   S4. Belidor's area (2.190): (22/7)/4 (30/12)^2 = 275/56 = 4 51/56; times 2205 = 86625/8.
#   S5. The 6 : 5 test (2.194): Lambda/R >= 6/5 iff R <= 5 Lambda/6; shortfalls for 9165 and 9462.
#   S6. The safety valve (2.184a): the steel-yard weighs p - p0 on the valve; p = p0 (1 + w/(a p0)).
# Run from ROOT:  python -X utf8 code/ch02/ep29_sympy.py     (prints PASS at the end)
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


# S1 --------------------------------------------------------------------------
q, rho, d = sp.symbols("q rho d", nonnegative=True, integer=True)
D2 = 10 * q + rho
Nd = (112 * q + 10 * rho) / D2
check(sp.simplify(Nd - (sp.Rational(56, 5) - sp.Rational(6, 5) * rho / D2)) == 0, "N = 11.2 - 1.2 rho / d^2")
check(sp.simplify((100 * q + 10 * rho) / D2 - 10) == 0, "100-lb hundred: N = 10 identically")
# N - 11 = (d^2 - 6 rho) / (5 d^2): sign of d^2 - 6 rho
check(sp.simplify(Nd - 11 - (D2 - 6 * rho) / (5 * D2)) == 0, "N - 11 = (d^2 - 6 rho)/(5 d^2)")
check(sp.simplify(sp.Rational(56, 5) - Nd - sp.Rational(6, 5) * rho / D2) == 0, "11.2 - N = 1.2 rho/d^2 >= 0")
# the last digit of a square is one of 0,1,4,5,6,9, so rho <= 9 and d^2 > 54 suffices: d >= 8
check(sorted({(k * k) % 10 for k in range(10)}) == [0, 1, 4, 5, 6, 9], "last digits of squares")
check(all(k * k > 6 * ((k * k) % 10) for k in range(8, 1000)), "d >= 8 gives N > 11")
check(Nd.subs({q: 48, rho: 4}) == sp.Rational(1354, 121), "d = 22: 1354/121")
c = sp.symbols("c", positive=True)
Nc = (c * q + 10 * rho) / D2
check(sp.simplify(Nc - (c / 10 - (c / 10 - 10) * rho / D2)) == 0, "general c: N = c/10 - (c/10 - 10) rho/d^2")
check(sp.simplify(Nc.subs(c, 120) - (12 - 2 * rho / D2)) == 0, "c = 120: N = 12 - 2 rho/d^2")
check(Nc.subs({c: 120, q: 48, rho: 4}) == sp.Rational(5800, 484), "c = 120, d = 22: 5800/484")
print("S1: N(d) = 11.2 - 1.2 rho/d^2; N - 11 = (d^2 - 6 rho)/(5 d^2); 100-lb hundred -> 10")

# S2 --------------------------------------------------------------------------
n, Vc, m, vp, g = sp.symbols("n V_c m v_p g", positive=True)
beta = n * Vc * g / (m * vp)              # steam volume a minute / water volume a minute (g = in^3 per gallon)
printed = n * Vc * g / vp                  # Beighton's proportion: 38,2 in : 1808 gal :: 1 in : x
check(sp.simplify(printed / beta - m) == 0, "printed = m beta")
val = beta.subs({n: 16, Vc: 113, g: 282, m: 5, vp: sp.Rational(382, 10)})
check(sp.nsimplify(val) == sp.Rational(16 * 113 * 282 * 10, 5 * 382), "beta exact fraction")
check(abs(float(val) - 2669.4) < 0.05, "beta = 2669.4")
# uncertainty: beta is decreasing in m, so the bounds come from the ends of the pint interval
check(sp.diff(beta, m).equals(-n * Vc * g / (m ** 2 * vp)), "d beta / d m < 0")
print("S2: printed proportion = m x beta; beta(5 pints) =", round(float(val), 1))

# S3 --------------------------------------------------------------------------
dd = sp.symbols("d", positive=True)
G = sp.pi / 4 * dd ** 2 * 36 / 282
check(sp.simplify(G - 3 * sp.pi * dd ** 2 / 94) == 0, "G(d) = 3 pi d^2 / 94")
check(abs(float(G.subs(dd, 12)) - 14.438) < 0.0005, "G(12) = 14.438")
check(sp.simplify(2 * G * 16 * 60 - 1920 * G) == 0, "gallons an hour = 1920 G (6-ft stroke, 16 a minute)")
print("S3: G(d) = 3 pi d^2/94 gallons a yard; an hour 1920 G gallons")

# S4 --------------------------------------------------------------------------
area = sp.Rational(22, 7) / 4 * sp.Rational(30, 12) ** 2
check(area == sp.Rational(275, 56) and area == 4 + sp.Rational(51, 56), "275/56 = 4 51/56")
check(area * 2205 == sp.Rational(86625, 8), "x 2205 = 86625/8 = 10828 1/8")
print("S4: area", area, "; load", area * 2205)

# S5 --------------------------------------------------------------------------
Lam, R = sp.symbols("Lambda R", positive=True)
check(sp.simplify(sp.Rational(6, 5) * R - Lam - sp.Rational(6, 5) * (R - sp.Rational(5, 6) * Lam)) == 0,
      "Lambda >= 6R/5 iff R <= 5 Lambda / 6")
lim = sp.Rational(5, 6) * 10828
check(9165 > lim and 9462 > lim, "both resistances exceed the 6 : 5 limit")
check(abs(float(9165 - lim) - 141.67) < 0.01 and abs(float(9462 - lim) - 438.67) < 0.01, "141.7 and 438.7 livres")
print("S5: limit", float(lim), "; excess of 9165:", float(9165 - lim), "; of 9462:", float(9462 - lim))

# S6 --------------------------------------------------------------------------
p, p0, w, a = sp.symbols("p p_0 w a", positive=True)
balance = sp.Eq(p * a, p0 * a + w)        # steam below the valve; outside air and the steel-yard load above
sol = sp.solve(balance, p)[0]
check(sp.simplify(sol - p0 * (1 + w / (a * p0))) == 0, "p = p0 (1 + w/(a p0))")
excess = (sol - p0) / p0
check(sp.simplify(excess.subs({w: 1, a: 1, p0: sp.Rational(237, 16)}) - sp.Rational(16, 237)) == 0,
      "1 lb on 1 sq in at 14 lb 13 oz: excess 16/237 = 1/14.8125 of the air")
print("S6: p = p0 (1 + w/(a p0)); excess 16/237 =", float(sp.Rational(16, 237)))

print(f"\nPASS ({N} checks)")
