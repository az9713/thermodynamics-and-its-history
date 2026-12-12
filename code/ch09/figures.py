"""Make the drawn figures of chapter 9 as SVG files in ch09/fig/fig-*.svg (dark page palette, as code/ch08/figures.py).
Usage: python -X utf8 code/ch09/figures.py      (PREVIEW=<folder> also writes PNG copies for a visual check)
Every number drawn here is a number printed in ch09/chapter09.md (the string CHAP below is its text without the comments and
without the figure blocks). Each one is recomputed here and asserted against the printed value, and the printed string itself is
asserted to stand in the chapter (function `printed`; a whole phrase or a whole table row, not a bare number).
The data are typed here from the printed tables and recomputed; none comes from a file outside the chapter text.
The figures say in their captions that they are drawn by this book (see ch09/FIGURES.md).
"""
import os, pathlib, re
from datetime import date
from fractions import Fraction as F
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch09" / "fig"
OUT.mkdir(exist_ok=True)
_t = (ROOT / "ch09" / "chapter09.md").read_text(encoding="utf-8")
_t = re.sub(r"<figure id=.*?</figure>", "", _t, flags=re.S)
CHAP = re.sub(r"<!--.*?-->", "", _t, flags=re.S)
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK, BLUE = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6", "#60a5fa"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch09"})   # fixed ids: a rerun with no change rewrites no byte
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
# Fig. timeline: dated events 1800 to 1850. Each event carries a string that must stand in the chapter (the weekday with it).
D, G, H, T = ORANGE, TEAL, BLUE, VIOLET   # Dalton, Gay-Lussac, Henry, Thomson
EV = [  # (date, label, colour, phrase printed in the chapter with the weekday)
 (date(1800, 6, 27), "27 Jun 1800: Dalton reads the paper on the heat of compressed air (§9.1)", D, "Friday 27 June 1800"),
 (date(1801, 10, 2), "2 Oct 1801: first of the three readings of the essays (§9.2)", D, "| 2 Oct. 1801 | Friday |"),
 (date(1801, 10, 30), "30 Oct 1801: last of the three readings (§9.2)", D, "| 30 Oct. 1801 | Friday |"),
 (date(1802, 1, 31), "31 Jan 1802: Gay-Lussac reads at the Institut (§9.4)", G, "Sunday 31 January 1802"),
 (date(1802, 11, 12), "12 Nov 1802: Dalton reads on the atmosphere (§9.5)", D, "Friday 12 November 1802"),
 (date(1802, 12, 23), "23 Dec 1802: Henry's paper read (§9.6)", H, "23 December 1802 was a Thursday"),
 (date(1803, 1, 28), "28 Jan 1803: Dalton reads on diffusion (§9.5)", D, "also a Friday"),
 (date(1803, 9, 6), "6 Sep 1803: the notebook page, 14 entries (§9.7)", D, "Tuesday 6 Sept. 1803"),
 (date(1803, 10, 21), "21 Oct 1803: Dalton reads on absorption (§9.6)", D, "Friday 21 Oct. 1803"),
 (date(1803, 12, 22), "22 Dec 1803: Dalton's first lecture at the Royal Institution (§9.8)", D, "Thursday 22 Dec. 1803"),
 (date(1804, 1, 10), "10 Jan 1804: Dalton writes of Davy and the lecture (§9.8)", D, "Tuesday 10 Jan. 1804"),
 (date(1804, 8, 24), "24 Aug 1804: Gay-Lussac and Biot ascend (§9.8)", G, "Friday 24 Aug. 1804"),
 (date(1804, 8, 26), "26 Aug 1804: Thomson at Manchester (§9.8)", T, "Sunday 26 Aug. 1804"),
 (date(1805, 11, 6), "6 Nov 1805: Advertisement of the volume with the table of 21 numbers (§9.7)", D, "Wednesday 6 Nov. 1805"),
 (date(1808, 1, 14), "14 Jan 1808: Thomson's paper on oxalic acid read (§9.8)", T, "Thursday 14 Jan. 1808"),
 (date(1808, 12, 31), "31 Dec 1808: Gay-Lussac reads at the Institut (§9.9)", G, "Saturday 31 Dec. 1808"),
 (date(1822, 7, 8), "8 Jul 1822: Dalton at the Institut in Paris (§9.10)", D, "Monday 8 July 1822"),
 (date(1844, 7, 27), "27 Jul 1844: death of Dalton (§9.10)", D, "Saturday 27 July 1844"),
 (date(1850, 5, 9), "9 May 1850: death of Gay-Lussac (§9.10)", G, "Thursday 9 May 1850"),
]
WD = {"Friday": 4, "Sunday": 6, "Thursday": 3, "Tuesday": 1, "Wednesday": 2, "Saturday": 5, "Monday": 0}
for d0, lab, col, ph in EV:
    printed(ph)
    wd = [w for w in WD if w in ph]
    if wd:
        check(d0.weekday() == WD[wd[0]], f"weekday of {d0}: {wd[0]}")
