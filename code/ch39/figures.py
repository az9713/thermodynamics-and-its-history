"""Draw the Chapter 39 figures as dark SVG files.

Usage: python -X utf8 code/ch39/figures.py [output-folder] [--png FOLDER] [--only name,name]

The style and the command line are those of code/ch35/figures.py. The data are taken from the
section scripts beside this file; each take is checked. A list that only a section file or an
older script holds is read from that file, not typed again. The script of 39.3 is slow, and its
one plotted law is a single exponential; the figure checks that the script still has that line.
"""

import ast
from contextlib import redirect_stdout
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from pathlib import Path
import random
import re
import sys

from matplotlib.patches import FancyBboxPatch

HERE = Path(__file__).resolve()
ROOT = HERE.parents[2]
_argv = sys.argv
if len(_argv) == 1 or _argv[1].startswith("--"):
    _argv = [_argv[0], str(ROOT / "ch39/fig"), *_argv[1:]]
_spec = spec_from_file_location("older", HERE.parents[1] / "ch35" / "figures.py")
older = module_from_spec(_spec)
sys.argv = _argv
_spec.loader.exec_module(older)
ARGS, style, save = older.ARGS, older.style, older.save
style.plt.rcParams["svg.hashsalt"] = "ch39"
plt, np, figure = style.plt, style.np, style.figure
TEXT, ORANGE, TEAL, MUTED, GRID, BG = style.TEXT, style.ORANGE, style.TEAL, style.MUTED, style.GRID, style.BG


@cache
def section(name):
    """The names that a section script defines; its printed output is dropped."""
    path = HERE.parent / f"{name}.py"
    space = {"__name__": "older", "__file__": str(path)}
    with redirect_stdout(StringIO()):
        exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), space)
    return space


def text_of(k):
    return (ROOT / f"ch39/ep39{k}.md").read_text(encoding="utf-8")


def table(text, header):
    """The rows of the first Markdown table whose header line starts with these words."""
    lines = text[text.index(header):].splitlines()[2:]
    rows = []
    for line in lines:
        if not line.startswith("|"):
            break
        rows.append([c.strip() for c in line.strip("|").split("|")])
    return rows


def plain(ax):
    ax.spines[["top", "right"]].set_visible(False)


def drawing(height, xlim, ylim):
    """A schematic: no axes, equal units, no wide margins."""
    fig, ax = figure(height)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    return fig, ax


def arrow(ax, a, b, color=TEXT, lw=1.6, ls="-", style_="-|>"):
    ax.annotate("", b, a, arrowprops=dict(arrowstyle=style_, color=color, lw=lw, ls=ls, shrinkA=0, shrinkB=0,
                                          mutation_scale=13))


def invitation_line():
    """39.1: the dated acts of part 1, and "about sixteen months"."""
    rows = table(text_of(1), "| Date | Act | Known from |")
    assert [r[0] for r in rows] == ["11 June 1910", "early July 1910", "26 July 1910", "15 June 1911",
                                    "30 October 1911", "30 October to 3 November", "16 November 1911"]
    assert "(y, m + 1) == (1910, 6)" in (HERE.parent / "ep391_invitation.py").read_text(encoding="utf-8")
    # decimal years of the rows, in their order; the sessions share the point of the opening
    at = [1910 + 5.35 / 12, 1910 + 6.1 / 12, 1910 + 6.83 / 12, 1911 + 5.47 / 12, 1911 + 9.97 / 12, None,
          1911 + 10.5 / 12]
    place = [1910.40, 1910.57, 1910.74, 1911.38, 1911.66, None, 1911.99]
    fig = plt.figure(figsize=(style.WIDTH, 7.0))
    ax = fig.add_axes((0, 0.03, 1, 0.96))
    ax.set_xlim(0, 1)
    ax.set_ylim(1912.12, 1910.27)
    ax.axis("off")
    ax.plot([0.2, 0.2], [1910.35, 1912.0], color=GRID, lw=2)
    for year in (1910.5, 1911.0, 1911.5, 1912.0):
        ax.plot([0.175, 0.2], [year, year], color=MUTED, lw=1)
        name = f"{'July' if year % 1 else 'Jan'} {int(year)}"
        ax.text(0.165, year, name, ha="right", va="center", color=MUTED, fontsize=9)
    for (date, act, known), y, ty in zip(rows, at, place):
        if y is None:
            continue
        printed = known.startswith(("print", "title"))
        ax.plot(0.2, y, "o" if printed else "s", ms=8, mec=TEAL if printed else ORANGE,
                mfc=TEAL if printed else BG, mew=1.6, zorder=3)
        ax.plot([0.215, 0.29], [y, ty], color=GRID, lw=1)
        if date == "30 October 1911":
            date, act = "30 Oct. to 3 Nov. 1911", "Solvay opens the council; sessions"
        ax.text(0.30, ty, f"{date}\n{act}\n({known})", va="center", fontsize=9.5, linespacing=1.25)
    end, start = 1911 + 9.97 / 12, 1910 + 5.9 / 12  # end of October 1911, sixteen months back: end of June 1910
    ax.plot([0.245, 0.245], [start, end], color=TEXT, lw=4, solid_capstyle="butt")
    ax.text(0.27, 1911.02, "“about sixteen months” before\nthe end of October 1911:\nback to the end of June 1910",
            va="center", fontsize=9.5)
    ax.plot(0.04, 1912.085, "o", color=TEAL, ms=7)
    ax.text(0.075, 1912.085, "print of the time", va="center", fontsize=9.5)
    ax.plot(0.44, 1912.085, "s", mec=ORANGE, mfc=BG, ms=7, mew=1.6)
    ax.text(0.475, 1912.085, "quoted or later", va="center", fontsize=9.5)
    save(fig, "invitation-line.svg")


