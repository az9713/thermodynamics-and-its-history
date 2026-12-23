"""Section 27.6: rank counts, absent components, reactions, water, salt, equal composition, critical phase.

Run with Python 3, SymPy and the standard library. Model formulas check mathematics only.
Printed period numbers: J. Thomson, Proc. R. Soc. 22 (1873) pp. 31, 34, 35; F. Guthrie,
Proc. Phys. Soc. London 2, pp. 59 and 60.
"""
import math
import random

import sympy as sp

tau, pi, mu0 = sp.symbols("tau pi mu_star", real=True)
half = sp.Rational(1, 2)


def zero(*expressions):
    for e in expressions:
        assert sp.simplify(e) == 0, e


def phase_gradient():
    """(27.303): gradient of mu_n - h is (s, -v, z_1, z_2, z_3), for a ternary model."""
    T, p, a, b = sp.symbols("T p z1 z2")
    g = (sp.sin(T) * p + T**2 * a + p * b**2 + a * b * T + 3 * a**2 + 2 * b**2 + a**3 * p)
    ga, gb = g.diff(a), g.diff(b)
    mu3 = g - a * ga - b * gb
    mu = [mu3 + ga, mu3 + gb, mu3]
    s, v = -g.diff(T), g.diff(p)
    W = [s, -v, a, b, 1 - a - b]
    for x in (T, p, a, b):
        dy = [1 if x == T else 0, 1 if x == p else 0] + [m.diff(x) for m in mu]
        zero(sum(w * d for w, d in zip(W, dy)))
    # the map (T,p,z) -> y has full rank n+1 = 4 where the composition Hessian is regular
    point = {T: sp.Rational(1, 3), p: sp.Rational(1, 5), a: sp.Rational(1, 4), b: sp.Rational(1, 3)}
    y = sp.Matrix([T, p] + mu)
    assert y.jacobian((T, p, a, b)).subs(point).evalf(30).rank() == 4
    print("27.303: phase normal is (s, -v, z); image rank n+1")


def kernel_identity(trials=200):
    """(27.306): random quadratic phases; rank J = n(r-1) - r + rank W."""
    rng = random.Random(276)
    R = sp.Rational
    for t in range(trials):
        n = rng.randint(2, 3)
        r = rng.randint(2, n + 2)
        m = n - 1
        # linear data at a common state: s, v, composition z, regular Hessian, mixed derivatives
        phases = []
        for al in range(r):
            z = [R(rng.randint(1, 4), 13) for _ in range(m)]
            z.append(1 - sum(z))
            L = sp.Matrix(m, m, lambda i, j: rng.randint(-2, 2) if j < i else (1 if i == j else 0))
            hess = L * L.T
            phases.append((R(rng.randint(-5, 5)), R(rng.randint(1, 9)), z, hess,
                           sp.Matrix(m, 2, lambda i, j: rng.randint(-3, 3))))
        if t % 5 == 0:  # force a repeated row
            phases[-1] = (phases[0][0], phases[0][1], phases[0][2], phases[-1][3], phases[-1][4])
        W = sp.Matrix([[s, -v] + z for s, v, z, _, _ in phases])
        dmu = []
        for s, v, z, hess, mix in phases:
            # d mu_i = d mu_n + d(g_{z_i}); d mu_n = -s dT + v dp - sum z_i d(g_{z_i})
            d_delta = mix.row_join(hess)                     # columns T, p, z
            last = sp.Matrix([[-s, v] + [0] * m]) - sp.Matrix([z[:m]]) * d_delta
            dmu.append(sp.Matrix.vstack(*[last + d_delta.row(i) for i in range(m)], last))
        cols = 2 + r * m
        rows = []
        for al in range(1, r):
            big = sp.zeros(n, cols)
            for who, sign in ((al, 1), (0, -1)):
                big[:, :2] += sign * dmu[who][:, :2]
                big[:, 2 + who * m:2 + (who + 1) * m] += sign * dmu[who][:, 2:]
            rows.append(big)
        J = sp.Matrix.vstack(*rows)
        rankW = W.rank()
        assert J.rank() == n * (r - 1) - r + rankW, (n, r, J.rank(), rankW)
        assert cols - J.rank() == n + 2 - rankW
    print("27.306: kernel identity holds in", trials, "random cases")


