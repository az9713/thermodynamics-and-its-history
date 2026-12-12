"""Make the drawn figures of chapter 8 as SVG files in ch08/fig/fig-*.svg (dark page palette, as code/ch06/figures.py).
Usage: python -X utf8 code/ch08/figures.py      (PREVIEW=<folder> also writes PNG copies for a visual check)
Every number drawn here is a number printed in ch08/chapter08.md (the string CHAP below is its text without the comments and
without the figure blocks). Each one is recomputed here and asserted against the printed value, and the printed string itself is
asserted to stand in the chapter (function `printed`).
Where a check file of the chapter holds the data, it is imported and its own checks run on import: ep82_numbers.py (the bounds
of the heat count). The other tables are typed here from the chapter text and recomputed.
The figures say in their captions that they are drawn by this book (see ch08/FIGURES.md).
"""
import contextlib, importlib.util, io, itertools, os, pathlib, re
from datetime import date
from fractions import Fraction as F
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch08" / "fig"
OUT.mkdir(exist_ok=True)
_t = (ROOT / "ch08" / "chapter08.md").read_text(encoding="utf-8")
_t = re.sub(r"<figure id=.*?</figure>", "", _t, flags=re.S)
CHAP = re.sub(r"<!--.*?-->", "", _t, flags=re.S)
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK, BLUE = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6", "#60a5fa"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch08"})   # fixed ids: a rerun with no change rewrites no byte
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
def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "code" / "ch08" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod

# ---------------------------------------------------------------------------------------------------------
# Fig. timeline: dated events 1794 to 1849. Each event carries a string that must stand in the chapter and the weekday that the chapter prints.
EV = [  # (date, label, colour, string printed in the chapter, weekday printed with it or None)
 (date(1794, 5, 8), "8 May 1794: execution of Lavoisier (§8.1)", PINK, "8 May 1794", "Thursday"),
 (date(1796, 7, 12), "12 Jul 1796: Rumford offers the Royal Society 1,000 pounds of stock (§8.1)", ORANGE, "12 July 1796", "Tuesday"),
 (date(1797, 5, 4), "4 May 1797: paper on fired gunpowder read; \"I dare not take upon me to decide\" (§8.1)", ORANGE, "4 May 1797", "Thursday"),
 (date(1798, 1, 25), "25 Jan 1798: paper on the heat of friction read (§8.2, §8.3)", ORANGE, "25 January 1798", "Thursday"),
 (date(1799, 3, 7), "7 Mar 1799: proprietors of the Royal Institution meet (§8.6)", TEAL, "7 March 1799", "Thursday"),
 (date(1799, 5, 2), "2 May 1799: paper on the weight of heat read (§8.4)", ORANGE, "2 May 1799", "Thursday"),
 (date(1801, 2, 16), "16 Feb 1801: the managers engage Davy (§8.6)", TEAL, "16 February 1801", "Monday"),
 (date(1801, 4, 25), "25 Apr 1801: first lecture of Davy (§8.6)", TEAL, "25 April 1801", "Saturday"),
 (date(1802, 5, 9), "9 May 1802: Rumford leaves England (§8.6)", ORANGE, "9 May 1802", "Sunday"),
 (date(1802, 11, 11), "11 Nov 1802: first award of the medals (§8.1)", ORANGE, "11 Nov. 1802", "Thursday"),
 (date(1803, 3, 11), "11 Mar 1803: register of the cooling brass vessel (§8.7)", ORANGE, "11 March 1803", "Friday"),
 (date(1804, 2, 2), "2 Feb 1804: the long paper read at the Royal Society (§8.7)", ORANGE, "2 February 1804", "Thursday"),
 (date(1805, 10, 24), "24 Oct 1805: marriage, by the letter of Rumford (§8.8)", PINK, "24 October 1805", "Thursday"),
 (date(1809, 6, 30), "30 Jun 1809: separation, told by one source (§8.8)", PINK, "30 June 1809", None),
 (date(1814, 8, 21), "21 Aug 1814: death of Rumford at Auteuil (§8.8)", ORANGE, "21 August 1814", "Sunday"),
 (date(1849, 6, 21), "21 Jun 1849: paper of Joule read; 1034 foot-pounds (§8.9)", VIOLET, "21 June 1849", "Thursday"),
]
for e in EV:
    printed(e[3])
    if e[4]:
        check(e[0].strftime("%A") == e[4], f"weekday of {e[3]}")
        printed(e[4])
