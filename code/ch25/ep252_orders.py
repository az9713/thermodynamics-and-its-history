"""Recompute every number of section 25.2 from the tables of ch25/ep252.md. Writes no file.

Chance test: null model = the family labels of the 56 numbered places are assigned to the
numbers 1..56 at random (all assignments equally likely; a shared place is one unit).
Means are exact fractions. Tail chances are exact counts where stated; for the wide and
narrow family lists they are a sample with a fixed seed.
"""
from collections import Counter
from datetime import date
from decimal import Decimal as D
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, pairwise, permutations, takewhile
from math import comb
from pathlib import Path
import random
import re

SEED, TRIALS = 2501, 100_000
text = (Path(__file__).resolve().parents[2] / "ch25" / "ep252.md").read_text(encoding="utf-8")
body = text.split("<!--")[0]
lines = body.splitlines()


def table(prefix):
    starts = [i for i, line in enumerate(lines) if line.startswith(prefix)]
    assert len(starts) == 1, (prefix, starts)
    rows = takewhile(lambda line: line.startswith("|"), lines[starts[0] + 2:])
    return [[cell.strip() for cell in line.strip("|").split("|")] for line in rows]


def said(*phrases):
    for phrase in phrases:
        assert phrase in body, phrase


# ---- dates, lives, early arithmetic ----
assert date(1863, 2, 7).weekday() == 5 and date(1866, 3, 1).weekday() == 3
assert date(1864, 7, 30).weekday() == 5 and date(1864, 8, 20).weekday() == 5
assert date(1866, 3, 9).weekday() == date(1866, 3, 16).weekday() == 4
assert date(1866, 3, 1).year - date(1863, 2, 7).year == 3
assert (1864 - 1863) * 12 + 7 - 2 == 17 and 1893 - 1868 == 25
assert [7 + 39, 7 + 2 * 39, 7 + 3 * 39, 7 + 4 * 39, 7 + 5 * 39] == [2 * 23, 85, 124, 163, 202]
assert 2 * 7 + 3 * 39 == 131 and 133 - 124 == 9
assert F(28 + 118, 2) == 73 and F(28 + 73, 2) - 50 == F(1, 2)
assert (D("80") - D("35.5"), 127 - 80) == (D("44.5"), 47)

# ---- the grid of 1866 and the grid of 1865 ----
left, right = table("| Row | Col. 1 |"), table("| Row | Col. 5 |")
grid = []
for a, b in zip(left, right, strict=True):
    row = []
    for cell in a[1:] + b[1:]:
        names, number = cell.rsplit(" ", 1)
        row.append((tuple(names.split(" & ")), int(number)))
    grid.append(row)
# a cell is (symbols, number, row index, column index)
c66 = [(n, k, i, j) for i, row in enumerate(grid) for j, (n, k) in enumerate(row)]
last = (("Pt Ir", 50), ("Tl", 53), ("Pb", 54), ("Th", 56), ("Hg", 52), ("Bi", 55), ("Os", 51))
c65 = []
for n, k, i, j in c66:
    if j == 7:
        n, k = tuple(last[i][0].split()), last[i][1]
    k = {("Zn",): 25, ("Y",): 24}.get(n, k)
    c65.append((n, k, i, j))
for cells in (c66, c65):
    assert sorted(c[1] for c in cells) == list(range(1, 57))
    assert sum(len(c[0]) for c in cells) == 62
    assert sorted(c[1] for c in cells if len(c[0]) == 2) == [22, 33, 34, 35, 45, 50]
assert [c[0][0] for c in c66 if c[2] == 0 and c[0][0] in "F Cl Br I"] == ["F", "Cl", "Br", "I"]


def undisturbed(i, j):
    return 7 * j + i + 1


def displacement(cells):
    return {(i, j): k - undisturbed(i, j) for _, k, i, j in cells}


printed = table("| Row | 1866 increments")
sevens = {}
for cells, column, year in ((c66, 1, 1866), (c65, 2, 1865)):
    at = {(i, j): k for _, k, i, j in cells}
    d = displacement(cells)
    steps = [[at[i, j + 1] - at[i, j] for j in range(7)] for i in range(7)]
    assert steps == [[int(x) for x in row[column].split(",")] for row in printed]
    assert all(steps[i][j] == 7 + d[i, j + 1] - d[i, j] for i in range(7) for j in range(7))
    sevens[year] = Counter(x for row in steps for x in row)
