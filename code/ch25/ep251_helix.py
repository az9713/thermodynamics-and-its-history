"""Recompute the helix construction in episode 25.1.

Angles are represented as fractions of a full turn and heights as fractions
of an axial pitch; this keeps the original subdivisions exact.
"""
from datetime import date
from fractions import Fraction
from itertools import product
from math import isclose, pi, tan


halved_on_oxygen_scale = (
    "H", "N", "F", "Cl", "Br", "I", "P", "As", "K", "Na", "Ag",
)
assert len(halved_on_oxygen_scale) == len(set(halved_on_oxygen_scale)) == 11
for symbol, start in (("H", 1), ("P", 31), ("O", 8), ("S", 16)):
    oxygen_rule = Fraction(start, 2) if symbol in halved_on_oxygen_scale else start
    hydrogen_rule = start if symbol in halved_on_oxygen_scale else 2 * start
    assert 2 * oxygen_rule == hydrogen_rule

sittings = [date(1862, 4, day) for day in (7, 14, 21)]
sittings.extend((date(1862, 5, 5), date(1862, 10, 13)))
assert all(sitting.weekday() == 0 for sitting in sittings)
assert (sittings[1] - sittings[0]).days == 7
assert (sittings[2] - sittings[1]).days == 7

period = 16
assert Fraction(1, period) * period == 1
assert [Fraction(s, period) for s in (16, 32, 24)] == [1, 2, Fraction(3, 2)]
assert 360 / period == 22.5
assert isclose(tan(pi / 4), 1.0)
assert Fraction(24 - 16, period) == Fraction(1, 2)

for left, right in product(range(33), repeat=2):
    same_direction = Fraction(left, period) % 1 == Fraction(right, period) % 1
    assert same_direction == ((right - left) % period == 0)
    residue = (right - left) % period
    least_turn_distance = min(residue, period - residue) / Fraction(period)
    directly_wrapped = (Fraction(right - left, period) + Fraction(1, 2)) % 1
    assert least_turn_distance == abs(directly_wrapped - Fraction(1, 2))

for start, scale, shift in product(range(33), (Fraction(1, 16), 2), (-3, 0, 5)):
    assert (scale * start + shift - shift) / (scale * period) == Fraction(start, period)

before, after = 85, 87  # Comptes rendus 54, 5 May 1862, p. 969
assert divmod(before, period) == (5, 5) and divmod(after, period) == (5, 7)
assert Fraction(after - before, period) == Fraction(1, 8)
print("Five Monday sittings; 16 characteristic units per turn; rubidium moves 1/8 turn.")
print("PASS")
