"""Every number that section 25.5 computes. Reads Table II from the section text; writes no file."""

from fractions import Fraction as F
from pathlib import Path
from statistics import mean
import re

TEXT = (Path(__file__).resolve().parents[2] / "ch25/ep255.md").read_text(encoding="utf-8")
# Elements that the law placed or whose weight it changed.
MOVED = {"Be", "Te", "U", "Th", "In", "Yt", "Di", "Ce", "La", "Er"}


def table_two():
    """(row, group) -> (symbol, weight) for groups I to VII; a parenthesized repeat does not count."""
    # The table is printed in two halves, groups I to IV and V to VIII, each with rows 1 to 12.
    halves = [line.split("|")[2:-1] for line in TEXT.splitlines() if re.match(r"^\| (?:[1-9]|1[0-2]) \|", line)]
    assert len(halves) == 24 and all(len(row) == 4 for row in halves)
    rows = [a + b for a, b in zip(halves[:12], halves[12:])]
    cells = {}
    for r, row in enumerate(rows, 1):
        for g, cell in enumerate(row[:7], 1):
            cell = cell.strip()
            if cell and not cell.startswith("("):
                symbol, value = cell.lstrip("?").split(" = ")
                cells[r, g] = (symbol, F(value))
    return cells


def midpoint(a, b):
    return (F(a) + F(b)) / 2


def stats(errors):
    errors = [float(e) for e in errors]
    return (len(errors), round(mean(errors), 2), round(mean(e * e for e in errors) ** 0.5, 2),
            round(max(map(abs, errors)), 2))


def rule_test(known, offsets, estimate, exclude):
    out = []
    for (r, g), (symbol, weight) in known.items():
        near = [(r + dr, g + dg) for dr, dg in offsets]
        if not all(n in known for n in near):
            continue
        if exclude and ({symbol} | {known[n][0] for n in near}) & MOVED:
            continue
        out.append((estimate([known[n][1] for n in near]) - weight, symbol))
    return out


