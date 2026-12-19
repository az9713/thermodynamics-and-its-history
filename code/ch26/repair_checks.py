"""Recompute Chapter 26's repaired examples and eight solutions."""

from fractions import Fraction as F
from math import pi
from pathlib import Path

import sympy as sp

from ep267_equal_areas import main as check_equal_areas


def check_repaired_passages():
    threshold = F("30.92")
    assert threshold * F(9, 5) + 32 == F("87.656")
    assert threshold + F(".005") == F("30.925")
    meniscus = pi * 0.1942**2 * 0.143 / 3
    raw = 1.8493 + 9.97 * 0.01183 + meniscus
    factor = (1 + 0.0000277 * (130.8 - 15.2)) * (1 + (2.74 - 1) * 0.00004)
    assert round(raw, 8) == 1.97289269
    assert round(raw * factor, 4) == 1.9793
    assert round(round(raw, 4) * factor, 4) == 1.9794
    first = (F("1.6364") - F(".0011")) / F("2.6873")
    second = (F("1.0813") - F(".0156")) / F("1.7523")
    assert round(first - second, 5) == F(".00036")

    d, volume, count = sp.symbols("d V N", positive=True)
    theta = sp.symbols("theta")
    free_path = 3 * volume / (4 * sp.pi * count * d**2)
    particle_total = count * sp.pi * d**3 / 6
    assert sp.simplify(d / free_path - 8 * particle_total / volume) == 0
    axial = sp.integrate(d * sp.cos(theta) * sp.sin(theta), (theta, 0, sp.pi / 2))
    assert axial == d / 2
    assert sp.simplify(axial / free_path - 4 * particle_total / volume) == 0


def check_solutions():
    # Problem 1 starts from the rounded air-comparator reading in the exercise.
    correction = F(178, 760)
    assert correction == F(89, 380)
    assert round(F("48.04") - correction, 2) == F("47.81")
    assert F(8, 4 * 2) == 1  # Problem 2
    assert (F("1.6") - 1) / (3 - 1) == F(3, 10)  # Problem 3
    assert (2**3, (2 * pi / 3) / (pi / 6)) == (8, 4)  # Problem 4

    ratio_a, ratio_b = 2, F(1, 2)
    volume_ratio = ratio_b
    pressure_ratio = ratio_a / ratio_b**2
    temperature_ratio = ratio_a / ratio_b
    assert (volume_ratio, pressure_ratio, temperature_ratio) == (F(1, 2), 8, 4)
    assert pressure_ratio * volume_ratio / temperature_ratio == 1  # Problem 5
    assert 845 * F("9.80665") / 1000 == F("8.28661925")  # Problem 6
    check_equal_areas()  # Problem 7, pressure bracket and sign
    reduced_volume = sp.symbols("v_r")
    reduced_pressure = 8 / (3 * reduced_volume - 1) - 3 / reduced_volume**2
    assert reduced_pressure.subs(reduced_volume, 1) == 1
    assert sp.diff(reduced_pressure, reduced_volume).subs(reduced_volume, 1) == 0  # Problem 8


if __name__ == "__main__":
    check_repaired_passages()
    check_solutions()
    page = (Path(__file__).resolve().parents[2] / "ch26/chapter26.md").read_text(encoding="utf-8")
    assert all(number in page for number in ("1.97289269", "1.9793", "0.60853", "0.60817", "0.005°C"))
    print("Chapter 26 repaired examples and all eight solutions: PASS")
