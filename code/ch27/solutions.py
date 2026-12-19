"""Check the arithmetic in the eight worked solutions."""

from fractions import Fraction
from math import exp, isclose, log


def check_solutions():
    cold = 300
    hot = 310
    entropy_span = 2
    heats = (hot * entropy_span, -cold * entropy_span)
    assert heats == (620, -600)
    assert sum(heats) == 20
    assert Fraction(hot - cold, 2) * entropy_span == 10

    weight = Fraction(3, 4)
    volume = (1 - weight) * 1 + weight * 3
    entropy = (1 - weight) * Fraction(5, 2) + weight * Fraction(7, 2)
    assert (entropy, volume) == (Fraction(13, 4), Fraction(5, 2))
    assert 20 * entropy - 10 * volume + 7 == 47
    assert (volume - 1) ** 2 * (volume - 3) ** 2 == Fraction(9, 16)

    for x, y, first_weight in (
        (Fraction(1, 2), 1, Fraction(1, 2)),
        (2, 2, Fraction(-1, 2)),
    ):
        assert 1 - Fraction(x, 2) - Fraction(y, 4) == first_weight

    transferred = 10
    warmer = 320
    entropy_rise = Fraction(transferred, cold)
    assert entropy_rise - Fraction(transferred, warmer) == Fraction(1, 480)
    assert transferred - warmer * entropy_rise == Fraction(-2, 3)

    pressure_ratio = 3.5
    temperature = 300
    gas_constant = 8.314
    chemical_potential_change = gas_constant * temperature * log(pressure_ratio)
    assert isclose(exp(chemical_potential_change / (gas_constant * temperature)), pressure_ratio)

    components, phases = 2, 3
    assert components + 2 - phases == 1

    amounts = (3, 1)
    fractions = tuple(Fraction(amount, sum(amounts)) for amount in amounts)
    assert fractions == (Fraction(3, 4), Fraction(1, 4))
    assert isclose(-sum(amount * log(fraction) for amount, fraction in zip(amounts, fractions)),
                   log(Fraction(256, 27)))
    assert log(Fraction(1, 1)) == 0

    assert -temperature * Fraction("0.05") / 100 == Fraction("-0.15")
    endpoints = tuple(temperature * Fraction(slope) / 100 for slope in ("0.045", "0.055"))
    assert endpoints == (Fraction("0.135"), Fraction("0.165"))
    print("Eight Chapter 27 worked solutions: PASS")


if __name__ == "__main__":
    check_solutions()
