"""Symbolic and calendar checks for Clausius's virial argument."""

from datetime import date

import sympy as sp


def finite_time_identity():
    time = sp.symbols("s", real=True)
    mass = sp.symbols("m", positive=True)
    position = [sp.Function(name)(time) for name in ("x", "y", "z")]
    velocity = [coordinate.diff(time) for coordinate in position]
    force = [mass * component.diff(time) for component in velocity]
    inertia = mass * sum(coordinate**2 for coordinate in position)
    kinetic = mass * sum(component**2 for component in velocity) / 2
    moment = sum(r * f for r, f in zip(position, force))
    assert sp.expand(inertia.diff(time, 2) - 4 * kinetic - 2 * moment) == 0


def oscillator_check():
    time = sp.symbols("s", real=True)
    mass, amplitude, frequency = sp.symbols("m A omega", positive=True)
    position = amplitude * sp.cos(frequency * time)
    energy_scale = mass * amplitude**2 * frequency**2
    kinetic = mass * position.diff(time)**2 / 2
    negative_half_moment = mass * frequency**2 * position**2 / 2
    derivative_of_inertia = mass * (position**2).diff(time)

    interval = sp.pi / (4 * frequency)
    mean_k = sp.integrate(kinetic, (time, 0, interval)) / interval
    mean_w = sp.integrate(negative_half_moment, (time, 0, interval)) / interval
    endpoint = (derivative_of_inertia.subs(time, interval) - derivative_of_inertia.subs(time, 0))
    endpoint /= 4 * interval
    assert sp.simplify(mean_k / energy_scale - (sp.Rational(1, 4) - 1 / (2 * sp.pi))) == 0
    assert sp.simplify(mean_w / energy_scale - (sp.Rational(1, 4) + 1 / (2 * sp.pi))) == 0
    assert sp.simplify(endpoint / energy_scale + 1 / sp.pi) == 0
    assert sp.simplify(mean_k - mean_w - endpoint) == 0

    period = 2 * sp.pi / frequency
    period_mean = sp.integrate(kinetic, (time, 0, period)) / period
    assert sp.simplify(period_mean / energy_scale - sp.Rational(1, 4)) == 0
    assert sp.simplify(derivative_of_inertia.subs(time, period) - derivative_of_inertia.subs(time, 0)) == 0


def pair_and_wall():
    dx, dy, dz = sp.symbols("d_x d_y d_z", real=True)
    r, attraction = sp.symbols("r phi", positive=True)
    difference = sp.Matrix([dx, dy, dz])
    force = attraction * difference / r
    moment = (-difference).dot(force)
    assert sp.simplify(moment + attraction * (dx**2 + dy**2 + dz**2) / r) == 0
    assert sp.simplify(moment.subs(dx**2, r**2 - dy**2 - dz**2) + attraction * r) == 0

    x, y, z = sp.symbols("x y z", real=True)
    sx, sy, sz, pressure = sp.symbols("L_x L_y L_z p", positive=True)
    divergence = x.diff(x) + y.diff(y) + z.diff(z)
    volume = sx * sy * sz
    integrated_divergence = sp.integrate(divergence, (x, 0, sx), (y, 0, sy), (z, 0, sz))
    assert integrated_divergence == 3 * volume
    faces = pressure * (sx*sy*sz + sy*sx*sz + sz*sx*sy)
    assert sp.simplify(faces / 2 - sp.Rational(3, 2) * pressure * volume) == 0

    kinetic, pair_sum = sp.symbols("K S")
    balance = sp.Eq(kinetic, sp.Rational(3, 2) * pressure * volume + pair_sum/2)
    derived_pressure = sp.solve(balance, pressure)[0]
    assert sp.simplify(derived_pressure - (2*kinetic - pair_sum) / (3*volume)) == 0
    amount, gas_r, temperature = sp.symbols("n R T")
    assert sp.simplify(derived_pressure.subs(
        {kinetic: sp.Rational(3, 2)*amount*gas_r*temperature, pair_sum: 0}
    ) * volume - amount*gas_r*temperature) == 0


if __name__ == "__main__":
    assert date(1870, 6, 13).weekday() == 0
    finite_time_identity()
    oscillator_check()
    pair_and_wall()
    print("Date, finite-time identity, oscillator, pair signs, wall term and dilute pressure: PASS")
