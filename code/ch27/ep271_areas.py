"""Section 27.1: every number and identity of the text (areas, scales, four relations)."""

import math

import sympy as sp

x, y = sp.symbols("x y", real=True)


def jac(a, b, s=x, t=y):
    return sp.diff(a, s) * sp.diff(b, t) - sp.diff(a, t) * sp.diff(b, s)


def circuit_work(V, p, box, n=400):
    """Numerical line integral of p dV around a box, run clockwise (x right, y up)."""
    x0, x1, y0, y1 = box
    fv, fp = sp.lambdify((x, y), V, "math"), sp.lambdify((x, y), p, "math")
    corners = [(x0, y0), (x0, y1), (x1, y1), (x1, y0), (x0, y0)]
    total = 0.0
    for (ax, ay), (bx, by) in zip(corners, corners[1:]):
        for i in range(n):
            u, w, m = i / n, (i + 1) / n, (i + 0.5) / n
            dv = fv(ax + w * (bx - ax), ay + w * (by - ay)) - fv(ax + u * (bx - ax), ay + u * (by - ay))
            total += fp(ax + m * (bx - ax), ay + m * (by - ay)) * dv
    return total


def situation():
    assert 1871 - 1839 == 32  # born 11 February, appointed 13 July
    assert 1925 - 1875 == 50


def carnot_and_free_expansion():
    T, dT, dS = sp.symbols("T dT dS", positive=True)
    assert sp.expand((T + dT) * dS - T * dS) == dT * dS
    a, V = sp.symbols("a V", positive=True)
    assert sp.simplify(sp.integrate(a * T / V, (V, 1, 2)) - a * T * sp.log(2)) == 0
    assert f"{math.log(2):.3f}" == "0.693"
    # ideal gas cell, a = 1, c = 3/2: the loop T in [1, 1.5], S in [0, 1] has area 0.5 in both diagrams
    c = sp.Rational(3, 2)
    vol = sp.exp(x - c * sp.log(y))  # S = c log T + a log V, x = S, y = T
    pres = y / vol
    assert abs(circuit_work(vol, pres, (0, 1, 1, 1.5)) - 0.5) < 1e-5


def area_factor():
    # Green's theorem in the clockwise sense, and the sign of J
    assert jac(x, sp.sqrt(y)) == 1 / (2 * sp.sqrt(y))
    assert (5 - 3) * (9 - 4) == 10
    assert sp.integrate(1 / (2 * sp.sqrt(y)), (y, 4, 9), (x, 3, 5)) == 2
    assert abs(circuit_work(x, sp.sqrt(y), (3, 5, 4, 9)) - 2) < 1e-4
    assert (21 - 16) * 2 == 10
    assert f"{2 * (math.sqrt(21) - 4):.2f}" == "1.17"
    assert abs(circuit_work(-x, sp.sqrt(y), (-5, -3, 4, 9)) + 2) < 1e-4


def constant_scale():
    f = sp.Function("f")
    assert sp.simplify(jac(x, y - f(x))) == 1          # x = V, y = p + f(V)
    assert jac(sp.exp(x), y * sp.exp(-x)) == 1          # problem: x = log V, y = pV
    assert sp.simplify(jac(sp.exp(y), sp.exp(x)) + sp.exp(x + y)) == 0  # problem: x = log p, y = log V
    a, c = sp.symbols("a c", positive=True)
    V, S = x, y
    U = V ** (-a / c) * sp.exp(S / c)
    p = -sp.diff(U, V)
    assert sp.simplify(p - a * U / (c * V)) == 0
    J = jac(V, p)
    assert sp.simplify(J - p / c) == 0
    assert sp.simplify(J + sp.diff(U, V, S)) == 0
    assert sp.simplify(J - jac(S, sp.diff(U, S))) == 0
    vals = {a: 1, c: sp.Rational(3, 2)}
    pn = p.subs(vals)
    for box, shown in (((1, 2, 0, 1), "0.351"), ((2, 3, 0, 1), "0.141")):
        assert f"{circuit_work(x, pn, box):.3f}" == shown


def triple_state():
    # p and T constant on a region of the page: both determinants vanish there
    V, S = sp.Function("V")(x, y), sp.Function("S")(x, y)
    p0, T0 = sp.symbols("p_0 T_0", positive=True)
    assert jac(V, p0 + 0 * x) == 0 and jac(S, T0 + 0 * x) == 0


def four_relations():
    R, a, b, cv, T, V = sp.symbols("R a b c_v T V", positive=True)
    for p, S in (
        (R * T / V, cv * sp.log(T) + R * sp.log(V)),
        (R * T / (V - b) - a / V**2, cv * sp.log(T) + R * sp.log(V - b)),
    ):
        # states parametrized by (T, V); partial(n, d, fixed) = d(n, fixed)/d(d, fixed)
        def partial(n, d, k):
            return jac(n, k, T, V) / jac(d, k, T, V)

        relations = (
            partial(T, V, S) + partial(p, S, V),
            partial(T, p, S) - partial(V, S, p),
            partial(S, V, T) - partial(p, T, V),
            partial(S, p, T) + partial(V, T, p),
            jac(T, S, T, V) / jac(p, V, T, V) - 1,
        )
        assert all(sp.simplify(r) == 0 for r in relations)
    # table (27.17) for generic coordinates: each line is J_heat = J_work
    Sf, pf = sp.Function("S")(x, y), sp.Function("p")(x, y)
    Tf, Vf = sp.Function("T")(x, y), sp.Function("V")(x, y)
    assert jac(x, Tf) == sp.diff(Tf, y) and jac(y, pf) == -sp.diff(pf, x)          # (S,V)
    assert jac(Vf, y) == sp.diff(Vf, x)                                            # (S,p)
    assert jac(Sf, x) == -sp.diff(Sf, y) and jac(y, pf) == -sp.diff(pf, x)         # (T,V)
    assert jac(Sf, x) == -sp.diff(Sf, y) and jac(Vf, y) == sp.diff(Vf, x)          # (T,p)


if __name__ == "__main__":
    situation()
    carnot_and_free_expansion()
    area_factor()
    constant_scale()
    triple_state()
    four_relations()
    print("Section 27.1 areas, scales and four relations: PASS")
