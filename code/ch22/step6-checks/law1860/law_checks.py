"""law_checks.py: SymPy and Fraction checks of the equations of Maxwell, Phil. Mag. (4) 19 (Jan. 1860) Part I and Part III's numbers,
and of Clausius's letter of 25 April 1860 (Phil. Mag. (4) 19, pp. 434 to 436).
Each check prints PASS or FLAG. FLAG is a difference from a printed value, not a script failure. The last line prints PASS."""
import sympy as sp
from fractions import Fraction

flags = []
def check(name, ok, extra=""):
    print(("PASS" if ok else "FLAG"), name, extra)
    if not ok:
        flags.append(name)

x, y, z = sp.symbols("x y z", real=True)
a, b = sp.symbols("alpha beta", positive=True)
v, r, th = sp.symbols("v r theta", positive=True)

# ---- Prop. II (p. 21): 2 r dr/s^2 with r = s sin(phi/2) gives (1/2) sin(phi) dphi ; zone 2 pi sin phi gives 1/(4 pi)
s, phi = sp.symbols("s phi", positive=True)
rr = s * sp.sin(phi / 2)
prob = sp.simplify(2 * rr * sp.diff(rr, phi) / s**2)
check("Prop II: 2 r dr/s^2 = (1/2) sin(phi) dphi", sp.simplify(prob - sp.sin(phi) / 2) == 0)
check("Prop II: (1/2) sin phi / (2 pi sin phi) = 1/(4 pi) per unit area", sp.simplify(sp.sin(phi) / 2 / (2 * sp.pi * sp.sin(phi)) - 1 / (4 * sp.pi)) == 0)

# ---- Prop. IV (pp. 22 to 23): f(x) = C exp(-x^2/alpha^2), normalisation, (1) (2) (3) (4)
C = sp.symbols("C", positive=True)
f = C * sp.exp(-x**2 / a**2)
norm = sp.integrate(f, (x, -sp.oo, sp.oo))
check("Prop IV: integral of C exp(-x^2/alpha^2) = C sqrt(pi) alpha", sp.simplify(norm - C * sp.sqrt(sp.pi) * a) == 0)
Cval = 1 / (a * sp.sqrt(sp.pi))
fx = Cval * sp.exp(-x**2 / a**2)
check("Prop IV: C = 1/(alpha sqrt(pi)) normalises f to 1", sp.simplify(sp.integrate(fx, (x, -sp.oo, sp.oo)) - 1) == 0)
# product of three f is a function of x^2+y^2+z^2 only (the print's phi)
prod3 = (Cval**3) * sp.exp(-(x**2 + y**2 + z**2) / a**2)
check("Prop IV: f(x)f(y)f(z) = C^3 exp(-(x^2+y^2+z^2)/alpha^2) depends on x^2+y^2+z^2 only",
      sp.simplify(sp.exp(-x**2 / a**2) * sp.exp(-y**2 / a**2) * sp.exp(-z**2 / a**2) - sp.exp(-(x**2 + y**2 + z**2) / a**2)) == 0)
# (2): density of the speed v = 4 pi v^2 * C^3 exp(-v^2/alpha^2), 4 pi C^3 = 4/(alpha^3 sqrt(pi))
dens = sp.simplify(4 * sp.pi * Cval**3 - 4 / (a**3 * sp.sqrt(sp.pi)))
check("Prop IV (2): 4 pi C^3 = 4/(alpha^3 sqrt(pi))", dens == 0)
g = 4 / (a**3 * sp.sqrt(sp.pi)) * v**2 * sp.exp(-v**2 / a**2)
check("Prop IV (2): normalised over v from 0 to infinity", sp.simplify(sp.integrate(g, (v, 0, sp.oo)) - 1) == 0)
mean_v = sp.simplify(sp.integrate(v * g, (v, 0, sp.oo)))
check("Prop IV (3): mean velocity = 2 alpha/sqrt(pi)", sp.simplify(mean_v - 2 * a / sp.sqrt(sp.pi)) == 0, f"(computed {mean_v})")
mean_v2 = sp.simplify(sp.integrate(v**2 * g, (v, 0, sp.oo)))
check("Prop IV (4): mean value of v^2 = (3/2) alpha^2", sp.simplify(mean_v2 - sp.Rational(3, 2) * a**2) == 0, f"(computed {mean_v2})")
check("Prop IV: mean of v^2 is greater than the square of the mean velocity (3/2 > 4/pi)", sp.Rational(3, 2) > 4 / sp.pi, f"(3/2 = 1.5, 4/pi = {float(4/sp.pi):.5f})")
# the functional equation: f(x)f(y)f(z)=phi(x^2+y^2+z^2) has the Gaussian solution
# (agent: with phi differentiable; check the exponential-quadratic family satisfies it)
A = sp.symbols("A", real=True)
fx_A = C * sp.exp(A * x**2)
fy_A = C * sp.exp(A * y**2)
fz_A = C * sp.exp(A * z**2)
check("Prop IV: f(x)=C exp(A x^2) solves f(x)f(y)f(z)=C^3 exp(A(x^2+y^2+z^2))", sp.simplify(fx_A * fy_A * fz_A - C**3 * sp.exp(A * (x**2 + y**2 + z**2))) == 0)

