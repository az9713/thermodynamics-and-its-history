# code/ch02/ep22_sympy.py -- SymPy check of the derivations of ep22.md:
# (2.20) area ratio, (2.22) the lever valve as a balance of moments, the rod.
# Run from ROOT:  python -X utf8 code/ch02/ep22_sympy.py
import sympy as sp

d, d1 = sp.symbols("d d1", positive=True)
area = lambda x: sp.pi / 4 * x ** 2
assert sp.simplify(area(d) / area(d1) - (d / d1) ** 2) == 0
assert area(sp.Rational(2, 5)) / area(1) == sp.Rational(4, 25)

# Moments about the fulcrum L. Valve P at arm lP, weight Q at arm lM, rod moment R
# (lb.in about L), inside push p*a and outside push p0*a on the valve, at arm lP.
p, p0, a, Q, lP, lM, R = sp.symbols("p p0 a Q l_P l_M R", positive=True)
balance = sp.Eq((p - p0) * a * lP, Q * lM + R)
x = sp.solve(balance, p)[0]
excess_airs = sp.simplify((x - p0) / p0)
assert sp.simplify(excess_airs - (Q * lM + R) / (p0 * a * lP)) == 0
vals = {Q: 1, lM: 12, lP: 1, R: 4, a: sp.Rational(4, 25), p0: 12}   # p0 in lb on a round inch
e = excess_airs.subs(vals)
assert e == sp.Rational(25, 3)
assert (x / p0).subs(vals) == sp.Rational(28, 3)
print("excess =", e, "airs; inside =", (x / p0).subs(vals), "airs")
# Papin's rounded count: p0*a = 2 lb exactly
e2 = ((Q * lM + R) / 2).subs(vals)
assert e2 == 8
# A uniform rod of length lM and weight w has moment w*lM/2 about L
w = sp.symbols("w", positive=True)
assert sp.solve(sp.Eq(w * 12 / 2, 4), w) == [sp.Rational(2, 3)]
# Weight alone (no rod): 12/1.92 = 25/4
assert ((Q * lM) / (p0 * a * lP)).subs(vals) == sp.Rational(25, 4)
print("PASS")
