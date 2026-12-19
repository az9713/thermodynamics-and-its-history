# ponytail: P3 (Boltzmann 1871, Wien. Ber. 63 (II) pp. 679 to 711), smallest cases. Run from the book root:
#   python -X utf8 -I code/ch24/ep243_p3.py   ; prints PASS on the last line.
# Sections: 1 the set of systems and the multiplier (a divergence-free system, and one with a divergence); 2 the arc-sine example (p. 690);
# 3 the time fraction of lambda atoms (pp. 705 to 706): normalisation and the mean E/lambda; 4 the limit of p. 710, its sign,
# the exponent of p. 708; 5 the slip of p. 694.
import math
from fractions import Fraction as Fr
import mpmath as mp
import sympy as sp

# ---------------------------------------------------------------- 1 the multiplier in the smallest case
# (a) two atoms on a line with a potential chi(x1, x2): ds/dt = (u1, u2, F1(x), F2(x)); the divergence (sum dS_k/ds_k) is 0 (p. 687: dS_k/ds_k = 0 for each k)
x1, x2, u1, u2 = sp.symbols('x1 x2 u1 u2')
chi = sp.Function('chi')(x1, x2)
S = [u1, u2, -sp.diff(chi, x1), -sp.diff(chi, x2)]
V = [x1, x2, u1, u2]
assert sum(sp.simplify(sp.diff(S[k], V[k])) for k in range(4)) == 0
# (b) a system with a divergence: s1' = s2, s2' = -s1 - c s2. Its flow matrix exp(tA) has det exp(t trace A) = exp(-c t): the number of systems in a cell
# changes by this factor, so dN = f(t, s) ds is kept only if f(t', s') exp(-c dt) = f(t, s): the multiplier of Jacobi, f = exp(c t) g(s).
mp.mp.dps = 30
cc, tt = mp.mpf('0.7'), mp.mpf('1.3')
Am = mp.matrix([[0, 1], [-1, -cc]])
assert abs(mp.det(mp.expm(Am * tt)) - mp.exp(-cc * tt)) < mp.mpf('1e-25') and Am[0, 0] + Am[1, 1] == -cc
print("1 multiplier: for a force with dS_k/ds_k = 0 the divergence is 0 and f is a function of the integrals (p. 687); for s1'=s2, s2'=-s1-c s2 the flow has det exp(-c t)")

# ---------------------------------------------------------------- 2 the arc-sine example, p. 690: arcsin x = A arcsin y
# a point x = sin t, y = sin(t/A). For A = 2: x = sin(2 arcsin y) = 2 y sqrt(1 - y^2), so x^2 = 4 y^2 (1 - y^2): given x, y has finitely many values.
yy = sp.symbols('y')
assert sp.simplify(sp.sin(2 * sp.asin(yy)) ** 2 - 4 * yy ** 2 * (1 - yy ** 2)) == 0
def cells(A, T, N, G=8):
    seen = set()
    for i in range(N):
        t_ = T * i / N
        a, b = math.sin(t_), math.sin(t_ / A)
        seen.add((min(G - 1, int((a + 1) / 2 * G)), min(G - 1, int((b + 1) / 2 * G))))
    return len(seen)
c2 = cells(2.0, 4 * math.pi, 200000)
cs = cells(math.sqrt(2), 20000.0, 2000000)
assert cs == 64 and c2 < 64
# the time fraction of x = sin t in [0.2, 0.5] over a long time is (asin 0.5 - asin 0.2)/pi
Nn = 400000; T = 2 * math.pi * 1000.1234567
frac = sum(1 for i in range(Nn) if 0.2 <= math.sin(T * i / Nn) <= 0.5) / Nn
assert abs(frac - (math.asin(0.5) - math.asin(0.2)) / math.pi) < 2e-3
print("2 arc-sine: for A = 2 the point fills %d of 64 cells of an 8x8 grid (x^2 = 4y^2(1-y^2), a curve); for A = sqrt 2 it fills %d of 64; time fraction of x in [0.2,0.5] %.4f against %.4f" % (c2, cs, frac, (math.asin(0.5) - math.asin(0.2)) / math.pi))

# ---------------------------------------------------------------- 3 lambda atoms, chi = 0: dt_3 of p. 706 and the mean of p. 706 (25)
mp.mp.dps = 30
for lam in (2, 3, 5, 10):
    m1, a = mp.mpf('1.7'), mp.mpf('3.3')
    coef = mp.gamma(mp.mpf(3) * lam / 2) / (mp.gamma(mp.mpf(3) / 2) * mp.gamma(mp.mpf(3 * lam - 3) / 2)) * mp.sqrt(m1 ** 3 / 2)
    top = mp.sqrt(2 * a / m1)
    norm = coef * mp.quad(lambda c1: c1 ** 2 * (a - m1 * c1 ** 2 / 2) ** (mp.mpf(3 * lam - 5) / 2), [0, top]) / a ** (mp.mpf(3 * lam) / 2 - 1)
    mean = coef * mp.quad(lambda c1: (m1 * c1 ** 2 / 2) * c1 ** 2 * (a - m1 * c1 ** 2 / 2) ** (mp.mpf(3 * lam - 5) / 2), [0, top]) / a ** (mp.mpf(3 * lam) / 2 - 1)
    assert abs(norm - 1) < mp.mpf('1e-20') and abs(mean - a / lam) < mp.mpf('1e-20')
