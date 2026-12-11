# code/ch01/ep12_sympy.py -- SymPy checks of the derivations of ch01/ep12.md
# (episode 1.2, Power's proportion). Each section asserts; the script prints
# PASS at the end.
# Run:  python -X utf8 code/ch01/ep12_sympy.py
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert bool(cond), "FAILED: " + label
    N += 1
    print("ok:", label)


# Power's segments (p. 130), all positive: AE air, ED dilatation, AD air dilated,
# BD mercury, CD mercurial complement, BC mercurial standard.
AE, ED, BD, CD = sp.symbols("AE ED BD CD", positive=True)
AD = AE + ED          # reading of the figure (frame 2.2, notes): AD = AE + ED
BC = BD + CD          # BC = BD + CD
p0, h, V, V0, p, ps, pr = sp.symbols("p0 h V V0 p p_s p_r", positive=True)

# --- Section 1: (1.13) from the hypothesis (H) and (M-) ----------------------
# (H): p V = p0 V0 ; (M-): p = p0 - h, with 0 <= h < p0.
Vsol = sp.solve(sp.Eq((p0 - h) * V, p0 * V0), V)[0]
check(sp.simplify(Vsol / V0 - p0 / (p0 - h)) == 0, "(1.13): V/V0 = p0/(p0 - h) from (H) and (M-)")
# In Power's segments: V = AD, V0 = AE, p0 = BC, h = BD, p = CD.
check(sp.simplify((BC - BD) - CD) == 0, "(M-) in Power's segments: CD = BC - BD")

# --- Section 2: the three operations on the proportion -----------------------
# A proportion a:b = c:d of positive magnitudes is the equation a*d = b*c.
# (1.13)        AD : AE = BC : CD     <=>  AD*CD - AE*BC = 0
# division      ED : AE = BD : CD     <=>  ED*CD - AE*BD = 0
# conversion    AD : ED = BC : BD     <=>  AD*BD - ED*BC = 0
# alternation   AD : BC = AE : CD     <=>  AD*CD - BC*AE = 0  (same product as 1.13)
f113 = sp.expand(AD * CD - AE * BC)
fdiv = sp.expand(ED * CD - AE * BD)
fconv = sp.expand(AD * BD - ED * BC)
falt = sp.expand(AD * CD - BC * AE)
check(sp.expand(f113 - fdiv) == 0, "(1.13) and its division form have the same cross product")
check(sp.expand(fconv + f113) == 0, "conversion form = -(1.13) cross product: equivalent")
check(sp.expand(falt - f113) == 0, "alternation has the same cross product as (1.13)")
# "by any three given, you may strike out the fourth": each term is a rational function of the others
a, b, c, d = sp.symbols("a b c d", positive=True)
eq = sp.Eq(a * d, b * c)
for x in (a, b, c, d):
    sols = sp.solve(eq, x)
    check(len(sols) == 1, "one solution for %s given the other three" % x)

# --- Section 3: (1.14) air sealed at one place, read at another ---------------
# Sealed at the barometer p_s: the air AE is at p_s. Read where the barometer is p_r:
# the air AD is at p_r - BD by (M-). (H): AE * p_s = AD * (p_r - BD).
V_14 = sp.solve(sp.Eq(V0 * ps, V * (pr - h)), V)[0]
check(sp.simplify(V_14 - V0 * ps / (pr - h)) == 0, "(1.14): AD = AE p_s / (p_r - BD)")
check(sp.simplify(V_14.subs(pr, ps) - Vsol.subs(p0, ps)) == 0, "(1.14) with p_s = p_r is (1.13)")

# --- Section 4: (1.16) the barometer implied by a same-place run --------------
B = sp.symbols("B", positive=True)
Bsol = sp.solve(sp.Eq(AD * (B - BD), AE * B), B)[0]
check(sp.simplify(Bsol - AD * BD / ED) == 0, "(1.16): BC = AD*BD/ED, the conversion form solved for BC")

# --- Section 5: residual, epsilon, and the worst-case linear bound -----------
phat = ps * V0 / V
r = (pr - h) - phat
eps = r / phat
pred = V0 * ps / (pr - h)
check(sp.simplify((V - pred) / pred - eps) == 0, "relative deviation of AD = epsilon = r/phat")
# partial derivatives of r
check(sp.simplify(sp.diff(r, h) + 1) == 0, "dr/dh = -1")
check(sp.simplify(sp.diff(r, pr) - 1) == 0, "dr/dp_r = 1 (two places)")
check(sp.simplify(sp.diff(r, ps) + V0 / V) == 0, "dr/dp_s = -V0/V (two places)")
check(sp.simplify(sp.diff(r, V0) + phat / V0) == 0, "dr/dV0 = -phat/V0")
check(sp.simplify(sp.diff(r, V) - phat / V) == 0, "dr/dV = phat/V")
r1 = r.subs({ps: p0, pr: p0})
check(sp.simplify(sp.diff(r1, p0) - (1 - V0 / V)) == 0, "one place: dr/dp0 = 1 - V0/V")

# --- Section 6: numbers of the bound at Exp. 10, Barlow (new air) -------------
num = {V0: sp.Rational(5015, 100), V: sp.Rational(838, 10), h: sp.Rational(1178, 100), p0: sp.Rational(284, 10)}
rv = r1.subs(num)
bound = (abs(1 - num[V0] / num[V]) * sp.Rational(5, 100) + sp.Rational(5, 1000)
         + (p0 * V0 / V).subs(num) * (sp.Rational(1, 2) / num[V0] + sp.Rational(1, 2) / num[V]))
check(abs(rv) > bound, "Exp. 10 Barlow (new air): |r| > bound")
print("   r = %.4f, bound = %.4f" % (float(rv), float(bound)))

print("\nPASS (%d checks)" % N)
