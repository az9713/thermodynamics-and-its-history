"""Numbers of section 36.2: the count of modes in a conducting cube and the factor 8."""
from math import isqrt, pi, sqrt, floor
import itertools
import sympy as sp


def count(R):
    """Vibrations of the cube with |n| <= R: 2 for three positive n_i, 1 for one zero."""
    r2 = R * R
    pos = face = 0
    for a in range(1, floor(R) + 1):
        face += isqrt(floor(r2 - a * a))
        for b in range(1, isqrt(floor(r2 - a * a)) + 1):
            pos += isqrt(floor(r2 - a * a - b * b))
    return pos, face, 2 * pos + 3 * face


def brute(R):
    """The same count, triple by triple."""
    total = 0
    top = floor(R)
    for n in itertools.product(range(top + 1), repeat=3):
        if 0 < sum(x * x for x in n) <= R * R:
            total += {0: 2, 1: 1}.get(n.count(0), 0)
    return total


# small radius, and the exercise: R = 3 by hand
pos, face, N = count(3)
assert (pos, face, N) == (7, 4, 26) and brute(3) == 26
assert abs(pi * 27 / 3 - 28.3) < 0.05

# the bound -sqrt3 pi R^2 <= N - pi R^3/3 <= 3 pi R^2/4, R >= sqrt3, also R not whole
for R in [sqrt(3), 1.9, 2.5, 3, 7.3, 10, 23.7, 50, 101.5, 200]:
    n = count(R)[2]
    main = pi * R ** 3 / 3
    assert -sqrt(3) * pi * R * R <= n - main <= 0.75 * pi * R * R, R
    if R < 12:
        assert brute(R) == n

# the numbers of the text
for R, modes, main in [(10, 1027, 1047.2), (50, 130751, 130899.7), (200, 8376671, 8377580.4)]:
    n = count(R)[2]
    assert n == modes and abs(pi * R ** 3 / 3 - main) < 0.06
    print(R, n, round(pi * R ** 3 / 3, 1), round(n / (pi * R ** 3 / 3), 5))
assert round(count(200)[2] / (pi * 200 ** 3 / 3), 5) == 0.99989

# all signs of the integers: Rayleigh's whole shell is eight octants
R = 40
whole = sum(1 for n in itertools.product(range(-R, R + 1), repeat=3) if sum(x * x for x in n) <= R * R)
assert abs(whole / (4 * pi * R ** 3 / 3) - 1) < 0.01
assert abs(whole / count(R)[0] / 8 - 1) < 0.08

# one mode: divergence, curl, and the two integrals
x, y, z, A1, A2, A3 = sp.symbols("x y z A1 A2 A3")
k1, k2, k3 = sp.symbols("k1 k2 k3")
u = [A1 * sp.cos(k1 * x) * sp.sin(k2 * y) * sp.sin(k3 * z),
     A2 * sp.sin(k1 * x) * sp.cos(k2 * y) * sp.sin(k3 * z),
     A3 * sp.sin(k1 * x) * sp.sin(k2 * y) * sp.cos(k3 * z)]
div = sp.diff(u[0], x) + sp.diff(u[1], y) + sp.diff(u[2], z)
assert sp.simplify(div + (k1 * A1 + k2 * A2 + k3 * A3) * sp.sin(k1 * x) * sp.sin(k2 * y) * sp.sin(k3 * z)) == 0
curl = [sp.diff(u[2], y) - sp.diff(u[1], z), sp.diff(u[0], z) - sp.diff(u[2], x), sp.diff(u[1], x) - sp.diff(u[0], y)]
assert sp.simplify(curl[0] - (k2 * A3 - k3 * A2) * sp.sin(k1 * x) * sp.cos(k2 * y) * sp.cos(k3 * z)) == 0
for comp in u:
    lap = sum(sp.diff(comp, v, 2) for v in (x, y, z))
    assert sp.simplify(lap + (k1 ** 2 + k2 ** 2 + k3 ** 2) * comp) == 0
cross = [k2 * A3 - k3 * A2, k3 * A1 - k1 * A3, k1 * A2 - k2 * A1]
dot = k1 * A1 + k2 * A2 + k3 * A3
assert sp.expand(sum(c * c for c in cross) - (k1 ** 2 + k2 ** 2 + k3 ** 2) * (A1 ** 2 + A2 ** 2 + A3 ** 2) + dot ** 2) == 0

# the projections of the completeness proof, on a cube of side 1
phi = lambda n: [sp.cos(n[0] * sp.pi * x) * sp.sin(n[1] * sp.pi * y) * sp.sin(n[2] * sp.pi * z),
                 sp.sin(n[0] * sp.pi * x) * sp.cos(n[1] * sp.pi * y) * sp.sin(n[2] * sp.pi * z),
                 sp.sin(n[0] * sp.pi * x) * sp.sin(n[1] * sp.pi * y) * sp.cos(n[2] * sp.pi * z)]
