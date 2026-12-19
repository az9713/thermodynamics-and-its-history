"""Check section 25.5 against the transcribed Table II and prediction data."""

from fractions import Fraction as F
from itertools import pairwise
from pathlib import Path
import re


def table_weights():
    source = Path(__file__).resolve().parents[2] / "ch25/ep255.md"
    grid = [
        [re.findall(r"= ([\d.]+)", cell) for cell in line.split("|")[2:-1]]
        for line in source.read_text(encoding="utf-8").splitlines()
        if re.match(r"^\| \d+ \|", line)
    ]
    return [[[F(value) for value in cell] for cell in row] for row in grid]


def midpoint(a, b):
    return (F(a) + F(b)) / 2


def main():
    table = table_weights()
    assert len(table) == 12 and all(len(row) == 8 for row in table)
    assert not any(table[8])
    assert sum(bool(cell) for row in table for cell in row[:7]) == 58
    for row in table:
        assert all(a <= b for a, b in pairwise(value for cell in row for value in cell))
    assert table[3][2] == [44]
    assert table[4][2:4] == [[68], [72]]
    assert table[5][6] == [100]
    assert [2 * F("37.8"), 3 * F("37.8")] == [F("75.6"), F("113.4")]
    cases = [
        (40, 48, 44, 0), (65, 72, 68, ".5"), ("27.3", 113, 68, "2.15"),
        (65, 75, 68, 2), (68, 75, 72, "-.5"), (28, 118, 72, 1),
    ]
    for left, right, printed, difference in cases:
        assert midpoint(left, right) - printed == F(difference)
    ea, es = F(205, 3), F(215, 3)
    assert (2 * ea, 2 * es) == (65 + es, ea + 75)
    assert (round(ea), round(es)) == (68, 72)
    formula_weights = [2 * 44 + 3 * 16, 2 * 68 + 3 * 16, 72 + 2 * 16]
    assert formula_weights == [136, 184, 104]
    volumes = [(44, 15), (136, 39), (68, "11.5"), (72, 13), (104, 22)]
    assert [f"{float(F(weight) / F(volume)):.4f}" for weight, volume in volumes] == [
        "2.9333", "3.4872", "5.9130", "5.5385", "4.7273"
    ]
    assert F(35 + 36 + 40 + 72, 4) == F("45.75")
    assert [midpoint(9, 14), midpoint(11, 16), midpoint(49, 109), midpoint(57, 115)] == [
        F("11.5"), F("13.5"), 79, 86
    ]
    chlorine = F("35.5")
    eb_chloride = 44 + 3 * chlorine
    es_chloride = 72 + 4 * chlorine
    assert (eb_chloride, es_chloride) == (F("150.5"), 214)
    assert f"{float(eb_chloride / 78):.4f}" == "1.9295"
    assert f"{float(es_chloride / 113):.4f}" == "1.8938"
    print("Section 25.5 printed table, interpolation, formulas and densities PASS")


if __name__ == "__main__":
    main()
