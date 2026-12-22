"""Draw the Chapter 31 figures as dark SVG files.

Usage: python -X utf8 code/ch31/figures.py [output-folder]

The data are taken from the section scripts beside this file; each take is checked.
"""

from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve()
_spec = spec_from_file_location("style", HERE.parents[1] / "ch28" / "figures.py")
style = module_from_spec(_spec)
_spec.loader.exec_module(style)
style.OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[2] / "ch31/fig"
style.plt.rcParams["svg.hashsalt"] = "ch31"
plt, np, figure, save = style.plt, style.np, style.figure, style.save
TEXT, ORANGE, TEAL, MUTED, GRID = style.TEXT, style.ORANGE, style.TEAL, style.MUTED, style.GRID


def section(name):
    """The names that a section script defines; its printed output is dropped."""
    with redirect_stdout(StringIO()):
        return runpy.run_path(str(HERE.parent / f"{name}.py"))


def dice_curve():
    data = section("ep313_letters")
    assert all(data["checks"])
    dist_after, n = data["dist_after"], 30
    shifts = range(11)
    mean_y = [float(sum((a / n - 1) ** 2 * float(p) for a, p in dist_after(n, v).items())) if v else 1.0
              for v in shifts]
    x = np.array([6 * v / n for v in shifts])
    assert abs(mean_y[0] - 1) < 1e-12 and all(b < a for a, b in zip(mean_y, mean_y[1:]))
    down, up = data["down"], data["up"]
    assert (str(down), str(up)) == ("5/18", "1/9")
    fig, (mean, one) = figure(6.8, 2, gridspec_kw={"height_ratios": [1.5, 1]})
    for sign, marker in ((1, "o"), (-1, "s")):
        mean.plot(sign * x, mean_y, marker + "-", color=ORANGE, mfc="none", ms=5)
    mean.plot([-x[-1], 0, x[-1]], [1 - x[-1] / 3, 1, 1 - x[-1] / 3], color=TEAL, ls="--")
    mean.text(0, 1.06, "start: A = 2n, y = 1", ha="center", fontsize=10)
    mean.text(-1.0, 0.25, "mean of y\n(throws before)", ha="center", fontsize=10, color=ORANGE)
    mean.text(1.0, 0.25, "mean of y\n(throws after)", ha="center", fontsize=10, color=ORANGE)
    mean.text(0, 0.08, "dashed: slope 1/3", ha="center", fontsize=10, color=TEAL)
    mean.set_ylim(0, 1.18)
    mean.set_xlim(-2.1, 2.1)
    mean.set_xlabel("distance along the curve, throws / n  (n = 30)")
    mean.set_ylabel("y = (A/n − 1)²")

    one.set_title("One step of one throw: three cases", fontsize=10.5)
    rows = (("y rises", float(up), "1/9", "///"), ("y stays", float(1 - up - down), "11/18", ""),
            ("y falls", float(down), "5/18", "\\\\\\"))
    for at, (name, p, label, hatch) in enumerate(rows):
        one.barh(at, p, 0.6, color=style.BG, edgecolor=ORANGE, hatch=hatch, lw=1.4)
        one.text(p + 0.015, at, label, va="center", fontsize=10)
    one.set_yticks(range(3), [r[0] for r in rows])
    one.invert_yaxis()
    one.set_xlim(0, 0.75)
    one.set_xlabel("probability (large n)")
    save(fig, "dice-curve.svg")


