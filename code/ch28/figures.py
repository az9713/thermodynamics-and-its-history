"""Draw the Chapter 28 figures as dark SVG files. Every plotted number is computed here.

Usage: python -X utf8 code/ch28/figures.py [output-folder]
"""

import csv
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import factorial, gamma, isqrt, pi, sqrt
from pathlib import Path
from statistics import mean
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve()
OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[2] / "ch28/fig"
BG, TEXT, ORANGE, TEAL = "#0f172a", "#e2e8f0", "#fb923c", "#2dd4bf"
GRID, MUTED = "#334155", "#94a3b8"
WIDTH = 4.8  # inches = 346 pt, about the width of a 390 px screen column
plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": TEXT,
    "axes.labelcolor": TEXT, "axes.edgecolor": GRID, "xtick.color": TEXT, "ytick.color": TEXT,
    "font.size": 11, "legend.frameon": False, "legend.fontsize": 10, "svg.hashsalt": "ch28",
})


def figure(height, rows=1, **kwargs):
    fig, axes = plt.subplots(rows, 1, figsize=(WIDTH, height), layout="constrained", **kwargs)
    for ax in np.atleast_1d(axes):
        ax.spines[["top", "right"]].set_visible(False)
    return fig, axes


def save(fig, name):
    fig.text(0.99, 0.004, "modern reconstruction", ha="right", va="bottom", color=MUTED, fontsize=9)
    if engine := fig.get_layout_engine():
        engine.set(rect=(0, 0.025, 1, 0.975))
    fig.savefig(OUTPUT / name, metadata={"Date": None})
    plt.close(fig)


def timeline():
    # (decimal year, label). Dates as given in the chapter.
    def day(year, month, date):
        return year + (month - 1 + (date - 1) / 31) / 12

    events = [
        (day(1870, 12, 6), "6 Dec 1870", "Maxwell writes to Strutt"),
        (day(1873, 10, 23), "23 Oct 1873", "Maxwell on the final state, Nature"),
        (day(1874, 4, 9), "9 Apr 1874", "Thomson publishes the reversal"),
        (day(1875, 3, 4), "Mar 1875", "Maxwell states the heat difficulty"),
        (day(1876, 1, 27), "27 Jan 1876", "Loschmidt: the column under gravity"),
        (day(1876, 9, 17), "17 Sep 1876", "Watson signs his preface"),
        (day(1876, 12, 14), "14 Dec 1876", "Boltzmann on gas molecules"),
        (day(1877, 1, 11), "11 Jan 1877", "Boltzmann answers Loschmidt"),
        (day(1877, 7, 5), "5 Jul 1877", "Loschmidt, fourth part"),
        (day(1877, 10, 11), "11 Oct 1877", "Boltzmann counts the states"),
        (day(1878, 5, 6), "6 May 1878", "Maxwell reads at Cambridge"),
    ]
    spans = [(1875, "1875 and 1876", "Kundt and Warburg on mercury"), (1879, "1879", "Maxwell’s paper printed")]
    items = [(t, d, s, False) for t, d, s in events] + [(1875.6, spans[0][1], spans[0][2], True),
                                                        (1879.5, spans[1][1], spans[1][2], True)]
    # Kundt and Warburg: a preliminary report in 1875 and the full paper in 1876.
    draw_timeline(items, range(1870, 1881), [(1875, 1877, TEAL), (1879, 1880, ORANGE)], "Kundt", "timeline.svg")


