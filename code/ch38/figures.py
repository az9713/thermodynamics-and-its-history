"""Draw the Chapter 38 figures as dark SVG files.

Usage: python -X utf8 code/ch38/figures.py [output-folder] [--png FOLDER] [--only name,name]

The style and the command line are those of code/ch35/figures.py. The data are taken from the
section scripts beside this file; each take is checked. A list that a script holds only inside a
"for" line is read from the script's source, not typed again.
"""

import ast
from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from pathlib import Path
import sys

HERE = Path(__file__).resolve()
_argv = sys.argv
if len(_argv) == 1 or _argv[1].startswith("--"):
    _argv = [_argv[0], str(HERE.parents[2] / "ch38/fig"), *_argv[1:]]
_spec = spec_from_file_location("older", HERE.parents[1] / "ch35" / "figures.py")
older = module_from_spec(_spec)
sys.argv = _argv
_spec.loader.exec_module(older)
ARGS, style, save = older.ARGS, older.style, older.save
style.plt.rcParams["svg.hashsalt"] = "ch38"
plt, np, figure = style.plt, style.np, style.figure
TEXT, ORANGE, TEAL, MUTED, GRID, BG = style.TEXT, style.ORANGE, style.TEAL, style.MUTED, style.GRID, style.BG


def section(name):
    """The names that a section script defines; its printed output is dropped."""
    space = {"__name__": "older"}
    path = HERE.parent / f"{name}.py"
    with redirect_stdout(StringIO()):
        exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), space)
    return space


def loops(name, targets):
    """The literal lists of the "for targets in ..." lines of a section script, in source order."""
    tree = ast.parse((HERE.parent / f"{name}.py").read_text(encoding="utf-8"))
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.For) and ast.unparse(node.target).strip("()") == targets:
            found.append(node)
    return [n.iter for n in sorted(found, key=lambda n: n.lineno)]


def heat_of_diamond():
    """38.1: heat per gram, and the difference quotients at their midpoints."""
    d = section("ep381_diamond")
    t, H, pts_t, pts_H, lab, gam, quad = (d[k] for k in ("t", "H", "pts_t", "pts_H", "LAB", "GAM", "quad"))
    assert len(t) == len(H) == 9 and len(pts_t) == 10 and len(lab) == len(gam) == 9 and lab[-1] == 247.0
    right = (pts_t[-1] + pts_t[-2]) / 2
    assert right == 257.0
    fig, (up, low) = older.grid_of(6.6, 2, 1)
    for ax in (up, low):
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_xlim(-90, 300)
    up.axhline(0, color=GRID, lw=0.8)
    up.plot(pts_t, pts_H, color=MUTED, lw=1, ls=":")
    up.plot(t, H, "o", color=ORANGE, ms=7, label="nine measured groups")
    up.plot(0, 0, "o", mfc=BG, mec=TEXT, ms=7, mew=1.5, label="zero, by definition")
    up.set_ylabel("heat from 0 °C (cal per g)")
    up.legend(loc="upper left")
    s = np.linspace(0, 200, 200)
    low.plot(s, quad(s), color=TEAL, lw=1.2, label="formula of 1872")
    low.plot(lab[:-1], gam[:-1], "o", color=ORANGE, ms=7, label="difference quotients")
    low.plot(lab[-1], gam[-1], "x", color=TEXT, ms=7, mew=2, label="last one as printed, 247.0")
    low.plot(right, gam[-1], "D", mfc=BG, mec=TEAL, mew=1.6, ms=7, label="same at its midpoint, 257.0")
    low.set_ylim(0, 0.40)
    low.set_xlabel("temperature (°C)")
    low.set_ylabel("specific heat (cal per g and deg)")
    low.legend(loc="upper left")
    save(fig, "heat-of-diamond.svg")


