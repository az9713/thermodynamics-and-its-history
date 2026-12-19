"""Verify the energy shares and heat ratios used in Chapter 28."""

from fractions import Fraction
from math import exp, gamma, isclose

from scipy.integrate import quad


def canonical_mean(beta, stiffness):
    def boltzmann(coordinate):
        return exp(-beta * stiffness * coordinate**2 / 2)

    partition, _ = quad(boltzmann, 0, float("inf"))
    numerator, _ = quad(lambda x: stiffness * x**2 / 2 * boltzmann(x), 0, float("inf"))
    return numerator / partition


def shell_mean(dimension):
    first = 0.5
    second = (dimension - 1) / 2
    normalizer = gamma(first + second) / (gamma(first) * gamma(second))
    probability, _ = quad(lambda x: normalizer, 0, 1, weight="alg", wvar=(first - 1, second - 1))
    mean_fraction, _ = quad(lambda x: normalizer * x, 0, 1, weight="alg", wvar=(first - 1, second - 1))
    assert isclose(probability, 1)
    return mean_fraction


def main():
    for beta in (0.2, 1.0, 3.0):
        for stiffness in (0.4, 1.0, 9.0):
            assert isclose(canonical_mean(beta, stiffness), 1 / (2 * beta))

    for dimension in (2, 3, 5, 6, 12):
        assert isclose(shell_mean(dimension), 1 / dimension)

    ideal_ratios = tuple(Fraction(1) + Fraction(2, terms) for terms in (3, 5, 7))
    assert ideal_ratios == (Fraction(5, 3), Fraction(7, 5), Fraction(9, 7))
    assert Fraction(6) * (1 + Fraction(1, 6)) == 7
    assert isclose(2 / (1.408 - 1), 4.901960784313726)
    print("Fixed-energy means, canonical equipartition and heat-ratio conventions: PASS")


if __name__ == "__main__":
    main()
