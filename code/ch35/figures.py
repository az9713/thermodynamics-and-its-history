"""Draw the Chapter 35 figures as dark SVG files.

Usage: python -X utf8 code/ch35/figures.py [output-folder] [--png FOLDER] [--only name,name]

The data are taken from the section scripts beside this file; each take is checked.
--png also writes each figure as a PNG 390 px wide, to look at it as a phone shows it.
"""

from argparse import ArgumentParser
from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from pathlib import Path
import sys

HERE = Path(__file__).resolve()
_parser = ArgumentParser(description=__doc__)
_parser.add_argument("output", nargs="?", type=Path, default=HERE.parents[2] / "ch35/fig")
_parser.add_argument("--png", type=Path)
_parser.add_argument("--only")
ARGS = _parser.parse_args()

_spec = spec_from_file_location("style", HERE.parents[1] / "ch28" / "figures.py")
sys.argv = sys.argv[:1]  # the style module reads argv[1]
style = module_from_spec(_spec)
_spec.loader.exec_module(style)
style.OUTPUT = ARGS.output
style.plt.rcParams["svg.hashsalt"] = "ch35"
plt, np, figure = style.plt, style.np, style.figure
TEXT, ORANGE, TEAL, MUTED, GRID, BG = style.TEXT, style.ORANGE, style.TEAL, style.MUTED, style.GRID, style.BG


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
    space = {"__name__": "older"}
    path = HERE.parent / f"{name}.py"
    with redirect_stdout(StringIO()):
        exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), space)
    return space


def grid_of(height, rows, cols):
    fig = plt.figure(figsize=(style.WIDTH, height), layout="constrained")
    return fig, fig.subplots(rows, cols)


def pendulum_cell():
    """35.1: the cell of phases of the pendulum at four times."""
    d = section("ep351_density")
    f, pts, t0 = d["pend"](), d["square"](300), 0
    fig, axes = grid_of(4.6, 2, 2)
    q = np.linspace(-2.2, 2.2, 1500)
    for ax, t, printed in zip(axes.flat, (0, 5, 10, 20), (2.00, 3.18, 4.14, 7.11)):
        if t > t0:
            pts = [d["flow"](f, z, t, 0.02, t0) for z in pts]
            t0 = t
        assert abs(d["area"](pts) - 0.25) < 5e-4 and abs(d["length"](pts) - printed) < 6e-3
        for energy in (d["emin"], d["emax"]):  # the two bounding energies of the cell
            p = 2 * (energy + np.cos(q))
            p = np.sqrt(np.where(p >= 0, p, np.nan))
            ax.plot(q, p, color=MUTED, lw=0.7, ls=":")
            ax.plot(q, -p, color=MUTED, lw=0.7, ls=":")
        ax.fill(*zip(*pts), fc=ORANGE, ec=ORANGE, lw=0.8)
        ax.set_title(f"$t={t}$: boundary {printed:.2f}", fontsize=10)
        ax.set_xlim(-2.1, 2.1)
        ax.set_ylim(-1.75, 1.75)
        ax.set_aspect("equal")
        ax.set_xticks([-1.5, 0, 1.5])
        ax.set_yticks([-1, 0, 1])
        ax.spines[["top", "right"]].set_visible(False)
    fig.supxlabel("angle $q$ (rad)", fontsize=11)
    fig.supylabel("momentum $p$", fontsize=11)
    fig.suptitle("area 0.25 in each panel", fontsize=10.5)
    save(fig, "pendulum-cell.svg")


def energy_spread():
    """35.3: density in energy for n = 2, 20, 200 squares, energy divided by its mean."""
    d = section("ep353_spread")
    fig, ax = figure(4.2)
    x = np.linspace(1e-9, 2.5, 1500)
    for n, color, ls in ((2, TEAL, "--"), (20, ORANGE, "-"), (200, TEXT, "-.")):
        k = n / 2
        y = k * d["gdens"](k, k * x)
        assert abs(np.sum((y[1:] + y[:-1]) / 2 * np.diff(x)) - (0.918 if n == 2 else 1)) < 2e-3, n
        ax.plot(x, y, color=color, ls=ls, lw=1.8, label=f"$n={n}$")
    ax.axvline(1, color=GRID, lw=1, zorder=0)
    ax.set_xlim(0, 2.5)
    ax.set_ylim(0, 4.3)
    ax.set_xlabel(r"energy / mean energy, $\varepsilon/\bar\varepsilon$")
    ax.set_ylabel(r"density in $\varepsilon/\bar\varepsilon$")
    ax.legend(loc="upper right")
    save(fig, "energy-spread.svg")