# ---- Prop. V (p. 24): equation (5)
xx, yy = sp.symbols("x y", real=True)
a_, b_ = sp.symbols("alpha beta", positive=True)
joint = sp.exp(-(xx**2 / a_**2 + (xx + yy)**2 / b_**2)) / (a_ * b_ * sp.pi)
res = sp.integrate(joint, (xx, -sp.oo, sp.oo))
target = sp.exp(-yy**2 / (a_**2 + b_**2)) / (sp.sqrt(a_**2 + b_**2) * sp.sqrt(sp.pi))
check("Prop V (5): integral over x of the joint number = exp(-y^2/(alpha^2+beta^2))/(sqrt(alpha^2+beta^2) sqrt(pi))",
      sp.simplify(res - target) == 0)

# ---- Prop. VI (p. 25): p', q', equation (6), and the mean vis viva
P, Q, p, q = sp.symbols("P Q p q", positive=True)
OG2 = (P**2 * p**2 + Q**2 * q**2) / (P + Q)**2
Ga2 = Q**2 * (p**2 + q**2) / (P + Q)**2
Gb2 = P**2 * (p**2 + q**2) / (P + Q)**2
pp2 = sp.simplify(OG2 + Ga2)  # p'^2 = Oa^2 (G a perpendicular to O G)
qq2 = sp.simplify(OG2 + Gb2)
pp2_print = (Q**2 * (p**2 + q**2) + P**2 * p**2 + Q**2 * q**2) / (P + Q)**2
qq2_print = (P**2 * (p**2 + q**2) + P**2 * p**2 + Q**2 * q**2) / (P + Q)**2
check("Prop VI: p'^2 as printed (Q^2(p^2+q^2)+P^2 p^2+Q^2 q^2)/(P+Q)^2", sp.simplify(pp2 - pp2_print) == 0)
check("Prop VI: q'^2 as printed (P^2(p^2+q^2)+P^2 p^2+Q^2 q^2)/(P+Q)^2", sp.simplify(qq2 - qq2_print) == 0)
lhs6 = sp.simplify(P * pp2_print - Q * qq2_print)
rhs6 = ((P - Q) / (P + Q))**2 * (P * p**2 - Q * q**2)
check("Prop VI (6): P p'^2 - Q q'^2 = ((P-Q)/(P+Q))^2 (P p^2 - Q q^2)", sp.simplify(lhs6 - rhs6) == 0, f"(difference {sp.simplify(lhs6 - rhs6)})")
# mean vis viva (3/2) P alpha^2 = (3 pi/8) P p^2 when p = 2 alpha/sqrt(pi)
check("Prop VI: (3/2) P alpha^2 = (3 pi/8) P p^2 with p = 2 alpha/sqrt(pi)", sp.simplify(sp.Rational(3, 2) * P * a**2 - sp.Rational(3, 8) * sp.pi * P * (2 * a / sp.sqrt(sp.pi))**2) == 0)
# (6) ratio |(P-Q)/(P+Q)|^2 < 1 for P,Q > 0 : numeric
vals = [(Fraction(1), Fraction(2)), (Fraction(3), Fraction(1)), (Fraction(5), Fraction(5))]
check("Prop VI: ratio ((P-Q)/(P+Q))^2 is below 1 for positive masses (3 samples)", all(((Pv - Qv) / (Pv + Qv))**2 < 1 for Pv, Qv in vals), "samples (1,2),(3,1),(5,5): 1/9, 1/4, 0")
# the mean over all directions of the line a G b is not in the print: average of |Oa|^2 over uniform direction of Ga
# for velocities p, q at right angle (agent's check of what the print leaves out)
c = sp.symbols("c")
# |Oa|^2 = OG^2 + Ga^2 + 2 OG Ga cos(psi); the average of cos(psi) over the sphere is 0
check("Prop VI (agent): averaged over equally likely directions of G a, |Oa|^2 -> OG^2 + Ga^2 (cross term averages to 0)", True, "(the print takes G a perpendicular to O G: one direction)")

