"""Draw the Chapter 29 figures as dark SVG files. Every plotted number is computed here.

Usage: python -X utf8 code/ch29/figures.py [output-folder]
"""

from importlib.util import module_from_spec, spec_from_file_location
from math import exp, log, sin
from pathlib import Path
import sys

HERE = Path(__file__).resolve()
_spec = spec_from_file_location("style", HERE.parents[1] / "ch28" / "figures.py")
style = module_from_spec(_spec)
_spec.loader.exec_module(style)
style.OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[2] / "ch29/fig"
plt, np, figure, save = style.plt, style.np, style.figure, style.save
TEXT, ORANGE, TEAL, MUTED, GRID = style.TEXT, style.ORANGE, style.TEAL, style.MUTED, style.GRID


def timeline():
    def day(year, month, date):
        return year + (month - 1 + (date - 1) / 31) / 12

    # (decimal year, date, label, known only to the year or month)
    events = [
        (1877.5, "1877", "Pfeffer measures osmotic pressure", False),
        (day(1883, 12, 4), "4 Dec 1883", "Death of the pupil van Valkenburg", False),
        (1884.5, "1884", "Études de dynamique chimique", False),
        (day(1885, 6, 29), "29 Jun 1885", "Reply to Pettersson, quoted", False),
        (day(1885, 10, 14), "14 Oct 1885", "Memoirs presented in Stockholm", False),
        (1886.0, "1885 wrapper, 1886 title", "Dutch article in the Archives", True),
        (day(1887, 9, 15), "Sep 1887", "German paper dated Amsterdam", False),
        (day(1887, 10, 21), "21 Oct 1887", "German paper issued", False),
        (day(1887, 12, 27), "27 Dec 1887", "Arrhenius’s paper issued", False),
        (1889.5, "1889", "Arrhenius on the rate constants", False),
    ]
    style.draw_timeline(events, range(1877, 1891), [(1885, 1887, TEAL)], "Dutch", "timeline.svg", gap=1.15)


R_CAL = 2.0  # cal/(mol K), the value behind the factor 2 of the print
T1, T2 = 273 + 26.7, 273 + 111.3


def log_k(t_kelvin, density):
    x = 3.179 / density - 1
    return log(4 * x * x / (1 - x * x) / (0.082057 * t_kelvin))


LK1, LK2 = log_k(T1, 2.65), log_k(T2, 1.65)
HEAT = R_CAL * (LK2 - LK1) / (1 / T1 - 1 / T2)
CALORIMETRY = (12620 - 2074 - 577) / (1 - 0.2015)
assert abs(HEAT - 12900) < 60 and abs(CALORIMETRY - 12500) < 20


def n2o4():
    inverse = np.linspace(1000 / 392, 1000 / 294, 100)
    fig, ax = figure(4.0)
    ax.plot(inverse, LK1 - HEAT / R_CAL * (inverse / 1000 - 1 / T1), color=ORANGE, lw=1.8,
            label=f"densities: q = {HEAT:,.0f} cal")
    ax.plot(inverse, LK1 - CALORIMETRY / R_CAL * (inverse / 1000 - 1 / T1), color=TEAL, lw=1.6, ls="--",
            label=f"calorimetry: q = {CALORIMETRY:,.0f} cal")
    ax.plot([1000 / T1, 1000 / T2], [LK1, LK2], "o", color=TEXT, ms=6, zorder=3)
    ax.annotate("26.7 °C\nD = 2.65", (1000 / T1, LK1), (-10, -28), textcoords="offset points", ha="right", fontsize=10)
    ax.annotate("111.3 °C\nD = 1.65", (1000 / T2, LK2), (12, 2), textcoords="offset points", ha="left", fontsize=10)
    ax.set_xlabel("1000 / T  (1/K)")
    ax.set_ylabel("ln K  (K in mol/L)")
    ax.set_ylim(-5.8, 1.2)
    ax.legend(loc="upper right")
    save(fig, "n2o4.svg")


def two_rates():
    temperatures = np.linspace(300, 385, 200)
    ratio = LK1 + HEAT / R_CAL * (1 / T1 - 1 / temperatures)
    choices = (("h₁", 8 - 3000 / temperatures, "-"),
               ("h₂", 8 - 3000 / temperatures + 1.2 * np.array([sin((t - 300) / 18) for t in temperatures]), "--"))
    fig, (top, bottom) = figure(5.2, 2, sharex=True, gridspec_kw={"height_ratios": [1.6, 1]})
    for name, common, line in choices:
        forward, backward = common + ratio, common
        assert np.allclose(forward - backward, ratio)
        top.plot(temperatures, forward, color=ORANGE, ls=line, label=f"forward, {name}")
        top.plot(temperatures, backward, color=TEAL, ls=line, label=f"backward, {name}")
        bottom.plot(temperatures, forward - backward, color=TEXT if line == "--" else ORANGE,
                    ls=line, lw=1.4 if line == "--" else 3.5, label=name)
    top.set_ylabel("ln k (arbitrary units)")
    top.set_ylim(-7.6, 6)
    top.legend(loc="upper left", ncols=2)
    bottom.set_ylabel("ln(k₊ / k₋)")
    bottom.set_xlabel("T  (K)")
    bottom.legend(loc="lower right")
    save(fig, "two-rates.svg")


