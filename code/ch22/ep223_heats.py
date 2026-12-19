"""ep223_heats.py: the collision of two rigid bodies, the reflection form, the equal living force, and the specific heats (ch22/ep223.md). Prints PASS on the last line.
Run from ROOT: python -X utf8 -I code/ch22/ep223_heats.py   (sympy and the standard library; exact rational arithmetic)."""
import sympy as sp
from sympy import Rational as R, Matrix, diag, eye

N = 0


def ok(c, m=""):
    global N
    N += 1
    if not c:
        raise SystemExit("FAIL: %s" % (m,))


# (22.121a) sums of independent zero-mean quantities of the law (22.19)
ax, ay, az = sp.symbols("alpha_x alpha_y alpha_z", positive=True)
a, b, c = sp.symbols("a b c", real=True)
x, y, z = sp.symbols("x y z", real=True)
f = lambda t, al: sp.exp(-t ** 2 / al ** 2) / (al * sp.sqrt(sp.pi))
m2 = lambda al: sp.integrate(sp.Symbol("t") ** 2 * f(sp.Symbol("t"), al), (sp.Symbol("t"), -sp.oo, sp.oo))
ok(sp.simplify(m2(ax) - ax ** 2 / 2) == 0)
ok(sp.simplify(sp.integrate(x * f(x, ax), (x, -sp.oo, sp.oo))) == 0)                       # zero mean
mabs = sp.integrate(2 * x * f(x, ax), (x, 0, sp.oo))
ok(sp.simplify(mabs - ax / sp.sqrt(sp.pi)) == 0, mabs)                                      # mean |x| = alpha/sqrt(pi)
# (a x + b y + c z)^2: cross terms vanish when <xy> = <x><y> = 0
ok(sp.expand((a * x + b * y + c * z) ** 2 - (a ** 2 * x ** 2 + b ** 2 * y ** 2 + c ** 2 * z ** 2) - 2 * (a * b * x * y + a * c * x * z + b * c * y * z)) == 0)
# the modulus of a sum of two independent quantities: Prop. V gives alpha_u^2 = a^2 ax^2 + b^2 ay^2 (checked with the completed square for a = b = 1)
yy = sp.symbols("yy", real=True)
conv = sp.integrate(f(x, ax) * f(yy - x, ay), (x, -sp.oo, sp.oo))
ok(sp.simplify(conv - f(yy, sp.sqrt(ax ** 2 + ay ** 2))) == 0, conv)

# (22.122a) one exact collision of two rigid bodies
M1, M2 = R(2), R(3)
I1, I2 = diag(1, 2, 3), diag(2, 1, 4)
n = Matrix([1, 2, 2]) / 3
ok(n.dot(n) == 1)
r1, r2 = Matrix([1, 0, 2]), Matrix([0, 1, -1])
V1, V2 = Matrix([3, -1, 2]), Matrix([-2, 1, 0])
W1, W2 = Matrix([1, 2, -1]), Matrix([0, -1, 3])
P = Matrix([5, 7, -2])
R1, R2 = P - r1, P - r2                                                                     # the centres, so that both bodies touch at P
rho1, rho2 = r1.cross(n), r2.cross(n)
w1 = V1.dot(n) + W1.dot(rho1)
w2 = V2.dot(n) + W2.dot(rho2)
ok(w1 == (V1 + W1.cross(r1)).dot(n) and w2 == (V2 + W2.cross(r2)).dot(n))                    # triple product exchange
a_ap = w1 - w2
kappa = 1 / M1 + 1 / M2 + (rho1.T * I1.inv() * rho1)[0] + (rho2.T * I2.inv() * rho2)[0]
ok(kappa > 0)
J = 2 * a_ap / kappa                                                                         # (22.122b)
V1n, V2n = V1 - J / M1 * n, V2 + J / M2 * n
W1n, W2n = W1 - J * I1.inv() * rho1, W2 + J * I2.inv() * rho2                                # (22.122)
w1n = V1n.dot(n) + W1n.dot(rho1)
w2n = V2n.dot(n) + W2n.dot(rho2)
ok(w1n - w2n == -(w1 - w2))                                                                  # (67): separation equals approach
ok((w1n - w2n) - (w1 - w2) == -J * kappa)                                                    # (22.122a)
T = lambda v1, o1, v2, o2: M1 * v1.dot(v1) / 2 + (o1.T * I1 * o1)[0] / 2 + M2 * v2.dot(v2) / 2 + (o2.T * I2 * o2)[0] / 2
ok(T(V1n, W1n, V2n, W2n) == T(V1, W1, V2, W2))                                               # living force kept
ok(T(V1n, W1n, V2n, W2n) - T(V1, W1, V2, W2) == -J * a_ap + J ** 2 * kappa / 2)             # Delta T formula (both zero)
ok(M1 * V1n + M2 * V2n == M1 * V1 + M2 * V2)                                                 # momentum
L = lambda v1, o1, v2, o2: M1 * R1.cross(v1) + I1 * o1 + M2 * R2.cross(v2) + I2 * o2
ok(L(V1n, W1n, V2n, W2n) == L(V1, W1, V2, W2))                                               # angular momentum about the origin

