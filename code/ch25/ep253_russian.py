"""Section 25.3: the table of 1869 (Russian p. 70), its ordered list, the other arrangements of the
paper, and the dates. Every number of the section that is computed comes from here. Writes no file.
"""

from datetime import date, timedelta
from fractions import Fraction as F
from itertools import pairwise


def num(s):
    return F(s.rstrip("?").replace(",", "."))


# Russian p. 70, column by column: (line, label, weight as printed). "?" before a label or after a
# weight stands where the print has it. A label "?" is a nameless entry.
COLUMNS = {
    1: [(7, "H", "1"), (14, "Li", "7")],
    2: [(8, "Be", "9,4"), (9, "B", "11"), (10, "C", "12"), (11, "N", "14"), (12, "O", "16"),
        (13, "F", "19"), (14, "Na", "23")],
    3: [(8, "Mg", "24"), (9, "Al", "27,4"), (10, "Si", "28"), (11, "P", "31"), (12, "S", "32"),
        (13, "Cl", "35,5"), (14, "K", "39"), (15, "Ca", "40"), (16, "?", "45"), (17, "?Er", "56"),
        (18, "?Yt", "60"), (19, "?In", "75,6")],
    4: [(1, "Ti", "50"), (2, "V", "51"), (3, "Cr", "52"), (4, "Mn", "55"), (5, "Fe", "56"),
        (6, "Ni=Co", "59"), (7, "Cu", "63,4"), (8, "Zn", "65,2"), (9, "?", "68"), (10, "?", "70"),
        (11, "As", "75"), (12, "Se", "79,4"), (13, "Br", "80"), (14, "Rb", "85,4"),
        (15, "Sr", "87,6"), (16, "Ce", "92"), (17, "La", "94"), (18, "Di", "95"), (19, "Th", "118?")],
    5: [(1, "Zr", "90"), (2, "Nb", "94"), (3, "Mo", "96"), (4, "Rh", "104,4"), (5, "Ru", "104,4"),
        (6, "Pl", "106,6"), (7, "Ag", "108"), (8, "Cd", "112"), (9, "Ur", "116"), (10, "Sn", "118"),
        (11, "Sb", "122"), (12, "Te", "128?"), (13, "I", "127"), (14, "Cs", "133"), (15, "Ba", "137")],
    6: [(1, "?", "180"), (2, "Ta", "182"), (3, "W", "186"), (4, "Pt", "197,4"), (5, "Ir", "198"),
        (6, "Os", "199"), (7, "Hg", "200"), (9, "Au", "197?"), (11, "Bi", "210"), (14, "Tl", "204"),
        (15, "Pb", "207")],
}
CELLS = [(line, col, s, w) for col, column in COLUMNS.items() for line, s, w in column]


def counts():
    per = [len(COLUMNS[c]) for c in range(1, 7)]
    assert per == [2, 7, 12, 19, 15, 11] and sum(per) == 66
    bare = [w for _, _, s, w in CELLS if s == "?"]
    before = [s for _, _, s, _ in CELLS if s.startswith("?") and s != "?"]
    after = [s for _, _, s, w in CELLS if w.endswith("?")]
    assert sorted(bare, key=num) == ["45", "68", "70", "180"]
    assert before == ["?Er", "?Yt", "?In"] and sorted(after) == ["Au", "Te", "Th"]
    assert 66 - len(bare) == 62 and 62 + 1 == 63
    assert len(bare) + len(before) + len(after) == 10
    assert len({line for line, *_ in CELLS}) == 19
    print("cells 66, named 62, symbols 63, question marks 10, columns", per)


