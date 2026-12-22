"""Draw the Chapter 30 figures as dark SVG files.

Usage: python -X utf8 code/ch30/figures.py [output-folder]

The data are taken from the section scripts beside this file; each take is checked.
"""

from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from math import exp, log
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve()
_spec = spec_from_file_location("style", HERE.parents[1] / "ch28" / "figures.py")
style = module_from_spec(_spec)
_spec.loader.exec_module(style)
style.OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[2] / "ch30/fig"
style.plt.rcParams["svg.hashsalt"] = "ch30"
plt, np, figure, save = style.plt, style.np, style.figure, style.save
TEXT, ORANGE, TEAL, MUTED, GRID = style.TEXT, style.ORANGE, style.TEAL, style.MUTED, style.GRID


def section(name):
    """The names that a section script defines; its printed output is dropped."""
    with redirect_stdout(StringIO()):
        return runpy.run_path(str(HERE.parent / f"{name}.py"))


def arrow(ax, start, end, colour, width=1.8):
    ax.annotate("", end, start, arrowprops=dict(arrowstyle="-|>", color=colour, lw=width,
                                                shrinkA=0, shrinkB=0, mutation_scale=12))


def blank(ax, width, height):
    ax.axis("off")
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)


def transport_cell():
    five = section("ep301_active")["five"]       # Hittorf's five dilute values, per cent for the cation
    cation = round(sum(five) / len(five), 1) / 100
    anion = round(1 - cation, 3)
    assert cation == 0.474 and anion == 0.526
    fig, ax = figure(5.4)
    blank(ax, 30, 20)
    ax.add_patch(plt.Rectangle((0.5, 7), 29, 8, fill=False, ec=MUTED, lw=1.4))
    for x in (10.2, 19.8):
        ax.plot([x, x], [7, 15], color=GRID, lw=1.4, ls=(0, (4, 3)))
    for x, label in ((0.9, "cathode (−)"), (29.1, "anode (+)")):
        ax.plot([x, x], [8, 14], color=TEXT, lw=5, solid_capstyle="butt")
        ax.text(x, 15.5, label, ha="left" if x < 15 else "right", va="bottom", fontsize=10)
    for x, name in ((5.3, "cathode part"), (15, "middle"), (24.7, "anode part")):
        ax.text(x, 17.3, name, ha="center", fontsize=11, weight="bold")
    for x in (10.2, 19.8):
        arrow(ax, (x + 2.2, 13), (x - 2.2, 13), ORANGE)
        ax.text(x, 13.4, f"Ag⁺ {cation:.3f}", ha="center", va="bottom", color=ORANGE, fontsize=10)
        arrow(ax, (x - 2.2, 9.5), (x + 2.2, 9.5), TEAL)
        ax.text(x, 9.0, f"NO₃⁻ {anion:.3f}", ha="center", va="top", color=TEAL, fontsize=10)
    ax.text(1.5, 11.2, "1 Ag\nplates out", va="center", fontsize=9.5)
    ax.text(28.5, 11.2, "1 Ag\ndissolves", va="center", ha="right", fontsize=9.5)
    for x, change in ((5.3, f"−{anion:.3f}"), (15, "0"), (24.7, f"+{anion:.3f}")):
        ax.text(x, 5.6, f"salt\n{change}", ha="center", va="top", fontsize=11)
    ax.text(15, 1.6, "moles for one mole of charge\nsilver nitrate, silver electrodes", ha="center",
            fontsize=10, color=MUTED)
    save(fig, "transport-cell.svg")


def two_columns():
    data = section("ep303_table")
    both = data["both"]
    assert len(both) == 86
    fig, ax = figure(5.6)
    ax.plot([0.65, 2.85], [0.65, 2.85], color=MUTED, lw=1.1, label="equal values")
    for code, label, marker, colour in (("S", "salts", "o", ORANGE), ("A", "acids", "s", TEAL),
                                        ("B", "bases", "^", TEXT), ("N", "non-conductors", "x", MUTED)):
        rows = [r for r in both if r["c"] == code]
        ax.plot([r["ic"] for r in rows], [r["tf"] for r in rows], marker, ls="", color=colour,
                mfc="none", ms=6.5, mew=1.3, label=f"{label} ({len(rows)})")
    by = {r["f"]: r for r in both}
    for formula, text, offset, side in (("H3PO4", "H₃PO₄", (8, -4), "left"), ("H2SiF6", "H₂SiF₆", (-8, -2), "right")):
        r = by[formula]
        assert abs(r["tf"] - r["ic"]) > 0.6
        ax.annotate(text, (r["ic"], r["tf"]), offset, textcoords="offset points", fontsize=10, ha=side)
    ax.set_xlabel("i from conductivity")
    ax.set_ylabel("i from freezing point")
    ax.set_xlim(0.65, 2.85)
    ax.set_ylim(0.65, 3.35)
    assert all(0.7 < r["ic"] < 2.8 and 0.7 < r["tf"] < 2.85 for r in both)     # no marker on an edge, none under the legend
    ax.set_aspect("equal", adjustable="box")
    ax.legend(loc="upper left", ncols=2, fontsize=9.5, handletextpad=0.3, columnspacing=0.8)
    save(fig, "two-columns.svg")


