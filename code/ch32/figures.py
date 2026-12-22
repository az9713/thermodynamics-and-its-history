"""Draw the Chapter 32 figures as dark SVG files.

Usage: python -X utf8 code/ch32/figures.py [output-folder]

The data are taken from the section scripts beside this file; each take is checked.
"""

from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from pathlib import Path
from statistics import mean
import re
import runpy
import sys

HERE = Path(__file__).resolve()
_spec = spec_from_file_location("style", HERE.parents[1] / "ch28" / "figures.py")
style = module_from_spec(_spec)
_spec.loader.exec_module(style)
style.OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[2] / "ch32/fig"
style.plt.rcParams["svg.hashsalt"] = "ch32"
plt, np, figure, save = style.plt, style.np, style.figure, style.save
TEXT, ORANGE, TEAL, MUTED, GRID = style.TEXT, style.ORANGE, style.TEAL, style.MUTED, style.GRID


def section(name):
    """The names that a section script defines; its printed output is dropped."""
    with redirect_stdout(StringIO()):
        return runpy.run_path(str(HERE.parent / f"{name}.py"))


def globe_dummy():
    c = section("ep321_weighing")["c"]
    assert c == 0.00056
    fig, axes = figure(6.6, 2)
    for ax, full in zip(axes, (False, True)):
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 7)
        ax.axis("off")
        ax.set_title("Globe full of gas" if full else "Globe exhausted", fontsize=11)
        ax.plot([2, 8], [6, 6], color=TEXT, lw=2)
        ax.plot(5, 5.75, "^", color=TEXT, ms=11)
        for x, name in ((2, "working globe"), (8, "dummy globe\n(same outside\nvolume)")):
            ax.plot([x, x], [6, 4.6], color=MUTED, lw=1)
            gas = full and x == 2
            ax.add_patch(plt.Circle((x, 3.55), 1.05, fc="none", ec=ORANGE, lw=1.6, hatch="..." if gas else ""))
            ax.text(x, 0.85, name, ha="center", va="top", fontsize=10)
            ax.annotate("", (x + 1.4, 4.75), (x + 1.4, 3.55), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.8))
        ax.text(5, 4.55, "air lifts both\nglobes equally", ha="center", va="center", fontsize=10, color=TEAL)
        # the added weights, on the side of the working globe
        for k in range(1 if full else 3):
            ax.add_patch(plt.Rectangle((1.55, 1.22 + 0.32 * k), 0.9, 0.26, fc=TEXT, ec=TEXT))
        ax.text(2.75, 1.45, "weights $w_f$" if full else "weights $w_e$\n(more)", va="center", fontsize=10)
    axes[1].text(5, 2.55, "gas mass\n$m = w_e - w_f + \\rho_a^{\\prime}\\,\\Delta V$", ha="center", fontsize=10.5)
    axes[0].text(5, 2.45, f"last term:\nthe empty globe\nshrinks, {c * 1000:.2f} mg\nof air", ha="center", va="center",
                 fontsize=10, color=MUTED)
    save(fig, "globe-dummy.svg")


