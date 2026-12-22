"""Draw the Chapter 37 figures as dark SVG files.

Usage: python -X utf8 code/ch37/figures.py [output-folder] [--png FOLDER] [--only name,name]

The style and the command line are those of code/ch35/figures.py. The data are taken from the
section scripts beside this file; each take is checked. Simulated pictures use fixed seeds.
"""

from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve()
_argv = sys.argv
if len(_argv) == 1 or _argv[1].startswith("--"):
    _argv = [_argv[0], str(HERE.parents[2] / "ch37/fig"), *_argv[1:]]
_spec = spec_from_file_location("older", HERE.parents[1] / "ch35" / "figures.py")
older = module_from_spec(_spec)
sys.argv = _argv
_spec.loader.exec_module(older)
ARGS, style, save = older.ARGS, older.style, older.save
style.plt.rcParams["svg.hashsalt"] = "ch37"
plt, np, figure = style.plt, style.np, style.figure
TEXT, ORANGE, TEAL, MUTED, GRID, BG = style.TEXT, style.ORANGE, style.TEAL, style.MUTED, style.GRID, style.BG


def section(name):
    """The names that a section script defines; its printed output is dropped."""
    space = {"__name__": "older"}
    path = HERE.parent / f"{name}.py"
    with redirect_stdout(StringIO()):
        exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), space)
    return space


def stack(height, rows, **kwargs):
    fig, axes = plt.subplots(rows, 1, figsize=(style.WIDTH, height), layout="constrained", **kwargs)
    return fig, axes


def arrow(ax, tail, head, color=TEXT, lw=1.8):
    ax.annotate("", head, tail, arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=15,
                                                shrinkA=0, shrinkB=0))


def flow_panel(ax, u, title, limit=3.0, sphere=True, seeds=None):
    """Streamlines of the field u(x, y) -> (ux, uy) in a plane, the sphere of radius 1 blank."""
    g = np.linspace(-limit, limit, 301)
    X, Y = np.meshgrid(g, g)
    with np.errstate(all="ignore"):
        ux, uy = u(X, Y)
    ux, uy = np.broadcast_to(ux, X.shape).copy(), np.broadcast_to(uy, X.shape).copy()
    if sphere:
        inside = X**2 + Y**2 < 1
        ux[inside] = uy[inside] = np.nan
    extra = {} if seeds is None else dict(start_points=seeds, integration_direction="both")
    ax.streamplot(g, g, ux, uy, color=TEAL, linewidth=1.1, density=0.9, arrowsize=1.1, **extra)
    if sphere:
        ax.add_patch(plt.Circle((0, 0), 1, fc=MUTED, ec=TEXT, zorder=3))
    ax.set_aspect("equal")
    ax.set_xlim(-limit, limit)
    ax.set_ylim(-limit, limit)
    ax.set_title(title, fontsize=11)
    ax.set_xlabel(r"$x_1/a$")
    ax.set_ylabel(r"$x_2/a$")


def sphere_streamlines():
    """37.1: the slow flow (37.8) round a sphere that moves along x1, in two frames."""
    d = section("ep371_pressure")
    sp = d["sp"]
    U1, U2, U3 = d["U"]
    values = {U1: 1, U2: 0, U3: 0, d["a"]: 1, d["z"]: 0}
    parts = [sp.lambdify((d["x"], d["y"]), c.subs(values), "numpy") for c in d["u"][:2]]
    assert abs(parts[0](1.0, 0.0) - 1) < 1e-12 and abs(parts[0](0.0, 1.0) - 1) < 1e-12  # no slip
    lab = lambda x, y: (parts[0](x, y), parts[1](x, y))
    own = lambda x, y: (parts[0](x, y) - 1, parts[1](x, y))
    fig, axes = stack(8.4, 2)
    flow_panel(axes[0], lab, "seen from the liquid: the sphere moves")
    arrow(axes[0], (-0.55, 0), (0.6, 0), BG, 2.6)
    axes[0].collections[-1].set_zorder(1)
    axes[0].texts[-1].set_zorder(5)
    seeds = np.array([(2.9, y) for y in (-2.6, -1.9, -1.3, -0.75, -0.3, 0.3, 0.75, 1.3, 1.9, 2.6)])
    flow_panel(axes[1], own, "seen from the sphere: the liquid streams past", seeds=seeds)
    save(fig, "sphere-streamlines.svg")


