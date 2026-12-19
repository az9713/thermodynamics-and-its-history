"""Verify the critical scaling, coexistence integral and Leiden chronology."""

from datetime import date, datetime, timedelta
from fractions import Fraction

import sympy as sp


def check_reduced_law():
    a, b, R = sp.symbols("a b R", positive=True)
    p_r, v_r, T_r = sp.symbols("p_r v_r T_r", positive=True)
    p_c = a / (27 * b**2)
    v_c = 3 * b
    T_c = 8 * a / (27 * R * b)

    dimensional_lhs = (p_c * p_r + a / (v_c * v_r)**2) * (v_c * v_r - b)
    reduced_lhs = (p_r + 3 / v_r**2) * (3 * v_r - 1)
    common_scale = a / (27 * b)
    assert sp.simplify(dimensional_lhs / common_scale - reduced_lhs) == 0
    assert sp.simplify(R * T_c * T_r / common_scale - 8 * T_r) == 0

    reduced_pressure = 8 * T_r / (3 * v_r - 1) - 3 / v_r**2
    critical = {v_r: 1, T_r: 1}
    assert reduced_pressure.subs(critical) == 1
    assert sp.diff(reduced_pressure, v_r).subs(critical) == 0
    assert sp.diff(reduced_pressure, v_r, 2).subs(critical) == 0

    p_s = sp.symbols("p_s", positive=True)
    area_primitive = (8 * T_r / 3) * sp.log(3 * v_r - 1) + 3 / v_r - p_s * v_r
    assert sp.simplify(sp.diff(area_primitive, v_r) - (reduced_pressure - p_s)) == 0

    T, p = sp.symbols("T p", positive=True)
    ideal_volume = R * T / p
    assert T * sp.diff(ideal_volume, T) - ideal_volume == 0


def check_run():
    pressure_ceiling = 100
    estimates = (7, 5)
    ratios = [Fraction(pressure_ceiling, critical_pressure) for critical_pressure in estimates]
    assert ratios == [Fraction(100, 7), 20]
    assert [round(ratio) for ratio in ratios] == [14, 20]

    run_date = date(1908, 7, 10)
    hydrogen_preparation = datetime(1908, 7, 10, 5, 45)
    hydrogen_ready = datetime(1908, 7, 10, 13, 30)
    clear_meniscus = datetime(1908, 7, 10, 19, 30)
    assert run_date.weekday() == 4
    assert hydrogen_ready - hydrogen_preparation == timedelta(hours=7, minutes=45)
    assert clear_meniscus - hydrogen_preparation == timedelta(hours=13, minutes=45)
    assert date(1910, 12, 12).weekday() == 0
    assert 1880 - 1873 == 7


if __name__ == "__main__":
    check_reduced_law()
    check_run()
    print("Reduced equation, coexistence integral, pressure ratios and dates: PASS")