assert sevens[1866] == {7: 37, 6: 6, 8: 6}
assert sevens[1865] == {7: 30, 2: 1, 5: 2, 6: 6, 8: 6, 9: 3, 10: 1}
moved66 = {key: v for key, v in displacement(c66).items() if v}
moved65 = {key: v for key, v in displacement(c65).items() if v}
assert len(moved66) == 8 and set(map(abs, moved66.values())) == {1} and len(moved65) == 15
name65 = {(i, j): n[0] for n, _, i, j in c65}
assert {name65[key]: v for key, v in moved65.items() if key not in moved66} == {
    "Zn": 1, "Y": -1, "Tl": 2, "Pb": 2, "Th": 3, "Hg": -2, "Os": -5}
touches = Counter((i, s) for i, j in moved66 for s in (j - 1, j) if 0 <= s < 7)
assert sum(touches.values()) == 16 and Counter(touches.values()) == {1: 12, 2: 2}
assert {key for key, v in touches.items() if v == 2} == {(3, 4), (4, 4)} and 49 - 12 == 37
# the proposition, on every exchange of two consecutive numbers in the undisturbed grid
for a in range(1, 56):
    swap = {a: a + 1, a + 1: a}
    changed = [(swap.get(undisturbed(i, j + 1), undisturbed(i, j + 1))
                - swap.get(undisturbed(i, j), undisturbed(i, j))) - 7
               for i in range(7) for j in range(7)]
    assert sum(map(bool, changed)) <= 4 and set(changed) <= {-1, 0, 1}
    if a == 7:  # the problem of the closing comment
        assert sorted(x for x in changed if x) == [-1, -1, 1]

# ---- families ----
set_rows = table("| Comparison set |")
wide = [set(row[1].split()) for row in set_rows]
narrow = wide[:7]
meyer = [set(s.split()) for s in ("C Si Sn Pb", "N P As Sb Bi", "O S Se Te", "F Cl Br I",
                                   "Li Na K Rb Cs Tl", "G Mg Ca Sr Ba")]
meyer_sure = meyer[:4] + [meyer[4] - {"Tl"}, meyer[5] - {"G"}]
everything = {s for c in c66 for s in c[0]}
assert everything - set().union(*wide) == {"H", "Tl", "Hg"}


def labels(families, names):
    return frozenset(f for f, members in enumerate(families) if members & set(names))


def same_pairs(families, cells):
    lab = [labels(families, c[0]) for c in cells]
    return [(a, b) for a, b in combinations(range(len(cells)), 2) if lab[a] & lab[b]]


def count(families, cells, m=7):
    return sum((cells[a][1] - cells[b][1]) % m == 0 for a, b in same_pairs(families, cells))


def by_row(families, cells):
    return sum(cells[a][2] == cells[b][2] for a, b in same_pairs(families, cells))


def chance(cells, m=7):
    sizes = Counter(c[1] % m for c in cells)
    return F(sum(comb(n, 2) for n in sizes.values()), comb(len(cells), 2))


def mean(families, cells, m=7):
    return chance(cells, m) * len(same_pairs(families, cells))


assert chance(c66) == F(7, 55) == F(7 * comb(8, 2), comb(56, 2)) == F(196, 1540)
for row, members in zip(set_rows, wide, strict=True):
    got = [len(same_pairs([members], c66)), count([members], c66), by_row([members], c66)]
    assert got == [int(x) for x in row[2:]], (row[0], got)
for row, families in zip(table("| Family list | $n"), (meyer, narrow, wide), strict=True):
    got = [len(same_pairs(families, c66)), count(families, c66), by_row(families, c66)]
    assert got == [int(x) for x in row[1:4]] and f"{float(mean(families, c66)):.2f}" == row[4], (row, got)
    print(row[0], "pairs/number/row", got, "mean", mean(families, c66), "1865", count(families, c65))
assert [count(f, c65) for f in (meyer, narrow, wide)] == [39, 48, 52]
# only zinc and yttrium change number from 1865 to 1866; zinc alone moves the count
n65, n66 = ({s: c[1] for c in cells for s in c[0]} for cells in (c65, c66))
assert {s: (n65[s], n66[s]) for s in n66 if n65[s] != n66[s]} == {"Zn": (25, 24), "Y": (24, 25)}
zinc = [(n, {("Zn",): 24}.get(n, k), i, j) for n, k, i, j in c65]
assert [count(f, zinc) for f in (meyer, narrow, wide)] == [39, 54, 58]
assert {n66[s] % 7 for s in "G Mg Ca Zn Sr Cd Ba".split()} == {3}
assert sum((n65["Zn"] - n65[s]) % 7 == 0 for s in "G Mg Ca Sr Cd Ba".split()) == 0
assert [by_row(f, c66) - count(f, c66) for f in (meyer, narrow, wide)] == [9, 15, 17]
assert f"{58 / float(mean(wide, c66)):.1f}" == "4.3" and f"{54 / float(mean(narrow, c66)):.1f}" == "6.0"

