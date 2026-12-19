# ponytail: P1 section I (Boltzmann 1868, Wien. Ber. 58 (II) pp. 517 to 534). Run from the book root:
#   python -X utf8 -I code/ch24/ep242_circles.py   ; prints PASS on the last line.
# Sections: 1 the collision of two equal circles in vector form (involution, determinant -1, the weight |g.n|);
# 2 the Maxwell form is stationary: eq. (6) of p. 523; 3 the functional equation of p. 523: the route by differentiation and the route by continuity;
# 4 b = 2h and the mean of c^2; 5 the sphere on a line (pp. 526 to 529): the map, its determinant, the Jacobian, J = J', the factor 2B against M B;
# 6 the sphere in space (p. 534) and the two conventions of h; 7 the exponent of p. 559 (section III) and the marginal of one point.
from fractions import Fraction as F
import math
import sympy as sp

# ---------------------------------------------------------------- 0 dates and page counts of the episode
from datetime import date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
assert WD[date(1868, 10, 8).weekday()] == "Thu" and WD[date(1844, 2, 20).weekday()] == "Tue"
assert (date(1868, 10, 8) - date(1867, 12, 11)).days == 302 and (date(1871, 4, 13) - date(1868, 10, 8)).days == 917
assert (date(1868, 10, 8) - date(1868, 2, 20)).days == 231 and date(1868, 2, 20).year - date(1844, 2, 20).year == 24     # 24 years and 231 days old
assert (543 - 517 + 1, 554 - 544 + 1, 560 - 555 + 1) == (27, 11, 6) and 27 + 11 + 6 == 560 - 517 + 1 == 44
read = list(range(517, 525)) + list(range(526, 530)) + [534, 535, 538] + list(range(544, 550)) + [552, 553] + list(range(555, 561))
assert len(read) == 29 and len(set(read)) == 29 and 44 - 29 == 15
print("0 dates: 302 and 917 days; Boltzmann 24 years and 231 days old; the paper has 44 pages (27 + 11 + 6); 29 pages read on the images, 15 not")

# ---------------------------------------------------------------- 1 two equal circles, vector form
t = sp.symbols('t', real=True)
n = sp.Matrix([sp.cos(t), sp.sin(t)])
P = n * n.T
I2 = sp.eye(2)
T = sp.Matrix(sp.BlockMatrix([[I2 - P, P], [P, I2 - P]]))        # (v1, v2) -> (v1', v2'): the normal components are exchanged
assert sp.simplify(T * T - sp.eye(4)) == sp.zeros(4, 4)         # a second collision with the same line of centres undoes the first
assert sp.simplify(T.det()) == -1                               # modulus 1
v1 = sp.Matrix(sp.symbols('a1 a2', real=True)); v2 = sp.Matrix(sp.symbols('b1 b2', real=True))
w = T * sp.Matrix.vstack(v1, v2)
v1p, v2p = w[:2, :], w[2:, :]
assert sp.simplify((v1p.T * v1p + v2p.T * v2p)[0] - (v1.T * v1 + v2.T * v2)[0]) == 0     # the vis viva c1^2 + ck^2 is kept
g = v1 - v2; gp = v1p - v2p
assert sp.simplify((gp.T * gp)[0] - (g.T * g)[0]) == 0                                   # |g| is not changed (p. 520: "dg dasselbe")
assert sp.simplify((gp.T * n)[0] + (g.T * n)[0]) == 0                                    # g'.n = -g.n: the weight |g.n| is the same for the reverse collision
assert sp.simplify(v1p.T * n - v2.T * n) == sp.zeros(1, 1)                              # the normal components are exchanged
print("1 vector form: T^2 = I, det T = -1, |g'| = |g|, g'.n = -g.n, c1^2 + ck^2 kept")