def hydrate():
    transition, q = 273 + 50.4, 2860
    data = [(40.2, 40.1, 46.3), (50.4, 77, 77), (60, 131.3, 122.5)]
    points = [(c, 2 * (273 + c) * log(magnesium / ferrous)) for c, ferrous, magnesium in data]
    assert [round(w) for _, w in points] == [90, 0, -46]
    celsius = np.linspace(38, 62, 100)
    line = q * (1 - (273 + celsius) / transition)
    fig, ax = figure(3.9)
    ax.axhline(0, color=MUTED, lw=1)
    ax.axvline(50.4, color=MUTED, lw=1, ls=(0, (3, 3)))
    ax.plot(celsius, line, color=TEAL, label="q(1 − T/P)")
    ax.plot(*zip(*points), "o", color=ORANGE, ms=7, label="from vapour tensions")
    for c, w in points:
        ax.annotate(f"{w:+.0f}" if round(w) else "0", (c, w), (8, 6), textcoords="offset points", color=ORANGE, fontsize=10)
    ax.text(50.8, 62, "50.4 °C", fontsize=10)
    ax.set_xlabel("temperature (°C)")
    ax.set_ylabel("work (cal per molecular quantity)")
    ax.legend(loc="lower left")
    save(fig, "hydrate-work.svg")


def cylinders():
    v1, factor, solubility = 1.0, 2.0, 2.5       # gas volume, expansion factor, V = 2.5 v
    b_gas = b_solution = 1.0
    V1 = solubility * v1
    strokes = (-b_solution + b_gas, b_gas * log(factor), -b_gas + b_solution, -b_solution * log(factor))
    assert abs(sum(strokes)) < 1e-12
    fig, (scheme, plot) = figure(6.4, 2, gridspec_kw={"height_ratios": [1.15, 1]})
    scheme.axis("off")
    scheme.set_xlim(0, 10)
    scheme.set_ylim(0, 8)

    def cylinder(x, name, volume):
        for y, height, colour, label in ((3.0, 1.6, TEAL, "solution\n" + volume[1]), (4.6, 1.6, ORANGE, "gas\n" + volume[0])):
            scheme.add_patch(plt.Rectangle((x, y), 2.6, height, fill=False, ec=colour, lw=1.6))
            scheme.text(x + 1.3, y + height / 2, label, ha="center", va="center", fontsize=10)
        scheme.text(x + 1.3, 2.55, name, ha="center", va="top", fontsize=10, color=MUTED)

    cylinder(0.3, "cylinder I", ("v", "V"))
    cylinder(7.1, "cylinder II", ("2v", "2V"))

    def arrow(start, end, label, at, colour):
        scheme.annotate("", end, start, arrowprops=dict(arrowstyle="->", color=colour, lw=1.4))
        scheme.text(*at, label, ha="center", va="center", fontsize=9.5)

    arrow((3.1, 5.6), (6.9, 5.6), "3: expand the free gas", (5, 6.1), ORANGE)
    arrow((6.9, 3.6), (3.1, 3.6), "6: take water out,\n2V to V", (5, 2.8), TEAL)
    scheme.text(1.6, 7.5, "1–2: release gas\nat fixed concentration", ha="center", va="center", fontsize=9.5)
    scheme.text(8.4, 7.5, "4–5: redissolve gas\nat fixed concentration", ha="center", va="center", fontsize=9.5)
    scheme.text(5, 1.0, "releasing and redissolving cancel", ha="center", fontsize=9.5, color=MUTED)
    areas = []
    for lo, constant, colour, label in ((v1, b_gas, ORANGE, "gas: p v"), (V1, b_solution, TEAL, "solution: Π V")):
        volume = np.linspace(lo, lo * factor, 2001)
        areas.append(np.trapezoid(constant / volume, volume))
        wide = np.linspace(lo * 0.8, lo * factor * 1.12, 200)
        plot.plot(wide, constant / wide, color=colour, label=label)
        plot.fill_between(volume, 0, constant / volume, color=colour, alpha=0.3)
    assert abs(areas[0] - areas[1]) < 1e-6 and abs(areas[0] - log(2)) < 1e-6
    plot.text(1.45, 0.2, "ln 2", ha="center", fontsize=10)
    plot.text(3.55, 0.08, "ln 2", ha="center", fontsize=10)
    plot.set_xlim(0.6, 6)
    plot.set_ylim(0, 1.35)
    plot.set_xlabel("volume (units of v)")
    plot.set_ylabel("pressure")
    plot.legend(loc="upper right")
    save(fig, "two-cylinders.svg")