for row in table("| $m$ |"):
    m = int(row[0])
    got = [str(count(wide, c66, m)), f"{float(mean(wide, c66, m)):.2f}",
           str(count(narrow, c66, m)), f"{float(mean(narrow, c66, m)):.2f}"]
    assert got == row[1:], (m, got)
    if m not in (7, 14):
        assert count(wide, c66, m) < mean(wide, c66, m) and count(narrow, c66, m) < mean(narrow, c66, m)
assert [int(row[0]) for row in table("| $m$ |")] == list(range(2, 15))


# ---- exact distribution of S under the null model ----
def distribution(families, cells, m=7):
    """Exact chances of S. A state lists, per remainder class, (numbers free, two-label places put there)."""
    lab = [labels(families, c[0]) for c in cells]
    multi = [x for x in lab if len(x) > 1]
    sizes = Counter(next(iter(x)) for x in lab if len(x) == 1)

    @lru_cache(None)
    def place(classes, family, n):
        """All ways to put n one-label places of `family` into the classes."""
        if not classes:
            return {((), 0): 1} if n == 0 else {}
        (free, flags), out = classes[0], Counter()
        here = sum(1 for t, x in enumerate(multi) if flags >> t & 1 and family in x)
        for x in range(min(free, n) + 1):
            for (tail_, s), w in place(classes[1:], family, n - x).items():
                out[((free - x, flags),) + tail_, s + comb(x, 2) + x * here] += w * comb(free, x)
        return out

    start = tuple(sorted((n, 0) for n in Counter(c[1] % m for c in cells).values()))
    state = Counter({(start, 0): 1})
    for t, x in enumerate(multi):
        new = Counter()
        for (classes, s), w in state.items():
            for j, (free, flags) in enumerate(classes):
                if free:
                    add = sum(1 for u in range(t) if flags >> u & 1 and multi[u] & x)
                    moved = list(classes)
                    moved[j] = (free - 1, flags | 1 << t)
                    new[tuple(sorted(moved)), s + add] += w * free
        state = new
    for family, n in sizes.items():
        new = Counter()
        for (classes, s), w in state.items():
            for (rest, ds), w2 in place(classes, family, n).items():
                new[tuple(sorted(rest)), s + ds] += w * w2
        state = new
    total = sum(state.values())
    out = Counter()
    for (_, s), w in state.items():
        out[s] += F(w, total)
    return out


def tail(dist, observed):
    return sum(p for s, p in dist.items() if s >= observed)


def one_figure(x):
    mantissa, exponent = f"{float(x):.0e}".split("e")
    return int(mantissa), int(exponent)


full = distribution(meyer, c66)
assert sum(s * p for s, p in full.items()) == mean(meyer, c66)
p_meyer = tail(full, 39)
assert f"{float(p_meyer):.1e}" == "4.0e-13" and f"{float(13 * p_meyer):.0e}" == "5e-12"
assert (len(same_pairs(meyer_sure, c66)), count(meyer_sure, c66)) == (44, 35)
p_sure = tail(distribution(meyer_sure, c66), 35)
assert f"{float(p_sure):.1e}" == "2.0e-13"
said(r"$4.0\times10^{-13}$", r"$2.0\times10^{-13}$")
print(f"exact tail, Meyer: {float(p_meyer):.2e}; without the queried entries: {float(p_sure):.2e}")

# check of the exact counter against enumeration on a small case
small = [(("x",), k, 0, 0) for k in range(1, 5)] + [(("y",), k, 0, 0) for k in range(5, 8)]
brute = Counter()
for chosen in combinations(range(1, 8), 4):
    others = [k for k in range(1, 8) if k not in chosen]
    brute[sum((a - b) % 3 == 0 for group in (chosen, others) for a, b in combinations(group, 2))] += F(1, 35)
assert distribution([{"x"}, {"y"}], small, 3) == brute
two = [(("x", "y"), 1, 0, 0), (("x",), 2, 0, 0), (("y",), 3, 0, 0), (("y",), 4, 0, 0)]
brute = Counter()
for order in permutations(range(1, 5)):
    brute[sum((order[a] - order[b]) % 2 == 0 for a, b in same_pairs([{"x"}, {"y"}], two))] += F(1, 24)
assert distribution([{"x"}, {"y"}], two, 2) == brute