def absent_and_reactions():
    n, r = sp.symbols("n r")
    total = sp.symbols("N")   # sum of n_alpha
    zero((2 + total - r) - (total - n) - (n + 2 - r))
    sw, vw, sc, vc, sl, vl, sd, vd, z, q = sp.symbols("sw vw sc vc sl vl sd vd z q")
    vapor, crystal = [sw, -vw, 1, 0], [sc, -vc, 0, 1]
    solution, other = [sl, -vl, z, 1 - z], [sd, -vd, 0, 1]
    W = sp.Matrix([vapor, crystal, solution, other])
    assert W.det().expand() != 0
    assert sp.Matrix([vapor, crystal, solution, crystal]).rank() == 3
    assert sp.Matrix([vapor, crystal, solution]).rank() == 3
    print("27.308: salt vessel rank 4 (four phases), 3 (three phases or repeated crystal)")
    plus = W[:3, :].row_join(sp.zeros(3, 1))
    enlarged = sp.Matrix.vstack(plus, sp.Matrix([[sd, -vd, 0, 0, 1]]), sp.Matrix([[0, 0, -q, q - 1, 1]]))
    reduced = sp.Matrix.vstack(W[:3, :], sp.Matrix([[sd, -vd, q, 1 - q]]))
    zero(enlarged.det() - reduced.det())
    # 2 H2O = 2 H2 + O2 ; species water, hydrogen, oxygen
    nu = sp.Matrix([[-2, 2, 1]])
    B = sp.Matrix.hstack(*nu.nullspace())
    assert B.shape == (3, 2) and nu * B == sp.zeros(1, 2)
    masses = sp.Matrix([[-9, 1, 8]])   # per unit mass, Gibbs p. 150
    assert masses.nullspace() and (masses * sp.Matrix([1, 1, 1]))[0] == 0
    for reactions, D in ((0, 3), (1, 2)):
        assert (3 - reactions) + 2 - 2 == D
    print("27.310-314: compound elimination; water/hydrogen/oxygen D = 3 blocked, 2 free")


def pure():
    data = ((1, 1), (2, 3), (4, 4))
    mus = [mu0 - s * tau + v * pi for s, v in data]
    W = sp.Matrix([[s, -v, 1] for s, v in data])
    assert W.det() == 3 and W[:2, :].rank() == 2
    line = sp.solve(mus[0] - mus[1], pi)[0]
    zero(line - tau / 2, (mus[2] - mus[0]).subs(pi, line) + 3 * tau / 2)
    # three slopes through the triple point
    slopes = [sp.Rational(b[0] - a[0], b[1] - a[1]) for a, b in ((data[0], data[1]), (data[1], data[2]), (data[0], data[2]))]
    assert slopes == [half, 2, 1]
    # Gibbs (129), n = 2 with three phases
    rows = sp.Matrix(3, 4, sp.symbols("a0:12"))  # eta, v, m1, m2
    dp, dt, d1, d2 = sp.symbols("dp dt d1 d2")
    eqs = [rows[i, 1] * dp - rows[i, 0] * dt - rows[i, 2] * d1 - rows[i, 3] * d2 for i in range(3)]
    sol = sp.solve(eqs, (dp, d1, d2), dict=True)[0]
    lhs = rows[:, [1, 2, 3]].det()
    rhs = rows[:, [0, 2, 3]].det()
    zero(sol[dp] * lhs - rhs * dt)
    print("27.315-318: line slope 1/2, three slopes", slopes, "; determinant formula for n=2")


def water():
    water_p = [3.703, 3.983, 4.281, 4.600, 4.940, 5.302, 5.687]
    ice_p = [3.644, 3.941, 4.263, 4.610, 4.985, 5.390, 5.827]
    dw = [round(b - a, 3) for a, b in zip(water_p, water_p[1:])]
    di = [round(b - a, 3) for a, b in zip(ice_p, ice_p[1:])]
    assert dw == [.280, .298, .319, .340, .362, .385] and di == [.297, .322, .347, .375, .405, .437]
    ratios = [b / a for a, b in zip(dw, di)]
    printed = [1.06, 1.08, 1.09, 1.10, 1.12, 1.13]
    print("Table III recomputed", [round(x, 3) for x in ratios], "printed", printed)
    assert all(abs(x - y) < 0.006 for x, y in zip(ratios, printed))
    at0 = (di[2] + di[3]) / (dw[2] + dw[3])
    assert round(at0, 3) == 1.096
    lo, hi = (606.5 + 78) / 606.5, (606.5 + 79) / 606.5
    assert round(lo, 2) == round(hi, 2) == 1.13 == round((606 + 79) / 606, 2)
    print("interpolated ratio at 0 C %.3f; from heats %.4f to %.4f; gap %.1f percent"
          % (at0, lo, hi, 100 * (hi / at0 - 1)))
    print("pressure mismatch at 0 C %.3f mm" % (ice_p[3] - water_p[3]))
    assert round(ice_p[3] - water_p[3], 3) == 0.010


def salt():
    table = [(1, -0.3), (2, -0.9), (3, -1.5), (4, -2.2), (7, -4.2), (10, -6.6), (13, -9.1), (15, -11.0),
             (16, -11.9), (19, -15.5), (20, -17.0), (22, -20.0), (23.6, -22.0)]
    assert all(b[1] < a[1] for a, b in zip(table, table[1:]))
    s = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(table, table[1:])]
    print("ice line slopes, K per percent:", round(min(-x for x in s), 2), "to", round(max(-x for x in s), 2))
    assert [4 - r for r in (1, 2, 3, 4)] == [3, 2, 1, 0]