def free_constant():
    """38.2: U and three A for sulfur, per gram."""
    d = section("ep382_constant")
    U0, b1 = d["U0s"], d["b1"]
    assert (U0, b1) == (1.57, 1.15e-5)
    (rows,) = loops("ep382_constant", "Bd, want")
    rows = ast.literal_eval(rows)
    assert [r[0] for r in rows] == [-0.002, 0.0, 0.002]
    T = np.linspace(0, 500, 500)
    fig, ax = figure(5.4)
    ax.axhline(0, color=MUTED, lw=1)
    ax.plot(T, U0 + b1 * T**2, color=TEXT, lw=1.6, ls="-", label="$U$, the heat given out")
    styles = ((ORANGE, "--", "s", r"$A$ with $B=-0.002$"), (TEAL, "-", "o", r"$A$ with $B=0$"),
              (ORANGE, "-.", "^", r"$A$ with $B=+0.002$"))
    for (B, want), (color, ls, mark, name) in zip(rows, styles):
        A = U0 - b1 * T**2 + B * T
        zero = (B + np.sqrt(B**2 + 4 * b1 * U0)) / (2 * b1)
        assert abs(zero - want) < 1
        ax.plot(T, A, color=color, ls=ls, lw=2.1, label=name)
        ax.plot(zero, 0, mark, color=color, ms=8)
        ax.text(zero + 5, 0.08, f"{want:g} K", ha="left", va="bottom", fontsize=10)
    ax.plot(0, U0, "o", color=TEXT, ms=7, clip_on=False, zorder=5)
    ax.set_xlim(0, 525)
    ax.set_ylim(-1.5, 6.3)
    ax.set_xlabel("absolute temperature $T$ (K)")
    ax.set_ylabel("cal per gram of sulfur")
    ax.legend(loc="upper left")
    save(fig, "free-constant.svg")


def _diamond_points(ax, d, leader=False):
    D = d["D"]
    assert len(D) == 12 and D[8][:2] == (520.0, 3.631)
    (H,) = [ast.literal_eval(n.value) for n in ast.parse((HERE.parent / "ep381_diamond.py").read_text(encoding="utf-8")).body
            if isinstance(n, ast.Assign) and ast.unparse(n.targets[0]) == "H"]
    printed = 12 * (H[8] - 46.54) / 50  # 46.54: the sum 46.57 of the print, recomputed in §38.1
    assert abs(printed - 3.638) < 0.001
    ax.plot([p[0] for p in D], [p[1] for p in D], "o", color=ORANGE, ms=6.5, zorder=4,
            label="Weber's twelve, as Einstein has them")
    ax.plot([520, 530], [3.631, 3.638], color=TEXT, lw=1)
    ax.plot(530, 3.638, "D", mfc="none", mec=TEXT, mew=1.6, ms=8, zorder=5,
            label="the value at 520 K, corrected: 530 K")
    if leader:
        ax.annotate("520 K, as printed (dot),\nand 530 K (diamond)", (525, 3.63), (640, 2.2), fontsize=10,
                    arrowprops=dict(arrowstyle="-", color=MUTED, shrinkB=6))
    ax.set_xlim(0, 1300)
    ax.set_xlabel("absolute temperature $T$ (K)")
    ax.set_ylabel("atomic heat (cal per g-atom and deg)")


def diamond_curve():
    """38.4: one frequency against the twelve points."""
    d = section("ep384_oscillator")
    one, th = d["one"], d["thP"]
    assert abs(th - 1325) < 1 and d["A"] == 5.94
    T = np.linspace(1, 1300, 800)
    fig, ax = figure(5.0)
    ax.plot(T, [one(th, x) for x in T], color=TEAL, lw=2.2, label=r"one frequency, $\theta=1325$ K")
    ax.axhline(d["A"], color=MUTED, lw=1, ls=":")
    ax.text(20, d["A"] + 0.08, "$3R=5.94$", color=MUTED, fontsize=10, va="bottom")
    _diamond_points(ax, d, leader=True)
    ax.set_ylim(0, 8.4)
    ax.legend(loc="upper left")
    save(fig, "diamond-curve.svg")


