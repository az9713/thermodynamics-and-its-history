"""Check Chapter 28 dates, units and conversions across episodes."""

from datetime import date
from fractions import Fraction


WITNESS_DATES = (
    ("Strutt letter", date(1870, 12, 6), 1),
    ("Maxwell's two Nature gravity pieces", date(1873, 10, 23), 3),
    ("Thomson's Edinburgh reading", date(1874, 2, 16), 0),
    ("Thomson's Nature publication", date(1874, 4, 9), 3),
    ("Maxwell's first Nature lecture installment", date(1875, 3, 4), 3),
    ("Maxwell's second Nature lecture installment", date(1875, 3, 11), 3),
    ("Loschmidt's first gravity paper", date(1876, 1, 27), 3),
    ("Boltzmann's molecular-constitution paper", date(1876, 12, 14), 3),
    ("Boltzmann's public reply", date(1877, 1, 11), 3),
    ("Boltzmann's counting paper", date(1877, 10, 11), 3),
    ("Maxwell's Cambridge reading", date(1878, 5, 6), 0),
)


def main():
    previous = date.min
    for event, occurrence, weekday in WITNESS_DATES:
        assert occurrence.weekday() == weekday, event
        assert occurrence > previous, event
        previous = occurrence
    first_gravity = WITNESS_DATES[6][1]
    public_reply = WITNESS_DATES[8][1]
    count_paper = WITNESS_DATES[9][1]
    assert (first_gravity - date(1875, 11, 25)).days == 63
    assert (public_reply - first_gravity).days == 350
    assert (count_paper - public_reply).days == 273

    # The historical temperature variable is an energy. Converting it to
    # absolute temperature multiplies an integral of heat/T by 3 k_B / 2.
    historical_factor = Fraction(2, 3)
    kelvin_conversion_per_kb = Fraction(3, 2)
    assert historical_factor * kelvin_conversion_per_kb == 1

    sound_lengths_mm = (Fraction("19.78"), Fraction("35.14"))
    sound_lengths_m = tuple(length / 1000 for length in sound_lengths_mm)
    assert sound_lengths_mm[0] / sound_lengths_mm[1] == sound_lengths_m[0] / sound_lengths_m[1]
    assert Fraction("22.7") + 273 == Fraction("295.7")
    assert Fraction("275.4") + 273 == Fraction("548.4")
    print("Eleven historical dates and Chapter 28 cross-episode unit conversions: PASS")


if __name__ == "__main__":
    main()
