"""Check the uniform, pruned and completion-weighted urn laws."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import comb, factorial, log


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


def check_means_and_resampling():
    total = comb(13, 6)
    means = []
    for j in range(8):
        first = Fraction(comb(7 - j + 5, 5), total)          # P(first place = j)
        direct = Fraction(completions(6, 7 - j), total)
        assert first == direct
        means.append(7 * first)
    assert sum(means) == 7 and sum(j * w for j, w in enumerate(means)) == 7
    print("mean occupations", [f"{w} = {float(w):.4f}" for w in means])
    for n in (7, 70, 700, 7000):
        ratios = []
        for j in range(4):
            prod = Fraction(n - 1, 2 * n - 1)
            for i in range(j):
                prod *= Fraction(n - i, 2 * n - 2 - i)
            assert prod == Fraction(comb(n - j + n - 2, n - 2), comb(2 * n - 1, n - 1))
            ratios.append(float(prod))
        print("n = lambda =", n, [round(r, 5) for r in ratios])
    # Meyer's problem: chance that a sample of 100 repeats the source composition
    for heads in (50, 90, 99, 100):
        f = Fraction(heads, 100)
        chance = comb(100, heads) * f**heads * (1 - f)**(100 - heads)
        print("composition", heads, "chance", f"{float(chance):.4f}")
        assert abs(float(chance) - {50: 0.0796, 90: 0.1319, 99: 0.3697, 100: 1.0}[heads]) < 5e-5
    # maximum of the product without powers on indices 0..p with mean index 1
    for p, printed in ((7, 0.6456), (100, 0.9483), (10**4, 0.9990)):
        low, high = 1e-9, 1e9
        for _ in range(100):
            t = (low * high) ** 0.5
            if sum((i - 1) / (1 + t * i) for i in range(p + 1)) > 0:
                low = t
            else:
                high = t
        first = 1 / sum(1 / (1 + t * i) for i in range(p + 1))
        assert abs(first - printed) < 5e-5
        if p >= 8:
            t0 = p - 2 * (1 + log(p))
            assert t0 >= 1 and first >= (1 + t0) / (p + 1)
        print("p =", p, "share at zero energy", f"{first:.4f}")


def main():
    check_means_and_resampling()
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
    for number, row in enumerate(sorted(rows), 1):
        print(f"{number:2d} {row} {rows[row]:4d} equal {rows[row] / count:.5f} pruned {pruned[row]} = {float(pruned[row]):.5f}")
    print("All fifteen rows, both modes and the corrected conditional law: PASS")


if __name__ == "__main__":
    main()