# (22.122c) the reflection q' = q - 2 u (u.q)
K = diag(M1, M1, M1, I1[0, 0], I1[1, 1], I1[2, 2], M2, M2, M2, I2[0, 0], I2[1, 1], I2[2, 2])
avec = Matrix(list(n) + list(rho1) + list(-n) + list(-rho2))
xv = Matrix(list(V1) + list(W1) + list(V2) + list(W2))
xn = Matrix(list(V1n) + list(W1n) + list(V2n) + list(W2n))
ok(avec.dot(xv) == a_ap and (avec.T * K.inv() * avec)[0] == kappa)
ok(xn == xv - 2 * (avec.dot(xv) / kappa) * K.inv() * avec)
Kh = diag(*[sp.sqrt(K[i, i]) for i in range(12)])
q = Kh * xv
qn = Kh * xn
uvec = Kh.inv() * avec
uvec = uvec / sp.sqrt(uvec.dot(uvec))
ok(sp.simplify((qn - (q - 2 * uvec * uvec.dot(q))).norm()) == 0)
ok(sp.simplify(uvec.dot(uvec) - 1) == 0)
ok(sp.simplify(qn.dot(qn) - q.dot(q)) == 0)                                                  # length kept = living force kept

# (22.123b) the covariance after one impact of the geometry u
def after(C, u):
    Rm = eye(12) - 2 * u * u.T
    return Rm * C * Rm.T
Cequal = 7 * eye(12)
ok(sp.simplify(after(Cequal, uvec) - Cequal) == sp.zeros(12, 12))                           # equal c_j: unchanged for this u
Cun = diag(*[1 + j for j in range(12)])                                                      # unequal c_j
ok(sp.simplify(after(Cun, uvec) - Cun) != sp.zeros(12, 12))                                  # changed
# the closed form of the new covariance and the condition u w^T + w u^T = 2 (u.w) u u^T
def closed(C, u):
    return C - 2 * (u * u.T * C + C * u * u.T) + 4 * (u.T * C * u)[0] * u * u.T
ok(sp.simplify(after(Cun, uvec) - closed(Cun, uvec)) == sp.zeros(12, 12))
# an eigenvector of a diagonal C with unequal entries: a coordinate vector leaves C unchanged
e3 = Matrix([1 if i == 3 else 0 for i in range(12)])
ok(sp.simplify(after(Cun, e3) - Cun) == sp.zeros(12, 12))
# a u with support on two coordinates of different c_j changes C; with equal c_j it does not
u2 = (Matrix([1 if i == 0 else 0 for i in range(12)]) + Matrix([1 if i == 1 else 0 for i in range(12)])) / sp.sqrt(2)
Cmix = diag(*([5, 5] + [1] * 10))
ok(sp.simplify(after(Cmix, u2) - Cmix) == sp.zeros(12, 12))                                  # support on two equal entries: unchanged
Cmix2 = diag(*([5, 3] + [1] * 10))
ok(sp.simplify(after(Cmix2, u2) - Cmix2) != sp.zeros(12, 12))                                # support on two different entries: changed
# a smooth sphere: r x n = 0, so the rotation components of u are zero
rs = 2 * n
ok(rs.cross(n) == Matrix([0, 0, 0]))

# (22.123d), (22.124)
ok(R(6, 3) == 2)
beta = lambda g: R(2) / (3 * (g - 1))
ok(beta(R(4, 3)) == 2)
ok(R(1) + R(2) / (3 * 2) == R(4, 3))
ok(abs(float(beta(R(1408, 1000))) - 1.634) < 5e-4, float(beta(R(1408, 1000))))
ok(abs(float(beta(R(1409, 1000))) - 1.630) < 5e-4, float(beta(R(1409, 1000))))
ok(abs(float(R(4, 3)) - 1.33) < 5e-3)
# gamma from c_p and c_v: c_v = (3/2) beta theta, c_p = c_v + theta
th_, be = sp.symbols("theta beta", positive=True)
cv = R(3, 2) * be * th_
cp = cv + th_
ok(sp.simplify(cp / cv - (1 + 2 / (3 * be))) == 0)
ok(sp.simplify(be - 2 / (3 * (cp / cv - 1))) == 0)

# (22.126) the conduction ratio
ok(abs(10000000 / 7000 - 1428.6) < 0.05, 10000000 / 7000)
# (22.66e) p. 32 of Part II: q = (3/4) beta p l v (T'-T)/(J T x), x in inches, with the printed inputs; and 40000/0.0040
_c = 0.75 * 1.634 * 2116 * (1 / 400000 / 12) * 1505 / (772 * 522)
ok(abs(1 / (_c * 12) - 41303) < 1, 1 / (_c * 12))
ok(abs(40000 / 0.0040 - 1e7) < 1)
print("PASS (%d checks)" % N)