def reversed_gas():
    data = section("ep314_htheorem")
    forward, backward, t1 = data["forward"], data["backward"], data["T1"]
    maxwell, disturbed = data["H_maxwell"], data["H_disturbed"]
    table = [0, -1.367, -1.947, -2.257, -2.357, -2.257, -1.947, -1.367, 0.000, -1.357, -2.372]
    values = forward + backward[1:]
    times = [t1 * i / 4 for i in range(5)] + [t1 + t1 * i / 4 for i in (1, 2, 3, 4, 5, 8)]
    values = forward + [backward[i] for i in (1, 2, 3, 4, 5, 8)]
    assert max(abs(a - b) for a, b in zip(values, table)) < 5e-4 and abs(disturbed + 2.410) < 5e-4
    all_times = [t1 * i / 4 for i in range(13)]
    all_values = forward + backward[1:]
    assert len(all_values) == 13
    fig, ax = figure(4.8)
    ax.plot(all_times[:5], all_values[:5], "o-", color=ORANGE, mfc="none", label="before the reversal")
    ax.plot(all_times[4:], all_values[4:], "s--", color=TEAL, mfc="none", label="velocities reversed")
    ax.plot(2 * t1, disturbed, "D", color=TEXT, ms=8, label="reversed, each turned ≈0.01 rad")
    ax.axhline(maxwell, color=MUTED, lw=1, ls=":")
    ax.text(0.6, maxwell - 0.08, f"Maxwell law {maxwell:.3f}", ha="right", va="top", fontsize=9.5, color=MUTED)
    ax.axvline(t1, color=GRID, lw=1.2)
    ax.text(t1, 0.12, "reversal", ha="center", va="bottom", fontsize=10)
    ax.set_xlim(-0.015, 0.615)
    ax.set_ylim(-2.95, 1.25)
    ax.set_yticks([0, -0.5, -1, -1.5, -2, -2.5])
    ax.set_xlabel("time  (side of the box / disk speed)")
    ax.set_ylabel("H of the velocity rings")
    ax.legend(loc="upper left", bbox_to_anchor=(0, 1.03), fontsize=9.5)
    save(fig, "reversed-gas.svg")


def carnot_work():
    data = section("ep315_energetics")
    R, T2, T1, r, W = (data[k] for k in ("R", "T2", "T1", "r", "W"))
    V1 = 1e-2
    cv = lambda T: 1.5 * R
    V2 = r * V1
    V3, V4 = data["adiabat_end"](cv, T2, V2, T1), data["adiabat_end"](cv, T2, V1, T1)
    assert abs(data["carnot"](cv, T2, T1, r) - W) < 1e-6 and abs(W - 576.3) < 0.05
    hot, cold = np.linspace(V1, V2, 200), np.linspace(V3, V4, 200)
    exponent = R / (1.5 * R)                     # adiabat of a monatomic gas: T V^(2/3) constant
    right, left = np.linspace(V2, V3, 200), np.linspace(V4, V1, 200)
    t_right, t_left = T2 * (V2 / right) ** exponent, T2 * (V1 / left) ** exponent
    assert abs(t_right[-1] - T1) < 1e-6 and abs(t_left[0] - T1) < 1e-6
    V = np.concatenate([hot, right, cold, left])
    p = np.concatenate([R * T2 / hot, R * t_right / right, R * T1 / cold, R * t_left / left])
    litres, kpa = V * 1000, p / 1000
    assert abs(abs(np.sum(0.5 * (p[1:] + p[:-1]) * np.diff(V))) - W) < 0.5
    fig, ax = figure(4.8)
    ax.fill(litres, kpa, facecolor="none", edgecolor=ORANGE, hatch="//", lw=1.6)
    for v, t, text, offset in ((hot, R * T2 / hot, f"{T2:.2f} K", (14, 10)),
                               (cold, R * T1 / cold, f"{T1:.2f} K", (-52, -18))):
        at = 100
        ax.annotate(text, (v[at] * 1000, t[at] / 1000), offset, textcoords="offset points", fontsize=10)
        ax.annotate("", (v[at + 8] * 1000, t[at + 8] / 1000), (v[at] * 1000, t[at] / 1000),
                    arrowprops=dict(arrowstyle="-|>", color=TEXT, lw=1.4, mutation_scale=14))
    ax.text(0.97, 0.95, f"enclosed area\n∮p dV = {W:.1f} J", transform=ax.transAxes, ha="right", va="top",
            fontsize=11)
    ax.set_xlabel("volume V  (L), 1 mol")
    ax.set_ylabel("pressure p  (kPa)")
    ax.set_xlim(0, litres.max() * 1.08)
    ax.set_ylim(0, kpa.max() * 1.08)
    save(fig, "carnot-work.svg")