def column_balance():
    """37.1: grains under a downward force; drift down and diffusion up cancel, (37.6)."""
    section("ep371_pressure")  # it solves the balance for D = kT/Gamma
    rng = np.random.default_rng(371)
    fig, ax = figure(4.8)
    ax.set_xlim(0, 10)
    ax.set_ylim(-0.3, 10.2)
    ax.axis("off")
    ax.add_patch(plt.Rectangle((0.6, 0.3), 3.2, 9.0, fc="none", ec=MUTED, lw=1.4))
    heights = 0.45 + rng.exponential(2.4, 300)
    heights = heights[heights < 9.1][:170]
    ax.plot(rng.uniform(0.8, 3.6, heights.size), heights, "o", color=TEAL, ms=3.6)
    arrow(ax, (0.25, 0.3), (0.25, 9.3), MUTED, 1.2)
    ax.text(0.25, 9.55, r"$x$", ha="center", va="bottom")
    ax.axhline(4.6, xmin=0.06, xmax=0.99, color=TEXT, lw=1, ls=":")
    arrow(ax, (4.7, 8.9), (4.7, 7.1), TEXT, 2.4)
    ax.text(5.1, 8.0, "force $K$ on each grain", va="center")
    arrow(ax, (4.7, 4.5), (4.7, 2.4), ORANGE, 3)
    ax.text(5.1, 3.45, "drift down\n" r"$nK/\Gamma$ grains", va="center", color=ORANGE)
    arrow(ax, (4.7, 4.7), (4.7, 6.8), TEAL, 3)
    ax.text(5.1, 5.75, "diffusion up\n" r"$-D\,dn/dx$ grains", va="center", color=TEAL)
    ax.text(5.1, 1.3, "per cm$^2$ and second\nthe two are equal", va="center", fontsize=10.5)
    save(fig, "column-balance.svg")


def spreading_gaussian():
    """37.2: the density (37.68) at t, 4t and 16t."""
    d = section("ep372_steps")
    f = d["sp"].lambdify((d["x"], d["D"], d["t"]), d["P"], "numpy")
    x = np.linspace(-12, 12, 961)
    fig, ax = figure(4.4)
    peaks = []
    for t, color, ls in ((1, ORANGE, "-"), (4, TEAL, "--"), (16, TEXT, "-.")):
        y = f(x, 0.5, t)  # D = 1/2: the width sqrt(2Dt) is sqrt(t)
        area = np.sum((y[1:] + y[:-1]) / 2 * np.diff(x))
        assert abs(area - 1) < 3e-3, area
        peaks.append(y.max())
        ax.plot(x, y, color=color, ls=ls, lw=2.2, label=f"time ${t if t > 1 else ''}t$: width {int(t**0.5)}")
    assert np.allclose(np.divide(peaks[0], peaks), (1, 2, 4))
    ax.set_xlim(-12, 12)
    ax.set_ylim(0, 0.43)
    ax.set_xlabel(r"displacement $x$, in units of $\sqrt{2Dt}$")
    ax.set_ylabel(r"density $P(x)$")
    ax.legend(loc="upper right", handlelength=1.6)
    save(fig, "spreading-gaussian.svg")


