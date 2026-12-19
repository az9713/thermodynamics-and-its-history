"""Draw the Chapter 26 experimental comparison and reduced model figures."""

from collections import defaultdict
from csv import DictReader
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from ep267_equal_areas import TEMPERATURE, bisect, pressure, pressure_slope, primitive


CHAPTER = Path(__file__).resolve().parents[2] / "ch26"
FIG = CHAPTER / "fig"
ANDREWS_DATA = Path(__file__).with_name("step6-checks") / "coexistence" / "andrews1869.csv"
ANDREWS_PLOT = "andrews-pressure-proxy.png"
MAXWELL_PLOT = "maxwell-coexistence.png"

BACKGROUND = "#0f172a"
LIGHT = "#e2e8f0"
MUTED = "#cbd5e1"
GRID = "#334155"
TEAL = "#5eead4"
AMBER = "#fdba74"
BLUE = "#93c5fd"


def save(figure, name):
    FIG.mkdir(exist_ok=True)
    figure.savefig(FIG / name, dpi=180, facecolor=BACKGROUND, metadata={"Software": None})
    plt.close(figure)


def plot_andrews():
    series = defaultdict(list)
    with ANDREWS_DATA.open(encoding="utf-8", newline="") as handle:
        for row in DictReader(handle):
            series[row["table"]].append(row)
    assert sum(map(len, series.values())) == 83
    assert len(series.pop("Appendix")) == 16

    style = (
        ("I", "13.1°C", TEAL, "o"),
        ("II", "21.5°C", "#fda4af", "s"),
        ("III", "31.1°C", AMBER, "^"),
        ("IV", "32.5°C", BLUE, "D"),
        ("V", "35.5°C", "#c4b5fd", "v"),
        ("VI", "48.1°C", "#a3e635", "P"),
    )
    assert tuple(series) == tuple(key for key, *_ in style)
    figure, axes = plt.subplots(figsize=(7.6, 4.55), layout="constrained")
    for key, label, color, marker in style:
        points = series[key]
        p_proxy = [float(row["delta_inverse"]) for row in points]
        ordinate = [float(row["l"]) for row in points]
        assert all(left < right for left, right in zip(p_proxy, p_proxy[1:]))
        axes.plot(p_proxy, ordinate, marker=marker, markersize=4.5, color=color, lw=1.65, label=label)

    axes.set(xlabel=r"Corrected air-comparator reading $1/\delta$ (practical atmospheres)",
             ylabel=r"Relative volume ordinate $l$",
             xlim=(45, 111), ylim=(25, 289))
    axes.grid(lw=0.7, color=GRID, alpha=.75)
    axes.legend(title="Nominal bath temperatures", ncol=3, loc="upper right", framealpha=.98, fontsize=9.2)
    save(figure, ANDREWS_PLOT)


def maxwell_points():
    spinodal_l = bisect(pressure_slope, 0.4, 1)
    spinodal_g = bisect(pressure_slope, 1, 3)

    def roots(level):
        def residual(volume):
            return pressure(volume) - level

        return tuple(bisect(residual, low, high) for low, high in
                     ((0.4, spinodal_l), (spinodal_l, spinodal_g), (spinodal_g, 5)))

    def signed_area(level):
        liquid, _, gas = roots(level)
        return primitive(gas) - primitive(liquid) - level * (gas - liquid)

    saturation = bisect(signed_area, 0.64, 0.65)
    liquid, middle, gas = roots(saturation)
    assert liquid < spinodal_l < middle < spinodal_g < gas
    assert abs(signed_area(saturation)) < 1e-13
    area = saturation * (middle - liquid) - (primitive(middle) - primitive(liquid))
    assert round(area, 8) == 0.06175265
    return saturation, liquid, middle, gas, spinodal_l, spinodal_g, area


def plot_maxwell():
    saturation, liquid, middle, gas, spinodal_l, spinodal_g, area = maxwell_points()
    figure, axes = plt.subplots(figsize=(7.6, 4.55), layout="constrained")
    volumes = np.linspace(.528, 2.78, 750)
    below = np.linspace(liquid, middle, 240)
    above = np.linspace(middle, gas, 390)
    axes.fill_between(below, pressure(below), saturation, color=AMBER, alpha=.33, lw=0)
    axes.fill_between(above, saturation, pressure(above), color=TEAL, alpha=.33, lw=0)
    axes.plot(volumes, pressure(volumes), color=LIGHT, lw=2.2, zorder=3)
    axes.hlines(saturation, .53, 2.75, lw=1.5, colors=BLUE, linestyles="--", zorder=2)
    axes.scatter((liquid, gas), (saturation, saturation), color=BLUE, marker="o", s=46, zorder=5)
    axes.scatter(middle, saturation, facecolor=BACKGROUND, edgecolor=BLUE, marker="o", s=40, zorder=5)
    axes.scatter((spinodal_l, spinodal_g), pressure(np.array((spinodal_l, spinodal_g))),
                 marker="D", s=37, color=AMBER, zorder=5)

    arrow = dict(arrowstyle="-", color=MUTED, lw=.9, shrinkB=5)
    axes.annotate("Liquid coexistence", (liquid, saturation), (.72, .851),
                  arrowprops=arrow, color=BLUE, fontsize=10)
    axes.annotate("Gas coexistence", (gas, saturation), (2.44, .772),
                  arrowprops=arrow, color=BLUE, fontsize=10, ha="center")
    axes.annotate("Liquid spinodal", (spinodal_l, pressure(spinodal_l)), (.91, .391),
                  arrowprops=arrow, color=AMBER, fontsize=10)
    axes.annotate("Gas spinodal", (spinodal_g, pressure(spinodal_g)), (1.62, .850),
                  arrowprops=arrow, color=AMBER, fontsize=10)
    axes.annotate("Middle root", (middle, saturation), (1.20, .548),
                  arrowprops=arrow, fontsize=9.5)
    axes.text(.831, .556, r"$-A$", fontsize=12, color=AMBER)
    axes.text(1.65, .672, r"$+A$", fontsize=12, color=TEAL)
    axes.text(2.76, saturation + .012, r"$p_{r,s}$", color=BLUE, ha="right", va="bottom")
    axes.text(.977, .965, rf"$T_r={TEMPERATURE:g}$", transform=axes.transAxes,
              ha="right", va="top", color=MUTED)
    axes.set(xlabel=r"Reduced molar volume $v_r=v/v_c$", ylabel=r"Reduced pressure $p_r=p/p_c$",
             xlim=(.52, 2.80), ylim=(.35, .93))
    axes.set_xticks([.6, .9, 1.2, 1.5, 1.8, 2.1, 2.4, 2.7])
    axes.set_yticks([.4, .5, .6, .7, .8, .9])
    axes.grid(lw=.7, color=GRID, alpha=.8)
    save(figure, MAXWELL_PLOT)
    print(f"Reduced coexistence {saturation:.8f}; equal lobe magnitude {area:.8f}")


def main():
    plt.rcParams.update({
        "figure.facecolor": BACKGROUND, "axes.facecolor": BACKGROUND,
        "axes.labelcolor": LIGHT, "axes.edgecolor": "#64748b", "text.color": LIGHT,
        "xtick.color": LIGHT, "ytick.color": LIGHT, "font.size": 11,
        "legend.edgecolor": GRID, "legend.facecolor": "#172234",
    })
    plot_andrews()
    plot_maxwell()
    print("Andrews comparator and Maxwell model figures: PASS")


if __name__ == "__main__":
    main()
