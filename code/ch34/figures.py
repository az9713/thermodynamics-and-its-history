"""Draw the Chapter 34 figures as dark SVG files.

Usage: python -X utf8 code/ch34/figures.py [output-folder] [--png FOLDER] [--only name,name]

The data are taken from the section scripts beside this file; each take is checked.
--png also writes each figure as a PNG 390 px wide, to look at it as a phone shows it.
"""

from argparse import ArgumentParser
from contextlib import redirect_stdout
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from math import comb, exp, log, pi
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve()
_parser = ArgumentParser(description=__doc__)
_parser.add_argument("output", nargs="?", type=Path, default=HERE.parents[2] / "ch34/fig")
_parser.add_argument("--png", type=Path)
_parser.add_argument("--only")
ARGS = _parser.parse_args()

_spec = spec_from_file_location("style", HERE.parents[1] / "ch28" / "figures.py")
sys.argv = sys.argv[:1]  # the style module reads argv[1]
style = module_from_spec(_spec)
_spec.loader.exec_module(style)
style.OUTPUT = ARGS.output
style.plt.rcParams["svg.hashsalt"] = "ch34"
plt, np, figure = style.plt, style.np, style.figure
TEXT, ORANGE, TEAL, MUTED, GRID, BG = style.TEXT, style.ORANGE, style.TEAL, style.MUTED, style.GRID, style.BG
ARROW = dict(arrowstyle="-|>", color=TEXT, lw=1.3, shrinkA=0, shrinkB=0, mutation_scale=12)


def save(fig, name):
    if ARGS.png:
        ARGS.png.mkdir(parents=True, exist_ok=True)
        close, plt.close = plt.close, lambda *_: None
        style.save(fig, name)
        fig.savefig(ARGS.png / name.replace(".svg", ".png"), dpi=390 / style.WIDTH)
        plt.close = close
        plt.close(fig)
    else:
        style.save(fig, name)


@cache
def section(name):
    """The names that a section script defines; its printed output is dropped."""
    with redirect_stdout(StringIO()) as out:
        names = runpy.run_path(str(HERE.parent / f"{name}.py"))
    assert "FAIL" not in out.getvalue(), name
    return names


def mode_points():
    """34.1, the count of (34.2): a flat section, two of the three whole numbers. Computed here."""
    R, h = 8.0, 2.0
    points = [(a, b) for a in range(1, 11) for b in range(1, 11)]
    inside = [(a, b) for a, b in points if a * a + b * b <= R * R]
    shell = [(a, b) for a, b in points if R * R < a * a + b * b <= (R + h) ** 2]
    inner = R - 3 ** 0.5  # the radius of the proof in space
    for x in np.linspace(0.05, inner, 60):  # the squares cover the smaller quarter disc
        for y in np.linspace(0.05, inner, 60):
            if x * x + y * y <= inner * inner:
                assert (int(np.ceil(x)), int(np.ceil(y))) in inside
    fig = plt.figure(figsize=(style.WIDTH, 5.25))
    ax = fig.add_axes((0.11, 0.1, 0.86, 0.84))
    for a, b in inside:
        ax.add_patch(plt.Rectangle((a - 1, b - 1), 1, 1, fc=GRID, ec=MUTED, lw=0.8))
    for r, color, ls in ((inner, TEAL, "--"), (R, ORANGE, "-"), (R + h, ORANGE, "-")):
        t = np.linspace(0, pi / 2, 200)
        ax.plot(r * np.cos(t), r * np.sin(t), color=color, ls=ls, lw=2)
    ax.plot(*zip(*inside), "o", color=TEXT, ms=4.5, label="points up to $R$")
    ax.plot(*zip(*shell), "D", color=ORANGE, ms=5, mfc=BG, label="points in the shell")
    ax.text(6.5, 0.4, "$R-\\sqrt{3}$", color=TEAL, ha="right", fontsize=11,
            bbox=dict(fc=GRID, ec="none", pad=1))
    ax.text(8.05, -0.55, "$R$", color=ORANGE, ha="center", va="top", fontsize=12)
    ax.text(10, -0.55, "$R+h$", color=ORANGE, ha="center", va="top", fontsize=12)
    ax.set_xlim(0, 10.6)
    ax.set_ylim(0, 10.6)
    ax.set_aspect("equal")
    ax.set_xticks([0, 2, 4, 6])
    ax.set_yticks([0, 2, 4, 6, 8, 10])
    ax.set_xlabel("whole number $m_1$")
    ax.set_ylabel("whole number $m_2$")
    ax.set_title("The count with two whole numbers", fontsize=11)
    ax.legend(loc="upper right", fontsize=9.5)
    save(fig, "mode-points.svg")


