"""Compute every number of section 25.4. Writes no file; ends with PASS."""

from fractions import Fraction as F
from itertools import combinations, pairwise, permutations
from math import factorial
from pathlib import Path
import re


def cells(text):
    """'Sym weight [?]' items, comma separated -> (symbol, Fraction, queried)."""
    out = []
    for item in text.split(","):
        symbol, weight = item.split()
        queried = "?" in item
        out.append((symbol.strip("?") or "?", F(weight.strip("?")), queried))
    return out


# German abstract, Z. Chem. 12 (1869) p. 405: the six vertical series, top to bottom.
# A bare "?" is a place without symbol; Ni=Co is one cell with two symbols.
GERMAN = [
    cells("H 1, Li 7"),
    cells("Be 9.4, B 11, C 12, N 14, O 16, F 19, Na 23"),
    cells("Mg 24, Al 27.4, Si 28, P 31, S 32, Cl 35.5, K 39, Ca 40, ? 45, ?Er 56, ?Yt 60, ?In 75.6"),
    cells("Ti 50, V 51, Cr 52, Mn 55, Fe 56, Ni=Co 59, Cu 63.4, Zn 65.2, ? 68, ? 70, As 75, "
          "Se 79.4, Br 80, Rb 85.4, Sr 87.6, Ce 92, La 94, Di 95, Th 118?"),
    cells("Zr 90, Nb 94, Mo 96, Rh 104.4, Ru 104.4, Pd 106.6, Ag 108, Cd 112, Ur 116, Sn 118, "
          "Sb 122, Te 128?, J 127, Cs 133, Ba 137"),
    cells("? 180, Ta 182, W 186, Pt 197.4, Ir 198, Os 199, Hg 200, Au 197?, Bi 210?, Tl 204, Pb 207"),
]

# The same table read across: the 19 printed lines, weights only, left to right.
LINES = ("50 90 180|51 94 182|52 96 186|55 104.4 197.4|56 104.4 198|59 106.6 199|"
         "1 63.4 108 200|9.4 24 65.2 112|11 27.4 68 116 197|12 28 70 118|14 31 75 122 210|"
         "16 32 79.4 128|19 35.5 80 127|7 23 39 85.4 133 204|40 87.6 137 207|45 92|56 94|"
         "60 95|75.6 118")


# Meyer 1870, K68 p. 11: columns I to IX; rows are the natural families.
MEYER = {
    "I": "Li 7.01, Be 9.3?",
    "II": "B 11.0, C 11.97, N 14.01, O 15.96, F 19.1, Na 22.99, Mg 23.9",
    "III": "Al 27.3, Si 28, P 30.9, S 31.98, Cl 35.38, K 39.04, Ca 39.9",
    "IV": "Ti 48, V 51.2, Cr 52.4, Mn 54.8, Fe 55.9, Co=Ni 58.6, Cu 63.3, Zn 64.9",
    "V": "As 74.9, Se 78, Br 79.75, Rb 85.2, Sr 87.0",
    "VI": "Zr 89.7, Nb 93.7, Mo 95.6, Ru 103.5, Rh 104.1, Pd 106.2, Ag 107.66, Cd 111.6",
    "VII": "In 113.4?, Sn 117.8, Sb 122.1, Te 128?, J 126.5, Cs 132.7, Ba 136.8",
    "VIII": "Ta 182.2, W 183.5, Os 198.6?, Ir 196.7, Pt 196.7, Au 196.2, Hg 199.8",
    "IX": "Tl 202.7, Pb 206.4, Bi 207.5",
}


def inversions(column):
    return [(a, b) for a, b in combinations(column, 2) if a[1] > b[1]]


def descents(column):
    return [(a, b) for a, b in pairwise(column) if a[1] > b[1]]


def half_unit(text):
    """Half a unit of the last printed place."""
    places = len(text.split(".")[1]) if "." in text else 0
    return F(1, 2 * 10**places)


def bounds(numerator, denominator):
    """Quotient bounds when only the denominator is a rounded reading."""
    h = half_unit(denominator)
    return numerator / (F(denominator) + h), numerator / (F(denominator) - h)