# ---- sampled tails for the wide and the narrow list ----
for label, families, observed, largest in (("wide", wide, 58, 32), ("narrow", narrow, 54, 27)):
    pairs = same_pairs(families, c66)
    classes = [c[1] % 7 for c in c66]
    rng = random.Random(SEED)
    top = hits = 0
    for _ in range(TRIALS):
        rng.shuffle(classes)
        s = sum(classes[a] == classes[b] for a, b in pairs)
        top = max(top, s)
        hits += s >= observed
    assert hits == 0 and top == largest, (label, hits, top)
    print(f"{label}: seed {SEED}, {TRIALS} assignments, largest S {top}, reached {observed}: {hits}")
assert 2.9e-5 < 1 - 0.05 ** (1 / TRIALS) < 3.1e-5
said("100,000 random assignments", "32 and 27", r"$3\times10^{-5}$")

# ---- the two halves, exact ----
halves = table("| List | Numbers 1–28")
for row, families in zip(halves, (meyer, narrow, wide), strict=True):
    for (lo, hi), (cell, shown) in zip(((1, 28), (29, 56)), ((row[1], row[2]), (row[3], row[4]))):
        part = [c for c in c66 if lo <= c[1] <= hi]
        assert set(Counter(c[1] % 7 for c in part).values()) == {4} and chance(part) == F(1, 9)
        s, n = count(families, part), len(same_pairs(families, part))
        assert cell == f"{s} of {n} ({n / 9:.2f})", (row[0], cell, s, n)
        d = distribution(families, part)
        assert sum(k * v for k, v in d.items()) == mean(families, part)
        p = tail(d, s)
        if "times" in shown:
            a, b = re.match(r"\$(\d)\\times10\^\{(-?\d+)\}\$", shown).groups()
            assert one_figure(p) == (int(a), int(b)), (shown, float(p))
        else:
            assert f"{float(p):.{len(shown.split('.')[1])}f}" == shown, (shown, float(p))
        print(f"{row[0]} {lo}-{hi}: {s}/{n}, tail {p} = {float(p):.3g}")
assert round(100 * 18 / 28) == 64 and round(100 * 9 / 32) == 28

# ---- pairs with one member on each side of the cut at 28 ----
for row, families in zip(table("| List | Pairs across the cut"), (meyer, narrow, wide), strict=True):
    across = [(a, b) for a, b in same_pairs(families, c66) if (c66[a][1] <= 28) != (c66[b][1] <= 28)]
    hit = sum((c66[a][1] - c66[b][1]) % 7 == 0 for a, b in across)
    assert [len(across), hit] == [int(x) for x in row[1:]], (row[0], len(across), hit)
assert round(100 * 31 / 46) == 67 and 2 * 31 > 58

# ---- one added element ----
for a, b in ((3, 17), (20, 41)):
    for r in range(1, 58):
        a2, b2 = a + (a >= r), b + (b >= r)
        assert b2 - a2 == b - a + (a < r <= b)
trials = [count(wide, [(n, k + (k >= r), i, j) for n, k, i, j in c66]) for r in range(1, 58)]
assert (min(trials), max(trials)) == (31, 58)
said("from 31 to 58")

# ---- the list of August 1864 against 1866 ----
aug = dict(N=6, P=13, As=26, Sb=40, Bi=54, O=7, S=14, Se=27, Te=42, Os=50, F=8, Cl=15, Br=28,
           I=41, Na=9, K=16, Rb=29, Cs=43, Tl=52, Mg=10, Ca=17, Sr=30, Ba=44, Pb=53)
now = {s: c[1] for c in c66 for s in c[0]}
assert all(now[s] == k + (k >= 26) for s, k in aug.items())
assert sum(k >= 26 for k in aug.values()) == 14 and sum(k < 26 for k in aug.values()) == 10
assert [aug[s] for s in "N P As Sb Bi".split()] == [6, 13, 26, 40, 54]
assert [b - a for a, b in pairwise([6, 13, 26, 40, 54])] == [7, 13, 14, 14]
assert now["In"] == 26
assert [now[s] for s in ("Cr", "Mn", "Fe", "Zn")] == [19, 20, 21, 24] and now["Co"] == 22

# ---- Odling ----
odling_rows = [row[1:] for row in table("| Row | Column 1 |")]
columns = [[(c.split()[0], D(c.split()[1])) for c in column if c not in ("—", "„")]
           for column in zip(*odling_rows, strict=True)]