def two_nitrogens():
    d = section("ep322_statistics")
    groups = (("From air, oxygen taken out by", "o", ORANGE, (
                  ("hot copper, 1892", d["CU92"]), ("copper, H added, 1892", d["CUH92"]),
                  ("hot iron, 1893", d["FE"]), ("ferrous hydrate, 1894", d["FH"]))),
              ("From compounds", "s", TEAL, (
                  ("nitric oxide", d["NO"]), ("nitrous oxide", d["N2O"]), ("ammonium nitrite, hot", d["NIT"]),
                  ("urea, 1894", d["UREA"]), ("nitrite, in the cold", d["COLD"]), ("magnesium nitride", d["MG"]))))
    air, chem = d["ATM"], d["CHEM95"]
    gap = 1000 * (mean(air) - mean(chem))
    assert abs(gap - 11.09) < 0.005 and max(chem) < min(air)
    assert sum(len(v) for _, v in groups[0][3]) == len(air) == 12 and sum(len(v) for _, v in groups[1][3]) == len(chem) == 16
    fig, ax = figure(6.2)
    row, ticks, names = 0, [], []
    for title, marker, color, rows in groups:
        ax.text(2.3047, row, title, ha="center", va="center", fontsize=10.5, color=color)
        row += 1
        for name, values in rows:
            ax.plot(values, [row] * len(values), marker, color=color, mfc="none", ms=7, mew=1.4)
            ticks.append(row)
            names.append(name)
            row += 1
        row += 0.3
    for values, color, style_ in ((air, ORANGE, "--"), (chem, TEAL, ":")):
        ax.axvline(mean(values), color=color, lw=1.2, ls=style_)
    ax.annotate("", (mean(air), row - 0.2), (mean(chem), row - 0.2), arrowprops=dict(arrowstyle="<->", color=TEXT))
    ax.text((mean(air) + mean(chem)) / 2, row - 0.4, f"means differ by {gap:.1f} mg", ha="center", va="bottom",
            fontsize=10)
    ax.set_ylim(row + 0.2, -0.6)
    ax.set_xlim(2.2974, 2.3120)
    ax.set_yticks(ticks, names, fontsize=10)
    ax.set_xticks([2.299, 2.303, 2.307, 2.311])
    ax.set_xlabel("weight of gas in one globe  (g)")
    save(fig, "two-nitrogens.svg")


