"""Draw the Chapter 33 figures as dark SVG files.

Usage: python -X utf8 code/ch33/figures.py [output-folder] [--png FOLDER] [--only name,name]

The data are taken from the section scripts beside this file; each take is checked.
--png also writes each figure as a PNG 390 px wide, to look at it as a phone shows it.
"""

from argparse import ArgumentParser
from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from pathlib import Path
import runpy

HERE = Path(__file__).resolve()
_parser = ArgumentParser(description=__doc__)
_parser.add_argument("output", nargs="?", type=Path, default=HERE.parents[2] / "ch33/fig")
_parser.add_argument("--png", type=Path)
_parser.add_argument("--only")
ARGS = _parser.parse_args()

_spec = spec_from_file_location("style", HERE.parents[1] / "ch28" / "figures.py")
import sys
sys.argv = sys.argv[:1]  # the style module reads argv[1]
style = module_from_spec(_spec)
_spec.loader.exec_module(style)
style.OUTPUT = ARGS.output
style.plt.rcParams["svg.hashsalt"] = "ch33"
plt, np, figure = style.plt, style.np, style.figure
TEXT, ORANGE, TEAL, MUTED, GRID, BG = style.TEXT, style.ORANGE, style.TEAL, style.MUTED, style.GRID, style.BG
ARROW = dict(arrowstyle="-|>", color=TEXT, lw=1.5, shrinkA=0, shrinkB=0, mutation_scale=12)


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


def section(name):
    """The names that a section script defines; its printed output is dropped."""
    with redirect_stdout(StringIO()):
        return runpy.run_path(str(HERE.parent / f"{name}.py"))


def scheme(ax, width, height):
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_aspect("equal")
    ax.axis("off")


def arrow(ax, start, end, **changes):
    ax.annotate("", end, start, arrowprops={**ARROW, **changes})