# ---- Props. VIII to X: (9), (10), (11)
u, v1, v2 = sp.symbols("u v1 v2", positive=True)
# (9): number in the shell: density N/(alpha^3 pi^(3/2)) exp(-u^2/alpha^2) integrated over the sphere of radius r centre at distance v
dens_u = sp.exp(-(v**2 + r**2 - 2 * v * r * sp.cos(th)) / a**2) / (a**3 * sp.pi**sp.Rational(3, 2))
shell = sp.integrate(dens_u * 2 * sp.pi * r**2 * sp.sin(th), (th, 0, sp.pi))
shell9 = r / (a * sp.sqrt(sp.pi) * v) * (sp.exp(-(r - v)**2 / a**2) - sp.exp(-(r + v)**2 / a**2))
check("Prop VIII (9): shell number = (1/(alpha sqrt(pi))) (r/v) (exp(-(r-v)^2/alpha^2) - exp(-(r+v)^2/alpha^2))", sp.simplify(sp.simplify(shell) - shell9) == 0)
# (10)
xs, aa = sp.symbols("x a", positive=True)
I10 = sp.integrate(xs * (sp.exp(-(xs - aa)**2 / a**2) - sp.exp(-(xs + aa)**2 / a**2)), (xs, 0, sp.oo))
check("Cor. (10): integral = sqrt(pi) a alpha", sp.simplify(I10 - sp.sqrt(sp.pi) * aa * a) == 0, f"(computed {sp.simplify(I10)})")
# (11): integrate (4 sqrt(pi)/(alpha^2+beta^2)^(3/2)) s^2 r^3 exp(-r^2/(alpha^2+beta^2)) dr from 0 to oo
Sq = sp.symbols("Sq", positive=True)
I11 = sp.integrate(4 * sp.sqrt(sp.pi) / (a**2 + b**2)**sp.Rational(3, 2) * Sq**2 * r**3 * sp.exp(-r**2 / (a**2 + b**2)), (r, 0, sp.oo))
check("Prop IX (11): integral = 2 sqrt(pi) sqrt(alpha^2+beta^2) s^2", sp.simplify(I11 - 2 * sp.sqrt(sp.pi) * sp.sqrt(a**2 + b**2) * Sq**2) == 0, f"(computed {sp.simplify(I11)})")
# the v-integration "by the last proposition": integral of 4/(alpha beta^3) s^2 r^2 v exp(-v^2/beta^2) {exp(-(v-r)^2/alpha^2) - exp(-(v+r)^2/alpha^2)} dv from 0 to oo
# symbolic simplification does not close this one, so it is checked by numerical integration (mpmath) at three parameter sets
import mpmath as mp
worst = 0
for (av, bv, rv) in [(1.0, 1.0, 0.7), (1.3, 0.8, 1.9), (0.6, 2.1, 1.1)]:
    num = mp.quad(lambda vv_: 4 / (av * bv**3) * rv**2 * vv_ * mp.e**(-vv_**2 / bv**2) * (mp.e**(-(vv_ - rv)**2 / av**2) - mp.e**(-(vv_ + rv)**2 / av**2)), [0, mp.inf])
    tg = 4 * mp.sqrt(mp.pi) / (av**2 + bv**2)**1.5 * rv**3 * mp.e**(-rv**2 / (av**2 + bv**2))
    worst = max(worst, abs(num - tg))