def two_emission_laws():
    """39.2: energy against time, February and July (one random run of each)."""
    src = text_of(2)
    assert "nur in einem solchen Zeitpunkt" in src
    rnd = random.Random(1911)

    def february(eta, end):
        t, U, pts = 0.0, 0.0, [(0.0, 0.0)]
        next_level = 1.0  # time of the next level
        n = 0
        while t < end:
            drop = t + rnd.expovariate(eta * n) if n else float("inf")
            gain = t + (int(U + 1e-9) + 1 - U)
            new = min(drop, gain, end)
            U += new - t
            t = new
            pts.append((t, U))
            if new == drop:
                U -= 1
                n -= 1
                pts.append((t, U))
            elif new == gain:
                n += 1
        return pts

    def july(eta, end):
        t, pts = 0.0, [(0.0, 0.0)]
        level = 1
        while t + 1 <= end:
            t += 1
            pts.append((t, level))
            if rnd.random() < eta:
                pts.append((t, 0))
                level = 1
            else:
                level += 1
        pts.append((end, pts[-1][1] + end - t))
        return pts

    fig, (up, low) = older.grid_of(5.8, 2, 1)
    for ax, pts, name, color in ((up, february(1.0, 12), "February, $\\eta\\tau=1$: one element leaves", TEAL),
                                 (low, july(0.4, 12), "July, $\\eta=0.4$: all leaves, at a level", ORANGE)):
        plain(ax)
        ax.plot(*zip(*pts), color=color, lw=2)
        top = int(max(u for _, u in pts)) + 1
        for m in range(1, top + 1):
            ax.axhline(m, color=GRID, lw=0.8, ls=":", zorder=0)
        ax.set_yticks(range(top + 1))
        ax.set_ylim(0, top + 0.3)
        ax.set_xlim(0, 12)
        ax.set_title(name, fontsize=10.5)
        ax.set_ylabel(r"$U/h\nu$")
    low.set_xlabel(r"time, in units of $\tau$")
    save(fig, "two-emission-laws.svg")


def number_law():
    """39.2: P_n of the February law against the count with the same mean."""
    d = section("ep392_emission")
    P, G = d["P"][:5], d["G"][:5]
    assert [round(v, 3) for v in P] == [0.262, 0.504, 0.207, 0.026, 0.001]
    assert G == [0.5, 0.25, 0.125, 0.0625, 0.03125]
    fig, ax = figure(4.4)
    n = np.arange(5)
    ax.bar(n - 0.19, P, 0.36, color=TEAL, label="law of February, $\\eta\\tau=1$")
    ax.bar(n + 0.19, G, 0.36, color=BG, edgecolor=ORANGE, hatch="////", lw=1.4, label="the count, mean 1")
    for k, (p, g) in enumerate(zip(P, G)):
        ax.text(k - 0.19, p + 0.008, f"{p:.3f}", ha="center", va="bottom", fontsize=8.5, rotation=90)
        ax.text(k + 0.19, g + 0.008, f"{g:.4f}", ha="center", va="bottom", fontsize=8.5, rotation=90)
    ax.set_ylim(0, 0.68)
    ax.set_xlabel("number $n$ of elements in one oscillator")
    ax.set_ylabel("probability $P_n$")
    ax.legend(loc="upper right")
    save(fig, "number-law.svg")