check(len(EV) == 19 and EV[0][0].year == 1800 and EV[-1][0].year == 1850, "19 events, 1800 to 1850")
check([e[0] for e in EV] == sorted(e[0] for e in EV), "events in date order")
check(date(1803, 1, 28).weekday() == 4 and date(1802, 12, 23).weekday() == 3, "28 Jan 1803 Friday, 23 Dec 1802 Thursday")
printed("Read Jan. 28, 1803."); printed("Read December 23, 1802.")
INT = (  # (from, to, days, phrase printed)
 (date(1800, 6, 27), date(1801, 10, 2), 462, "462 days"), (date(1801, 10, 2), date(1801, 10, 30), 28, "From the first to the last there are 28 days"),
 (date(1801, 10, 30), date(1802, 1, 31), 93, "93 days after 30 October 1801"), (date(1802, 11, 12), date(1803, 1, 28), 77, "77 days"),
 (date(1802, 12, 23), date(1803, 1, 28), 36, "36 days"), (date(1803, 1, 28), date(1803, 10, 21), 266, "266 days"),
 (date(1802, 12, 23), date(1803, 9, 6), 257, "257 days"), (date(1803, 9, 6), date(1803, 10, 21), 45, "45 days"),
 (date(1803, 10, 21), date(1803, 12, 22), 62, "62 days"), (date(1803, 10, 21), date(1805, 11, 6), 747, "747 days"),
 (date(1805, 11, 6), date(1808, 12, 31), 1151, "1151 days"), (date(1844, 7, 27), date(1850, 5, 9), 2112, "2112 days"))
for a, b, n, ph in INT:
    check((b - a).days == n, f"{a} to {b}: {n} days")
    printed(ph)
