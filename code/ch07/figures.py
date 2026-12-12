"""Make the drawn figures of chapter 7 as SVG files in ch07/fig/fig-*.svg (dark page palette, as code/ch06/figures.py).
Usage: python -X utf8 code/ch07/figures.py      (PREVIEW=<folder> also writes PNG copies for a visual check)
Every number drawn here is a number printed in ch07/chapter07.md (the string CHAP below is its text without the comments and
without the figure blocks). Each one is recomputed here and asserted against the printed value, and the printed string itself is
asserted to stand in the chapter (function `printed`).
Data typed here come from the chapter text: the dates of §7.1 to §7.9, the table of 12 specific heats (7.109), the unit and its
comparisons (7.103), (7.115), the table of p. 378 (7.183) and the five values of x (7.181), (7.182).
The figures say in their captions that they are drawn by this book (see ch07/FIGURES.md).
"""
import itertools, os, pathlib, re
from datetime import date
from fractions import Fraction as F
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch07" / "fig"
OUT.mkdir(exist_ok=True)
_t = (ROOT / "ch07" / "chapter07.md").read_text(encoding="utf-8")
_t = re.sub(r"<figure id=.*?</figure>", "", _t, flags=re.S)
CHAP = re.sub(r"<!--.*?-->", "", _t, flags=re.S)
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK, BLUE = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6", "#60a5fa"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch07"})   # fixed ids: a rerun with no change rewrites no byte
N_ASSERT = 0


def check(c, label):
    global N_ASSERT
    assert c, "FAILED: " + label
    N_ASSERT += 1


def near(a, b, tol, label):
    check(abs(float(a) - float(b)) <= tol, f"{label}: {float(a)} vs {b}")


def printed(s, label=None):
    """The string s stands in the chapter (comments and figure blocks removed)."""
    check(s in CHAP, f"not printed in the chapter: {label or s!r}")