def draw_timeline(items, years, bars, teal_word, name, height=7.6, gap=0.72):
    """Vertical timeline. items: (decimal year, date, label, is_span)."""
    first, last = years[0], years[-1]
    fig = plt.figure(figsize=(WIDTH, height))
    ax = fig.add_axes((0, 0.02, 1, 0.97))
    ax.set_xlim(0, 1)
    ax.set_ylim(last + 0.15, first - 0.2)
    ax.axis("off")
    ax.plot([0.14, 0.14], [first, last], color=GRID, lw=2)
    for year in years:
        ax.plot([0.12, 0.14], [year, year], color=GRID, lw=1.5)
        ax.text(0.105, year, str(year), ha="right", va="center", color=MUTED, fontsize=10.5)
    for start, stop, colour in bars:
        ax.plot([0.165, 0.165], [start, stop], color=colour, lw=4, alpha=0.6, solid_capstyle="butt")
    items = sorted(items)
    places = []
    for when, *_ in items:
        places.append(max(when, places[-1] + gap) if places else when)
    ceiling = last - 0.15
    for i in range(len(places) - 1, -1, -1):
        places[i] = min(places[i], ceiling)
        ceiling = places[i] - gap
    assert all(b - a >= gap - 1e-9 for a, b in zip(places, places[1:])) and places[0] >= first - 0.1
    for (when, date, label, span), at in zip(items, places):
        color = TEAL if teal_word in label else ORANGE
        x = 0.165 if span else 0.14
        if not span:
            ax.plot(x, when, "o", ms=5.5, color=color, zorder=3)
        ax.plot([x, 0.21, 0.24], [when, at, at], color=color, lw=0.9, alpha=0.8)
        ax.text(0.255, at - 0.02 * gap / 0.72, date, va="bottom", color=color, fontsize=10.5, weight="bold")
        ax.text(0.255, at + 0.04 * gap / 0.72, label, va="top", color=TEXT, fontsize=10.5)
    save(fig, name)


def two_atoms():
    """The exact two-atom run of section 28.2: heights and vertical velocities, then reversal."""
    g, delta, D = F(1), F(8, 225), F(127, 1800)
    nx, ny = F(3, 5), F(4, 5)
    meet = delta + D * ny                      # upper atom's height at contact, t = 1
    release = meet + F(1, 2)
    assert release == F(74, 125)
    v1, v2 = (F(0), F(-1)), (F(0), F(0))
    j = (v1[0] - v2[0]) * nx + (v1[1] - v2[1]) * ny
    u1 = (v1[0] - j * nx, v1[1] - j * ny)
    u2 = (v2[0] + j * nx, v2[1] + j * ny)
    assert u1 == (F(12, 25), F(-9, 25)) and u2 == (F(-12, 25), F(-16, 25))
    half = F(1, 2)

    def root(q):
        a, b = isqrt(q.numerator), isqrt(q.denominator)
        assert a * a == q.numerator and b * b == q.denominator
        return F(a, b)

    def bounce(h, v, s):
        """Height and velocity after time s of fall with an elastic floor at zero."""
        while True:
            hit = v + root(v * v + 2 * g * h)     # time to reach the floor
            if hit == 0 or s <= hit:
                return h + v * s - g * s * s / 2, v - g * s
            h, v, s = F(0), -(v - g * hit), s - hit

    after1 = bounce(meet, u1[1], half)
    after2 = bounce(delta, u2[1], half)
    assert after1 == (F(123, 1000), F(13, 50)) and after2 == (F(3149, 15000), F(37, 150))
    energy = sum(h + (vx * vx + vy * vy) / 2
                 for (h, vy), vx in ((after1, u1[0]), (after2, u2[0])))
    assert energy == F(706, 1125)

    tau = sqrt(2 * float(delta))

    def forward(t):
        """(z1, vz1, z2, vz2) for 0 <= t <= 1.5, in floating point for drawing."""
        d = float(delta)
        if t <= 1:
            upper = (float(release) - t * t / 2, -t)
            phase = (1 - t) % (2 * tau)          # time before the collision, lower atom hopping
            if phase <= tau:
                lower = (d - phase ** 2 / 2, phase)
            else:
                rest = 2 * tau - phase
                lower = (d - rest ** 2 / 2, -rest)
            return upper + lower
        out = []
        for h, v in ((float(meet), float(u1[1])), (d, float(u2[1]))):
            s = t - 1
            hit = v + sqrt(v * v + 2 * h)
            if s <= hit:
                out += [h + v * s - s * s / 2, v - s]
            else:
                up, rest = hit - v, s - hit
                out += [up * rest - rest * rest / 2, up - rest]
        return tuple(out)

    for t in np.linspace(0, 1, 2001)[:-1]:       # no contact before t = 1
        z1, _, z2, _ = forward(t)
        assert np.hypot(float(D * nx), z1 - z2) > float(D)
    end = forward(1.5)
    assert np.allclose(end[0], float(after1[0])) and np.allclose(end[2], float(after2[0]))

    t = np.linspace(0, 1.5, 3001)
    data = np.array([forward(x) for x in t])
    fig, (top, bottom) = figure(5.6, 2, sharex=True)
    for column, color, label, style in ((0, ORANGE, "upper atom", "-"), (2, TEAL, "lower atom", "-")):
        top.plot(np.r_[t, 3 - t[::-1]], np.r_[data[:, column], data[::-1, column]], color=color, label=label, ls=style)
        velocity = data[:, column + 1].copy()
        velocity[1:][np.abs(np.diff(velocity)) > 0.05] = np.nan  # break the line at each impact
        bottom.plot(t, velocity, color=color, lw=1.6)
        bottom.plot(3 - t, -velocity, color=color, lw=1.6)
    for ax in (top, bottom):
        ax.axvline(1.5, color=TEXT, lw=1, ls=(0, (4, 3)))
        ax.set_xlim(0, 3)
    top.set_ylim(-0.02, 0.78)
    top.set_ylabel("height z")
    top.set_title("forward, then every momentum reversed", fontsize=11)
    top.legend(loc="upper center", ncols=2)
    top.text(0.02, 0.6, "release, z = 74/125", fontsize=9.5, color=MUTED, va="bottom")
    bottom.set_ylim(-1.15, 1.15)
    bottom.set_ylabel("vertical velocity")
    bottom.set_xlabel("time t (collisions at t = 1 and t = 2)")
    save(fig, "two-atom-reversal.svg")