def diamond_band():
    """38.4: the same, and the curve with a band of width a on each value."""
    d = section("ep384_oscillator")
    one, band, th, qb, ab = d["one"], d["band"], d["thP"], d["qb"], d["ab"]
    assert abs(qb - 1317) < 2 and abs(ab - 124.3) < 1
    T = np.linspace(20, 1300, 1000)
    fig, ax = figure(5.2)
    ax.plot(T, [one(th, x) for x in T], color=TEAL, lw=2.2, label=r"one frequency, $\theta=1325$ K")
    ax.plot(T, [band(qb, ab, x) for x in T], color=TEXT, lw=1.8, ls="--",
            label=r"bands: $\theta=1317$ K, $a=124$ K")
    _diamond_points(ax, d)
    ax.set_ylim(0, 9.4)
    ax.legend(loc="upper left")
    save(fig, "diamond-band.svg")


def ammonia_yield():
    """38.5: yield at 1 atm against the temperature in degrees centigrade."""
    d = section("ep385_ammonia")
    x_line, jost, haber, y_exact = d["x_line"], d["jost"], d["haber"], d["y_exact"]
    its = [n for n in loops("ep385_ammonia", "t, f, c, vol")]
    assert len(its) == 1
    vol = ast.literal_eval(its[0].args[3])
    t_found = d["T_C"]
    assert t_found == [1000, 930, 850, 800, 750, 700] and len(vol) == 6 and vol[0] == 0.0048
    for t, f, v in zip(t_found, d["found"], vol):
        assert abs(100 * y_exact(f * 1e-4) / v - 1) < 0.01
    fig, ax = figure(5.6)
    t = np.linspace(600, 1050, 300)
    ax.semilogy(t, [100 * y_exact(haber(x + 273)) for x in t], color=ORANGE, lw=2.2,
                label="Haber's formula of 1908")
    j = np.linspace(685, 1040, 200)
    ax.semilogy(j, 100 * jost(j + 273), color=TEAL, lw=2, ls="--", label="Jost's fit")
    ax.semilogy(t, [100 * x_line(x + 273) for x in t], color=TEXT, lw=1.8, ls="-.",
                label="formula of 1905, with the theorem")
    ax.semilogy(t_found, vol, "o", color=ORANGE, ms=7, label="measured, Haber and Le Rossignol")
    ax.semilogy(1020, 0.012, "D", mfc=BG, mec=TEXT, mew=1.8, ms=8, label="value chosen in 1905, at 1020 °C")
    ax.axvline(1000, color=MUTED, lw=1, ls=":", ymax=0.6)
    ax.set_xlim(600, 1060)
    ax.set_ylim(3e-4, 3)
    ax.set_xlabel("temperature (°C)")
    ax.set_ylabel("ammonia at equilibrium, 1 atm (volume percent)")
    ax.legend(loc="upper right")
    save(fig, "ammonia-yield.svg")


def two_spheres():
    """38.7, A: Lindemann's picture. A schematic; the gap is drawn large."""
    r, eta = 4.0, 0.3
    size = r * (1 - eta) / 2  # radius of a sphere: the gap between two is eta r
    fig, ax = figure(4.4)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-4.3, 4.3)
    ax.set_ylim(-4.2, 3.6)
    for center, color, sign in ((-r / 2, ORANGE, 1), (r / 2, TEAL, -1)):
        ax.add_patch(plt.Circle((center, 0), size, fc="none", ec=color, lw=2.2))
        ax.add_patch(plt.Circle((center + sign * eta * r / 2, 0), size, fc="none", ec=color, lw=1.2, ls=":"))
        ax.plot(center, 0, "o", color=color, ms=5)

    def span(a, b, y, text, below=False):
        ax.annotate("", (b, y), (a, y), arrowprops=dict(arrowstyle="<->", color=TEXT, lw=1.2,
                                                        shrinkA=0, shrinkB=0))
        ax.text((a + b) / 2, y - 0.15 if below else y + 0.15, text, ha="center",
                va="top" if below else "bottom", fontsize=11)

    span(-r / 2, r / 2, 2.0, r"distance of the centers $r$")
    span(-r / 2 + size, r / 2 - size, -2.0, r"gap $\eta r$", below=True)
    span(-r / 2, -r / 2 + eta * r / 2, -3.1, r"swing $\eta r/2$", below=True)
    ax.text(0, 2.95, "solid: at rest.  dotted: at full swing", ha="center", va="bottom", fontsize=10,
            color=MUTED)
    save(fig, "two-spheres.svg")