def shell_and_bath():
    """35.4: one square against a bath of m squares, exact density and the limit."""
    d = section("ep354_shell")
    ratio = d["ratio"]  # exact / canonical at u^2 = x, with E = (m + 1)/2 and Theta = 1
    assert abs(ratio(10, 3.0) - 0.797) < 5e-4 and abs(ratio(100, 3.0) - 0.992) < 5e-4
    x = np.linspace(0, 8, 1601)
    canonical = np.exp(-x) / np.sqrt(np.pi)
    fig = plt.figure(figsize=(style.WIDTH, 7.0), layout="constrained")
    top, ax = fig.subplots(2, 1, height_ratios=(1, 1.6))
    ax.spines[["top", "right"]].set_visible(False)
    R = np.sqrt(5.5)  # the shell of the m = 10 case: u^2 + (bath)^2 = E
    top.add_patch(plt.Circle((0, 0), R, fc="none", ec=ORANGE, lw=2))
    u0, du = 1.0, 0.3
    for sign in (1, -1):
        a = np.linspace(np.arccos((u0 + du) / R), np.arccos(u0 / R), 30) * sign
        top.plot(R * np.cos(a), R * np.sin(a), color=TEXT, lw=6, solid_capstyle="butt")
    for v in (u0, u0 + du):
        top.axvline(v, color=MUTED, lw=1, ls=":")
    top.annotate("", (R, 0), (0, 0), arrowprops=dict(arrowstyle="-|>", color=TEXT, lw=1))
    top.text(0.45, -0.45, r"$\sqrt{E}$", ha="center")
    top.text(u0 + du / 2, -R - 0.55, "$u$ to $u+du$", ha="center", fontsize=10)
    top.text(-R - 0.25, 0, "bath: the\nother $m$\nsquares", ha="right", va="center", fontsize=10)
    top.text(R + 0.25, 0, "body:\nsquare $u^2$\n(across)", ha="left", va="center", fontsize=10)
    top.set_title("one shell: total energy $E$", fontsize=10.5)
    top.set_xlim(-5.2, 5.2)
    top.set_ylim(-R - 0.8, R + 0.15)
    top.set_aspect("equal")
    top.axis("off")
    ax.semilogy(x, canonical, color=TEXT, lw=1.6, label="canonical (limit)")
    for m, color, ls in ((10, ORANGE, "--"), (100, TEAL, ":")):
        E = (m + 1) / 2
        inside = x[x < E]
        exact = [ratio(m, float(v)) * np.exp(-v) / np.sqrt(np.pi) for v in inside]
        ax.semilogy(inside, exact, color=color, ls=ls, lw=2.4, label=f"exact, $m={m}$")
    ax.axvline(5.5, color=ORANGE, lw=0.8, ymax=0.5)
    ax.text(0.2, 1.6e-4, "$m=10$ ends at $u^2=E=5.5$\n(vertical line)", color=ORANGE, fontsize=10, va="bottom")
    ax.set_xlim(0, 8)
    ax.set_ylim(1e-4, 1)
    ax.set_xlabel(r"$u^2/\Theta$")
    ax.set_ylabel(r"density of $u/\sqrt{\Theta}$ (log scale)")
    ax.legend(loc="upper right")
    save(fig, "shell-and-bath.svg")


SHEET = "#e2e8f0"  # the white liquid
INK = "#020617"  # the black liquid