def rows():
    n = total = 7
    words = 1716
    septets = [r for r in combinations_with_replacement(range(8), n) if sum(r) == total]
    count = {r: factorial(n) // int(np.prod([factorial(r.count(d)) for d in set(r)])) for r in septets}
    assert len(septets) == 15 and sum(count.values()) == words == factorial(13) // factorial(6) // factorial(7)
    assert max(count.values()) == 420
    pruned = dict.fromkeys(septets, F(0))

    def walk(prefix, left, weight):
        if len(prefix) == n:
            pruned[tuple(sorted(prefix))] += weight
            return
        places = n - len(prefix)
        allowed = range(max(0, left - 7 * (places - 1)), min(7, left) + 1)
        for d in allowed:
            walk(prefix + [d], left - d, weight / len(allowed))

    walk([], total, F(1))
    assert sum(pruned.values()) == 1
    assert pruned[(0, 0, 0, 0, 0, 1, 6)] == F(367213323, 2202927104)
    order = sorted(septets, key=lambda r: tuple(-d for d in r), reverse=True)
    names = ["".join(map(str, r)) for r in order]
    y = np.arange(15)
    fig, ax = figure(6.0)
    ax.barh(y - 0.2, [count[r] / words for r in order], 0.4, color=ORANGE, label="equal weight per word")
    ax.barh(y + 0.2, [float(pruned[r]) for r in order], 0.4, color=TEAL, label="pruned draw")
    ax.set_yticks(y, names, family="DejaVu Sans Mono", fontsize=10.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 0.29)
    ax.set_xlabel("probability of the row")
    ax.text(420 / words + 0.004, names.index("0001123") - 0.2, "420/1716", va="center", fontsize=9.5)
    ax.legend(loc="lower right")
    save(fig, "seven-molecules.svg")


def optimum():
    p = n = lam = 7

    def mean_digit(x):
        return sum(j * x ** j for j in range(p + 1)) / sum(x ** j for j in range(p + 1))

    low, high = 0.0, 1.0
    for _ in range(100):
        mid = (low + high) / 2
        low, high = (mid, high) if mean_digit(mid) < lam / n else (low, mid)
    x = (low + high) / 2
    assert abs(x - 0.5088733677) < 1e-9
    finite = [n * x ** j / sum(x ** k for k in range(p + 1)) for j in range(p + 1)]
    free = lam / n / (1 + lam / n)
    geometric = [n * (1 - free) * free ** j for j in range(p + 1)]
    row = (0, 0, 0, 1, 1, 2, 3)
    integer = [row.count(j) for j in range(p + 1)]
    assert sum(integer) == n and sum(row) == lam and np.isclose(sum(finite), n)
    j = np.arange(p + 1)
    fig, ax = figure(3.8)
    ax.bar(j, integer, 0.62, color=GRID, edgecolor=MUTED, label="integer row 0001123")
    ax.plot(j, finite, "o-", color=ORANGE, ms=6, label=f"cap p = 7, x = {x:.5f}")
    ax.plot(j, geometric, "s--", color=TEAL, ms=4.5, label="no cap, x = 1/2")
    ax.set_xlabel("energy level j")
    ax.set_ylabel("occupation w_j")
    ax.set_xticks(j)
    ax.set_ylim(0, 3.9)
    ax.legend(loc="upper right")
    save(fig, "finite-optimum.svg")


def mercury():
    with (HERE.parent / "step6-checks/heats/mercury.csv").open(newline="", encoding="utf-8") as handle:
        data = list(csv.DictReader(handle))
    ratios = [float(r["printed_gamma_ratio"]) for r in data]
    assert len(ratios) == 16 and abs(mean(ratios) - 1.1863625) < 1e-9
    air = 1.405  # Roentgen's value for air, as cited by Kundt and Warburg
    gammas = [air * r for r in ratios]
    trials = np.arange(1, 17)
    star = np.array([r["preliminary"] == "1" for r in data])
    fig, ax = figure(4.2)
    for value, label in ((5 / 3, "5/3  translation only"), (7 / 5, "7/5  with two rotations"), (4 / 3, "4/3")):
        ax.axhline(value, color=TEAL, lw=1.3, ls="-" if value > 1.6 else (0, (5, 3)))
        ax.text(16.4, value - (0.026 if value > 1.6 else 0.008), label, ha="right", va="top", color=TEAL, fontsize=10)
    ax.axhline(mean(gammas), color=ORANGE, lw=1, ls=(0, (2, 2)))
    ax.plot(trials[~star], np.array(gammas)[~star], "o", color=ORANGE, label="trial")
    ax.plot(trials[star], np.array(gammas)[star], "*", ms=10, color=ORANGE, label="starred trial")
    ax.text(0.6, 1.60, f"mean {mean(gammas):.4f}", color=ORANGE, fontsize=10.5)
    ax.set_xlim(0.3, 16.7)
    ax.set_ylim(1.29, 1.73)
    ax.set_xticks([1, 4, 8, 12, 16])
    ax.set_xlabel("trial")
    ax.set_ylabel("γ of mercury vapour")
    ax.legend(loc="center right")
    save(fig, "mercury-ratios.svg")


def shell():
    """Density of one of n coordinates uniform on the sphere sum x_i^2 = n."""
    def density(x, n):
        inside = np.clip(1 - x ** 2 / n, 0, None)
        norm = gamma(n / 2) / (sqrt(pi * n) * gamma((n - 1) / 2))
        return np.where(x ** 2 <= n, norm * inside ** ((n - 3) / 2), 0.0)

    for n in (3, 5, 10, 50):
        # x = sqrt(n) sin(a) removes the end-point jump of the n = 3 case from the quadrature
        a = np.linspace(-pi / 2, pi / 2, 200001)
        x = sqrt(n) * np.sin(a)
        weight = density(x, n) * sqrt(n) * np.cos(a)
        assert abs(np.trapezoid(weight, a) - 1) < 1e-6
        assert abs(np.trapezoid(weight * x ** 2, a) - 1) < 1e-6
    x = np.linspace(-3.6, 3.6, 4001)
    fig, ax = figure(3.9)
    for n, color, style in ((3, TEAL, "-"), (5, TEAL, "--"), (10, TEAL, ":"), (50, ORANGE, "-")):
        ax.plot(x, density(x, n), color=color, ls=style, lw=1.7, label=f"n = {n}")
    ax.plot(x, np.exp(-x ** 2 / 2) / sqrt(2 * pi), color=TEXT, lw=1.2, ls=(0, (6, 2, 1, 2)), label="Gaussian")
    ax.set_xlim(-3.6, 3.6)
    ax.set_ylim(0, 0.62)
    ax.set_xlabel("one coordinate x")
    ax.set_ylabel("probability density")
    ax.legend(loc="upper center", ncols=3)
    save(fig, "shell-density.svg")


def main():
    OUTPUT.mkdir(exist_ok=True)
    for draw in (timeline, two_atoms, rows, optimum, mercury, shell):
        draw()
    print(f"6 figures computed, checked and written to {OUTPUT}: PASS")


if __name__ == "__main__":
    main()
