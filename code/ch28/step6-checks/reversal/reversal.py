"""Chapter 28 checks for the reversal proof, gas column and printed counts."""

from datetime import date
from decimal import Decimal, localcontext
from fractions import Fraction

from sympy import (
    Function, Matrix, Rational, cos, diff, exp, integrate, oo, pi,
    simplify, sin, sqrt, symbols,
)


def check_dates():
    dates = [
        (date(1868, 10, 8), 3),  # Maxwell cites Boltzmann's meeting date
        (date(1873, 9, 20), 5),  # Maxwell's reported BA submission
        (date(1873, 10, 23), 3),  # Maxwell's two Nature texts
        (date(1874, 2, 16), 0),  # Thomson's RSE reading, reported by Marston
        (date(1874, 4, 9), 3),  # Thomson's Nature print
        (date(1876, 1, 27), 3),  # Loschmidt I
        (date(1876, 3, 9), 3),  # Loschmidt II
        (date(1877, 1, 11), 3),  # Boltzmann's reply
        (date(1877, 2, 8), 3),  # Loschmidt III
        (date(1877, 7, 5), 3),  # Loschmidt IV presentation
    ]
    assert all(day.weekday() == weekday for day, weekday in dates)
    assert dates == sorted(dates)
    assert (dates[7][0] - dates[5][0]).days == 350
    assert (dates[8][0] - dates[7][0]).days == 28
    print("PASS: weekday and session order checks")


def check_reversal():
    t, tau, m = symbols("t tau m", positive=True)
    q = Function("q")
    p = Function("p")
    q_reversed = q(tau - t)
    p_reversed = -p(tau - t)
    assert diff(q_reversed, t) == -diff(q(t), t).subs(t, tau - t)
    assert -(p(t) / m).subs(t, tau - t) == p_reversed / m
    assert diff(p_reversed, t) == diff(p(t), t).subs(t, tau - t)
    assert q_reversed.subs(t, tau) == q(0)
    assert p_reversed.subs(t, tau) == -p(0)

    q0, p0, omega = symbols("q0 p0 omega", real=True, nonzero=True)
    q_forward = q0 * cos(omega * t) + p0 * sin(omega * t) / (m * omega)
    p_forward = m * diff(q_forward, t)
    q_back = q_forward.subs(t, tau - t)
    p_back = -p_forward.subs(t, tau - t)
    assert simplify(diff(q_back, t) - p_back / m) == 0
    assert simplify(diff(p_back, t) + m * omega**2 * q_back) == 0
    assert simplify(q_back.subs(t, tau) - q0) == 0
    assert simplify(p_back.subs(t, tau) + p0) == 0

    vx, vy, vz, bx, by, bz, charge, drag = symbols("vx vy vz Bx By Bz e b")
    velocity = Matrix([vx, vy, vz])
    field = Matrix([bx, by, bz])
    magnetic = charge * velocity.cross(field)
    assert (-charge * velocity.cross(field)) == -magnetic
    assert charge * (-velocity).cross(-field) == magnetic
    assert (-drag) * (-velocity) == -(-drag * velocity)
    reflection = Matrix.diag(1, 1, -1)
    assert reflection * reflection * velocity == velocity
    assert reflection * (-reflection * velocity) == -velocity
    print("PASS: chain rule, harmonic replay, elastic impact and force parities")


def check_gravity_column():
    beta, m, g, z, length = symbols("beta m g z L", positive=True)
    v = symbols("v", real=True)
    unnormalized = exp(-beta * m * v**2 / 2)
    one_axis_norm = integrate(unnormalized, (v, -oo, oo))
    assert simplify(one_axis_norm - sqrt(2 * pi / (beta * m))) == 0
    gaussian = unnormalized / one_axis_norm
    ordinary_moment = integrate(v**2 * gaussian, (v, -oo, oo))
    assert simplify(ordinary_moment - 1 / (beta * m)) == 0
    moment_crossing = integrate(v**3 * gaussian, (v, 0, oo)) / integrate(v * gaussian, (v, 0, oo))
    assert simplify(moment_crossing - 2 / (beta * m)) == 0
    assert simplify(m * (2 * ordinary_moment + moment_crossing) / 2 - 2 / beta) == 0

    a = symbols("A", negative=True)
    historical_mean = simplify((3 / (2 * beta)).subs(beta, -2 * a))
    assert historical_mean == -Rational(3, 4) / a
    historical_prefactor = (one_axis_norm**3).subs(beta, -2 * a)
    assert simplify(historical_prefactor - (-pi / (a * m))**Rational(3, 2)) == 0

    joint = exp(-beta * m * g * z) * gaussian**3
    # Streaming differentiates only the v_z factor. The horizontal factors
    # are constant in this derivative, even if the same Gaussian is used.
    vertical_joint = exp(-beta * m * g * z) * gaussian
    assert simplify(v * diff(vertical_joint, z) - g * diff(vertical_joint, v)) == 0
    assert simplify(joint / exp(-beta * m * g * z) - gaussian**3) == 0
    z_factor = integrate(exp(-beta * m * g * z), (z, 0, length))
    assert simplify(z_factor - (1 - exp(-beta * m * g * length)) / (beta * m * g)) == 0
    density = exp(-beta * m * g * z) / z_factor
    assert simplify(diff(density / beta, z) + m * g * density) == 0
    print("PASS: conditional Gaussian, crossing weight, hydrostatics and Maxwell prefactors")


def check_path_counts():
    states = set(range(6))
    small = {0}
    large = states - small

    def advance(state):
        return (state + 1) % 6

    def reverse(state):
        return -state % 6

    assert {state for state in states if reverse(advance(reverse(advance(state)))) == state} == states
    outward = {state for state in small if advance(state) in large}
    inward = {state for state in large if advance(state) in small}
    assert {reverse(advance(state)) for state in outward} == inward
    assert Fraction(len(outward), len(small)) == 1
    assert Fraction(len(inward), len(large)) == Fraction(1, 5)
    print("PASS: reversal bijection with unequal conditional probabilities")


def check_thomson_appendix():
    oxygen = 2 * 10**12
    nitrogen = 8 * 10**12
    with localcontext() as context:
        context.prec = 35
        log_inverse = (oxygen + nitrogen) - (oxygen + 3 * nitrogen) * Decimal(2).log10()
        assert int(log_inverse) + 1 == 2173220112737
        rounded_inverse = float(2 * pi * Rational(1, 5) * Rational(4, 5) * sqrt(oxygen * nitrogen))
        assert round(rounded_inverse / 10**9) == 4021
    print(f"PASS: Thomson's appendix gives log10 inverse {log_inverse} and mode inverse {rounded_inverse:.8g}")


def main():
    check_dates()
    check_reversal()
    check_gravity_column()
    check_path_counts()
    check_thomson_appendix()
    print("PASS")


if __name__ == "__main__":
    main()
