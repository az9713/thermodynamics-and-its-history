"""Draw the Chapter 26 figures as dark SVG files. Every curve is computed here from formulas;
the measured points are read from the Andrews table or typed from the two rewrite plans.

Usage: python -X utf8 code/ch26/figures.py [output-folder]

It uses no other Chapter 26 script (the section scripts are written again).
It fails if two texts in a drawing overlap or a text leaves the drawing.
"""

from csv import DictReader
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys

HERE = Path(__file__).resolve()
CHAPTER = HERE.parents[2] / "ch26"
ANDREWS = HERE.with_name("step6-checks") / "coexistence" / "andrews1869.csv"
OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else CHAPTER / "fig"

_spec = spec_from_file_location("style", HERE.parents[1] / "ch28" / "figures.py")
_argv, sys.argv = sys.argv, sys.argv[:1]  # the style module reads argv[1]
style = module_from_spec(_spec)
_spec.loader.exec_module(style)
sys.argv = _argv
style.OUTPUT = OUTPUT
style.plt.rcParams["svg.hashsalt"] = "ch26"
plt, np, figure = style.plt, style.np, style.figure
TEXT, ORANGE, TEAL, MUTED, GRID, BG = style.TEXT, style.ORANGE, style.TEAL, style.MUTED, style.GRID, style.BG
BLUE, ROSE = "#93c5fd", "#fda4af"