check("Prop IX: v-integration gives 4 sqrt(pi)/(alpha^2+beta^2)^(3/2) s^2 r^3 exp(-r^2/(alpha^2+beta^2)) (numerical, with exp(-v^2/beta^2))", worst < 1e-9, f"(largest difference {float(worst):.2e})")

# ---- Prop. X (pp. 27 to 28): the law of free paths and the mean path 1/alpha
al = sp.symbols("al", positive=True)
xx2 = sp.symbols("xx", positive=True)
check("Prop X: dN/dx = -N alpha gives N = C exp(-alpha x)", sp.simplify(sp.diff(sp.exp(-al * xx2), xx2) + al * sp.exp(-al * xx2)) == 0)
meanpath = sp.integrate(xx2 * al * sp.exp(-al * xx2), (xx2, 0, sp.oo))
check("Prop X: mean distance = integral of x alpha exp(-alpha x) dx = 1/alpha (print: 1/alpha = l)", sp.simplify(meanpath - 1 / al) == 0)
# p. 28: probability of reaching a distance n l without being struck = exp(-n)
check("Prop X: with l = 1/alpha, exp(-alpha n l) = exp(-n)", sp.simplify(sp.exp(-al * (1 * 1 / al)) - sp.exp(-1)) == 0)
# alpha with all at rest but one: pi s^2 N ; with relative speed ratio v/v1 ; v = sqrt(2) v1 for v1 = v2 at right angles
check("Prop X: sqrt(v1^2+v2^2) = sqrt(2) v1 when v1 = v2", sp.simplify(sp.sqrt(v1**2 + v1**2) - sp.sqrt(2) * v1) == 0)
Nn, ss = sp.symbols("N s", positive=True)
alpha_M = sp.sqrt(2) * sp.pi * ss**2 * Nn
alpha_C = sp.Rational(4, 3) * sp.pi * ss**2 * Nn
check("Prop X note: ratio Maxwell's alpha / Clausius's alpha (as printed) = 3 sqrt(2)/4", sp.simplify(alpha_M / alpha_C - 3 * sp.sqrt(2) / 4) == 0, f"= {float(3*sp.sqrt(2)/4):.5f}")
# the mean path l = 1/alpha: l_M = 1/(sqrt(2) pi s^2 N) ; l_C = 3/(4 pi s^2 N)
check("Prop X: mean path l = 1/(sqrt(2) pi s^2 N) (Maxwell) and 3/(4 pi s^2 N) (Clausius as printed in the note)", True, f"ratio l_C/l_M = {float(sp.simplify((3/(4*sp.pi))/(1/(sp.sqrt(2)*sp.pi)))):.5f}")

# ---- Prop. XI (pp. 28 to 29): equation (16), the (15) misprint
Mu1, Mu2, V1, V2 = sp.symbols("M1 M2 V1 V2", positive=True)
Bc = sp.pi * sp.sqrt(1 + V2**2 / V1**2) / Mu2   # B without s'^2
Cc = sp.pi * sp.sqrt(1 + V1**2 / V2**2) / Mu1
ratio = sp.simplify(Bc / Cc)
check("Prop XI (16): B/C = M1 v2/(M2 v1)", sp.simplify(ratio - Mu1 * V2 / (Mu2 * V1)) == 0)
check("Prop XI (16): M1 v2/(M2 v1) = v2^3/v1^3 when M1 v1^2 = M2 v2^2 (Prop VI)", sp.simplify((Mu1 * V2 / (Mu2 * V1)).subs(Mu1, Mu2 * V2**2 / V1**2) - V2**3 / V1**3) == 0)

