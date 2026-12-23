"""Draw the Chapter 27 figures as dark SVG files.

Usage: python -X utf8 code/ch27/figures.py [output-folder] [--only name,name]

Functions and values come from the section scripts beside this file. Where a script keeps a table
inside a function, the numbers are read from the table or the display of the section text.
Each take is checked.
"""

from argparse import ArgumentParser
from contextlib import redirect_stdout
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from math import atan, cos, degrees, log, radians, sin
from pathlib import Path
import re
import runpy
import sys

HERE = Path(__file__).resolve()
CHAPTER = HERE.parents[2] / "ch27"
_parser = ArgumentParser(description=__doc__)
_parser.add_argument("output", nargs="?", type=Path, default=CHAPTER / "fig")
_parser.add_argument("--only")
ARGS = _parser.parse_args()

_spec = spec_from_file_location("style", HERE.parents[1] / "ch28" / "figures.py")
sys.argv = sys.argv[:1]  # the style module reads argv[1]
style = module_from_spec(_spec)
_spec.loader.exec_module(style)
style.OUTPUT = ARGS.output
style.plt.rcParams["svg.hashsalt"] = "ch27"
plt, np, figure, save = style.plt, style.np, style.figure, style.save
TEXT, ORANGE, TEAL, MUTED, GRID, BG = style.TEXT, style.ORANGE, style.TEAL, style.MUTED, style.GRID, style.BG
ARROW = dict(arrowstyle="-|>", color=TEXT, lw=1.3, shrinkA=0, shrinkB=0, mutation_scale=12)


@cache
def script(name):
    """The names that a section script defines; its printed output is dropped."""
    with redirect_stdout(StringIO()):
        return runpy.run_path(str(HERE.parent / f"{name}.py"))


@cache
def text(k):
    return (CHAPTER / f"ep27{k}.md").read_text(encoding="utf-8")


def number(cell):
    return float(cell.replace("−", "-").replace("+", "").replace(",", ""))


def table(k, first_header):
    """Data rows of the one markdown table of section 27.k whose first header cell begins so."""
    lines = text(k).splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith(f"| {first_header}")]
    assert len(starts) == 1, first_header
    rows = []
    for line in lines[starts[0] + 2:]:
        if not line.startswith("|"):
            break
        rows.append([cell.strip() for cell in line.strip("|").split("|")])
    return rows


def surface():
    """u(s, v) of (27.77), from the script of 27.2."""
    d = script("ep272_contacts")
    s, v, u = d["s"], d["v"], d["u"]
    return lambda entropy, volume: float(u.subs({s: entropy, v: volume}))


def cell_two_diagrams():
    """27.1: one Carnot cell of an ideal gas (a = 1, c = 3/2), T from 1 to 1.5, S from 0 to 1."""
    d = script("ep271_areas")
    sp, x, y, c = d["sp"], d["x"], d["y"], 1.5
    vol = sp.exp(x - sp.Rational(3, 2) * sp.log(y))  # S = c log T + log V, x = S, y = T
    assert abs(d["circuit_work"](vol, vol ** -1 * y, (0, 1, 1, 1.5)) - 0.5) < 1e-5
    V = lambda S, T: np.exp(S) * T ** -c
    n, one = np.linspace(0, 1, 100), np.ones(100)
    # sides in the order A(S=0,T=1.5) B(1,1.5) C(1,1) D(0,1)
    sides = [(n, 1.5 * one), (one, 1.5 - 0.5 * n), (1 - n, one), (0 * one, 1 + 0.5 * n)]
    fig, (top, bottom) = figure(7.4, rows=2)
    for ax, to in ((top, lambda S, T: (V(S, T), T / V(S, T))), (bottom, lambda S, T: (S, T))):
        path = [to(S, T) for S, T in sides]
        xs, ys = (np.concatenate(z) for z in zip(*path))
        ax.fill(xs, ys, color=GRID, alpha=0.7)
        for i, (px, py) in enumerate(path):
            ax.plot(px, py, color=ORANGE if i % 2 == 0 else TEAL, ls="-" if i % 2 == 0 else "--", lw=2.2)
        for label, (S, T), dx in zip("ABCD", ((0, 1.5), (1, 1.5), (1, 1), (0, 1)), (-9, 9, 9, -9)):
            px, py = to(S, T)
            ax.plot(px, py, "o", color=TEXT, ms=4)
            dy = -13 if label == "D" and ax is top else 3
            ax.annotate(label, (px, py), (dx, dy), textcoords="offset points", ha="center", fontsize=12)
        ax.margins(0.12, 0.14)
    top.set_title("Volume–pressure: area 0.5", fontsize=11)
    top.set_xlabel("volume $V$")
    top.set_ylabel("pressure $p$")
    bottom.set_title("Entropy–temperature: area 0.5", fontsize=11)
    bottom.set_xlabel("entropy $S$")
    bottom.set_ylabel("temperature $T$")
    bottom.text(0.5, 1.25, "solid: isotherms\ndashed: isentropes", ha="center", va="center", fontsize=10)
    save(fig, "cell-two-diagrams.svg")