check(len(EV) == 16 and EV[0][0].year == 1794 and EV[-1][0].year == 1849, "16 events, 1794 to 1849")
check([e[0] for e in EV] == sorted(e[0] for e in EV), "events in date order")
D = {e[3]: e[0] for e in EV}
for (a, b, n) in (("8 May 1794", "12 July 1796", 796), ("12 July 1796", "4 May 1797", 296), ("4 May 1797", "25 January 1798", 266),
                  ("25 January 1798", "2 May 1799", 462), ("16 February 1801", "9 May 1802", 447), ("24 October 1805", "30 June 1809", 1345)):
    check((D[b] - D[a]).days == n, f"{a} to {b}: {n} days")
    printed(f"{n} days")
printed("£1,000 of stock")
printed("I dare not take upon me to decide")
def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / 365.25
fig, ax = plt.subplots(figsize=(10.4, 7.6))
n = len(EV)
for i, (d0, lab, col, _, _) in enumerate(EV):
    y = n - i
    x0 = yr(d0)
    ax.plot(x0, y, "o", ms=7, color=col, mec=BG, mew=1.5, zorder=3)
    ax.plot([x0, x0], [0.4, y], color=GRID, lw=0.5, zorder=1)
    if x0 < 1820:
        ax.text(x0 + 0.5, y, lab, va="center", fontsize=8.8, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
    else:
        ax.text(x0 - 0.5, y, lab, va="center", ha="right", fontsize=8.8, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
ax.axhline(0.4, color=GRID, lw=1.5)
for t in range(1795, 1850, 5):
    ax.text(t, 0.05, str(t), ha="center", va="top", fontsize=10, color=MUTED)
    ax.plot([t, t], [0.4, 0.25], color=GRID, lw=1)
ax.set_xlim(1792.0, 1851.0); ax.set_ylim(-0.6, n + 2.0); ax.axis("off")
for k, (lab, col) in enumerate([("Rumford", ORANGE), ("Royal Institution and Davy", TEAL), ("Lavoisier and Marie-Anne", PINK), ("Joule", VIOLET)]):
    ax.text(1792.5 + 14.0 * k, n + 1.5, "● " + lab, color=col, fontsize=9.6)
save(fig, "fig-timeline.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. heat count: the three rows of the table of p. 93 as printed and as computed from the printed data, with the data range of the total (8.37).
e82 = load("ep82_numbers")
PR = [("water of the box", F("15.2"), ORANGE), ("cylinder", F("10.37"), TEAL), ("iron of the bar", F("1.01"), VIOLET)]
CM = [F(75, 4) * 150 / 180, F("113.13") * F("0.11") * 150 / 180, F("1.21") * 150 / 180]
near(CM[0], 15.625, 1e-9, "15.625"); near(CM[1], 10.37025, 5e-6, "10.37025"); near(CM[2], 1.00833, 5e-6, "1.00833")
near(sum(v for _, v, _ in PR), 26.58, 1e-9, "26.58"); near(sum(CM), 27.0036, 5e-5, "27.0036")
near(F("15.625") + F("10.37") + F("1.01"), 27.005, 1e-9, "27.005")
lo, hi = float(e82.tot_lo), float(e82.tot_hi)
near(lo, 26.711, 5e-4, "26.711"); near(hi, 27.298, 5e-4, "27.298")
near(float(e82.r1l), 15.417, 5e-4, "15.417"); near(float(e82.r1h), 15.834, 5e-4, "15.834")
near(lo - 26.58, 0.131, 5e-4, "0.131 below the lowest corner")
for s in ("15.2", "10.37", "1.01", "26.58", "15.625", "27.005", "10.37025", "1.00833", "27.0036", "26.711", "27.298", "15.417 to 15.834", "0.131"):
    printed(s)
fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.0, 3.6), gridspec_kw={"width_ratios": [1.5, 1]})
for y, vals in ((2, [v for _, v, _ in PR]), (1, CM)):
    left = 0.0
    for (nm, _, c), v in zip(PR, vals):
        v = float(v)
        ax.barh(y, v, left=left, height=0.5, color=c, edgecolor=BG)
        txt = (f"{nm} {v:g}" if y == 2 else f"{nm} {v:.5g}") if v > 5 else ""
        ax.text(left + v / 2, y, txt, ha="center", va="center", fontsize=8.4, color=BG)
        left += v
    ax.text(left + 0.4, y, f"total {left:.6g}" if y == 1 else f"total {left:g}", va="center", fontsize=9, color=INK)
ax.text(26.58 - 0.5, 2.34, "iron 1.01", fontsize=7.8, color=VIOLET, ha="center", va="bottom")
ax.text(27.0036 - 0.5, 0.66, "iron 1.00833", fontsize=7.8, color=VIOLET, ha="center", va="top")
ax.set_yticks([2, 1]); ax.set_yticklabels(["printed rows\n(p. 93)", "computed from\nthe printed data"], fontsize=9)
ax.set_xlim(0, 33); ax.set_ylim(0.3, 2.7); ax.set_xlabel("pounds of ice-cold water heated through 180 degrees")
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.tick_params(axis="y", length=0); ax.grid(axis="x", color=GRID, lw=0.5)
ax2.axvspan(lo, hi, color=BLUE, alpha=0.22, lw=0)
for x_, y_, c, t_, ha_ in ((26.58, 2, ORANGE, "printed total\n26.58", "right"), (27.0036, 1, TEAL, "rows in full\n27.0036", "left"), (27.005, 1.5, TEAL, "15.625 + 10.37 + 1.01\n= 27.005", "left")):
    ax2.plot(x_, y_, "o", color=c, ms=9, mec=BG, zorder=3)
    ax2.text(x_ + (-0.04 if ha_ == "right" else 0.04), y_, t_, ha=ha_, va="center", fontsize=8.2, color=c)
ax2.text((lo + hi) / 2, 2.55, "range from the printed data\n26.711 to 27.298", ha="center", va="top", fontsize=8.2, color=BLUE)
ax2.set_xlim(26.3, 27.6); ax2.set_ylim(0.4, 2.7); ax2.set_yticks([]); ax2.set_xlabel("total, pounds (enlarged)")
for s in ("left", "top", "right"):
    ax2.spines[s].set_visible(False)
ax2.grid(axis="x", color=GRID, lw=0.5)
save(fig, "fig-heatcount.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. water: the readings of the water in the box in Experiment 3, p. 92, and the rate of rise in each interval (8.36), (8.104).
TM = [0, 60, 90, 120, 140, 150]
TP = [60, 107, 142, 178, 200, 210]
RATE = [F(b - a, tb - ta) for (a, b, ta, tb) in zip(TP[:-1], TP[1:], TM[:-1], TM[1:])]
for r, s in zip(RATE, ("0.7833", "1.1667", "1.2", "1.1", "1.0")):
    near(r, float(s), 5e-5, "rate " + s)
printed("0.7833, 1.1667, 1.2, 1.1 and 1.0 degrees a minute")
for s in ("107 after 1 hour", "142 after 1 hour 30 minutes", "178 after 2 hours", "200 after 2 hours 20 minutes", "ACTUALLY BOILED", "210 for the boiling point at Munich"):
    printed(s)
near((210 - 60) / 150, 1.0, 1e-12, "mean 1.0 a minute")
fig, ax = plt.subplots(figsize=(8.4, 4.4))
ax.plot([0, 150], [60, 210], color=GRID, lw=1.2, ls="--", label="a steady rise of 1.0 degree a minute")
cols = [TEAL, ORANGE, ORANGE, ORANGE, PINK]
for k in range(5):
    ax.plot(TM[k:k + 2], TP[k:k + 2], color=cols[k], lw=2.4)
    ax.text((TM[k] + TM[k + 1]) / 2 + 2, (TP[k] + TP[k + 1]) / 2 - 11, f"{('0.7833', '1.1667', '1.2', '1.1', '1.0')[k]}\na minute", fontsize=8.2, color=cols[k], ha="left", va="top")
ax.plot(TM, TP, "o", color=INK, ms=6, mec=BG)
for t, p in zip(TM, TP):
    ax.text(t - 1.5, p + 4, str(p), fontsize=8.8, ha="right", va="bottom", color=INK)
ax.text(30, 218, "the water boiled at 2 h 30 min (210)", fontsize=8.6, color=PINK, ha="left", va="bottom")
ax.set_xlabel("minutes from the start"); ax.set_ylabel("temperature of the water, degrees F")
ax.set_xlim(-6, 158); ax.set_ylim(50, 235); ax.set_xticks([0, 30, 60, 90, 120, 150]); ax.grid(color=GRID, lw=0.5); plain(ax)
ax.legend(frameon=False, fontsize=8.6, loc="lower right")
save(fig, "fig-water.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. weights: the gains of Fordyce and Rumford and the limits of Rumford, as parts in a million of the weight (8.140), (8.142), (8.143).
G = [("Fordyce 1785, the retained gain, 1/34763", 34763, ORANGE), ("Fordyce 1785, the nominal 1/16 grain, 1/34415.5", 34415.5, ORANGE),
     ("Rumford 1787, first run, 1/35904", 35904, ORANGE)]
L = [("limit of 1799, 1/700000", 700000, TEAL), ("limit of 1799, one millionth", 1000000, TEAL)]
for s in ("1/34763", "1/34415.5", "1/35904", "1/700000", "one millionth"):
    printed(s)
near(F(1, 16) - F(1, 1600), 0.061875, 1e-9, "0.061875"); near(2150.96875 / 0.061875, 34763, 1.0, "1/34763")
near(2150.96875 / (1 / 16), 34415.5, 0.05, "1/34415.5"); near(4811.23 / 0.134003, 35904, 1.0, "1/35904")
printed("0.061875"); printed("0.134003")
near(1e6 / 700000, 1.4286, 5e-5, "ratio of the limits 1.4286"); printed("1.4286")
# the first-run gain over each limit, on its own base of 4811.23 grains (the table of (8.143))
near(0.134003 / (4811.23 / 700000), 19.50, 5e-3, "19.50"); near(0.134003 / (4811.23 / 1e6), 27.85, 5e-3, "27.85")
near(0.134003 / (4012.46 / 700000), 23.38, 5e-3, "23.38"); near(0.134003 / (4012.46 / 1e6), 33.40, 5e-3, "33.40")
printed("19.50 and 27.85"); printed("23.38 and 33.40"); printed("19.5 to 33.4")
fig, ax = plt.subplots(figsize=(9.2, 3.8))
rows = G + L
for i, (nm, d, c) in enumerate(rows):
    y = len(rows) - i
    v = 1e6 / d
    ax.barh(y, v, color=c, height=0.55)
    ax.text(v * 1.18, y, f"{v:.2f} in a million" if v > 5 else f"{v:.5g} in a million", va="center", fontsize=8.8, color=INK)
ax.set_xscale("log"); ax.set_xlim(0.5, 130); ax.set_ylim(0.3, len(rows) + 0.7)
ax.set_yticks([len(rows) - i for i in range(len(rows))]); ax.set_yticklabels([r[0] for r in rows], fontsize=8.6); ax.tick_params(axis="y", length=0)
ax.set_xlabel("change of weight as parts in a million of the weight (logarithmic scale)")
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.5)
save(fig, "fig-weights.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. coverings: times of cooling through the standard interval in the series of 1803 (8.261), (8.264).
CV = [("No. 2, one layer of Irish linen on the sides", F(73, 2), F(55), TEAL, "36 1/2"),
      ("spirit varnish, 1 coating", F(42), F(111, 2), ORANGE, "42 minutes against 55 1/2"),
      ("spirit varnish, 2 coatings", F(143, 4), F(221, 4), ORANGE, "35 3/4 against 55 1/4"),
      ("spirit varnish, 4 coatings", F(121, 4), F(111, 2), ORANGE, "30 1/4 against 55 1/2"),
      ("spirit varnish, 8 coatings", F(137, 4), F(55), ORANGE, "34 1/4 against 55"),
      ("blackened over a wax candle, No. 11", F(289, 8), F(447, 8), PINK, "36 1/8")]
for _, _, _, _, s in CV:
    printed(s)
printed("55 7/8"); printed("0.757, 0.647, 0.545 and 0.623"); printed("0.646"); printed("1.5068")
for (nm, t, t0, c, s), q in zip(CV[1:5], (0.757, 0.647, 0.545, 0.623)):
    near(float(t / t0), q, 5e-4, "quotient " + nm)
near(float(CV[5][1] / CV[5][2]), 0.646, 1e-3, "0.646 (the print is the truncation of 0.6465)"); near(float(F(55) / F(73, 2)), 1.5068, 5e-5, "1.5068")
check(F(73, 2) == F("36.5") and F(55) - F(73, 2) == F("18.5"), "36 1/2 against 55")
fig, ax = plt.subplots(figsize=(9.2, 4.3))
for i, (nm, t, t0, c, _) in enumerate(CV):
    y = len(CV) - i
    ax.barh(y, float(t), color=c, height=0.5)
    ax.plot([float(t0)], [y], "D", color=INK, ms=6, mec=BG)
    ax.text(float(t) - 0.8, y, f"{float(t):g}", ha="right", va="center", fontsize=9, color=BG)
    ax.text(float(t0) + 1.2, y, f"naked {float(t0):g}", va="center", fontsize=8.4, color=MUTED)
    ax.text(-0.6, y, nm, va="center", ha="right", fontsize=8.8, color=INK)
ax.set_xlim(0, 70); ax.set_ylim(0.4, len(CV) + 0.6); ax.set_yticks([]); ax.set_xlabel("minutes to cool through the standard interval (diamond: the naked instrument in the same series)")
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.5)
save(fig, "fig-coverings.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. engagement: the dated acts of the engagement of Davy (the table of (8.230)) and the income of the Royal Institution (8.233).
AC = [(date(1801, 1, 5), "Rumford calls on Underwood", "Monday"), (date(1801, 1, 31), "Davy to his mother", "Saturday"),
      (date(1801, 2, 16), "managers' minute; letter to Davy", "Monday"), (date(1801, 3, 8), "Davy to Davies Gilbert", "Sunday"),
      (date(1801, 3, 11), "Davy arrives", "Wednesday"), (date(1801, 3, 16), "Rumford reports the arrival", "Monday"),
      (date(1801, 4, 25), "first lecture", "Saturday")]
GAPS = [26, 16, 20, 3, 5, 40]
for (d0, _, wd), (d1, _, _) in zip(AC[:-1], AC[1:]):
    pass
for k in range(1, len(AC)):
    check((AC[k][0] - AC[k - 1][0]).days == GAPS[k - 1], f"gap {k}")
for d0, _, wd in AC:
    check(d0.strftime("%A") == wd, "weekday " + str(d0)); printed(wd)
check((AC[2][0] - AC[0][0]).days == 42, "42 days"); printed("42 days"); check((AC[6][0] - AC[4][0]).days == 45, "45 days"); printed("45 days")
for s in ("5 Jan. 1801", "31 Jan. 1801", "16 Feb. 1801", "8 March 1801", "11 March 1801", "16 March 1801", "25 April 1801"):
    printed(s)
INC = [(1799, 6379), (1800, 11047), (1801, 3474), (1802, 2999)]
for s in ("6,379l.", "11,047l.", "3,474l.", "2,999l.", "6379 + 11047 + 3474 + 2999 = 23{,}899", "73.2 per cent", "68.6 per cent", "13.7 per cent", "27.1 per cent"):
    printed(s)
check(sum(v for _, v in INC) == 23899, "23,899")
near((11047 - 6379) / 6379 * 100, 73.2, 5e-2, "73.2"); near((3474 - 11047) / 11047 * 100, -68.6, 5e-2, "-68.6")
near((2999 - 3474) / 3474 * 100, -13.7, 5e-2, "-13.7"); near(2999 / 11047 * 100, 27.1, 5e-2, "27.1")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.2), gridspec_kw={"width_ratios": [1.7, 1]})
x0 = AC[0][0]
for i, (d0, lab, wd) in enumerate(AC):
    x = (d0 - x0).days
    y = len(AC) - i
    ax1.plot(x, y, "o", color=TEAL if i not in (2, 4, 6) else ORANGE, ms=8, mec=BG, zorder=3)
    ax1.plot([x, x], [0.4, y], color=GRID, lw=0.5, zorder=1)
    ax1.text(x + 2.5, y, f"{d0.day} {d0.strftime('%b')} 1801, {wd}: {lab}" + (f"  (+{GAPS[i - 1]} days)" if i else ""), fontsize=8.2, va="center", color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
ax1.axhline(0.4, color=GRID, lw=1.2)
for d_, t_ in ((0, "5 Jan"), (31, "5 Feb"), (59, "5 Mar"), (90, "5 Apr")):
    ax1.text(d_, 0.1, t_, ha="center", va="top", fontsize=8.4, color=MUTED); ax1.plot([d_, d_], [0.4, 0.25], color=GRID, lw=1)
check((date(1801, 2, 5) - x0).days == 31 and (date(1801, 3, 5) - x0).days == 59 and (date(1801, 4, 5) - x0).days == 90, "axis ticks")
ax1.set_xlim(-6, 250); ax1.set_ylim(-0.6, len(AC) + 0.8); ax1.axis("off")
ax1.set_title("1801: the dated acts of the engagement (days since the row above)", fontsize=9.4, color=INK, loc="left")
ax2.bar([str(y) for y, _ in INC], [v for _, v in INC], color=[TEAL, TEAL, ORANGE, ORANGE], width=0.6)
for k, (y, v) in enumerate(INC):
    ax2.text(k, v + 200, f"{v:,}", ha="center", fontsize=8.8, color=INK)
for k, s in ((1, "+73.2 per cent"), (2, "−68.6 per cent"), (3, "−13.7 per cent")):
    ax2.text(k, 450, s, ha="center", fontsize=7.8, color=BG, rotation=90, va="bottom")
ax2.set_ylim(0, 12800); ax2.set_ylabel("income, pounds"); ax2.grid(axis="y", color=GRID, lw=0.5); plain(ax2)
ax2.set_title("income of the Royal Institution (sum 23,899)", fontsize=9.4, color=INK, loc="left")
save(fig, "fig-engagement.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. joule: the quotient of Joule, 1034, and the lines of the table of (8.362), with the bound of (8.365) and the two values of Joule.
def KJ(W, T, deg, xi):
    return W * T / (deg * xi)
near(KJ(33000, 150, 180, 26.58), 1034.6125, 5e-5, "1034.6125")
SENS = [("Joule's inputs: 33,000, 150 minutes, 26.58", KJ(33000, 150, 180, 26.58), 1034.61, TEAL),
        ("total 27.00", KJ(33000, 150, 180, 27.00), 1018.52, ORANGE),
        ("total 27.005", KJ(33000, 150, 180, 27.005), 1018.33, ORANGE),
        ("two horses at 33,000 each", KJ(66000, 150, 180, 26.58), 2069.22, VIOLET),
        ("a horse at 26,400 (Watt to Boulton, 1784)", KJ(26400, 150, 180, 26.58), 827.69, PINK)]
for nm, v, p, _ in SENS:
    near(v, p, 5e-3, nm); printed(f"{p:.2f}")
lowK = KJ(32999.5, 149.5, 180.5, 26.64); highK = KJ(33000.5, 150.5, 179.5, 26.52)
near(lowK, 1025.98, 5e-3, "1025.98"); near(highK, 1043.32, 5e-3, "1043.32"); near((highK - lowK) / 2, 8.67, 5e-3, "8.67")
printed("1025.98 \\le K_J \\le 1043.32")
near(1034.6125 / 772, 1.3402, 5e-5, "1.3402"); near(1034.6125 / 838, 1.2346, 5e-5, "1.2346")
printed("1.3402 times that value"); printed("1.2346 times that value"); printed("772"); printed("838")
fig, ax = plt.subplots(figsize=(9.0, 4.2))
ax.axvspan(lowK, highK, color=BLUE, alpha=0.30, lw=0)
for x_, nm, ha_ in ((772, "Joule's own value 772", "right"), (838, "his value 838 (p. 63)", "left")):
    ax.axvline(x_, color=MUTED, lw=1.2, ls="--")
    ax.text(x_ + (-10 if ha_ == "right" else 10), len(SENS) + 0.62, nm, fontsize=8.4, color=MUTED, ha=ha_, va="bottom")
for i, (nm, v, p, c) in enumerate(SENS):
    y = len(SENS) - i
    ax.barh(y, p, color=c, height=0.5, alpha=0.85)
    ax.text(p + 20, y, f"{p:.2f}", va="center", fontsize=9, color=INK)
    ax.text(10, y, nm, va="center", ha="left", fontsize=8.8, color=BG)
ax.text((lowK + highK) / 2, 0.45, "bound 1025.98 to 1043.32", fontsize=8.4, color=BLUE, ha="center", va="top")
ax.set_xlim(0, 2350); ax.set_ylim(0.1, len(SENS) + 1.15); ax.set_yticks([]); ax.set_xlabel("foot-pounds for one pound-degree of heat, $K_J$")
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.5)
save(fig, "fig-joule.svg")
print(f"figures written to {OUT}; {N_ASSERT} assertions")
print("PASS")
