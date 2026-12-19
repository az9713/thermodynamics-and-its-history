"""Check section 25.4 against the transcribed nineteenth-century tables."""

from fractions import Fraction as F
from itertools import pairwise
from pathlib import Path
import re


def read_grid():
    chapter = Path(__file__).resolve().parents[2] / "ch25/ep254.md"
    lines = chapter.read_text(encoding="utf-8").splitlines()
    return [
        [cell.strip() for cell in line.split("|")[2:-1]]
        for line in lines
        if re.match(r"^\| \d+ \|", line)
    ]


def values(cells):
    for cell in cells:
        if cell:
            symbol, weight = cell.rsplit("=", 1)
            yield symbol.strip(), F(weight.strip(" ?"))


def main():
    grid = read_grid()
    assert len(grid) == 19 and all(len(row) == 6 for row in grid)
    columns = list(zip(*grid))
    assert [sum(bool(cell) for cell in column) for column in columns] == [2, 7, 12, 19, 15, 11]
    occupied = [cell for row in grid for cell in row if cell]
    anonymous = [cell for cell in occupied if cell.startswith("? = ")]
    assert [weight for _, weight in values(anonymous)] == [180, 68, 70, 45]
    assert len(occupied) == 66 and len(anonymous) == 4
    named = [cell for cell in occupied if cell not in anonymous]
    assert len(named) == 62 and sum(cell.count("=") for cell in named) == 63
    assert sum("?" in cell for cell in occupied) == 11
    assert all(left[1] <= right[1] for row in grid for left, right in pairwise(values(row)))
    declines = [
        (left[0], right[0], right[1] - left[1])
        for column in columns
        for left, right in pairwise(values(column))
        if right[1] < left[1]
    ]
    assert declines == [("Te", "J", -1), ("Hg", "Au", -3), ("Bi", "Tl", -6)]
    assert [127 - 126, 127 - 123] == [1, 4]
    increments = [F("85.4") - 39, 133 - F("85.4")]
    assert increments == [F("46.4"), F("47.6")]
    assert sum(increments) / 2 == 47
    assert increments[1] - increments[0] == F("1.2")
    comparisons = [
        ("22.99", "7.01", "15.98"), ("39.04", "22.99", "16.05"),
        ("85.2", "39.04", "46.16"), ("132.7", "85.2", "47.5"),
        ("182.2", "93.7", "88.5"), ("183.5", "95.6", "87.9"),
        ("207.5", "122.1", "85.4"), ("198.6", "103.5", "95.1"),
    ]
    for high, low, difference in comparisons:
        assert F(high) - F(low) == F(difference)
    ratios = [multiplier * F("37.8") / F("7.42") for multiplier in (1, 2, 3)]
    assert [round(float(value), 1) for value in ratios] == [5.1, 10.2, 15.3]
    assert [f"{float(value):.4f}" for value in ratios] == ["5.0943", "10.1887", "15.2830"]
    print("Section 25.4 grid, order, differences and indium volumes PASS")


if __name__ == "__main__":
    main()