def supporting_plane():
    """27.2: the section y = 0 of (27.77), s = 2 + v/2, on which the supporting plane is u = 47."""
    d = script("ep272_contacts")
    u = surface()
    line = lambda v: 2 + v / 2
    env = lambda v: float(d["envelope"](line(v), v))
    low, mix, high = 1, 5 / 4, 3
    assert (line(low), line(mix), line(high)) == (5 / 2, 21 / 8, 7 / 2)
    assert env(mix) == 47 and abs(u(line(mix), mix) - 47 - 49 / 256) < 1e-12 and u(3, 2) == 48
    weight = (mix - low) / (high - low)
    assert weight == 1 / 8
    v = np.linspace(0.75, 3.25, 500)
    fig, ax = figure(5.6)
    ax.plot(v, [u(line(a), a) for a in v], color=ORANGE, lw=2.4)
    ax.plot(v, [env(a) for a in v], color=TEAL, lw=2.4, ls="--")
    ax.plot([low, high], [47, 47], "o", color=TEAL, ms=8)
    ax.plot(mix, u(line(mix), mix), "s", color=ORANGE, ms=7)
    ax.plot(mix, 47, "D", color=TEXT, ms=6, mfc=BG)
    ax.plot(2, 48, "s", color=ORANGE, ms=7)
    for label, a in (("$(5/2,\\,1)$", low), ("$(7/2,\\,3)$", high)):
        ax.text(a, 46.9, label, ha="center", va="top", color=TEAL, fontsize=12)
    ax.text(1.02, 48.45, "homogeneous\nstates (solid)", color=ORANGE, fontsize=10)
    ax.text(2, 48.07, "48 at $(3,2)$", color=ORANGE, ha="center", va="bottom", fontsize=10)
    ax.annotate("at $(21/8,\\,5/4)$: $47+49/256$", (mix, u(line(mix), mix)), (1.55, 47.45),
                fontsize=11, ha="left", arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    ax.text(2, 46.72, "mixtures on the plane, 47 (dashed)\nat $v=5/4$: weight 1/8 on $(7/2,\\,3)$",
            color=TEAL, ha="center", va="top", fontsize=10.5)
    ax.set_xlim(0.7, 3.3)
    ax.set_ylim(46.05, 48.95)
    ax.set_xlabel("volume $v$, along $s=2+v/2$")
    ax.set_ylabel("energy $u$")
    save(fig, "supporting-plane.svg")


def grazing_ray():
    """27.3: the profile s = 5/2 of the model (27.127), one centimeter per unit of v."""
    ku = float(re.search(r"\\kappa_u=([\d.]+)\\ ", text(3))[1])
    angle = float(re.search(r"\\alpha_p=([\d.]+)\^\\circ", text(3))[1])
    alpha = atan(ku * 10)
    assert ku == 0.05 and round(degrees(alpha), 2) == angle
    u = surface()
    v = np.linspace(0.45, 1.75, 300)
    z = np.array([-ku * u(2.5, a) for a in v])
    v0, z0 = 1.0, -ku * u(2.5, 1.0)
    slope = -ku * (u(2.5, 1 + 1e-6) - u(2.5, 1 - 1e-6)) / 2e-6
    assert abs(slope - np.tan(alpha)) < 1e-6
    X, Z = v - v0, z - z0
    lit = v >= v0
    fig, (top, bottom) = figure(6.6, rows=2)
    for ax, turn, title in ((top, 0.0, "Model level: the sun stands at 26.57°"),
                            (bottom, -alpha, "Large-volume end lowered by 26.57°")):
        rot = lambda a, b: (a * cos(turn) - b * sin(turn), a * sin(turn) + b * cos(turn))
        xs, zs = rot(X, Z)
        ax.plot(xs[lit], zs[lit], color=ORANGE, lw=3)
        ax.plot(xs[~lit], zs[~lit], color=TEAL, lw=3, ls=(0, (2, 1.4)))
        ray = np.array([-0.55, 0.85])
        for shift in (0.0, 0.2):
            rx, rz = rot(ray, np.tan(alpha) * ray + shift)
            ax.plot(rx, rz, color=TEXT, lw=1.1)
            ax.annotate("", (rx[0], rz[0]), (rx[1], rz[1]), arrowprops=ARROW)
        ax.plot(0, 0, "o", color=TEXT, ms=8, mfc=BG, zorder=4)
        ax.set_aspect("equal", adjustable="datalim")
        ax.set_title(title, fontsize=11)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.spines[["left", "bottom"]].set_visible(False)
    top.text(0.45, 0.05, "lit (solid)", color=ORANGE, fontsize=10.5, va="top")
    top.text(-0.12, -0.3, "shadow\n(dashed)", color=TEAL, fontsize=10.5, ha="left", va="top")
    top.text(0.3, 0.42, "rays", color=TEXT, fontsize=10.5, ha="center")
    top.annotate("grazing point\n$p=10$", (0, 0), (0.35, -0.55), fontsize=10.5,
                 arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    bottom.text(0.45, 0.3, "rays level", color=TEXT, fontsize=10.5, ha="center")
    save(fig, "grazing-ray.svg")


def two_criteria():
    """27.4: the two branches of (27.186)."""
    assert r"S=\sqrt U,\qquad\text{B:}\ S=2+\sqrt U" in text(4)
    U = np.linspace(0, 2.6, 600)
    fig, ax = figure(5.2)
    ax.plot(U, np.sqrt(U), color=ORANGE, lw=2.4)
    ax.plot(U, 2 + np.sqrt(U), color=TEAL, lw=2.4, ls="--")
    ax.axhline(1, color=MUTED, lw=1, ls=":")
    ax.axvline(1, color=MUTED, lw=1, ls=":")
    ax.plot(1, 1, "o", color=ORANGE, ms=8)
    ax.plot(1, 3, "D", color=TEAL, ms=8)
    ax.annotate("", (1, 2.88), (1, 1.12), arrowprops=ARROW)
    ax.text(1.08, 2.25, "same energy,\nentropy 3 > 1", fontsize=10.5, va="center")
    ax.text(2.6, 0.9, "no state of B has $S=1$", ha="right", va="top", fontsize=10.5)
    ax.text(2.6, 3.95, "B (dashed): $S=2+\\sqrt{U}$", color=TEAL, ha="right", fontsize=11)
    ax.text(2.6, 1.72, "A (solid): $S=\\sqrt{U}$", color=ORANGE, ha="right", fontsize=11)
    ax.text(0.94, 1.08, "$(1,1)$", ha="right", va="bottom", fontsize=10.5)
    ax.text(0.94, 3.05, "$(1,3)$", ha="right", va="bottom", fontsize=10.5)
    ax.set_xlim(0, 2.65)
    ax.set_ylim(0, 4.2)
    ax.set_xlabel("energy $U$")
    ax.set_ylabel("entropy $S$")
    save(fig, "two-criteria.svg")


def tangent_intercept():
    """27.5: U(S) of the surface (27.77) at v = 2, its tangent, and F(T) = min over S of U - TS."""
    u = surface()
    U = lambda S: u(S, 2)
    S0 = 4.0
    T0 = (U(S0 + 1e-5) - U(S0 - 1e-5)) / 2e-5
    assert abs(T0 - 22) < 1e-6
    d = script("ep272_contacts")
    s, v = d["s"], d["v"]
    sp = d["sp"]
    T = sp.symbols("T")
    u2 = d["u"].subs(v, 2)
    star = sp.solve(sp.diff(u2, s) - T, s)[0]
    F = sp.lambdify(T, sp.expand(u2.subs(s, star) - T * star))
    assert abs(F(22) - (U(S0) - 22 * S0)) < 1e-9 and F(22) == -19 and F(20) == -12
    fig, (top, bottom) = figure(7.4, rows=2)
    S = np.linspace(0, 4.6, 200)
    top.plot(S, [U(a) for a in S], color=ORANGE, lw=2.4)
    top.plot(S, F(22) + 22 * S, color=TEAL, lw=1.8, ls="--")
    top.plot(S0, U(S0), "o", color=TEXT, ms=7)
    top.plot(0, F(22), "D", color=TEAL, ms=8, clip_on=False, zorder=4)
    top.axhline(0, color=GRID, lw=1)
    top.text(0.15, F(22), "intercept $F=-19$", color=TEAL, va="center", fontsize=11)
    top.text(2.0, 52, "$U(S)$ (solid)", color=ORANGE, ha="right", fontsize=11)
    top.text(3.0, 25, "tangent (dashed)\nslope $T=22$", color=TEAL, fontsize=10.5)
    top.set_xlim(0, 4.6)
    top.set_ylim(-28, 85)
    top.set_xlabel("entropy $S$")
    top.set_ylabel("energy $U$")
    Tn = np.linspace(14, 26, 200)
    bottom.plot(Tn, F(Tn), color=ORANGE, lw=2.4)
    bottom.plot(Tn, F(22) - S0 * (Tn - 22), color=TEAL, lw=1.8, ls="--")
    bottom.plot(22, F(22), "D", color=TEAL, ms=8)
    bottom.text(14.3, -8, "$F(T)$ (solid)", color=ORANGE, va="top", fontsize=11)
    bottom.text(21.6, -25, "slope $-S=-4$\n(dashed)", color=TEAL, ha="right", va="top", fontsize=10.5)
    bottom.text(22.2, -17.5, "$(22,-19)$", fontsize=11)
    bottom.set_xlim(14, 26)
    bottom.set_ylim(-38, 2)
    bottom.set_xlabel("temperature $T$")
    bottom.set_ylabel("$F$")
    save(fig, "tangent-intercept.svg")


def water_lines():
    """27.6: Table 27.6a (Regnault's two formulas as J. Thomson tabulated them)."""
    rows = table(6, "Temperature, °C | Water, mm")
    t, water, ice = (np.array([number(r[i]) for r in rows]) for i in range(3))
    assert len(rows) == 5 and t[2] == 0 and abs(ice[2] - water[2] - 0.010) < 1e-9
    diff = ice - water
    i = int(np.flatnonzero(diff > 0)[0])
    cross = t[i - 1] + diff[i - 1] / (diff[i - 1] - diff[i])
    assert -0.4 < cross < -0.3
    # The two curves differ by less than 2 percent: take away one straight line to see them apart.
    base = lambda x: water[2] + 0.34 * x
    y_cross = np.interp(cross, t, water) - base(cross)
    fig, (top, bottom) = figure(8.0, rows=2)

    def branch(values, below, color, marker):
        for side, keep in ((below, "-"), (not below, ":")):
            xs = np.r_[t[t < cross], cross] if side else np.r_[cross, t[t > cross]]
            top.plot(xs, np.interp(xs, t, values) - base(xs), color=color, ls=keep, lw=2.6)
        top.plot(t, values - base(t), marker, color=color, ms=7, mfc=BG)

    branch(ice, True, TEAL, "s")
    branch(water, False, ORANGE, "o")
    top.plot([cross, cross - 0.12], [y_cross, 0.11], color=TEXT, lw=1.8, ls="--")
    top.plot(cross, y_cross, "o", color=TEXT, ms=8)
    top.text(cross + 0.05, 0.11, "ice–water: direction\nonly, not to scale", va="top", fontsize=10)
    top.text(1.0, 0.075, "ice–vapor\n(squares)", color=TEAL, ha="center", fontsize=10.5)
    top.text(1.25, -0.035, "water–vapor\n(circles)", color=ORANGE, ha="center", va="top", fontsize=10.5)
    top.text(-2.15, -0.075, "solid: stable pair; dotted: not", va="center", fontsize=10)
    top.set_ylim(-0.09, 0.12)
    top.set_ylabel("pressure − (4.600 + 0.34 t) mm")
    bottom.axhline(0, color=GRID, lw=1.4)
    bottom.plot(t, diff, "D-", color=TEXT, ms=5, lw=1.6)
    bottom.plot(cross, 0, "o", color=TEXT, ms=8)
    bottom.annotate(f"equal at {cross:.2f} °C".replace("-", "−"), (cross, 0), (-1.9, 0.045), fontsize=10.5,
                    arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    bottom.set_ylabel("ice minus water (mm)")
    for ax in (top, bottom):
        ax.set_xlim(-2.25, 2.25)
        ax.set_xlabel("temperature t (°C)")
    save(fig, "water-lines.svg")


def common_tangent():
    """27.6: the model (27.329) with w = 5/2 and its coexistence and spinodal curves."""
    x1, x2 = (float(a) for a in re.search(r"touches at \$x=([\d.]+)\$ and \$([\d.]+)\$", text(6)).groups())
    s1, s2 = (float(a) for a in re.search(r"fractions are \$x=([\d.]+)\$ and \$([\d.]+)\$", text(6)).groups())
    w = 2.5
    g = lambda x, m=w: x * np.log(x) + (1 - x) * np.log(1 - x) + m * x * (1 - x)
    slope = lambda x: log(x / (1 - x)) + w * (1 - 2 * x)
    assert abs(slope(x1)) < 1e-4 and abs(x1 + x2 - 1) < 1e-6
    assert all(abs(x * (1 - x) - 1 / (2 * w)) < 1e-5 for x in (s1, s2))
    x = np.linspace(0.001, 0.999, 600)
    fig, (top, bottom) = figure(7.6, rows=2, sharex=True)
    top.plot(x, g(x), color=ORANGE, lw=2.4)
    top.plot([0, 1], [g(x1)] * 2, color=TEAL, lw=1.6, ls="--")
    top.plot([x1, x2], [g(x1)] * 2, "o", color=TEAL, ms=8)
    top.plot([s1, s2], [g(s1), g(s2)], "s", color=ORANGE, ms=7, mfc=BG)
    top.set_ylim(-0.12, 0.03)
    top.set_ylabel("$g/RT$ at $w=5/2$")
    top.text(0.5, g(x1) - 0.008, "common tangent (dashed)", color=TEAL, ha="center", va="top", fontsize=10.5)
    top.text(0.5, g(0.5) + 0.008, "squares: spinodal", color=ORANGE, ha="center", va="bottom", fontsize=10.5)
    bottom.plot(x, np.where(np.abs(x - 0.5) < 2e-3, 2, np.log(x / (1 - x)) / np.where(x == 0.5, 1, 2 * x - 1)),
                color=TEAL, lw=2.4)
    bottom.plot(x, 1 / (2 * x * (1 - x)), color=ORANGE, lw=2.2, ls="--")
    bottom.axhline(w, color=MUTED, lw=1, ls=":")
    bottom.plot([x1, x2], [w, w], "o", color=TEAL, ms=8)
    bottom.plot([s1, s2], [w, w], "s", color=ORANGE, ms=7, mfc=BG)
    bottom.plot(0.5, 2, "D", color=TEXT, ms=8)
    bottom.text(0.5, 1.94, "critical point, $w=2$", ha="center", va="top", fontsize=10.5)
    bottom.text(0.5, 2.82, "coexistence\n(solid)", color=TEAL, ha="center", fontsize=10.5)
    bottom.text(0.5, 2.22, "spinodal\n(dashed)", color=ORANGE, ha="center", va="bottom", fontsize=10.5)
    bottom.set_xlim(0, 1)
    bottom.set_ylim(1.75, 3.05)
    bottom.set_xlabel("mole fraction $x$")
    bottom.set_ylabel("$w$")
    save(fig, "common-tangent.svg")


def two_walls():
    """27.7: the sliding vessels of (27.361f) at three positions. A drawing of the arrangement."""
    assert r"p_2-(p_1+p_2)+p_1=0" in text(7)
    fig = plt.figure(figsize=(style.WIDTH, 7.0))
    ax = fig.add_axes((0.02, 0.03, 0.96, 0.95))
    ax.set_xlim(-0.08, 2.1)
    ax.set_ylim(-0.55, 3.1)
    ax.axis("off")
    for row, (shift, title) in enumerate(((0.0, "A and B coincide: the mixture"), (0.5, "B half drawn out"),
                                          (1.0, "B drawn out: two gases apart"))):
        base = 2.2 - row * 1.05
        h = 0.56
        ax.text(0, base + 0.72, title, fontsize=11)
        one = [(a, b) for a in np.arange(0.07, 1, 0.14) for b in (0.12, 0.38)]
        two = [(shift + a, b) for a in np.arange(0.11, 1, 0.14) for b in (0.24, 0.48)]
        ax.plot(*zip(*[(a, base + b) for a, b in one]), "o", color=ORANGE, ms=4.5)
        ax.plot(*zip(*[(a, base + b) for a, b in two]), "^", color=TEAL, ms=5, mfc=BG)
        # vessel A: fixed; its right end passes gas 2
        ax.plot([1, 0, 0, 1], [base + h, base + h, base, base], color=TEXT, lw=2.6)
        ax.plot([1, 1], [base, base + h], color=TEXT, lw=2, ls=(0, (4, 2)))
        # vessel B: movable; its left end passes gas 1
        lift = 0.035
        ax.plot([shift, shift + 1, shift + 1, shift], [base + h + lift, base + h + lift, base - lift, base - lift],
                color=MUTED, lw=2.6)
        ax.plot([shift, shift], [base - lift, base + h + lift], color=MUTED, lw=2.4, ls=(0, (1, 1.2)))
        ax.text(0.02, base + h + 0.06, "A", fontsize=12, color=TEXT, va="bottom")
        ax.text(shift + 0.98, base + h + 0.06, "B", fontsize=12, color=MUTED, ha="right", va="bottom")
        labels = []
        if shift < 1:
            labels.append(((shift + 1) / 2, "$p_1+p_2$"))
        if shift > 0:
            labels += [(shift / 2, "$p_1$"), ((1 + shift + 1) / 2, "$p_2$")]
        for a, label in labels:
            ax.text(a, base - 0.09, label, ha="center", va="top", fontsize=12)
    # key
    ax.plot([0, 0.14], [-0.3, -0.3], color=TEXT, lw=2, ls=(0, (4, 2)))
    ax.text(0.18, -0.3, "wall of A: passes gas 2 (triangles)", va="center", fontsize=10)
    ax.plot([0, 0.14], [-0.45, -0.45], color=MUTED, lw=2.4, ls=(0, (1, 1.2)))
    ax.text(0.18, -0.45, "wall of B: passes gas 1 (circles)", va="center", fontsize=10)
    save(fig, "two-walls.svg")


def mixing_entropy():
    """27.7: -(x log x + (1 - x) log(1 - x)), from the function mix of the script."""
    mix = script("ep277_mixing")["mix"]
    third = mix((1, 2)) / 3
    assert f"{third:.4f}" == "0.6365"
    x = np.linspace(0, 1, 401)
    fig, ax = figure(4.8)
    ax.plot(x, [mix((a, 1 - a)) for a in x], color=ORANGE, lw=2.4)
    ax.plot(1 / 3, third, "o", color=TEXT, ms=8)
    ax.plot(0.5, mix((1, 1)) / 2, "D", color=TEAL, ms=7)
    ax.plot([1 / 3, 1 / 3], [0, third], color=MUTED, lw=1, ls=":")
    ax.annotate("one and two moles:\n$x=1/3$, 0.6365", (1 / 3, third), (0.36, 0.3), fontsize=10.5,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    ax.text(0.5, 0.72, "greatest: $\\log 2=0.6931$", color=TEAL, ha="center", va="bottom", fontsize=10.5)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 0.8)
    ax.set_xticks([0, 1 / 3, 0.5, 1], ["0", "1/3", "1/2", "1"])
    ax.set_xlabel("mole fraction $x$ of the first gas")
    ax.set_ylabel("$\\Delta S/R$ per mole of mixture")
    save(fig, "mixing-entropy.svg")


def favre_cells():
    """27.8: the table of Favre's six cells as Gibbs prints it."""
    rows = table(8, "Cell | $W$")
    assert len(rows) == 6
    fig = plt.figure(figsize=(style.WIDTH, 8.0))
    ax = fig.add_axes((0.04, 0.1, 0.92, 0.82))
    kinds = (("decrease of energy", dict(color=MUTED)), ("electrical work $W$", dict(color=ORANGE)),
             ("heat received $Q$", dict(color=BG, edgecolor=TEAL, hatch="////", lw=1.2)))
    for i, row in enumerate(rows):
        name = row[0].replace("+", " + ")
        work, energy, heat = number(row[1]), number(row[2]), number(row[4])
        pressure = 0 if "none" in row[3] else number(row[3])
        assert work == -energy + pressure + heat, row
        y = i * 4.2
        ax.text(700, y - 0.55, name, fontsize=11)
        for j, (value, (label, look)) in enumerate(zip((-energy, work, heat), kinds)):
            ax.barh(y + j * 0.85 + 0.2, value, 0.75, label=label if i == 0 else None, **look)
            end = f"{value:+.0f}" if j == 2 else f"{value:.0f}"
            ax.text(max(value, 0) + 800, y + j * 0.85 + 0.2, end.replace("-", "−"), va="center", fontsize=9.5)
    ax.axvline(0, color=TEXT, lw=1)
    ax.set_xlim(-6200, 62000)
    ax.set_ylim(24.4, -1.3)
    ax.set_yticks([])
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.set_xticks([0, 20000, 40000], ["0", "20,000", "40,000"])
    ax.set_xlabel("calories per equivalent")
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncols=2, fontsize=10)
    save(fig, "favre-cells.svg")


FIGURES = (cell_two_diagrams, supporting_plane, grazing_ray, two_criteria, tangent_intercept, water_lines,
           common_tangent, two_walls, mixing_entropy, favre_cells)


def main():
    ARGS.output.mkdir(parents=True, exist_ok=True)
    only = ARGS.only.split(",") if ARGS.only else [f.__name__ for f in FIGURES]
    for draw in FIGURES:
        if draw.__name__ in only:
            draw()
    print(f"{len(only)} figures written: PASS")


if __name__ == "__main__":
    main()
