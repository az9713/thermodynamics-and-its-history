"""Draw the Chapter 25 figures as dark SVG files.

Usage: python -X utf8 code/ch25/figures.py [output-folder] [--only name,name]

The data are taken from the section scripts beside this file, or from the tables and
sentences printed in the section files; each take is checked. No section script is changed.
"""

from argparse import ArgumentParser
from contextlib import redirect_stdout
from fractions import Fraction as F
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from math import pi
from pathlib import Path
import random
import re
import runpy
import sys

HERE = Path(__file__).resolve()
CHAPTER = HERE.parents[2] / "ch25"
_parser = ArgumentParser(description=__doc__)
_parser.add_argument("output", nargs="?", type=Path, default=CHAPTER / "fig")
_parser.add_argument("--only")
ARGS = _parser.parse_args()

_spec = spec_from_file_location("style", HERE.parents[1] / "ch28" / "figures.py")
sys.argv = sys.argv[:1]  # the style module reads argv[1]
style = module_from_spec(_spec)
_spec.loader.exec_module(style)
style.OUTPUT = ARGS.output
style.plt.rcParams["svg.hashsalt"] = "ch25"
plt, np, figure, save = style.plt, style.np, style.figure, style.save
TEXT, ORANGE, TEAL, MUTED, GRID, BG = style.TEXT, style.ORANGE, style.TEAL, style.MUTED, style.GRID, style.BG
Rect = plt.Rectangle


@cache
def section(name):
    """The names that a section script defines; its printed output is dropped."""
    with redirect_stdout(StringIO()):
        return runpy.run_path(str(HERE.parent / f"{name}.py"))


def text_of(number):
    """The printed text of a section, without its closing comment."""
    return (CHAPTER / f"ep25{number}.md").read_text(encoding="utf-8").split("<!--")[0]


def printed_table(number, heading):
    """The rows of the one table of a section whose heading line begins with `heading`."""
    lines = text_of(number).splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith(heading)]
    assert len(starts) == 1, (heading, starts)
    rows = []
    for line in lines[starts[0] + 2:]:
        if not line.startswith("|"):
            break
        rows.append([cell.strip() for cell in line.strip("|").split("|")])
    return rows


def said(number, pattern):
    match = re.search(pattern, text_of(number))
    assert match, (number, pattern)
    return match


def blank(height):
    """A figure that is a drawing of boxes, without axes; y runs downward."""
    fig = plt.figure(figsize=(style.WIDTH, height))
    ax = fig.add_axes((0, 0.02, 1, 0.98))
    ax.axis("off")
    return fig, ax


def telluric_screw():
    """25.1, equations (25.1) to (25.3): 16 units to a turn, pitch drawn as one unit of height."""
    per_turn = int(said(1, r"p&=(\d+)").group(1))
    assert per_turn == 16
    turns = np.linspace(0, 2, 401)
    angles = 2 * pi * turns
    fig = plt.figure(figsize=(style.WIDTH, 7.4))
    top = fig.add_axes((0.02, 0.45, 0.96, 0.52), projection="3d")
    low = fig.add_axes((0.14, 0.08, 0.82, 0.32))
    top.plot(np.cos(angles), np.sin(angles), turns, color=TEAL, lw=2.3)
    for height in (0, 1, 2):
        top.plot(np.cos(angles[:201]), np.sin(angles[:201]), height, color=MUTED, alpha=0.6, lw=0.8)
    for x in (1, -1):
        top.plot([x, x], [0, 0], [0, 2], ls="--", color=MUTED, lw=1)
    top.view_init(elev=15, azim=-65)
    top.set_box_aspect((1, 1, 1.5), zoom=1.25)
    top.set_axis_off()
    fig.text(0.5, 0.975, "wound on the cylinder", ha="center", va="top", fontsize=12)
    low.plot(per_turn * turns, turns, color=TEAL, lw=2.3)
    for value in (16, 24, 32):
        turn = value / per_turn
        azimuth = 2 * pi * turn
        x, y = np.cos(azimuth), np.sin(azimuth)
        top.scatter([x], [y], [turn], color=ORANGE, depthshade=False, s=40)
        top.text(x + (0.15 if x > 0 else -0.5), y, turn + 0.06, f"s = {value}", color=TEXT)
        low.plot(value, turn, "o", color=ORANGE, ms=7, zorder=3)
        low.annotate(f"s = {value}", (value, turn), xytext=(-6, 6), textcoords="offset points", ha="right")
    low.set(xlim=(0, 34), ylim=(0, 2.15), xlabel="advance round the cylinder, sixteenths",
            ylabel="height y, in pitches h")
    low.set_title("the surface laid flat", fontsize=12)
    low.set_xticks(range(0, 33, 8))
    low.set_yticks([0, 0.5, 1, 1.5, 2])
    low.grid(color=GRID)
    low.spines[["top", "right"]].set_visible(False)
    save(fig, "telluric-screw.svg")