def save(fig, name):
    """Check the texts, then save with the words "modern reconstruction"."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    unused = set()  # tick labels outside the axis limits are not drawn
    for ax in fig.axes:
        for axis in (ax.xaxis, ax.yaxis):
            low, high = sorted(axis.get_view_interval())
            for tick in axis.get_major_ticks() + axis.get_minor_ticks():
                if not low - 1e-9 <= tick.get_loc() <= high + 1e-9:
                    unused |= {tick.label1, tick.label2}
    boxes = [(t.get_text(), t.get_window_extent(renderer).shrunk(0.96, 0.82))
             for t in fig.findobj(plt.Text) if t not in unused and t.get_visible() and t.get_text().strip()]
    width, height = fig.bbox.width, fig.bbox.height
    for i, (word, box) in enumerate(boxes):
        assert box.x0 >= -1 and box.x1 <= width + 1 and box.y0 >= -1 and box.y1 <= height + 1, (name, "outside", word)
        for other, b in boxes[i + 1:]:
            assert not box.overlaps(b), (name, "overlap", word, other)
    style.save(fig, name)


def bisect(f, low, high):
    a = f(low)
    assert a * f(high) <= 0, (low, high)
    for _ in range(200):
        mid = 0.5 * (low + high)
        if f(mid) * a > 0:
            low = mid
        else:
            high = mid
    return 0.5 * (low + high)


# ---- van der Waals in reduced units ----

def pr(v, T):
    return 8 * T / (3 * v - 1) - 3 / v ** 2


def fr(v, T):
    """Free energy per amount, up to a function of T alone."""
    return -(8 * T / 3) * np.log(3 * v - 1) - 3 / v


def turning(T):
    slope = lambda v: -24 * T / (3 * v - 1) ** 2 + 6 / v ** 3
    return bisect(slope, 0.34, 1), bisect(slope, 1, 60)


def outer(P, T):
    v1, v2 = turning(T)
    f = lambda v: pr(v, T) - P
    return bisect(f, 1 / 3 + 1e-12, v1), bisect(f, v2, 1e12)


def coexistence(T):
    """(p_s, v_l, v_g) by equal values of f + p v."""
    v1, v2 = turning(T)

    def J(P):
        vl, vg = outer(P, T)
        return (fr(vl, T) + P * vl) - (fr(vg, T) + P * vg)

    low = max(pr(v1, T), 0) + 1e-9
    ps = bisect(J, low, pr(v2, T) - 1e-9)
    return (ps, *outer(ps, T))


def legend_below(ax, ncol=1, y=-0.2, size=9.5):
    ax.legend(loc="upper center", bbox_to_anchor=(0.45, y), ncol=ncol, fontsize=size, handlelength=2,
              columnspacing=1.2, borderaxespad=0)


def andrews_rows():
    with ANDREWS.open(encoding="utf-8", newline="") as handle:
        rows = list(DictReader(handle))
    assert len(rows) == 83
    return rows


# ---- drawings ----

def andrews_proxy():
    rows = andrews_rows()
    looks = (("I", "13.1 °C", TEAL, "o"), ("II", "21.5 °C", ROSE, "s"), ("III", "31.1 °C", ORANGE, "^"),
             ("IV", "32.5 °C", BLUE, "D"), ("V", "35.5 °C", "#c4b5fd", "v"), ("VI", "48.1 °C", "#a3e635", "P"))
    fig, ax = figure(5.0)
    for key, label, color, marker in looks:
        points = [(float(r["delta_inverse"]), float(r["l"])) for r in rows if r["table"] == key]
        assert points
        ax.plot(*zip(*points), marker=marker, ms=3.8, color=color, lw=1.4, label=label)
    ax.set_xlabel("air-manometer reading $1/\\delta$")
    ax.set_ylabel("volume of carbonic acid, scale $l$")
    ax.grid(color=GRID, lw=0.6, alpha=0.6)
    legend_below(ax, ncol=3)
    save(fig, "andrews-pressure-proxy.svg")


def trace_of_air():
    """26.1: the plateau of 13.1 °C and the pressure rise that a trace of air gives."""
    l0, liquid, p1, inv_eps = 220.3, 37.8, 48.89, 80.96
    model = lambda l, y: p1 + y * inv_eps * ((l0 - liquid) / (l - liquid) - 1)
    for l, y, printed in ((92.7, 1 / 500, 49.27), (46.3, 1 / 1000, 50.55), (168.2, 1 / 500, 48.95)):
        assert abs(model(l, y) - printed) < 0.006, (l, y, model(l, y))
    wanted = (220.3, 168.2, 125.5, 92.7, 66.3, 52.0, 46.3)
    measured = {float(r["l"]): float(r["delta_inverse"]) for r in andrews_rows() if r["table"] == "I"}
    points = [(l, measured[l]) for l in wanted]
    assert [p for _, p in points] == [48.89, 49.00, 49.08, 49.15, 49.28, 49.45, 49.63]
    l = np.linspace(46.3, l0, 300)
    fig, ax = figure(4.9)
    ax.plot(l, model(l, 1 / 500), color=ORANGE, lw=2, label="model, 1/500 of air")
    ax.plot(l, model(l, 1 / 1000), color=BLUE, lw=2, ls="--", label="model, 1/1000 of air")
    ax.plot(*zip(*points), "o", color=TEAL, ms=6, label="Andrews, 13.1 °C")
    ax.set_xlabel("volume $l$ (liquid and vapor together)")
    ax.set_ylabel("air-manometer reading")
    ax.set_ylim(48.7, 52.4)
    ax.grid(color=GRID, lw=0.6, alpha=0.6)
    legend_below(ax)
    save(fig, "trace-of-air.svg")


def running_mean():
    """26.2: bounded motion without a mean kinetic energy; the theorem still holds."""
    tau = np.logspace(0, np.log10(4 ** 6), 2000)

    def integral(t):
        total = 0.25 * min(t, 1.0)  # amplitude 1 before the first block
        for n in range(8):
            for low, high, amp in ((4 ** n, 2 * 4 ** n, 1), (2 * 4 ** n, 4 ** (n + 1), 2)):
                total += amp ** 2 / 4 * max(0, min(t, high) - low)
        return total

    mean = np.array([integral(t) / t for t in tau])
    assert abs(integral(4 ** 7) / 4 ** 7 - 0.75) < 1e-3 and abs(integral(2 * 4 ** 7) / (2 * 4 ** 7) - 0.5) < 1e-3
    amp = np.array([1 if t < 1 or 1 <= t / 4 ** int(np.log(max(t, 1)) / np.log(4)) < 2 else 2 for t in tau])
    fig, (top, bottom) = figure(5.6, rows=2)
    top.semilogx(tau, mean, color=ORANGE, lw=2)
    for level, word in ((0.75, "3/4"), (0.5, "1/2")):
        top.axhline(level, color=TEAL, ls="--", lw=1)
        top.text(1.1, level + 0.02, word, color=TEAL, va="bottom")
    top.set_ylim(0.2, 0.9)
    top.set_title("running mean of $K$, in $m\\omega^2$", fontsize=11)
    env = amp ** 2 / (4 * tau)
    bottom.loglog(tau, env, color=BLUE, lw=2)
    bottom.set_title("largest difference of the two averages", fontsize=11)
    bottom.set_xlabel("time $\\tau$ in units $1/\\omega$")
    for ax in (top, bottom):
        ax.grid(color=GRID, lw=0.6, alpha=0.6)
    save(fig, "running-mean.svg")


def three_loads():
    """26.3: g = f + p0 v at three loads beside one isotherm."""
    T = 0.9
    ps, vl, vg = coexistence(T)
    assert abs(ps - 0.6469984) < 1e-6 and abs(vl - 0.603402) < 1e-5 and abs(vg - 2.348842) < 1e-5
    loads = ((0.60, BLUE, "--", "load 0.60"), (ps, TEAL, "-", "load 0.647"), (0.69, ROSE, ":", "load 0.69"))
    v = np.linspace(0.53, 3.2, 700)
    fig, (top, bottom) = figure(6.6, rows=2, sharex=True)
    top.plot(v, pr(v, T), color=ORANGE, lw=2.2)
    for p0, color, ls, label in loads:
        top.axhline(p0, color=color, ls=ls, lw=1.5)
        v1, v2 = turning(T)
        f = lambda x: pr(x, T) - p0
        roots = [bisect(f, a, b) for a, b in ((0.35, v1), (v1, v2), (v2, 60))]
        g = fr(v, T) + p0 * v
        base = fr(roots[0], T) + p0 * roots[0]
        bottom.plot(v, g - base, color=color, ls=ls, lw=2, label=label)
        for r in roots:
            top.plot(r, p0, "o", color=color, ms=5)
            bottom.plot(r, fr(r, T) + p0 * r - base, "o", color=color, ms=5)
    top.set_ylim(0.35, 0.95)
    top.set_ylabel("pressure $p_r$")
    top.set_title("isotherm $T_r=0.9$", fontsize=11)
    bottom.set_ylim(-0.11, 0.17)
    bottom.set_ylabel("$g(v)-g$(left point)")
    bottom.set_xlabel("volume $v_r$")
    legend_below(bottom, ncol=3, y=-0.3)
    save(fig, "three-loads.svg")


def path_round():
    """26.3: from gas to liquid round the end of the line."""
    Ts = np.linspace(0.7, 0.999, 60)
    co = [coexistence(T) for T in Ts]
    T0, T2, p1, p2 = 0.85, 1.15, 0.30, 1.30
    assert p1 < coexistence(T0)[0] and p2 > 1
    legs = [(np.linspace(T0, T2, 80), np.full(80, p1), ORANGE, "-"),
            (np.full(80, T2), np.linspace(p1, p2, 80), TEAL, "--"),
            (np.linspace(T2, T0, 80), np.full(80, p2), BLUE, "-.")]
    names = ("1: heat at constant $p$", "2: compress at constant $T$", "3: cool at constant $p$")

    def volume(T, P):
        f = lambda v: pr(v, T) - P
        if T >= 1:
            return bisect(f, 1 / 3 + 1e-12, 1e12)
        v1, v2 = turning(T)
        if P > coexistence(T)[0]:  # liquid
            return bisect(f, 1 / 3 + 1e-12, v1)
        return bisect(f, v2, 1e12)  # gas

    fig, (top, bottom) = figure(7.0, rows=2)
    top.plot(Ts, [c[0] for c in co], color=TEXT, lw=2.4)
    top.plot(1, 1, "o", color=TEXT, ms=6)
    top.text(0.99, 1.03, "end point", ha="right", va="bottom", fontsize=10)
    top.text(0.705, 1.15, "two phases only\non the white line", ha="left", va="center", fontsize=9.5, color=MUTED)
    dome_v = [c[1] for c in co] + [1] + [c[2] for c in co][::-1]
    dome_p = [c[0] for c in co] + [1] + [c[0] for c in co][::-1]
    bottom.fill(dome_v, dome_p, color=GRID, alpha=0.7)
    bottom.plot(dome_v, dome_p, color=TEXT, lw=1.6)
    bottom.text(1.25, 0.45, "two phases", ha="center", fontsize=10)
    for (T, P, color, ls), name in zip(legs, names):
        top.plot(T, P, color=color, ls=ls, lw=2.4)
        bottom.semilogx([volume(t, p) for t, p in zip(T, P)], P, color=color, ls=ls, lw=2.4, label=name)
    for ax in (top, bottom):
        ax.set_ylabel("pressure $p_r$")
        ax.set_ylim(0, 1.45)
    for x, p, word, ax, va in ((T0, p1, "A", top, "top"), (T0, p2, "D", top, "bottom"),
                               (volume(T0, p1), p1, "A", bottom, "top"), (volume(T0, p2), p2, "D", bottom, "bottom")):
        ax.plot(x, p, "s", color=TEXT, ms=5)
        off = 0.05 if va == "bottom" else -0.05
        if word == "A" and ax is bottom:
            off = -0.13  # below the lower edge of the grey region
        ax.text(x, p + off, word, ha="center", va=va)
    top.set_xlim(0.69, 1.19)
    top.set_xlabel("temperature $T_r$")
    bottom.set_xlim(0.45, 12)
    bottom.set_xticks([0.5, 1, 2, 5, 10], ["0.5", "1", "2", "5", "10"])
    bottom.minorticks_off()
    bottom.set_xlabel("volume $v_r$ (logarithmic)")
    legend_below(bottom, y=-0.22)
    save(fig, "path-round-the-end.svg")


def second_coefficient():
    """26.4: hard spheres without attraction, x = b/v."""
    x = np.linspace(0, 0.5, 200)
    fig, ax = figure(4.9)
    ax.plot(x, 1 / (1 - x), color=ORANGE, lw=2.2, label="model $1/(1-b/v)$")
    ax.plot(x, 1 + x + x ** 2, color=ROSE, lw=2, ls=":", label="$1+b/v+(b/v)^2$")
    ax.plot(x, 1 + x + 0.625 * x ** 2, color=TEAL, lw=2.2, ls="--", label="hard spheres $1+b/v+\\frac{5}{8}(b/v)^2$")
    ax.plot(x, 1 + x, color=BLUE, lw=1.8, ls="-.", label="exact to first order, $1+b/v$")
    ax.set_xlabel("$b/v$")
    ax.set_ylabel("$pv/RT$")
    ax.grid(color=GRID, lw=0.6, alpha=0.6)
    legend_below(ax)
    save(fig, "second-coefficient.svg")


def three_volumes():
    """26.5: where the reduced equation has three volumes."""
    spin = lambda v: ((3 * v - 1) ** 2 / (4 * v ** 3), (3 * v - 2) / v ** 3)
    low = spin(np.linspace(0.46, 1, 300))
    high = spin(np.linspace(1, 5, 500))
    Ts = np.linspace(0.6, 0.999, 90)
    ps = [coexistence(T)[0] for T in Ts] + [1]
    assert abs(spin(2 / 3)[1]) < 1e-12 and abs(spin(2 / 3)[0] - 27 / 32) < 1e-12
    T_area = np.linspace(0.6, 1, 120)
    upper = np.interp(T_area, high[0][::-1], high[1][::-1])
    lower = np.interp(T_area, low[0], low[1])
    fig, ax = figure(5.6)
    ax.fill_between(T_area, np.maximum(lower, 0), upper, color=GRID, alpha=0.6, lw=0)
    ax.plot(*high, color=ORANGE, lw=2.2, label="upper turning pressure $p_2$")
    ax.plot(*low, color=BLUE, lw=2.2, ls="--", label="lower turning pressure $p_1$")
    ax.plot(list(Ts) + [1], ps, color=TEAL, lw=2.4, ls="-.", label="coexistence $p_s$")
    ax.axhline(0, color=MUTED, lw=1)
    ax.plot(1, 1, "o", color=TEXT)
    ax.plot(27 / 32, 0, "s", color=TEXT)
    ax.text(0.985, 1.03, "$(1,1)$", ha="right", va="bottom")
    ax.annotate("$p_1=0$ at $T_r=27/32$", (27 / 32, 0), (0.905, -0.5), ha="center", fontsize=10,
                arrowprops=dict(arrowstyle="-", color=MUTED))
    ax.text(0.75, 0.1, "three volumes", ha="center", va="center", fontsize=10)
    ax.text(0.665, 0.75, "one volume", ha="center", fontsize=10)
    ax.set_xlim(0.6, 1.05)
    ax.set_ylim(-1.1, 1.25)
    ax.set_xlabel("temperature $T_r$")
    ax.set_ylabel("pressure $p_r$")
    legend_below(ax)
    save(fig, "three-volumes.svg")


def minimum_and_cooling():
    """26.5: curve of the minima of pv and border of cooling."""
    x1, x2 = np.linspace(0, 0.5, 300), np.linspace(0, 2 / 3, 300)
    pv = (27 / 8 * (1 - x1) ** 2, 27 * x1 * (1 - 2 * x1))
    cool = (27 / 4 * (1 - x2) ** 2, 27 * x2 * (2 - 3 * x2))
    assert abs(pv[1].max() - 27 / 8) < 1e-3 and abs(cool[1].max() - 9) < 1e-3
    helium, air = 15 / 5.3, 288.15 / (273.15 - 157.9)
    fig, ax = figure(5.6)
    ax.plot(*cool, color=ORANGE, lw=2.4, label="border of cooling")
    ax.plot(*pv, color=TEAL, lw=2.4, ls="--", label="minimum of $pv$")
    for value, label, color, ls in ((helium, "helium at 15 K", BLUE, ":"), (air, "air at 15 °C", ROSE, "-.")):
        ax.axvline(value, color=color, ls=ls, lw=1.6, label=f"{label}: $T_r={value:.2f}$")
    for T, word, at in ((27 / 4, "27/4", 6.75), (27 / 8, "27/8", 3.375)):
        ax.plot(T, 0, "o", color=TEXT, clip_on=False)
        ax.text(at + 0.1, 0.25, word, ha="left", va="bottom")
    ax.set_xlim(0, 7.3)
    ax.set_ylim(0, 9.8)
    ax.set_xlabel("temperature $T_r$")
    ax.set_ylabel("pressure $p_r$")
    ax.grid(color=GRID, lw=0.6, alpha=0.6)
    legend_below(ax, ncol=1)
    save(fig, "minimum-and-cooling.svg")


def covolume_functions():
    """26.6: Maxwell's logarithm, a constant b, and the first-order slope 4."""
    eta = np.linspace(0, 0.12, 300)
    maxwell = lambda e: 1 - 2 * np.log(1 - 8 * e + 17 * e ** 2)
    for e, value in ((0.01, 1.1631), (0.05, 1.8848), (0.10, 2.9885)):
        assert abs(maxwell(e) - value) < 5e-5
    fig, ax = figure(4.9)
    ax.plot(eta, maxwell(eta), color=ORANGE, lw=2.4, label="Maxwell's logarithm, two terms")
    ax.plot(eta, 1 / (1 - 4 * eta), color=TEAL, lw=2.2, ls="--", label="constant $b$: $1/(1-4\\eta)$")
    ax.plot(eta, 1 + 4 * eta, color=BLUE, lw=2, ls="-.", label="first order: $1+4\\eta$")
    ax.set_xlabel("share of filled volume $\\eta$")
    ax.set_ylabel("$pV/NkT$")
    ax.grid(color=GRID, lw=0.6, alpha=0.6)
    legend_below(ax)
    save(fig, "covolume-functions.svg")


