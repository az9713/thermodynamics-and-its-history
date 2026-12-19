"""Recompute the Chapter 25 solutions with exact rational arithmetic."""

from datetime import date, timedelta
from fractions import Fraction as F


def main():
    assert divmod(40 - 8, 16) == (2, 0)
    assert F(32 - 8, 16) == F(3, 2)
    assert 7 * (8 - 1) == 49 and F(37, 49) < F(4, 5)

    convert = timedelta(days=12)
    meeting = date(1869, 3, 6) + convert
    assert (meeting - (date(1869, 2, 17) + convert)).days == 17
    assert (meeting - (date(1869, 3, 1) + convert)).days == 5

    old_density = F("7.42")
    new_density = F("7.52")
    weight = F("113.4")
    alternate = F("75.6")
    difference = weight / new_density - weight / old_density
    assert weight / old_density == F(5670, 371)
    assert alternate / old_density == F(3780, 371)
    assert f"{float(difference):.5f}" == "-0.20323"
    assert weight / alternate == F(3, 2)

    spacing = F(75 - 65, 3)
    assert (65 + spacing, 65 + 2 * spacing) == (F(205, 3), F(215, 3))
    midpoint = F(1, 2)
    assert -2 * midpoint * (midpoint - 1) == F(1, 2)

    readings = [F("5.90"), F("5.97")]
    mean = sum(readings) / 2
    assert mean == F("5.935") and readings[1] - readings[0] == F(".07")
    assert readings[1] - mean == mean - readings[0] == F(".035")
    assert (mean - readings[0]) / readings[0] == F(7, 1180)
    assert 580 / mean == F(116000, 1187)

    fractions = [F(2 * a, 2 * a + 3 * 16) for a in (44, 45)]
    assert fractions == [F(11, 17), F(15, 23)]
    assert fractions[1] / fractions[0] == F(255, 253)
    assert F("3.8") / F("3.5") == F(38, 35)
    for fraction, weight in zip(fractions, (44, 45)):
        assert F(3 * 16 * fraction, 2 * (1 - fraction)) == weight

    relative_mass = (F("72.32") - 72) / 72
    relative_density = (F("4.703") - F("4.7")) / F("4.7")
    assert relative_mass == F(1, 225) > relative_density == F(3, 4700)
    assert F("1.887") - F("1.9") == F("-.013")
    print("Eight Chapter 25 worked problems PASS")


if __name__ == "__main__":
    main()
