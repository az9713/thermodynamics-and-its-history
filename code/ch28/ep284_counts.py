"""Check the uniform, pruned and completion-weighted urn laws."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import comb, factorial


@cache
def completions(places, total):
    if total < 0:
        return 0
    if places == 0:
        return int(total == 0)
    return sum(completions(places - 1, total - digit) for digit in range(8))


def enumerate_urn(places, total):
    if places == 0:
        if total == 0:
            yield "", Fraction(1), Fraction(1)
        return
    choices = [digit for digit in range(8) if completions(places - 1, total - digit)]
    for digit in choices:
        remaining = total - digit
        weighted = Fraction(completions(places - 1, remaining), completions(places, total))
        for suffix, pruned_weight, completion_weight in enumerate_urn(places - 1, remaining):
            yield str(digit) + suffix, pruned_weight / len(choices), completion_weight * weighted


def main():
    count = comb(13, 6)
    assert count == completions(7, 7) == 1716
    rows, pruned = Counter(), Counter()
    for word, pruned_weight, completion_weight in enumerate_urn(7, 7):
        row = "".join(sorted(word))
        rows[row] += 1
        pruned[row] += pruned_weight
        assert completion_weight == Fraction(1, count)
    assert sum(rows.values()) == count and sum(pruned.values()) == 1
    assert [rows[key] for key in sorted(rows)] == [
        7, 42, 42, 42, 105, 210, 105, 105, 140, 420, 140, 105, 210, 42, 1,
    ]
    for row, multiplicity in rows.items():
        possible = factorial(7)
        for occupancy in Counter(row).values():
            possible //= factorial(occupancy)
        assert multiplicity == possible
    assert rows.most_common(1) == [("0001123", 420)]
    assert pruned.most_common(1) == [("0000016", Fraction(367213323, 2202927104))]
    assert pruned["0000007"] == Fraction(18725, 131072)
    print("All fifteen rows, both modes and the corrected conditional law: PASS")


if __name__ == "__main__":
    main()