# ---------------------------------------------------------------- 2 eq. (6) of p. 523 for the Maxwell form
c, h = sp.symbols('c h', positive=True)
phi = 2 * h * c * sp.exp(-h * c**2)
F2 = sp.simplify(phi / (2 * sp.pi * c))                          # density in the plane of velocities: (h/pi) exp(-h c^2)
assert sp.simplify(F2 - h / sp.pi * sp.exp(-h * c**2)) == 0
x, y = sp.symbols('x y', real=True)
assert sp.simplify(sp.integrate(sp.integrate(h / sp.pi * sp.exp(-h * (x**2 + y**2)), (x, -sp.oo, sp.oo)), (y, -sp.oo, sp.oo)) - 1) == 0
Fv = lambda a: (h / sp.pi) * sp.exp(-h * (a.T * a)[0])
assert sp.simplify(sp.log(Fv(v1) * Fv(v2)) - sp.log(Fv(v1p) * Fv(v2p))) == 0                 # F(v1) F(v2) = F(v1') F(v2') for every direction n
c1, ck, c1p = sp.symbols('c1 ck c1p', positive=True)
ckp = sp.sqrt(c1**2 + ck**2 - c1p**2)
ph = lambda s: 2 * h * s * sp.exp(-h * s**2)
assert sp.simplify(sp.log(ph(c1) / c1 * ph(ck) / ck) - sp.log(ph(c1p) / c1p * ph(ckp) / ckp)) == 0   # eq. (6) of p. 523 holds for b c exp(-h c^2) with b = 2h
print("2 eq. (6): phi/c = 2 pi F; F(v1) F(v2) = F(v1') F(v2') for every line of centres; eq. (6) holds for 2 h c exp(-h c^2)")

# ---------------------------------------------------------------- 3 the functional equation theta(w1) + theta(wk) = theta(w1') + theta(w1 + wk - w1')
w1, wk, w1p, wkp = sp.symbols('w1 wk w1p wkp', positive=True)
th = sp.Function('theta')
E = th(w1) + th(wk) - th(w1p) - th(w1 + wk - w1p)
# route of the print (differentiation): for theta(w) = -h0 w + c0 the equation holds and all three derivatives of E vanish
h0, c0 = sp.symbols('h0 c0')
thl = lambda s_: -h0 * s_ + c0
El = thl(w1) + thl(wk) - thl(w1p) - thl(w1 + wk - w1p)
assert sp.simplify(El) == 0 and sp.simplify(sp.diff(El, w1)) == 0 and sp.simplify(sp.diff(El, wk)) == 0 and sp.simplify(sp.diff(El, w1p)) == 0
# generic differentiable f: d/dw1 gives f'(w1) - f'(w1+wk-w1'), d/dwk gives f'(wk) - f'(w1+wk-w1'); the common term cancels in the difference
f = sp.Function('f')
Eg = f(w1) + f(wk) - f(w1p) - f(w1 + wk - w1p)
dd1 = sp.diff(Eg, w1); ddk = sp.diff(Eg, wk)
assert sp.simplify(dd1 - ddk - (sp.Derivative(f(w1), w1) - sp.Derivative(f(wk), wk))) == 0     # so f'(w1) = f'(wk) for all w1, wk
# route by continuity: w1' = 0 gives f(a) + f(b) = f(0) + f(a+b); so psi = f - f(0) is additive: psi(a+b) = psi(a) + psi(b)
a, b = sp.symbols('a b', positive=True)
assert sp.simplify(Eg.subs({w1: a, wk: b, w1p: 0}) - (f(a) + f(b) - f(0) - f(a + b))) == 0
# (with additive psi: psi(2a) = 2 psi(a), ..., psi(q a) = q psi(a) for rational q; a continuous psi is then psi(w) = w psi(1); so theta(w) = theta(0) - h w)
print("3 functional equation: differentiation gives theta'(w1) = theta'(wk) for all w1, wk; with w1' = 0 it is Cauchy's equation, whose continuous solutions are linear")

# ---------------------------------------------------------------- 4 b = 2h, the mean of c^2
bb = sp.symbols('bb', positive=True)
nrm = sp.integrate(bb * c * sp.exp(-h * c**2), (c, 0, sp.oo))
assert sp.simplify(nrm - bb / (2 * h)) == 0                       # = 1 gives b = 2 h
mc2 = sp.integrate(c**2 * 2 * h * c * sp.exp(-h * c**2), (c, 0, sp.oo))
assert sp.simplify(mc2 - 1 / h) == 0
print("4 normalisation: b/(2h) = 1 gives b = 2h; mean c^2 = 1/h")

