# ponytail: P2 (Boltzmann 1871, Wien. Ber. 63 (II) pp. 397 to 418), smallest cases. Run from the book root:
#   python -X utf8 -I code/ch24/ep243_p2.py   ; prints PASS on the last line.
# Sections: 1 date of P3; 2 free motion: the diagonal terms of the Jacobian are zero (p. 403); 3 the collision map of two single atoms,
# exact 6x6 matrix of modulus 1, involution, same for n and -n; 4 two spring molecules: phi + phi* kept by a collision, f f* = F F*;
# 5 the mean vis viva 1/(2h) per axis for any mass, and of the centre of mass; 6 the specific heats of p. 418.
from datetime import date
from fractions import Fraction as Fr
import math
import sympy as sp

# ---------------------------------------------------------------- 1 dates
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
p3, p1, p1b, g, p4 = date(1871, 4, 13), date(1868, 10, 8), date(1869, 6, 17), date(1871, 5, 16), date(1872, 10, 10)
assert WD[p3.weekday()] == "Thu" and (p3 - p1).days == 917 and (p3 - p1b).days == 665 and (g - p3).days == 33 and (p4 - p3).days == 546
print("1 dates: Thursday 13 April 1871 is 917 days after 8 Oct 1868, 665 after 17 Jun 1869, 33 before 16 May 1871, 546 before 10 Oct 1872")

# ---------------------------------------------------------------- 2 free motion (pp. 401 to 403)
# Atoms on a line, positions x_i, velocities u_i. Eq. (3) of the print: dx_i/dt = u_i (a function of the velocities only),
# du_i/dt = F_i(x_1, x_2, x_3) (a function of the positions only). To first order in dt: x_i' = x_i + u_i dt, u_i' = u_i + F_i dt.
x = sp.symbols('x1:4'); u = sp.symbols('u1:4')
Fs = [sp.Function('F%d' % i)(*x) for i in (1, 2, 3)]
vars_ = list(x) + list(u)
drift = list(u) + Fs
diag = [sp.diff(drift[k], vars_[k]) for k in range(6)]
assert all(sp.simplify(t) == 0 for t in diag)                   # each d(delta var)/d var = 0, as on p. 403
J = sp.eye(6) + sp.Matrix(6, 6, lambda i, j: sp.diff(drift[i], vars_[j])) * sp.Symbol('dt')
dt = sp.Symbol('dt')
d = sp.expand(J.det())
assert sp.simplify(d.subs(dt, 0) - 1) == 0 and sp.diff(d, dt).subs(dt, 0) == 0     # 1 + (sum of the zeros) dt + O(dt^2)
# the exact flow of x' = u, u' = -sin x: finite-difference Jacobian of the time-1 map has determinant 1
def flow(s, T=1.0, n=2000):
    xx, uu = s; h = T / n
    f = lambda a, b: (b, -math.sin(a))
    for _ in range(n):
        k1 = f(xx, uu); k2 = f(xx + h / 2 * k1[0], uu + h / 2 * k1[1]); k3 = f(xx + h / 2 * k2[0], uu + h / 2 * k2[1]); k4 = f(xx + h * k3[0], uu + h * k3[1])
        xx += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]); uu += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
    return xx, uu
e = 1e-6; s0 = (0.9, 0.3)
a = [(flow((s0[0] + e, s0[1]))[i] - flow((s0[0] - e, s0[1]))[i]) / (2 * e) for i in (0, 1)]
b = [(flow((s0[0], s0[1] + e))[i] - flow((s0[0], s0[1] - e))[i]) / (2 * e) for i in (0, 1)]
det = a[0] * b[1] - a[1] * b[0]
assert abs(det - 1) < 1e-7
assert all(3 * (r - 1) + 3 * r == 6 * r - 3 == 6 * r - 3 for r in range(1, 9)) and 6 * 2 - 3 == 9      # p. 397: 6r - 3 variables (centre of mass fixed): 9 for two atoms
print("2 free motion: the 6 diagonal terms d(delta var)/d var are 0 for forces that depend on positions only; det of the flow of x'=u, u'=-sin x is %.9f" % det)

