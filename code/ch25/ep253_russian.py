"""Check the chronology and printed weight differences in section 25.3."""

from datetime import date, timedelta
from fractions import Fraction
from itertools import pairwise


def differences(weights):
    values = [Fraction(value) for value in weights.split()]
    return [right - left for left, right in pairwise(values)]


def main():
    offset = timedelta(days=12)
    submission = date(1869, 2, 17) + offset
    meeting = date(1869, 3, 6) + offset
    footnote = date(1869, 4, 5) + offset
    alternate = date(1869, 3, 1) + offset
    assert submission == date(1869, 3, 1) and submission.weekday() == 0
    assert alternate == date(1869, 3, 13) and alternate.weekday() == 5
    assert meeting == date(1869, 3, 18) and meeting.weekday() == 3
    assert footnote == date(1869, 4, 17) and footnote.weekday() == 5
    assert (meeting - submission).days == 17
    assert (meeting - alternate).days == 5
    assert (footnote - meeting).days == 30
    assert differences("7 9.4 11 12 14 16 19") == list(
        map(Fraction, "2.4 1.6 1 2 2 3".split())
    )
    assert differences("23 24 27.4 28 31 32 35.3") == list(
        map(Fraction, "1 3.4 .6 3 1 3.3".split())
    )
    assert differences("32 35.5") == [Fraction("3.5")]
    assert differences("19 35.5 80 127") == list(map(Fraction, "16.5 44.5 47".split()))
    assert differences("118 122 128 127") == [4, 6, -1]
    print("Section 25.3 dates, intervals and four series PASS")


if __name__ == "__main__":
    main()