def walks_histogram():
    """37.2: simulated walks of equal steps and the histogram of their ends."""
    d = section("ep372_steps")
    steps, var = d["steps"], d["var"]
    values, chances = np.array(list(steps)), np.array(list(steps.values()))
    nu, many = 100, 20000
    rng = np.random.default_rng(372)
    walks = np.cumsum(rng.choice(values, (many, nu), p=chances), axis=1)
    ends = walks[:, -1]
    assert abs(ends.var() / (nu * var) - 1) < 0.03
    fig, axes = stack(6.6, 2)
    for i, color in enumerate((ORANGE, TEAL, TEXT, MUTED, ORANGE, TEAL)):
        axes[0].plot(np.arange(nu + 1), np.r_[0, walks[i]], color=color, lw=1.1)
    axes[0].set_title("simulated: six of the walks", fontsize=11)
    axes[0].set_xlabel("number of steps")
    axes[0].set_ylabel("position $x$")
    axes[0].set_xlim(0, nu)
    edges = np.arange(-40.5, 41.5, 3)
    axes[1].hist(ends, edges, density=True, color=TEAL, alpha=0.55, ec=BG, label="ends of 20,000 walks")
    x = np.linspace(-40, 40, 500)
    axes[1].plot(x, np.exp(-x**2 / (2 * nu * var)) / np.sqrt(2 * np.pi * nu * var), color=ORANGE, lw=2.2,
                 label="Gaussian, variance $100\\,\\sigma^2$")
    axes[1].set_ylim(0, 0.05)
    axes[1].set_xlabel("position after 100 steps")
    axes[1].set_ylabel("share per unit of length")
    axes[1].legend(loc="upper center", fontsize=9.5)
    for ax in axes:
        ax.spines[["top", "right"]].set_visible(False)
    save(fig, "walks-histogram.svg")


def strain_flow():
    """37.3: the pure strain E = (1, -1, 0) in the x1-x2 plane, without and with the sphere, (37.121)."""
    d = section("ep373_sugar")
    sp = d["sp"]
    values = {d["e1"]: 1, d["e2"]: -1, d["a"]: 1, d["z"]: 0}
    parts = [sp.lambdify((d["x"], d["y"]), c.subs(values), "numpy") for c in d["u"][:2]]
    assert abs(parts[0](1.0, 0.0)) < 1e-12 and abs(parts[0](100.0, 0.0) - 100) < 1e-3
    fig, axes = stack(8.4, 2)
    flow_panel(axes[0], lambda x, y: (x, -y), "without the sphere", sphere=False)
    flow_panel(axes[1], lambda x, y: (parts[0](x, y), parts[1](x, y)), "with the sphere at rest at the center")
    save(fig, "strain-flow.svg")


def short_and_long():
    """37.4: (37.197) against t/(m/Gamma), both axes logarithmic."""
    d = section("ep374_general")
    ratio = d["ratio"]  # exact mean square over the long-time law
    assert abs(ratio(10) - 0.9) < 1e-3
    s = np.logspace(-2, 3, 500)
    exact = s * np.array([ratio(v) for v in s])
    fig, ax = figure(4.8)
    ax.loglog(s, s**2 / 2, color=TEAL, ls="--", lw=1.6, label="straight flight: slope 2")
    ax.loglog(s, s, color=ORANGE, ls="-.", lw=1.6, label="long times: slope 1")
    ax.loglog(s, exact, color=TEXT, lw=2.6, label="the whole law (37.197)")
    ax.axvline(1, color=MUTED, lw=1, ls=":")
    ax.text(1.3, 2e-4, r"$t=m/\Gamma$", color=MUTED, fontsize=10)
    ax.set_xlim(1e-2, 1e3)
    ax.set_ylim(3e-5, 3e3)
    ax.set_xlabel(r"time $t/(m/\Gamma)$")
    ax.set_ylabel(r"$\langle x^2\rangle$ in units of $2kTm/\Gamma^2$")
    ax.legend(loc="upper left")
    save(fig, "short-and-long.svg")


