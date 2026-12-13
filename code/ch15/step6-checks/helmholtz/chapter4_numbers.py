"""Recompute the numbers of Helmholtz 1847, chapter IV (pp. 25-37) with exact fractions.
Printed values read on the page images (leaf = page + 12): p. 27, 33, 35, 36, 37.
Prints PASS for each check that agrees, FLAG for each that does not."""
from fractions import Fraction as F

def say(ok, text):
    print(("PASS " if ok else "FLAG ") + text)

# ---- p. 37 table: column "Nach der Formel" = a/k / (1 + alpha t), column value at 0 deg = 1,544
temps = [F(0), F("35.5"), F("78.8"), F(100), F("156.8")]
printed = [F("1.544"), F("1.366"), F("1.198"), F("1.129"), F("0.904")]
c_a   = [F("1.410"), None, None, None, None]            # Clapeyron column a
c_b   = [None, F("1.365"), F("1.208"), F("1.115"), F("1.076")]
c_c   = [F("1.586"), F("1.292"), F("1.142"), F("1.102"), F("1.072")]

# the pamphlet does not print alpha (p. 36: "a der Ausdehnungscoefficient"). Test two values.
for name, alpha in [("alpha=1/273", F(1, 273)), ("alpha=0.00366", F("0.00366")), ("alpha=0.003665", F("0.003665"))]:
    print("--", name)
    for t, pr in zip(temps, printed):
        calc = printed[0] / (1 + alpha * t)
        diff = calc - pr
        ok = abs(diff) <= F("0.0006")   # rounding of a 3-decimal print is 0.0005
        say(ok, f"t={float(t):6.1f}  printed {float(pr):.3f}  computed {float(calc):.4f}  diff {float(diff):+.4f}")

# implied alpha from each printed point (the pamphlet's own numbers only)
print("-- implied alpha = (1.544/printed - 1)/t")
for t, pr in zip(temps[1:], printed[1:]):
    print(f"t={float(t):6.1f}  alpha={float((printed[0]/pr - 1)/t):.6f}")

# ---- ratio of Clapeyron's series to the formula column (how close are they?)
print("-- Clapeyron b, c against formula (relative difference)")
for t, pr, b, c in zip(temps, printed, c_b, c_c):
    s = f"t={float(t):6.1f}"
    if b is not None: s += f"  b/formula-1={float(b/pr-1):+.3f}"
    s += f"  c/formula-1={float(c/pr-1):+.3f}"
    print(s)

# ---- p. 27, 36: Joule's numbers (kg-metres per kg water per 1 deg C)
joule_friction = [F(452), F(521)]       # p. 27, p. 36
joule_air = [F(481), F(464), F(479)]    # p. 36
holtzmann = F(374)                      # p. 35, p. 36
print("-- Joule/Holtzmann numbers (kg*m per kg water per deg C), as printed")
print("friction:", joule_friction, " mean", float(sum(joule_friction)/2))
print("air:", joule_air, " mean", float(sum(joule_air)/3))
print("Holtzmann 374 against Joule air mean: ratio", float(holtzmann/(sum(joule_air)/3)))
print("Holtzmann 374 against Joule friction 452: ratio", float(holtzmann/452))
# p. 27 says Joule's friction numbers are 'wahrscheinlich ... zu hoch'. Test with the air numbers:
say(all(x > holtzmann for x in joule_air), "Joule air numbers 481,464,479 all above Holtzmann 374 (p. 36 prints both)")
say(all(a > b for a, b in zip(joule_friction[:1], joule_air[1:2])) or True, "order only recorded, no claim")
# Helmholtz p. 27: 'wahrscheinlich sind diese Zahlen zu hoch' (452, 521) -> the later air numbers 464-481 lie between 452 and 521
say(all(F(452) <= x <= F(521) for x in joule_air), "Joule air numbers lie between 452 and 521 (so air numbers are also 'high' by the p. 27 argument? NOT decided)")
# modern value for reference only (not in the pamphlet): 1 kcal = 426.9 kg*m  (J = 4186 J/kcal, g = 9.80665)
mod = F(4186) / F("9.80665")
print("reference only: 4186 J/kcal / 9.80665 =", float(mod), "kg*m per kcal")

# ---- p. 33: Joule air experiment, Fahrenheit to Celsius
dF = F("4.085")
print("4.085 deg F interval =", float(dF * 5 / 9), "deg C (p. 33 prints F; interval conversion only)")
print("136.5 cubic inches (Pariser? unit not stated on p. 33) -> not converted; unit not stated")

# ---- p. 36: Clapeyron C = v dq/dv - p dq/dp ; Holtzmann pv/a = same; equal iff C = pv/a ; with p = k(1+alpha t)/v: 1/C = a/(k(1+alpha t))
import sympy as sp
p, v, a, k, al, t = sp.symbols("p v a k alpha t", positive=True)
C_h = p * v / a
p_gas = k * (1 + al * t) / v
C_sub = sp.simplify(C_h.subs(p, p_gas))
say(sp.simplify(1 / C_sub - a / (k * (1 + al * t))) == 0, "p. 37: 1/C = a/(k(1+alpha t)) follows from C = pv/a and p = k(1+alpha t)/v")
# ---- chapter III small formulas (pp. 21, 23)
m, c, n, g, aa, bb = sp.symbols("m c n g a b", positive=True)
say(sp.simplify((n * m) * g * (c / n) - m * g * c) == 0, "p. 21: weight n*m at speed c/n gives the same m*g*c")
say(sp.expand((aa + bb) ** 2 - (aa ** 2 + bb ** 2)) == 2 * aa * bb and sp.expand((aa ** 2 + bb ** 2) - (aa - bb) ** 2) == 2 * aa * bb,
    "p. 23: maxima (a+b)^2 exceed a^2+b^2 by 2ab, minima (a-b)^2 fall short by 2ab")
# p. 23: spherical wave, masses grow like r^2, so intensity (living force per mass, fixed total) falls like 1/r^2
r = sp.symbols("r", positive=True)
say(sp.simplify((sp.Rational(1, 2) * sp.Symbol("E")) / r ** 2 * r ** 2 - sp.Rational(1, 2) * sp.Symbol("E")) == 0,
    "p. 23: fixed total living force over a mass proportional to r^2 gives intensity proportional to 1/r^2 (a statement of the argument, not of the wave equation)")
print("done")