def free_energy_distance():
    """26.7: D(v) = f - the line through the two contacts, at T_r = 0.9."""
    T = 0.9
    ps, vl, vg = coexistence(T)
    v1, v2 = turning(T)
    D = lambda v: fr(v, T) - fr(vl, T) + ps * (v - vl)
    slope = lambda v: ps - pr(v, T)
    assert abs(D(vg)) < 1e-9 and abs(slope(vl)) < 1e-9 and abs(slope(vg)) < 1e-9
    v = np.linspace(0.52, 3.1, 700)
    assert D(v).min() > -1e-9
    fig, (top, bottom) = figure(6.0, rows=2, sharex=True)
    top.plot(v, D(v), color=ORANGE, lw=2.3)
    top.plot([vl, vg], [0, 0], "o", color=TEAL, ms=7)
    top.axhline(0, color=TEAL, ls="--", lw=1.2)
    top.set_ylim(-0.035, 0.14)
    top.set_ylabel("$D(v)$")
    top.text(vl + 0.05, -0.008, "contact", color=TEAL, va="top", fontsize=10)
    top.text(vg, -0.008, "contact", color=TEAL, va="top", ha="center", fontsize=10)
    bottom.plot(v, slope(v), color=BLUE, lw=2.3)
    bottom.axhline(0, color=TEAL, ls="--", lw=1.2)
    for x in (v1, v2):
        bottom.plot(x, slope(x), "D", color=ORANGE, ms=6)
        top.axvline(x, color=MUTED, ls=":", lw=1)
        bottom.axvline(x, color=MUTED, ls=":", lw=1)
    bottom.plot([vl, vg], [0, 0], "o", color=TEAL, ms=6)
    bottom.set_ylim(-0.2, 0.28)
    bottom.set_ylabel("$D'(v)=p_s-p$")
    bottom.set_xlabel("volume $v_r$")
    save(fig, "free-energy-distance.svg")