def save(fig, name):
    fig.savefig(OUT / name, format="svg", bbox_inches="tight", facecolor=BG, metadata={"Date": None})
    if os.environ.get("PREVIEW"):
        fig.savefig(pathlib.Path(os.environ["PREVIEW"]) / name.replace(".svg", ".png"), dpi=80, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def plain(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


# ---------------------------------------------------------------------------------------------------------
# Fig. timeline: the dated events of the chapter, 1777 to 1794. A filled dot is a day; a hollow dot is a year or a season
# (drawn at the middle of it). Each event carries a string that must stand in the chapter.
EV = [  # (date or None, x position as a year, label, colour, exact?, string printed in the chapter)
 (None, 1777.5, "summer 1777: Crawford's experiments at Glasgow (§7.2)", TEAL, False, "summer of the year 1777"),
 (date(1777, 9, 5), None, "5 Sep 1777: margin date of Lavoisier's memoir on the matter of fire (§7.1)", PINK, True, "5 Sept. 1777"),
 (None, 1779.5, "1779: first edition of Crawford's book (§7.2)", TEAL, False, "which appeared in the year 1779"),
 (None, 1780.5, "1780: Magellan's Essai (§7.2)", TEAL, False, "Magellan's Essai, 1780"),
 (None, 1781.5, "1781: Wilcke's paper, Stockholm (§7.2)", TEAL, False, "Wilcke, 1781"),
 (date(1783, 5, 1), None, "1 May 1783: Cavendish's paper read in London (§7.3)", ORANGE, True, "Thursday 1 May 1783"),
 (date(1783, 6, 18), None, "18 Jun 1783: margin date of the memoir on heat (§7.4)", PINK, True, "18 June 1783"),
 (date(1783, 6, 28), None, "28 Jun 1783: the day that Crawford prints for the reading (§7.7)", TEAL, True, "28 June 1783"),
 (date(1784, 5, 28), None, "28 May 1784: Black to Watt (§7.7)", VIOLET, True, "28 May 1784"),
 (date(1787, 4, 18), None, "18 Apr 1787: Lavoisier's memoir read at the Académie (§7.8)", PINK, True, "read on 18 April 1787"),
 (date(1787, 5, 2), None, "2 May 1787: Guyton de Morveau's memoir read, which prints \"calorique\" (§7.8)", PINK, True, "2 May 1787"),
 (None, 1788.5, "1788: second edition of Crawford's book (§7.7)", TEAL, False, "second edition of 1788"),
 (date(1789, 2, 4), None, "4 Feb 1789: report on the Traité (§7.8)", PINK, True, "4 February 1789"),
 (date(1793, 11, 24), None, "24 Nov 1793: decree of arrest of Lavoisier (§7.9)", PINK, True, "24 Nov. 1793"),
 (date(1794, 5, 8), None, "8 May 1794: Lavoisier executed (§7.9)", PINK, True, "8 May 1794"),
]


def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / 365.25


XS = [e[1] if e[0] is None else yr(e[0]) for e in EV]
for e in EV:
    printed(e[5])
check(len(EV) == 15 and XS == sorted(XS), "15 events in time order")
# the intervals that the chapter prints between the days drawn
check((date(1783, 6, 18) - date(1777, 9, 5)).days == 2112, "2112 days"); printed("2112 days")
check((date(1783, 6, 18) - date(1783, 5, 1)).days == 48, "48 days"); printed("48 days")
check((date(1783, 6, 28) - date(1783, 6, 18)).days == 10, "10 days"); printed("10 days")
check((date(1784, 5, 28) - date(1783, 6, 18)).days == 345, "345 days"); printed("345 days")
check((date(1787, 5, 2) - date(1787, 4, 18)).days == 14, "14 days"); printed("14 days")
check((date(1789, 2, 4) - date(1787, 5, 2)).days == 644, "644 days"); printed("644 days")
check((date(1794, 5, 8) - date(1793, 11, 24)).days == 165, "165 days"); printed("165 days")
for s in ("Wednesday", "Thursday", "Sunday"):
    printed(s)
check(date(1783, 6, 18).strftime("%A") == "Wednesday" and date(1783, 5, 1).strftime("%A") == "Thursday"
      and date(1793, 11, 24).strftime("%A") == "Sunday" and date(1794, 5, 8).strftime("%A") == "Thursday"
      and date(1787, 4, 18).strftime("%A") == "Wednesday" and date(1787, 5, 2).strftime("%A") == "Wednesday", "weekdays")
fig, ax = plt.subplots(figsize=(10.4, 7.0))
n = len(EV)
for i, ((d0, x_, lab, col, exact, _), x0) in enumerate(zip(EV, XS)):
    y = n - i
    ax.plot(x0, y, "o", ms=7, color=col if exact else BG, mec=col, mew=1.5, zorder=3)
    ax.plot([x0, x0], [0.4, y], color=GRID, lw=0.6, zorder=1)
    if x0 < 1786:
        ax.text(x0 + 0.25, y, lab, va="center", fontsize=9.0, color=INK)
    else:
        ax.text(x0 - 0.25, y, lab, va="center", ha="right", fontsize=9.0, color=INK)
ax.axhline(0.4, color=GRID, lw=1.5)
for t in range(1777, 1796):
    ax.text(t, 0.05, str(t), ha="center", va="top", fontsize=8, color=MUTED)
    ax.plot([t, t], [0.4, 0.25], color=GRID, lw=1)
ax.set_xlim(1776.0, 1796.0); ax.set_ylim(-0.6, n + 2.0); ax.axis("off")
for k, (lab, col) in enumerate([("Lavoisier, Laplace, de Morveau", PINK), ("Crawford, Magellan, Wilcke", TEAL), ("Cavendish", ORANGE), ("Black", VIOLET)]):
    ax.text(1776.4 + 6.6 * (k % 2), n + 1.8 - 0.8 * (k // 2), "● " + lab, color=col, fontsize=9.4)
ax.text(1789.0, n + 1.8, "hollow dot: a year or a season,\ndrawn at its middle", color=MUTED, fontsize=9.4, va="center")
save(fig, "fig-timeline.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. specific heats: the 12 rows of the table of p. 374 (7.109), as printed, and the mass average of the four mixtures that
# the chapter compares (value of the mixture divided by the mass average of its two parts).
ROWS = [  # (label, value as printed, kind, printed string)
 ("common water", "1", "p", None),
 ("sheet iron (tôle)", "0,109985", "p", "0,109985"),
 ("lead-free glass", "0,1929", "p", "0,1929"),
 ("mercury", "0,029", "p", "0,029"),
 ("quicklime", "0,21689", "p", "0,21689"),
 ("water and quicklime, 9 to 16", "0,439116", "m", "0,439116"),
 ("oil of vitriol", "0,334597", "p", "0,334597"),
 ("oil and water, 4 to 3", "0,603162", "m", "0,603162"),
 ("oil and water, 4 to 5", "0,663102", "m", "0,663102"),
 ("nitrous acid", "0,661391", "p", "0,661391"),
 ("acid and quicklime, 9 1/3 to 1", "0,61895", "m", "0,61895"),
 ("nitre 1 and water 8", "0,8167", "m", "0,8167"),
]
VAL = {r[0]: float(r[1].replace(",", ".")) for r in ROWS}
check(len(ROWS) == 12, "12 rows")
for r in ROWS:
    if r[3]:
        printed(r[3])
for s in ("9 to 16", "4 to 3", "4 to 5", "9 1/3 to 1", "0,8167", "Chaleurs spécifiques"):
    printed(s)
water, lime, oil, acid = 1.0, VAL["quicklime"], VAL["oil of vitriol"], VAL["nitrous acid"]
MIX = [("water and quicklime, 9 to 16", (9 * water + 16 * lime) / 25, 0.8803),
       ("oil and water, 4 to 3", (4 * oil + 3 * water) / 7, 0.9732),
       ("oil and water, 4 to 5", (4 * oil + 5 * water) / 9, 0.9416),
       ("acid and quicklime, 9 1/3 to 1", (F(28, 3) * acid + lime) / (F(28, 3) + 1), 1.0009)]
AVG = {}
for nm, avg, want in MIX:
    avg = float(avg)
    near(VAL[nm] / avg, want, 5e-5, "mixture over mass average, " + nm)
    printed(f"{want:.4f}")
    AVG[nm] = avg
fig, ax = plt.subplots(figsize=(9.0, 5.6))
for i, (nm, v, kind, _) in enumerate(ROWS):
    y = len(ROWS) - i
    x = VAL[nm]
    ax.barh(y, x, color=TEAL if kind == "p" else ORANGE, height=0.62)
    ax.text(max(x, AVG.get(nm, 0)) + 0.025, y, v, va="center", fontsize=9, color=INK)
    if nm in AVG:
        ax.plot(AVG[nm], y, "D", ms=7, color=BG, mec=PINK, mew=1.6, zorder=4)
ax.set_yticks([len(ROWS) - i for i in range(len(ROWS))]); ax.set_yticklabels([r[0] for r in ROWS], fontsize=9)
ax.set_xlim(0, 1.45); ax.set_xlabel("specific heat of the memoir, water = 1 (as printed, with the decimal comma)")
ax.tick_params(axis="y", length=0)
ax.text(1.44, 8.0, "diamond: mass average of the two parts\n(computed by this book)", fontsize=8.6, color=PINK, ha="right", va="center")
ax.text(1.44, 9.2, "teal: a substance\norange: a mixture", fontsize=8.6, color=MUTED, ha="right", va="center")
ax.grid(axis="x", color=GRID, lw=0.5); ax.set_axisbelow(True)
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "fig-specific-heats.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. unit: the unit of 60 (7.103) against the three printed trials, and the unit against Cavendish, Black and Wilke (7.115).
TR = [58.716, 60.0, 60.856]
for s in ("58,716", "60,856", "59.857"):
    printed(s)
near(sum(TR) / 3, 59.857, 5e-4, "mean of the three trials 59.857")
MOD = 63.75
near(60 / MOD, 0.941, 5e-4, "60 is 0.941 of 63.75"); near((1 - 60 / MOD) * 100, 5.9, 5e-2, "5.9 per cent below")
near(59.857 / MOD, 0.939, 5e-4, "59.857 is 0.939 of 63.75")
for s in ("63.75", "0.941", "5.9 per cent", "0.939"):
    printed(s)
check(all(t < MOD for t in TR), "all three trials lie below 63.75")
SC = [("the memoir", 60 * 180 / 80, 0.75, TEAL), ("Cavendish", 150, 0.833, ORANGE), ("Black", 140, 0.778, ORANGE), ("Wilke", 130, 0.722, ORANGE)]
for nm, deg, frac, _ in SC:
    near(deg / 180, frac, 5e-4, "fraction of the interval, " + nm)
near(MOD / 80, 0.797, 5e-4, "0.797 modern")
printed("0.75 for the memoir, 0.833 for Cavendish, 0.778 for Black, 0.722 for Wilke, and 0.797")
near(135 / 150, 0.900, 5e-4, "135/150"); near(135 / 140, 0.964, 5e-4, "135/140"); near(135 / 130, 1.038, 5e-4, "135/130")
printed("0.900, 0.964 and 1.038"); printed("135")
check(sorted(f for _, _, f, _ in SC[2:]) == [0.722, 0.778] and 0.722 < 0.75 < 0.778, "the memoir's figure lies between Wilke's and Black's")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.9), gridspec_kw={"width_ratios": [1.0, 1.05]})
ax1.plot(TR, [0, 0, 0], "o", ms=9, color=TEAL, mec=BG)
for t_, dy in zip(TR, (0.16, 0.16, 0.16)):
    ax1.text(t_, dy, f"{t_:g}".replace(".", ","), ha="center", fontsize=9, color=INK)
ax1.axvline(60, color=PINK, lw=1.4); ax1.text(60.0, -0.34, "unit of the memoir: 60", color=PINK, fontsize=9, ha="center")
ax1.axvline(59.857, color=MUTED, lw=1.0, ls="--"); ax1.text(59.8, 0.36, "mean 59.857", color=MUTED, fontsize=8.6, ha="right")
ax1.axvline(MOD, color=VIOLET, lw=1.4); ax1.text(MOD - 0.08, 0.16, "modern reference 63.75\n(book's [assumption])", color=VIOLET, fontsize=8.6, ha="right")
ax1.set_xlim(58.0, 64.2); ax1.set_ylim(-0.6, 0.7); ax1.set_yticks([])
ax1.set_xlabel("degrees, scale of 80 parts: the three trials", fontsize=10)
ax1.grid(axis="x", color=GRID, lw=0.5)
for s in ("left", "top", "right"):
    ax1.spines[s].set_visible(False)
for i, (nm, deg, frac, col) in enumerate(SC + [("modern reference", MOD / 80 * 180, MOD / 80, VIOLET)]):
    ax2.barh(4 - i, frac, color=col, height=0.6)
    lab = f"{frac:.3f}" + (f"  ({deg:g} of 180)" if nm != "modern reference" else "")
    ax2.text(frac + 0.008, 4 - i, lab, va="center", fontsize=9, color=INK)
ax2.set_yticks([4 - i for i in range(5)]); ax2.set_yticklabels([s[0] for s in SC] + ["modern reference"], fontsize=9)
ax2.set_xlim(0.6, 0.95); ax2.set_xlabel("fusion heat, fraction of the ice-to-boiling heat", fontsize=10)
ax2.tick_params(axis="y", length=0); ax2.grid(axis="x", color=GRID, lw=0.5)
for s in ("left", "top", "right"):
    ax2.spines[s].set_visible(False)
fig.tight_layout()
save(fig, "fig-unit.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. ice melted: the table of p. 378 (7.183): ice melted per event, from livres, onces, gros and grains to grains.
ONCE, GROS, LIV = 576, 72, 9216
T378 = [("nitre 1 once and charcoal 1/3 once, detonated", (0, 12, 0, F(0)), 6912, "0 l 12 o 0 g 0 gr"),
        ("nitre 1 once and sulphur 1 once, detonated", (2, 0, 0, F(0)), 18432, "2 l 0 o 0 g 0 gr"),
        ("phosphorus 1 once, burned", (6, 4, 0, F(48)), 57648, "6 l 4 o 0 g 48 gr"),
        ("vitriolic ether 1 once, burned", (4, 10, 2, F(36)), 42804, "4 l 10 o 2 g 36 gr"),
        ("charcoal 1 once, burned", (6, 2, 0, F(0)), 56448, "6 l 2 o 0 g 0 gr"),
        ("a guinea pig in ten hours", (0, 13, 1, F(27, 2)), F(15147, 2), "0 l 13 o 1 g 13½ gr")]
GR = []
for nm, (l_, o_, g_, gr_), want, txt in T378:
    grains = l_ * LIV + o_ * ONCE + g_ * GROS + gr_
    check(grains == want, "grains of " + nm)
    GR.append(float(grains))
for s in ("6912", "18 432", "57 648", "42 804", "56 448", "7573.5", "0 l 12 o 0 g 0 gr", "2 l 0 o 0 g 0 gr", "6 l 4 o 0 g 48 gr",
          "4 l 10 o 2 g 36 gr", "6 l 2 o 0 g 0 gr", "0 l 13 o 1 g $13\\tfrac{1}{2}$ gr", "heat of a guinea pig in ten hours"):
    printed(s)
fig, ax = plt.subplots(figsize=(9.2, 3.9))
for i, ((nm, _, _, txt), g_) in enumerate(zip(T378, GR)):
    y = len(T378) - i
    ax.barh(y, g_, color=TEAL if "guinea" not in nm else PINK, height=0.58)
    ax.text(g_ + 700, y, f"{g_:,.1f}".replace(".0", "").replace(",", " ") + " grains   (" + txt + ")", va="center", fontsize=8.6, color=INK)
ax.set_yticks([len(T378) - i for i in range(len(T378))]); ax.set_yticklabels([r[0] for r in T378], fontsize=8.8)
ax.set_xlim(0, 105000); ax.set_xlabel("ice melted, grains of the poids de marc (1 livre = 9216 grains)")
ax.tick_params(axis="y", length=0); ax.grid(axis="x", color=GRID, lw=0.5)
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "fig-ice-melted.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. five values: the five values of x, the heat of water at zero (7.181), (7.182), and the two ranges that a change of one fortieth gives.
g0, m_, n_, a_ = 1.52995, 9 / 25, 16 / 25, 1.0
b0, c0 = 0.21689, 0.439116


def xlime(b, c, g=g0):
    return 60 * g / (m_ * (a_ - c) + n_ * (b - c))


near(xlime(b0, c0), 1537.803, 5e-4, "1537.803")
check(abs(xlime(b0, c0) - 1537.8) < 0.05, "printed 1537.8")
lime_rng = [xlime(b0 * (1 + s1 / 40), c0 * (1 + s2 / 40)) for s1, s2 in itertools.product((-1, 1), (-1, 1))]
near(min(lime_rng), 1238, 0.5, "lime low 1238"); near(max(lime_rng), 2029, 0.5, "lime high 2029")
x600 = 60 / (1 - 0.9)
near(x600, 600, 1e-9, "x = 600")
kir = [60 / (1 - 0.9 * (1 + s / 40)) for s in (-1, 1)]
near(min(kir), 489.8, 0.05, "Kirwan low 489.8"); near(max(kir), 774, 0.5, "Kirwan high 774")
near(3241.9 / 600, 5.40, 5e-3, "ratio 5.40")
for s in ("1537.8", "3241.9", "1169.1", "600", "1889", "0.01783", "1238 to 2029", "490 to 774", "489.8", "5.40", "valeur physiquement impossible", "au moins 600"):
    printed(s)
fig, ax = plt.subplots(figsize=(9.2, 3.9))
rows = [("lime and water, 9 to 16", 1537.8, TEAL, (min(lime_rng), max(lime_rng))), ("oil of vitriol and water, 4 to 3", 3241.9, TEAL, None),
        ("the same oil and water, 4 to 5", 1169.1, TEAL, None), ("freezing of water at zero, 0.9 for ice (Kirwan)", 600.0, ORANGE, (min(kir), max(kir)))]
for i, (nm, v, col, rng) in enumerate(rows):
    y = 5 - i
    if rng:
        ax.plot(list(rng), [y, y], color=col, lw=7, alpha=0.30, solid_capstyle="butt")
    ax.plot(v, y, "o", ms=9, color=col, mec=BG)
    ax.text(v + 70, y + 0.2, f"{v:g}", fontsize=9, color=INK)
ax.text(700, 1, "x = 1889 / (−0.01783): \"valeur physiquement impossible\"", fontsize=8.8, color=PINK, va="center")
ax.axvline(600, color=PINK, lw=1.0, ls="--")
ax.text(2000, 4.0, "dashed line: the memoir's \"au moins 600\"", color=PINK, fontsize=8.6, va="center")
ax.set_yticks([5 - i for i in range(4)] + [1]); ax.set_yticklabels([r[0] for r in rows] + ["nitrous acid and quicklime"], fontsize=8.8)
ax.set_ylim(0, 5.7); ax.set_xlim(0, 3600); ax.set_xlabel("x in degrees, as printed; band: a change of one fortieth in the specific heats (this book)", fontsize=10)
ax.tick_params(axis="y", length=0); ax.grid(axis="x", color=GRID, lw=0.5)
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "fig-five-values.svg")

print("figures.py PASS; asserts", N_ASSERT)