def disk(ax, angle_at):
    """Disk with a black quarter turned by angle_at(r), and the 32 cells."""
    r = np.linspace(0, 1, 1500)
    turn = angle_at(r)
    outer = turn[-1] + np.linspace(0, np.pi / 2, 60)
    xy = lambda rad, th: np.column_stack((rad * np.cos(th), rad * np.sin(th)))
    band = np.vstack((xy(r, turn), xy(np.ones_like(outer), outer), xy(r[::-1], turn[::-1] + np.pi / 2)))
    ax.add_patch(plt.Circle((0, 0), 1, fc=SHEET, ec="none"))
    ax.add_patch(plt.Polygon(band, fc=INK, ec="none"))
    for k in range(1, 5):
        ax.add_patch(plt.Circle((0, 0), np.sqrt(k / 4), fc="none", ec=ORANGE, lw=0.8))
    for a in np.arange(8) * np.pi / 4:
        ax.plot([0, np.cos(a)], [0, np.sin(a)], color=ORANGE, lw=0.8)
    ax.set_xlim(-1.03, 1.03)
    ax.set_ylim(-1.03, 1.03)
    ax.set_aspect("equal")
    ax.axis("off")


def stirred_cylinder():
    """35.5: angular velocity r^2, t = 0, 10, 30, 100, with 32 fixed cells."""
    d = section("ep355_stirring")
    fig, axes = grid_of(5.6, 2, 2)
    for ax, t in zip(axes.flat, (0, 10, 30, 100)):
        value = d["coarse"](d["share"](4, 8, t, n_q=8000))
        assert t != 0 or abs(value - 1.386) < 1e-3
        assert t != 10 or abs(value - 0.560) < 1e-3
        disk(ax, lambda r: r * r * t)
        ax.set_title(f"$t={t}$: cells {value:.3f}", fontsize=10.5)
    fig.suptitle("each point keeps its color: fine value 1.386", fontsize=10.5)
    save(fig, "stirred-cylinder.svg")


def rigid_turn():
    """35.5: equal periods, the same disk turned rigidly by 0, pi/8, pi/4."""
    d = section("ep355_stirring")
    fig, axes = grid_of(2.3, 1, 3)
    for ax, turn, name, printed in zip(axes, (0, np.pi / 8, np.pi / 4), ("0", r"\pi/8", r"\pi/4"),
                                       (1.386, 1.040, 1.386)):
        value = d["coarse"](d["share"](4, 8, 0, shift=turn))
        assert abs(value - printed) < 1e-3
        disk(ax, lambda r, turn=turn: np.full_like(r, turn))
        ax.set_title(f"turn ${name}$\ncells {value:.3f}", fontsize=10.5)
    save(fig, "rigid-turn.svg")


def generic_phases():
    """35.6: two molecules on a segment of length 2, specific and generic positions."""
    d = section("ep356_generic")
    spec, gen = d["spec_density"], d["gen_density"]
    assert spec == 0.25 and gen == 0.5
    fig = plt.figure(figsize=(style.WIDTH, 4.0), layout="constrained")
    cells = fig.add_gridspec(2, 2, height_ratios=(0.6, 3))
    line = fig.add_subplot(cells[0, :])
    line.plot([0, 2], [0, 0], color=TEXT, lw=2)
    for end in (0, 2):
        line.plot([end, end], [-0.15, 0.15], color=TEXT, lw=2)
    for at, name in ((0.45, "$x_1$"), (1.6, "$x_2$")):
        line.plot(at, 0, "o", color=ORANGE, ms=10)
        line.text(at, 0.3, name, ha="center")
    line.text(1.02, -0.55, "two like molecules on a segment of length 2", ha="center", fontsize=10)
    line.set_xlim(-0.1, 2.1)
    line.set_ylim(-0.7, 0.8)
    line.axis("off")
    axes = [fig.add_subplot(cells[1, i]) for i in (0, 1)]
    for ax, generic in zip(axes, (False, True)):
        corners = [(0, 0), (0, 2), (2, 2)] if generic else [(0, 0), (0, 2), (2, 2), (2, 0)]
        ax.add_patch(plt.Polygon(corners, fc="none", ec=TEAL if generic else ORANGE, lw=1.8,
                                 hatch="//" if generic else ".."))
        ax.plot([0, 2], [0, 2], color=TEXT, lw=1.2, ls="--")
        ax.plot(0.45, 1.6, "o", color=TEXT, ms=8)
        if not generic:
            ax.plot(1.6, 0.45, "o", mfc=BG, mec=TEXT, mew=1.8, ms=8)
        ax.set_title(("generic\ndensity 1/2" if generic else "specific\ndensity 1/4"), fontsize=11)
        ax.set_xlim(-0.03, 2.03)
        ax.set_ylim(-0.03, 2.03)
        ax.set_aspect("equal")
        ax.set_xticks([0, 1, 2])
        ax.set_yticks([0, 1, 2])
        ax.set_xlabel("$x_1$ (length)")
        ax.set_ylabel("$x_2$ (length)")
        ax.spines[["top", "right"]].set_visible(False)
    save(fig, "generic-phases.svg")


