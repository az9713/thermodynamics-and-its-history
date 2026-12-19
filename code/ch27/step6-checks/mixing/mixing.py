"""Check Gibbs's first-print mixing calculation and its later mole notation."""

from math import isclose, log
from fractions import Fraction


def ratio_mix(volume_fractions):
    return -sum(float(x) * log(float(x)) for x in volume_fractions)


def main():
    one_component = [Fraction(1)]
    equal = [Fraction(1, 2), Fraction(1, 2)]
    unequal = [Fraction(1, 3), Fraction(2, 3)]
    assert sum(unequal) == sum(equal) == sum(one_component) == Fraction(1)
    assert ratio_mix(one_component) == 0
    assert isclose(ratio_mix(equal), log(2))
    assert isclose(3 * ratio_mix(unequal), log(Fraction(27, 4)))
    assert f"{3 * ratio_mix(unequal):.5f}" == "1.90954"
    p_over_t, total_volume = Fraction(2), Fraction(15)
    coefficient_per_component = [p_over_t * total_volume * x for x in unequal]
    assert coefficient_per_component == [10, 20]
    assert isclose(
        sum(float(coefficient) * log(1 / float(x))
            for coefficient, x in zip(coefficient_per_component, unequal)),
        30 * ratio_mix(unequal),
    )
    particle_counts = (10, 20)
    total = sum(particle_counts)
    difference = total * log(total) - sum(n * log(n) for n in particle_counts)
    assert isclose(difference, total * ratio_mix(unequal))
    print("Gibbs (297), (298), unequal volumes, and the identical-gas case PASS")


if __name__ == "__main__":
    main()