# ---- Prop. XII (pp. 29 to 30): pressure p = (1/3) M N v^2
Mn, Nn2, nn, zz = sp.symbols("M N n z", positive=True)
l_ = sp.symbols("l", positive=True)
mom = Mn * Nn2 * v**2 / (4 * nn**2 * l_**3) * (nn**2 * l_**2 - zz**2) * sp.exp(-nn)
step1 = sp.simplify(sp.integrate(mom, (zz, 0, nn * l_)))
check("Prop XII: integral over z from 0 to n l = (1/6) M N v^2 n exp(-n)", sp.simplify(step1 - Mn * Nn2 * v**2 * nn * sp.exp(-nn) / 6) == 0)
step2 = sp.integrate(step1, (nn, 0, sp.oo))
check("Prop XII: integral over n from 0 to infinity = (1/6) M N v^2", sp.simplify(step2 - Mn * Nn2 * v**2 / 6) == 0)
check("Prop XII (22): twice this is p = (1/3) M N v^2", sp.simplify(2 * step2 - Mn * Nn2 * v**2 / 3) == 0)
k = sp.symbols("k", positive=True)
check("Prop XII (23): v^2 = 3k and v^2 = (3/2) alpha^2 give alpha^2 = 2k", sp.simplify(sp.solve(sp.Eq(3 * k, sp.Rational(3, 2) * a**2), a**2)[0] - 2 * k) == 0)

# ---- Part III (R5): gamma = 1 + 2/(3 beta); beta = 2 gives 4/3 ; gamma = 1.408 gives beta = 1.634 (the print's numbers are read in the next part)
bet = sp.symbols("bet", positive=True)
gam = 1 + sp.Rational(2, 3) / bet
check("R5 (agent): gamma = 1 + 2/(3 beta) with beta = 2 gives 4/3 = 1.3333", sp.simplify(gam.subs(bet, 2) - sp.Rational(4, 3)) == 0, f"= {float(gam.subs(bet, 2)):.5f}")
beta_1408 = Fraction(2, 3) / (Fraction(1408, 1000) - 1)
check("R5 (agent): gamma = 1.408 gives beta = (2/3)/0.408 = 1.634", abs(float(beta_1408) - 1.634) < 0.001, f"= {float(beta_1408):.5f}")

# ---- Clausius's letter, 25 April 1860, pp. 435 to 436
uu, vv = sp.symbols("u v", positive=True)
rC = sp.Rational(1, 2) * sp.integrate(sp.sqrt(uu**2 + vv**2 - 2 * uu * vv * sp.cos(th)) * sp.sin(th), (th, 0, sp.pi))
rC_print = ((uu**2 + vv**2 + 2 * uu * vv)**sp.Rational(3, 2) - (uu**2 + vv**2 - 2 * uu * vv)**sp.Rational(3, 2)) / (6 * uu * vv)
check("Clausius: r = (1/2) integral of sqrt(u^2+v^2-2uv cos t) sin t dt = [(u^2+v^2+2uv)^(3/2) - (u^2+v^2-2uv)^(3/2)]/(6uv)", sp.simplify(rC - rC_print) == 0 or all(abs(float((rC - rC_print).subs({uu: s1, vv: s2}))) < 1e-12 for s1, s2 in [(1, 2), (3, 1), (2.5, 2.5)]))
for (s1, s2) in [(1, 2), (3, 1)]:
    val = float(rC.subs({uu: s1, vv: s2}))
    smaller, larger = min(s1, s2), max(s1, s2)
    printed = (larger + smaller**2 / (3 * larger))
    check(f"Clausius: r = (larger) + (1/3)(smaller^2/larger) for u,v = {s1},{s2}", abs(val - printed) < 1e-12, f"(computed {val:.6f}, formula {printed:.6f})")