def region_images():
    data = section("ep316_recurrence")
    alpha, m = data["alpha"], data["m_overlap"](0.1)
    assert m == 10 and min(data["first_returns"](0.1)) == 5
    a, b = 0.2, 0.3
    pieces = lambda j: [(s, e) for s, e in (((a + j * alpha) % 1, (a + j * alpha) % 1 + b - a),) for s, e in
                        ([(s, min(e, 1))] + ([(0, e - 1)] if e > 1 else []))]
    fig, ax = figure(4.8)
    for x in (a, b):
        ax.axvline(x, color=MUTED, lw=1, ls=":")
    first = None
    for j in range(m + 1):
        common = [(max(s, a), min(e, b)) for s, e in pieces(j) if min(e, b) - max(s, a) > 1e-12]
        for s, e in pieces(j):
            ax.add_patch(plt.Rectangle((s, j - 0.3), e - s, 0.6, fc="none", ec=ORANGE, lw=1.4))
        if j and common and first is None:
            first = j
            (s, e), = common
            ax.add_patch(plt.Rectangle((s, j - 0.3), e - s, 0.6, fc=style.BG, ec=TEAL, hatch="////", lw=1.6))
            ax.annotate("common part", (e, j), (e + 0.09, j), va="center", fontsize=10, color=TEAL,
                        arrowprops=dict(arrowstyle="->", color=TEAL))
    assert first == 5
    ax.set_xlim(0, 1)
    ax.set_ylim(m + 0.7, -0.7)
    ax.set_yticks(range(m + 1), [f"r{j}".translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉"))
                                 for j in range(m + 1)])
    ax.set_xlabel("position on a circle of length 1")
    ax.set_ylabel("image after j steps of 0.618…")
    save(fig, "region-images.svg")


def closed_balls():
    data = section("ep316_recurrence")
    alpha = data["alpha"]
    lo, hi, N_prev, stages = 0.2, 0.3, 0, []
    for _ in data["Ns"]:                         # the rule of the section script, keeping each interval
        m = 0
        while True:
            m += 1
            n = m * (N_prev + 1)
            sh = (n * alpha) % 1.0
            if sh > 0.5:
                sh -= 1
            if abs(sh) < (hi - lo) * 0.999:
                break
        wlo, whi = max(lo, lo - sh), min(hi, hi - sh)
        nlo, nhi = wlo + (whi - wlo) / 4, whi - (whi - wlo) / 4
        stages.append((lo, hi, wlo, whi, nlo, nhi, n))
        lo, hi, N_prev = nlo, nhi, n
    assert [s[-1] for s in stages] == data["Ns"] == [5, 144, 122380] and (lo, hi) == (data["lo"], data["hi"])
    fig, (opened, closed) = figure(7.2, 2, gridspec_kw={"height_ratios": [1, 1.25]})

    opened.set_title("Open intervals (0, 1/j): no common point", fontsize=10.5)
    for j in range(1, 7):
        opened.plot([0, 1 / j], [j, j], color=ORANGE, lw=1.6)
        opened.plot([0, 1 / j], [j, j], "o", mfc=style.BG, mec=ORANGE, ms=6)
    opened.set_xlim(-0.03, 1.05)
    opened.set_ylim(6.7, 0.3)
    opened.set_yticks(range(1, 7), [f"j = {j}" for j in range(1, 7)])
    opened.set_xlabel("x")

    closed.axis("off")
    closed.set_title("Closed balls, each inside an overlap", fontsize=10.5)
    closed.set_xlim(-0.02, 1.02)
    closed.set_ylim(3.5, -0.45)
    for row, (a, b, wa, wb, na, nb, n) in enumerate(stages):
        rel = lambda x: (x - a) / (b - a)
        closed.text(0, row - 0.08, f"K{row}, width {b - a:.1g}; return after {n} steps", fontsize=10,
                    va="bottom")
        closed.plot([0, 1], [row + 0.22] * 2, color=TEXT, lw=1.6)
        closed.plot([0, 1], [row + 0.22] * 2, "|", color=TEXT, ms=14, mew=2)
        closed.add_patch(plt.Rectangle((rel(wa), row + 0.07), rel(wb) - rel(wa), 0.3, fc="none", ec=TEAL,
                                       hatch="///", lw=1.2))
        closed.plot([rel(na), rel(nb)], [row + 0.22] * 2, color=ORANGE, lw=6, solid_capstyle="butt")
        if row < len(stages) - 1:
            for x, to in ((rel(na), 0), (rel(nb), 1)):
                closed.plot([x, to], [row + 0.4, row + 0.66], color=GRID, lw=1, ls="--")
    closed.text(0.5, 3.0, "hatched: the overlap W\nthick: the next ball K, drawn\nfull width in the next row",
                ha="center", va="top", fontsize=9.5, color=MUTED)
    save(fig, "closed-balls.svg")


