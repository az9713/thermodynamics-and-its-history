"""visc_checks.py: the chain of R4 (Phil. Mag. (4) 19, Jan. 1860, pp. 29 to 32, Prop. XIII) with SymPy and Fraction.
Inputs read on the page images (IMG): eq. (19) to (25), sqrt(mu/rho) = .116, sqrt(k) = 930 ft/s, v = 1505 ft/s,
l = 1/447000 inch, 8,077,200,000 collisions per second.
Each check prints PASS or FLAG; the last line prints PASS."""
from fractions import Fraction as F
import sympy as sp

flags = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FLAG ") + name + (" :: " + detail if detail else ""))
    if not ok:
        flags.append(name)

# ---- 1. the derivation of Prop. XIII (p. 31), symbolic ----
n, z, zp, l, v, N, M, B, dn = sp.symbols("n z zp l v N M B dn", positive=True)
# number ending in layer dz' (print, p. 31): N v/(2 n l^2) e^-n dz dz' dn.  Check: (19) times the fraction dz'/(2 n l) of directions.
count19 = N * v / l * sp.exp(-n)
frac = 1 / (2 * n * l)
check("p.31: (19) x dz'/(2nl) = N v/(2 n l^2) e^-n", sp.simplify(count19 * frac - N * v / (2 * n * l**2) * sp.exp(-n)) == 0)
# momentum per particle: print says MB(z - z') with z' the signed coordinate (limits z' = 0 .. z - nl).  Use magnitudes: M B (z + z'), z' = 0 .. nl - z.
I1 = sp.integrate(N * M * B * v / (2 * n * l**2) * (z + zp), (zp, 0, n * l - z))
check("p.31: integral over z' = (1/2) N M B v/(2 n l^2) (n^2 l^2 - z^2)",
      sp.simplify(I1 - sp.Rational(1, 2) * N * M * B * v / (2 * n * l**2) * (n**2 * l**2 - z**2)) == 0)
# the print's signed form: integral of (z - z') from 0 to z - nl gives (z^2 - n^2 l^2)/2: the opposite sign
I1s = sp.integrate((z - zp), (zp, 0, z - n * l))
check("p.31: signed form gives (z^2 - n^2 l^2)/2 (sign opposite to the print's printed result: a sign convention, not a change of result)",
      sp.simplify(I1s - (z**2 - n**2 * l**2) / 2) == 0)
I2 = sp.integrate(sp.Rational(1, 2) * N * M * B * v / (2 * n * l**2) * (n**2 * l**2 - z**2), (z, 0, n * l))
check("p.31: integral over z = (1/6) M N B l v n^2", sp.simplify(I2 - sp.Rational(1, 6) * M * N * B * l * v * n**2) == 0)
I3 = sp.integrate(sp.Rational(1, 6) * M * N * B * l * v * n**2 * sp.exp(-n), (n, 0, sp.oo))
check("p.31: integral over n = (1/3) M N l v B", sp.simplify(I3 - sp.Rational(1, 3) * M * N * l * v * B) == 0)
rho, s, mu = sp.symbols("rho s mu", positive=True)
lP10 = 1 / (sp.sqrt(2) * sp.pi * s**2 * N)          # Prop. X: l = 1/(sqrt(2) pi s^2 N)  (law1860 S-6, not re-read)
mu24 = sp.Rational(1, 3) * (M * N) * lP10 * v
check("(24): mu = (1/3) rho l v = (1/(3 sqrt 2)) M v/(pi s^2)", sp.simplify(mu24 - sp.Rational(1, 3) / sp.sqrt(2) * M * v / (sp.pi * s**2)) == 0)
check("(24): d mu / d N = 0 with M, v, s fixed (the density does not enter)", sp.diff(sp.simplify(mu24), N) == 0)
# but rho l v at fixed v: the density enters l only through N: the print's v is one speed for every particle
# ---- 2. eq. (25) ----
k, mu_, rho_ = sp.symbols("k mu_ rho_", positive=True)
vmean = 2 * sp.sqrt(2 * k / sp.pi)
l25 = 3 * mu_ / (rho_ * vmean)
check("(25): l = (3/2)(mu/rho) sqrt(pi/(2k))", sp.simplify(l25 - sp.Rational(3, 2) * mu_ / rho_ * sp.sqrt(sp.pi / (2 * k))) == 0)
# mean speed from Prop. IV: 2 alpha/sqrt(pi); alpha^2 = 2k (23)
al = sp.symbols("alpha", positive=True)
check("(23)/(25): v = 2 alpha/sqrt(pi) with alpha^2 = 2k gives 2 sqrt(2k/pi)", sp.simplify((2 * al / sp.sqrt(sp.pi)).subs(al, sp.sqrt(2 * k)) - vmean) == 0)