def fraction_concentration():
    tables = section("ep305_dilution")["T"]
    fig, ax = figure(4.8)
    c = np.logspace(-4, 0, 300)
    for key, name, marker, colour, line in (
            ("chloroisocrotonic", "chloroisocrotonic", "o", ORANGE, "-"),
            ("angelic", "angelic", "^", TEXT, "-."),
            ("acetic", "acetic", "s", TEAL, "--")):
        _, rows = tables[key]
        K = sum(r[3] for r in rows) / len(rows) * 1e-4      # printed C uses m in per cent, v in liters
        alpha = (-K + np.sqrt(K * K + 4 * K * c)) / (2 * c)
        exponent = int(np.floor(np.log10(K)))
        ax.plot(c, alpha, color=colour, ls=line,
                label=f"{name}, K = {K / 10 ** exponent:.2f}·10{str(exponent).translate(str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))}")
        ax.plot([1 / v for v, *_ in rows], [r[2] / 100 for r in rows], marker, ls="", color=colour, mfc="none", ms=6)
        assert max(abs((-K + (K * K + 4 * K / v) ** 0.5) * v / 2 - m / 100) / (m / 100) for v, _, m, _ in rows) < 0.02
    ax.set_xscale("log")
    ax.set_xlim(1e-4, 1)
    ax.set_ylim(0, 1.45)
    ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1])
    ax.set_xlabel("concentration c  (mol/L)")
    ax.set_ylabel("split fraction α")
    ax.legend(loc="upper right", title="lines: dilution law; points: 1888", title_fontsize=9.5, fontsize=9.5)
    save(fig, "dilution-law.svg")


def two_ions():
    data = section("ep306_diffusion")
    u, v = data["U"]["H"], data["V"]["Cl"]
    common = 2 * u * v / (u + v)
    assert (u, v, common) == (315, 63, 105)
    scale = 0.052
    fig, (alone, together) = figure(5.6, 2)

    def panel(ax, title, speeds, notes):
        blank(ax, 30, 12)
        ax.text(0, 11.4, title, fontsize=10.5, weight="bold", va="top")
        for y, name, speed, colour, note in ((6.6, "H⁺", speeds[0], ORANGE, notes[0]),
                                             (2.8, "Cl⁻", speeds[1], TEAL, notes[1])):
            ax.plot(4, y, "o", ms=24, mfc="none", mec=colour, mew=1.6)
            ax.text(4, y, name, ha="center", va="center", color=colour, fontsize=10)
            arrow(ax, (6, y), (6 + speed * scale, y), colour, 2.4)
            ax.text(6, y + 0.55, note, fontsize=9.5, va="bottom")

    panel(alone, "each alone, same push", (u, v), (f"speed {u}", f"speed {v}"))
    panel(together, "together, no electric current", (common, common),
          (f"speed {common:.0f}: the field holds H⁺ back", f"speed {common:.0f}: the field drives Cl⁻ on"))
    together.annotate("", (28, 0.4), (4, 0.4), arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.2))
    together.text(4, -0.2, "more HCl", fontsize=9.5, va="top", color=MUTED)
    together.text(28, -0.2, "less HCl (becomes +)", fontsize=9.5, va="top", ha="right", color=MUTED)
    save(fig, "two-ions.svg")