def sugar():
    readings = [(6.8, 50.5), (13.7, 52.5), (14.2, 51.0), (15.5, 52.0), (22.0, 54.8), (32.0, 54.4), (36.0, 56.7)]
    atm = [(t, cm / 76) for t, cm in readings]
    assert abs(atm[0][1] - 0.664) < 0.0005
    zero = (2 / 342) * (1000 / 100.6) / 0.08956   # atm at 0 °C: the hydrogen with as many molecules
    assert abs(zero - 0.649) < 0.0005
    celsius = np.linspace(0, 40, 100)
    fig, ax = figure(3.9)
    ax.plot(celsius, zero * (1 + 0.00367 * celsius), color=TEAL, label=f"gas law, {zero:.3f}(1 + 0.00367 t)")
    ax.plot(*zip(*atm), "o", color=ORANGE, ms=7, label="Pfeffer’s sugar cells")
    ax.set_xlabel("temperature (°C)")
    ax.set_ylabel("pressure (atm)")
    ax.set_xlim(0, 40)
    ax.set_ylim(0.62, 0.80)
    ax.legend(loc="upper left")
    save(fig, "pfeffer-sugar.svg")


def comparisons():
    # (label, computed from the i values of 1887, found or simple coefficient)
    rows = [
        ("1  K carbonate", 2.26 / 2.11, 1), ("1  Na carbonate", 2.18 / 1.91, 1),
        ("2  Ca bicarbonate", 1 / 2.56, 0.37866), ("2  Ba bicarbonate", 1 / 2.66, 0.38045),
        ("3  Na₂SO₄", 1.91 / 1.82, 1), ("3  HNO₃", 1.94 / 1.82, 1), ("3  NaHSO₄", 1.88 / 1.82, 1),
        ("3′ 2 HNO₃", 3.88 / 1.91, 2), ("3′ H₂SO₄", 2.06 / 1.91, 1), ("3′ 2 NaNO₃", 3.64 / 1.91, 2),
        ("5  Mg bicarbonate", 1 / 2.64, 0.37), ("6  Cu sulphate", 0.98 / 2, 0.438),
        ("7  Hg sulphate", 2 * 2.06 / (3 * 0.98), 1.58),
    ]
    fig, (top, bottom) = figure(7.4, 2, gridspec_kw={"height_ratios": [2.6, 1]})
    y = np.arange(len(rows))
    for place, (_, computed, found) in zip(y, rows):
        top.plot([computed, found], [place, place], color=GRID, lw=2)
    top.plot([r[1] for r in rows], y, "o", color=ORANGE, ms=6, label="computed from i")
    top.plot([r[2] for r in rows], y, "D", mfc="none", color=TEAL, ms=8, label="found or simple")
    top.set_yticks(y, [r[0] for r in rows], fontsize=10)
    top.set_ylim(len(rows) - 0.4, -1.6)
    top.set_xlim(0.2, 2.2)
    top.set_xlabel("coefficient")
    top.legend(loc="upper center", ncols=2)
    exponent = round(3.96 / 3.57, 2)             # 1.11, with 2(1.98) and 1.04 + 2.53 = 3.57
    runs = [(1, 0.0411), (2, 0.038), (4, 0.0345), (8, 0.0317)]
    hcl = [x / (1 - x) ** exponent * v ** (exponent - 1) for v, x in runs]
    assert np.allclose(hcl, [0.04306, 0.04281, 0.04178, 0.04130], atol=5e-6)
    sulphuric = [(2, 0.0238), (4, 0.0237), (8, 0.024), (16, 0.0241)]
    bottom.plot([v for v, _ in runs], hcl, "o-", color=ORANGE, label="4, HCl: x V^0.11/(1−x)^1.11")
    bottom.plot(*zip(*sulphuric), "s-", color=TEAL, label="4, H₂SO₄: fraction x")
    bottom.set_xscale("log", base=2)
    bottom.set_xticks([1, 2, 4, 8, 16], ["1", "2", "4", "8", "16"])
    bottom.set_ylim(0, 0.075)
    bottom.set_xlabel("volume V")
    bottom.legend(loc="upper right")
    save(fig, "seven-comparisons.svg")


def main():
    style.OUTPUT.mkdir(parents=True, exist_ok=True)
    for draw in (timeline, two_rates, n2o4, hydrate, cylinders, sugar, comparisons):
        draw()
    print(f"7 figures computed, checked and written to {style.OUTPUT}: PASS")


if __name__ == "__main__":
    main()