def equal_areas():
    """26.7: the horizontal line that cuts off equal areas."""
    T = 0.9
    ps, vl, vg = coexistence(T)
    v1, v2 = turning(T)
    mid = bisect(lambda v: pr(v, T) - ps, v1, v2)
    lobe = ps * (mid - vl) + (fr(mid, T) - fr(vl, T))
    assert abs(lobe - 0.06175265) < 1e-7 and abs(ps - 0.64699835) < 1e-7
    fig, ax = figure(4.8)
    v = np.linspace(0.53, 2.9, 700)
    for a, b, color in ((vl, mid, ORANGE), (mid, vg, TEAL)):
        u = np.linspace(a, b, 200)
        ax.fill_between(u, pr(u, T), ps, color=color, alpha=0.3, lw=0)
    ax.plot(v, pr(v, T), color=TEXT, lw=2.2)
    ax.hlines(ps, vl, vg, color=BLUE, ls="--", lw=1.8)
    ax.plot([vl, vg], [ps, ps], "o", color=BLUE, ms=7)
    ax.plot(mid, ps, "o", color=BLUE, mfc=BG, ms=7)
    ax.plot([v1, v2], [pr(v1, T), pr(v2, T)], "D", color=ORANGE, ms=6)
    ax.text(0.78, 0.575, "$-A$", color=TEXT, ha="center", fontsize=12)
    ax.text(1.68, 0.668, "$+A$", color=TEAL, ha="center", fontsize=12)
    ax.text(vl + 0.02, ps + 0.015, "liquid", color=BLUE, fontsize=10)
    ax.text(vg, ps - 0.025, "vapor", color=BLUE, ha="center", va="top", fontsize=10)
    ax.text(2.85, 0.9, "$T_r=0.9$\n$p_s=0.6470$\n$A=0.0618$", ha="right", va="top", fontsize=10)
    ax.set_xlim(0.5, 2.9)
    ax.set_ylim(0.35, 0.93)
    ax.set_xlabel("volume $v_r$")
    ax.set_ylabel("pressure $p_r$")
    ax.grid(color=GRID, lw=0.6, alpha=0.6)
    save(fig, "equal-areas.svg")