def slow_filling():
    """39.3: the share t/t0 against the exact curve."""
    assert "share = 1 - exp(-r_)" in (HERE.parent / "ep393_ether.py").read_text(encoding="utf-8")
    r = np.linspace(0, 4, 400)
    fig, ax = figure(4.4)
    ax.plot(r, 1 - np.exp(-r), color=TEAL, lw=2.4, label=r"exact, $1-e^{-t/t_0}$")
    ax.plot(r[r <= 1.05], r[r <= 1.05], color=ORANGE, lw=2, ls="--", label=r"first order, $t/t_0$")
    ax.axhline(1, color=MUTED, lw=1, ls=":")
    exact = 1 - np.exp(-0.1)
    assert round(exact, 3) == 0.095
    ax.plot(0.1, exact, "o", color=TEXT, ms=6)
    ax.annotate(f"at $t=t_0/10$:\ncurve {exact:.3f}, line 0.100", (0.1, 0.1), (0.95, 0.24), fontsize=10,
                arrowprops=dict(arrowstyle="-", color=MUTED, shrinkB=5))
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 1.3)
    ax.set_xlabel("time, in units of $t_0$")
    ax.set_ylabel("share of $kT$ reached")
    ax.legend(loc="upper left", ncol=2, fontsize=9.5)
    save(fig, "slow-filling.svg")


def charge_against_c2():
    """39.4: the unit of charge that follows from each c2."""
    d = section("ep394_constant")
    e, s = d["e"], d["s_planck"]
    src = (HERE.parent / "ep394_constant.py").read_text(encoding="utf-8")
    assert "for v in (4.23, 4.65, 4.79, 4.89)" in src
    c2 = np.linspace(14000, 15100, 300)
    fig, ax = figure(4.8)
    ax.plot(c2, [e(s, x * 1e-4) for x in c2], color=TEAL, lw=2.4, label=r"$e$ from the radiation constants")
    for v, ls in zip((4.23, 4.65, 4.79, 4.89), ((0, (1, 1.5)), "-.", "--", "-")):
        ax.axhline(v, color=MUTED, lw=1.1, ls=ls)
        ax.text(15090, v + 0.012, f"{v:.2f}", ha="right", va="bottom", fontsize=10)
    for x, mark in ((14200, "o"), (14600, "D")):
        y = e(s, x * 1e-4)
        ax.plot(x, y, mark, color=ORANGE, ms=8, zorder=4, label=f"$c_2={x}$: $e={y:.2f}$")
    ax.set_xlim(14000, 15100)
    ax.set_ylim(4.1, 5.45)
    ax.set_xlabel(r"$c_2$ ($\mu$m K)")
    ax.set_ylabel(r"$e$ ($10^{-10}$ esu)")
    ax.legend(loc="upper left")
    save(fig, "charge-against-c2.svg")


def slope_factor():
    """39.4: S(phi), with the ranges of the two groups of measurements."""
    S = section("ep394_constant")["S"]
    x = np.linspace(0.001, 30, 600)
    fig, ax = figure(4.2)
    ax.plot(x, [S(v) for v in x], color=TEAL, lw=2.4)
    ax.plot(x, x, color=MUTED, lw=1, ls=":")
    ax.text(21, 18.2, r"the line $\phi$", color=MUTED, fontsize=10)
    ax.axvspan(0, 1, color=ORANGE, alpha=0.3, lw=0)
    ax.axvspan(8, 29, color=MUTED, alpha=0.14, lw=0)
    for edge in (8, 29):
        ax.axvline(edge, color=MUTED, lw=1, ls="--")
    ax.text(1.4, 26, "Rubens:\n$\\phi<1$", fontsize=10)
    ax.text(18.5, 5, "Warburg: $\\phi$ from 8 to 29", ha="center", fontsize=10, bbox=dict(fc=BG, ec="none", pad=2))
    ax.set_xlim(0, 30)
    ax.set_ylim(0, 31)
    ax.set_xlabel(r"$\phi=c_2/\lambda T$ (no unit)")
    ax.set_ylabel(r"$S(\phi)$ (no unit)")
    save(fig, "slope-factor.svg")


