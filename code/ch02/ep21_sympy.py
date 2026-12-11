# code/ch02/ep21_sympy.py -- SymPy check of the derivation (2.3) of ep21.md:
# the load of the atmosphere on a piston, Lambda = (pi/4) d^2 sigma varpi_w H.
# Run from ROOT:  python -X utf8 code/ch02/ep21_sympy.py
import sympy as sp

d, H, sig, w, rho, alpha = sp.symbols("d H sigma varpi_w rho alpha", positive=True)

# Step 1: the barometer column of cross-section alpha and height H, mercury of
# weight sigma*varpi_w per unit volume, at rest, with zero push on its top:
# push of the air at the dish level times alpha = weight of the column.
p0 = sp.symbols("p0", positive=True)
sol = sp.solve(sp.Eq(p0 * alpha, sig * w * alpha * H), p0)
assert sol == [sig * w * H]
p0v = sol[0]

# Step 2: the force of a uniform push p0 on a disc of diameter d, by integration
# over rings of radius rho: dF = p0 * 2*pi*rho drho.
F = sp.integrate(p0v * 2 * sp.pi * rho, (rho, 0, d / 2))
Lam = sp.pi / 4 * d ** 2 * sig * w * H
assert sp.simplify(F - Lam) == 0

# Step 3: the load grows as the square of the diameter.
assert sp.simplify(Lam.subs(d, 3 * d) / Lam) == 9
assert sp.simplify(Lam.subs(d, 2 * d) / Lam) == 4

# Step 4: Huygens's numbers: d = 1 pied, H = 55/24 pied, w = 72, sigma = 14.
val = Lam.subs({d: 1, H: sp.Rational(55, 24), w: 72, sig: 14})
assert sp.simplify(val - sp.Rational(1155, 2) * sp.pi) == 0
assert abs(float(val) - 1814.3) < 0.05
print("Lambda =", Lam, "; Huygens's data:", val, "=", round(float(val), 1), "livres")

# Step 5: net force at the start with a fraction r of the air left at p0: (1-r)*Lambda
r = sp.symbols("r", positive=True)
net = Lam - r * p0v * sp.pi / 4 * d ** 2
assert sp.simplify(net - (1 - r) * Lam) == 0
print("net force at the start =", sp.factor(net))
print("PASS")