def ordered():
    """Sorted by weight; equal weights by line number, then column."""
    rows = sorted(CELLS, key=lambda c: (num(c[3]), c[0], c[1]))
    names = [r[2] for r in rows]
    lines = [r[0] for r in rows]
    ties = [(a[2], b[2]) for a, b in pairwise(rows) if num(a[3]) == num(b[3])]
    assert ties == [("Fe", "?Er"), ("Nb", "La"), ("Rh", "Ru"), ("Sn", "Th")]
    print("ordered list:", ", ".join(f"{s} {w} [{l}]" for l, _, s, w in rows))

    alkali = [names.index(s) for s in ("Li", "Na", "K", "Rb", "Cs")]
    places = [b - a for a, b in pairwise(alkali)]
    steps = [num(rows[b][3]) - num(rows[a][3]) for a, b in pairwise(alkali)]
    assert places == [7, 7, 19, 19]
    assert steps == [16, 16, F("46.4"), F("47.6")]
    print("alkali places", [i + 1 for i in alkali], "steps in places", places,
          "steps in weight", [float(x) for x in steps])

    # The run of eight line numbers that begins at Li recurs at Na, and ends at K.
    li, na = names.index("Li"), names.index("Na")
    assert lines[li:li + 8] == lines[na:na + 8] == [14, 8, 9, 10, 11, 12, 13, 14]
    assert names[li:li + 8] == ["Li", "Be", "B", "C", "N", "O", "F", "Na"]
    assert names[na:na + 8] == ["Na", "Mg", "Al", "Si", "P", "S", "Cl", "K"]
    # ...and not a third time: after K comes Ca on line 15.
    k = names.index("K")
    assert names[k + 1] == "Ca" and lines[k + 1] == 15
    assert sum(lines[i:i + 8] == lines[li:li + 8] for i in range(len(lines))) == 2

    # Oxygen, halogen, alkali.
    for trio in (("O", "F", "Na"), ("S", "Cl", "K"), ("Se", "Br", "Rb")):
        i = names.index(trio[0])
        assert tuple(names[i:i + 3]) == trio and lines[i:i + 3] == [12, 13, 14]
    i = names.index("I")
    assert names[i:i + 3] == ["I", "Te", "Cs"] and lines[i:i + 3] == [13, 12, 14]
    print("O F Na, S Cl K, Se Br Rb on lines 12 13 14; I Te Cs on lines 13 12 14")

    # No period of seven places: place 23 against place 16 (places count from 1).
    assert (names[15], lines[15], names[22], lines[22]) == ("K", 14, "Fe", 5)
    assert names.index("Li") == 1 and names.index("Na") == 8
    hal = [names.index(s) + 1 for s in ("F", "Cl", "Br", "I")]
    assert hal == [8, 15, 34, 52]
    print("halogen places", hal)
    bounds = [(1, 2), (3, 9), (10, 16), (17, 26), (27, 35), (36, 54), (55, 66)]
    for a, b in bounds:
        print(f"| {a} to {b} |", ", ".join(f"{s} {w} [{l}]" for l, _, s, w in rows[a - 1:b]), "|")
    assert names[:names.index("Na")] == ["H", "Li", "Be", "B", "C", "N", "O", "F"]
    print("entries before Na:", names.index("Na"))


def six_groups():
    """Russian p. 67. Rows left to right, columns read from the foot upward."""
    rows = [[None, "40", "87,6", "137"], ["23", "39", "85,4", "133"], ["19", "35,5", "80", "127"],
            ["16", "32", "79,4", "128"], ["14", "31", "75", "122"], ["12", "28", None, "118"]]
    for row in rows:
        v = [num(x) for x in row if x]
        assert v == sorted(v)
    bad = []
    for col in zip(*rows):
        v = [num(x) for x in reversed(col) if x]
        bad += [(float(a), float(b)) for a, b in pairwise(v) if b < a]
    assert bad == [(128.0, 127.0)]
    print("six groups: one decrease,", bad)


def p67_and_p68():
    first = "7 9,4 11 12 14 16 19".split()
    second = "23 24 27,4 28 31 32 35,3".split()
    d1 = [num(b) - num(a) for a, b in pairwise(first)]
    d2 = [num(b) - num(a) for a, b in pairwise(second)]
    assert d1 == [num(x) for x in "2,4 1,6 1 2 2 3".split()]
    assert d2 == [num(x) for x in "1 3,4 0,6 3 1 3,3".split()]
    assert num("35,5") - num("32") == F("3.5")
    down = [num(b) - num(a) for a, b in zip(first, second)]
    assert [float(x) for x in down] == [16, 14.6, 16.4, 16, 17, 16, 16.3]
    print("first attempt: steps along", [float(x) for x in d1], [float(x) for x in d2])
    print("first attempt: steps between runs", [float(x) for x in down])
    pairs = {"Na-K": ("23", "39"), "F-Cl": ("19", "35,5"), "O-S": ("16", "32"),
             "C-Si": ("12", "28"), "N-P": ("14", "31")}
    diff = {k: float(num(b) - num(a)) for k, (a, b) in pairs.items()}
    assert diff == {"Na-K": 16, "F-Cl": 16.5, "O-S": 16, "C-Si": 16, "N-P": 17}
    print("p. 68 differences", diff)
    wider = {"Ca-Sr": ("40", "87,6"), "K-Rb": ("39", "85,4"), "Cl-Br": ("35,5", "80")}
    w = {k: float(num(b) - num(a)) for k, (a, b) in wider.items()}
    assert w == {"Ca-Sr": 47.6, "K-Rb": 46.4, "Cl-Br": 44.5}
    print("p. 68 wider differences", w)
    halogen = [float(num(b) - num(a)) for a, b in pairwise("19 35,5 80 127".split())]
    assert halogen == [16.5, 44.5, 47]
    print("halogen steps", halogen)