falls = [[(a, b) for (a, x), (b, y) in pairwise(column) if y < x] for column in columns]
assert falls == [[], [], [], [("U", "Sn"), ("Te", "I"), ("Ta", "V")], [("Os", "Au")]]
weight = {s: w for column in columns for s, w in column}
means = {}
for prefix, size, label in (("| Pair | Subtraction | Printed | Recomputed |", 18, "first"),
                            ("| Pair | Subtraction | Printed | Recomputed | “or”", 17, "second"),
                            ("| Pair | Subtraction | Difference |", 10, "third")):
    starts = [i for i, line in enumerate(lines) if line.startswith(prefix)]
    if label == "first":
        starts = [i for i in starts if "“or”" not in lines[i]]
    rows = [[c.strip() for c in line.strip("|").split("|")]
            for line in takewhile(lambda x: x.startswith("|"), lines[starts[0] + 2:])]
    assert len(rows) == size
    wrong = {}
    for pair, subtraction, difference, *extra in rows:
        upper, lower = map(D, subtraction.split(" − "))
        recomputed = D(extra[0]) if extra else D(difference)
        assert upper - lower == recomputed, (pair, upper - lower, recomputed)
        if recomputed != D(difference):
            wrong[pair] = recomputed
    values = [D(row[2]) for row in rows]
    means[label] = (min(values), max(values), sum(values) / size)
    assert wrong == {"first": {"Au − Ag": D("188.5")}, "second": {"W − V": D(47)}, "third": {}}[label]
assert means["first"][:2] == (D("84.5"), D(97)) and f"{means['first'][2]:.1f}" == "90.3"
assert means["second"][:2] == (D("39.5"), D("49.5")) and f"{means['second'][2]:.1f}" == "45.8"
assert means["third"][:2] == (D(15), D(17)) and f"{means['third'][2]:.1f}" == "16.1"
assert weight["Au"] - weight["Ag"] == D("88.5")
assert (weight["Pb"] - weight["Sn"], weight["Sn"] - weight["Si"]) == (89, 90)
i, br, cl = weight["I"], weight["Br"], weight["Cl"]
assert i - cl == (i - br) + (br - cl) == D("91.5") and (i - br) - (br - cl) == D("2.5")
assert (i + cl) / 2 == D("81.25") and (i + cl) / 2 - br == D("1.25")
print("Odling differences (min, max, mean):", {k: tuple(map(float, v)) for k, v in means.items()})

# ---- Meyer ----
first = table("| Entry | 4-valent")
second = table("| Entry | 1-valent")
meyer_table = [a[1:] + b[1:] for a, b in zip(first, second, strict=True)]
weights = [[re.search(r" (\d+(?:\.\d+)?)", c)[1] if c != "—" else None for c in row]
           for row in meyer_table[0::2]]
assert sum(w is not None for row in weights for w in row) == 28
sequence = [D(w) for row in weights for w in row if w is not None]
assert [(a, b) for a, b in pairwise(sequence) if b < a] == [(D("128.3"), D("126.8")), (D("208.0"), D("204"))]
compared, rounded = 0, {}
for col in zip(*meyer_table, strict=True):
    have = [(r, D(re.search(r" (\d+(?:\.\d+)?)", c)[1])) for r, c in enumerate(col) if r % 2 == 0 and c != "—"]
    for (r1, low), (r2, high) in pairwise(have):
        raw, shown = high - low, col[r1 + 1].strip("()")
        if r2 - r1 == 4:
            assert shown == "89.1/2 = 44.55" == col[r1 + 3] and raw == D("89.1")
            assert low + D("44.55") == high - D("44.55") == D("73.05")
        elif "×" in shown:
            span, half = shown.split(" = 2 × ")
            assert raw == D(span) == 2 * D(half)
        else:
            assert raw.quantize(D(shown)) == D(shown)
            if raw != D(shown):
                rounded[raw] = D(shown)
        compared += 1
assert compared == 22
assert rounded == {D("46.73"): D("46.7"), D("46.27"): D("46.3"), D("46.83"): D("46.8")}
# the sheet of 1868: element entries by column of the print (the struck-out Al is not counted)
sheet = ["Cr", "Mn Ru Pt", "Al Fe Rh Ir", "Co Pd Os", "Ni", "Cu Ag Au", "Zn Cd Hg", "C Si Sn Pb",
         "N P As Sb Bi", "O S Se Te", "F Cl Br J", "Li Na K Rb Cs Tl", "Be Mg Ca Sr Ba", "Ti Zr Ta", "Mo Vd W"]
assert sum(len(c.split()) for c in sheet) == len({s for c in sheet for s in c.split()}) == 52
said("52 element entries")
print("PASS")
