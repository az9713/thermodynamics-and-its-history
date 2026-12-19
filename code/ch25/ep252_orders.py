"""Recompute the episode's comparisons directly from its Markdown tables."""
from collections import Counter
from datetime import date
from decimal import Decimal as D
from itertools import pairwise, takewhile
from pathlib import Path
import re


episode = Path(__file__).resolve().parents[2] / "ch25" / "ep252.md"
lines = episode.read_text(encoding="utf-8").splitlines()


def table(prefix):
    start = next(index for index, line in enumerate(lines) if line.startswith(prefix))
    body = takewhile(lambda line: line.startswith("|"), lines[start + 2:])
    return [[cell.strip() for cell in line.strip("|").split("|")] for line in body]


def rank_cell(cell):
    names, number = cell.rsplit(" ", 1)
    return tuple(names.split(" & ")), int(number)


def rank_differences(grid):
    return [[second[1] - first[1] for first, second in pairwise(row)] for row in grid]


# Tables of 1865 and 1866, Chemical News pp. 83 and 113, respectively.
assert date(1866, 3, 1).weekday() == 3
assert date(1866, 3, 9).weekday() == date(1866, 3, 16).weekday() == 4
assert date(1866, 3, 14).weekday() == 2
assert date(1865, 8, 8).weekday() == 1 and date(1865, 8, 18).weekday() == 4
assert date(1864, 7, 30).weekday() == 5

grid66 = [[rank_cell(cell) for cell in row[1:]] for row in table("| Row | 1 | 2")]
grid65 = [row.copy() for row in grid66]
grid65[2][3] = rank_cell("Zn 25")
grid65[3][3] = rank_cell("Y 24")
grid65[2][5] = rank_cell("Bd 38")
last_column65 = ("Pt & Ir 50", "Tl 53", "Pb 54", "Th 56", "Hg 52", "Bi 55", "Os 51")
for row, cell in zip(grid65, last_column65, strict=True):
    row[-1] = rank_cell(cell)

expected_ordinals = list(range(1, 57))
for grid in (grid66, grid65):
    cells = [cell for row in grid for cell in row]
    assert sorted(rank for _, rank in cells) == expected_ordinals
    assert sum(len(names) for names, _ in cells) == 62
    assert sorted(rank for names, rank in cells if len(names) == 2) == [22, 33, 34, 35, 45, 50]

departures = {}
for year, grid in ((1866, grid66), (1865, grid65)):
    departures[year] = {
        rank: 7 * column + row
        for row, cells in enumerate(grid, start=1)
        for column, (_, rank) in enumerate(cells)
        if rank != 7 * column + row
    }

assert departures[1866] == {18: 19, 19: 18, 32: 33, 33: 32, 39: 40, 40: 39, 42: 43, 43: 42}
assert len(departures[1865]) == 15

differences66, differences65 = rank_differences(grid66), rank_differences(grid65)
published_counts = table("| Row | 1866 increments")
assert len(published_counts) == 7
for differences, column in ((differences66, 1), (differences65, 2)):
    assert differences == [
        [int(number) for number in row[column].split(", ")] for row in published_counts
    ]
    assert sum(map(len, differences)) == 49

assert Counter(difference for row in differences66 for difference in row) == {6: 6, 7: 37, 8: 6}
assert Counter(difference for row in differences65 for difference in row) == {
    2: 1, 5: 2, 6: 6, 7: 30, 8: 6, 9: 3, 10: 1,
}

families = {
    symbol: family
    for family, included in table("| Comparison set |")
    for symbol in included.split()
}
unscored = {"H", "Tl", "Hg"}
assert set(families) | unscored == {name for row in grid66 for names, _ in row for name in names}
assert not (set(families) & unscored)
tallies = Counter()
nonseven_matches = set()
for row in grid66:
    for (left, lower), (right, upper) in pairwise(row):
        words = set(left + right)
        if words & unscored:
            result = "unscored"
        else:
            left_families = {families[symbol] for symbol in left}
            right_families = {families[symbol] for symbol in right}
            result = "match" if left_families & right_families else "nonmatch"
        tallies[upper - lower == 7, result] += 1
        if result == "match" and upper - lower != 7:
            nonseven_matches.add((left, right, upper - lower))

assert tallies == {(True, "match"): 15, (True, "nonmatch"): 19, (True, "unscored"): 3,
                   (False, "match"): 2, (False, "nonmatch"): 10}
assert nonseven_matches == {(("Y",), ("Ce", "La"), 8), (("Si",), ("Ti",), 6)}
ranks66 = {name: rank for row in grid66 for names, rank in row for name in names}
nitrogen_ranks = [ranks66[symbol] for symbol in ("N", "P", "As", "Sb", "Bi")]
assert [upper - lower for lower, upper in pairwise(nitrogen_ranks)] == [7, 14, 14, 14]
assert [upper - lower - 1 for lower, upper in pairwise(nitrogen_ranks)] == [6, 13, 13, 13]
assert ranks66["Mn"] - ranks66["Cr"] == ranks66["Ni"] - ranks66["Fe"] == 1
assert ranks66["P"] < ranks66["In"] < ranks66["As"]
assert ranks66["As"] - 1 - ranks66["P"] == 13
print("Newlands 1866/1865: 37/30 rank sevens out of 49; family score 17 matched, 29 unmatched, 3 unscored.")