# ---------------------------------------------------------------- 3 the collision of two single atoms, 6 x 6, exact
def Tmat(m, M, n):
    nn = sp.Matrix(3, 3, lambda i, j: n[i] * n[j])
    I3 = sp.eye(3)
    A = I3 - 2 * M / (m + M) * nn; B = 2 * M / (m + M) * nn; C = 2 * m / (m + M) * nn; D = I3 - 2 * m / (m + M) * nn
    return sp.Matrix(sp.BlockMatrix([[A, B], [C, D]]))
n = [sp.Rational(1, 3), sp.Rational(2, 3), sp.Rational(2, 3)]
assert sum(c * c for c in n) == 1
for (m, M) in ((1, 2), (1, 1), (3, 5), (2, 7)):
    m, M = sp.Integer(m), sp.Integer(M)
    T = Tmat(m, M, n)
    assert T.det() == -1                                         # modulus 1 (exact)
    assert T * T == sp.eye(6)                                    # a collision with the same line of centres undoes the first: the "reverse" collision
    assert Tmat(m, M, [-c for c in n]) == T                      # the matrix is the same for n and -n
    v = sp.Matrix([sp.Rational(2), sp.Rational(-1), sp.Rational(3), sp.Rational(1), sp.Rational(4), sp.Rational(-2)])
    w = T * v
    assert m * (v[:3, :].T * v[:3, :])[0] + M * (v[3:, :].T * v[3:, :])[0] == m * (w[:3, :].T * w[:3, :])[0] + M * (w[3:, :].T * w[3:, :])[0]   # vis viva kept
    assert m * v[:3, :] + M * v[3:, :] == m * w[:3, :] + M * w[3:, :]                                                              # momentum kept
print("3 two single atoms, masses (1,2), (1,1), (3,5), (2,7), fixed normal (1/3,2/3,2/3): 6x6 matrix, det -1 (modulus 1, exact), T^2 = I, same for -n")

# ---------------------------------------------------------------- 4 two spring molecules: phi + phi* kept; f f* = F F*
# molecule A: atoms a1, a2 on a line, equal masses 1, spring constant k: phi_A = k (xa2 - xa1)^2/2 + (ua1^2 + ua2^2)/2 (force function negative: potential energy, p. 413)
k = Fr(3)
phi = lambda xs, us: k * (xs[1] - xs[0]) ** 2 / 2 + (us[0] ** 2 + us[1] ** 2) / 2
xA, uA = (Fr(1), Fr(5, 2)), (Fr(2), Fr(-1))
xB, uB = (Fr(4), Fr(-3, 2)), (Fr(-3), Fr(7, 2))
before = phi(xA, uA) + phi(xB, uB)
# collision of atom a2 with atom b1 (equal masses, along the line): the velocities are exchanged, positions are not changed in the instant
uA2, uB2 = (uA[0], uB[0]), (uA[1], uB[1])
after = phi(xA, uA2) + phi(xB, uB2)
assert before == after
# free motion keeps phi: d phi/dt = sum (d phi/dx) u + (d phi/du) F = 0 for F = -k (x2 - x1), +k (x2 - x1)
X1, X2, U1, U2 = sp.symbols('X1 X2 U1 U2')
ph = sp.Rational(3) * (X2 - X1) ** 2 / 2 + (U1 ** 2 + U2 ** 2) / 2
dph = sp.diff(ph, X1) * U1 + sp.diff(ph, X2) * U2 + sp.diff(ph, U1) * (3 * (X2 - X1)) + sp.diff(ph, U2) * (-3 * (X2 - X1))
assert sp.simplify(dph) == 0
h = 0.37
ff = lambda a_, b_: math.exp(-h * float(a_)) * math.exp(-h * float(b_))
assert abs(ff(phi(xA, uA), phi(xB, uB)) - ff(phi(xA, uA2), phi(xB, uB2))) < 1e-15      # f f* = F F* for f = A exp(-h phi)
print("4 spring molecules: phi_A + phi_B = %s before and after the exchange of the velocities of a2 and b1 (exact); free motion keeps phi (d phi/dt = 0); f f* = F F*" % before)