def equal_rings():
    """39.5: ellipses that enclose areas h, 2h, 3h, 4h. Schematic of (39.241)."""
    fig, ax = drawing(4.0, (-2.9, 3.0), (-1.95, 2.25))
    t = np.linspace(0, 2 * np.pi, 300)
    for n in (1, 2, 3, 4):
        a, b = 1.35 * np.sqrt(n), 0.82 * np.sqrt(n)
        ax.fill(a * np.cos(t), b * np.sin(t), fc=TEAL, alpha=0.09, lw=0)
        ax.plot(a * np.cos(t), b * np.sin(t), color=TEAL, lw=1.8)
    ax.plot(0, 0, "o", color=ORANGE, ms=6)
    arrow(ax, (-2.85, 0), (3.0, 0), MUTED, 1)
    arrow(ax, (0, -1.9), (0, 2.15), MUTED, 1)
    ax.text(2.98, -0.12, "$q$", ha="right", va="top", fontsize=12)
    ax.text(0.1, 2.1, "$p$", fontsize=12, va="top")
    for n in (1, 2, 3, 4):
        x, y = 1.35 * np.sqrt(n) * np.cos(0.8), 0.82 * np.sqrt(n) * np.sin(0.8)
        ax.plot(x, y, "o", color=ORANGE, ms=6, zorder=4)
        ax.text(x + 0.07, y + 0.02, f"{n}" if n > 1 else "1", fontsize=10, va="bottom", zorder=5)
    ax.text(-2.85, 2.2, "each ring has the area $h$;\non curve $n$, $U=nh\\nu$", fontsize=10, va="top")
    save(fig, "equal-rings.svg")


def turned_axes():
    """39.5: one motion, two systems of axes."""
    assert "axes turned by 45 degrees" in (HERE.parent / "ep395_probability.py").read_text(encoding="utf-8")
    fig, axes = older.grid_of(3.1, 1, 2)
    c = np.cos(np.pi / 4)
    for ax, turn, names, title in ((axes[0], 0, ("x", "y"), "energies $h\\nu$ and $0$"),
                                   (axes[1], np.pi / 4, ("x'", "y'"), "energies $h\\nu/2$ and $h\\nu/2$")):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.35, 1.45)
        ax.set_ylim(-1.3, 1.45)
        for a, name in zip((turn, turn + np.pi / 2), names):
            u = np.array([np.cos(a), np.sin(a)])
            arrow(ax, -1.15 * u, 1.15 * u, MUTED, 1)
            ax.text(*(1.32 * u), f"${name}$", ha="center", va="center", fontsize=12)
        arrow(ax, (-1, 0), (1, 0), ORANGE, 3, style_="<|-|>")
        if turn:
            for u in (np.array([c, c]), np.array([c, -c])):
                tip = u * c
                ax.plot([1, tip[0]], [0, tip[1]], color=TEAL, lw=1, ls=":")
                arrow(ax, (0, 0), tip, TEAL, 2.2, "--")
        ax.set_title(title, fontsize=10)
    save(fig, "turned-axes.svg")


def thirteen_numbers():
    """39.6: the table of p. 249 against the values that stood in May 1911 (§37.10)."""
    d = section("ep396_perrin")
    values = d["table"]
    rows = table(text_of(6), "| line, as printed |")
    names = [r[1] for r in rows]
    assert len(names) == 14 and "> 45" in rows[0][2]
    names = names[1:]
    printed = [float(r[2].split()[0].replace(",", ".")) for r in rows[1:]]
    assert printed == values
    src = (HERE.parents[1] / "ch37" / "ep3710_drops.py").read_text(encoding="utf-8")
    may = ast.literal_eval(re.search(r"^standing = (\[.*\])$", src, re.M)[1])
    assert may == [61.75, 62, 65, 65.6, 68.3, 68.8, 70, 70.6, 59.2]
    short = ["gas viscosity", "heights of grains", "displacement", "rotation", "diffusion", "opalescence",
             "blue of the sky (?)", "charged spheres", "charge of alpha", "helium", "radium lost",
             "energy radiated", "black body"]
    for name, word in zip(names, ["viscosity", "height", "displacement", "rotation", "diffusion", "opalescence",
                                  "sky", "spheres", "alpha", "helium", "radium", "energy", "spectrum"]):
        assert word in name, (name, word)
    alpha, grains = {8, 9, 10, 11}, {1, 2}
    then = {1: 68.3, 2: 68.8, 3: 65, 8: 62, 10: 70.6}  # the lines that §39.6 names as kept or coming back
    fig, ax = figure(7.0)
    for i, v in enumerate(values):
        mark, color = ("s", ORANGE) if i in alpha else ("D", TEAL) if i in grains else ("o", TEXT)
        ax.plot([55, 80], [i, i], color=GRID, lw=0.6, zorder=0)
        ax.plot(v, i, mark, color=color, ms=7.5)
        if i in then:
            ax.plot(then[i], i, "o", mfc="none", mec=TEXT, mew=1.3, ms=13)
    rest = [may[8], may[0], may[3], may[6]]  # Millikan, Planck, Einstein, Bancelin
    assert rest == [59.2, 61.75, 65.6, 70]
    for v in rest:
        ax.plot(v, 13.4, "o", mfc="none", mec=TEXT, mew=1.3, ms=11)
    assert set(then.values()) | set(rest) == set(may)
    ax.set_yticks([*range(13), 13.4], [*short, "May, no line"], fontsize=9.5)
    ax.set_ylim(14.2, -0.8)
    ax.set_xlim(55, 80)
    ax.set_xlabel(r"$N$ ($10^{22}$ per gram-molecule)")
    for mark, color, fill, label in (("s", ORANGE, ORANGE, "uses the alpha count"),
                                     ("D", TEAL, TEAL, "one set of grains"), ("o", TEXT, TEXT, "other, 1911"),
                                     ("o", TEXT, "none", "value of May 1911")):
        ax.plot([], [], mark, mec=color, mfc=fill, ms=7, label=label)
    fig.legend(loc="outside upper center", ncol=2, fontsize=9.5)
    save(fig, "thirteen-numbers.svg")