def check_order():
    # proposition: no inversion <=> no adjacent descent, on all short lists
    for n in range(1, 5):
        for code in range(4**n):
            w = [("x", F(code // 4**i % 4), False) for i in range(n)]
            assert bool(inversions(w)) == bool(descents(w))
    example = [("a", F(2), 0), ("b", F(3), 0), ("c", F(1), 0)]
    assert len(inversions(example)) == 2 and len(descents(example)) == 1

    occupied = [c for col in GERMAN for c in col]
    anonymous = [c for c in occupied if c[0] == "?"]
    assert [len(col) for col in GERMAN] == [2, 7, 12, 19, 15, 11]
    assert len(occupied) == 66 and [c[1] for c in anonymous] == [45, 68, 70, 180]
    assert len(occupied) - len(anonymous) == 62
    assert sum(c[0].count("=") + 1 for c in occupied if c[0] != "?") == 63

    pairs = [p for col in GERMAN for p in inversions(col)]
    names = {(a[0], b[0]): a[1] - b[1] for a, b in pairs}
    assert names == {
        ("Te", "J"): 1, ("Pt", "Au"): F("0.4"), ("Ir", "Au"): 1, ("Os", "Au"): 2,
        ("Hg", "Au"): 3, ("Bi", "Tl"): 6, ("Bi", "Pb"): 3,
    }
    adjacent = [p for col in GERMAN for p in descents(col)]
    assert [(a[0], b[0]) for a, b in adjacent] == [("Te", "J"), ("Hg", "Au"), ("Bi", "Tl")]
    assert all(a[2] or b[2] for a, b in pairs)
    queried_weights = {"Te", "Au", "Bi", "Th"}
    assert {c[0] for c in occupied if c[2] and c[0] in queried_weights} == queried_weights
    assert {s for p in pairs for s in (p[0][0], p[1][0]) if s in queried_weights} == {"Te", "Au", "Bi"}

    lines = [[F(x) for x in line.split()] for line in LINES.split("|")]
    assert len(lines) == 19 and all(a < b for line in lines for a, b in pairwise(line))
    assert sorted(x for line in lines for x in line) == sorted(c[1] for c in occupied)

    # K, Rb, Cs
    assert F("85.4") - 39 == F("46.4") and 133 - F("85.4") == F("47.6")
    assert F("47.6") - F("46.4") == F("1.2") and f"{float(47 / F('1.2')):.0f}" == "39"
    assert [127 - 126, 127 - 123] == [1, 4]
    print("German form: 66 cells, 63 symbols, 7 inversions, 3 adjacent descents")


def check_meyer():
    table = {k: cells(v) for k, v in MEYER.items()}
    count_cells = sum(len(v) for v in table.values())
    count_symbols = sum(c[0].count("=") + 1 for v in table.values() for c in v)
    assert (count_cells, count_symbols) == (54, 55) and count_symbols + 1 == 56

    pairs = [(a[0], b[0]) for col in table.values() for a, b in inversions(col)]
    assert sorted(pairs) == sorted(
        [("Te", "J"), ("Os", "Ir"), ("Os", "Pt"), ("Os", "Au"), ("Ir", "Au"), ("Pt", "Au")])

    # the abstract's three inversions at Au and Bi, with Meyer's weights
    by = {s: v for col in table.values() for s, v, _ in col}
    assert by["Hg"] > by["Au"] and by["Bi"] > by["Tl"] and by["Bi"] > by["Pb"]
    german = {(a[0], b[0]) for col in GERMAN for a, b in inversions(col)}
    assert german - set(pairs) == {("Hg", "Au"), ("Bi", "Tl"), ("Bi", "Pb"), ("Pt", "Au"), ("Ir", "Au"), ("Os", "Au")} - set(pairs)
    assert german - set(pairs) == {("Hg", "Au"), ("Bi", "Tl"), ("Bi", "Pb")}
    assert set(pairs) - german == {("Os", "Ir"), ("Os", "Pt")}
    # vacant places marked by a dash in the print, per column I..IX
    dashes = [1, 0, 0, 1, 2, 1, 0, 2, 4]
    assert sum(dashes) == 11

    w = {}
    for col in table.values():
        for symbol, weight, _ in col:
            for s in symbol.split("="):
                w[s] = weight

    def diff(pairs_text):
        out = {}
        for p in pairs_text.split():
            low, high = p.split("-")
            out[p] = w[high] - w[low]
        return out

    short = diff("Li-Na Be-Mg B-Al C-Si N-P O-S F-Cl Na-K Mg-Ca")
    assert [float(x) for x in short.values()] == [15.98, 14.6, 16.3, 16.03, 16.89, 16.02, 16.28, 16.05, 16.0]
    middle_a = diff("P-As S-Se Cl-Br K-Rb Ca-Sr")
    assert [float(x) for x in middle_a.values()] == [44.0, 46.02, 44.37, 46.16, 47.1]
    middle_b = diff("Ti-Zr V-Nb Cr-Mo Mn-Ru Fe-Rh Ni-Pd Cu-Ag Zn-Cd")
    assert [float(x) for x in middle_b.values()] == [41.7, 42.5, 43.2, 48.7, 48.2, 47.6, 44.36, 46.7]
    middle_c = diff("As-Sb Se-Te Br-J Rb-Cs Sr-Ba")
    assert [float(x) for x in middle_c.values()] == [47.2, 50.0, 46.75, 47.5, 49.8]
    middle = list(middle_a.values()) + list(middle_b.values()) + list(middle_c.values())
    assert len(middle) == 18 and min(middle) == F("41.7") and max(middle) == 50
    long = diff("Nb-Ta Mo-W Ru-Os Rh-Ir Pd-Pt Ag-Au Cd-Hg In-Tl Sn-Pb Sb-Bi")
    assert [float(x) for x in long.values()] == [88.5, 87.9, 95.1, 92.6, 90.5, 88.54, 88.2, 89.3, 88.6, 85.4]
    outside = [k for k, v in long.items() if not 88 <= v <= 92]
    assert outside == ["Mo-W", "Ru-Os", "Rh-Ir", "Sb-Bi"]
    print("Meyer: 55 symbols (print: 56), 6 inversions, 9 + 18 + 10 differences, 4 outside 88..92")


def check_valence():
    run = (1, 2, 3, 4, 3, 2, 1)
    orders = set(permutations(run))
    assert len(orders) == 630 == factorial(7) // factorial(2) ** 3
    assert run in orders
    print("distinct orders of the seven valences:", len(orders))


def check_volumes():
    # indium: z = 1, 2, 3 on E = 37.8, d = 7.42
    values = [z * F("37.8") / F("7.42") for z in (1, 2, 3)]
    assert [f"{float(v):.1f}" for v in values] == ["5.1", "10.2", "15.3"]
    assert [f"{float(v):.2f}" for v in values] == ["5.09", "10.19", "15.28"]
    assert f"{float(values[2]):.3f}" == "15.283"
    low = 3 * F("37.75") / F("7.425")
    high = 3 * F("37.85") / F("7.415")
    assert f"{float(low):.3f} {float(high):.3f}" == "15.253 15.314"

    # exact quotient identity
    for A, d, a, e in ((F("113.4"), F("7.42"), F(1, 3), F(-2, 7)), (F(180), F("18.4"), F(0), F(1, 2))):
        assert (A + a) / (d + e) - A / d == (d * a - A * e) / (d * (d + e))

    # Mendeleev's weights and specific gravities as printed in Berichte 13 p. 1801
    silver_row = [("Ag", 108, "10.5"), ("Cd", 112, "8.6"), ("Sn", 118, "7.3"),
                  ("Sb", 122, "6.7"), ("Te", 128, "6.2"), ("J", 127, "5.0")]
    vol = {s: F(A) / F(d) for s, A, d in silver_row}
    assert [f"{float(v):.1f}" for v in vol.values()] == ["10.3", "13.0", "16.2", "18.2", "20.6", "25.4"]
    assert vol["Cd"] < values[2] < vol["Sn"]
    midpoint = (vol["Cd"] + vol["Sn"]) / 2
    assert f"{float(midpoint):.1f}" == "14.6"
    assert f"{float(values[2] - midpoint):.1f}" == "0.7"

    # uranium, d = 18.4
    U = [F(A) / F("18.4") for A in (60, 120, 180)]
    assert [f"{float(v):.2f}" for v in U] == ["3.26", "6.52", "9.78"]
    lo, hi = bounds(F(180), "18.4")
    assert f"{float(lo):.3f} {float(hi):.3f}" == "9.756 9.809"

    # molecular heat of U2O3 with U = 180, O = 16
    M = 2 * 180 + 3 * 16
    assert f"{float(F('0.062') * (2 * 180 + 3 * F('15.96'))):.1f}" == "25.3"
    assert M == 408 and F("0.062") * M == F("25.296")
    assert f"{float(F('0.0615') * M):.2f} {float(F('0.0625') * M):.2f}" == "25.09 25.50"

    # cerium: which densities give both printed volumes after rounding?
    d46 = bounds(F(46), "8.4")
    d92 = bounds(F(92), "16.7")
    low, high = max(d46[0], d92[0]), min(d46[1], d92[1])
    assert low < high
    assert f"{float(low):.3f} {float(high):.3f}" == "5.493 5.509"
    print("volumes: In 5.1 10.2 15.3; U 3.26 6.52 9.78; U2O3 25.3; Ce density 5.493..5.509")


def check_text():
    text = (Path(__file__).resolve().parents[2] / "ch25/ep254.md").read_text(encoding="utf-8")
    rows = [line.split("|")[1:-1] for line in text.splitlines()
            if re.match(r"^\| [a-p] \|", line)]
    assert len(rows) == 32
    columns = [[r[i].strip() for r in rows[:16]] for i in range(1, 6)]
    columns += [[r[i].strip() for r in rows[16:]] for i in range(1, 5)]
    assert [col.count("\u2014") for col in columns] == [1, 0, 0, 1, 2, 1, 0, 2, 4]
    for name, column in zip(MEYER, columns):
        printed = [x for x in column if x and x != "\u2014"]
        read = []
        for item in printed:
            symbol, weight = item.rsplit(" ", 1)
            read.append((symbol.strip("?").replace(" ", ""), F(weight.strip("?"))))
        assert read == [(s, v) for s, v, _ in cells(MEYER[name])], name
    print("Meyer table in the text agrees; 11 dashes")


def main():
    check_order()
    check_meyer()
    check_valence()
    check_volumes()
    check_text()
    print("PASS")


if __name__ == "__main__":
    main()