def other_helices():
    """25.1: the cylinder laid flat, column = number mod 16, number downward, with four helices."""
    d = section("ep251_helix")
    bodies = {gen: {name: float(value) for name, value in rows.items()} for gen, rows in d["table"].items()}
    assert sorted(bodies) == [7, 8, 16] and bodies[16]["S"] == 32
    old, new = map(int, said(1, r"de (\d+) à (\d+), vient former couple").groups())
    slopes = [int(said(1, p).group(1).replace("−", "-")) for p in
              (r"of coefficient (−\d+), joins magnesium", r"of \+(\d+), joins sodium", r"of (−\d+), joins sulfur")]
    assert slopes == [-15, 17, -3]
    limit = 140
    fig, ax = figure(8.2)

    def wrapped(x0, s0, x1, s1, **kwargs):
        """A straight line on the unrolled cylinder, cut where it leaves the column range 0 to 16."""
        x = np.linspace(x0, x1, 4000)
        s = s0 + (s1 - s0) * (x - x0) / (x1 - x0)
        xm = np.mod(x, 16)
        xm[1:][np.abs(np.diff(xm)) > 8] = np.nan
        ax.plot(xm, s, **kwargs)

    wrapped(0, 0, limit, limit, color=MUTED, lw=1, ls=":", label="principal helix, slope 1")
    # (first body, second body, weight of each): the pairs that the text gives for the three slopes
    w = {name: value for rows in bodies.values() for name, value in rows.items()}
    lines = ((w["Mg"], w["K"], slopes[0], "slope −15: Mg to K", TEAL, "-"),
             (w["Na"], w["Ca"], slopes[1], "slope +17: Na to Ca", ORANGE, "--"),
             (w["S"], w["Te"], slopes[2], "slope −3: S, Fe, Te", TEXT, (0, (6, 2, 1, 2))))
    for first, second, slope, label, color, ls in lines:
        assert (second - first) % slope == 0
        wrapped(first % 16, first, first % 16 + (second - first) / slope, second,
                color=color, ls=ls, lw=1.7, label=label)
    markers = {16: ("o", ORANGE), 8: ("s", TEAL), 7: ("^", TEXT)}
    beyond = []
    for gen, rows in bodies.items():
        marker, color = markers[gen]
        column = gen % 16
        ax.axvline(column if column else 0, color=GRID, lw=6, alpha=0.5, zorder=0)
        for name, value in rows.items():
            if value > limit:
                beyond.append(name)
                continue
            ax.plot(value % 16, value, marker, color=color, ms=6.5, zorder=3)
            if name == "Rb":
                continue  # one label for its three numbers, below
            x = value % 16
            dx, ha = (-7, "right") if name in ("S", "Se", "Na", "K", "Mn", "Li") else (7, "left")
            dy = {"Mn": 5, "Fe": -3, "O": 3, "Te": -9, "Sr": -5}.get(name, 0)
            ax.annotate(f"{name} {value:g}", (x, value), xytext=(dx, dy), textcoords="offset points",
                        ha=ha, va="center", fontsize=9.5)
    assert beyond == ["Bi"]
    for value, fill in ((old, BG), (new, TEXT)):
        ax.plot(value % 16, value, "D", color=TEXT, mfc=fill, ms=6, zorder=3)
    ax.annotate(f"Rb {bodies[7]['Rb']:g} (triangle),\n{old} (open), {new} (filled)", (old % 16, old),
                xytext=(1.7, 101.8), ha="center", va="top", fontsize=9.5,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    ax.set(xlim=(-1.6, 17.2), ylim=(limit, -4))
    ax.set_xticks([0, 4, 7, 8, 12, 16])
    ax.set_xlabel("column: number mod 16")
    ax.set_ylabel("number (increasing downward, as printed)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.075), ncols=2, fontsize=9.5)
    save(fig, "helix-columns.svg")


def newlands_grid():
    """25.2: the 56 places of 1 March 1866 on seven columns."""
    d = section("ep252_orders")
    cells, families, moved = d["c66"], d["narrow"], d["moved66"]
    assert len(cells) == 56 and len(families) == 7 and len(moved) == 8
    names = [row[0] for row in printed_table(2, "| Comparison set |")][:7]
    markers = ("o", "s", "^", "D", "v", "P", "X")
    colors = (ORANGE, TEAL, TEXT, ORANGE, TEAL, TEXT, ORANGE)
    fig, ax = blank(8.7)
    ax.set_xlim(-0.55, 7.02)
    ax.set_ylim(11.2, -0.75)
    for c in range(7):
        ax.text(c + 0.5, -0.2, f"{(c + 1) % 7}", ha="center", color=MUTED, fontsize=10)
    ax.text(3.5, -0.55, "remainder of the number on division by 7", ha="center", color=MUTED, fontsize=10)
    for symbols, number, i, j in cells:
        row, col = divmod(number - 1, 7)
        outlined = (i, j) in moved
        ax.add_patch(Rect((col + 0.04, row + 0.05), 0.92, 0.9, fill=False,
                          ec=TEXT if outlined else GRID, lw=2.4 if outlined else 1))
        ax.text(col + 0.1, row + 0.1, str(number), va="top", fontsize=9, color=MUTED)
        ax.text(col + 0.5, row + 0.55, "\n".join(symbols), ha="center", va="center",
                fontsize=11 if len(symbols) == 1 else 9.5, linespacing=0.95)
        held = [f for f, members in enumerate(families) if members & set(symbols)]
        for k, f in enumerate(held):
            ax.plot(col + 0.82 - 0.22 * k, row + 0.22, markers[f], color=colors[f], ms=5.5)
    for f, name in enumerate(names):
        x, y = (0.05 if f % 2 == 0 else 3.6), 8.45 + 0.5 * (f // 2)
        ax.plot(x + 0.1, y, markers[f], color=colors[f], ms=6.5)
        ax.text(x + 0.3, y, name, va="center", fontsize=10)
    ax.add_patch(Rect((0.0, 10.4), 0.3, 0.35, fill=False, ec=TEXT, lw=2.4))
    ax.text(0.4, 10.57, "heavy frame: a cell moved off its place", va="center", fontsize=10)
    save(fig, "newlands-grid.svg")


def permutation_histogram():
    """25.2: S for the wide list under random assignment, with the seed of the section script."""
    d = section("ep252_orders")
    cells, families = d["c66"], d["wide"]
    observed = d["count"](families, cells)
    assert observed == 58
    pairs = d["same_pairs"](families, cells)
    classes = [c[1] % 7 for c in cells]
    rng = random.Random(d["SEED"])
    values = []
    for _ in range(d["TRIALS"]):
        rng.shuffle(classes)
        values.append(sum(classes[a] == classes[b] for a, b in pairs))
    assert max(values) == int(said(2, r"(\d+) and 27").group(1)) == 32
    values = np.array(values)
    fig, ax = figure(3.9)
    ax.hist(values, bins=np.arange(-0.5, values.max() + 1.5), color=TEAL, rwidth=0.82)
    ax.axvline(observed, color=ORANGE, lw=2.5, ls="--")
    top = ax.get_ylim()[1]
    ax.text(observed - 1, 0.93 * top, f"Newlands’s table\nS = {observed}", ha="right", va="top", color=ORANGE)
    ax.annotate(f"largest of {d['TRIALS']:,}\ndrawings: {values.max()}", (values.max(), 0.01 * top),
                xytext=(43, 0.45 * top), ha="center", fontsize=10,
                arrowprops=dict(arrowstyle="-|>", color=TEXT))
    ax.set_xlim(-1, 62)
    ax.set_xlabel("same-family pairs that differ by a multiple of 7")
    ax.set_ylabel("number of random drawings")
    save(fig, "newlands-permutations.svg")


def weight_order():
    """25.3: the 66 entries of the Russian table in order of weight, three lines marked."""
    d = section("ep253_russian")
    rows = sorted(d["CELLS"], key=lambda c: (d["num"](c[3]), c[0], c[1]))
    assert len(rows) == 66
    kinds = {14: ("s", ORANGE, "line 14: alkali metals"), 13: ("^", TEAL, "line 13: halogens"),
             12: ("o", TEXT, "line 12: oxygen family")}
    fig, ax = blank(9.4)
    ax.set_xlim(0, 3)
    ax.set_ylim(33.6, -1.4)
    ax.text(1.5, -0.9, "read down each column: weight increases", ha="center", color=MUTED, fontsize=10)
    for k, (line, _, symbol, weight) in enumerate(rows):
        col, row = divmod(k, 22)
        name = "Ni, Co" if symbol == "Ni=Co" else symbol
        color = TEXT if line in kinds else MUTED
        ax.text(col + 0.20, row, str(k + 1), ha="right", va="center", color=MUTED, fontsize=8.5)
        if line in kinds:
            marker, color, _ = kinds[line]
            ax.add_patch(Rect((col + 0.23, row - 0.46), 0.72, 0.92, fc=GRID, ec="none"))
            ax.plot(col + 0.30, row, marker, color=color, ms=6)
        ax.text(col + 0.39, row, name, va="center", color=color, fontsize=10.5)
        ax.text(col + 0.95, row, weight, ha="right", va="center", color=color, fontsize=10.5)
    for i, line in enumerate((14, 13, 12)):
        marker, color, label = kinds[line]
        ax.plot(0.1, 22.7 + i * 0.95, marker, color=color, ms=6.5)
        ax.text(0.2, 22.7 + i * 0.95, label, va="center", fontsize=10.5)
    order = [r[2] for r in rows]
    place = order.index("I") + 1
    detail = rows[place - 1:place + 1]
    assert [r[2] for r in detail] == ["I", "Te"] and [r[0] for r in detail] == [13, 12]
    ax.text(0.1, 26.3, "detail: the order that the table does not keep", fontsize=11, va="center")
    ax.text(0.1, 27.5, "by weight", color=MUTED, fontsize=10.5, va="center")
    ax.text(1.55, 27.5, "by line of the table", color=MUTED, fontsize=10.5, va="center")
    for i, (line, _, symbol, weight) in enumerate(detail):
        marker, color, _ = kinds[line]
        ax.plot(0.15, 28.7 + 1.2 * i, marker, color=color, ms=7)
        ax.text(0.3, 28.7 + 1.2 * i, f"{place + i}.  {symbol} {weight}", va="center", color=color, fontsize=12)
    for i, (line, _, symbol, weight) in enumerate(sorted(detail)):
        marker, color, _ = kinds[line]
        ax.plot(1.6, 28.7 + 1.2 * i, marker, color=color, ms=7)
        ax.text(1.75, 28.7 + 1.2 * i, f"line {line}:  {symbol} {weight}", va="center", color=color, fontsize=12)
    save(fig, "weight-order-1869.svg")


def atomic_volumes():
    """25.4: the points of the printed table of atomic volumes."""
    rows = printed_table(4, "| Point |")
    assert len(rows) == 14
    data = [(r[0], float(r[1]), float(r[3])) for r in rows]
    check = section("ep254_tables")
    assert check["MEYER"]["VII"].startswith("In 113.4?")
    fig, ax = figure(5.2)
    series = [(a, v, n) for n, a, v in data if n in ("Ag", "Cd", "Sn", "Sb", "Te", "J")]
    series.sort()
    ax.plot([a for a, _, _ in series], [v for _, v, _ in series], "-o", color=TEAL, ms=6,
            label="Ag, Cd, Sn, Sb, Te, J")
    for a, v, n in series:
        offset = {"Ag": (-6, -8), "Cd": (8, -8), "Sn": (8, -5), "Sb": (-8, 3), "Te": (7, 2), "J": (-8, 3)}[n]
        ax.annotate(n, (a, v), xytext=offset, textcoords="offset points",
                    ha="right" if offset[0] < 0 else "left", color=TEAL)
    for name, marker, color, label in (("In", "D", ORANGE, "indium, three choices"),
                                       ("U", "s", TEXT, "uranium, three choices"),
                                       ("Ce", "^", MUTED, "cerium, two choices")):
        points = [(a, v) for n, a, v in data if n.split(",")[0] == name]
        assert len(points) == (2 if name == "Ce" else 3)
        ax.plot(*zip(*points), marker, color=color, ms=8, label=label,
                mfc=BG if name != "In" else color)
        for a, v in points:
            shift = {(113.4, 15.3): (-11, -7), (75.6, 10.2): (0, -14), (37.8, 5.1): (0, -14)}.get((a, v), (0, 8))
            ax.annotate(f"{name} {a:g}", (a, v), xytext=shift, textcoords="offset points",
                        ha="right" if shift[0] < 0 else "center", color=color, fontsize=9.5)
    ax.set(xlim=(22, 196), ylim=(0, 37), xlabel="atomic weight A", ylabel="atomic volume A/d")
    ax.legend(loc="upper left", fontsize=9.5)
    save(fig, "atomic-volumes.svg")


def known_cells():
    d = section("ep255_prediction")
    cells = d["table_two"]()
    known = {k: v for k, v in cells.items() if v[0] != "—"}
    assert len(cells) == 55 and len(known) == 51
    return d, cells, known


def table_two_map():
    """25.5: groups I to VII of Table II."""
    d, cells, _ = known_cells()
    moved = d["MOVED"]
    vacancies = {k: v for k, v in cells.items() if v[0] == "—"}
    assert [v[1] for _, v in sorted(vacancies.items())] == [44, 68, 72, 100]
    at = {v[0]: k for k, v in cells.items() if v[0] != "—"}
    fig, ax = blank(8.2)
    ax.set_xlim(-0.55, 7.02)
    ax.set_ylim(14.7, -0.6)
    for g, roman in enumerate(("I", "II", "III", "IV", "V", "VI", "VII")):
        ax.text(g + 0.5, -0.2, roman, ha="center", fontsize=11, color=ORANGE)
    for r in range(1, 13):
        ax.text(-0.12, r - 0.5, str(r), ha="right", va="center", color=MUTED, fontsize=10)
    ax.text(-0.45, 6, "row", rotation=90, va="center", color=MUTED, fontsize=10)
    for (r, g), (symbol, weight) in cells.items():
        x, y = g - 1, r - 1
        empty = symbol == "—"
        changed = symbol in moved
        ax.add_patch(Rect((x + 0.05, y + 0.06), 0.9, 0.88, ec=ORANGE if empty else GRID,
                          fc=GRID if changed else BG, lw=1.6 if empty else 1, ls="--" if empty else "-"))
        ax.text(x + 0.5, y + 0.3, "?" if empty else symbol + (" *" if changed else ""), ha="center",
                va="center", fontsize=10.5, color=ORANGE if empty else TEXT, weight="bold")
        ax.text(x + 0.5, y + 0.71, f"{float(weight):g}", ha="center", va="center", fontsize=9.5,
                color=ORANGE if empty else TEXT)
    selenium, eka = at["Se"], (5, 3)
    assert selenium == (5, 6) and cells[eka] == ("—", 68)
    # frames on the four neighbors; two dots mark the cell between them
    for (r, g), color, ls in ((selenium, TEAL, "-"), (eka, ORANGE, (0, (2, 1.2)))):
        for nr, ng in ((r, g - 1), (r, g + 1), (r - 2, g), (r + 2, g)):
            assert (nr, ng) in cells
            ax.add_patch(Rect((ng - 1 + 0.01, nr - 1 + 0.02), 0.98, 0.96, fill=False, ec=color, lw=2.6, ls=ls))
        ax.plot(g - 0.83, r - 0.83, "o", color=color, ms=5)
        ax.plot(g - 0.17, r - 0.83, "o", color=color, ms=5)
    keys = ((dict(fc=BG, ec=ORANGE, ls="--"), "dashed, “?”: vacancy, with the printed weight"),
            (dict(fc=GRID, ec=GRID), "filled, *: weight or place changed by the law"),
            (dict(fc=BG, ec=TEAL, lw=2.6), "solid frames: the four neighbors of Se"),
            (dict(fc=BG, ec=ORANGE, lw=2.6, ls=(0, (2, 1.2))), "broken frames: the four neighbors of eka-aluminum (68)"))
    for i, (look, label) in enumerate(keys):
        ax.add_patch(Rect((-0.4, 12.3 + 0.6 * i), 0.45, 0.42, **look))
        ax.text(0.2, 12.51 + 0.6 * i, label, va="center", fontsize=10.5)
    save(fig, "table-two-map.svg")


def rule_errors():
    """25.5: errors of two rules on cells with printed weights, and the three later errors."""
    d, _, known = known_cells()
    average = lambda v: sum(v) / len(v)
    row = [(0, -1), (0, 1)]
    results = [d["rule_test"](known, off, average, False) for off in (row, row + [(-2, 0), (2, 0)])]
    assert [d["stats"]([e for e, _ in r])[::2] for r in results] == [(27, 0.88), (7, 1.94)]
    later = section("ep258_germanium")["errors"]
    lines = [(symbol, float(abs(F(e[4])))) for symbol, e in zip(("Ga", "Sc", "Ge"), later)]
    assert [v for _, v in lines] == [1.865, 1.0, 0.32]
    fig, (top, bottom) = figure(5.4, 2, sharex=True)
    for ax, result, title, color, marker in ((top, results[0], "mean of the two row neighbors, 27 cells", TEAL, "o"),
                                             (bottom, results[1], "mean of four neighbors, 7 cells", TEXT, "D")):
        stack = {}
        for error, symbol in sorted(result, key=lambda p: abs(p[0])):
            x = round(float(abs(error)) * 8) / 8
            k = stack[x] = stack.get(x, 0) + 1
            ax.plot(x, k - 1, marker, color=color, ms=6.5)
        worst = max(result, key=lambda p: abs(p[0]))
        x = round(float(abs(worst[0])) * 8) / 8
        ax.annotate(worst[1], (x, stack[x] - 1), xytext=(0, 8), textcoords="offset points", ha="center")
        ax.set_title(title, fontsize=11)
        ax.set_ylim(-0.6, max(stack.values()) + 1.6)
        ax.set_ylabel("cells")
        ax.yaxis.get_major_locator().set_params(integer=True)
        for symbol, value in lines:
            ax.axvline(value, color=ORANGE, lw=1.3, ls="--")
    for symbol, value in lines:
        top.text(value + 0.03, top.get_ylim()[1] - 0.2, f"{symbol}\n{value:g}", color=ORANGE, va="top", fontsize=10)
    bottom.set_xlim(-0.12, 2.95)
    bottom.set_xlabel("size of the error in atomic weight, without sign")
    save(fig, "rule-errors.svg")


def gallium_density():
    table = {name: (float(p), float(f)) for name, p, f, _, _ in section("ep258_germanium")["table"]}
    may = table["Ga density, May 1876"][1]
    french, september = table["Ga density, Sept 1876"]
    washed = table["Ga density, later"][1]
    german = table["Ga density, German 1871, May 1876"][0]
    mixture = float(said(6, r"de l['’]indium est (\d,\d)").group(1).replace(",", "."))
    assert (may, september, washed, french, german, mixture) == (4.7, 5.935, 5.956, 5.9, 6.0, 4.8)
    fig, ax = figure(4.8)
    for value, label, ls, color, va in ((german, f"predicted, German text: {german}", "-", ORANGE, "bottom"),
                                        (french, f"predicted, French note: {french}", "--", ORANGE, "top"),
                                        (mixture, f"Lecoq’s mean of Al and In: {mixture}", "-.", TEAL, "bottom")):
        ax.axhline(value, color=color, ls=ls, lw=1.5)
        ax.text(0.1, value + (0.02 if va == "bottom" else -0.025), label, color=color, va=va, fontsize=10.5)
    # months from January 1876: 1 May and 18 September
    x_may, x_sep = 4.0, 8.57
    ax.plot(x_may, may, "o", color=TEXT, ms=8)
    ax.plot(x_sep, september, "o", color=TEXT, ms=8)
    ax.plot(x_sep, washed, "D", color=TEXT, mfc=BG, ms=8)
    ax.text(x_may + 0.3, may, f"{may}  (64 mg)", va="center")
    ax.text(x_sep + 0.35, september - 0.04, f"{september}\n(58 cg)", va="top")
    ax.text(x_sep + 0.35, washed + 0.04, f"{washed}\nafter acid", va="bottom")
    ax.set_xlim(0, 12)
    ax.set_ylim(4.55, 6.2)
    ax.set_xticks([x_may, x_sep], ["1 May 1876", "18 September 1876"])
    ax.set_ylabel("density relative to water")
    save(fig, "gallium-density.svg")


def scandium_q():
    d = section("ep257_scandium")
    rows = printed_table(7, "| No. and deposit, g |")
    numbers = [int(r[0].split(";")[0]) for r in rows]
    values = [float(r[3]) for r in rows]
    assert values == [float(q) for _, _, q in d["nilson"]] and numbers == [13, 13, 17, 19, 20, 21]
    cleve = float(d["cleve_q"])
    assert abs(cleve - 45.94) < 0.005
    ytterbia = float(said(7, r"with (\d+) for ytterbia").group(1))
    assert ytterbia == 132
    fig, ax = figure(4.8)
    ax.axhline(ytterbia, color=TEAL, lw=1.5)
    ax.text(12.6, ytterbia + 1.5, f"ytterbia: {ytterbia:g}", color=TEAL)
    ax.axhline(cleve, color=ORANGE, lw=1.5, ls="--")
    ax.text(12.6, cleve + 1.5, f"Cleve’s scandia: {cleve:.2f}", color=ORANGE)
    ax.plot(numbers, values, "o", color=TEXT, ms=7)
    for n, v in zip(numbers[2:], values[2:]):
        ax.annotate(f"{v:.2f}", (n, v), xytext=(-7, -3), textcoords="offset points", ha="right", va="top",
                    fontsize=10)
    ax.annotate(f"{values[0]:.2f}\n{values[1]:.2f}", (13, values[0]), xytext=(2, -10), textcoords="offset points",
                ha="left", va="top", fontsize=10)
    ax.set_xlim(12.3, 21.8)
    ax.set_ylim(30, 143)
    ax.set_xticks([13, 17, 19, 20, 21])
    ax.set_xlabel("number of the decomposition of the nitrates")
    ax.set_ylabel("Q = molecular weight for RO")
    save(fig, "scandium-q.svg")


def found_over_predicted():
    table = section("ep258_germanium")["table"]
    printed = printed_table(8, "| Quantity | Printed | Found |")
    assert len(table) == len(printed) == 14
    labels = ["weight", "density, 1871 / May", "density, 1871 / Sept.", "density, 1875 / May",
              "density, 1875 / Sept.", "density, 1875 / washed", "weight", "oxide density", "weight",
              "density", "oxide density", "chloride, boiling °C", "chloride, density", "chloride, volume"]
    groups = (("Eka-aluminum: gallium", 0, 6, "o", ORANGE), ("Eka-boron: scandium", 6, 8, "s", TEXT),
              ("Eka-silicon: germanium", 8, 14, "D", TEAL))
    fig = plt.figure(figsize=(style.WIDTH, 8.6))
    ax = fig.add_axes((0.42, 0.37, 0.54, 0.60))
    ax.spines[["top", "right", "left"]].set_visible(False)
    y = 0
    ticks = []
    for title, start, stop, marker, color in groups:
        ax.text(-0.76, y, title, transform=ax.get_yaxis_transform(), color=color, weight="bold",
                va="center", fontsize=10.5)
        y += 1
        for (name, p, f, _, _), label in zip(table[start:stop], labels[start:stop]):
            ratio = float(F(f) / F(p))
            ax.plot([1, ratio], [y, y], color=GRID, lw=1.5)
            ax.plot(ratio, y, marker, color=color, ms=6.5)
            ticks.append((y, label))
            y += 1
    ax.axvline(1, color=TEXT, lw=1.2, ls="--")
    ax.set_yticks([t for t, _ in ticks], [s for _, s in ticks], fontsize=9.5)
    ax.tick_params(axis="y", length=0)
    ax.set_ylim(y - 0.4, -0.7)
    ax.set_xlim(0.76, 1.11)
    ax.set_xticks([0.8, 0.9, 1.0, 1.1])
    assert all(0.76 < float(F(f) / F(p)) < 1.11 for _, p, f, _, _ in table)
    ax.set_xlabel("found divided by predicted")
    failed = [(r"vacancy at weight (100)", "a place at weight {}"), (r"Ec at (175)", "Ec, weight {}"),
              (r"Dc at (220)", "Dc, weight {}"), (r"(EsAe₄)", "{}, an ethyl compound"),
              (r"(K₂EsF₆)", "{}, a potassium fluoride salt"), (r"atomic weight (212)", "Dt of 1889, weight {}")]
    items = [template.format(said(8, pattern).group(1)) for pattern, template in failed]
    tellurium = said(8, r"tables of 1871 print (\d+)").group(1)
    fig.text(0.03, 0.285, "Not found or not tested by 1889", color=ORANGE, weight="bold", fontsize=11)
    for i, item in enumerate(items):
        fig.text(0.05, 0.255 - 0.026 * i, "open:  " + item, fontsize=10.5)
    fig.text(0.05, 0.255 - 0.026 * len(items), f"not confirmed:  tellurium near {tellurium}", fontsize=10.5)
    save(fig, "found-predicted.svg")


DRAWINGS = (telluric_screw, other_helices, newlands_grid, permutation_histogram, weight_order, atomic_volumes,
            table_two_map, rule_errors, gallium_density, scandium_q, found_over_predicted)


def main():
    ARGS.output.mkdir(exist_ok=True)
    chosen = [d for d in DRAWINGS if not ARGS.only or d.__name__ in ARGS.only.split(",")]
    for draw in chosen:
        draw()
    print(f"{len(chosen)} figures computed, checked and written to {ARGS.output.name}: PASS")


if __name__ == "__main__":
    main()