# ---------------------------------------------------------------- 5 the sphere on a line, pp. 526 to 529
m, M, cc, C, chi, A = sp.symbols('m M c C chi A', positive=True)
Cp = (2 * m * cc + (M - m) * C) / (M + m)
cp = (2 * M * C + (m - M) * cc) / (M + m)
assert sp.simplify(Cp - cp - (cc - C)) == 0                        # C' - c' = -(C - c): the relative speed is only reversed (p. 528)
assert sp.simplify(m * cc + M * C - (m * cp + M * Cp)) == 0
assert sp.simplify(m * cc**2 + M * C**2 - (m * cp**2 + M * Cp**2)) == 0
Jm = sp.Matrix([[sp.diff(cp, cc), sp.diff(cp, C)], [sp.diff(Cp, cc), sp.diff(Cp, C)]])
assert sp.simplify(Jm.det()) == -1
for (mm_, MM_) in [(F(1), F(1)), (F(1), F(2)), (F(3), F(5)), (F(2, 7), F(9, 4))]:
    Mx = [[(mm_ - MM_) / (mm_ + MM_), 2 * MM_ / (mm_ + MM_)], [2 * mm_ / (mm_ + MM_), (MM_ - mm_) / (mm_ + MM_)]]
    assert Mx[0][0] * Mx[1][1] - Mx[0][1] * Mx[1][0] == -1
# A = M C^2/2 - chi (p. 526): at fixed x, dA = M C dC. The map (A, c) -> (A', c') with A' = M C'^2/2 - chi:
Cx = sp.sqrt(2 * (A + chi) / M)
Cp_A = Cp.subs(C, Cx); cp_A = cp.subs(C, Cx)
Ap = M * Cp_A**2 / 2 - chi
JA = sp.Matrix([[sp.diff(Ap, A), sp.diff(Ap, cc)], [sp.diff(cp_A, A), sp.diff(cp_A, cc)]]).det()
assert sp.simplify(JA + Cp_A / Cx) == 0                           # d(A',c')/d(A,c) = -C'/C (p. 528: dA' dc' dx' = -(C'/C) dA dc dx)
# the energy relation used on p. 528: A + m c^2/2 = A' + m c'^2/2
assert sp.simplify(A + m * cc**2 / 2 - (Ap + m * cp_A**2 / 2)) == 0
# J = J': the equation of p. 528 holds for Phi(A) = B t(A) exp(-h A), phi(c) = b exp(-h m c^2/2)
B, bb2, hh = sp.symbols('B b2 hh', positive=True)
assert sp.simplify((Ap + m * cp_A**2 / 2) - (A + m * cc**2 / 2)) == 0          # so exp(-h(A' + m c'^2/2)) = exp(-h(A + m c^2/2)): Phi(A') phi(c') / t(A') = Phi(A) phi(c) / t(A)
B, bb2, hh = sp.symbols('B b2 hh', positive=True)
# the factor of p. 529: B exp(-h A) dA dx / C with dA = M C dC at fixed x gives M B exp(h[chi - M C^2/2]) dC dx; the print has 2B
Cs, xs = sp.symbols('Cs xs', positive=True)
expr = B * sp.exp(-hh * (M * Cs**2 / 2 - chi)) / Cs * (M * Cs)                    # coefficient of dC dx
assert sp.simplify(expr - M * B * sp.exp(hh * (chi - M * Cs**2 / 2))) == 0
FLAG_PRINT, FLAG_COMPUTED = 2, "M"                                                # printed factor 2B; computed factor M B (a constant: B is fixed by the normalisation)
assert sp.simplify(sp.simplify(expr / (B * sp.exp(hh * (chi - M * Cs**2 / 2)))) - M) == 0
# p. 529: the mean vis viva of M and of the spheres m is the same: weight exp(-h M C^2/2) on C > 0 and exp(-h m c^2/2) on c > 0, one degree of freedom
Cv, cv = sp.symbols('Cv cv', positive=True)
for mass in (M, m):
    wgt = sp.exp(-hh * mass * Cv**2 / 2)
    assert sp.simplify(sp.integrate(mass * Cv**2 / 2 * wgt, (Cv, 0, sp.oo)) / sp.integrate(wgt, (Cv, 0, sp.oo)) - 1 / (2 * hh)) == 0