def carbon_dioxide():
    """26.7: the model with a = 0.00874, b = 0.0023 against measured liquefaction pressures."""
    a, b, alpha = 0.00874, 0.0023, 1 / 273
    Tc = 8 * a / (27 * b)  # as R T in the thesis units
    pc = a / (27 * b ** 2)
    C = lambda t: (1 + a) * (1 - b) * (1 + alpha * t)

    def loop(t):
        T = C(t) / Tc
        v1, v2 = turning(T)
        return pc * pr(v1, T), pc * coexistence(T)[0], pc * pr(v2, T)

    for t, printed in ((0, (23.1, 38.5, 43.5)), (-25.5, (-17.0, 24.9, 33.6)), (28.30, (57.4, 58.0, 58.3))):
        assert all(abs(x - y) < 0.07 for x, y in zip(loop(t), printed)), (t, loop(t))
    ts = np.linspace(-25.5, 31.5, 100)
    low, mid, high = zip(*(loop(t) for t in ts))
    measured = [(0, 35.04), (5.45, 40.44), (11.45, 47.04), (16.92, 53.77), (22.22, 61.13),
                (25.39, 65.78), (28.30, 70.39)]
    fig, ax = figure(5.8)
    ax.plot(ts, high, color=ORANGE, lw=2, ls="--", label="greatest pressure of the loop")
    ax.plot(ts, mid, color=TEAL, lw=2.4, label="equal areas")
    ax.plot(ts, low, color=BLUE, lw=2, ls=":", label="least pressure of the loop")
    ax.plot(*zip(*measured), "o", color=TEXT, ms=6, label="Andrews 1875, air manometer")
    ax.plot([-25.5, 0], [17, 36], "s", color=ROSE, ms=6, label="measured, as cited in thesis p. 121")
    ax.axhline(0, color=MUTED, lw=1)
    ax.set_xlabel("temperature $t$ (°C)")
    ax.set_ylabel("pressure (atm)")
    ax.grid(color=GRID, lw=0.6, alpha=0.6)
    legend_below(ax)
    save(fig, "carbon-dioxide.svg")


DRAWINGS = (andrews_proxy, trace_of_air, running_mean, three_loads, path_round, second_coefficient,
            three_volumes, minimum_and_cooling, covolume_functions, free_energy_distance, equal_areas,
            carbon_dioxide)


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for draw in DRAWINGS:
        draw()
    print(f"{len(DRAWINGS)} figures written: PASS")


if __name__ == "__main__":
    main()
