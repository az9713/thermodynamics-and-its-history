"""Check the critical-root derivation and the reproduced CO₂ numbers."""

from fractions import Fraction as F

import sympy as sp


def check_critical_point():
    volume, attraction, covolume, thermal = sp.symbols("v a b C", positive=True)
    pressure = thermal / (volume - covolume) - attraction / volume**2
    v_critical = 3 * covolume
    p_critical = attraction / (27 * covolume**2)
    c_critical = 8 * attraction / (27 * covolume)
    critical_state = {volume: v_critical, thermal: c_critical}
    cubic = (volume - covolume) * (p_critical * volume**2 + attraction) - c_critical * volume**2
    assert sp.expand(cubic / p_critical - (volume - v_critical)**3) == 0
    assert sp.simplify(pressure.subs(critical_state) - p_critical) == 0
    assert sp.diff(pressure, volume).subs(critical_state) == 0
    assert sp.diff(pressure, volume, 2).subs(critical_state) == 0
    assert sp.simplify(sp.diff(pressure, volume, 3).subs(critical_state) + attraction / (81 * covolume**5)) == 0
    assert p_critical * v_critical / c_critical == sp.Rational(3, 8)
    turning_curve = 2 * attraction * (volume - covolume)**2 / volume**3
    assert sp.simplify(sp.diff(turning_curve, volume) - 2 * attraction * (volume - covolume) * (3 * covolume - volume) / volume**4) == 0


def check_numbers():
    scale = F("0.76")
    attraction = scale * F("0.0115")
    converted_covolume = scale * F("0.003")
    assert attraction == F(".00874") and converted_covolume == F(".00228")
    covolume = F(".0023")
    prefactor = (1 + attraction) * (1 - covolume)
    assert prefactor == F("1.006419898")
    assert (1 + attraction) * (1 - converted_covolume) == F("1.0064400728")

    celsius_ratio = 1 + F(".00368") * F("13.2")
    worked_volume = celsius_ratio / F("76.16")
    repulsion = prefactor * celsius_ratio / (worked_volume - covolume)
    attraction_term = attraction / worked_volume**2
    assert round(worked_volume, 7) == F(".0137681")
    assert tuple(round(x, 2) for x in (repulsion, attraction_term, repulsion - attraction_term)) == (
        F("92.02"), F("46.11"), F("45.91")
    )
    alpha = F(".00366")
    critical_temperature = (8 * attraction / (27 * covolume * prefactor) - 1) / alpha
    assert round(critical_temperature, 2) == F("32.44")
    assert round(attraction / (27 * covolume**2), 3) == F("61.192")
    assert 3 * covolume == F(".0069")
    andrew_volume = (1 + F("31.1") * alpha) / 169
    assert round(andrew_volume, 7) == F(".0065907")
    assert round(andrew_volume / 3, 6) == F(".002197")
    assert F(".35") < 1 - F(".001565") / F(".00242") < F(".36")
    assert (43 - 36, 34 - 17) == (7, 17)


if __name__ == "__main__":
    check_critical_point()
    check_numbers()
    print("Chapter 26.5 triple root, derivatives, conversion and CO₂ comparisons: PASS")