print("5 line: C'-c' = c-C; det = -1 (exact for four pairs of masses); d(A',c')/d(A,c) = -C'/C; J = J'; the factor of p. 529 is M B, the print has 2 B")

# ---------------------------------------------------------------- 6 the sphere in space (p. 534) and the two h
hs = sp.symbols('hs', positive=True)
b3 = sp.sqrt(2 * hs**3 / sp.pi)
assert sp.simplify(sp.integrate(b3 * c**2 * sp.exp(-hs * c**2 / 2), (c, 0, sp.oo)) - 1) == 0
assert sp.simplify(sp.integrate(c**2 / 2 * b3 * c**2 * sp.exp(-hs * c**2 / 2), (c, 0, sp.oo)) - sp.Rational(3, 2) / hs) == 0           # both vis viva equal 3/(2h)
# Maxwell's form (P2 p. 397): 4 sqrt(h^3/pi) c^2 exp(-h c^2); with h_M = h/2 it is the form of p. 534
assert sp.simplify(sp.integrate(4 * sp.sqrt(h**3 / sp.pi) * c**2 * sp.exp(-h * c**2), (c, 0, sp.oo)) - 1) == 0
assert sp.simplify((4 * sp.sqrt((hs / 2)**3 / sp.pi) * c**2 * sp.exp(-(hs / 2) * c**2)) - b3 * c**2 * sp.exp(-hs * c**2 / 2)) == 0
# the two h: e^{-h1 c^2} (section 1, vis viva c^2) and e^{-h2 m c^2/2} (sections 2 and 3): the same law when h2 = 2 h1 / m
h1, h2 = sp.symbols('h1 h2', positive=True)
assert sp.simplify(sp.solve(sp.Eq(h1, h2 * m / 2), h2)[0] - 2 * h1 / m) == 0
# circles in the second form: phi = h2 m c exp(-h2 m c^2/2) (mass m, two degrees of freedom): mean vis viva m c^2/2 = 1/h2, that is 1/(2 h2) per degree of freedom
phic = h2 * m * c * sp.exp(-h2 * m * c**2 / 2)
assert sp.simplify(sp.integrate(phic, (c, 0, sp.oo)) - 1) == 0 and sp.simplify(sp.integrate(m * c**2 / 2 * phic, (c, 0, sp.oo)) - 1 / h2) == 0
print("6 space: b = sqrt(2 h^3/pi) normalises phi = b c^2 exp(-h c^2/2); mean vis viva 3/(2h); h2 = 2 h1/m; circles in the second form: mean vis viva 1/h2")

# ---------------------------------------------------------------- 7 section III: the exponent and the marginal of one point (p. 559)
Een = sp.symbols('Een', positive=True)
for nn in (1, 2, 3, 6):
    d = 3 * nn
    V = sp.pi**sp.Rational(d, 2) / sp.gamma(sp.Rational(d, 2) + 1) * (2 * Een)**sp.Rational(d, 2)           # volume of {sum c^2/2 <= E}, unit masses
    dV = sp.diff(V, Een)
    assert sp.simplify(dV / Een**(sp.Rational(3 * nn, 2) - 1)) == sp.simplify(dV.subs(Een, 1))            # dV/dE is a constant times E^(3n/2 - 1)
    assert sp.Rational(3 * nn, 2) - 1 == sp.Rational(3 * nn - 2, 2)
print("7 section III: the shell of energy E has weight E^(3n/2 - 1) = E^((3n-2)/2) for n = 1, 2, 3, 6")
print("PASS")