def two_chains():
    """35.8: the premises of 1902 (section 35.7) and of 1903 side by side. No data."""
    fig, ax = figure(6.9)
    ax.set_xlim(0, 10)
    ax.set_ylim(-0.8, 13.6)
    ax.axis("off")

    def chain(x, title, color, steps):
        ax.text(x, 13.2, title, ha="center", color=color, fontsize=12, weight="bold")
        top = 12.6
        for i, (words, height, assumed) in enumerate(steps):
            ax.add_patch(plt.Rectangle((x - 2.3, top - height), 4.6, height, fc="none", ec=color,
                                       lw=1.6, ls="--" if assumed else "-"))
            ax.text(x, top - height / 2, words, ha="center", va="center", fontsize=10)
            top -= height
            if i < len(steps) - 1:
                ax.annotate("", (x, top - 0.5), (x, top), arrowprops=dict(arrowstyle="-|>", color=TEXT, lw=1.2))
                top -= 0.5

    chain(2.45, "1902", ORANGE, (
        ("mechanics:\nHamilton's\nequations", 1.6, True),
        ("volume of phase\nspace is kept\n(Liouville)", 1.6, False),
        ("many systems,\nenergies in a\nthin shell:\nstationary", 2.0, True),
        ("no integral of\nmotion but\nthe energy", 1.6, True),
        ("uniform density\non the shell", 1.2, False),
    ))
    chain(7.55, "1903", TEAL, (
        ("any equations\n$dp_i/dt=\\varphi_i$", 1.2, True),
        ("B1: one integral,\nthe energy", 1.2, True),
        ("B2: a stationary\nstate is reached", 1.2, True),
        ("B3: perceptible\nquantities are\ntime averages", 1.6, True),
        ("a positive stationary\ndensity exists (not\nstated as a premise)", 1.6, True),
        ("density $e^{-m}$\non the shell", 1.2, False),
        ("B4: $W$ always\nincreases\n(for the second law)", 1.6, True),
    ))
    ax.text(5, -0.6, "dashed box: assumed     solid box: derived", ha="center", fontsize=10, color=MUTED)
    save(fig, "two-chains.svg")


def size_of_space():
    """35.9: edge of the radiation space and the wavelength of the maximum against temperature."""
    d = section("ep359_kappa")
    edge, kap, c = d["edge"], d["kap"], d["c_print"]
    one, tenth, wien = edge(kap, c), edge(kap, c, 0.1), 0.293  # 0.293 is printed in the paper, not computed
    assert abs(one - 0.419) < 1e-3 and abs(tenth - 0.90) < 5e-3
    T = np.array([100.0, 10000.0])
    fig, ax = figure(4.8)
    for value, color, ls, label in (
            (tenth, TEAL, ":", f"edge, $q=0.1$: {tenth:.2f}$/T$"),
            (one, ORANGE, "-", f"edge, $q=1$: {one:.2f}$/T$"),
            (wien, TEXT, "--", r"$\lambda_m$ (printed): 0.293$/T$")):
        ax.loglog(T, value / T, color=color, ls=ls, lw=2, label=label)
    ax.set_xlim(100, 10000)
    ax.set_ylim(2e-5, 1.2e-2)
    ax.set_xlabel("temperature $T$ (degrees)")
    ax.set_ylabel(r"length (cm), $\sqrt[3]{v}$ or $\lambda_m$")
    ax.legend(loc="upper right")
    save(fig, "size-of-space.svg")


FIGURES = (pendulum_cell, energy_spread, shell_and_bath, stirred_cylinder, rigid_turn, generic_phases,
           two_chains, size_of_space)

if __name__ == "__main__":
    ARGS.output.mkdir(parents=True, exist_ok=True)
    wanted = ARGS.only.split(",") if ARGS.only else None
    for draw in FIGURES:
        if not wanted or draw.__name__ in wanted:
            draw()
            print(draw.__name__, "PASS")