def grains_on_wall():
    """39.6: the grains near an absorbing wall, and the number stuck."""
    d = section("ep396_perrin")
    f, n, D, tau = d["f"], d["n"], d["D"], d["tau"]
    assert (n, D, tau) == (7.9e8, 2.3e-11, 121 * 3600)
    fig, (up, low) = older.grid_of(6.6, 2, 1)
    plain(up)
    plain(low)
    x = np.linspace(0, 0.015, 300)  # cm
    for t, hours, ls, color in ((tau / 4, "30 h", ":", TEXT), (tau, "121 h", "-", TEAL), (4 * tau, "484 h", "--", ORANGE)):
        up.plot(x * 1e4, [f(v, t) / n for v in x], color=color, ls=ls, lw=2.2, label=f"after {hours}")
    up.set_xlim(0, 150)
    up.set_ylim(0, 1.1)
    up.set_xlabel(r"distance from the wall ($\mu$m)")
    up.set_ylabel("grains, $f/n$ (no unit)")
    up.legend(loc="lower right")
    s = np.linspace(0, np.sqrt(4 * tau), 100)  # sqrt of the time
    exact = 2 * n * s * np.sqrt(D / np.pi)
    rough = n * s * np.sqrt(D / 2)  # n xi / 2
    assert abs(exact[-1] / rough[-1] - 2 * np.sqrt(2 / np.pi)) < 1e-9
    low.plot(s, exact / 1e6, color=TEAL, lw=2.2, label=r"$2n\sqrt{D\tau/\pi}$")
    low.plot(s, rough / 1e6, color=ORANGE, lw=2, ls="--", label=r"$n\sqrt{D\tau/2}$")
    low.set_xlim(0, s[-1])
    low.set_ylim(0, 6.4)
    low.set_xlabel(r"$\sqrt{\tau}$ (s$^{1/2}$)")
    low.set_ylabel("stuck ($10^6$ per cm²)")
    low.legend(loc="upper left")
    save(fig, "grains-on-wall.svg")


def two_atoms():
    """39.7: two atoms between fixed neighbors. Schematic of (39.372)."""
    fig, ax = drawing(3.3, (-0.3, 6.3), (-1.0, 2.7))

    def spring(x0, x1, y, name):
        xs = np.linspace(x0, x1, 60)
        wave = np.zeros_like(xs)
        wave[8:52] = 0.11 * np.sin(np.linspace(0, 10 * np.pi, 44))
        ax.plot(xs, y + wave, color=MUTED, lw=1.2)
        ax.text((x0 + x1) / 2, y + 0.2, name, ha="center", va="bottom", fontsize=11)

    for y, dirs, title in ((1.55, (1, 1), "in phase: $m\\omega^2=a$"), (-0.35, (-1, 1), "opposed: $m\\omega^2=a+2b$")):
        for x in (0, 6):
            ax.plot([x, x], [y - 0.35, y + 0.35], color=TEXT, lw=4)
        spring(0, 1.75, y, "$a$")
        spring(2.25, 3.75, y, "$b$")
        spring(4.25, 6, y, "$a$")
        for x, way, color in zip((2, 4), dirs, (TEAL, ORANGE)):
            ax.add_patch(plt.Circle((x, y), 0.25, color=color))
            arrow(ax, (x - 0.4 * way, y - 0.45), (x + 0.4 * way, y - 0.45))
        ax.text(3, y + 0.75, title, ha="center", va="bottom", fontsize=10.5)
    save(fig, "two-atoms.svg")