def small_turns():
    """37.5: a simulated walk of stretches of length l with turns of angle eps, drawn in a plane."""
    d = section("ep375_collisions")
    rng = np.random.default_rng(4)
    eps, n = 0.5, 24
    turns = rng.choice((-eps, eps), n - 1)
    angle = np.r_[0.0, np.cumsum(turns)]
    pts = np.vstack(([0, 0], np.cumsum(np.column_stack((np.cos(angle), np.sin(angle))), axis=0)))
    # the straight line from start to end is the x axis
    tilt = -np.arctan2(*pts[-1][::-1])
    pts = pts @ np.array([[np.cos(tilt), np.sin(tilt)], [-np.sin(tilt), np.cos(tilt)]])
    end = pts[-1][0]
    assert abs(pts[-1][1]) < 1e-9 and end**2 < d["closed"](n, np.cos(eps)) * 2
    low, high = pts[:, 1].min(), pts[:, 1].max()
    fig, ax = figure(3.3)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.plot(*pts.T, "-o", color=TEAL, lw=2, ms=3.5)
    ax.annotate("", (end, 0), (0, 0), arrowprops=dict(arrowstyle="<|-|>", color=ORANGE, lw=1.6, ls="--",
                                                      shrinkA=0, shrinkB=0))
    ax.plot([0, end], [0, 0], "o", color=TEXT, ms=8, zorder=4)
    ax.text(0, -0.5, "start", ha="center", va="top")
    ax.text(end, -0.5, "end", ha="center", va="top")
    ax.text(end / 2, -0.4, r"distance $\Lambda$", ha="center", va="top", color=ORANGE)
    # the inset: one turn, large
    top = high + 2.0
    base = np.array([end * 0.12, top])
    bend = base + [3.2, 0]
    tip = bend + 3.2 * np.array([np.cos(eps), np.sin(eps)])
    ax.plot(*np.array([base, bend, tip]).T, "-o", color=TEAL, lw=2.4, ms=5)
    ax.plot(*np.array([bend, bend + [3.2, 0]]).T, color=MUTED, lw=1.2, ls=":")
    arc = np.linspace(0, eps, 30)
    ax.plot(bend[0] + 1.7 * np.cos(arc), bend[1] + 1.7 * np.sin(arc), color=TEXT, lw=1.2)
    ax.text(bend[0] + 2.3, bend[1] + 0.12, r"$\varepsilon$", fontsize=13, va="bottom")
    ax.text(base[0] + 1.6, base[1] - 0.3, r"stretch $l$", ha="center", va="top")
    ax.text(tip[0] + 0.5, tip[1], "one turn,\nenlarged", va="center", fontsize=10, color=MUTED)
    ax.text(end / 2, low - 1.7, "simulated, in a plane: each turn is to the left or right", ha="center",
            va="top", fontsize=10, color=MUTED)
    ax.set_xlim(min(-1.2, pts[:, 0].min() - 0.6), max(end + 1.2, tip[0] + 5))
    ax.set_ylim(low - 2.8, tip[1] + 0.6)
    save(fig, "small-turns.svg")


def four_counts():
    """37.6: Perrin's four counts of the sixth series and the exponential of (37.304)."""
    d = section("ep376_heights")
    H, C = d["H"], d["C"]
    assert H == [5, 35, 65, 95] and C == [100, 47, 22.6, 12]
    rate = 70.5e22 * d["vol"](0.212) * d["g"] * 0.2067 / (d["R"] * 293) * 1e-4  # per micron
    h = np.linspace(0, 105, 200)
    law = 100 * np.exp(-rate * (h - 5))
    assert np.allclose(100 * np.exp(-rate * np.subtract(H, 5)), [100, 49.6, 24.6, 12.2], rtol=0.01)
    fig, ax = figure(4.6)
    ax.semilogy(h, law, color=TEAL, lw=2, label="(37.304) with $N_A=7.05\\cdot10^{23}$")
    ax.semilogy(H, C, "o", color=ORANGE, ms=9, label="Perrin's counts, sixth series")
    for x, y in zip(H, C):
        ax.annotate(f"{y:g}", (x, y), xytext=(6, 4), textcoords="offset points", fontsize=10)
    ax.set_xlim(0, 108)
    ax.set_ylim(8, 200)
    ax.set_yticks([10, 20, 50, 100, 200], ["10", "20", "50", "100", "200"])
    ax.minorticks_off()
    ax.set_xlabel("height in the liquid (µm)")
    ax.set_ylabel("grains, lowest plane = 100")
    ax.legend(loc="upper right")
    save(fig, "four-counts.svg")


