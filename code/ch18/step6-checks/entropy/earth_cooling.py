"""Recompute the numbers of Thomson 1862, Trans. R. Soc. Edinburgh 23 pp. 157-169 (task entropy, chapter 18).
python -X utf8 -I earth_cooling.py
FLAG lines show a printed number that differs from the recomputed one. A FLAG is not a failure.
The last line is PASS when the symbolic checks hold."""
import math
from fractions import Fraction
import sympy as sp

# --- symbolic checks of p. 161-162 (Fourier solution) ---
x, t, k, V, v0, z = sp.symbols("x t kappa V v0 z", positive=True)
dvdx = V / sp.sqrt(sp.pi * k * t) * sp.exp(-x**2 / (4 * k * t))
v = v0 + V * sp.erf(x / (2 * sp.sqrt(k * t)))          # 2/sqrt(pi) * integral_0^u exp(-z^2) dz = erf(u)
assert sp.simplify(sp.diff(v, x) - dvdx) == 0           # printed proposition (3)
assert sp.simplify(sp.diff(v, t) - k * sp.diff(v, x, 2)) == 0   # printed proposition (1): dv/dt = kappa d2v/dx2
assert sp.integrate(sp.exp(-z**2), (z, 0, sp.oo)) == sp.sqrt(sp.pi) / 2   # "1/2 sqrt(pi)" p. 162
print("symbolic: PDE, dv/dx, and the integral 1/2*sqrt(pi) hold")

kap = 400.0  # ft^2 per year, p. 162 (read from Thomson 1860)
Vv = 7000.0  # deg F, p. 164 example
def grad(V_, t_, x_):
    return V_ / math.sqrt(math.pi * kap * t_) * math.exp(-x_**2 / (4 * kap * t_))
def flag(name, printed, calc, tol):
    ok = abs(printed - calc) <= tol * abs(calc)
    print(("ok   " if ok else "FLAG ") + "%s: printed %s, recomputed %.6g" % (name, printed, calc))

# --- p. 162, section 15 ---
flag("sqrt(pi*400) (printed 35.4)", 35.4, math.sqrt(math.pi * 400), 0.005)
flag("exp(-5.6) (printed about 1/270)", 1 / 270, math.exp(-5.6), 0.01)
print("exponent x^2/(1600 t) at x=3,000,000 ft, t=1e9: %.4f (printed 5.6)" % (3e6**2 / (1600 * 1e9)))
flag("3,000,000 ft in miles (printed 568)", 568, 3e6 / 5280, 0.001)
# --- p. 163, section 16 ---
flag("sqrt(pi*kappa*t) at t=1e8 (printed 354000)", 354000, math.sqrt(math.pi * kap * 1e8), 0.005)
flag("4 kappa t at t=1e8 (printed 160000000000)", 1.6e11, 4 * kap * 1e8, 1e-9)
flag("scale 1/50.6 of a degree per foot: 354000/7000", 50.6, 354000 / 7000, 0.005)
flag("scale 1/(0.5 sqrt(pi)) * 7000 (printed 7900)", 7900, 7000 / (0.5 * math.sqrt(math.pi)), 0.005)
g0 = grad(Vv, 1e8, 0)
flag("surface gradient, 1/x with x=51 (printed 1/51)", 51, 1 / g0, 0.01)
flag("gradient at 400,000 ft, 1/x with x=141 (printed 1/141)", 141, 1 / grad(Vv, 1e8, 4e5), 0.01)
g8 = grad(Vv, 1e8, 8e5)
print("gradient at 800,000 ft: 1/%.0f; printed 'less than 1/2550': %s" % (1 / g8, g8 < 1 / 2550))
print("ratio at 800,000 ft to surface value: %.5f; printed 'less than 1/50': %s" % (g8 / g0, g8 / g0 < 1 / 50))
print("ratio at 100,000 ft to surface value: %.4f (printed 'sensibly 1/51 for the first 100,000 feet or so')" % (grad(Vv, 1e8, 1e5) / g0))
# --- p. 163-164, sections 17-18 ---
flag("gradient at 10,000 yr, V=7000 (printed 2 deg per foot)", 2, grad(Vv, 1e4, 0), 0.02)
for yr, pr in [(40000, Fraction(1)), (160000, Fraction(1, 2)), (4000000, Fraction(1, 10)), (100000000, Fraction(1, 50))]:
    ex = 2 * Fraction(10000, yr) ** Fraction(1, 2) if False else 2 * math.sqrt(10000 / yr)
    flag("p.164 table at %d yr (printed %s)" % (yr, pr), float(pr), ex, 0.005)
print("1e8 - 4e6 =", 100000000 - 4000000, "(printed 96,000,000)")
print("thickness ratio sqrt(4e6/1e8) = %s (printed 1/5th)" % Fraction(math.isqrt(4000000), math.isqrt(100000000)))
# --- p. 160, section 10: age from t = V^2 / (pi kappa G^2) with G = 1/50 deg per foot ---
G = 1 / 50
for Vm, pr in [(10000, 200e6), (7000, 98e6)]:
    flag("age for melting temperature %d F (printed %d)" % (Vm, pr), pr, Vm**2 / (math.pi * kap * G**2), 0.02)
print("ratio of the two printed ages 200/98 = %.4f; (10000/7000)^2 = %.4f" % (200 / 98, (10000 / 7000) ** 2))
# --- p. 160, Poisson transit: V = G sqrt(pi kappa t) for 1250 and 5000 years (printed 25 and 50 deg F) ---
for yr, pr in [(1250, 25), (5000, 50)]:
    flag("Poisson excess at %d yr (printed %d)" % (yr, pr), pr, G * math.sqrt(math.pi * kap * yr), 0.02)
# --- p. 161, limits 20 and 400 million: table, not a reproduction ---
print("age t = V^2/(pi kappa G^2) for V=7000 (kappa=400) at several G (p. 158 range 1/110 to 1/15):")
for d in (15, 20, 50, 100, 110):
    print("  G=1/%d  t=%.3g years" % (d, 7000**2 * d**2 / (math.pi * kap)))
print("FLAG p. 161 limits 20,000,000 and 400,000,000 are not reproduced by one printed set of inputs;"
      " the print gives only 'very wide limits' for rock constants (kappa to about half or 1.5 times)")
print("PASS")