def twenty_six():
    """38.7, B: the 3 x 3 x 3 block with Einstein's sphere of radius d."""
    d = section("ep387_frequency")
    nb = d["nb"]
    counts = [sum(1 for n in nb if sum(map(abs, n)) == k) for k in (1, 2, 3)]
    assert counts == [6, 12, 8]
    radius = (6 / np.pi) ** (1 / 3)  # d over the lattice spacing
    assert abs(radius - 1.2407) < 1e-4
    az, el = np.radians(24), np.radians(20)
    right = np.array([np.cos(az), -np.sin(az), 0])
    up = np.array([np.sin(el) * np.sin(az), np.sin(el) * np.cos(az), np.cos(el)])
    flat = lambda p: (np.asarray(p, float) @ right, np.asarray(p, float) @ up)
    fig, ax = figure(5.6)
    ax.set_aspect("equal")
    ax.axis("off")
    for axis in range(3):  # edges of the block
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                ends = np.zeros((2, 3))
                ends[:, axis] = (-1, 1)
                ends[:, (axis + 1) % 3], ends[:, (axis + 2) % 3] = a, b
                ax.plot(*flat(ends), color=GRID, lw=0.9, zorder=1)
    ax.add_patch(plt.Circle((0, 0), radius, fc="none", ec=TEXT, lw=1.3, ls="--", zorder=2))
    spots = [flat(n) for n in nb] + [(0, 0)]
    gaps = [np.hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(spots) for b in spots[i + 1:]]
    assert min(gaps) > 0.14, min(gaps)
    for k, mark, color, name in ((1, "o", ORANGE, "6 at the faces"), (2, "s", TEAL, "12 at the edges"),
                                 (3, "^", TEXT, "8 at the corners")):
        pts = [flat(n) for n in nb if sum(map(abs, n)) == k]
        ax.plot(*zip(*pts), mark, color=color, ms=9, label=name, zorder=3)
    ax.plot(0, 0, "*", color=TEXT, mec=BG, ms=17, label="the atom in the middle", zorder=4)
    ax.plot([], [], color=TEXT, lw=1.3, ls="--", label="sphere of radius $d$")
    ax.set_xlim(-1.75, 1.75)
    ax.set_ylim(-2.5, 1.75)
    ax.legend(loc="lower center", ncols=2, fontsize=10, columnspacing=1.0, handletextpad=0.4)
    save(fig, "twenty-six.svg")


def silver_wavelengths():
    """38.7, C: silver, four wavelengths on one axis."""
    d = section("ep387_frequency")
    base, factor, ratio = d["base"], d["factor"], d["ratio_real"]
    values = (factor(7e23) / (6 / np.pi) ** (1 / 3) * base * 1e4, d["lam"] * 1e4,
              factor(7e23) / ratio * base * 1e4, d["lam_h"])
    for v, want in zip(values, (58.6, 72.7, 84.4, 90.0)):
        assert abs(v - want) < 0.1, (v, want)
    names = ("springs: $d$ = lattice spacing", "springs: Einstein's $d$", "springs: true distances",
             "from the measured heats")
    fig, ax = figure(3.9)
    ax.set_xlim(45, 102)
    ax.set_ylim(-0.4, 4.6)
    ax.set_yticks([])
    ax.spines[["left"]].set_visible(False)
    for i, (v, name) in enumerate(zip(values, names)):
        y = 3.6 - i
        measured = i == 3
        color = ORANGE if measured else TEAL
        ax.vlines(v, -0.4, y, color=GRID, lw=1)
        ax.plot(v, y, "D" if measured else "o", color=color, ms=9)
        ax.text(v - 1.3 if i > 1 else v + 1.3, y, f"{name}\n{v:.1f} µm", ha="right" if i > 1 else "left",
                va="center", fontsize=10, bbox=dict(fc=BG, ec="none", pad=1))
    ax.set_xlabel("wavelength of silver's vibration (µm)")
    save(fig, "silver-wavelengths.svg")