def finer_marks():
    """37.7: one simulated path marked every 30 s and the same path marked every second."""
    d = section("ep377_paths")
    a, eta, T = 0.52e-4, 0.0100, 293
    D = d["R"] / d["N"] * T / (6 * np.pi * eta * a)  # cm^2/s
    step = np.sqrt(2 * D) * 1e4  # micrometres in one second, along one axis
    assert 0.8 < step < 1.0, step
    rng = np.random.default_rng(377)
    pts = np.vstack(([0, 0], np.cumsum(rng.normal(0, step, (300, 2)), axis=0)))
    coarse = pts[::30]
    fig, axes = stack(9.0, 2)
    lo, hi = pts.min(axis=0), pts.max(axis=0)
    mid, half = (lo + hi) / 2, (hi - lo).max() / 2 * 1.08
    for ax, line, title, lw in ((axes[0], coarse, "simulated: a mark every 30 s", 2),
                                (axes[1], pts, "the same path: a mark every second", 1.1)):
        ax.plot(*line.T, "-o", color=TEAL, lw=lw, ms=4.5 if lw == 2 else 2.2)
        ax.plot(*coarse.T, "o", color=ORANGE, ms=6, zorder=4, label="marks of every 30 s")
        ax.plot(*coarse[0], "s", color=TEXT, ms=9, zorder=5, label="start")
        ax.set_aspect("equal")
        ax.set_xlim(mid[0] - half, mid[0] + half)
        ax.set_ylim(mid[1] - half, mid[1] + half)
        ax.set_title(title, fontsize=11)
        ax.set_xlabel("µm")
        ax.set_ylabel("µm")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside upper center", ncols=2)
    save(fig, "finer-marks.svg")


def chance_law():
    """37.8: ten single minutes of the print against the Poisson law at 3.5, and the density (37.430)."""
    d = section("ep378_alpha")
    counts, pk, nu = d["counts"], d["pk"], d["nu"]
    assert counts == [4, 3, 5, 4, 3, 4, 2, 3, 3, 4] and abs(nu - 3.5 / 60) < 1e-12
    k = np.arange(10)
    seen = [counts.count(i) for i in k]
    fig, axes = stack(7.0, 2)
    axes[0].bar(k - 0.19, seen, 0.38, color=ORANGE, label="the ten minutes of the print")
    axes[0].bar(k + 0.19, [10 * pk[i] for i in k], 0.38, color=BG, ec=TEAL, hatch="///", lw=1.2,
                label="expected by the law, mean 3.5")
    axes[0].set_xticks(k)
    axes[0].set_ylim(0, 6)
    axes[0].set_xlabel("particles counted in one minute")
    axes[0].set_ylabel("number of minutes")
    axes[0].legend(loc="upper right")
    s = np.linspace(0, 70, 400)
    axes[1].plot(s, nu * np.exp(-nu * s), color=TEAL, lw=2.4)
    axes[1].axvline(1 / nu, color=MUTED, lw=1, ls=":")
    axes[1].text(1 / nu + 1.5, 0.045, f"mean gap {1 / nu:.0f} s", fontsize=10)
    axes[1].set_xlim(0, 70)
    axes[1].set_ylim(0, 0.065)
    axes[1].set_xlabel("gap $s$ between two particles (seconds)")
    axes[1].set_ylabel("density $w(s)$ (1/s)")
    for ax in axes:
        ax.spines[["top", "right"]].set_visible(False)
    save(fig, "chance-law.svg")