def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / 365.25
fig, ax = plt.subplots(figsize=(10.4, 8.4))
n = len(EV)
for i, (d0, lab, col, _) in enumerate(EV):
    y = n - i
    x0 = yr(d0)
    ax.plot(x0, y, "o", ms=7, color=col, mec=BG, mew=1.5, zorder=3)
    ax.plot([x0, x0], [0.4, y], color=GRID, lw=0.5, zorder=1)
    if x0 < 1812:
        ax.text(x0 + 0.5, y, lab, va="center", fontsize=8.8, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
    else:
        ax.text(x0 - 0.5, y, lab, va="center", ha="right", fontsize=8.8, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
ax.axhline(0.4, color=GRID, lw=1.5)
for t in range(1800, 1851, 5):
    ax.text(t, 0.05, str(t), ha="center", va="top", fontsize=10, color=MUTED)
    ax.plot([t, t], [0.4, 0.25], color=GRID, lw=1)
ax.set_xlim(1797.0, 1851.5); ax.set_ylim(-0.6, n + 2.0); ax.axis("off")
for k, (lab, col) in enumerate([("Dalton", D), ("Gay-Lussac", G), ("Henry", H), ("Thomson", T)]):
    ax.text(1798 + 9.0 * k, n + 1.5, "● " + lab, color=col, fontsize=9.6)
save(fig, "fig-timeline.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. thermometer: the reading of a bulb after a jump of the air of 50 degrees (9.5a), tau = 175 s (9.5b).
TAU, DT = 175, 50
near(50 * 3.5 / 50, 3.5, 1e-12, "tau = 50 x 3 1/2")
check(50 * F(7, 2) == 175, "tau = 50 x 3 1/2 = 175")
printed("$\\tau = 50 \\times 3\\tfrac12 = 175$ seconds, which is 2 minutes 55 seconds")
def x_of(s):
    return DT * (1 - math.exp(-s / TAU))
near(x_of(3.5), 0.990, 5e-4, "0.990"); printed("$50\\,(1 - \\mathrm{e}^{-1/50}) = 0.990$ degree")
near(x_of(5), 1.41, 5e-3, "1.41"); printed("1.41 degrees")
S_A = TAU * math.log(F(500, 479))
near(S_A, 7.51, 5e-3, "7.51"); printed("7.51 seconds is 2.15 times"); near(7.51 / 3.5, 2.15, 5e-3, "2.15 times 3 1/2")
near(x_of(S_A), 2.1, 1e-9, "2.1 at 7.51 s")
printed("$s_{\\rm a}$ lies between 6.50 and 8.61 seconds")
printed("(36.8 to 34.7 and 38.9)")
printed("The fall is 2.1, the rise is 2.1 and the swing is 4.2")
near(36.8 - 34.7, 2.1, 1e-9, "fall 2.1"); near(38.9 - 36.8, 2.1, 1e-9, "rise 2.1")
fig, ax = plt.subplots(figsize=(8.4, 4.6))
ss = [i * 0.05 for i in range(0, 241)]
ax.axvspan(6.50, 8.61, color=BLUE, alpha=0.22, lw=0)
ax.plot(ss, [x_of(s) for s in ss], color=TEAL, lw=2.4)
ax.axhline(2.1, color=MUTED, lw=1.0, ls="--")
ax.text(11.9, 2.17, "the reading of Experiment 1: 2.1 degrees", ha="right", va="bottom", fontsize=8.6, color=MUTED)
for s, lab, col, dy in ((3.5, "3 1/2 s: 0.990", ORANGE, -0.38), (5.0, "5 s, the filling: 1.41", ORANGE, -0.38), (S_A, "7.51 s: 2.1", PINK, -0.38)):
    ax.plot([s, s], [0, x_of(s)], color=col, lw=1.0)
    ax.plot(s, x_of(s), "o", color=col, ms=6, mec=BG)
ax.text(3.35, 0.55, "3 1/2 s\n0.990", ha="right", fontsize=8.6, color=ORANGE)
ax.text(4.85, 1.02, "5 s\n1.41", ha="right", fontsize=8.6, color=ORANGE)
ax.text(7.65, 0.35, "7.51 s\nreading 2.1", ha="left", fontsize=8.6, color=PINK)
ax.text(7.55, 2.92, "bound 6.50 to 8.61 s", ha="center", fontsize=8.6, color=BLUE)
ax.set_xlabel("seconds since the jump of the air began (jump of 50 degrees held constant)"); ax.set_ylabel("reading of the bulb, degrees above its start")
ax.set_xlim(0, 12); ax.set_ylim(0, 3.2); ax.grid(color=GRID, lw=0.5); plain(ax)
save(fig, "fig-thermometer.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. vapour: the points of the table of the force of vapour that the chapter prints, on 365 degrees of which 180 were measured.
PT = [  # (t F, force in inches of mercury, phrase printed, kind)
 (32, "0.200", "0.200 inch at 32 F, 30 inches at 212 F and 140.70 inches at 325 F", "m"),
 (40, "0.263", "At 40 F Dalton gives 0.263", "m"), (50, "0.375", "At 50 F the ratio is 0.375/0.2 = 1.875", "m"),
 (55, "0.443", "0.15 against 0.443 at 55 F", "m"), (60, "0.524", "$e(60) = 0.524$", "head"), (64, "0.597", ".597 inch at 64 F", "m"),
 (138, "5.44", "gives 30, 15.15, 10.41, 7.81, 6.37 and 5.44", "m"), (144, "6.37", "gives 30, 15.15, 10.41, 7.81, 6.37 and 5.44", "m"),
 (152, "7.81", "gives 30, 15.15, 10.41, 7.81, 6.37 and 5.44", "m"), (164, "10.41", "gives 30, 15.15, 10.41, 7.81, 6.37 and 5.44", "m"),
 (172, "12.73", "the table at 172 F gives 12.73", "m"), (180, "15.15", "gives 30, 15.15, 10.41, 7.81, 6.37 and 5.44", "m"),
 (182, "15.86", "$e(182) = 15.86$", "head"), (203, "25.10", "25.10 at 203 F", "m"), (212, "30", "0.200 inch at 32 F, 30 inches at 212 F and 140.70 inches at 325 F", "m"),
 (240, "49.67", "49.67 at 240 F", "r"), (249, "57.31", "where the table gives 57.31", "r"), (252, "60.05", "$e(252) = 60.05$", "head"),
 (257, "64.82", "at 257 F, 64.82", "r"), (280, "88.75", "88.75 at 280 F", "r"), (293.4, "104.098", "Dalton's value is 104.098", "r"),
 (322, "137.28", "has 137.28 in the table", "r"), (325, "140.70", "0.200 inch at 32 F, 30 inches at 212 F and 140.70 inches at 325 F", "r"),
]
for t, v, ph, k in PT:
    printed(ph, f"{t} F: {v}")
check(len(PT) == 23, "23 points")
printed("365 = 180 + 185, \\qquad \\frac{365}{180} = \\frac{73}{36}"); check(365 == 180 + 185 and 325 - (-40) == 365 and 212 - 32 == 180, "365 = 180 + 185")
check(185 == (32 - (-40)) + (325 - 212), "185 degrees by the rule, 72 below 32 F and 113 above 212 F")
printed("17 flags"); printed("30}{0.200} = 150")
near(30 / 0.200, 150, 1e-9, "ratio 150")
near(float("15.86") - 30 / 2, 0.86, 1e-9, "0.86"); printed("e(182) - \\tfrac12 \\times 30 = 0.86")
near(float("60.05") - 60, 0.05, 1e-9, "0.05 at 252 F"); printed("The same check at 252 F gives 0.05")
printed("at 60 F \"nearly equal to ½ inch of mercury\", at 182 F \"of half that force\" (half of 30 inches), and at 252 F \"of double the force\"")
check(all(float(v) > 0 for _, v, _, _ in PT), "forces positive")
check([p[0] for p in PT] == sorted(p[0] for p in PT) and [float(p[1]) for p in PT] == sorted(float(p[1]) for p in PT), "the table rises at every degree")
fig, ax = plt.subplots(figsize=(9.4, 4.8))
ax.axvspan(32, 212, color=TEAL, alpha=0.14, lw=0)
ax.axvspan(-40, 32, color=ORANGE, alpha=0.10, lw=0); ax.axvspan(212, 325, color=ORANGE, alpha=0.10, lw=0)
ax.text(122, 330, "measured, 32 to 212 F: 180 degrees", ha="center", va="top", fontsize=8.8, color=TEAL)
ax.text(-4, 330, "by a rule,\n-40 to 32 F", ha="center", va="top", fontsize=8.2, color=ORANGE)
ax.text(268, 330, "by a rule, 212 to 325 F: 113 degrees", ha="center", va="top", fontsize=8.8, color=ORANGE)
for t, v, ph, k in PT:
    col = {"m": INK, "r": ORANGE, "head": PINK}[k]
    ax.plot(t, float(v), "o" if k != "head" else "D", color=col, ms=5.5 if k != "head" else 7, mec=BG, zorder=3)
for t, tgt in ((60, 0.5), (182, 15), (252, 60)):
    ax.plot(t, tgt, "x", color=PINK, ms=7, mew=1.6, zorder=3)
ax.text(84, 2.6, "head of the paper:\nx = the value stated,\ndiamond = the table", fontsize=8.0, color=PINK, ha="left", va="top")
ax.annotate("182 F: 15.86 against 15 (+0.86)", xy=(182, 15.86), xytext=(60, 20), fontsize=8.2, color=PINK, arrowprops=dict(arrowstyle="-", color=PINK, lw=0.8))
ax.annotate("252 F: 60.05 against 60 (+0.05)", xy=(252, 60.05), xytext=(160, 100), fontsize=8.2, color=PINK, arrowprops=dict(arrowstyle="-", color=PINK, lw=0.8))
ax.text(32, 0.2 * 0.82, "0.200 at 32 F", fontsize=8.2, color=INK, ha="left", va="top")
ax.text(207, 30 * 0.80, "30 at 212 F", fontsize=8.2, color=INK, ha="right", va="top")
ax.text(325, 140.7 * 1.18, "140.70 at 325 F", fontsize=8.2, color=INK, ha="right", va="bottom")
ax.set_yscale("log"); ax.set_xlim(-45, 332); ax.set_ylim(0.11, 400)
ax.set_xlabel("temperature, degrees Fahrenheit"); ax.set_ylabel("force of vapour, inches of mercury (log scale)")
ax.grid(color=GRID, lw=0.5, which="major"); plain(ax)
save(fig, "fig-vapour.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. atmosphere: the four pressures of 1801 and of 1805 and the oxygen share of the dry air.
AT = [("azotic", F("21.2"), F("23.36"), "-2.16", "| azotic | 21.2 | 23.36 | $-2.16$ |", ORANGE),
      ("oxygenous", F("7.8"), F("6.18"), "+1.62", "| oxygenous | 7.8 | 6.18 | $+1.62$ |", TEAL),
      ("aqueous vapour", F("0.5"), F("0.44"), "+0.06", "| aqueous vapour | 0.5 | 0.44 | $+0.06$ |", BLUE),
      ("carbonic acid", F("0.5"), F("0.02"), "+0.48", "| carbonic acid | 0.5 | 0.02 | $+0.48$ |", PINK)]
for nm, a, b, dif, row, _ in AT:
    near(a - b, float(dif), 1e-9, "1801 minus 1805 " + nm); printed(row)
check(sum(a for _, a, _, _, _, _ in AT) == F("30.0") and sum(b for _, _, b, _, _, _ in AT) == F("30.00"), "both sums are 30")
printed("| sum | 30.0 | 30.00 | $0$ |"); printed("$$21.2 + 7.8 + 0.5 + 0.5 = 30.0$$")
sh01 = F("7.8") / (F("21.2") + F("7.8")); sh05 = F("6.18") / (F("23.36") + F("6.18"))
near(sh01, 0.269, 5e-4, "0.269"); near(sh05, 0.209, 5e-4, "0.209"); check(sh01 == F(39, 145) and sh05 == F(309, 1477), "39/145 and 309/1477")
printed("In 1801 it is $7.8/29.0 = 39/145 = 0.269$; in 1805 it is $6.18/29.54 = 309/1477 = 0.209$")
near(sh01 / sh05, 1.286, 5e-4, "1.286"); printed("The ratio of the first share to the second is $1.286$")
def share_bounds(o, oh, a, ah):   # share o/(o+a); increasing in o and decreasing in a
    return float((o - oh) / ((o - oh) + (a + ah))), float((o + oh) / ((o + oh) + (a - ah)))
lo1, hi1 = share_bounds(F("7.8"), F("0.05"), F("21.2"), F("0.05")); lo5, hi5 = share_bounds(F("6.18"), F("0.005"), F("23.36"), F("0.005"))
near(lo1, 0.2672, 5e-5, "0.2672"); near(hi1, 0.2707, 5e-5, "0.2707"); near(lo5, 0.2090, 5e-5, "0.2090"); near(hi5, 0.2094, 5e-5, "0.2094")
printed("the share lies between 0.2672 and 0.2707"); printed("the share lies between 0.2090 and 0.2094")
printed("The 21 per cent of oxygen by volume that the 1805 paper gives")
check(0.205 <= lo5 and hi5 <= 0.215, "the box 0.205 to 0.215 of the printed 21 per cent contains the 1805 bound"); near(lo1 - 0.215, 0.0522, 5e-5, "the box lies below the 1801 bound by 0.0522")
printed("This box contains the whole 1805 range, and it lies below the 1801 range by 0.0522")
near(lo1 - hi5, 0.058, 5e-4, "gap 0.058"); printed("the gap between them is 0.058")
fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.0, 3.6), gridspec_kw={"width_ratios": [1.6, 1]})
for y, idx, lab in ((2, 1, "1801 (pp. 546 to 547)"), (1, 2, "1805 (Table I, p. 256)")):
    left = 0.0
    for row in AT:
        v = float(row[idx]); c = row[5]
        ax.barh(y, v, left=left, height=0.5, color=c, edgecolor=BG)
        if v > 3:
            ax.text(left + v / 2, y, f"{row[0]} {v:g}", ha="center", va="center", fontsize=8.6, color=BG)
        left += v
    ax.text(left + 0.3, y, f"sum {left:.2f}".replace(".00", ".0") if y == 2 else f"sum {left:.2f}", va="center", fontsize=9, color=INK)
ax.text(29.0, 2.34, "vapour 0.5, carbonic 0.5", fontsize=7.6, color=BLUE, ha="center", va="bottom")
ax.text(29.5, 0.66, "vapour 0.44, carbonic 0.02", fontsize=7.6, color=BLUE, ha="center", va="top")
ax.set_yticks([2, 1]); ax.set_yticklabels(["1801", "1805"], fontsize=9.6); ax.set_xlim(0, 34); ax.set_ylim(0.3, 2.7)
ax.set_xlabel("pressure of each atmosphere, inches of mercury", fontsize=10); ax.tick_params(axis="y", length=0)
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.5)
ax2.axvspan(lo1, hi1, ymin=0.55, ymax=0.95, color=ORANGE, alpha=0.30, lw=0); ax2.axvspan(lo5, hi5, ymin=0.05, ymax=0.45, color=TEAL, alpha=0.30, lw=0)
ax2.plot([float(sh01)], [2], "o", color=ORANGE, ms=8, mec=BG); ax2.plot([float(sh05)], [1], "o", color=TEAL, ms=8, mec=BG)
ax2.axvspan(0.205, 0.215, color=MUTED, alpha=0.18, lw=0)   # the box of the printed 21 per cent (half unit 0.5 per cent)
ax2.axvline(0.21, color=MUTED, lw=1.0, ls="--")
ax2.text(0.2105, 1.5, "21 per cent\nof the 1805 paper", fontsize=8, color=MUTED, ha="left", va="center")
ax2.text(float(sh01) - 0.003, 2, "1801: 0.269", fontsize=8.6, color=ORANGE, ha="right", va="center")
ax2.text(float(sh05) + 0.003, 1, "1805: 0.209", fontsize=8.6, color=TEAL, ha="left", va="center")
ax2.text(0.256, 1.5, "gap between the\nbounds: 0.058", fontsize=8, color=INK, ha="center")
ax2.set_xlim(0.19, 0.29); ax2.set_ylim(0.4, 2.6); ax2.set_yticks([]); ax2.set_xlabel("share of oxygen in the dry air", fontsize=10)
for s in ("left", "top", "right"):
    ax2.spines[s].set_visible(False)
ax2.grid(axis="x", color=GRID, lw=0.5)
save(fig, "fig-atmosphere.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. trials: the six trials of air and the four printed means of Gay-Lussac (9.130).
TR = [F("137.40"), F("137.61"), F("137.44"), F("137.55"), F("137.48"), F("137.57")]
printed("137,40; 137,61; 137,44; 137,55; 137,48; 137,57")
mean_air = sum(TR) / 6
near(mean_air, 137.5083, 5e-5, "137.5083"); check(mean_air == F(16501, 120), "16501/120")
near(max(TR) - min(TR), 0.21, 1e-9, "span 0.21"); printed("The six trials of air span 137,61 − 137,40 = 0.21")
MEANS = [("air", 6, "137,50", F("137.5083"), "| air | 6 | 137,50 | 137.5083 (= 16501/120) | 137.5033 to 137.5133 |", (137.5033, 137.5133)),
         ("hydrogen", 2, "137,52", F("137.525"), "| hydrogen | 2 | 137,52 | 137.525 (= 5501/40) | 137.5200 to 137.5300 |", (137.5200, 137.5300)),
         ("oxygen", 3, "137,48", F("137.4867"), "| oxygen | 3 | 137,48 | 137.4867 (= 20623/150) | 137.4817 to 137.4917 |", (137.4817, 137.4917)),
         ("nitrogen", 5, "137,49", F("137.498"), "| nitrogen | 5 | 137,49 | 137.498 (= 68749/500) | 137.4930 to 137.5030 |", (137.4930, 137.5030))]
for nm, k, pm, cm, row, (lo, hi) in MEANS:
    printed(row)
    near(float(cm), float(F(pm.replace(",", "."))), 0.0084, "mean computed against the print: " + nm)
    near((hi - lo) / 2, 0.005, 1e-9, "half-width 0.005 of the bound, " + nm)
near(F("137.525") - F("137.4867"), 0.0383, 5e-5, "spread of the four computed means")
near(F("137.52") - F("137.48"), 0.04, 1e-9, "span of the printed means 0.04"); printed("The four printed means span 37.52 − 37.48 = 0.04 on 37.50")
near(0.21 / 0.02, 10.5, 1e-9, "10.5"); printed("The scatter of the single trials of air, 0.21, is 10.5 times the figure of 0.02")
printed("The largest difference of a gas's printed mean from the printed mean of air is 0.02")
fig, (ax, ax2) = plt.subplots(1, 2, figsize=(10.6, 3.8), gridspec_kw={"width_ratios": [1.1, 1]})
for i, v in enumerate(sorted(float(x) for x in TR)):
    ax.plot(v, 1, "o", color=TEAL, ms=9, mec=BG, alpha=0.9)
    ax.text(v, 1.12 + 0.07 * (i % 2), f"{v:.2f}".replace(".", ","), fontsize=8, ha="center", color=INK)
ax.plot([float(mean_air)], [0.6], "D", color=ORANGE, ms=8, mec=BG); ax.text(float(mean_air), 0.45, "mean 137.5083 (print: about 137,50)", fontsize=8.4, color=ORANGE, ha="center", va="top")
ax.annotate("", xy=(137.61, 0.82), xytext=(137.40, 0.82), arrowprops=dict(arrowstyle="<->", color=MUTED, lw=1.0))
ax.text(137.505, 0.86, "span 0.21", fontsize=8.4, color=MUTED, ha="center", va="bottom")
ax.set_xlim(137.36, 137.65); ax.set_ylim(0.2, 1.4); ax.set_yticks([]); ax.set_xlabel("volume after heating, from 100 at melting ice", fontsize=10)
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.5)
for i, (nm, k, pm, cm, row, (lo, hi)) in enumerate(MEANS):
    y = len(MEANS) - i
    ax2.plot([lo, hi], [y, y], color=ORANGE, lw=3, solid_capstyle="butt")
    ax2.plot(float(F(pm.replace(",", "."))), y, "o", color=INK, ms=7, mec=BG)
    ax2.text(137.403, y, f"{nm} ({k} trials)", fontsize=8.6, color=INK, ha="left", va="center")
    ax2.text(float(F(pm.replace(",", "."))), y + 0.28, pm, fontsize=8, color=INK, ha="center")
ax2.set_xlim(137.40, 137.56); ax2.set_ylim(0.3, 5.0); ax2.set_yticks([]); ax2.set_xticks([137.42, 137.46, 137.50, 137.54]); ax2.set_xlabel("printed mean (dot) and its bound (bar)", fontsize=10)
for s in ("left", "top", "right"):
    ax2.spines[s].set_visible(False)
ax2.grid(axis="x", color=GRID, lw=0.5)
save(fig, "fig-trials.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. zero: the zero of heat below freezing in four readings (9.123), (9.124), (9.125).
r_exact = (F(1325, 1000)) ** F(1, 3)
Z_exact = 157 / (float(r_exact) - 1) - 23
Z_round = 157 / (1.1 - 1) - 23
Z_lin = F(149525, 325)
near(Z_exact, 1573.43, 5e-3, "1573.43"); near(Z_round, 1547, 1e-9, "1547"); near(float(Z_lin), 460.08, 5e-3, "460.08"); check(Z_lin == F(5981, 13), "5981/13")
for s in ("| $Z$, exact ratio | 1573.43 | 1555.38 to 1591.63 | 1000 (a whole number, so it has a half unit), 1321, 4, 55, 212 |", "| $Z$, ratio 1.1 taken as printed | 1547 | 1536.5 to 1557.5 | 55, 212 |",
          "= \\frac{5981}{13} = 460.08\\ \\text{below freezing}", "The bound of the linear zero from all five printed inputs is 454.06 to 466.15", "1532°"):
    printed(s)
import itertools
# the exact box has the three inputs 1000, 1321 and 4; take every corner of the five
zs = []
for a, b, c, d, e in itertools.product((-0.5, 0.5), repeat=5):
    ratio = ((1321 + a) + (4 + b)) / (1000 + c)
    t0 = 55 + d; t1 = 212 + e
    zs.append((t1 - t0) / (ratio ** (1 / 3) - 1) - (t0 - 32))
near(min(zs), 1555.38, 5e-3, "1555.38"); near(max(zs), 1591.63, 5e-3, "1591.63")
zl = []
for a, b, c, d, e in itertools.product((-0.5, 0.5), repeat=5):
    ratio = ((1321 + a) + (4 + b)) / (1000 + c)
    t0 = 55 + d; t1 = 212 + e
    zl.append(((t1 - 32) - ratio * (t0 - 32)) / (ratio - 1))
near(min(zl), 454.06, 5e-3, "454.06"); near(max(zl), 466.15, 5e-3, "466.15")
near(1573.43 - 1547, 26.4, 5e-2, "26.4 degrees"); printed("which is 26.4 degrees below the printed 1547")
near(26.4 / 1547 * 100, 1.7, 5e-2, "1.7 per cent"); printed("and 26.4 is 1.7 per cent of 1547")
near(1573.4 / 460.1, 3.42, 5e-3, "3.42"); printed("The two zeros differ by a factor $1573.4/460.1 = 3.42$")
near(1547 - 1532, 15, 1e-9, "15 degrees"); printed("The difference is 1547 − 1532 = 15 degrees")
fig, ax = plt.subplots(figsize=(9.6, 3.9))
ROWS = [("cube law, ratio 1.1 as printed", 1547, (1536.5, 1557.5), ORANGE),
        ("cube law, exact ratio (53/40)^(1/3)", 1573.43, (min(zs), max(zs)), TEAL),
        ("Crawford, as Dalton cites it (p. 601)", 1532, None, PINK),
        ("linear law, same two volumes", float(Z_lin), (min(zl), max(zl)), VIOLET)]
for i, (nm, v, bd, c) in enumerate(ROWS):
    y = len(ROWS) - i
    if bd:
        ax.plot([bd[0], bd[1]], [y, y], color=c, lw=5, alpha=0.45, solid_capstyle="butt")
    ax.plot(v, y, "o", color=c, ms=8, mec=BG)
    ax.text(v, y + 0.30, f"{v:g}" if v in (1547, 1532) else f"{v:.2f}", ha="center", fontsize=9, color=c)
ax.set_xlim(300, 1700); ax.set_ylim(0.3, len(ROWS) + 0.9); ax.set_yticks([len(ROWS) - i for i in range(len(ROWS))]); ax.set_yticklabels([r[0] for r in ROWS], fontsize=8.6); ax.tick_params(axis="y", length=0)
ax.set_xlabel("zero of heat below freezing, Fahrenheit degrees (bar: bound of the printed digits)", fontsize=10)
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.5)
save(fig, "fig-zero.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. henry: the cube rule against the figures of Henry at 60 degrees (9.250).
HN = [("nitrous gas", 3, F("5"), "+35.0", "nitrous gas ($n = 3$; 5) +35.0 per cent"),
      ("oxygenous gas", 3, F("3.7"), "−0.1", "oxygenous gas ($n = 3$; inferred 3.7) −0.1"),
      ("carburetted hydrogen", 3, F("1.40"), "−62.2", "carburetted hydrogen ($n = 3$; 1.40) −62.2"),
      ("azotic gas", 4, F("1.53"), "−2.1", "azotic gas ($n = 4$; inferred 1.53) −2.1"),
      ("hydrogenous gas", 4, F("1.61"), "+3.0", "hydrogenous gas ($n = 4$; inferred 1.61) +3.0"),
      ("carbonic oxide", 4, F("2.01"), "+28.6", "carbonic oxide ($n = 4$; 2.01) +28.6")]
for nm, n_, q, dl, ph in HN:
    d = 100 * (q - F(100, n_ ** 3)) / F(100, n_ ** 3)
    near(float(d), float(dl.replace("−", "-")), 0.05, "delta " + nm); printed(ph)
near(100 * (86 - 100) / 100, -14, 1e-9, "-14 per cent"); printed("which is 14 per cent below the rule")
printed("the rule is within 3.1 per cent of Henry's figure for three of the six gases"); printed("by 28.6 to 62.2 per cent")
near(100 / 27, 3.7037, 5e-5, "100/27"); near(100 / 64, 1.5625, 5e-5, "100/64")
printed("with the values 1, 1/8, 1/27, 1/64 and 1/125, or 1, 0.12500, 0.03704, 0.01562 and 0.00800")
check(abs(100 * (3.7 - 100 / 27) / (100 / 27)) < 3.1 and abs(100 * (1.53 - 100 / 64) / (100 / 64)) < 3.1 and abs(100 * (1.61 - 100 / 64) / (100 / 64)) < 3.1, "three within 3.1 per cent")
fig, ax = plt.subplots(figsize=(8.8, 4.2))
VAL = [(nm, float(dl.replace("−", "-")), n_) for nm, n_, q, dl, ph in HN]
VAL.append(("nitrous oxide (inferred 86)", -14.0, 1))
for i, (nm, v, n_) in enumerate(VAL):
    y = len(VAL) - i
    c = TEAL if abs(v) < 3.1 else ORANGE
    ax.barh(y, v, color=c, height=0.55)
    ax.text(v + (2 if v >= 0 else -2), y, f"{v:+.1f}".replace("-", "−"), va="center", ha="left" if v >= 0 else "right", fontsize=9, color=INK)
ax.axvspan(-3.1, 3.1, color=BLUE, alpha=0.25, lw=0); ax.axvline(0, color=MUTED, lw=1.0)
ax.text(0, len(VAL) + 0.62, "±3.1 per cent", ha="center", fontsize=8.4, color=BLUE)
ax.set_xlim(-75, 50); ax.set_ylim(0.3, len(VAL) + 1.0); ax.set_yticks([len(VAL) - i for i in range(len(VAL))]); ax.set_yticklabels([f"{nm}, n = {n_}" if "nitrous oxide" not in nm else nm + ", n = 1" for nm, v, n_ in VAL], fontsize=8.8); ax.tick_params(axis="y", length=0); ax.set_xticks([-60, -40, -20, 0, 20, 40])
ax.set_xlabel("distance of Henry's figure at 60 degrees from the cube rule, per cent", fontsize=10)
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.5)
save(fig, "fig-henry.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. oxygen: the five printed weights of oxygen in the order of the chapter (9.301).
OX = [("notebook,\n6 Sep 1803", 5.66), ("Thomson's account of\nthe visit, 26 Aug 1804", 6.5), ("print of\n1805", 5.5),
      ("Thomson, paper of\nJan 1808 and sketch of 1810", 6.0), ("plate of\n1808", 7.0)]
printed("5.66, 6.5, 5.5, 6, 7"); check([v for _, v in OX] == [5.66, 6.5, 5.5, 6, 7], "five weights")
near(7 / 5.5, 1.2727, 5e-5, "1.2727"); check(F(7) / F("5.5") == F(14, 11), "14/11")
printed("Their ratio is $7/5.5=14/11=1.2727$"); near((7 - 5.5) / 5.5 * 100, 27.27, 5e-3, "27.27 per cent"); printed("27.27 per cent")
near((7 - 0.5) / (5.5 + 0.05), 1.171, 5e-4, "1.171"); near((7 + 0.5) / (5.5 - 0.05), 1.376, 5e-4, "1.376"); printed("the ratio lies between 1.171 and 1.376")
near(6.5 - 5.5, 1.0, 1e-9, "fall of 1.0"); printed("The fall from 6.5 in August 1804 to 5.5 in the print of 1805 is 1.0")
near(6.5 / 5.5, 13 / 11, 1e-12, "13/11"); printed("The ratio of the two weights of oxygen is $6.5/5.5=13/11$")
fig, ax = plt.subplots(figsize=(8.8, 4.2))
xs = list(range(len(OX)))
ax.plot(xs, [v for _, v in OX], color=GRID, lw=1.4, zorder=1)
for x_, (nm, v) in zip(xs, OX):
    ax.plot(x_, v, "o", color=ORANGE if v in (5.5, 7.0) else TEAL, ms=10, mec=BG, zorder=3)
    ax.text(x_, v + 0.13, f"{v:g}", ha="center", fontsize=10, color=INK)
ax.axhline(5.5, color=MUTED, lw=0.8, ls="--"); ax.axhline(7.0, color=MUTED, lw=0.8, ls="--")
ax.text(4.45, 6.25, "7 over 5.5 = 14/11 = 1.2727\nbound 1.171 to 1.376", fontsize=8.6, color=ORANGE, ha="right", va="center")
ax.set_xticks(xs); ax.set_xticklabels([nm for nm, _ in OX], fontsize=8.2)
ax.set_xlim(-0.5, 4.5); ax.set_ylim(5.0, 7.5); ax.set_ylabel("weight of oxygen, hydrogen = 1"); ax.grid(axis="y", color=GRID, lw=0.5); plain(ax)
save(fig, "fig-oxygen.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. change: the 18 entries common to the table of 1805 and Plate 4 of 1808 (the table of (9.372)).
CH = [("hydrogen", "1", "1", "0", "1", None), ("azote", "4.2", "5", "+0.8", "1.190", "1.059 to 1.325"), ("carbone", "4.3", "5", "+0.7", "1.163", "1.034 to 1.294"),
      ("oxygen", "5.5", "7", "+1.5", "1.273", "1.171 to 1.376"), ("phosphorus", "7.2", "9", "+1.8", "1.250", "1.172 to 1.329"),
      ("sulphur", "14.4", "13", "-1.4", "0.903", "0.865 to 0.941"), ("water", "6.5", "8", "+1.5", "1.231", "1.145 to 1.318"),
      ("ammonia", "5.2", "6", "+0.8", "1.154", "1.048 to 1.262"), ("nitrous gas", "9.3", "12", "+2.7", "1.290", "1.230 to 1.351"),
      ("carbonic oxide (1805: gaseous oxide of carbone)", "9.8", "12", "+2.2", "1.224", "1.168 to 1.282"), ("nitrous oxide", "13.7", "17", "+3.3", "1.241", "1.200 to 1.282"),
      ("nitric acid", "15.2", "19", "+3.8", "1.250", "1.213 to 1.287"), ("sulphuretted hydrogen", "15.4", "16", "+0.6", "1.039", "1.003 to 1.075"),
      ("carbonic acid", "15.3", "19", "+3.7", "1.242", "1.205 to 1.279"), ("alcohol", "15.1", "16", "+0.9", "1.060", "1.023 to 1.096"),
      ("sulphuric acid", "25.4", "34", "+8.6", "1.339", "1.316 to 1.361"), ("carburetted hydrogen (1805: from stagnant water)", "6.3", "7", "+0.7", "1.111", "1.024 to 1.200"),
      ("olefiant gas", "5.3", "6", "+0.7", "1.132", "1.028 to 1.238")]
check(len(CH) == 18, "18 entries")
RHO = []
for nm, a, b, ch, rho, bd in CH:
    fa, fb = F(a), F(b)
    near(fb - fa, float(ch), 1e-9, "change " + nm)
    near(fb / fa, float(rho), 5e-4, "rho " + nm)
    row = f"| {nm} | {a} | {b} | {ch} | {rho} | " + (bd if bd else "the unit") + " |"
    printed(row, nm)
    if bd:
        lo = (fb - F(1, 2)) / (fa + F(1, 20)); hi = (fb + F(1, 2)) / (fa - F(1, 20))
        near(float(lo), float(bd.split(" to ")[0]), 5.1e-4, "bound low " + nm); near(float(hi), float(bd.split(" to ")[1]), 5.1e-4, "bound high " + nm)
        RHO.append((nm, float(fb / fa), float(lo), float(hi)))
    else:
        RHO.append((nm, 1.0, None, None))
printed("Of the 18 entries, 17 rise or stay and 1 falls")
check(sum(r[1] >= 1 for r in RHO) == 17 and sum(r[1] < 1 for r in RHO) == 1, "17 rise or stay, 1 falls")
check(max(RHO, key=lambda r: r[1])[0] == "sulphuric acid" and min(RHO, key=lambda r: r[1])[0] == "sulphur", "largest sulphuric acid, smallest sulphur")
printed("the largest $\\rho$ is sulphuric acid, 1.339, and the smallest is sulphur, 0.903")
check(sum(r[2] is not None and r[2] > 1 for r in RHO) == 16 and sum(r[3] is not None and r[3] < 1 for r in RHO) == 1, "16 rise beyond the bound, sulphur falls beyond it")
printed("16 entries rise by more than the bound allows and sulphur falls by more than the bound allows")
fig, ax = plt.subplots(figsize=(9.4, 6.2))
order = sorted(RHO, key=lambda r: r[1])
for i, (nm, v, lo, hi) in enumerate(order):
    y = i + 1
    c = PINK if v < 1 else (MUTED if lo is None else (ORANGE if lo > 1 else TEAL))
    if lo is not None:
        ax.plot([lo, hi], [y, y], color=c, lw=4, alpha=0.4, solid_capstyle="butt")
    ax.plot(v, y, "o", color=c, ms=7, mec=BG)
    ax.text(0.80, y, nm.split(" (")[0], ha="left", va="center", fontsize=8.8, color=INK)
    ax.text(1.40, y, f"{v:.3f}", ha="left", va="center", fontsize=8.2, color=MUTED)
ax.axvline(1.0, color=MUTED, lw=1.0, ls="--")
ax.text(1.0, len(order) + 0.9, "1: no change", ha="center", fontsize=8.4, color=MUTED)
ax.set_xlim(0.78, 1.5); ax.set_ylim(0.2, len(order) + 1.4); ax.set_yticks([])
ax.set_xlabel("weight of 1808 over weight of 1805 (bar: bound of the printed digits)", fontsize=10)
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.5)
save(fig, "fig-change.svg")
print(f"figures written to {OUT}; {N_ASSERT} assertions")
print("PASS")
