"""Check the scaled energy example and the reciprocal relations of Chapter 27."""

import sympy as sp


def main():
    s, v, temperature, p_coexist = sp.symbols("s v T p_0", real=True)
    trough = (v - 1) ** 2 * (v - 3) ** 2
    plane = 20 * s - 10 * v + 7
    energy = plane + (s - 2 - v / 2) ** 2 + trough
    first = {s: sp.Rational(5, 2), v: 1}
    second = {s: sp.Rational(7, 2), v: 3}
    for endpoint in (first, second):
        assert sp.diff(energy, s).subs(endpoint) == 20
        assert -sp.diff(energy, v).subs(endpoint) == 10
        assert (energy - 20 * s + 10 * v).subs(endpoint) == 7
    midpoint = {s: 3, v: 2}
    mixture_energy = (energy.subs(first) + energy.subs(second)) / 2
    assert mixture_energy == 47
    assert energy.subs(midpoint) == 48
    assert 20 * (second[s] - first[s]) == 20

    # At fixed temperature the entropy minimizing u-Ts solves u_s=T.
    minimized_entropy, = sp.solve(sp.diff(energy, s) - temperature, s)
    helmholtz = (energy - temperature * s).subs(s, minimized_entropy)
    helmholtz_at_20 = sp.expand(helmholtz.subs(temperature, 20))
    assert sp.expand(helmholtz_at_20 - (-10 * v + 7 + trough)) == 0
    pressure = -sp.diff(helmholtz_at_20, v)
    assert sp.expand(pressure - 10 + 4 * (v - 3) * (v - 2) * (v - 1)) == 0
    assert sp.integrate(pressure - p_coexist, (v, 1, 3)) == 20 - 2 * p_coexist
    assert [sp.diff(helmholtz_at_20, v, 2).subs(v, point) for point in (1, 2, 3)] == [
        8, -4, 8,
    ]

    hessian = sp.hessian(energy, (s, v))
    assert hessian[0, 0] == 2
    schur = hessian[1, 1] - hessian[1, 0] * hessian[0, 1] / hessian[0, 0]
    assert sp.expand(schur - sp.diff(trough, v, 2)) == 0
    assert [hessian.det().subs(v, point) for point in (1, 2, 3)] == [16, -8, 16]

    # Use the energy Hessian as local data and obtain derivatives of p=-u_v and T=u_s.
    a, b, c = sp.symbols("u_ss u_sv u_vv", real=True)
    t_gradient = sp.Matrix([[a, b]])
    p_gradient = sp.Matrix([[-b, -c]])
    s_gradient = sp.Matrix([[1, 0]])
    v_gradient = sp.Matrix([[0, 1]])

    def partial(numerator, denominator, fixed):
        return sp.Matrix.vstack(numerator, fixed).det() / sp.Matrix.vstack(denominator, fixed).det()

    assert sp.simplify(partial(t_gradient, v_gradient, s_gradient)
                       + partial(p_gradient, s_gradient, v_gradient)) == 0
    assert sp.simplify(partial(t_gradient, p_gradient, s_gradient)
                       - partial(v_gradient, s_gradient, p_gradient)) == 0
    assert sp.simplify(partial(s_gradient, v_gradient, t_gradient)
                       - partial(p_gradient, t_gradient, v_gradient)) == 0
    assert sp.simplify(partial(s_gradient, p_gradient, t_gradient)
                       + partial(v_gradient, t_gradient, p_gradient)) == 0
    print("Energy, fixed-temperature reduction, stability and four reciprocal relations: PASS")


if __name__ == "__main__":
    main()