def copper_two_terms():
    """38.8: copper, one term and two terms, logarithmic scale."""
    d = section("ep388_hydrogen")
    one, two, cu = d["one"], d["two"], d["cu"]
    assert [c[0] for c in cu] == [88, 87, 87, 33.4, 27.7, 23.5]
    T = np.linspace(20, 92, 500)
    fig, ax = figure(5.0)
    ax.semilogy(T, [one(240, x) for x in T], color=TEAL, lw=2, ls="--", label=r"one term, $\theta=240$")
    ax.semilogy(T, [two(320, x) for x in T], color=ORANGE, lw=2.2, label=r"two terms, $\theta=320$")
    ax.semilogy([c[0] for c in cu], [c[1] for c in cu], "o", mfc=BG, mec=TEXT, mew=1.6, ms=8,
                label="measured, copper")
    ax.set_xlim(19, 93)
    ax.set_ylim(5e-3, 8)
    ax.set_yticks([0.01, 0.1, 1], ["0.01", "0.1", "1"])
    ax.set_xlabel("absolute temperature $T$ (K)")
    ax.set_ylabel("atomic heat (cal per g-atom and deg)")
    ax.legend(loc="lower right")
    save(fig, "copper-two-terms.svg")


def slow_share():
    """38.9: heat against T/theta for one frequency, two shares, and a density with a slow end."""
    d = section("ep389_theorem")
    g, heat = d["g"], d["heat"]
    T = np.logspace(np.log10(0.02), np.log10(2), 300)
    one = [g(1 / x) for x in T]
    half = [0.5 * (g(1 / x) + g(0.5 / x)) for x in T]
    spread = [heat(x, 2, 3, n=2000) for x in T]
    assert abs(heat(0.02, 2, 3) / 0.02**3 / (3 * d["K"](2)) - 1) < 3e-3  # C/3R = 3 K_2 tau^3 at the slow end
    fig, ax = figure(5.0)
    ax.loglog(T, one, color=TEAL, lw=2, ls="--", label=r"one frequency $\nu_0$")
    ax.loglog(T, half, color=TEXT, lw=1.8, ls="-.", label=r"half at $\nu_0$, half at $\nu_0/2$")
    ax.loglog(T, spread, color=ORANGE, lw=2.2, label=r"spread, $\varphi=3x^2$ up to $\nu_0$")
    ax.set_xlim(0.02, 2)
    ax.set_ylim(1e-8, 3)
    ax.set_xticks([0.02, 0.1, 0.5, 2], ["0.02", "0.1", "0.5", "2"])
    ax.set_xlabel(r"$T/\theta$, with $\theta=h\nu_0/k$ (no unit)")
    ax.set_ylabel(r"heat as a share of $3R$")
    ax.legend(loc="lower right")
    save(fig, "slow-share.svg")


FIGURES = (heat_of_diamond, free_constant, diamond_curve, diamond_band, ammonia_yield, two_spheres,
           twenty_six, silver_wavelengths, copper_two_terms,
           slow_share)

if __name__ == "__main__":
    ARGS.output.mkdir(parents=True, exist_ok=True)
    wanted = ARGS.only.split(",") if ARGS.only else None
    for draw in FIGURES:
        if not wanted or draw.__name__ in wanted:
            draw()
            print(draw.__name__, "PASS")