# Newlands 1863–64, later reprint by the author.
assert 7 + 4 * 39 == 163
assert (20 + D("68.5")) / 2 == D("44.25") != D("43.8")
assert (12 + 56) / 2 == 34 != D("32.6")
assert (28 + 118) / 2 == 73
assert D(28 + 73) / 2 - 50 == D("0.5")

# Meyer p. 137. Compare occupied weights, counting the Si–Sn span once.
meyer = [row[1:] for row in table("| Entry | 4-valent |")]
intervals = 0
rounded = {}
for column in zip(*meyer, strict=True):
    weight_rows = [(index, D(re.search(r" (\d+(?:\.\d+)?)", cell)[1]))
                   for index, cell in enumerate(column) if index % 2 == 0 and cell != "—"]
    for (first, lower), (last, upper) in pairwise(weight_rows):
        raw = upper - lower
        printed = column[first + 1].strip("()")
        if last - first == 4:
            span, half = printed.split("/2 = ")
            assert column[first + 3] == printed and raw == D(span) == 2 * D(half)
            assert lower + D(half) == upper - D(half) == D("73.05")
        elif " × " in printed:
            span, half = printed.split(" = 2 × ")
            assert raw == D(span) == 2 * D(half)
        else:
            expected = D(printed)
            assert raw.quantize(expected) == expected
            if raw != expected:
                rounded[raw] = expected
        intervals += 1

assert intervals == 22
assert rounded == {D("46.73"): D("46.7"), D("46.27"): D("46.3"), D("46.83"): D("46.8")}
print("Meyer 1864: all 22 distinct differences or divided intervals reproduce at printed precision.")

# Odling pp. 643–645. Preserve both symbols printed as Pt on p. 643.
odling_grid = [row[1:] for row in table("| Odling p. 643 |")]
odling_columns = [
    [(symbol, D(weight)) for symbol, weight in (cell.split() for cell in column if cell not in {"—", "„"})]
    for column in zip(*odling_grid, strict=True)
]
inversions = [[(low, high) for (low, first), (high, second) in pairwise(column) if second < first]
              for column in odling_columns]
assert inversions == [[], [], [], [("U", "Sn"), ("Te", "I"), ("Ta", "V")], [("Os", "Au")]]
assert sorted(weight for column in odling_columns for name, weight in column if name == "Pt") == [D("106.5"), 197]
odling = {symbol: weight for column in odling_columns for symbol, weight in column}
expected_variants = {
    (644, "Au", D("296.5")), (644, "Sn", D("118.5")),
    (644, "Se", D("80")), (645, "Se", D("80")),
}
observed_variants = set()
assert odling_grid[8][2] == "„" and odling_grid[8][1] == "Si 28" and odling_grid[8][3] == "Sn 118"

bad_subtractions = {}
for prefix, count, page in (("| Pair on p. 644, upper", 18, 644),
                            ("| Pair on p. 644, lower", 17, 644),
                            ("| Pair on p. 645", 10, 645)):
    entries = table(prefix)
    assert len(entries) == count
    for pair, subtraction, difference, *extra in entries:
        heavy, light = pair.split(" − ")
        upper, lower = map(D, subtraction.split(" − "))
        recomputed = upper - lower
        assert recomputed == D(extra[0] if extra else difference)
        if recomputed != D(difference):
            bad_subtractions[pair] = recomputed
        for symbol, value in ((heavy, upper), (light, lower)):
            if symbol == "Pd":
                assert value == D("106.5")
            elif value != odling[symbol]:
                observed_variants.add((page, symbol, value))
    if count == 18:
        printed_differences = [D(entry[2]) for entry in entries]
        assert min(printed_differences) == D("84.5") and max(printed_differences) == 97

assert bad_subtractions == {"Au − Ag": D("188.5"), "W − V": D("47")}
assert observed_variants == expected_variants
assert odling["Au"] - odling["Ag"] == D("88.5")
assert odling["Pb"] - odling["Sn"] == 89 and odling["Sn"] - odling["Si"] == 90
assert odling["Te"] - odling["Se"] == D("49.5") and odling["Se"] - odling["S"] == D("47.5")
assert odling["Mo"] - odling["Se"] == D("16.5")
iodine, bromine, chlorine = (odling[name] for name in ("I", "Br", "Cl"))
assert iodine - chlorine == (iodine - bromine) + (bromine - chlorine) == D("91.5")
assert (iodine - bromine) - (bromine - chlorine) == D("2.5")
assert (iodine + chlorine) / 2 == D("81.25")
assert (iodine + chlorine) / 2 - bromine == D("1.25")
print("Odling 1864: 45 differences checked; two printed arithmetic discrepancies preserved.")
print("PASS")