# ---------------------------------------------------------------- 5 mean vis viva
hh, m1, m2 = sp.symbols('h m1 m2', positive=True)
uu = sp.symbols('u', real=True)
w = sp.exp(-hh * m1 * uu ** 2 / 2)
mean_axis = sp.simplify(sp.integrate(m1 * uu ** 2 / 2 * w, (uu, -sp.oo, sp.oo)) / sp.integrate(w, (uu, -sp.oo, sp.oo)))
assert mean_axis == 1 / (2 * hh)                                 # per axis, whatever the mass
# centre of mass of two atoms on one axis, weight exp(-h (m1 u1^2 + m2 u2^2)/2)
a1, a2 = sp.symbols('a1 a2', real=True)
W = sp.exp(-hh * (m1 * a1 ** 2 + m2 * a2 ** 2) / 2)
num = sp.integrate(sp.integrate(((m1 + m2) / 2) * ((m1 * a1 + m2 * a2) / (m1 + m2)) ** 2 * W, (a1, -sp.oo, sp.oo)), (a2, -sp.oo, sp.oo))
den = sp.integrate(sp.integrate(W, (a1, -sp.oo, sp.oo)), (a2, -sp.oo, sp.oo))
assert sp.simplify(num / den) == 1 / (2 * hh)                    # the progressive motion of the molecule: the same 1/(2h) per axis
cc_ = sp.symbols('c', positive=True)
maxw = 4 * sp.sqrt(hh ** 3 / sp.pi) * cc_ ** 2 * sp.exp(-hh * cc_ ** 2)         # p. 398: 4 sqrt(h^3/pi) N c^2 e^(-h c^2) dc, per N
assert sp.simplify(sp.integrate(maxw, (cc_, 0, sp.oo)) - 1) == 0
assert sp.simplify(sp.integrate(cc_ ** 2 * maxw, (cc_, 0, sp.oo)) - 3 / (2 * hh)) == 0   # mean of c^2 is 3/(2h): vis viva c^2 of a mass-2 point has mean 3/(2h)
h1, h2, mm, cq = sp.symbols('h1 h2 m c', positive=True)
assert sp.simplify(sp.solve(sp.Eq(h1 * cq ** 2, h2 * mm * cq ** 2 / 2), h2)[0] - 2 * h1 / mm) == 0   # e^(-h1 c^2) = e^(-h2 m c^2/2) gives h2 = 2 h1/m
assert all(3 * (r - 1) + 3 * r == 6 * r - 3 for r in (1, 2, 3, 10))              # p. 398: 3(r-1) relative coordinates + 3r velocity components = 6r - 3
print("5 mean vis viva (p. 398 law of speeds normalises to N; h2 = 2 h1/m; 6r-3 = 3(r-1) + 3r): m u^2/2 averaged with weight exp(-h m u^2/2) is 1/(2h) for any mass m (exact); the centre of mass of two atoms of masses m1, m2 has 1/(2h) too; three axes: 3/(2h)")

# ---------------------------------------------------------------- 6 specific heats (p. 418)
# gamma = c_p/c_v = 1 + 2/(3 beta) with beta = (total vis viva of the molecule)/(progressive part); so beta = 2/(3 (gamma - 1))
beta = lambda gm: 2 / (3 * (gm - 1))
assert beta(Fr(4, 3)) == 2
b141, b133 = beta(1.41), beta(1.33)
assert round(b141, 4) == 1.6260 and round(b141 / 2, 4) == 0.8130 and round(b133, 4) == 2.0202
assert round(b141, 2) == 1.63 and round(b141 / 2, 2) == 0.81 and 1.63 / 2 == 0.815
assert 1 + Fr(2, 3 * 1) == Fr(5, 3)                               # a point-like molecule (beta = 1)
print("6 specific heats: gamma 4/3 gives beta 2; gamma 1.41 gives beta %.4f (print 1.63) and %.4f per atom (print 0.81; half of 1.63 is 0.815); the printed 1.33 gives %.4f" % (b141, b141 / 2, b133))
print("PASS")