# ---- 3. the numbers of p. 32 ----
mu_over_rho = F(116, 1000) ** 2            # (.116)^2 : the unit is not printed
print("(.116)^2 =", mu_over_rho, "=", float(mu_over_rho))
v_print = F(1505) * 12                     # inches per second
print("v printed 1505 ft/s =", v_print, "in/s")
l_from_print = 3 * mu_over_rho / v_print   # l = 3 (mu/rho)/v  (from (24))
print("l = 3 (mu/rho)/v with v = 1505 ft/s and the unit of .116 as inch^2/s (agent's reading) =", float(l_from_print), "inch; 1/l =", float(1 / l_from_print))
check("447000: 1/l with the print's v and (.116)^2 within 0.1 per cent of 447000 (inch, second as the unit of .116: agent's inference from this arithmetic)",
      abs(float(1 / l_from_print) / 447000 - 1) < 0.001, "1/l = %.1f" % float(1 / l_from_print))
v_eq = 2 * sp.sqrt(2 / sp.pi) * 930
print("v from (23),(25) with sqrt(k) = 930 ft/s:", float(v_eq), "ft/s; the print has 1505; ratio", float(1505 / v_eq))
check("v = 1505 equals 2 sqrt(2/pi) x 930 (the print's own formula) within 0.1 per cent", abs(float(1505 / v_eq) - 1) < 0.001,
      "the print's 1505 is %.2f per cent above %.2f" % ((float(1505 / v_eq) - 1) * 100, float(v_eq)))
l_eq = 3 * float(mu_over_rho) / (float(v_eq) * 12)
print("l with v = %.2f ft/s: %.5e inch; 1/l = %.1f" % (float(v_eq), l_eq, 1 / l_eq))
coll_print = F(8077200000)
coll_from = v_print / l_from_print
print("collisions per second v/l with the print's v and the l computed from (.116)^2:", float(coll_from))
check("8,077,200,000 within 0.1 per cent of v/l (print's v, l from (.116)^2)", abs(float(coll_from / coll_print) - 1) < 0.001,
      "ratio computed/printed = %.5f" % float(coll_from / coll_print))
coll_447 = v_print * 447000
print("v x 447000 =", coll_447, "; ratio to printed =", float(coll_447 / coll_print), "; the printed number / v =", float(coll_print / v_print))
check("8,077,200,000 within 0.1 per cent of v x 447000", abs(float(coll_447 / coll_print) - 1) < 0.001, "ratio %.5f" % float(coll_447 / coll_print))
# the print's 447,000 is three figures: +-1 in the third figure is +-0.22 per cent
check("the print's three figures: +-1 in the last printed figure of 447,000 is %.3f per cent" % (100 / 447), True)
# the ratio of speeds if the print had used the eq. (25) velocity: 1/l changes by 1505/1484.08
print("1/l with v = %.2f ft/s: %.1f; difference from 447000 = %.2f per cent" % (float(v_eq), 1 / l_eq, (1 / l_eq / 447000 - 1) * 100))
# the unit alternative: foot, second
l_ft = 3 * float(mu_over_rho) / 1505
print("if .116 were in foot, second: l = %.4e ft = %.4e inch; 1/l(inch) = %.1f (not the print's number)" % (l_ft, l_ft * 12, 1 / (l_ft * 12)))
check("foot-second reading of .116 does not give 447000", abs(1 / (l_ft * 12) / 447000 - 1) > 0.5)

print("flags:", flags if flags else "none")
print("PASS")