def cell_voltages():
    data = section("ep307_cell")
    silver = [1000 * data[n] for n in ("el", "jn")]
    calomel = [1000 * data[n] for n in ("el_c", "jn_c")]
    assert abs(silver[0] + 57.74) < 0.05 and abs(calomel[1] - 38.6) < 0.1
    fig, (scheme, plot) = figure(6.6, 2, gridspec_kw={"height_ratios": [1, 1.35]})
    blank(scheme, 30, 14)
    scheme.add_patch(plt.Rectangle((2, 2), 26, 7, fill=False, ec=MUTED, lw=1.4))
    scheme.plot([15, 15], [2, 9], color=GRID, lw=1.6, ls=(0, (4, 3)))
    for x, name in ((4, "electrode I"), (26, "electrode II")):
        scheme.plot([x, x], [3, 11], color=TEXT, lw=5, solid_capstyle="butt")
        scheme.text(x, 11.5, name, ha="center", va="bottom", fontsize=10)
    scheme.text(9.5, 5.5, "solution I\n$c_{\\rm I}$", ha="center", va="center", fontsize=10)
    scheme.text(20.5, 5.5, "solution II\n$c_{\\rm II}$", ha="center", va="center", fontsize=10)
    for x, label, colour in ((4.2, "1", ORANGE), (15, "2", TEAL), (25.8, "3", ORANGE)):
        scheme.plot(x, 8.0, "o", ms=17, mfc=style.BG, mec=colour, mew=1.6, zorder=3)
        scheme.text(x, 8.0, label, ha="center", va="center", fontsize=10, zorder=4)
    scheme.text(15, 0.9, "1, 3: electrode voltages    2: junction", ha="center", va="top", fontsize=10)

    names = ["1 + 3", "2", "cell"]
    for offset, values, colour, hatch, label in (
            (-0.2, silver, ORANGE, "", "Ag cell, AgNO₃ 0.1 and 0.01"),
            (0.2, calomel, TEAL, "///", "calomel cell, HCl 10 : 1")):
        heights = [*values, sum(values)]
        x = np.arange(3) + offset
        plot.bar(x, heights, 0.36, color=style.BG, edgecolor=colour, hatch=hatch, lw=1.5, label=label)
        for at, h in zip(x, heights):
            plot.text(at, h + (3 if h > 0 else -3), f"{h:+.1f}", ha="center", va="bottom" if h > 0 else "top",
                      fontsize=10)
    plot.axhline(0, color=MUTED, lw=1)
    plot.set_xticks(range(3), names)
    plot.set_ylabel("voltage (mV), 18 °C")
    plot.set_ylim(-85, 180)
    plot.legend(loc="upper left", fontsize=9.5)
    save(fig, "cell-voltages.svg")


def rate_temperature():
    data = section("ep308_rate")
    T, hood_t, hood_k = data["T"], data["HT"], data["HR"]
    name, _, t0, k0, A, rows = data["S"][6]
    _, _, h0, hk, hA, _ = data["S"][0]
    formula, hood = data["arr1"], data["hood_f"]
    factor = round(hood(11) / hood(10), 3)
    assert len(hood_t) == 19 and name.startswith("6") and A == 13060 and len(rows) == 7
    fig, (top, middle, bottom) = figure(8.4, 3, gridspec_kw={"height_ratios": [1.35, 1.35, 1]})
    t = np.linspace(10, 32, 100)
    inverse = [1000 / T(x) for x in t]
    top.plot(inverse, [log(formula(x)) for x in t], color=TEAL, label=f"formula, A = {hA} K")
    top.plot(inverse, [log(hood(x)) for x in t], color=TEXT, ls="--", label=f"Hood: {factor} per degree")
    top.plot([1000 / T(x) for x in hood_t], [log(k) for k in hood_k], "o", color=ORANGE, mfc="none", ms=5,
             label="Hood, 19 rows")
    top.set_ylabel("ln k (relative)")
    top.set_xlabel("1000 / T  (1/K)")
    top.legend(loc="upper right", fontsize=9.5)

    x = np.array([1000 / T(c) for c, _ in rows])
    y = np.array([log(k) for _, k in rows])
    slope, start = np.polyfit(x, y, 1)
    residual = y - (start + slope * x)
    assert residual[0] > 0 and residual[-1] > 0 and residual.min() < 0      # convex
    span = np.linspace(x.min(), x.max(), 100)
    middle.plot(span, start + slope * span, color=TEAL, label="best straight line")
    middle.plot(x, y, "s", color=ORANGE, mfc="none", ms=6, label="sodium chloroacetate")
    middle.set_ylabel("ln k")
    middle.legend(loc="upper right", fontsize=9.5)
    bottom.axhline(0, color=TEAL, lw=1.4)
    bottom.plot(x, residual, "s-", color=ORANGE, mfc="none", ms=6, lw=1)
    bottom.set_ylabel("point − line")
    bottom.set_xlabel("1000 / T  (1/K)")
    middle.sharex(bottom)
    save(fig, "rate-temperature.svg")


DRAW = (transport_cell, two_columns, fraction_concentration, two_ions, cell_voltages, rate_temperature)


def main():
    style.OUTPUT.mkdir(parents=True, exist_ok=True)
    for draw in DRAW:
        draw()
    print(f"{len(DRAW)} figures drawn from the section data and checked, written to {style.OUTPUT}: PASS")


if __name__ == "__main__":
    main()