def plate_of_lorentz():
    """39.7: two beams meet a plate, one outgoing beam is followed. Schematic of (39.382)."""
    fig, ax = drawing(3.4, (-2.9, 2.9), (-1.75, 1.75))
    ax.plot([-1.3, 1.3], [0, 0], color=TEXT, lw=5, solid_capstyle="butt")
    ax.text(1.45, 0, "plate $P$", va="center", fontsize=11)
    arrow(ax, (-1.5, 1.5), (-0.05, 0.07), TEAL, 2.4)
    arrow(ax, (-1.5, -1.5), (-0.05, -0.07), ORANGE, 2.4, "--")
    arrow(ax, (0.05, 0.07), (1.5, 1.5), TEXT, 2.8)
    ax.text(-1.55, 1.45, "beam 1,\nfrom above", ha="right", va="top", fontsize=10)
    ax.text(-1.55, -1.45, "beam 2,\nfrom below", ha="right", va="bottom", fontsize=10)
    ax.text(1.55, 1.45, "outgoing:\nshare $r$ of 1,\nshare $1-r$ of 2", va="top", fontsize=10)
    save(fig, "plate-of-lorentz.svg")


def fingers_and_peg():
    """39.7: the pendulum shortened slowly, and Galileo's peg. Schematic of (39.383)."""
    fig, axes = older.grid_of(3.9, 1, 2)
    angle = 0.5
    for ax, title in zip(axes, ("two fingers\nslide down slowly", "a peg stops the\nthread at the lowest point")):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.3, 1.3)
        ax.set_ylim(-3.1, 0.35)
        ax.plot([-0.8, 0.8], [0, 0], color=TEXT, lw=3)
        ax.set_title(title, fontsize=10)
    ax = axes[0]
    y = -1.0
    ax.plot([0, 0], [0, y], color=TEXT, lw=1.4)
    for side in (-1, 1):
        ax.plot([side * 0.09, side * 0.55], [y, y], color=ORANGE, lw=5, solid_capstyle="round")
    arrow(ax, (0.75, y + 0.25), (0.75, y - 0.45), ORANGE)
    for a, ls in ((angle, "-"), (-angle, ":")):
        end = (1.8 * np.sin(a), y - 1.8 * np.cos(a))
        ax.plot([0, end[0]], [y, end[1]], color=TEXT if ls == "-" else MUTED, lw=1.4, ls=ls)
        ax.add_patch(plt.Circle(end, 0.13, fc=TEAL if ls == "-" else BG, ec=TEAL))
    ax.text(0.16, y - 0.75, r"$\ell$", fontsize=13)
    ax.text(0, -3.05, r"$E/\nu$ stays", ha="center", va="bottom", fontsize=11)
    ax = axes[1]
    peg = (0.0, -1.4)
    a = 0.4
    left = (-2.4 * np.sin(a), -2.4 * np.cos(a))
    ax.plot([0, left[0]], [0, left[1]], color=MUTED, lw=1.4, ls=":")
    ax.add_patch(plt.Circle(left, 0.13, fc=BG, ec=TEAL))
    b = 0.63
    right = (peg[0] + 1.0 * np.sin(b), peg[1] - 1.0 * np.cos(b))
    ax.plot([0, peg[0], right[0]], [0, peg[1], right[1]], color=TEXT, lw=1.4)
    ax.add_patch(plt.Circle(right, 0.13, fc=TEAL, ec=TEAL))
    ax.plot(peg[0] - 0.08, peg[1], "o", color=ORANGE, ms=8)
    ax.text(peg[0] - 0.22, peg[1], "peg", ha="right", va="center", fontsize=10, bbox=dict(fc=BG, ec="none", pad=1))
    ax.text(0, -3.05, r"$E/\nu$ changes", ha="center", va="bottom", fontsize=11)
    save(fig, "fingers-and-peg.svg")