def urn_returns():
    data = section("ep317_returntime")
    chain, hitting = data["chain"], data["hitting"]
    sizes = list(range(4, 101, 4))
    full, even = [], []
    for N in sizes:
        _, pi_k = chain(N)
        full.append(float(1 / pi_k[N]))
        even.append(float(1 / pi_k[N // 2]))
    assert hitting(100, 100) == 2 ** 100 and abs(even[-1] - 12.6) < 0.1 and abs(full[-1] / 1e30 - 1.27) < 0.005
    fig, ax = figure(4.8)
    ax.semilogy(sizes, full, "o-", color=ORANGE, mfc="none", ms=5, label="all balls in one urn")
    ax.semilogy(sizes, even, "s--", color=TEAL, mfc="none", ms=5, label="even split")
    for y, text, offset in ((full[-1], "1.27·10³⁰", (-8, 0)), (even[-1], "12.6", (0, 9))):
        ax.annotate(text, (100, y), offset, textcoords="offset points", ha="right",
                    va="center" if offset[1] == 0 else "bottom", fontsize=10)
    ax.set_xlim(0, 103)
    ax.set_ylim(1, 1e33)
    ax.set_xlabel("number of balls N")
    ax.set_ylabel("mean steps until the state returns")
    ax.legend(loc="upper left", fontsize=9.5)
    save(fig, "urn-returns.svg")


def urn_peak():
    data = section("ep317_returntime")
    N, k, steps = 100, 75, 60
    P, _ = data["chain"](N)
    matrix = np.zeros((N + 1, N + 1))
    for i in range(N + 1):
        for j in (i - 1, i + 1):
            if 0 <= j <= N:
                matrix[i, j] = float(P(i, j))
    law = np.zeros(N + 1)
    law[k] = 1
    mean, low, high = [], [], []
    states = np.arange(N + 1)
    for _ in range(steps + 1):
        mean.append(float(law @ states))
        cumulative = np.cumsum(law)
        low.append(int(np.searchsorted(cumulative, 0.1)))
        high.append(int(np.searchsorted(cumulative, 0.9)))
        law = law @ matrix
    assert abs(mean[10] - (50 + 25 * 0.98 ** 10)) < 1e-9
    fig, (path, chance) = figure(7.2, 2)
    m = np.arange(steps + 1)
    both = np.concatenate([-m[:0:-1], m])
    mirror = lambda values: values[:0:-1] + values
    path.fill_between(both, mirror(low), mirror(high), step="mid", facecolor="none", edgecolor=MUTED,
                      hatch="//", lw=0.8, label="10% to 90% of visits")
    path.plot(both, mirror(mean), color=ORANGE, lw=2, label="mean")
    path.plot(0, k, "o", color=TEXT, ms=6)
    path.axhline(N / 2, color=TEAL, lw=1.2, ls="--")
    path.text(-steps, N / 2 - 1.5, "even split, 50", fontsize=9.5, color=TEAL, va="top")
    path.set_ylim(40, 96)
    path.set_xlabel("steps before (−) and after (+) a visit to k = 75")
    path.set_ylabel("balls k in the first urn")
    path.legend(loc="upper left", fontsize=9.5, ncols=2)

    share = states / N
    top = states >= 50
    chance.plot(states[top], (share ** 2)[top], color=ORANGE, label="top: both neighbors lower")
    chance.plot(states[top], (2 * share * (1 - share))[top], color=TEAL, ls="--", label="on a slope")
    chance.plot(states[top], ((1 - share) ** 2)[top], color=TEXT, ls=":", label="bottom")
    chance.plot(k, (k / N) ** 2, "o", color=ORANGE)
    chance.annotate("9/16", (k, (k / N) ** 2), (-6, 6), textcoords="offset points", ha="right", fontsize=10)
    chance.set_xlim(50, 100)
    chance.set_ylim(0, 1.05)
    chance.set_xlabel("height k of the visit, N = 100")
    chance.set_ylabel("chance")
    chance.legend(loc="upper left", fontsize=9.5)
    save(fig, "urn-peak.svg")


DRAW = (dice_curve, reversed_gas, carnot_work, region_images, closed_balls, urn_returns, urn_peak)


def main():
    style.OUTPUT.mkdir(parents=True, exist_ok=True)
    for draw in DRAW:
        draw()
    print(f"{len(DRAW)} figures drawn from the section data and checked, written to {style.OUTPUT}: PASS")


if __name__ == "__main__":
    main()
