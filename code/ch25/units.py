"""Check Chapter 25 calendar alignment, units and reserved equation ranges."""

from datetime import date, timedelta
from fractions import Fraction as F
from itertools import pairwise
from pathlib import Path
import re


def main():
    old_dates = [date(1869, 2, 17), date(1869, 3, 6), date(1869, 4, 5)]
    converted = [day + timedelta(days=12) for day in old_dates]
    assert converted == [date(1869, 3, 1), date(1869, 3, 18), date(1869, 4, 17)]
    assert [(end - start).days for start, end in pairwise(converted)] == [17, 30]
    assert F(2 * 44 + 3 * 16, 39) == F(136, 39)
    assert F(72 + 2 * 16, 22) == F(104, 22)
    assert F("72.32") - 72 == F(".32")
    assert F("1.9") - F("1.887") == F(".013")
    frame = Path(__file__).resolve().parents[2] / "ch25/CH25-FRAME.md"
    ranges = re.findall(r"^\| 25\.(\d) \| \(25\.(\d+)\)–\(25\.(\d+)\)", frame.read_text(encoding="utf-8"), re.M)
    assert [(int(i), int(first), int(last)) for i, first, last in ranges] == [
        (episode, 60 * (episode - 1) + 1, 60 * episode) for episode in range(1, 9)
    ]
    print("Calendar, relative units and eight equation ranges: PASS")


if __name__ == "__main__":
    main()