print("3 dt_3 of p. 706 with chi = 0: the coefficient normalises (lambda = 2, 3, 5, 10) and the mean of m1 c1^2/2 is a/lambda")

# ---------------------------------------------------------------- 4 the limit of p. 710
# r = 1 atom at position with force function chi1, the other lambda - 1 atoms free (chi2 = 0), a = lambda rho: dt5/dt6 = psi = ((a - chi1)/a)^(3 lambda/2 - 1)
rho, chi1 = 1.0, 0.7
lim_minus, lim_plus = math.exp(-1.5 * chi1 / rho), math.exp(1.5 * chi1 / rho)
rows = []
for lam in (10, 100, 1000, 100000):
    a = lam * rho
    psi_p708 = (1 - chi1 / a) ** (3 * lam / 2 - 1)                       # exponent of dt5 and dt6 on p. 708: 3 lambda/2 - 1
    psi_units = (1 - chi1 / a) ** (3 * (lam - 1) / 2 - 1)                # exponent 3 (lambda - 1)/2 - 1 (position and velocity of atom 1 both fixed)
    rows.append((lam, abs(psi_p708 - lim_minus), abs(psi_units - lim_minus)))
assert rows[0][1] > rows[1][1] > rows[2][1] > rows[3][1] and rows[3][1] < 3e-5 and rows[3][2] < 3e-5
assert abs(rows[2][2] - 0.00048) < 5e-5                                   # the number of the earlier computation (exponent 3(lambda-1)/2 - 1)
# the bracket of p. 710: [1 - h chi1/lambda]^lambda tends to exp(-h chi1) (minus), not exp(+h chi1) as printed
lam = 10 ** 6; h = 1.5 / rho
br = (1 - h * chi1 / lam) ** lam
assert abs(br - math.exp(-h * chi1)) < 1e-6 and abs(br - math.exp(h * chi1)) > 1
# h = f'(rho)/f(rho) with F(sigma) = C f(sigma)^lambda and F(sigma) proportional to sigma^(3 lambda/2 - 1):  f = sigma^(3/2 - 1/lambda), h = (3/2 - 1/lambda)/rho
sg, lm = sp.symbols('sigma lambda', positive=True)
f_ = (sg ** (sp.Rational(3, 2) * lm - 1)) ** (1 / lm)
hh = sp.simplify(sp.diff(f_, sg) / f_)
assert sp.simplify(hh - (sp.Rational(3, 2) - 1 / lm) / sg) == 0 and sp.limit(hh * sg, lm, sp.oo) == sp.Rational(3, 2)
print("4 limit: psi = (1 - chi1/a)^(3 lambda/2 - 1) -> exp(-3 chi1/(2 rho)); differences from the limit at lambda 10, 100, 1000, 100000: " +
      ", ".join("%.5f" % r[1] for r in rows) + "; with the exponent 3(lambda-1)/2 - 1 at lambda 1000: %.5f" % rows[2][2])
print("  the bracket [1 - h chi1/lambda]^lambda at lambda = 10^6 is %.6f; exp(-h chi1) = %.6f; exp(+h chi1) = %.6f (the sign printed on p. 710); h = (3/2 - 1/lambda)/rho -> 3/(2 rho)" % (br, math.exp(-h * chi1), math.exp(h * chi1)))

# the slip of p. 708: the denominator of dt5 with the exponent 3 lambda - 1 (printed "3 lambda/1 - 1") instead of 3 lambda/2 - 1
# the time shares dt5 must add to 1 over all positions: with a toy range chi in [0, 1/2] for lambda = 2, a = 1, weights (a - chi)^p dchi
chi_ = sp.symbols('chi')
good = sp.integrate((1 - chi_) ** 2, (chi_, 0, sp.Rational(1, 2))) / sp.integrate((1 - chi_) ** 2, (chi_, 0, sp.Rational(1, 2)))
bad = sp.integrate((1 - chi_) ** 2, (chi_, 0, sp.Rational(1, 2))) / sp.integrate((1 - chi_) ** 5, (chi_, 0, sp.Rational(1, 2)))
assert good == 1 and bad != 1
print("  p. 708 slip: with the exponent 3 lambda - 1 in the denominator the shares add to %s, not 1 (toy case lambda = 2: exponents 2 and 5)" % bad)

# ---------------------------------------------------------------- 5 the slip of p. 694: s2' = s1 + S2 dt
# the update in (1) is s_k' = s_k + S_k dt; with s2' = s1 + S2 dt the map s -> s' is not close to the identity for dt -> 0
s1_, s2_, S2, dt_ = Fr(3), Fr(5), Fr(1, 2), Fr(1, 1000)
assert abs((s1_ + S2 * dt_) - s2_) > 1 and abs((s2_ + S2 * dt_) - s2_) < 1e-3
print("5 slip of p. 694: s2' = s1 + S2 dt would move s2 by s1 - s2 + S2 dt even for dt -> 0; s2' = s2 + S2 dt moves it by S2 dt")
print("PASS")