integral = lambda g: sp.integrate(sp.integrate(sp.integrate(sp.expand(g), (x, 0, 1)), (y, 0, 1)), (z, 0, 1))
# a field with no tangential part on the walls, not free of divergence
E = [(1 + x ** 2) * y * (1 - y) * z * (1 - z), x * (1 - x) * (2 + y) * z * (1 - z), x * (1 - x) * y * (1 - y) * (1 + z ** 3)]
for n in [(1, 1, 1), (3, 1, 1)]:
    s_ = sp.sin(n[0] * sp.pi * x) * sp.sin(n[1] * sp.pi * y) * sp.sin(n[2] * sp.pi * z)
    for i, v in enumerate((x, y, z)):
        assert sp.simplify(sp.diff(s_, v) - n[i] * sp.pi * phi(n)[i]) == 0   # gradient = k_i x the products
        assert s_.subs(v, 0) == 0 and s_.subs(v, 1) == 0                     # s is zero on all six faces
        assert sp.diff(phi(n)[i], v).subs(v, 0) == 0 and sp.diff(phi(n)[i], v).subs(v, 1) == 0
        assert integral(phi(n)[i] ** 2) == sp.Rational(1, 8)
    lhs = integral(s_ * sum(sp.diff(E[i], v) for i, v in enumerate((x, y, z))))
    coef = [8 * integral(E[i] * phi(n)[i]) for i in range(3)]
    k_dot_a = sum(n[i] * sp.pi * coef[i] for i in range(3))
    assert sp.simplify(lhs + k_dot_a / 8) == 0 and sp.simplify(k_dot_a) != 0
# one number zero: the product of sines vanishes identically; only one product is left, with k_1 = 0
s0 = sp.sin(0 * x) * sp.sin(2 * sp.pi * y) * sp.sin(3 * sp.pi * z)
assert s0 == 0 and phi((0, 2, 3))[1] == 0 and phi((0, 2, 3))[2] == 0 and phi((0, 2, 3))[0] != 0

# Rayleigh's chain: (7)/l^3 = 32 pi, (8) = 32 pi e, (9) = 4 x (8) = 128 pi e
kk, th, lam, l, a, f, c, V, K = sp.symbols("k theta lambda l a f c V K", positive=True)
shell_f = 4 * sp.pi * (2 * l / a) ** 3 * f ** 2
shell_l = shell_f.subs(f, a / lam) * a / lam ** 2
assert sp.simplify(shell_l - 4 * sp.pi * 8 * l ** 3 / lam ** 4) == 0
e = kk * th / 2
assert sp.simplify(128 * sp.pi * e / lam ** 4 / (8 * sp.pi * kk * th / lam ** 4)) == 8
assert sp.simplify(16 * sp.pi * e - 8 * sp.pi * kk * th) == 0
# the string: 2 l e / a . df, positive integers only
assert sp.simplify((2 * l * e / a).subs(a, a) * a / lam ** 2 - 2 * l * e / lam ** 2) == 0

# N per cm^3: eight times Planck's n0 of (34.429)
n0 = 1013200 * 6.175e23 / (8.31e7 * 273)
assert abs(n0 / 2.76e19 - 1) < 0.001 and round(8 * 2.76e19 / 1e20, 1) == 2.2

# Jeans's count, k = 2 pi nu, two squares for each mode, with V^3
nu = K / (2 * sp.pi)
squares = 2 * 8 * sp.pi * l ** 3 * nu ** 3 / (3 * V ** 3)
assert sp.simplify(squares - sp.Rational(2, 3) * l ** 3 * K ** 3 / (sp.pi ** 2 * V ** 3)) == 0
RT = sp.symbols("RT", positive=True)
uK = sp.diff(squares, K) * RT / 2 / l ** 3
assert sp.simplify(uK - RT * K ** 2 / (sp.pi ** 2 * V ** 3)) == 0
assert sp.simplify(uK.subs(K, 2 * sp.pi * V / lam) * 2 * sp.pi * V / lam ** 2 - 8 * sp.pi * RT / lam ** 4) == 0

# u_lambda from u_nu
un = 8 * sp.pi * f ** 2 * kk * th / c ** 3
assert sp.simplify(un.subs(f, c / lam) * c / lam ** 2 - 8 * sp.pi * kk * th / lam ** 4) == 0

# wavelength of the text: 2 l / lambda = 10 for l = 1 cm is lambda = 0.2 cm
assert 2 * 1 / 0.2 == 10
print("PASS")
