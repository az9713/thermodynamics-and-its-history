"""Check time-reversed path weights and the signed transfer example."""

from fractions import Fraction
from math import isclose

from scipy.integrate import quad


def main():
    # A finite analogue: the motion is a rotation and reversal changes its sign.
    states = set(range(12))
    region_a = {0, 1, 11}
    region_b = {2, 3, 4, 5, 6, 7, 8, 9, 10}
    evolve = {state: (state + 4) % 12 for state in states}
    reverse = {state: -state % 12 for state in states}
    replay = {state: reverse[evolve[state]] for state in states}
    assert all(replay[replay[state]] == state for state in states)
    ab = {state for state in region_a if evolve[state] in region_b}
    ba = {state for state in region_b if evolve[state] in region_a}
    assert {replay[state] for state in ab} == ba
    assert Fraction(len(ab), len(region_a)) * Fraction(len(region_a), len(states)) == (
        Fraction(len(ba), len(region_b)) * Fraction(len(region_b), len(states))
    )

    tiny_region = Fraction(1, 10**6)
    broad_region = Fraction(9, 10)
    assert Fraction(3, 4) * tiny_region / broad_region == Fraction(1, 1200000)
    heat_integral = quad(lambda t: (4 * t - 1) / (2 + t**2), 0, 1)[0]
    replay_integral = quad(lambda s: -(4 * (1 - s) - 1) / (2 + (1 - s)**2), 0, 1)[0]
    assert isclose(heat_integral, -replay_integral)
    print("Involutive path pairing, conditional weights and replay heat sign: PASS")


if __name__ == "__main__":
    main()
