"""Draw the scaled construction of §27.2, using the polynomial in (27.66)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap


OUTPUT = Path(__file__).resolve().parents[2] / "ch27/fig/supporting-plane.png"
DARK, GRID, INK = "#0f172a", "#40516b", "#eef5ff"
LIGHT, TEAL, GOLD = "#b8ceeb", "#58efd7", "#ffc588"


def support(s, v):
    return 20*s - 10*v + 7


def residual(s, v):
    return (s - 2 - v/2)**2 + (v - 1)**2 * (v - 3)**2


def line(v):
    return 2 + v/2


def draw_contacts():
    # The centres and end points are represented exactly on both grids.
    v = np.linspace(.5, 3.5, 901)
    s = np.linspace(2., 4., 501)
    V, S = np.meshgrid(v, s)
    height = residual(S, V)
    cut = residual(line(v), v)
    assert np.min(height) == 0
    assert list(zip(S[height == 0], V[height == 0])) == [(2.5, 1), (3.5, 3)]
    assert np.array_equal(v[cut == 0], [1, 3])
    assert np.allclose(support(line(v), v), 47)
    assert support(3, 2) + residual(3, 2) == 48
    assert residual(3, 2) == cut[len(v)//2] == 1
    assert np.allclose(cut, ((v-2)**2-1)**2)
    plt.rcParams.update({
        "figure.facecolor": DARK, "axes.facecolor": DARK,
        "font.family": "DejaVu Sans", "font.size": 12,
        "axes.labelcolor": INK, "axes.edgecolor": GRID,
        "xtick.color": LIGHT, "ytick.color": LIGHT,
        "text.color": INK, "mathtext.fontset": "dejavusans",
    })
    fig, (top, bottom) = plt.subplots(2, 1, figsize=(8.1, 7.9), sharex=True,
                                    gridspec_kw={"height_ratios": [1.15, 1]})
    fig.subplots_adjust(left=.122, right=.97, top=.91, bottom=.092, hspace=.38)
    for ax in (top, bottom):
        ax.set_xlim(.5, 3.5)
        ax.set_xticks(np.arange(.5, 3.6, .5))
        ax.tick_params(length=0, pad=7)
        ax.spines[["top", "right"]].set_visible(False)
    top.set(ylim=(2, 4), yticks=np.arange(2, 4.1, .5), ylabel=r"Entropy $s$")
    top.yaxis.labelpad = 7
    top.set_title("Contours of energy above the plane", loc="left", fontsize=15, pad=12)
    colors = LinearSegmentedColormap.from_list("energy", ["#116a76", "#224365", "#182941", DARK])
    top.pcolormesh(V, S, height, cmap=colors, rasterized=True, vmin=0, vmax=2.7)
    contours = top.contour(V, S, height, levels=[.2, .5, 1.25, 2], colors="#91b9d9",
                           alpha=.7, linewidths=1)
    top.clabel(contours, colors=INK, inline=True, fontsize=10, fmt="%g",
               manual=[(.86, 2.80), (1.05, 3.25), (2, 3.50), (3.34, 2.32)])
    top.plot(v, line(v), color=INK, lw=1.7, ls=(0, (5, 3)), zorder=4)
    bottom.set_title(r"$s=2+v/2$", loc="right", fontsize=13, color=LIGHT, pad=11)
    top.plot([1, 3], [2.5, 3.5], "o", color=TEAL, markeredgecolor=DARK, ms=11, mew=1.7, zorder=5)
    top.plot(2, 3, "D", color=GOLD, ms=8, mew=1.5, markeredgecolor=DARK, zorder=6)
    for x, y, text in [(1, 2.5, "A"), (3, 3.5, "B")]:
        top.annotate(text, (x, y), xytext=(1, 11), textcoords="offset points",
                     ha="center", weight="bold", color=TEAL, fontsize=13)
    top.annotate("Midpoint", (2, 3), xytext=(9, -19), textcoords="offset points",
                 ha="left", color=GOLD)
    bottom.set_title("Section through both contacts", loc="left", fontsize=15, pad=11)
    bottom.set(ylim=(-.12, 1.65), yticks=[0, .5, 1, 1.5],
               xlabel=r"Volume $v$", ylabel=r"Energy gap $\Delta u$")
    bottom.xaxis.labelpad = bottom.yaxis.labelpad = 7
    bottom.grid(axis="y", color=GRID, lw=.75, alpha=.68)
    bottom.fill_between(v, 0, cut, color="#24567b", alpha=.48)
    bottom.plot(v, cut, color=INK, lw=2.5)
    bottom.axhline(0, color=TEAL, lw=1.6)
    bottom.plot([1, 3], [0, 0], "o", ms=11, color=TEAL, mew=1.5, markeredgecolor=DARK)
    bottom.plot(2, 1, "D", ms=8, color=GOLD, mew=1.5, markeredgecolor=DARK)
    bottom.annotate("Homogeneous state  48", (2, 1), xytext=(0, 14),
                    textcoords="offset points", color=GOLD, ha="center")
    bottom.annotate("", (2, .925), (2, .245),
                    arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.5))
    bottom.text(2.07, .565, "+1", color=GOLD, va="center", weight="bold")
    bottom.text(2, .12, "Equal mixture  47", color=TEAL, va="center", ha="center")
    bottom.plot(2, 0, "D", ms=7, color=TEAL, mew=1.5, markeredgecolor=DARK)
    for x, text in [(1, "A"), (3, "B")]:
        bottom.annotate(text, (x, 0), xytext=(0, 12), textcoords="offset points",
                        color=TEAL, fontsize=13, weight="bold", ha="center")
    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(OUTPUT, dpi=200, facecolor=DARK, metadata={"Software": None})
    plt.close(fig)
    print("Two zeroes, tangent energy 47, homogeneous midpoint 48, gap 1: PASS")


if __name__ == "__main__":
    draw_contacts()