def isochromate():
    """34.2: intensity at 12.3 microns against temperature; observed and Wien columns of Table III."""
    d = section("ep342_longwaves")
    TS, TAB = d["TS"], d["TAB"]
    assert d["LAM"][0] == 12.3 and TS == (287, 373, 700, 1095, 1200, 1492, 1650)
    observed = [row[0][0] for row in TAB]
    wien = [row[3][0] for row in TAB]
    assert observed == [.040, .099, .49, 1.11, 1.29, 1.78, 1.96]
    assert wien == [.039, .107, .47, .85, .93, 1.11, 1.23]
    c = d["cst"](5, 1)
    assert c == 14700
    factor = exp(c / (12.3 * 287))
    assert abs(factor - 64.3) < .1
    limit = factor * wien[0]
    T = np.linspace(250, 2000, 400)
    curve = wien[0] * np.exp(c / 12.3 * (1 / 287 - 1 / T))
    fig, ax = figure(5.4)
    ax.axhline(limit, color=TEAL, ls="-.", lw=1.5)
    ax.text(260, limit + 0.05, f"Wien’s limit as $T$ grows without end: {limit:.1f}", color=TEAL, fontsize=10)
    ax.plot(T, curve, color=TEAL, ls="--", lw=1.6)
    ax.plot(TS, wien, "s", color=TEAL, ms=6, mfc=BG)
    ax.plot(TS, observed, "o", color=ORANGE, ms=7)
    ax.annotate("observed", (1492, 1.78), (1180, 2.05), color=ORANGE, ha="center",
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    ax.text(1650, 0.78, "Wien\n(squares and\ndashed curve)", color=TEAL, ha="center", va="top", fontsize=10)
    ax.set_xlim(250, 2000)
    ax.set_ylim(0, 2.85)
    ax.set_xlabel("absolute temperature (degrees)")
    ax.set_ylabel("intensity at 12.3 μm (the authors’ units)")
    save(fig, "isochromate-12um.svg")


def reciprocal_curvature():
    """34.3: -1/S'' against U as a line, a parabola and their sum, from S of the section script."""
    d = section("ep343_formula")
    S, d2, kap, beta = d["S"], d["d2"], d["kap"], d["beta"]
    for y in (0.3, 1.0, 2.2):  # -1/S'' in units of beta^2/kappa
        assert abs(-1 / d2(S, y * beta) * kap / beta ** 2 - (y + y * y)) < 1e-3
    x = np.linspace(0, 2.4, 300)
    fig, ax = figure(5.4)
    ax.plot(x, x + x * x, color=ORANGE, lw=2.4)
    ax.plot(x, x * x, color=TEAL, lw=2, ls="--")
    ax.plot(x, x, color=TEXT, lw=1.8, ls=":")
    ax.plot(1, 1, "o", color=TEXT, ms=7, mfc=BG)
    ax.axvline(1, color=MUTED, lw=1, ls=":")
    ax.text(1.55, 5.6, "sum:\nPlanck’s\nchoice", color=ORANGE, ha="right", fontsize=10)
    ax.text(2.45, 3.3, "parabola $U^2/\\kappa$\n(long waves)", color=TEAL, ha="right", va="top", fontsize=10)
    ax.text(2.45, 1.35, "line $\\beta U/\\kappa$\n(Wien)", color=TEXT, ha="right", va="top", fontsize=10)
    ax.text(1.05, 0.25, "cross at $U = \\beta$", fontsize=10)
    ax.set_xlim(0, 2.5)
    ax.set_ylim(0, 8.4)
    ax.set_xlabel("energy of one resonator $U$, in units of $\\beta$")
    ax.set_ylabel("$-1/S''$, in units of $\\beta^2/\\kappa$")
    save(fig, "reciprocal-curvature.svg")


def five_formulas():
    """34.4: the five formulas against the seven readings at 51.2 microns, and formula minus reading."""
    d = section("ep344_five")
    col, SALT, TT, obs = d["col"], d["SALT"], d["TT"], d["OBS_S"]
    assert SALT == [(51.2, 1.0)] and TT == (85, 193, 523, 773, 1023, 1523, 1773)
    assert [obs[t] for t in TT] == [-20.6, -11.8, 31.0, 64.5, 98.1, 164.5, 196.8]
    look = {"Wien": (MUTED, ":", "x"), "Thiesen": (MUTED, (0, (6, 1.5, 1, 1.5, 1, 1.5)), "+"), "Rayleigh": (TEAL, "--", "s"),
            "LJ": (TEXT, "-.", "^"), "Planck": (ORANGE, "-", "D")}
    label = {"LJ": "Lummer and Jahnke"}
    T = np.linspace(85, 1800, 300)
    fig, axes = figure(8.4, 2, sharex=True, height_ratios=[1.25, 1])
    top, low = axes
    for name, (color, ls, _) in look.items():
        top.plot(T, [col(name, SALT, t) for t in T], color=color, ls=ls, lw=1.7, label=label.get(name, name))
    top.plot(TT, [obs[t] for t in TT], "o", color=TEXT, mfc=BG, ms=7, label="observed")
    top.set_ylim(-40, 225)
    top.set_ylabel("deflection (132 at 1273 degrees)")
    top.set_title("The five formulas and the readings", fontsize=11)
    top.legend(loc="upper left", fontsize=9.5)
    for name in ("Rayleigh", "LJ", "Planck"):
        color, ls, marker = look[name]
        low.plot(TT, [col(name, SALT, t) - obs[t] for t in TT], color=color, ls=ls, marker=marker, lw=1.4,
                 ms=6, label=label.get(name, name))
    low.axhline(0, color=MUTED, lw=1)
    low.set_ylim(-5, 8.5)
    low.set_ylabel("formula minus reading")
    low.set_title("The three closest, enlarged", fontsize=11)
    low.legend(loc="upper right", fontsize=9.5)
    low.set_xlim(0, 1850)
    low.set_xlabel("absolute temperature (degrees)")
    for name in ("Rayleigh", "LJ", "Planck"):
        assert all(-5 < col(name, SALT, t) - obs[t] < 6 for t in TT), name
    worst = {n: max((col(n, SALT, t) - obs[t] for t in TT), key=abs) for n in ("Wien", "Thiesen")}
    print(f"     off the lower panel, largest difference: {worst}")
    save(fig, "five-formulas-51um.svg")


def complexions():
    """34.5: the 15 complexions of 3 resonators and 4 elements, in the four rows of figures."""
    d = section("ep345_count")
    words, rows = d["words"], d["rows"]
    assert len(words) == 15 and rows == {(4, 0, 0): 3, (3, 1, 0): 6, (2, 2, 0): 3, (2, 1, 1): 3}
    fig = plt.figure(figsize=(style.WIDTH, 6.6))
    ax = fig.add_axes((0, 0.03, 1, 0.97))
    ax.set_xlim(0, 12)
    ax.set_ylim(16.6, 0)
    ax.axis("off")
    ax.text(0.3, 0.6, "dot: one element      bar: wall between two resonators", fontsize=10.5)
    y = 1.9
    for row, count in rows.items():
        group = sorted((w for w in words if tuple(sorted(w, reverse=True)) == row), reverse=True)
        assert len(group) == count
        ax.plot([0.3, 11.7], [y - 0.75, y - 0.75], color=GRID, lw=1)
        ax.text(0.3, y, f"figures {', '.join(map(str, row))}:  {count} complexions", color=ORANGE, fontsize=11)
        y += 1.1
        for i, word in enumerate(group):
            x = 0.5 + 4.0 * (i % 3)
            line = y + 1.55 * (i // 3)
            slot = 0
            for j, n in enumerate(word):
                for _ in range(n):
                    ax.plot(x + 0.48 * slot, line, "o", color=TEXT, ms=7)
                    slot += 1
                if j < 2:
                    ax.plot([x + 0.48 * slot] * 2, [line - 0.33, line + 0.33], color=TEAL, lw=2.4)
                    slot += 1
            ax.text(x + 1.2, line + 0.7, "  ".join(map(str, word)), ha="center", va="center",
                    color=MUTED, fontsize=10)
        y += 1.55 * ((count + 2) // 3) + 0.65
    save(fig, "fifteen-complexions.svg")


def staircase():
    """34.5, this book's step: Pr(n) of (34.254) for N = 10, P = 100 and of (34.255) for x = 10."""
    d = section("ep345_count")
    p, x = d["p"], d["x"]
    assert x == 10
    n = np.arange(0, 41)
    exact = [p(int(i), 10, 100) for i in n]
    geo = d["geo"][:41]
    assert abs(exact[0] - 9 / 109) < 1e-12 and abs(geo[0] - 1 / 11) < 1e-12
    fig, ax = figure(4.8)
    ax.step(n, geo, where="mid", color=ORANGE, lw=1.8, label="many resonators, $x = 10$ (34.255)")
    ax.plot(n, exact, "o", color=TEAL, ms=3.8, label="exact, $N = 10$, $P = 100$ (34.254)")
    ax.set_xlim(-1, 41)
    ax.set_ylim(0, 0.12)
    ax.legend(loc="upper right", fontsize=9.5)
    ax.set_xlabel("number of elements $n$ on one resonator")
    ax.set_ylabel("probability Pr($n$)")
    save(fig, "staircase.svg")


def entropy_scaling():
    """34.6: S against U at three frequencies, and the one curve against U/nu."""
    d = section("ep346_element")
    g = d["g"]
    assert abs(g(1.0) - 2 * log(2)) < 1e-12
    x = np.linspace(0.002, 6, 400)  # U / (h nu_0)
    fig, axes = figure(7.0, 2)
    for m, color, ls in ((1, ORANGE, "-"), (2, TEAL, "--"), (3, TEXT, ":")):
        y = [g(v / m) for v in x]
        axes[0].plot(x, y, color=color, ls=ls, lw=2)
        name = "$\\nu = \\nu_0$" if m == 1 else f"$\\nu = {m}\\nu_0$"
        axes[0].text(6.15, y[-1], name, color=color, va="center", fontsize=10.5)
    axes[0].set_xlim(0, 7.4)
    axes[0].set_ylim(0, 3.2)
    axes[0].set_title("Three frequencies, three curves", fontsize=11)
    axes[0].set_xlabel("energy $U$, in units of $h\\nu_0$")
    axes[0].set_ylabel("$S$, in units of $k$")
    axes[1].plot(x, [g(v) for v in x], color=ORANGE, lw=2)
    for m, color, marker in ((1, ORANGE, "o"), (2, TEAL, "s"), (3, TEXT, "^")):
        points = np.arange(0.4 * m, 6, 1.5)
        axes[1].plot(points, [g(v) for v in points], marker, color=color, ms=7, mfc=BG,
                     label="$\\nu_0$" if m == 1 else f"${m}\\nu_0$")
    axes[1].set_xlim(0, 7.4)
    axes[1].set_ylim(0, 3.2)
    axes[1].set_title("Against $U/\\nu$: one curve", fontsize=11)
    axes[1].set_xlabel("$U/\\nu$, in units of $h$")
    axes[1].set_ylabel("$S$, in units of $k$")
    axes[1].legend(loc="lower right", title="points of", fontsize=9.5)
    save(fig, "entropy-scaling.svg")


def rings():
    """34.6, section 150 of the book of 1906: ellipses U = n h nu in the plane (f, p), scaled to circles of radius sqrt(n)."""
    d = section("ep346_element")
    assert abs(d["area"] / (d["U"] / d["nu"]) - 1) < 1e-12  # area of the ellipse is U/nu
    fig, ax = figure(4.3)
    for n in (4, 3, 2, 1):
        ax.add_patch(plt.Circle((0, 0), n ** 0.5, fc=GRID if n % 2 == 0 else BG, ec=TEXT, lw=1.4))
    for n, angle, height in ((1, 55, 1.65), (2, 22, 0.75), (3, -10, -0.35), (4, -40, -1.45)):
        a = np.radians(angle)
        r = n ** 0.5
        label = "$U = h\\nu$" if n == 1 else f"$U = {n}h\\nu$"
        ax.annotate(label, (r * np.cos(a), r * np.sin(a)), (2.5, height), va="center",
                    fontsize=10.5, arrowprops=dict(arrowstyle="-", color=ORANGE, lw=1))
    ax.plot(0, 0, "+", color=TEXT, ms=9)
    ax.set_xlim(-2.2, 3.7)
    ax.set_ylim(-2.2, 2.2)
    ax.set_aspect("equal")
    ax.set_xticks([0], ["0"])
    ax.set_yticks([0], ["0"])
    ax.spines[["left", "bottom"]].set_visible(False)
    ax.set_xlabel("moment $f$ (scaled)")
    ax.set_ylabel("impulse $p = L\\,df/dt$ (scaled)")
    ax.set_title("Rings of equal area $h$", fontsize=11)
    save(fig, "rings-1906.svg")


def two_lines():
    """34.7: the two relations between h and k on logarithmic scales, equal length for equal ratios."""
    d = section("ep347_constants")
    u1, X, r, h, k = d["hk"](7.31e5, .294)
    assert abs(h * 1e27 - 6.5485) < 5e-5 and abs(k * 1e16 - 1.3458) < 5e-5
    hm, km = d["hm"], d["km"]
    assert hm == 6.62607015e-27 and km == 1.380649e-16
    hs = np.linspace(6.30, 6.80, 100) * 1e-27
    fig, ax = figure(5.6)
    ax.loglog(hs * 1e27, (X * hs ** 3) ** 0.25 * 1e16, color=ORANGE, lw=2)
    ax.loglog(hs * 1e27, hs / r * 1e16, color=TEAL, lw=2, ls="--")
    ax.plot(h * 1e27, k * 1e16, "o", color=TEXT, ms=8)
    ax.plot(hm * 1e27, km * 1e16, "D", color=TEXT, ms=8, mfc=BG)
    ax.annotate(f"crossing:\n$h$ = {h * 1e27:.4f}\n$k$ = {k * 1e16:.4f}", (h * 1e27, k * 1e16), (6.60, 1.317),
                fontsize=10, arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    ax.text(hm * 1e27, km * 1e16 + 0.004, "present values", ha="center", va="bottom", fontsize=10)
    ax.text(6.31, 1.335, "from the emission:\n$k^4/h^3$ fixed\n(slope 3/4)", color=ORANGE, va="bottom", fontsize=10)
    ax.text(6.42, 1.296, "from the maximum:\n$h/k$ fixed\n(slope 1)", color=TEAL, va="center", fontsize=10)
    xlim, ylim = (6.30, 6.80), (1.28, 1.40)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_box_aspect(log(ylim[1] / ylim[0]) / log(xlim[1] / xlim[0]))
    ax.xaxis.set_minor_formatter(plt.NullFormatter())
    ax.yaxis.set_minor_formatter(plt.NullFormatter())
    ax.set_xticks([6.3, 6.4, 6.5, 6.6, 6.7, 6.8], ["6.3", "6.4", "6.5", "6.6", "6.7", "6.8"])
    ax.set_yticks([1.28, 1.30, 1.32, 1.34, 1.36, 1.38, 1.40], ["1.28", "1.30", "1.32", "1.34", "1.36", "1.38", "1.40"])
    ax.set_xlabel("$h$  ($10^{-27}$ erg s), logarithmic")
    ax.set_ylabel("$k$  ($10^{-16}$ erg/degree), logarithmic")
    save(fig, "h-k-two-lines.svg")


def chain():
    """34.8: from k to the molecules and the charge, each outside input at its arrow."""
    d = section("ep348_atoms")
    k, R, w, n0, al, e = (d[n] for n in ("k", "R", "w", "n0", "al", "e"))
    got = f"{k * 1e16:.3f} {w * 1e24:.2f} {1 / w / 1e23:.3f} {1.01 * w * 1e24:.3f} {n0 / 1e19:.2f} {al * 1e16:.2f} {e * 1e10:.2f}"
    assert got == "1.346 1.62 6.175 1.636 2.76 2.02 4.69", got
    assert R == 8.31e7
    fig = plt.figure(figsize=(style.WIDTH, 7.6))
    ax = fig.add_axes((0, 0.02, 1, 0.98))
    ax.set_xlim(0, 10)
    ax.set_ylim(15.8, 0)
    ax.axis("off")

    def box(x, y, text, color=TEXT, width=4.6):
        ax.add_patch(plt.Rectangle((x, y), width, 1.3, fc=BG, ec=color, lw=1.6))
        ax.text(x + width / 2, y + 0.65, text, ha="center", va="center", fontsize=10.5)

    def arrow(start, end):
        ax.annotate("", end, start, arrowprops=ARROW)

    box(2.7, 0.3, f"from radiation alone\n$k$ = {k * 1e16:.3f}·10$^{{-16}}$ erg/degree", ORANGE)
    arrow((4.0, 1.6), (4.0, 3.4))
    ax.text(4.2, 2.5, "÷ $R$ = 8.31·10$^7$\n(gas measurements)", fontsize=10, va="center", color=TEAL)
    box(1.4, 3.4, f"mass ratio, molecule to gram-molecule\n$\\omega = k/R$ = {w * 1e24:.2f}·10$^{{-24}}$", width=7.2)
    ax.plot([1.4, 0.4, 0.4], [4.05, 4.05, 13.1], color=TEXT, lw=1.3)
    for y, note, text in (
            (5.6, "reciprocal, no input", f"molecules in a gram-molecule\n$1/\\omega$ = {1 / w / 1e23:.3f}·10$^{{23}}$"),
            (7.8, "H = 1.01 (chemistry)", f"mass of a hydrogen atom\n1.01 $\\omega$ = {1.01 * w * 1e24:.3f}·10$^{{-24}}$ g"),
            (10.0, "pressure of 1 atmosphere; $T$ = 273", f"molecules in 1 cm$^3$\n$n_0$ = {n0 / 1e19:.2f}·10$^{{19}}$"),
            (12.2, "charge of a gram-ion, 9654 emu; $c$", f"elementary charge\n$e$ = {e * 1e10:.2f}·10$^{{-10}}$ esu")):
        arrow((0.4, y + 0.9), (1.4, y + 0.9))
        ax.text(1.4, y + 0.02, note, fontsize=10, color=TEAL, va="center")
        box(1.4, y + 0.25, text, width=6.2)
    ax.plot([7.3, 9.4, 9.4], [0.95, 0.95, 14.6], color=TEXT, lw=1.3, ls="--")
    arrow((9.4, 14.6), (7.9, 14.6))
    box(3.0, 14.1, f"one atom’s energy per degree\n$\\alpha = 3k/2$ = {al * 1e16:.2f}·10$^{{-16}}$", width=4.9)
    ax.text(9.15, 13.2, "× 3/2\n(kinetic\ntheory)", fontsize=10, color=TEAL, ha="right", va="center")
    save(fig, "chain-k-to-e.svg")


FIGURES = (mode_points, isochromate, reciprocal_curvature, five_formulas, complexions, staircase, entropy_scaling, rings,
           two_lines, chain)

if __name__ == "__main__":
    ARGS.output.mkdir(parents=True, exist_ok=True)
    wanted = ARGS.only.split(",") if ARGS.only else None
    for draw in FIGURES:
        if not wanted or draw.__name__ in wanted:
            draw()
            print(draw.__name__, "PASS")