def finite_total():
    """39.8: q^3 times the mean energy for three weights."""
    d = section("ep398_poincare")
    areas = d["I_planck"], d["I_A"], d["I_B"]
    assert [round(v, 3) for v in areas] == [6.494, 4.354, 2.656]
    q = np.linspace(0.05, 12, 300)
    fig, ax = figure(4.8)
    for f, name, area, color, ls in ((d["planck"], "Planck: points at $nh\\nu$", areas[0], TEAL, "-"),
                                     (d["yA"], "point at 0, no gap", areas[1], ORANGE, "--"),
                                     (d["yB"], "point at 0, a gap", areas[2], TEXT, "-.")):
        ax.plot(q, [x**3 * f(x) for x in q], color=color, ls=ls, lw=2.2, label=f"{name}: area {area:.3f}")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 2.6)
    ax.set_xlabel(r"$q=h'\nu/kT$ (no unit)")
    ax.set_ylabel(r"$q^3y$ (no unit)")
    ax.legend(loc="upper right", fontsize=9.5)
    save(fig, "finite-total.svg")


def points_and_boxes():
    """39.8: two weights and their mean energies."""
    d = section("ep398_poincare")
    planck, extra = d["planck"], d["extra"]
    delta = 0.4
    fig, (a, b, low) = plt.subplots(3, 1, figsize=(style.WIDTH, 6.6), layout="constrained",
                                    height_ratios=(1, 1, 3.4))
    for ax in (a, b):
        ax.set_xlim(-0.2, 4.6)
        ax.set_ylim(0, 1.25)
        ax.set_yticks([])
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.set_xticks(range(5))
    for n in range(5):
        arrow(a, (n, 0), (n, 1), TEAL, 2.4)
        b.fill_between([n, n + delta], 0, 0.8, color=ORANGE, hatch="///", ec=BG)
    a.set_title(r"points at $nh\nu$", fontsize=10.5)
    b.set_title(rf"boxes of width $\delta h\nu$, here $\delta={delta}$", fontsize=10.5)
    b.set_xlabel(r"energy $\eta/h\nu$")
    q = np.linspace(0.4, 8, 300)
    plain(low)
    low.semilogy(q, [planck(x) for x in q], color=TEAL, lw=2.2, label="points")
    low.semilogy(q, [planck(x) + extra(x, delta) for x in q], color=ORANGE, lw=2.2, ls="--", label="boxes")
    low.set_xlim(0, 8)
    low.set_xlabel(r"$q=h\nu/kT$ (no unit)")
    low.set_ylabel(r"mean energy $y$, in $h\nu$")
    low.legend(loc="upper right")
    save(fig, "points-and-boxes.svg")


def would_be_weight():
    """39.8: the density of the July model divided by the canonical factor."""
    wt = section("ep398_poincare")["wt"]
    fig, (up, low) = older.grid_of(6.2, 2, 1)
    plain(up)
    plain(low)
    edges = np.arange(0, 5)
    for k in edges:
        u = np.linspace(k, k + 1, 50)
        up.plot(u, np.full_like(u, -np.expm1(-1.0) * np.exp(-1.0 * k)), color=ORANGE, lw=2.4,
                label="July model (steps)" if k == 0 else None)
        for x, color, ls, name in ((1.0, TEAL, "-", r"$h\nu/kT=1$"), (2.0, TEXT, "--", r"$h\nu/kT=2$")):
            low.plot(u, [wt(x, v) for v in np.minimum(u, k + 1 - 1e-9)], color=color, ls=ls, lw=2.2,
                     label=name if k == 0 else None)
    u = np.linspace(0, 5, 200)
    up.plot(u, np.exp(-u), color=TEAL, lw=2, ls="--", label=r"$e^{-U/kT}$")
    up.set_ylim(0, 1.15)
    up.set_ylabel(r"density, $h\nu/kT=1$")
    up.legend(loc="upper right")
    low.set_ylim(0, 7.8)
    low.set_ylabel("weight that would be needed")
    low.legend(loc="upper center", ncol=2)
    for ax in (up, low):
        ax.set_xlim(0, 5)
        ax.set_xlabel(r"energy $U/h\nu$")
    save(fig, "would-be-weight.svg")