def bancelin_rows():
    """37.9: Bancelin's seven rows and lines of slopes 1, 2.5 and 2.7 through the value of water."""
    d = section("ep379_factor")
    phi, visc = d["c"], d["v"]
    assert len(phi) == 7 and visc[0] == 0.01016 and abs(d["slope"] / d["icpt"] - 2.70) < 0.01
    x = np.linspace(0, 0.023, 100)
    fig, ax = figure(4.8)
    for kappa, color, ls in ((2.7, ORANGE, "-"), (2.5, TEAL, "--"), (1.0, TEXT, "-.")):
        ax.plot(100 * x, 1000 * visc[0] * (1 + kappa * x), color=color, ls=ls, lw=1.8, label=f"slope {kappa:g}")
    ax.plot(100 * phi, 1000 * visc, "o", color=TEXT, mec=BG, ms=8, zorder=4, label="Bancelin's seven rows")
    ax.set_xlim(-0.08, 2.3)
    ax.set_xlabel("volume taken by the grains (percent)")
    ax.set_ylabel(r"viscosity (in $10^{-3}$ poise)")
    ax.legend(loc="upper left")
    save(fig, "bancelin-rows.svg")


def all_values():
    """37.10: every value of N in the table of the section, read from the section text."""
    lines = (HERE.parents[2] / "ch37/ep3710.md").read_text(encoding="utf-8").splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("| date | who and method |"))
    rows = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        date, who, value = [c.strip() for c in line.strip().strip("|").split("|")][:3]
        if value != "–":
            who = who.replace(" with the factor 2,9 found on emulsions", "").replace("Perrin and coworkers", "Perrin")
            parts = [v.replace(",", ".") for v in value.split("; ")]
            shown = "; ".join(f"{float(v) / 10:.{len(v.partition('.')[2]) + 1}f}" for v in parts)
            rows.append((f"{date}: {who}", [float(v) for v in parts], shown))
    assert len(rows) >= 15 and all(20 <= v <= 72 for _, values, _ in rows for v in values), rows
    assert sum(who.startswith("22 May 1911: Perrin") for who, _, _ in rows) == 1
    fig, ax = figure(0.5 * len(rows) + 1.0)
    for i, (label, values, shown) in enumerate(rows):
        ax.axhline(i, color=GRID, lw=0.8, zorder=0)
        ax.text(16, i - 0.14, label, ha="left", va="bottom", fontsize=9.5)
        for v in values:
            if label.startswith("22 May 1911: Perrin"):  # "below 2 percent, probably": the only bar
                ax.errorbar(v, i, xerr=0.02 * v, color=TEXT, capsize=4, lw=1.2)
            ax.plot(v, i, "o", color=ORANGE, ms=6.5)
        ax.text(75.5, i, shown, ha="left", va="center", fontsize=9.5)
    ax.set_xlim(15, 91)
    ax.set_ylim(len(rows) - 0.5, -0.9)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xticks([20, 30, 40, 50, 60, 70], ["2", "3", "4", "5", "6", "7"])
    ax.set_xlabel(r"$N_A$ per gram-molecule (in $10^{23}$)")
    save(fig, "all-values.svg")


FIGURES = (sphere_streamlines, column_balance, spreading_gaussian, walks_histogram, strain_flow,
           short_and_long, small_turns, four_counts, finer_marks,
           chance_law, bancelin_rows, all_values)

if __name__ == "__main__":
    ARGS.output.mkdir(parents=True, exist_ok=True)
    wanted = ARGS.only.split(",") if ARGS.only else None
    for draw in FIGURES:
        if not wanted or draw.__name__ in wanted:
            draw()
            print(draw.__name__, "PASS")