def equal_composition():
    a, b, d = sp.symbols("a b delta", real=True)
    c = sp.Symbol("c")
    for k in (2, 3):
        # g' = -tau + pi + 2 x^2 ; g'' = -2 tau + 3 pi + k... with x = z - 1/2
        curv2 = sp.Rational(1, 1) if k == 2 else sp.Rational(5, 1)
        h1 = -tau + pi - d**2 / 8
        h2 = -2 * tau + 3 * pi - d**2 / (4 * curv2)
        sol = sp.solve(h1 - h2, pi)[0]
        z1 = half + d / 4
        x = sp.Symbol("x")
        p_of_x = sol.subs(d, 4 * x)
        second = sp.diff(p_of_x, x, 2)
        g1zz, g2zz = 4, 2 * curv2
        assert second == sp.Rational(g1zz * (g1zz - g2zz), 2 * g2zz)   # Delta v = 2
        assert (half + d / (2 * curv2) - z1).subs(d, 0) == 0
        print("27.322-324: curvatures", g1zz, g2zz, "p(x) =", p_of_x, "second derivative", second)
    # equal curvatures at the common point, different third derivative: inflection
    x2 = sp.Symbol("x2")
    cube = 1
    g2 = 2 * x2**2 + cube * x2**3
    for dv in (0.02, -0.02):
        root = sp.nsolve(g2.diff(x2) - dv, dv / 4)
        h2 = float((g2 - dv * x2).subs(x2, root))
        h1 = -dv**2 / 8
        # tau - 2 pi + h1 - h2 = 0 at tau = 0
        p_value = (h1 - h2) / 2
        assert p_value * dv < 0 and abs(p_value / (-cube * dv**3 / 128) - 1) < 0.03
    print("equal curvatures: p - tau/2 = -c delta^3 / 128, changes sign (no extreme)")


def binary():
    za, zb = sp.symbols("z_a z_b")
    b = (sp.Rational(1, 4), sp.Rational(3, 4))
    mus, rows = [], []
    for z, center, (s, v) in zip((za, zb), b, ((1, 1), (2, 3))):
        g = mu0 - s * tau + v * pi + 2 * (z - center)**2
        mu = sp.Matrix([g + (1 - z) * g.diff(z), g - z * g.diff(z)])
        mus.append(mu)
        rows.append([s, -v, center, 1 - center])
    J = (mus[0] - mus[1]).jacobian((tau, pi, za, zb)).subs({za: b[0], zb: b[1]})
    assert J == sp.Matrix([[1, -2, 3, -1], [1, -2, -1, 3]]) and J[:, 2:].det() == 8
    assert sp.Matrix(rows)[:, 2:].det() == -half
    shift = {za: b[0] - tau / 2 + pi, zb: b[1] - tau / 2 + pi}
    zero(*(mus[0] - mus[1]).subs(shift))
    print("27.325-328: minors -1/2 and 8")


def regular():
    x, w = sp.symbols("x w", positive=True)
    g = x * sp.log(x) + (1 - x) * sp.log(1 - x) + w * x * (1 - x)
    zero(g.diff(x, 2) - (1 / (x * (1 - x)) - 2 * w))
    zero(g.diff(x, 3).subs(x, half), g.diff(x, 2).subs({x: half, w: 2}), g.diff(x, 4).subs(x, half) - 32)
    W = 2.5
    f = lambda y: math.log(y / (1 - y)) + W * (1 - 2 * y)
    lo, hi = 1e-6, 0.3
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    spin = (1 - math.sqrt(1 - 2 / W)) / 2
    print("common tangent x = %.6f, %.6f; spinodal %.6f, %.6f" % (lo, 1 - lo, spin, 1 - spin))
    assert round(lo, 6) == 0.144794 and round(1 - lo, 6) == 0.855206
    assert round(spin, 6) == 0.276393 and round(1 - spin, 6) == 0.723607
    assert round(spin * (1 - spin), 12) == round(1 / (2 * W), 12)
    # symmetry: g(x) = g(1-x), so the common tangent is horizontal
    zero(g - g.subs(x, 1 - x))
    # common tangent lies below the curve on a grid
    gn = lambda y: y * math.log(y) + (1 - y) * math.log(1 - y) + W * y * (1 - y)
    assert min(gn(k / 10000) - gn(lo) for k in range(1, 10000)) > -1e-12


def singular():
    f = tau**2 + pi**2
    assert sp.Matrix([f]).jacobian((tau, pi)).subs({tau: 0, pi: 0}).rank() == 0
    assert sp.hessian(f, (tau, pi)).is_positive_definite
    mu = sp.Symbol("mu")
    data = ((1, 1), (2, 3), (4, 4), (3, 5))
    eqs = [mu - (mu0 - s * tau + v * pi) for s, v in data]
    W = sp.Matrix([[s, -v, 1] for s, v in data])
    assert W.rank() == 3 and sp.solve(eqs, (tau, pi, mu), dict=True) == [{tau: 0, pi: 0, mu: mu0}]
    eps = sp.Rational(1, 100)
    assert sp.solve(eqs[:3] + [eqs[3] - eps], (tau, pi, mu), dict=True) == []
    print("four linear branches meet at one point (rank 3 of 4 rows); a shift of 0.01 removes it")


if __name__ == "__main__":
    phase_gradient()
    kernel_identity()
    absent_and_reactions()
    pure()
    water()
    salt()
    equal_composition()
    binary()
    regular()
    singular()
    print("PASS")