def question_map():
    """39.9: the fifteen questions of the table of part 5, with chapters and the kind of each answer."""
    rows = table(text_of(9), "| Question | Answer |")
    assert len(rows) == 15
    groups = {0: "Heat, work and direction", 4: "Gases, mixtures and elements",
              11: "Molecules", 13: "Radiation and light"}
    teal, white = TEAL, TEXT
    height = 15 * 1.0 + 4 * 0.6 + 2.2 + 0.4
    fig = plt.figure(figsize=(style.WIDTH, height * 0.62))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set_xlim(0, 10)
    ax.set_ylim(height, 0)
    ax.axis("off")

    def box(x, y, w, h, kind, open_):
        ls = "--" if open_ else "-"
        word = kind.split()[0].rstrip(";,")
        if word == "Law":
            ax.add_patch(plt.Rectangle((x, y), w, h, fc="none", ec=teal, lw=2, ls=ls))
        elif word in ("Theorem", "Theorems"):
            ax.add_patch(FancyBboxPatch((x + 0.1, y + 0.05), w - 0.2, h - 0.1, boxstyle="round,pad=0.05,rounding_size=0.25",
                                        fc="none", ec=white, lw=1.8, ls=ls))
        elif word == "Postulate":
            for d in (-0.04, 0.04):              # half out, half in: the words stay clear
                ax.add_patch(plt.Rectangle((x + d, y + d), w - 2 * d, h - 2 * d, fc="none", ec=ORANGE, lw=1.2, ls=ls))
        elif word == "Count":
            c = 0.25
            pts = [(x + c, y), (x + w - c, y), (x + w, y + c), (x + w, y + h - c), (x + w - c, y + h),
                   (x + c, y + h), (x, y + h - c), (x, y + c)]
            ax.add_patch(plt.Polygon(pts, fc="none", ec=ORANGE, lw=2, ls=ls))
        else:
            ax.add_patch(plt.Rectangle((x, y), w, h, fc="none", ec=MUTED, lw=1, ls=ls))

    for i, (name, word) in enumerate((("law of measurement", "Law"), ("theorem", "Theorem"),
                                      ("postulate", "Postulate"), ("count", "Count"),
                                      ("another kind", "Other"), ("broken line: open", "Other"))):
        x, y = 0.3 + 4.9 * (i % 2), 0.2 + 0.62 * (i // 2)
        box(x, y, 0.7, 0.42, word, i == 5)
        ax.text(x + 0.9, y + 0.21, name, va="center", fontsize=9.5)
    y = 2.2
    for i, (question, answer, kind) in enumerate(rows):
        if i in groups:
            ax.text(5, y + 0.33, groups[i], ha="center", va="center", fontsize=11, color=TEAL, weight="bold")
            y += 0.6
        chapters = []
        for ref in re.findall(r"§§?((?:\d+\.\d+(?:\s*[–,]\s*)?)+)", answer):
            chapters += [int(n) for n in re.findall(r"(\d+)\.\d+", ref)]
        chapters += [int(n) for n in re.findall(r"Chapter (\d+)", answer)]
        chapters = sorted(set(chapters))
        assert chapters, question
        clean = re.sub(r"\*\*|\$", "", kind).replace("10^{22}", "10²²")
        box(0.3, y, 9.4, 0.88, clean, "**open**" in kind)
        ax.text(5, y + 0.2, question.replace("$", ""), ha="center", va="center", fontsize=10.5)
        ax.text(5, y + 0.47, clean, ha="center", va="center", fontsize=8.5)
        word = "Chapter" if len(chapters) == 1 else "Chapters"
        ax.text(5, y + 0.71, f"{word} {', '.join(map(str, chapters))}", ha="center", va="center",
                fontsize=8.5, color=MUTED)
        y += 1.0
    save(fig, "question-map.svg")


def two_factors():
    """39.9: impacts, push and pressure against the number N."""
    spring = section("ep399_close")["spring"]
    N = np.linspace(60e22, 75e22, 100)
    base = spring(67e22)
    vals = [spring(x) for x in N]
    fig, ax = figure(4.6)
    for i, name, color, ls in ((3, "impacts $Z$", TEAL, "-"), (4, "push of each, $j$", ORANGE, "--"),
                               (5, "pressure $p=Zj$", TEXT, "-.")):
        ax.plot(N / 1e22, [v[i] / base[i] for v in vals], color=color, ls=ls, lw=2.4, label=name)
    ax.set_xlim(60, 75)
    ax.set_ylim(0.82, 1.22)
    ax.set_xlabel(r"$N$ ($10^{22}$ per gram-molecule)")
    ax.set_ylabel("share of the value at $N=67$")
    ax.legend(loc="upper left")
    save(fig, "two-factors.svg")


FIGURES = (invitation_line, two_emission_laws, number_law, slow_filling, charge_against_c2, slope_factor,
           equal_rings, turned_axes, thirteen_numbers, grains_on_wall, two_atoms,
           plate_of_lorentz, fingers_and_peg, finite_total, points_and_boxes, would_be_weight, question_map, two_factors)

if __name__ == "__main__":
    ARGS.output.mkdir(parents=True, exist_ok=True)
    wanted = ARGS.only.split(",") if ARGS.only else None
    for draw in FIGURES:
        if not wanted or draw.__name__ in wanted:
            draw()
            print(draw.__name__, "PASS")
