"""Numbers and identities of section 27.3. Writes no file."""

from sympy import (Matrix, Rational as Q, atan, cos, diff, expand, integrate, pi, prod, simplify,
                   sin, solve, sqrt, symbols)

s, v, T, p, t, lam, b = symbols("s v T p t lam b")


def slopes(u, state):
    return diff(u, s).subs(state), -diff(u, v).subs(state)


def orientation():
    # (27.121), (27.122): z = -u; the normal (-p, T, 1) is normal to both tangents of z
    g = symbols("g")
    z = -(T * s - p * v + g)
    n = Matrix([-p, T, 1])
    assert Matrix([1, 0, diff(z, v)]).dot(n) == 0 and Matrix([0, 1, diff(z, s)]).dot(n) == 0
    # (27.124), (27.125)
    dv, ds, dz = symbols("dv ds dz")
    graze = solve(Matrix([dv, ds, dz]).dot(n), dz)[0]
    assert expand(graze - (p * dv - T * ds)) == 0
    assert graze.subs(ds, 0) / dv == p and simplify(-graze.subs(dv, 0) / ds) == T


def tilts():
    # tilt: lowering the east end by a-b brings the model direction of angle a to elevation b
    a = symbols("a")
    east = Matrix([cos(a - b), 0, -sin(a - b)])          # model volume axis in the room
    up = Matrix([sin(a - b), 0, cos(a - b)])             # model z axis in the room
    ray = simplify(cos(a) * east + sin(a) * up)
    assert simplify(ray - Matrix([cos(b), 0, sin(b)])) == Matrix([0, 0, 0])
    # temperature: raise the north end by a-b; ray (cos a north, -sin a up) in the model
    north = Matrix([0, cos(a - b), sin(a - b)])
    up = Matrix([0, -sin(a - b), cos(a - b)])
    ray = simplify(-cos(a) * north + sin(a) * up)        # toward a sun in the south
    assert simplify(ray - Matrix([0, -cos(b), sin(b)])) == Matrix([0, 0, 0])
    ku = Q(5, 100)
    ap, aT = atan(ku * 10), atan(ku * 20)
    assert aT == pi / 4 and round(float(ap * 180 / pi), 2) == 26.57
    ap2, aT2 = atan(Q(1, 10) * 10), atan(Q(1, 10) * 20)  # proposed problem
    assert ap2 == pi / 4 and round(float(aT2 * 180 / pi), 2) == 63.43
    assert round(float(aT2 * 180 / pi) - 30, 2) == 33.43


def one_substance():
    u = 20 * s - 10 * v + 7 + (s - 2 - v / 2) ** 2 + (v - 1) ** 2 * (v - 3) ** 2   # (27.127)
    temp, pres = diff(u, s), -diff(u, v)
    cubic = 4 * (v - 1) * (v - 2) * (v - 3)
    assert expand(temp - (20 + 2 * (s - 2 - v / 2))) == 0
    assert expand(pres - (10 + (s - 2 - v / 2) - cubic)) == 0
    # both slope families on the surface and their crossings
    line_T = 2 + v / 2
    line_p = 2 + v / 2 + cubic
    assert expand(temp.subs(s, line_T)) == 20 and expand(pres.subs(s, line_p)) == 10
    assert sorted(solve(line_p - line_T, v)) == [1, 2, 3]
    g = [(u - 20 * s + 10 * v).subs(s, line_T).subs(v, k) for k in (1, 2, 3)]
    assert g == [7, 8, 7]
    # equal area along T = 20
    curve = expand(pres.subs(s, line_T))
    assert expand(curve - (10 - cubic)) == 0
    assert integrate(10 - curve, (v, 1, 3)) == 0
    ends = solve(diff(curve, v), v)
    lo, hi = sorted(float(curve.subs(v, e)) for e in ends)
    assert round(lo, 4) == 8.4604 and round(hi, 4) == 11.5396
    # J(p*) changes sign once between the extremes and falls with p*
    import numpy as np
    coeffs = [-4, 24, -44, 34]                           # 10 - cubic
    assert expand(sum(c * v ** (3 - i) for i, c in enumerate(coeffs)) - curve) == 0

    def area(trial):
        roots = sorted(np.roots(coeffs[:3] + [34 - trial]).real)
        primitive = np.polyint(coeffs[:3] + [34 - trial])
        return np.polyval(primitive, roots[2]) - np.polyval(primitive, roots[0]), roots[2] - roots[0]

    grid = np.linspace(lo + 1e-3, hi - 1e-3, 41)
    values = [area(x)[0] for x in grid]
    assert values[0] > 0 > values[-1] and all(x > y for x, y in zip(values, values[1:]))
    h = 1e-5
    for x in (9.0, 10.0, 11.0):
        assert abs((area(x + h)[0] - area(x - h)[0]) / (2 * h) + area(x)[1]) < 1e-4


