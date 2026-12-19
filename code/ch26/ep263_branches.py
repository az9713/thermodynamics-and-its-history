"""Check the local stability calculations and liquid-side extrapolations."""

from fractions import Fraction as F

import sympy as sp


def test_branches():
    volume, applied_pressure, gas_fraction = sp.symbols("v p_0 x", real=True)
    homogeneous_energy = (volume - 1)**2 * (volume - 3)**2 - 2 * volume
    pressure = -sp.diff(homogeneous_energy, volume)
    potential = homogeneous_energy + applied_pressure * volume
    assert sp.diff(potential, volume) == applied_pressure - pressure
    assert sp.simplify(sp.diff(potential, volume, 2) + sp.diff(pressure, volume)) == 0

    # At the coexistence pressure the middle stationary volume is unstable.
    fixed_pressure = potential.subs(applied_pressure, 2)
    derivative = sp.diff(fixed_pressure, volume)
    assert sp.solve(derivative, volume) == [1, 2, 3]
    curvature = sp.diff(derivative, volume)
    assert [curvature.subs(volume, root) for root in (1, 2, 3)] == [8, -4, 8]
    mixed_energy = (1 - gas_fraction) * fixed_pressure.subs(volume, 1) + gas_fraction * fixed_pressure.subs(volume, 3)
    assert sp.diff(mixed_energy, gas_fraction) == 0


def test_extrapolation():
    water_fit = F("15.33") / F(".0282")
    ether_fit = F("5.35") / F(".0280")
    assert round(water_fit, 2) == F("543.62")
    assert round(ether_fit, 2) == F("191.07")
    assert water_fit - 80 > 6 * (80 - 8)
    assert (235 - 212, 240 - 212) == (23, 28)

    ratios = [
        F(intercept) / F(slope)
        for intercept in ("15.325", "15.335")
        for slope in (".02815", ".02825")
    ]
    assert round(min(ratios), 2) == F("542.48")
    assert round(max(ratios), 2) == F("544.76")
    assert min(ratios) < 543 < water_fit < max(ratios)


if __name__ == "__main__":
    test_branches()
    test_extrapolation()
    print("Chapter 26.3 stability, coexistence and cohesion extrapolation: PASS")
