"""SymPy checks of the chain of Clausius 1858 (Ann. 105, pp. 245 to 251). Prints PASS last.
(1) eq. (2)/(3)/(4)/(5): alpha = pi rho^2 / lambda^3 and W = exp(-alpha x).
(2) mean distance: integral of x * alpha*exp(-alpha x) from 0 to oo = 1/alpha = lambda^3/(pi rho^2) = l' (eq. 6).
(3) eq. (7), (7a): l = (3/4) l' and l/rho = lambda^3 / ((4/3) pi rho^3).
(4) the filling 1/1000: lambda/rho = (4000 pi / 3)^(1/3); l'/rho, l/rho, l'/lambda, l/lambda.
(5) eq. (11), (12): W at x = l' is exp(-1); the fractions 0.3679 and 0.6321; exp(-10).
(6) the factor 3/4: a test that the print's own premises give it (agent's check, layer 2; not a claim about the print):
    the moving point among resting spheres has mean path l'; for all spheres in motion with one speed v the relative speed
    of two molecules (isotropic directions) has mean (4/3) v (the mean of |v1 - v2| over directions: 4/3 v); the number of
    collisions per unit time grows in the ratio 4/3, so l = (3/4) l'. That uses the rate of collisions (a premise not in the print)."""
import sympy as sp
x, a, lam, rho, d = sp.symbols("x alpha lambda rho delta", positive=True)
# (1) layer argument: probability of passing a layer of thickness delta = 1 - (pi rho^2/lambda^3) delta (eq. 3)
alpha = sp.pi * rho**2 / lam**3
W = sp.exp(-alpha * x)
W_delta = sp.series(sp.exp(-alpha * d), d, 0, 2).removeO()
assert sp.simplify(W_delta - (1 - alpha * d)) == 0
# (2) integral
l1 = sp.integrate(x * alpha * sp.exp(-alpha * x), (x, 0, sp.oo))
assert sp.simplify(l1 - lam**3 / (sp.pi * rho**2)) == 0
# the number of points caught between x and x+dx: N W(x) alpha dx, and the check that this is -dN
Nn = sp.symbols("N", positive=True)
assert sp.simplify(-sp.diff(Nn * W, x) - Nn * W * alpha) == 0
# total caught = N
assert sp.simplify(sp.integrate(alpha * sp.exp(-alpha * x), (x, 0, sp.oo)) - 1) == 0
# (3)
l = sp.Rational(3, 4) * l1
assert sp.simplify(l / rho - lam**3 / (sp.Rational(4, 3) * sp.pi * rho**3)) == 0
# (4) the example
fill = sp.Rational(1, 1000)
ratio = sp.Rational(4, 3) * sp.pi / fill            # lambda^3 / rho^3 for a filling 1/1000 with (4/3) pi rho^3 per lambda^3
lr = ratio ** sp.Rational(1, 3)
lr_n = sp.N(lr, 12)
l1_over_rho = sp.simplify((lam**3 / (sp.pi * rho**2) / rho).subs(lam, lr * rho))
l_over_rho = sp.simplify(sp.Rational(3, 4) * l1_over_rho)
print("lambda/rho =", sp.N(lr, 8), "(print (8): 16,12)")
print("l'/rho =", sp.N(l1_over_rho, 8), "exact", l1_over_rho, "(print (9): 1333)")
print("l/rho =", sp.N(l_over_rho, 8), "exact", l_over_rho, "(print (10): 1000)")
print("l'/lambda =", sp.N(l1_over_rho / lr, 8), "(print (9): 83)")
print("l/lambda =", sp.N(l_over_rho / lr, 8), "(print (10): 61; p. 251: 62)")
assert abs(float(l1_over_rho) - 4000 / 3) < 1e-9 and abs(float(l_over_rho) - 1000) < 1e-9
assert round(float(l1_over_rho / lr)) == 83
assert round(float(l_over_rho / lr)) == 62        # the quotient is 62, not 61
# (5)
assert sp.simplify(W.subs(x, l1) - sp.exp(-1)) == 0
print("e^-1 =", sp.N(sp.exp(-1), 6), " 1 - e^-1 =", sp.N(1 - sp.exp(-1), 6), " e^-10 =", sp.N(sp.exp(-10), 6))
assert round(float(sp.exp(-1)), 4) == 0.3679 and round(float(1 - sp.exp(-1)), 4) == 0.6321
assert abs(float(sp.exp(-10)) - 0.000045) < 1e-6
# (6) the factor 3/4 (agent's check, premise: equal speeds, isotropic directions, relative speed)
th, ph = sp.symbols("theta phi", positive=True)
v = sp.symbols("v", positive=True)
mean_rel = sp.integrate(sp.sqrt(2 * v**2 * (1 - sp.cos(th))) * sp.sin(th), (th, 0, sp.pi)) / 2
mean_rel = sp.simplify(mean_rel)
print("mean relative speed / v =", mean_rel / v)
assert sp.simplify(mean_rel / v - sp.Rational(4, 3)) == 0
assert sp.simplify(1 / (mean_rel / v) - sp.Rational(3, 4)) == 0
print("3/4 follows from the mean relative speed 4/3 v (agent's check; premise not in the print)")
print("PASS")