def two_cavities():
    """33.1, the modern proof: schematic of (33.13), no data."""
    fig, ax = figure(3.9)
    scheme(ax, 10, 7.6)
    ax.add_patch(plt.Rectangle((0.3, 1.4), 3.7, 4.6, fc="none", ec=ORANGE, lw=2.2, hatch="//"))
    ax.add_patch(plt.Rectangle((0.6, 1.7), 3.1, 4.0, fc=BG, ec=ORANGE, lw=1))
    ax.add_patch(plt.Circle((7.7, 3.7), 2.3, fc="none", ec=TEAL, lw=2.2, hatch=".."))
    ax.add_patch(plt.Circle((7.7, 3.7), 2.0, fc=BG, ec=TEAL, lw=1))
    ax.add_patch(plt.Rectangle((3.7, 3.0), 2.3, 1.4, fc=BG, ec="none"))
    ax.plot([3.7, 5.73], [4.4, 4.4], color=TEXT, lw=1.2)
    ax.plot([3.7, 5.73], [3.0, 3.0], color=TEXT, lw=1.2)
    ax.add_patch(plt.Rectangle((4.72, 3.0), 0.3, 1.4, fc=MUTED, ec=TEXT, hatch="||"))
    arrow(ax, (2.2, 4.0), (4.7, 4.0), color=ORANGE)
    arrow(ax, (7.6, 3.4), (5.05, 3.4), color=TEAL, linestyle="--")
    ax.text(2.1, 4.35, "$I_1$", ha="center", color=ORANGE, fontsize=13)
    ax.text(7.7, 2.8, "$I_2$", ha="center", color=TEAL, fontsize=13)
    ax.text(2.15, 6.45, "cavity 1, at $T$", ha="center")
    ax.text(7.7, 6.45, "cavity 2, at $T$", ha="center")
    ax.annotate("window $\\delta A$ with a filter:\none frequency, one cone of\ndirections, one polarization",
                (4.87, 3.0), (4.9, 1.15), ha="center", va="top", fontsize=10,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    ax.text(0.3, 7.3, "walls of any material and any shape", fontsize=10, color=MUTED)
    save(fig, "two-cavities.svg")


def two_cooling_laws():
    """33.2: emission by T^4 and by Dulong and Petit's a^t, both set to 1 at 373 (a from the script)."""
    d = section("ep332_stefan")
    a, Tstar = d["a"], d["Tstar"]
    assert a == 1.0077 and abs(Tstar - 521.5) < 0.2
    T = np.linspace(300, 1500, 600)
    fourth, old = (T / 373) ** 4, a ** (T - 373)
    at = (1500 / 373) ** 4, a ** (1500 - 373)
    assert round(at[0]) == 262 and round(at[1]) == 5680
    fig, ax = figure(5.4)
    ax.axvspan(353, 513, color=MUTED, alpha=0.25, hatch="//", lw=0)
    ax.semilogy(T, old, color=TEAL, ls="--", lw=2)
    ax.semilogy(T, fourth, color=ORANGE, lw=2)
    ax.plot(373, 1, "o", color=TEXT, ms=6)
    ax.text(530, 0.42, "range of Stefan’s first table:\n353 to 513", fontsize=10)
    ax.text(1470, at[1] * 1.1, f"Dulong and Petit, $a^t$:\n{at[1]:.0f}", ha="right", va="bottom", color=TEAL, fontsize=10)
    ax.text(1490, at[0] * 0.3, f"fourth power:\n{at[0]:.0f}", ha="right", va="top", color=ORANGE, fontsize=10)
    ax.set_xlim(300, 1500)
    ax.set_ylim(0.3, 40000)
    ax.set_yticks([1, 10, 100, 1000, 10000], ["1", "10", "100", "1000", "10000"])
    ax.set_xticks([373, 600, 900, 1200, 1500])
    ax.set_xlabel("absolute temperature of the body (degrees)")
    ax.set_ylabel("emission, in units of that at 373")
    save(fig, "two-cooling-laws.svg")


def cylinder():
    """33.3, Boltzmann's cylinder of 1884: schematic of (33.129), no data."""
    fig, axes = figure(5.6, 2)
    titles = ("1.  Base $B$ open: piston $S$ moves to $a$", "2.  Piston $T$ shuts $B$ off: $S$ moves on by $x$")
    for ax, title, second in zip(axes, titles, (False, True)):
        scheme(ax, 10, 5.2)
        ax.set_title(title, fontsize=10.5)
        ax.plot([1, 9], [4, 4], color=TEXT, lw=1.6)
        ax.plot([1, 9], [1.6, 1.6], color=TEXT, lw=1.6)
        ax.add_patch(plt.Rectangle((0.6, 1.6), 0.4, 2.4, fc=ORANGE, ec=ORANGE, hatch="xx"))
        ax.add_patch(plt.Rectangle((9.0, 1.6), 0.4, 2.4, fc=TEAL, ec=TEAL, hatch=".."))
        ax.text(0.8, 4.2, "$B$", ha="center", color=ORANGE, fontsize=12)
        ax.text(9.2, 4.2, "$G$", ha="center", color=TEAL, fontsize=12)
        s = 7.0 if second else 4.6
        ax.add_patch(plt.Rectangle((s, 1.62), 0.35, 2.36, fc=MUTED, ec=TEXT))
        ax.text(s + 0.18, 4.2, "$S$", ha="center", fontsize=12)
        arrow(ax, (s + 0.35, 2.8), (s + 1.35, 2.8))
        for y in (2.2, 3.4):
            arrow(ax, (s - 1.3, y), (s - 0.05, y), color=ORANGE)
        ax.text(s - 1.15, 2.8, "pressure $f(t)$", ha="center", va="center", fontsize=10, color=ORANGE)

        def measure(left, right, name):
            ax.annotate("", (right, 1.05), (left, 1.05), arrowprops=dict(arrowstyle="<->", color=TEXT, lw=1))
            ax.text((left + right) / 2, 0.8, name, ha="center", va="top", fontsize=12)

        measure(1.0, 4.6, "$a$")
        if second:
            ax.add_patch(plt.Rectangle((1.02, 1.62), 0.3, 2.36, fc=TEXT, ec=TEXT))
            ax.text(1.17, 4.2, "$T$", ha="center", fontsize=12)
            measure(4.6, 7.0, "$x$")
            ax.plot([4.6, 4.6], [1.6, 4.0], color=MUTED, lw=1, ls=":")
            ax.text(3.0, 2.8, "temperature\nfalls", ha="center", va="center", fontsize=10)
        else:
            ax.text(1.7, 2.8, "$t_0$", ha="center", va="center", fontsize=12)
    save(fig, "cylinder-pistons.svg")


def receding_mirror():
    """33.4: the geometry of (33.189), no data. The angles are drawn, not computed."""
    fig, ax = figure(4.4)
    scheme(ax, 10, 8.6)
    ax.add_patch(plt.Rectangle((7.0, 0.9), 0.45, 6.6, fc="none", ec=TEXT, hatch="////"))
    ax.text(7.22, 7.75, "mirror", ha="center")
    hit = (7.0, 4.2)
    ax.plot([1.2, 7.0], [4.2, 4.2], color=MUTED, lw=1, ls=":")
    ax.text(1.2, 3.85, "normal", fontsize=10, color=MUTED, va="top")
    t1, t2 = np.radians(32), np.radians(42)
    start = (hit[0] - 5.2 * np.cos(t1), hit[1] - 5.2 * np.sin(t1))
    end = (hit[0] - 4.6 * np.cos(t2), hit[1] + 4.6 * np.sin(t2))
    arrow(ax, start, hit, color=ORANGE, lw=2)
    arrow(ax, hit, end, color=TEAL, lw=2, linestyle="--")
    for angle0, angle1, radius, name, label in ((180, 212, 1.6, "$\\theta$", 196), (138, 180, 2.0, "$\\theta'$", 159)):
        a = np.radians(np.linspace(angle0, angle1, 40))
        ax.plot(hit[0] + radius * np.cos(a), hit[1] + radius * np.sin(a), color=TEXT, lw=1)
        r = radius + 0.45
        ax.text(hit[0] + r * np.cos(np.radians(label)), hit[1] + r * np.sin(np.radians(label)), name,
                ha="center", va="center", fontsize=13)
    ax.text(start[0], start[1] - 0.25, "comes in:\nfrequency $\\nu$", va="top", color=ORANGE)
    ax.text(end[0] - 0.8, end[1] + 0.25, "goes back:\nfrequency $\\nu'$, lower", va="bottom", color=TEAL)
    arrow(ax, (7.45, 2.2), (9.2, 2.2), lw=2)
    ax.text(8.35, 2.5, "$v$", ha="center", fontsize=13)
    ax.text(8.4, 1.75, "recedes", ha="center", va="top", fontsize=10)
    save(fig, "receding-mirror.svg")


def scaled_curve():
    """33.4: one curve at three temperatures by (33.201). The shape psi is arbitrary."""
    def psi(y):
        return np.exp(-np.log(y) ** 2 / (2 * 0.45 ** 2))  # arbitrary; no law of radiation

    fig, ax = figure(5.0)
    lam = np.linspace(0.02, 2.8, 600)
    for T, style_, color in ((1.0, "-", TEXT), (1.2, "--", TEAL), (1.4, ":", ORANGE)):
        ax.plot(lam, T ** 5 * psi(lam * T), color=color, ls=style_, lw=2)
        ax.plot(1 / T, T ** 5, "o", color=color, ms=6)
        assert abs(lam[np.argmax(T ** 5 * psi(lam * T))] * T - 1) < 0.01
        name = {1.0: "$T_0$", 1.2: "1.2 $T_0$", 1.4: "1.4 $T_0$"}[T]
        left = T == 1.2  # right of this peak runs the next curve
        ax.text(1 / T + (-0.07 if left else 0.12), T ** 5 + (0.15 if left else 0.05), name, color=color,
                va="bottom", ha="right" if left else "left")
    top = np.linspace(0.69, 1.12, 100)
    ax.plot(top, top ** -5.0, color=MUTED, lw=1, ls="-.")
    ax.text(1.55, 4.0, "peaks: $\\lambda_m T$ is constant,\nheight goes as $T^5$", fontsize=10)
    ax.annotate("", (0.76, 0.76 ** -5.0), (1.5, 4.1), arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    ax.set_xlim(0, 2.8)
    ax.set_ylim(0, 6.6)
    ax.set_xticks([0, 1, 2])
    ax.set_xlabel("wavelength, in units of the peak at $T_0$")
    ax.set_ylabel("$u_\\lambda$, in units of the peak at $T_0$")
    ax.set_title("Arbitrary shape, not a measured spectrum", fontsize=10, color=MUTED)
    save(fig, "scaled-curve.svg")


def two_maxima():
    """33.5: (33.241) with c2 = 14455 of the section script, at 1500 degrees."""
    d = section("ep335_distribution")
    c2, T = d["c2"], 1500.0
    assert c2 == 14455.0 and d["T"] == T
    per_wave, per_freq = c2 / (5 * T), c2 / (3 * T)
    assert abs(per_wave - d["lw"]) < 1e-3 and f"{per_wave:.2f} {per_freq:.2f}" == "1.93 3.21"
    lam = np.linspace(0.45, 10, 800)
    base = np.exp(-c2 / (lam * T))
    fig, axes = figure(6.4, 2, sharex=True)
    for ax, y, peak, color, style_, title, unit in (
            (axes[0], lam ** -5 * base, per_wave, ORANGE, "-", "Per wavelength: $u_\\lambda$", "$\\lambda T = c_2/5$"),
            (axes[1], lam ** -3 * base, per_freq, TEAL, "--", "Per frequency: $u_\\nu$", "$\\lambda T = c_2/3$")):
        y = y / y.max()
        assert abs(lam[np.argmax(y)] - peak) < 0.02
        ax.plot(lam, y, color=color, ls=style_, lw=2)
        ax.axvline(peak, color=MUTED, lw=1, ls=":")
        ax.text(5.6, 1.02, f"peak at {peak:.2f} μm\n{unit}", va="top", fontsize=10)
        ax.set_title(title, fontsize=11, color=color)
        ax.set_ylim(0, 1.12)
        ax.set_yticks([0, 0.5, 1])
        ax.set_ylabel("share of its peak")
    axes[1].set_xlim(0, 10)
    axes[1].set_xlabel("wavelength  (μm),  at 1500 degrees absolute")
    save(fig, "two-maxima.svg")


def drift_of_c():
    """33.6: c of the isochromatic lines, Lummer and Pringsheim, February 1899 (Verh. DPG 1, p. 36, Table II)."""
    data = section("ep336_measurements")["T2"]
    lam, c = [row[0] for row in data], [row[1] for row in data]
    assert lam == [1.21, 1.96, 2.20, 3.63, 4.96] and c == [13510, 13810, 14240, 14800, 16510]
    rise = 100 * (c[-1] / c[0] - 1)
    assert round(rise) == 22
    fig, ax = figure(4.8)
    ax.axhline(c[0], color=MUTED, lw=1, ls=":")
    ax.plot(lam, c, "o-", color=ORANGE, lw=1, ms=7)
    for x, y, offset, side in zip(lam, c, ((6, -14), (8, -13), (-8, 6), (-8, 7), (-8, 0)),
                                  ("left", "left", "right", "right", "right")):
        ax.annotate(f"{y}", (x, y), offset, textcoords="offset points", ha=side, fontsize=10)
    ax.text(5.3, c[0] - 80, "if $c$ were constant,\nas the formula of 1896 says", ha="right", va="top",
            fontsize=10, color=MUTED)
    ax.text(0.2, 16300, f"from {lam[0]} to {lam[-1]} μm\n$c$ rises by {rise:.0f} per cent".replace("per cent", "percent"),
            fontsize=10, va="top")
    ax.set_xlim(0, 5.4)
    ax.set_ylim(13000, 16900)
    ax.set_xlabel("wavelength  (μm)")
    ax.set_ylabel("constant $c$  (μm × degree)")
    save(fig, "drift-of-c.svg")


def reversed_wave():
    """33.7: the resonator in the sphere, forward and reversed by (33.369). Schematic."""
    fig, axes = figure(7.0, 4, height_ratios=[2.5, 1, 2.5, 1])
    t = np.linspace(0, 6, 600)
    f = np.exp(-0.45 * t) * np.cos(2 * np.pi * t / 1.2)
    for row, forward in ((0, True), (2, False)):
        ax, trace = axes[row], axes[row + 1]
        color = ORANGE if forward else TEAL
        scheme(ax, 10, 5.6)
        ax.set_title("Forward: the wave leaves the resonator" if forward else
                     "Reversed: a wave closes in on it", fontsize=11, color=color)
        ax.add_patch(plt.Circle((5, 2.75), 2.65, fc="none", ec=TEXT, lw=2.2))
        for r in (0.8, 1.45, 2.1):
            ax.add_patch(plt.Circle((5, 2.75), r, fc="none", ec=color, lw=1.3, ls="-" if forward else "--"))
        for angle in np.radians([45, 135, 225, 315]):
            unit = np.array([np.cos(angle), np.sin(angle)])
            inner, outer = (5, 2.75) + 0.8 * unit, (5, 2.75) + 2.1 * unit
            arrow(ax, inner if forward else outer, outer if forward else inner, color=color)
        ax.plot([5, 5], [2.45, 3.05], color=TEXT, lw=2.5)
        ax.plot([5, 5], [2.45, 3.05], "o", color=TEXT, ms=4)
        ax.text(7.85, 4.6, "mirror\nsphere", fontsize=10)
        trace.plot(t, f if forward else f[::-1], color=color, ls="-" if forward else "--", lw=1.6)
        trace.set_yticks([0], ["0"])
        trace.set_xticks([])
        trace.set_ylabel("moment", fontsize=10)
        trace.set_xlabel("time $t$" if forward else "time $t$ of the reversed motion", fontsize=10)
    assert np.allclose(f[::-1], np.exp(-0.45 * (6 - t)) * np.cos(2 * np.pi * (6 - t) / 1.2))
    save(fig, "reversed-wave.svg")


def entropy_slope():
    """33.8: (33.430) and its slope, in units that hold neither a nor b."""
    d = section("ep338_resonator")
    Se, dS, a, b, nu = (d[k] for k in ("Se", "dS", "a", "b", "nu"))
    x = np.linspace(0.002, 3.2, 700)  # U / (b nu)
    S = np.array([Se(v * b * nu) for v in x]) * a / b
    slope = np.array([dS(v * b * nu) for v in x]) * a * nu
    assert np.allclose(S, x * (1 - np.log(x))) and np.allclose(slope, -np.log(x))
    fig, axes = figure(6.0, 2, sharex=True)
    for ax, y, color, style_ in ((axes[0], S, ORANGE, "-"), (axes[1], slope, TEAL, "--")):
        ax.plot(x, y, color=color, ls=style_, lw=2)
        ax.axvline(1, color=MUTED, lw=1, ls=":")
        ax.axhline(0, color=GRID, lw=1)
    axes[0].plot(1, 1, "o", color=ORANGE)
    axes[0].text(1.08, 1.12, "top at $U = b\\nu$", fontsize=10)
    axes[0].set_ylim(-0.6, 1.4)
    axes[0].set_ylabel("$S$, in units of $b/a$")
    axes[0].set_title("Entropy of one resonator", fontsize=11)
    axes[1].plot(1, 0, "o", color=TEAL)
    axes[1].text(1.12, 0.3, "slope zero at $U = b\\nu$:\n$1/T = 0$", fontsize=10)
    axes[1].set_ylim(-1.5, 4)
    axes[1].set_ylabel("$dS/dU = 1/T$, in units of $1/a\\nu$")
    axes[1].set_title("Its slope", fontsize=11)
    axes[1].set_xlim(0, 3.2)
    axes[1].set_xlabel("energy $U$, in units of $b\\nu$")
    save(fig, "entropy-slope.svg")


FIGURES = (two_cavities, two_cooling_laws, cylinder, receding_mirror, scaled_curve, two_maxima, drift_of_c, reversed_wave, entropy_slope)

if __name__ == "__main__":
    ARGS.output.mkdir(parents=True, exist_ok=True)
    wanted = ARGS.only.split(",") if ARGS.only else None
    for draw in FIGURES:
        if not wanted or draw.__name__ in wanted:
            draw()
            print(draw.__name__, "PASS")