def one_equation():
    d = section("ep323_mixture")
    delta, d_N, D_low, a_R, Dc, D19, share = (d[k] for k in ("delta", "d_N", "D_low", "a_R", "Dc", "D19", "share"))
    a_low, a_C, a_19, d_low = share(D_low), 1 / 120, share(D19), D_low * d_N
    assert abs(d_low - 19.075) < 1e-9 and abs(100 * a_low - 1.345) < 1e-3 and abs(100 * a_19 - 1.16) < 0.005
    assert abs(Dc * d_N - 22.2) < 0.05 and abs(share(Dc) - a_C) < 1e-9
    d_R = d_N * (1 + delta / a_R)
    assert abs(d_R - 23.0) < 0.05
    fig, ax = figure(5.4)
    x = np.linspace(15.6, 28, 400)
    ax.plot(x, [100 * share(v / d_N) for v in x], color=ORANGE, lw=2)
    ax.text(16.7, 3.2, "$a\\,(D-1) = %.4f$\nevery pair on the curve\ngives the same weighing" % delta,
            fontsize=10, va="top")
    May = 16 / 14
    points = ((May * d_N, share(May), "o", "24 May: density 16 needs\n3.4 percent (Ramsay\nestimated 3)", (20, -8)),
              (d_low, a_low, ">", "London, 4 August: density\nat least 19.075,\nso at most 1.34 percent", (38, 46)),
              (d_R, a_R, "s", "Terling, 6 August: 0.76\npercent, so density 23.0", (-16, -58)),
              (Dc * d_N, a_C, "v", "Cavendish’s 1/120 as a bound:\ndensity at least 22.2", (6, 34)),
              (D19 * d_N, a_19, "*", "density 19.9 (later):\n1.16 percent", (-72, -66)))
    for px, a, marker, text, offset in points:
        ax.plot(px, 100 * a, marker, color=TEXT, mfc="none", ms=12 if marker == "*" else 8, mew=1.5)
        ax.annotate(text, (px, 100 * a), offset, textcoords="offset points", fontsize=9.5,
                    arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.set_xlim(15.6, 28)
    ax.set_ylim(0, 3.8)
    ax.set_xlabel("density of the unknown gas (oxygen = 16)")
    ax.set_ylabel("share a of the atmospheric nitrogen  (percent)")
    save(fig, "one-equation.svg")


def pipe_enrichment():
    d = section("ep324_separation")
    pipe, ex = d["pipe"], d["ex"]
    twelve, eight = ex[:4], ex[4:]
    assert abs(mean(twelve) - 2.62) < 0.005 and abs(mean(eight) - 3.475) < 0.001 and len(ex) == 6
    assert abs(pipe(0.019)[2] - 9.9) < 0.05 and abs(pipe(1)[2]) < 1e-9
    fig, ax = figure(5.0)
    f = np.logspace(np.log10(0.012), 0, 200)
    ax.semilogx(f, [pipe(v)[2] for v in f], color=ORANGE, lw=2)
    for values, style_, color, text, va in ((eight, "--", TEAL, "eight pipes: mean", "bottom"),
                                            (twelve, ":", TEXT, "twelve pipes: mean", "top")):
        ax.axhline(mean(values), color=color, ls=style_, lw=1.3)
        ax.text(0.02, mean(values) + (0.12 if va == "bottom" else -0.12), f"{text} {mean(values):.4g} mg",
                ha="left", va=va, fontsize=9.5, color=color)
    # the runs did not measure the fraction left: they stand at the margin, not on the curve
    for values, marker, color in ((twelve, "o", TEXT), (eight, "s", TEAL)):
        ax.plot([0.0135] * len(values), values, marker, color=color, mfc="none", ms=7, mew=1.4)
    ax.text(0.017, 0.15, "six measured\nexcesses (their\nfraction left was\nnot measured)", fontsize=9.5, va="bottom")
    ax.plot(0.019, pipe(0.019)[2], "D", color=ORANGE, ms=8)
    ax.text(0.022, pipe(0.019)[2], "ideal pores, 2 percent\nof the air collected: 9.9 mg", fontsize=9.5, va="center")
    ax.set_xlim(0.012, 1)
    ax.set_ylim(0, 11)
    ax.set_xticks([0.02, 0.1, 0.5, 1], ["0.02", "0.1", "0.5", "1"])
    ax.set_xlabel("fraction f of the nitrogen left in the pipe (log scale)")
    ax.set_ylabel("excess of weight in one globe  (mg)")
    save(fig, "pipe-enrichment.svg")


def sound_column():
    d = section("ep325_sound")
    l_air, l_ar = 19.60, mean(d["readings"])
    assert abs(d["gamma"](l_ar, l_air, 19.86) - d["g_n"]) < 1e-3 and abs(l_ar - 18.08) < 0.005
    fig, axes = figure(4.6, 2)
    for ax, length, name, color, hatch in zip(axes, (l_air, l_ar), ("Air", "Argon"), (TEAL, ORANGE), ("///", "\\\\\\")):
        x = np.linspace(0, 100, 1200)
        wave = np.abs(np.sin(np.pi * x / length))
        ax.fill_between(x, -wave, wave, facecolor="none", edgecolor=color, hatch=hatch, lw=1.3)
        ax.plot([0, 100], [-1.08, -1.08], color=TEXT, lw=1)
        ax.plot([0, 100], [1.08, 1.08], color=TEXT, lw=1)
        ax.plot(np.arange(0, 100, length), np.zeros(len(np.arange(0, 100, length))), "o", color=TEXT, ms=5)
        ax.annotate("", (length, 1.4), (0, 1.4), arrowprops=dict(arrowstyle="<->", color=TEXT))
        ax.text(length + 2, 1.4, f"half wavelength {length:.2f} mm", va="center", fontsize=10)
        ax.set_title(f"{name} in the tube", fontsize=11, loc="left")
        ax.set_xlim(-1, 101)
        ax.set_ylim(-1.2, 1.7)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
    axes[1].set_xlabel("distance along the tube  (mm); dots: nodes")
    save(fig, "sound-column.svg")


def gamma_share():
    d = section("ep325_sound")
    beta, pairs, mix = d["beta"], d["pairs"], d["mix"]
    argon = [(d["g_w"], "1.61, wide tube"), (1.629, "1.629"), (1.641, "1.641"), (1.644, "1.644"), (1.659, "1.659")]
    assert [round(v[5], 3) for v in d["runs"].values()] == [1.644, 1.641, 1.629, 1.659]
    assert abs(d["g_w"] - 1.610) < 5e-4 and all(abs(mix(pairs(g)) - g) < 1e-12 for g, _ in argon)
    fig, (heat, rigid) = figure(7.4, 2)

    b = np.linspace(0.55, 1, 100)
    heat.plot(b, 1 + 2 * b / 3, color=ORANGE, lw=2)
    heat.text(0.63, 1.56, "$\\gamma = 1 + \\frac{2}{3}\\beta$", fontsize=11)
    heat.axhline(5 / 3, color=TEAL, ls="--", lw=1.2)
    heat.text(0.56, 5 / 3 + 0.005, "5/3, theory: all heat in translation", fontsize=9.5, color=TEAL)
    heat.plot(beta(1.408), 1.408, "D", color=TEXT, mfc="none", ms=8)
    heat.text(beta(1.408) + 0.02, 1.398, "air, 1.408\n(assumed)", fontsize=9.5, va="top")
    heat.plot([beta(g) for g, _ in argon], [g for g, _ in argon], "o", color=TEXT, mfc="none", ms=7)
    heat.annotate("argon, five\nmeasured ratios", (beta(1.63), 1.63), (0.84, 1.50), fontsize=9.5, ha="center",
                  arrowprops=dict(arrowstyle="->", color=MUTED))
    heat.set_xlim(0.55, 1.02)
    heat.set_ylim(1.36, 1.70)
    heat.set_xlabel("share β of the heat that goes to translation")
    heat.set_ylabel("ratio of specific heats γ")

    x = np.linspace(0, 0.16, 100)
    rigid.plot(x * 100, [mix(v) for v in x], color=ORANGE, lw=2)
    rigid.axhline(5 / 3, color=TEAL, ls="--", lw=1.2)
    for g, label in argon:
        px = 100 * pairs(g)
        rigid.plot(px, g, "o", color=TEXT, mfc="none", ms=7)
        rigid.plot([0, px], [g, g], color=MUTED, lw=0.7, ls=":")
        rigid.annotate(label, (px, g), (5, 3), textcoords="offset points", fontsize=9.5)
    rigid.set_xlim(0, 17)
    rigid.set_ylim(1.595, 1.675)
    rigid.set_xlabel("molecules that are rigid pairs  (percent)")
    rigid.set_ylabel("ratio of specific heats γ")
    save(fig, "gamma-share.svg")


def argon_window():
    d = section("ep326_forty")
    weight, D, lo, hi, A_CL, A_K = (d[k] for k in ("weight", "D_ALL", "lo", "hi", "A_CL", "A_K"))
    A_CA = 40.1
    assert abs(d["series"]["Be-Ca"] - (A_CA - 9.1)) < 1e-9 and (A_CL, A_K) == (35.5, 39.1)
    assert abs(100 * lo - 1.8) < 0.05 and abs(100 * hi - 12.1) < 0.05
    fig, ax = figure(5.0)
    x = np.linspace(0, 0.15, 100)
    ax.plot(x * 100, [weight(D, v) for v in x], color=ORANGE, lw=2)
    ax.axvspan(100 * lo, 100 * hi, facecolor="none", edgecolor=GRID, hatch="//", lw=0)
    for value, name, style_ in ((A_CL, "chlorine 35.5", "--"), (A_K, "potassium 39.1", "-."), (A_CA, "calcium 40.1", ":")):
        ax.axhline(value, color=TEAL, lw=1.2, ls=style_)
        ax.text(16.9, value + 0.07, name, ha="right", va="bottom", fontsize=10)
    ax.plot(0, weight(D, 0), "o", color=TEXT, ms=7, clip_on=False)
    ax.annotate("all single\natoms: 39.8", (0, weight(D, 0)), (0.4, 36.6), fontsize=9.5,
                arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.plot(5, weight(D, 0.05), "s", color=TEXT, mfc="none", ms=7)
    ax.text(5.4, weight(D, 0.05) + 0.1, "5 percent pairs:\n37.9", fontsize=9.5, va="bottom")
    ax.text(100 * (lo + hi) / 2 + 1, 41.0, "hatched: weight between\nchlorine and potassium", ha="center",
            va="top", fontsize=9.5)
    ax.set_xlim(0, 17)
    ax.set_ylim(34, 41.2)
    ax.set_xlabel("molecules that are pairs  (percent)")
    ax.set_ylabel("atomic weight A  (density 19.900)")
    save(fig, "argon-window.svg")


def group_places():
    d = section("ep327_companions")
    source = (HERE.parent / "ep327_companions.py").read_text(encoding="utf-8")
    rows = {name: [float(v) for v in re.search(rf'"{name} *", diffs\(\[([^\]]*)\]\)', source)[1].split(",")]
            for name in ("halogens", "alkalis")}
    gases = d["printed"]
    assert gases == [4, 20, 40, 82, 128] and rows == {"halogens": [19, 35.5, 80, 127], "alkalis": [7, 23, 39, 85, 133]}
    fig, ax = figure(4.2)
    lines = ((0, "halogens", rows["halogens"], ("F", "Cl", "Br", "I"), "s", TEAL),
             (1, "new gases", gases, ("He", "Ne", "Ar", "Kr", "Xe"), "o", ORANGE),
             (2, "alkali metals", rows["alkalis"], ("Li", "Na", "K", "Rb", "Cs"), "^", TEXT))
    for y, _, values, symbols, marker, color in lines:
        ax.axhline(y, color=GRID, lw=0.8)
        ax.plot(values, [y] * len(values), marker, color=color, mfc="none" if y != 1 else color, ms=8, mew=1.5)
        for value, symbol in zip(values, symbols):
            ax.text(value, y - 0.16, f"{symbol}\n{value:g}", ha="center", va="bottom", fontsize=9.5)
    ax.annotate("argon 40 above\npotassium 39", (40, 1.12), (58, 1.42), fontsize=9.5,
                arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.set_xlim(-4, 142)
    ax.set_ylim(2.45, -0.75)
    ax.set_yticks([0, 1, 2], ["halogens", "new\ngases", "alkali\nmetals"])
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("atomic weight (oxygen = 16)")
    save(fig, "group-places.svg")


def pressure_limit():
    d = section("ep328_limits")
    atm, lim, a_O, table = d["atm"], d["lim"], d["aO"], d["T"]
    printed = d["pr"]
    assert all(abs(lim[g] - printed[g]) < 0.0015 for g in atm)
    apparent = lambda gas, p: lim[gas] * (1 + a_O * p) / (1 + table[gas][3] * p)    # rho RT/p, oxygen = 32
    assert all(abs(apparent(g, 1) - atm[g]) < 1e-9 for g in atm)
    fig, axes = figure(7.2, 2)
    panels = ((("CO2", "carbon dioxide", "o", ORANGE, "-"), ("N2O", "nitrous oxide", "s", TEAL, "-")),
              (("N2", "nitrogen", "o", ORANGE, "-"), ("CO", "carbonic oxide", "s", TEAL, "-")))
    for ax, rows, limits in zip(axes, panels, ((43.95, 44.34), (27.996, 28.022))):
        for gas, name, marker, color, _ in rows:
            high, low = np.linspace(0.5, 1, 50), np.linspace(0, 0.5, 50)
            ax.plot(high, apparent(gas, high), color=color, lw=2)
            ax.plot(low, apparent(gas, low), color=color, lw=2, ls="--")
            ax.plot(1, atm[gas], marker, color=color, ms=8, label=f"{name}: {atm[gas]:.3f} at 1 atm")
            ax.plot(0, lim[gas], marker, color=color, mfc="none", ms=8, mew=1.6, clip_on=False)
            ax.annotate(f"{printed[gas]:.3f}", (0, lim[gas]), (9, 0), textcoords="offset points", va="center",
                        fontsize=9.5, color=color,
                        bbox=dict(fc=style.BG, ec="none", pad=1))
        ax.set_xlim(0, 1.03)
        ax.set_ylim(*limits)
        ax.set_ylabel("ρRT/p, oxygen = 32")
        ax.legend(loc="upper left", fontsize=9.5)
    axes[1].set_xlabel("pressure p (atm)\nsolid: range of B; dashed: line carried to 0")
    save(fig, "pressure-limit.svg")


DRAW = (globe_dummy, two_nitrogens, one_equation, pipe_enrichment, sound_column, gamma_share, argon_window, group_places, pressure_limit)


def main():
    style.OUTPUT.mkdir(parents=True, exist_ok=True)
    for draw in DRAW:
        draw()
    print(f"{len(DRAW)} figures drawn from the section data and checked, written to {style.OUTPUT}: PASS")


if __name__ == "__main__":
    main()