def down_columns_and_years():
    """Every decrease down a column of the p. 70 table, and the two intervals to the lecture."""
    bad = [(a[1], b[1]) for column in COLUMNS.values() for a, b in pairwise(column)
           if num(b[2]) < num(a[2])]
    assert bad == [("Te", "I"), ("Hg", "Au"), ("Bi", "Tl")]
    assert 1889 - 1869 == 20 and 1889 - 1860 == 29
    assert sum(s != "?" for _, _, s, _ in CELLS) == 62  # printed weights for 63 symbols
    assert [b - a for a, b in pairwise([8, 15, 34, 52])] == [7, 19, 18]
    print("decreases down a column:", bad)


def footnote_layout():
    """Russian pp. 69-70: the line of numbers under the F line of the alternative layout."""
    v = [num(x) for x in "19 35,5 58 80 190 127 160 190 220".split()]
    bad = [(float(a), float(b)) for a, b in pairwise(v) if b <= a]
    assert bad == [(190.0, 127.0)]
    assert v[3] < 100 < v[5]
    print("F line of the footnote layout: one decrease", bad)


def tellurium():
    assert num("128") - num("127") == 1
    assert num("122") < 123 and 126 < num("127")
    print("Te - I = 1; 123..126 and 124..126 both lie between Sb 122 and I 127")


def valence():
    assert 2 * 100 == 200 and 1 * 100 == 100
    print("mercury: E = 100 on O = 16; z = 2 gives 200")


def dates():
    ns = lambda y, m, d: date(y, m, d) + timedelta(days=12)  # OS to NS, 19th century
    wd = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()
    for os_, new, day in (((1834, 1, 27), date(1834, 2, 8), "Saturday"),
                          ((1869, 2, 17), date(1869, 3, 1), "Monday"),
                          ((1869, 3, 1), date(1869, 3, 13), "Saturday"),
                          ((1869, 3, 6), date(1869, 3, 18), "Thursday"),
                          ((1869, 3, 12), date(1869, 3, 24), "Wednesday"),
                          ((1869, 3, 28), date(1869, 4, 9), "Friday"),
                          ((1869, 4, 5), date(1869, 4, 17), "Saturday"),
                          ((1856, 10, 10), date(1856, 10, 22), "Wednesday"),
                          ((1867, 10, 18), date(1867, 10, 30), "Wednesday"),
                          ((1868, 11, 6), date(1868, 11, 18), "Wednesday")):
        got = ns(*os_)
        assert got == new and wd[got.weekday()] == day, (os_, got, wd[got.weekday()])
    assert (date(1869, 3, 6) - date(1869, 2, 17)).days == 17
    assert (date(1869, 4, 5) - date(1869, 3, 6)).days == 30
    assert date(1869, 3, 1) < date(1869, 3, 6) < date(1869, 3, 12)
    assert (date(1869, 3, 12) - date(1869, 3, 1)).days == 11
    assert 1869 - 1834 == 35 and (2, 17) > (1, 27)
    assert date(1869, 2, 17) + timedelta(days=10) == date(1869, 2, 27)
    print("calendar conversions, weekdays and intervals agree")


if __name__ == "__main__":
    counts()
    ordered()
    six_groups()
    p67_and_p68()
    footnote_layout()
    down_columns_and_years()
    tellurium()
    valence()
    dates()
    print("PASS")