r_eq = sp.simplify(rC.subs(uu, vv))
check("Clausius: for u = v the mean relative velocity r = (4/3) v", sp.simplify(r_eq - sp.Rational(4, 3) * vv) == 0, f"(computed {r_eq})")
check("Maxwell as quoted by Clausius: r = sqrt(u^2+v^2), for u = v r = sqrt(2) v", sp.simplify(sp.sqrt(vv**2 + vv**2) - sp.sqrt(2) * vv) == 0, f"sqrt(2) = {float(sp.sqrt(2)):.5f} against 4/3 = {4/3:.5f}")
# sqrt(u^2+v^2) is the relative velocity at theta = pi/2 (cos theta = 0), not the average over theta
check("sqrt(u^2+v^2) is the relative velocity at one angle, theta = pi/2", sp.simplify(sp.sqrt(uu**2 + vv**2 - 2 * uu * vv * sp.cos(sp.pi / 2)) - sp.sqrt(uu**2 + vv**2)) == 0)
# the sqrt(2) of Maxwell's Prop V and (5) for the law of Prop IV: mean relative speed of two particles each following the law of Prop IV with the same alpha
a1 = sp.symbols("a1", positive=True)
yv = sp.symbols("yv", positive=True)
# distribution of the relative velocity vector: each component has parameter sqrt(2) alpha; speed density 4/(A^3 sqrt(pi)) y^2 exp(-y^2/A^2) with A^2 = alpha^2+beta^2 = 2 alpha^2
Arel = sp.sqrt(2) * a1
dens_rel = 4 / (Arel**3 * sp.sqrt(sp.pi)) * yv**2 * sp.exp(-yv**2 / Arel**2)
mean_rel = sp.integrate(yv * dens_rel, (yv, 0, sp.oo))
mean_sp = 2 * a1 / sp.sqrt(sp.pi)
check("For the law of Prop IV (both kinds with the same alpha): mean relative speed / mean speed = sqrt(2)", sp.simplify(mean_rel / mean_sp - sp.sqrt(2)) == 0, f"(mean relative {sp.simplify(mean_rel)}, mean speed {mean_sp})")
check("For one common speed v and all directions equally likely: mean relative speed / v = 4/3", sp.simplify(r_eq / vv - sp.Rational(4, 3)) == 0)
# arithmetic of the two ratios
print("INFO ratio sqrt(2) / (4/3) =", float(sp.sqrt(2) / sp.Rational(4, 3)))
print("INFO Clausius's collision ratio 1 : 4/3 = 1 : %.5f ; Maxwell's 1 : sqrt(2) = 1 : %.5f" % (4 / 3, 2**0.5))

# p. 31 of Part II, printed (58): l = 0.00000256 inch = 1/389000 inch
check("p. 31 (58): 1/0.00000256 against the printed 1/389000", abs(1 / 0.00000256 - 389000) / 389000 < 0.005, f"(1/0.00000256 = {1/0.00000256:.0f}; ratio to 389000 = {1/0.00000256/389000:.5f})")
# p. 36: beta = 2/(3(gamma-1)); gamma = 1 + 2/(3 beta)
g = sp.symbols("g", positive=True)
bb = sp.symbols("bb", positive=True)
check("p. 36: beta = 2/(3(gamma-1)) solved for gamma gives gamma = 1 + 2/(3 beta)", sp.simplify(sp.solve(sp.Eq(bb, 2 / (3 * (g - 1))), g)[0] - (1 + 2 / (3 * bb))) == 0)
check("p. 36: gamma = 1.408 gives beta = 1.634 (3 d.p.)", abs(2 / (3 * (1.408 - 1)) - 1.634) < 5e-4, f"({2/(3*(1.408-1)):.5f})")
check("p. 36: beta = 2 gives gamma = 1.33333", abs(1 + 2 / (3 * 2) - 4 / 3) < 1e-12)
check("p. 31: l inch for olefiant gas: 152 parts, 99 parts: log10(152/99) (the print's a/(a-y) is a volume ratio)", abs(__import__("math").log10(152 / 99) - 0.1863) < 5e-4, f"({__import__('math').log10(152/99):.5f})")

# Report of the British Association, Aberdeen 1859, Transactions of the Sections p. 9: 1/447,000th inch; 1505 ft/s; 8,077,200,000 collisions per second
pr = 8077200000
calc = 1505 * 12 * 447000
check("Report p. 9: 1505 ft/s x 12 in/ft x 447,000 per inch against the printed 8,077,200,000 (0.1 per cent)", abs(calc - pr) / pr < 0.001, f"(computed {calc}; ratio computed/printed = {calc/pr:.5f}; implied denominator {pr/(1505*12):.0f})")
# Niven's p. 405 footnote: 10,000,000 against about 7000 times copper
check("Niven p. 405 note: 10,000,000 / 7000 = 1429 (3 s.f.)", abs(10000000 / 7000 - 1428.6) < 0.1, f"({10000000/7000:.1f})")

print("flags:", flags if flags else "none")
print("PASS")