def three_contacts():
    contacts = [(Q(5, 2), 1), (Q(7, 2), 3), (Q(9, 2), 1)]
    plane = 20 * s - 10 * v + 7
    u = plane + prod((s - a) ** 2 + (v - c) ** 2 for a, c in contacts)
    for a, c in contacts:
        state = {s: a, v: c}
        assert u.subs(state) == plane.subs(state) and slopes(u, state) == (20, 10)

    def det(a, b_, c):
        return Matrix([[1, 1, 1], [a[0], b_[0], c[0]], [a[1], b_[1], c[1]]]).det()

    P1, P2, P3 = contacts
    total = det(P1, P2, P3)
    assert total == -4
    general = symbols("s1 v1 s2 v2 s3 v3")
    s1, v1, s2, v2, s3, v3 = general
    assert expand(det((s1, v1), (s2, v2), (s3, v3)) - ((s2 - s1) * (v3 - v1) - (s3 - s1) * (v2 - v1))) == 0
    cases = {(Q(23, 6), Q(5, 3)): [Q(1, 6), Q(1, 3), Q(1, 2)],     # inside
             (3, 2): [Q(1, 2), Q(1, 2), 0],                        # edge
             (Q(5, 2), 2): [Q(3, 4), Q(1, 2), -Q(1, 4)]}           # outside
    for P, expected in cases.items():
        x = [det(P, P2, P3) / total, det(P1, P, P3) / total, det(P1, P2, P) / total]
        assert x == expected
    assert plane.subs({s: Q(23, 6), v: Q(5, 3)}) == 67
    # three contacts on a line, (27.134)
    line = [P1, P2, tuple((1 - lam) * a + lam * c for a, c in zip(P1, P2))]
    assert det(*[(expand(a), expand(c)) for a, c in line]).expand() == 0
    shift = [(1 - lam) * t, lam * t, -t]
    assert expand(sum(shift)) == 0
    for i in (0, 1):
        assert expand(sum(d * q[i] for d, q in zip(shift, line))) == 0


def heat_data():
    # (27.123): ds and du are exact differentials when cv obeys (dcv/dv)_T = T d2p/dT2
    R, a_, b_, c = symbols("R a b c", positive=True)
    pres = R * T / (v - b_) - a_ / v ** 2                 # test equation of state, cv = c
    sT, sv = c / T, diff(pres, T)
    uT, uv = c, T * diff(pres, T) - pres
    assert simplify(diff(sT, v) - diff(sv, T)) == 0 and simplify(diff(uT, v) - diff(uv, T)) == 0
    assert simplify(uT - T * sT) == 0 and simplify(uv - (T * sv - pres)) == 0


def main():
    orientation()
    tilts()
    one_substance()
    three_contacts()
    heat_data()
    assert abs(sqrt(Q(1, 3)).evalf() - 0.57735) < 1e-5
    print("PASS")


if __name__ == "__main__":
    main()