def main():
    cells = table_two()
    known = {k: v for k, v in cells.items() if v[0] != "—"}
    assert [cells[k][1] for k in [(4, 3), (5, 3), (5, 4), (6, 7)]] == [44, 68, 72, 100]
    assert len(known) == 51 and len(cells) == 55
    w = {symbol: weight for symbol, weight in known.values()}

    # Rows and groups of the three places.
    Ea = [w["Zn"], F(72), w["Al"], w["In"]]
    Es = [F(68), w["As"], w["Si"], w["Sn"]]
    Eb = [w["Ca"], w["Ti"], w["B"], w["Yt"]]
    four = [sum(x) / 4 for x in (Ea, Es, Eb)]
    assert four == [F("69.325"), F("72.25"), F("46.75")]
    row = [(a + b) / 2 for a, b, *_ in (Ea, Es, Eb)]
    group = [(c + d) / 2 for *_, c, d in (Ea, Es, Eb)]
    assert row == [F("68.5"), F("71.5"), 44] and group == [F("70.15"), 73, F("49.5")]
    # Ea and Es both unknown.
    x = (16 * (w["Zn"] + w["Al"] + w["In"]) / 4 + (w["As"] + w["Si"] + w["Sn"])) / 15
    y = (x + w["As"] + w["Si"] + w["Sn"]) / 4
    assert x == (w["Zn"] + y + w["Al"] + w["In"]) / 4 and (round(float(x), 2), round(float(y), 2)) == (69.48, 72.62)
    cx, cy = F(205, 3), F(215, 3)
    assert 2 * cx == w["Zn"] + cy and 2 * cy == cx + w["As"]
    assert (round(float(cx), 2), round(float(cy), 2)) == (68.33, 71.67)
    # Arithmetic proportions with row n-2 and with row n+2.
    ea_low = w["Al"] + w["Zn"] - w["Mg"]
    es_low = w["Si"] + w["As"] - w["P"]
    eb_low = [w["B"] + w["Ca"] - w["Be"], w["B"] + w["Ti"] - w["C"]]
    assert (ea_low, es_low, eb_low, sum(eb_low) / 2) == (F("68.3"), 72, [F("41.6"), 47], F("44.3"))
    ea_high = w["In"] - (w["Cd"] - w["Zn"])
    es_high = w["Sn"] - (w["Sb"] - w["As"])
    eb_high = [w["Yt"] - (w["Sr"] - w["Ca"]), w["Yt"] - (w["Zr"] - w["Ti"])]
    assert (ea_high, es_high, eb_high) == (66, 71, [41, 46])

    # The rules on cells whose weights the table gives.
    offsets = {"row": [(0, -1), (0, 1)], "group": [(-2, 0), (2, 0)],
               "four": [(0, -1), (0, 1), (-2, 0), (2, 0)]}
    avg = lambda v: sum(v) / len(v)
    results = {(name, ex): rule_test(known, off, avg, ex)
               for name, off in offsets.items() for ex in (False, True)}
    results["prop", False] = rule_test(known, [(-2, 0), (0, -1), (-2, -1)], lambda v: v[0] + v[1] - v[2], False)
    results["prop", True] = rule_test(known, [(-2, 0), (0, -1), (-2, -1)], lambda v: v[0] + v[1] - v[2], True)
    table = {k: stats([e for e, _ in v]) for k, v in results.items()}
    for key, value in table.items():
        print(key, value)
    assert table["row", False] == (27, -0.04, 0.88, 2.0)
    assert table["row", True][::2] == (14, 0.92)
    assert table["group", False] == (15, 2.23, 4.19, 8.2)
    assert table["group", True][::2] == (9, 3.32)
    assert table["four", False] == (7, 1.0, 1.94, 2.75)
    assert table["four", True][0] == 2
    assert table["prop", False] == (15, -0.27, 1.07, 2.0)
    assert table["prop", True] == (9, -0.61, 1.3, 2.0)
    print([(s, float(e)) for e, s in results["row", False]])
    print([(s, float(e)) for e, s in results["group", False]])
    print([(s, float(e)) for e, s in results["four", False]])
    # Histogram of absolute errors, bins [0,1), [1,2), [2,4), [4,10).
    bins = [0, 1, 2, 4, 10]
    hist = {name: [sum(lo <= abs(e) < hi for e, _ in results[name, False]) for lo, hi in zip(bins, bins[1:])]
            for name in offsets}
    print("histogram", hist)
    assert hist == {"row": [15, 11, 1, 0], "group": [1, 4, 3, 7], "four": [2, 1, 4, 0]}
    assert max(results["row", False], key=lambda p: abs(p[0]))[1] == "In"
    assert max(results["group", False], key=lambda p: abs(p[0]))[1] == "Ca"
    assert max(results["four", False], key=lambda p: abs(p[0]))[1] == "La"

    # One equivalent, seven candidates.
    assert [38 * z for z in range(1, 8)] == [38, 76, 114, 152, 190, 228, 266]
    E_in = F("37.8")
    assert [E_in * z for z in (1, 2, 3)] == [F("37.8"), F("75.6"), F("113.4")]
    assert 40 * 3 == 120 and 40 * 6 == 240 and 46 * 3 == 138 and F("4.7") * 2 == F("9.4")
    assert F("4.7") * 3 == F("14.1")
    # Specific heat times assumed weight.
    heats = {"In 113, 0.055": F(113) * F("0.055"), "In 113, 0.057": F(113) * F("0.057"),
             "In 75.6, 0.055": F("75.6") * F("0.055"), "In 75.6, 0.057": F("75.6") * F("0.057"),
             "Ce 138": 138 * F("0.05"), "Ce 96": 96 * F("0.05"), "Ce 92": 92 * F("0.05")}
    assert [float(v) for v in heats.values()] == [6.215, 6.441, 4.158, 4.3092, 6.9, 4.8, 4.6]
    # One black (Meyer) oxide, three readings: the same mass ratio of metal to oxygen.
    assert F(120, 16) == F(360, 48) == F(240, 32)
    readings = [(136, 2), (408, 5), (272, 3)]  # (formula weight, atoms) of UO, U2O3, UO2
    molecular = [F("0.062") * m for m, _ in readings]
    assert [f"{float(v):.1f}" for v in molecular] == ["8.4", "25.3", "16.9"]
    assert [f"{float(F('0.062') * m / n):.2f}" for m, n in readings] == ["4.22", "5.06", "5.62"]

    # Volumes of the beryllium argument.
    assert F("25.4") == F("9.4") + 16
    assert (f"{float(F('25.4') / F('3.05')):.2f}", f"{float(F('102.6') / 4 / 3):.2f}") == ("8.33", "8.55")
    assert (F(112, 2), F(58), F("13.5")) == (56, 58, F(27, 2))
    # Changed weights of yttrium, erbium, lanthanum.
    assert [f"{float(F(n, 3)):.1f}" for n in (88, 178)] == ["29.3", "59.3"]
    assert (3 * F("30.85"), 3 * F("56.3")) == (F("92.55"), F("168.9"))
    assert [float(4 * F(v)) for v in ("45.09", "44.38", "45.1")] == [180.36, 177.52, 180.4]
    assert F("138.3") / 3 == F("46.1") and 3 * F("44.5") == F("133.5")

    # Weights, volumes, densities.
    O, Cl = 16, F("35.5")
    masses = {"Eb": 44, "Eb2O3": 2 * 44 + 3 * O, "EbCl3": 44 + 3 * Cl, "Ea": 68, "Es": 72,
              "EsO2": 72 + 2 * O, "EsCl4": 72 + 4 * Cl, "EsEt4": 72 + 4 * 29}
    assert [masses[k] for k in ("Eb2O3", "EbCl3", "EsO2", "EsCl4", "EsEt4")] == [136, F("150.5"), 104, 214, 188]
    volumes = {"Eb": 15, "Eb2O3": 39, "EbCl3": 78, "Ea": F("11.5"), "Es": 13, "EsO2": 22, "EsCl4": 113}
    densities = {k: f"{float(F(masses[k]) / v):.2f}" for k, v in volumes.items()}
    print(densities)
    assert list(densities.values()) == ["2.93", "3.49", "1.93", "5.91", "5.54", "4.73", "1.89"]
    assert f"{float(masses['EsEt4'] / F('0.96')):.0f}" == "196"
    assert F(35 + 36 + 40 + 72, 4) == F("45.75")
    assert [F(9 + 14, 2), F(11 + 16, 2), F(49 + 109, 2), F(112 + 115, 2), F(57 + 115, 2)] == [
        F("11.5"), F("13.5"), 79, F("113.5"), 86]
    # Al and In volumes from the densities printed on the indium page and the next.
    v_al, v_in = F("27.3") / F("2.67"), F(113) / F("7.42")
    assert (f"{float(v_al):.1f}", f"{float(v_in):.1f}", f"{float((v_al + v_in) / 2):.1f}",
            f"{float(204 / F('11.8')):.1f}") == ("10.2", "15.2", "12.7", "17.3")
    assert f"{float(F(240) / F('18.4')):.1f}" == "13.0"

    # The printed selenium example, with tellurium at 125 and at 128.
    assert F(75 + 80 + 32 + 125, 4) == 78 and F(75 + 80 + 32 + 128, 4) == F("78.75")
    assert [F("9.4") / 2 + F(87, 2), F(32 + 125, 2)] == [F("48.2"), F("78.5")]
    # Atomic heat of 1819 carried to oxygen 16, and the specific heats expected for the two indium weights.
    product = F("0.37528") * 16
    assert f"{float(product):.1f}" == "6.0"
    assert (f"{6 / 113:.3f}", f"{6 / 75.6:.3f}") == ("0.053", "0.079")
    assert [f"{float(v - 6):.1f}" for v in list(heats.values())[:4]] == ["0.2", "0.4", "-1.8", "-1.7"]
    # The second form of each proportion, through the other neighbor; then ratios and gaps quoted in the text.
    assert (w["Al"] + 72 - w["Si"], w["Si"] + 68 - w["Al"]) == (F("71.3"), F("68.7"))
    assert f"{table['group', False][2] / table['row', False][2]:.1f}" == "4.8"
    assert 0.24 < table["prop", False][2] / table["group", False][2] < 0.26
    assert [f"{float(v - 68):.1f}" for v in (four[0], x)] == ["1.3", "1.5"]
    assert f"{float(y - 72):.2f}" == "0.62" and four[2] - 44 == F("2.75")
    assert round(float(F("0.002") / F("0.055") * 100)) == 4
    assert midpoint(w["Cd"], w["Sn"]) == 115 and midpoint(midpoint(178, 182), midpoint(140, 231)) == F("182.75")
    printed = [3, F("3.5"), 2, 6, F("5.5"), F("4.7"), F("1.9")]
    assert all(abs(F(masses[k]) / volumes[k] - p) < F("0.1") for k, p in zip(volumes, printed))
    # The identity behind a midpoint: exact for any three numbers.
    for a, b, c in [(40, 44, 48), (65, 68, 72), (1, 7, 31)]:
        assert F(a + c, 2) - b == F(c - 2 * b + a, 2)
    print("PASS")


if __name__ == "__main__":
    main()
