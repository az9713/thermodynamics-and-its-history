"""Make the drawn figures of chapter 16 as SVG files in ch16/fig/fig-*.svg (dark page palette, as code/ch15/figures.py).
Usage: python -X utf8 code/ch16/figures.py      (PREVIEW=<folder> also writes PNG copies for a visual check)
Ten figures: the dated documents 1822 to 1907; the effects that add and the scale that whole degrees do not fix (section 16.1); the scale of
1848 read from Table II against the formula of 1881 (16.1); the Note of p. 317 and the three numbers 135.7, 136.06 and 132.80 (16.2);
Table I of the Account against the abstract (16.3); the table of section 43 and the four C of Clausius (16.4); the Fowey Consols chain and the
engines of Table A (16.4); James Thomson's chain to .0075 and its three inputs against modern values (16.5); William Thomson's test of
21 January 1850 (16.5); the notes of 1851 (16.6).
Every number drawn here is a number printed in ch16/chapter16.md (the string CHAP below is its text without the comments and without the
figure blocks). The printed string of each number is asserted to stand in the chapter (function `printed`: a whole phrase or a whole table row,
not a bare number). The chains, the weekdays, the day counts, the means and the curves are recomputed here from the printed numbers and asserted
against the numbers the chapter prints. The data are typed here from the printed tables; none comes from a file outside the chapter text.
The figures say in their captions that they are drawn by this book (see ch16/FIGURES.md).
All failures are collected and reported together at the end (the files are written only when none failed).
"""
import math, os, pathlib, re
from datetime import date
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch16" / "fig"
OUT.mkdir(exist_ok=True)
_t = (ROOT / "ch16" / "chapter16.md").read_text(encoding="utf-8").replace("\r\n", "\n")
_t = re.sub(r"<figure id=.*?</figure>", "", _t, flags=re.S)
CHAP = re.sub(r"<!--.*?-->", "", _t, flags=re.S)
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK, BLUE, YELLOW = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6", "#60a5fa", "#fbbf24"
MINUS = "−"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch16"})   # fixed ids: a rerun with no change rewrites no byte
N_ASSERT = 0
FAILS = []
def check(c, label):
    global N_ASSERT
    if not c:
        FAILS.append("FAILED: " + label)
    else:
        N_ASSERT += 1
def near(a, b, tol, label):
    check(abs(float(a) - float(b)) <= tol, f"{label}: {float(a)} vs {b}")
def printed(s, label=None):
    """The string s stands in the chapter (comments and figure blocks removed)."""
    check(s in CHAP, f"not printed in the chapter: {label or s!r}")
def save(fig, name):
    if os.environ.get("NOSAVE"):
        plt.close(fig)
        return
    fig.savefig(OUT / name, format="svg", bbox_inches="tight", facecolor=BG, metadata={"Date": None})
    if os.environ.get("PREVIEW"):
        fig.savefig(pathlib.Path(os.environ["PREVIEW"]) / name.replace(".svg", ".png"), dpi=80, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
def plain(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
def noleft(ax):
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
def pct(v, ref):
    return (v / ref - 1) * 100
def box(ax, x, y, w, h, text, col=GRID, fs=8.4, tc=INK, fc=CARD):
    ax.add_patch(plt.Rectangle((x - w / 2, y - h / 2), w, h, fc=fc, ec=col, lw=1.2, zorder=2))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=tc, zorder=3, linespacing=1.25)
def arrow(ax, x0, y0, x1, y1, col=MUTED):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="->", color=col, lw=1.1), zorder=1)

# ---------------------------------------------------------------------------------------------------------
# Fig. timeline: the dated documents and lives. Each dated event carries the string that must stand in the chapter with its weekday.
WT, JT, OT = TEAL, ORANGE, BLUE   # William Thomson, James Thomson, other persons
WD = {"Monday": 0, "Tuesday": 1, "Wednesday": 2, "Thursday": 3, "Friday": 4, "Saturday": 5, "Sunday": 6}
EV = [  # (date, label, colour, date text as printed, weekday word)
 (date(1822, 2, 16), "Sat 16 Feb 1822: James Thomson is born at Belfast", JT, "born Saturday 16 February 1822 at Belfast", "Saturday"),
 (date(1824, 6, 26), "Sat 26 Jun 1824: William Thomson is born at Belfast", WT, "born Saturday 26 June 1824 at Belfast", "Saturday"),
 (date(1845, 3, 15), "Sat 15 Mar 1845: admission to Regnault's laboratory at Paris (16.1)", WT, "Saturday 15 March to Wednesday 7 May 1845: 53 days", "Saturday"),
 (date(1846, 9, 11), "Fri 11 Sep 1846: elected to the chair at Glasgow (16.1)", WT, "The faculty elected Thomson on Friday 11 September 1846", "Friday"),
 (date(1848, 6, 5), "Mon 5 Jun 1848: the absolute scale, Cambridge (16.1, 16.2)", WT, "Monday 5 June 1848", "Monday"),
 (date(1848, 12, 9), "Sat 9 Dec 1848: Joule's letter to Thomson (16.3)", OT, "Saturday 9 December 1848", "Saturday"),
 (date(1849, 1, 2), "Tue 2 Jan 1849: the Account and James Thomson's paper are read (16.3)", WT, "Tuesday 2 January 1849", "Tuesday"),
 (date(1849, 1, 12), "Fri 12 Jan 1849: the father dies (16.3)", OT, "died on Friday 12 January 1849", "Friday"),
 (date(1849, 4, 30), "Mon 30 Apr 1849: the Appendix is read; 57½ and 64½ per cent (16.4)", WT, "Monday 30 April 1849", "Monday"),
 (date(1850, 1, 21), "Mon 21 Jan 1850: the test of the freezing point is read (16.5)", WT, "Monday 21 January 1850", "Monday"),
 (date(1850, 1, 31), "Thu 31 Jan 1850: the letter to Mrs King (16.5)", WT, "Thursday 31 January 1850", "Thursday"),
 (date(1851, 3, 14), "Fri 14 Mar 1851: the note with 1390 (16.6)", WT, "The notes of 1851 are dated Friday 14 and Saturday 15 March 1851.", "Friday"),
 (date(1851, 3, 15), "Sat 15 Mar 1851: the note with 377.1 (16.6)", WT, "The notes of 1851 are dated Friday 14 and Saturday 15 March 1851.", "Saturday"),
 (date(1866, 11, 10), "Sat 10 Nov 1866: Thomson is knighted (16.6)", WT, "knighted on Saturday 10 November 1866", "Saturday"),
 (date(1878, 11, 30), "Sat 30 Nov 1878: the letter of Hippolyte Carnot (chapter 15)", OT, "Saturday 30 November 1878", "Saturday"),
 (date(1881, 2, 10), "Thu 10 Feb 1881: James Thomson's paper is appended to the Account (16.5)", JT, "Thursday 10 February 1881", "Thursday"),
 (date(1881, 11, 4), "Fri 4 Nov 1881: the note on the scale, pp. 105 and 106 (16.6)", WT, "Friday 4 November 1881", "Friday"),
 (date(1881, 11, 5), "Sat 5 Nov 1881: the notes on the Account and on p. 100 (16.3, 16.6)", WT, "Saturday 5 November 1881", "Saturday"),
 (date(1907, 12, 17), "Tue 17 Dec 1907: William Thomson dies", WT, "He died on Tuesday 17 December 1907", "Tuesday"),
]
for d0, lab, col, ptxt, wd in EV:
    check(d0.weekday() == WD[wd], f"weekday of {d0}: {wd}")
    printed(ptxt)
check([e[0] for e in EV] == sorted(e[0] for e in EV), "events in date order")
check(len(EV) == 19, "19 events (the caption of FIGURES.md says 19)")
INT = (  # (from, to, days, phrase printed)
 (date(1848, 6, 5), date(1849, 1, 2), 211, "From Monday 5 June 1848 to Tuesday 2 January 1849: 211 days (30 weeks and 1 day)."),
 (date(1849, 1, 2), date(1849, 1, 12), 10, "From 2 January to Friday 12 January 1849: 10 days."),
 (date(1849, 1, 2), date(1849, 4, 30), 118, "From Tuesday 2 January 1849 to Monday 30 April 1849: 118 days (16 weeks and 6 days)."),
 (date(1849, 4, 30), date(1850, 1, 21), 266, "From Monday 30 April 1849 to Monday 21 January 1850: 266 days."),
 (date(1849, 1, 2), date(1850, 1, 21), 384, "From Tuesday 2 January 1849 to Monday 21 January 1850: 384 days."),
 (date(1850, 1, 21), date(1851, 3, 17), 420, "420 days after the test of 21 January 1850"),
 (date(1878, 11, 30), date(1881, 11, 5), 1071, "From Saturday 30 November 1878 (the letter of Hippolyte Carnot, chapter 15) to Saturday 5 November 1881 (the date of the note on p. 100 of the reprint): 1 071 days."),
 (date(1849, 1, 2), date(1881, 11, 5), 11995, "From 2 January 1849 to 5 November 1881: 11 995 days."),
 (date(1848, 6, 5), date(1881, 11, 4), 12205, "there are 12 205 days (to Friday 4 November)"),
 (date(1848, 6, 5), date(1878, 11, 30), 11135, "Monday 5 June 1848 to Saturday 30 November 1878: 11 135 days"),
 (date(1824, 6, 26), date(1907, 12, 17), 30488, "30 488 days after his birth on Saturday 26 June 1824"),
 (date(1881, 2, 10), date(1881, 11, 5), 268, "268 days before the Saturday 5 November 1881"))
for a, b, n, ph in INT:
    check((b - a).days == n, f"{a} to {b}: {n} days")
    printed(ph)
def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / (366.0 if d.year % 4 == 0 else 365.0)
fig, ax = plt.subplots(figsize=(10.6, 8.6))
n = len(EV)
for i, (d0, lab, col, ptxt, wd) in enumerate(EV):
    y = n - i
    x0 = yr(d0)
    ax.plot(x0, y, "o", ms=7, color=col, mec=BG, mew=1.5, zorder=3)
    ax.plot([x0, x0], [0.4, y], color=GRID, lw=0.5, zorder=1)
    if x0 < 1860:
        ax.text(x0 + 1.0, y, lab, va="center", fontsize=8.6, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
    else:
        ax.text(x0 - 1.0, y, lab, va="center", ha="right", fontsize=8.6, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
ax.axhline(0.4, color=GRID, lw=1.5)
for t in range(1820, 1911, 10):
    ax.text(t, 0.05, str(t), ha="center", va="top", fontsize=8.5, color=MUTED)
    ax.plot([t, t], [0.4, 0.2], color=GRID, lw=1)
ax.set_xlim(1812, 1912); ax.set_ylim(-0.6, n + 2.2); ax.axis("off")
for k, (lab, col) in enumerate([("William Thomson", WT), ("James Thomson", JT), ("other persons", OT)]):
    xx = [1818, 1850, 1880][k]
    ax.plot(xx, n + 1.5, "o", ms=7, color=col, mec=BG)
    ax.text(xx + 1.2, n + 1.5, lab, va="center", fontsize=9.5, color=INK)
save(fig, "fig-timeline.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. gap: the effects add (16.3b) and whole degrees do not fix the scale (16.3e).
printed("**(16.3b) The effects add.**")
printed("F(a,c)=F(a,b)+F(b,c)")
printed("Statement: for $c<b<a$,")
printed("Take $h(\\theta)=w\\,\\theta+\\varepsilon\\,w\\sin 2\\pi\\theta$ with $0<\\varepsilon<1/(2\\pi)$, for example $\\varepsilon=0.1$.")
printed("$h'(\\theta)\\ge w(1-2\\pi\\varepsilon)=0.3717\\,w>0$")
printed("by at most $\\varepsilon=0.1$ degree: if $\\theta_1$ is the reading of (16.3d) and $\\theta_2$ the reading by $h$ of the same temperature, then $\\theta_1-\\theta_2=\\varepsilon\\sin 2\\pi\\theta_2$")
EPS = 0.1
near(1 - 2 * math.pi * EPS, 0.3717, 5e-5, "1 - 2 pi epsilon")
check(0 < EPS < 1 / (2 * math.pi), "0 < epsilon < 1/(2 pi)")
for k in range(0, 6):   # h(theta) - h(theta - 1) = w for every theta: checked at points
    th = 0.37 + 0.91 * k
    near((th + EPS * math.sin(2 * math.pi * th)) - ((th - 1) + EPS * math.sin(2 * math.pi * (th - 1))), 1.0, 1e-12, "h(theta) - h(theta-1) = w")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.4, 4.9), gridspec_kw={"width_ratios": [1.0, 1.25]})
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
for yy, lab in ((8.6, "a"), (5.0, "b"), (1.4, "c")):
    ax.plot([0.6, 5.2], [yy, yy], color=INK, lw=3.0, solid_capstyle="butt")
    ax.text(0.2, yy, lab, fontsize=13, ha="right", va="center", color=INK)
    ax.text(5.5, yy, {"a": "body at the temperature a", "b": "body at b, no heat kept", "c": "body at the temperature c"}[lab], fontsize=8.4, va="center", color=MUTED)
box(ax, 2.9, 6.8, 2.4, 1.2, "perfect engine $E_1$\nlets 1 unit down from a to b", TEAL, 8.2)
box(ax, 2.9, 3.2, 2.4, 1.2, "perfect engine $E_2$\nlets 1 unit down from b to c", ORANGE, 8.2)
arrow(ax, 2.9, 8.5, 2.9, 7.45, TEAL); arrow(ax, 2.9, 6.15, 2.9, 5.1, TEAL)
arrow(ax, 2.9, 4.9, 2.9, 3.85, ORANGE); arrow(ax, 2.9, 2.55, 2.9, 1.5, ORANGE)
ax.text(4.3, 6.8, "effect $F(a,b)$", fontsize=9.4, color=TEAL, va="center")
ax.text(4.3, 3.2, "effect $F(b,c)$", fontsize=9.4, color=ORANGE, va="center")
ax.annotate("", xy=(9.6, 1.5), xytext=(9.6, 8.5), arrowprops=dict(arrowstyle="<->", color=YELLOW, lw=1.2))
ax.text(9.35, 5.0, "$F(a,c)=F(a,b)+F(b,c)$", fontsize=9.4, color=YELLOW, rotation=90, ha="right", va="center")
ax.text(0.2, 9.8, "(16.3b): the pair is one perfect engine from a to c", fontsize=8.8, color=INK, va="center")
xs = [i * 0.01 for i in range(0, 401)]
bx.plot(xs, [EPS * math.sin(2 * math.pi * x) for x in xs], "-", color=VIOLET, lw=1.5)
for k in range(0, 5):
    bx.plot(k, 0, "o", ms=7, color=TEAL, zorder=4)
bx.plot([0.25, 1.25, 2.25, 3.25], [EPS, EPS, EPS, EPS], "o", ms=5, color=ORANGE)
bx.axhline(0, color=GRID, lw=1.0)
bx.axhline(EPS, color=GRID, lw=0.6, ls=":"); bx.axhline(-EPS, color=GRID, lw=0.6, ls=":")
bx.text(4.02, EPS, "0.1", fontsize=8.4, color=MUTED, va="center"); bx.text(4.02, -EPS, MINUS + "0.1", fontsize=8.4, color=MUTED, va="center")
bx.text(2.0, 0.158, "the second scale has the same value for every whole degree and differs between them", fontsize=8.4, ha="center", color=INK)
bx.text(2.0, -0.158, "$h(\\theta)=w\\,\\theta+\\varepsilon\\,w\\sin 2\\pi\\theta$, $\\varepsilon=0.1$; $h'(\\theta)\\geq 0.3717\\,w>0$", fontsize=8.6, ha="center", va="top", color=VIOLET)
bx.set_xlim(-0.1, 4.45); bx.set_ylim(-0.19, 0.19); bx.set_xticks(range(0, 5))
bx.set_xlabel("reading $\\theta_2$ of the second scale (whole degrees: teal dots)", fontsize=9)
bx.set_ylabel("$\\theta_1-\\theta_2=\\varepsilon\\sin 2\\pi\\theta_2$ (degrees)", fontsize=9)
bx.grid(axis="x", color=GRID, lw=0.5); plain(bx)
fig.tight_layout()
save(fig, "fig-gap.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. scale: the scale of 1848 from Table II against the formula of 1881 (16.4), (16.5), (16.7), (16.309).
printed("| 50 | 53.291 | 53.886 | $-0.595$ |")
printed("| 150 | 141.875 | 140.305 | $+1.570$ |")
printed("| 200 | 180.442 | 176.101 | $+4.340$ |")
printed("| 230 | 202.405 | 195.804 | $+6.601$ |")
printed("$\\theta(50)=53.291$, $\\theta(150)=141.875$, $\\theta(200)=180.442$, $\\theta(230)=202.405$")
printed("they differ by $-0.595$ at 50° and by $+6.601$ at 230°")
printed("the formula gives 1.1736 degrees of the first scale for one degree of the second at 0° and 0.8590 at 100°")
printed("and Table II gives 1.140 and 0.880; the formula is 2.9 per cent above the table at 0° and 2.4 per cent below at 100°")
printed("the product $\\mu(1+0.00366\\,t)$ is 4.967 at 0°, 5.236 at 100° and 5.775 at 230°, a rise of 5.4 per cent over the first hundred degrees and of 16.3 per cent over 230")
printed("$4.967/4.357=1.140$ degrees of the scale of 1848 near 0° and $3.833/4.357=0.880$ near 100°")
printed("(row 100 alone gives 0.881)")
TT = {50: 53.291, 150: 141.875, 200: 180.442, 230: 202.405}
FF = {50: 53.886, 150: 140.305, 200: 176.101, 230: 195.804}
DD = {50: -0.595, 150: 1.570, 200: 4.340, 230: 6.601}
def theta_formula(t):
    return 100 * (math.log(273 + t) - math.log(273)) / (math.log(373) - math.log(273))
for t in TT:
    near(theta_formula(t), FF[t], 6e-4, f"formula of 1881 at {t}")
    near(TT[t] - FF[t], DD[t], 1.2e-3, f"difference at {t} (the print rounds the unrounded readings)")
near(theta_formula(0), 0, 1e-12, "formula at 0"); near(theta_formula(100), 100, 1e-12, "formula at 100")
slope_f = lambda t: 100 / ((273 + t) * math.log(373 / 273))
near(slope_f(0), 1.1736, 1.5e-4, "slope of the formula at 0 (exact 1.17364; the print has 1.1736)"); near(slope_f(100), 0.8590, 1.5e-4, "slope of the formula at 100 (exact 0.85899; the print has 0.8590)")
W = 435.695 / 100
near(4.967 / W, 1.140, 5e-4, "slope of Table II at 0"); near(3.833 / W, 0.880, 5e-4, "slope of Table II at 100")
near(pct(slope_f(0), 4.967 / W), 3.0, 0.08, "formula above table at 0 (exact 2.95; the print has 3.0)"); near(pct(slope_f(100), 3.833 / W), -2.4, 0.05, "formula below table at 100")
mu0, mu100 = 4.967, (3.837 + 3.829) / 2
mu230 = (3.137 + 3.134) / 2
printed("at $100^\\circ$ the mean of the rows 100 and 101, $(3.837+3.829)/2=3.833$")
near(mu100, 3.833, 5e-4, "mu(100)")
P0, P100, P230 = mu0, mu100 * (1 + 0.00366 * 100), mu230 * (1 + 0.00366 * 230)
near(P0, 4.967, 5e-4, "product at 0"); near(P100, 5.236, 5e-4, "product at 100"); near(P230, 5.775, 5e-4, "product at 230")
near(pct(P100, P0), 5.4, 0.05, "rise over 100"); near(pct(P230, P0), 16.3, 0.05, "rise over 230")
fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(13.2, 4.7), gridspec_kw={"width_ratios": [1.15, 0.95, 0.95]})
tt = [i * 0.5 for i in range(0, 461)]
ax.plot([0, 230], [0, 230], "--", color=MUTED, lw=1.0)
ax.text(120, 134, "the air-thermometer: $\\theta=t$", fontsize=8.4, color=MUTED, rotation=36, ha="center", va="bottom")
ax.plot(tt, [theta_formula(t) for t in tt], "-", color=VIOLET, lw=1.4)
ax.plot([0, 100], [0, 100], "o", ms=7, color=INK, zorder=4)
ax.plot(list(TT), list(TT.values()), "o", ms=8, color=TEAL, zorder=5)
ax.plot(list(FF), list(FF.values()), "s", ms=6.5, mfc="none", mec=VIOLET, mew=1.5, zorder=5)
ax.text(236, 8, "teal dots: Table II, 53.291, 141.875,\n180.442, 202.405 at 50, 150, 200, 230", fontsize=7.8, color=TEAL, ha="right", va="bottom")
ax.text(236, 38, "violet squares and line: formula of 1881,\n53.886, 140.305, 176.101, 195.804", fontsize=7.8, color=VIOLET, ha="right", va="bottom")
ax.text(236, 68, "white dots: 0 at 0 and 100 at 100,\nfixed by construction", fontsize=7.8, color=INK, ha="right", va="bottom")
ax.set_xlim(-5, 238); ax.set_ylim(-5, 215); ax.grid(color=GRID, lw=0.5); plain(ax)
ax.set_xlabel("$t$, reading of the air-thermometer (degrees centigrade)", fontsize=9); ax.set_ylabel("$\\theta$, reading of the scale", fontsize=9)
ts = sorted(DD)
bx.bar(range(4), [DD[t] for t in ts], width=0.55, color=[TEAL if DD[t] < 0 else ORANGE for t in ts], zorder=2)
for i, t in enumerate(ts):
    bx.text(i, DD[t] + (0.35 if DD[t] > 0 else -0.35), ("+" if DD[t] > 0 else MINUS) + f"{abs(DD[t]):.3f}", ha="center", va="bottom" if DD[t] > 0 else "top", fontsize=8.8, color=INK)
bx.axhline(0, color=INK, lw=0.8)
bx.set_xticks(range(4)); bx.set_xticklabels([f"{t}" for t in ts]); bx.set_ylim(-1.8, 7.9); bx.grid(axis="y", color=GRID, lw=0.5); plain(bx)
bx.set_xlabel("$t$ (degrees centigrade)", fontsize=9); bx.set_ylabel("Table II minus the formula of 1881 (scale degrees)", fontsize=8.6)
cx.plot([0, 100, 230], [P0, P100, P230], "o-", color=YELLOW, ms=8, lw=1.3, zorder=3)
cx.axhline(P0, color=GRID, lw=1.0, ls="--")
for t, p in ((0, P0), (100, P100), (230, P230)):
    cx.text(t, p + 0.12, f"{p:.3f}", ha="center", va="bottom", fontsize=8.8, color=YELLOW)
cx.text(115, 4.78, "a constant, if $\\mu\\propto 1/(1+t/273)$", fontsize=8.4, color=MUTED, ha="center")
cx.text(14, 6.12, "+5.4 per cent at 100", fontsize=8.4, color=INK); cx.text(100, 6.42, "+16.3 per cent at 230", fontsize=8.4, color=INK)
cx.set_xlim(-12, 250); cx.set_ylim(4.6, 6.7); cx.grid(color=GRID, lw=0.5); plain(cx)
cx.set_xlabel("$t$ (degrees centigrade)", fontsize=9); cx.set_ylabel("$\\mu\\,(1+0.00366\\,t)$ from Table I (foot-pounds)", fontsize=8.8)
fig.tight_layout()
save(fig, "fig-scale.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. note1848: the Note of p. 317 (16.62) to (16.64) and the three numbers 135.7, 136.06, 132.80 (16.66a).
printed("$79\\times135.7=10\\,720.3$")
printed("The printed 10,700 is 0.19 per cent below 10 720.3 (−0.1894 per cent).")
printed("$10\\,700\\times3.2808=35\\,104.6$")
printed("the print gives 35,100 foot-pounds, 0.013 per cent below 35 104.6")
printed("the units needed in a minute are $33\\,000/35\\,100=0.940$")
printed("which is 6.0 per cent less than one pound (5.98 per cent)")
printed("the sum of the first hundred numbers in metre-kilogrammes would be $435.695/3.2808=132.80$ (132.8015)")
printed("Against the printed 135.7 this is $-2.14$ per cent.")
printed("In metre-kilogrammes this is $446.4/3.2808=136.06$, which is 0.27 per cent above the printed 135.7")
printed("and 135.7 × 3.2808 is 445.2, not 435.695")
printed("(metre-kilogramme: 135.7, 136.06, 132.80)")
FOOT = 3.2808
near(79 * 135.7, 10720.3, 1e-9, "79 x 135.7")
near(pct(10700, 10720.3), -0.1894, 5e-5, "10 700 against 10 720.3")
near(10700 * FOOT, 35104.6, 0.05, "10 700 x 3.2808")
near(pct(35100, 35104.6), -0.013, 5e-4, "35 100 against 35 104.6")
near(33000 / 35100, 0.940, 5e-4, "33 000 / 35 100")
near((1 - 33000 / 35100) * 100, 5.98, 0.005, "5.98 per cent")
near(435.695 / FOOT, 132.80, 5e-3, "435.695 in metre-kilogrammes")
near(pct(132.8015, 135.7), -2.14, 0.005, "132.80 against 135.7")
near(446.4 / FOOT, 136.06, 5e-3, "446.4 in metre-kilogrammes")
near(pct(136.06, 135.7), 0.27, 0.005, "136.06 against 135.7")
near(135.7 * FOOT, 445.2, 0.05, "135.7 in foot-pounds")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.6, 5.0), gridspec_kw={"width_ratios": [1.1, 1]})
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
ys = [9.0, 7.2, 5.4, 3.6, 1.8]
box(ax, 5.0, ys[0], 8.4, 1.05, "the sum of the first hundred numbers of the first table: 135.7", TEAL)
box(ax, 5.0, ys[1], 8.4, 1.05, "79 units melt a kilogramme of ice:  79 × 135.7 = 10 720.3 metre-pounds\n(print: \"10,700 nearly\", 0.19 per cent below)", ORANGE)
box(ax, 5.0, ys[2], 8.4, 1.05, "feet to the metre, 3.2808 (the book's factor):  10 700 × 3.2808 = 35 104.6\n(print: 35,100 foot-pounds, 0.013 per cent below)", ORANGE)
box(ax, 5.0, ys[3], 8.4, 1.05, "one horse-power for one minute: 33 000 foot-pounds", INK)
box(ax, 5.0, ys[4], 8.4, 1.05, "33 000 / 35 100 = 0.940 pound of ice a minute\n(print: \"rather less than a pound\")", YELLOW)
for a, b in zip(ys[:-1], ys[1:]):
    arrow(ax, 5.0, a - 0.55, 5.0, b + 0.55)
ax.text(5.0, 0.4, "Phil. Mag. 33, p. 317: the arithmetic of the Note holds to the rounding of the print", fontsize=8.4, color=MUTED, ha="center")
V3 = [("Note of 1848: 135.7", 135.7, "445.2 foot-pounds", INK), ("abstract of 1849: 136.06", 136.06, "446.4 foot-pounds  (+0.27 per cent)", ORANGE),
      ("Account of 1849: 132.80", 132.80, "435.695 foot-pounds  (" + MINUS + "2.14 per cent)", TEAL)]
for i, (lab, v, note, col) in enumerate(V3):
    y = 2 - i
    bx.barh(y, v - 128, left=128, height=0.5, color=col, alpha=0.85, zorder=2)
    bx.text(v + 0.12, y, f"{v:g}", fontsize=9.4, color=col, va="center")
    bx.text(128.2, y - 0.42, note, fontsize=8.4, color=MUTED, va="center")
bx.set_yticks([2, 1, 0]); bx.set_yticklabels([v[0] for v in V3], fontsize=9); bx.set_xlim(128, 138.8); bx.set_ylim(-0.75, 2.5)
bx.set_xlabel("sum of the first hundred numbers (metre-kilogrammes)", fontsize=9); bx.grid(axis="x", color=GRID, lw=0.5); plain(bx)
fig.tight_layout()
save(fig, "fig-note1848.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. mu: Table I of the Account against the abstract (16.156), the rows read on the image (16.185) and the five values (16.188).
printed("The abstract prints thirteen mean values of $\\mu$ at the rows 1, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220 and 230: 5.12, 4.85, 4.57, 4.31, 4.09, 3.90, 3.73, 3.60, 3.48, 3.37, 3.30, 3.23, 3.19")
printed("Table I of the Account has, at the same rows, 4.960, 4.709, 4.462, 4.227, 4.018, 3.837, 3.682, 3.549, 3.435, 3.337, 3.249, 3.173, 3.137")
printed("+3.23, +2.99, +2.42, +1.96, +1.79, +1.64, +1.30, +1.44, +1.31, +0.99, +1.57, +1.80 and +1.69 per cent: 1.0 to 3.2 per cent")
printed("4.960 at row 1, 4.510 at row 36, 4.028 at row 79, 3.837 at row 100, 3.451 at row 157 and 3.134 at row 231")
printed("The five values are 4.967, 4.337, 3.833, 3.487 and 3.247")
ROWS13 = [1, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220, 230]
ABS13 = [5.12, 4.85, 4.57, 4.31, 4.09, 3.90, 3.73, 3.60, 3.48, 3.37, 3.30, 3.23, 3.19]
TAB13 = [4.960, 4.709, 4.462, 4.227, 4.018, 3.837, 3.682, 3.549, 3.435, 3.337, 3.249, 3.173, 3.137]
PCT13 = [3.23, 2.99, 2.42, 1.96, 1.79, 1.64, 1.30, 1.44, 1.31, 0.99, 1.57, 1.80, 1.69]
for r, a, t_, p in zip(ROWS13, ABS13, TAB13, PCT13):
    near(pct(a, t_), p, 0.006, f"abstract against Table I at row {r}")
check(all(a > t_ for a, t_ in zip(ABS13, TAB13)), "the abstract is above Table I in all thirteen rows")
check(min(PCT13) >= 0.99 and max(PCT13) <= 3.23, "1.0 to 3.2 per cent")
EXTRA = [(36, 4.510), (79, 4.028), (157, 3.451), (231, 3.134)]
FIVE = [(0, 4.967), (50, 4.337), (100, 3.833), (150, 3.487), (200, 3.247)]
near((3 * 4.960 - 4.946) / 2, 4.967, 5e-4, "extension to 0")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.8, 4.9), gridspec_kw={"width_ratios": [1.2, 1]})
ax.plot([r - 0.5 for r in ROWS13], TAB13, "o-", color=TEAL, ms=7, lw=1.2, zorder=3)
ax.plot([r - 0.5 for r in ROWS13], ABS13, "s--", color=ORANGE, ms=6.5, lw=1.0, zorder=3)
ax.plot([r - 0.5 for r, v in EXTRA], [v for r, v in EXTRA], "o", ms=7, mfc="none", mec=INK, mew=1.4, zorder=4)
ax.plot([t for t, v in FIVE], [v for t, v in FIVE], "D", ms=7, color=YELLOW, zorder=4)
ax.text(100, 4.93, "Table I of the Account, 13 rows (teal)", fontsize=8.2, color=TEAL)
ax.text(100, 4.80, "abstract of 2 January 1849, same rows (orange squares)", fontsize=8.2, color=ORANGE)
ax.text(100, 4.67, "other rows read on the image: 36, 79, 157, 231 (open)", fontsize=8.2, color=INK)
ax.text(100, 4.54, "five values of (16.188), yellow diamonds", fontsize=8.2, color=YELLOW)
ax.set_xlim(-8, 240); ax.set_ylim(3.0, 5.25); ax.grid(color=GRID, lw=0.5); plain(ax)
ax.set_xlabel("$t$ (degrees of the air-thermometer; row $n$ stands at $t=n-\\frac{1}{2}$)", fontsize=9); ax.set_ylabel("$\\mu$ (foot-pounds for a thermic unit and a degree)", fontsize=9)
bx.bar(range(13), PCT13, width=0.6, color=ORANGE, zorder=2)
for i, p in enumerate(PCT13):
    bx.text(i, p + 0.05, f"+{p:.2f}", ha="center", va="bottom", fontsize=7.2, color=INK, rotation=90)
bx.set_xticks(range(13)); bx.set_xticklabels([str(r) for r in ROWS13], fontsize=7.6); bx.set_ylim(0, 4.3)
bx.set_xlabel("row of Table I", fontsize=9); bx.set_ylabel("abstract above Table I (per cent)", fontsize=9); bx.grid(axis="y", color=GRID, lw=0.5); plain(bx)
fig.tight_layout()
save(fig, "fig-mu.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. table43: the table of section 43 and the four C of Clausius (16.189), (16.207).
printed("| Air | 0°·5 | 4·377 (Carnot) | 4·960 | ·383 |")
printed("| Sulphuric ether | 35·5 (boiling point) | 4·478 (Clapeyron) | 4·510 | ·032 |")
printed("| Alcohol | 78·8 | 3·963 | 4·030 | ·071 |")
printed("| Water | 100 | 3·658 | 3·837 | ·179 |")
printed("| Essence of turpentine | 156·8 | 3·530 | 3·449 | −·081 |")
printed("Clausius's paper of 1850 prints $C=0.728$, 0.814, 0.855 and 0.952")
printed("it gives 0.7275, 0.8141, 0.8550 and 0.9512. The differences from Clausius's print are $-0.0005$, $+0.0001$, $0.0000$ and $-0.0008$")
printed("gives 0.7326, 0.8279, 0.8969 and 0.9294, which differ from Clausius's print by 0.0046, 0.0139, 0.0419 and 0.0226")
printed("(4.510, 4.030, 3.837, 3.449)")
printed("For the four values of the column of Clapeyron (4.478, 3.963, 3.658, 3.530)")
M43 = [("air, 0.5°", 0.5, 4.377, 4.960, 0.383, 0.583), ("ether, 35.5°", 35.5, 4.478, 4.510, 0.032, 0.032), ("alcohol, 78.8°", 78.8, 3.963, 4.030, 0.071, 0.067),
       ("water, 100°", 100.0, 3.658, 3.837, 0.179, 0.179), ("turpentine, 156.8°", 156.8, 3.530, 3.449, -0.081, -0.081)]
for lab, t, c, r, pd, rd in M43:
    near(r - c, rd, 6e-4, f"recomputed difference for {lab}")
near(4.960 - 1.395 * 3.2808, 0.383, 1e-3, "air: the printed difference is that of 4.960 and 4.577")
CL = [0.728, 0.814, 0.855, 0.952]; TT4 = [35.5, 78.8, 100.0, 156.8]
CR = [0.7275, 0.8141, 0.8550, 0.9512]; CC = [0.7326, 0.8279, 0.8969, 0.9294]
for t, (lab, tt_, c, r, pd, rd) in zip(range(4), M43[1:]):
    near(3.2808 / r, CR[t], 6e-5, f"C from the Regnault column, {lab}")
    near(3.2808 / c, CC[t], 6e-5, f"C from the Clapeyron column, {lab}")
for a, b, d in zip(CR, CL, (-0.0005, 0.0001, 0.0, -0.0008)):
    near(a - b, d, 6e-5, "C Regnault minus Clausius")
for a, b, d in zip(CC, CL, (0.0046, 0.0139, 0.0419, -0.0226)):
    near(a - b, d, 6e-5, "C Clapeyron minus Clausius")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.8, 4.8), gridspec_kw={"width_ratios": [1.15, 1]})
for i, (lab, t, c, r, pd, rd) in enumerate(M43):
    y = len(M43) - 1 - i
    ax.plot([c, r], [y, y], color=GRID, lw=1.4, zorder=1)
    ax.plot(c, y, "o", ms=9, color=ORANGE, zorder=3); ax.plot(r, y, "o", ms=9, color=TEAL, zorder=3)
    ax.text(5.95, y, "printed difference " + ("" if pd >= 0 else MINUS) + f"{abs(pd):.3f}", fontsize=8.4, va="center", ha="right", color=INK)
ax.plot([4.577], [len(M43) - 1], "x", ms=8, color=PINK, mew=1.6, zorder=4)
ax.text(4.577, len(M43) - 1 + 0.32, "4.577 = 1.395 × 3.2808", fontsize=8.2, color=PINK, ha="center")
ax.set_yticks(range(len(M43))); ax.set_yticklabels([m[0] for m in M43][::-1], fontsize=8.8)
ax.set_xlim(3.35, 5.98); ax.set_ylim(-0.6, len(M43) + 0.15); ax.grid(axis="x", color=GRID, lw=0.5); plain(ax)
ax.set_xlabel("$\\mu$ (orange: Carnot for air, Clapeyron for the vapours; teal: from Table I)", fontsize=8.6)
bx.plot(TT4, CL, "o-", color=YELLOW, ms=8, lw=1.2, zorder=3, label="Clausius, 1850: 0.728, 0.814, 0.855, 0.952")
bx.plot(TT4, CR, "s", ms=8, mfc="none", mec=TEAL, mew=1.6, zorder=4, label="3.2808 / $\\mu$ of the column of Table I")
bx.plot(TT4, CC, "^", ms=8, mfc="none", mec=ORANGE, mew=1.6, zorder=4, label="3.2808 / $\\mu$ of the column of Clapeyron")
bx.legend(loc="upper left", fontsize=8.2, frameon=False, labelcolor=INK)
bx.text(158, 0.745, "largest difference from the print:\nTable I column 0.0008, Clapeyron column 0.0419", fontsize=8.2, color=MUTED, ha="right")
bx.set_xlim(20, 165); bx.set_ylim(0.70, 1.0); bx.grid(color=GRID, lw=0.5); plain(bx)
bx.set_xlabel("temperature (degrees centigrade)", fontsize=9); bx.set_ylabel("$C$", fontsize=10)
fig.tight_layout()
save(fig, "fig-table43.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. fowey: the chain for the Fowey Consols engine (16.190) and the seven engines of Table A (16.192).
printed("125,089,000 foot-pounds of effect, for the consumption of one bushel or 94 lbs. of coals")
printed("$125\\,089\\,000/94=1\\,330\\,734$ foot-pounds per pound of coal, and $1\\,330\\,734/8.5=156\\,556.9$")
printed("The print has 156,556. It truncates and does not round")
printed("5. $156\\,556/618=253$ foot-pounds")
printed("The book finds 253.33.")
printed("their difference is 439.923")
printed("The book finds $253/440=57.5$ per cent, and $253.328/439.923=57.58$ per cent")
printed("| (1.) Fowey Consols | 1,330,734 | 156,556 | 253 | 57·5 |")
printed("| (2.) Taylor, United Mines | 1,042,553 | 122,653 | 198·4 | 45·1 |")
printed("| (3.) French, Lille | * * * * | 98,427 | 159 | 36·1 |")
printed("| (4.) English | 565,700 | 80,814 | 130·8 | 29·7 |")
printed("| (5.) Cornish average | 585,106 | 68,836 | 111·3 | 25·3 |")
printed("| (6.) Lancashire, 12 lb | 165,000 | 23,571 | 38·1 | 8·6 |")
printed("| (7.) Glasgow, expansion cylinders | 495,000 | 70,710 | 114·4 | 26 |")
near(125089000 / 94, 1330734, 0.5, "per pound of coal"); near(1330734 / 8.5, 156556.9, 0.05, "per pound of water")
near(156556 / 618, 253.33, 0.005, "per unit of heat"); near(253 / 440 * 100, 57.5, 0.05, "57.5 per cent"); near(156556 / 618 / 439.923 * 100, 57.58, 0.005, "57.58 per cent")
TA = [("(1.) Fowey Consols", 253.0, 57.5), ("(2.) Taylor, United Mines", 198.4, 45.1), ("(3.) French, Lille", 159.0, 36.1), ("(4.) English", 130.8, 29.7),
      ("(5.) Cornish average", 111.3, 25.3), ("(6.) Lancashire, 12 lb", 38.1, 8.6), ("(7.) Glasgow, expansion cylinders", 114.4, 26.0)]
for lab, v, p in TA:
    near(v / 440 * 100, p, 0.1, f"{lab}: per cent of 440")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(12.2, 5.2), gridspec_kw={"width_ratios": [0.95, 1.1]})
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
cy = [9.1, 7.3, 5.5, 3.7, 1.9]
box(ax, 5.0, cy[0], 9.2, 1.1, "reported in 1845: 125 089 000 foot-pounds\nfor a bushel, or 94 pounds, of coal", TEAL, 8.4)
box(ax, 5.0, cy[1], 9.2, 1.1, "÷ 94 = 1 330 734 per pound of coal;  ÷ 8.5 (steam per pound of coal)\n= 156 556.9 per pound of steam (print: 156,556)", ORANGE, 8.4)
box(ax, 5.0, cy[2], 9.2, 1.1, "÷ 618 units of heat for each pound of water\n= 253.33 foot-pounds per unit of heat (print: 253)", ORANGE, 8.4)
box(ax, 5.0, cy[3], 9.2, 1.1, "duty of a perfect engine, 140° to 30°:\nTable II, 582.981 − 143.058 = 439.923 (print: 440)", INK, 8.4)
box(ax, 5.0, cy[4], 9.2, 1.1, "253 / 440 = 57.5 per cent\n(253.328 / 439.923 = 57.58)", YELLOW, 8.4)
for a, b in zip(cy[:-1], cy[1:]):
    arrow(ax, 5.0, a - 0.58, 5.0, b + 0.58)
ax.text(5.0, 0.55, "Account, §57, p. 571: the figures of the engine are the print's and are not tested", fontsize=8.2, color=MUTED, ha="center")
for i, (lab, v, p) in enumerate(TA):
    y = len(TA) - 1 - i
    bx.barh(y, v, height=0.55, color=ORANGE if i == 0 else TEAL, zorder=2)
    bx.text(v + 6, y, f"{v:g} per unit of heat: {p:g} per cent", fontsize=8.6, va="center", color=INK)
bx.axvline(440, color=YELLOW, lw=1.3, ls="--"); bx.text(436, len(TA) - 0.1, "duty 440", fontsize=8.6, color=YELLOW, ha="right", va="bottom")
bx.set_yticks(range(len(TA))); bx.set_yticklabels([t[0] for t in TA][::-1], fontsize=8.6)
bx.set_xlim(0, 470); bx.set_ylim(-0.6, len(TA) + 0.1); bx.grid(axis="x", color=GRID, lw=0.5); plain(bx)
bx.set_xlabel("foot-pounds of work for each unit of heat, Table A (boiler 140°, condenser 30°)", fontsize=8.8)
fig.tight_layout()
save(fig, "fig-fowey.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. freezing: James Thomson's derivation (16.241) and the three inputs against modern values (16.260).
printed("$$ 4925\\times4.97\\times t=0.087\\times p,\\qquad t=\\frac{0.087\\,p}{4925\\times4.97}=3.5543\\times10^{-6}\\,p, \\tag{16.241}$$")
printed("the print's $\\cdot00000355\\times2120$ is $0.007526$ and the recomputed coefficient gives $0.007535$, and both round to $0.0075$")
printed("$\\Delta v=-0.087$ against $-0.0907$ (the ratio of the densities less one), $-4.1$ per cent; $\\mu=4.97$ against 5.128, $-3.1$ per cent; and $H=4925$ against 4973 thermic units")
printed("$-1.0$ per cent")
printed("the ratio of the print's inputs to the modern values is 0.9994")
printed("brings the recomputed 0.007535 to 1.0011 times the modern slope")
printed("gives a lowering of 0.00753 (or 0.00752) degree for each atmosphere")
near(0.087 / (4925 * 4.97), 3.5543e-6, 5e-11, "coefficient"); near(0.087 / (4925 * 4.97) * 2120, 0.007535, 5e-7, "0.007535")
near(0.00000355 * 2120, 0.007526, 5e-7, "0.007526")
rd, rm, rh = 0.087 / 0.0907, 4.97 / 5.128, 4925 / 4973
near(pct(0.087, 0.0907), -4.1, 0.06, "dv"); near(pct(4.97, 5.128), -3.1, 0.06, "mu"); near(pct(4925, 4973), -1.0, 0.06, "H")
near(rd / (rm * rh), 0.9994, 2e-4, "ratio of the inputs to the modern values")
# the modern slope: (1/999.84 - 1/916.7) m3 per kg, T = 273.15, L = 333.55 kJ/kg, 101 325 Pa per atmosphere
slope_modern = 273.15 * (1 / 916.7 - 1 / 999.84) / 333550.0 * 101325.0
near(slope_modern, 0.00753, 6e-5, "modern slope")
near(0.007535 / slope_modern, 1.0011, 6e-4, "recomputed slope against the modern one")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.8, 5.0), gridspec_kw={"width_ratios": [1.05, 1]})
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
fy = [9.0, 7.2, 5.4, 3.6, 1.8]
box(ax, 5.0, fy[0], 9.2, 1.1, "one stroke of the ice-engine, pressure p above the atmosphere:\nwork = 0.087 × p foot-pounds (rectangle of 0.087 foot by p)", TEAL, 8.4)
box(ax, 5.0, fy[1], 9.2, 1.1, "heat 4925 thermic units falls from 0° to −t°, at 4.97 foot-pounds\nfor one unit and one degree: work = 4925 × 4.97 × t", ORANGE, 8.4)
box(ax, 5.0, fy[2], 9.2, 1.1, "4925 × 4.97 × t = 0.087 × p\nt = 0.087 p / (4925 × 4.97) = 3.5543 × $10^{-6}$ p  (print: .00000355 p)", INK, 8.4)
box(ax, 5.0, fy[3], 9.2, 1.1, "one atmosphere = 2120 pounds on the square foot:\n3.5543 × $10^{-6}$ × 2120 = 0.007535 (print: .00000355 × 2120 = 0.007526)", ORANGE, 8.4)
box(ax, 5.0, fy[4], 9.2, 1.1, "both round to 0.0075 degree centigrade for each atmosphere\n(modern slope: 0.00753)", YELLOW, 8.4)
for a, b in zip(fy[:-1], fy[1:]):
    arrow(ax, 5.0, a - 0.58, 5.0, b + 0.58)
ax.text(5.0, 0.55, "Trans. RSE 16, p. 580: 4925 has no source; 1.087 is stated as known; 4.97 names no row of Table I", fontsize=8.2, color=MUTED, ha="center")
IN3 = [("volume change $\\Delta v$: 0.087 against 0.0907", pct(0.087, 0.0907), -4.1), ("coefficient $\\mu$: 4.97 against 5.128", pct(4.97, 5.128), -3.1),
       ("heat $H$: 4925 against 4973", pct(4925, 4973), -1.0)]
for i, (lab, v, pv) in enumerate(IN3):
    y = 2 - i
    bx.barh(y, pv, height=0.5, color=TEAL, zorder=2)
    bx.text(pv - 0.12, y, MINUS + f"{abs(pv):.1f} per cent", ha="right", va="center", fontsize=9, color=INK)
bx.set_yticks([2, 1, 0]); bx.set_yticklabels([i[0] for i in IN3], fontsize=8.6)
bx.axvline(0, color=INK, lw=0.8); bx.set_xlim(-6.6, 0.8); bx.set_ylim(-1.3, 2.6); bx.grid(axis="x", color=GRID, lw=0.5); plain(bx)
bx.text(-6.5, -0.85, "The lowering is proportional to $\\Delta v/(\\mu H)$, so the three errors work against each other:\nthe ratio of the print's inputs to the modern ones is 0.9994;\nwith 2120 for the atmosphere, 0.007535 is 1.0011 times the modern slope.", fontsize=8.4, color=MUTED, va="center")
bx.set_xlabel("input of James Thomson against the modern value of this book (per cent)", fontsize=8.8)
fig.tight_layout()
save(fig, "fig-freezing.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. test: William Thomson's test (16.244) to (16.246), (16.268).
printed("| 8.1 | 7½ | .106 / .10563 | .109 / .10935 | $-.003$ / $-.0037$ | $-3.4$ |")
printed("| 16.8 | 16½ | .232 / .23239 | .227 / .2268 | $+.005$ / $+.0056$ | $+2.5$ |")
printed("Then 7½ divisions are between $7.5/75=0.1000$ and $7.5/68=0.1103$ degree, and 16½ divisions between $0.2200$ and $0.2426$.")
printed("The band is $-5.3$ to $+4.4$ per cent of the centre value")
printed("the pressure that gives 7½ divisions is $7.5/(71\\times0.0135)=7.82$ atmospheres, and for 16½ divisions it is $17.21$ atmospheres, against the 8.1 and 16.8 \"estimated\": $-3.4$ and $+2.5$ per cent")
printed("has the slope $0.01368$ degree F ($0.00760$ degree C) for each atmosphere, 1.4 per cent above $0.0135$")
printed("8.1 and 16.8 atmospheres above one correspond to air columns of 1.319 and 0.674 inch")
printed("gives 0.35 and 1.32 atmospheres, that is 4.3 and 7.9 per cent of 8.1 and 16.8")
NN, KK = [8.1, 16.8], [7.5, 16.5]
obs = [k / 71 for k in KK]; th = [0.0135 * n for n in NN]
near(obs[0], 0.10563, 5e-6, "observed 1"); near(obs[1], 0.23239, 5e-6, "observed 2")
near(th[0], 0.10935, 5e-6, "theory 1"); near(th[1], 0.2268, 5e-6, "theory 2")
near(pct(obs[0], th[0]), -3.4, 0.05, "-3.4"); near(pct(obs[1], th[1]), 2.5, 0.05, "+2.5")
bands = [(k / 75, k / 68) for k in KK]
near(bands[0][0], 0.1000, 5e-5, "band 1 low"); near(bands[0][1], 0.1103, 5e-5, "band 1 high"); near(bands[1][0], 0.2200, 5e-5, "band 2 low"); near(bands[1][1], 0.2426, 5e-5, "band 2 high")
near(pct(bands[0][0], obs[0]), -5.3, 0.05, "band low per cent"); near(pct(bands[0][1], obs[0]), 4.4, 0.05, "band high per cent")
nimp = [k / (71 * 0.0135) for k in KK]
near(nimp[0], 7.82, 5e-3, "implied 7.82"); near(nimp[1], 17.21, 5e-3, "implied 17.21")
slope = sum(n * o for n, o in zip(NN, obs)) / sum(n * n for n in NN)
near(slope, 0.01368, 5e-6, "least squares slope"); near(slope * 5 / 9, 0.00760, 5e-6, "slope in degrees C"); near(pct(slope, 0.0135), 1.4, 0.05, "1.4 per cent")
L0 = 12.0
near(L0 / (NN[0] + 1), 1.319, 5e-4, "air column 1"); near(L0 / (NN[1] + 1), 0.674, 5e-4, "air column 2")
errn = [(n + 1) * 0.05 / (L0 / (n + 1)) for n in NN]
near(errn[0], 0.35, 0.006, "gauge error 1"); near(errn[1], 1.32, 0.006, "gauge error 2")
near(errn[0] / NN[0] * 100, 4.3, 0.06, "4.3 per cent"); near(errn[1] / NN[1] * 100, 7.9, 0.06, "7.9 per cent")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.8, 4.9), gridspec_kw={"width_ratios": [1.2, 1]})
xs = [0, 19]
ax.plot(xs, [0.0135 * x for x in xs], "-", color=TEAL, lw=1.4, zorder=2); ax.plot(xs, [slope * x for x in xs], ":", color=PINK, lw=1.2, zorder=2)
ax.text(19.0, 0.045, "teal line: the theory, 0.0135 $n$\npink dotted line: through the origin and the two\nreadings, 0.01368 $n$", color=TEAL, fontsize=8.2, ha="right", va="bottom")
for n_, o, (lo, hi), e, t_ in zip(NN, obs, bands, errn, th):
    ax.plot([n_, n_], [lo, hi], "-", color=ORANGE, lw=5, alpha=0.45, solid_capstyle="butt", zorder=2)
    ax.plot(n_, o, "o", ms=9, color=ORANGE, zorder=5)
    ax.plot(n_, t_, "D", ms=7, mfc="none", mec=TEAL, mew=1.6, zorder=5)
    ax.plot([n_ - e, n_ + e], [o, o], "-", color=INK, lw=1.2, zorder=4)
ax.text(8.1, 0.03, "7½ divisions\nat 8.1 atmospheres\n(.10563; theory .10935)", fontsize=8.2, color=ORANGE, ha="center", va="bottom")
ax.text(15.2, 0.1, "16½ divisions\nat 16.8 atmospheres\n(.23239; theory .2268)", fontsize=8.2, color=ORANGE, ha="center", va="bottom")
ax.text(0.4, 0.262, "orange bar: value of a division between 1/75 and 1/68 degree;\nwhite bar: gauge error of 0.05 inch in the air column, assumed by this book", fontsize=7.9, color=MUTED, va="top")
ax.set_xlim(0, 19.2); ax.set_ylim(0, 0.27); ax.grid(color=GRID, lw=0.5); plain(ax)
ax.set_xlabel("excess of pressure $n$ (atmospheres, as estimated)", fontsize=9); ax.set_ylabel("depression of the freezing point (degrees Fahrenheit)", fontsize=8.8)
for i, (e_, imp, pc) in enumerate(zip(NN, nimp, (-3.4, 2.5))):
    y = 1 - i
    bx.plot([e_, imp], [y, y], color=GRID, lw=1.4, zorder=1)
    bx.plot(e_, y, "o", ms=9, color=ORANGE, zorder=3); bx.plot(imp, y, "D", ms=8, color=TEAL, zorder=3)
    bx.text((e_ + imp) / 2, y + 0.18, f"{imp:.2f} against {e_:g}: " + ("+" if pc > 0 else MINUS) + f"{abs(pc):g} per cent", ha="center", fontsize=8.6, color=INK)
bx.set_yticks([1, 0]); bx.set_yticklabels(["first reading\n(7½ divisions)", "second reading\n(16½ divisions)"], fontsize=8.8)
bx.set_xlim(6.5, 18.5); bx.set_ylim(-0.6, 1.7); bx.grid(axis="x", color=GRID, lw=0.5); plain(bx)
bx.set_xlabel("pressure in atmospheres: estimated (orange dot); implied by the theory (teal diamond)", fontsize=8.6)
fig.tight_layout()
save(fig, "fig-test.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. note1851: the notes of 14 and 15 March 1851 (16.301) to (16.303).
printed("$$ 772\\times1.8=1389.6\\approx1390, \\tag{16.301}$$")
printed("and the three printed products agree with their factors: $820\\times1.8=1476$, $814\\times1.8=1465.2$, $760\\times1.8=1368$")
printed("1390 is 0.8 per cent above 1379 and 1.5 per cent above 1369, and 772 is 1.6 per cent above 760")
printed("1368.7")
printed("$$ 377.1=.2713\\times1390,\\qquad 253=.1820\\times1390=\\tfrac{1}{5.49}\\times1390, \\tag{16.302}$$")
printed("The old duty 440 is .3165 of 1390, so the new duty is 14.3 per cent below it")
printed("$$ \\frac{57.5\\times440}{377}=67.1\\ \\text{per cent}, \\tag{16.303}$$")
printed("The *Proceedings* of 30 April 1849 give 283 for the same engine and 439 for the duty, 64.5 per cent")
printed("a perfect engine between 140° and 30° would give $1400.7\\times(1-303.15/413.15)=372.9$ foot-pounds; the note's 377.1 is 1.1 per cent above that, 253 is 67.8 per cent of it, and the duty 440 is 18.0 per cent above it")
near(772 * 1.8, 1389.6, 1e-9, "772 x 1.8"); near(820 * 1.8, 1476, 1e-9, "820 x 1.8"); near(814 * 1.8, 1465.2, 1e-9, "814 x 1.8"); near(760 * 1.8, 1368, 1e-9, "760 x 1.8")
near(pct(1390, 1379), 0.8, 0.05, "0.8"); near(pct(1390, 1369), 1.5, 0.05, "1.5"); near(pct(772, 760), 1.6, 0.05, "1.6")
near(377.1 / 1390, 0.2713, 5e-5, ".2713"); near(253 / 1390, 0.1820, 5e-5, ".1820"); near(440 / 1390, 0.3165, 5e-5, ".3165")
near(pct(377.1, 440), -14.3, 0.05, "14.3 per cent below")
near(57.5 * 440 / 377, 67.1, 0.05, "67.1"); near(253 / 377 * 100, 67.1, 0.05, "253/377"); near(283 / 439 * 100, 64.5, 0.05, "283/439")
J = 778.17 * 1.8
D372 = J * (1 - 303.15 / 413.15)
near(J, 1400.7, 0.05, "J"); near(D372, 372.9, 0.05, "372.9"); near(pct(377.1, D372), 1.1, 0.05, "1.1"); near(253 / D372 * 100, 67.8, 0.05, "67.8"); near(pct(440, D372), 18.0, 0.05, "18.0")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.8, 4.9), gridspec_kw={"width_ratios": [1.15, 1]})
J3 = [("Joule, third series: 760 × 1.8", 1368.0, INK), ("Joule, second series: 814 × 1.8", 1465.2, INK), ("Joule, first series: 820 × 1.8", 1476.0, INK)]
for i, (lab, v, col) in enumerate(J3):
    y = 3 - i
    ax.plot(v, y, "o", ms=9, color=col, zorder=3)
    ax.text(v + 6, y, f"{v:g}", fontsize=9, va="center", color=col)
ax.axvspan(1369.0, 1379.0, color=TEAL, alpha=0.28, zorder=1)
ax.text(1374.0, 3.75, "expected by the Account:\nbetween 1369 and 1379", fontsize=8.4, color=TEAL, ha="center", va="center")
ax.plot(1389.6, 0.0, "D", ms=9, color=ORANGE, zorder=4)
ax.text(1394, 0.0, "note of 14 March 1851: 772 × 1.8 = 1389.6 (1390)", fontsize=8.4, va="center", color=ORANGE)
ax.text(1394, -0.5, "0.8 per cent above 1379, 1.5 per cent above 1369", fontsize=8.0, va="center", color=MUTED)
ax.set_yticks([3, 2, 1, 0]); ax.set_yticklabels([j[0] for j in J3] + ["note of 1851"], fontsize=8.6)
ax.set_xlim(1350, 1500); ax.set_ylim(-0.9, 4.3); ax.grid(axis="x", color=GRID, lw=0.5); plain(ax)
ax.set_xlabel("foot-pounds of work for a thermic unit centigrade", fontsize=9)
DU = [("253 / 440\n(Transactions of 1849)", 253 / 440 * 100, 57.5, ORANGE), ("283 / 439\n(Proceedings, 30 April 1849)", 283 / 439 * 100, 64.5, VIOLET),
      ("253 / 377\n(note of 15 March 1851)", 253 / 377 * 100, 67.1, TEAL), ("253 / 372.9\n(modern value of this book)", 253 / D372 * 100, 67.8, INK)]
for i, (lab, v, p, col) in enumerate(DU):
    y = 3 - i
    near(v, p, 0.06, f"{lab}")
    bx.barh(y, p, height=0.55, color=col, alpha=0.85, zorder=2)
    bx.text(p + 0.8, y, f"{p:g} per cent", fontsize=9.2, va="center", color=INK)
bx.set_yticks([3, 2, 1, 0]); bx.set_yticklabels([d[0] for d in DU], fontsize=8.2)
bx.set_xlim(0, 85); bx.set_ylim(-0.6, 3.6); bx.grid(axis="x", color=GRID, lw=0.5); plain(bx)
bx.set_xlabel("the Fowey Consols engine against four duties (per cent)", fontsize=9)
fig.tight_layout()
save(fig, "fig-note1851.svg")

print(f"assertions passed {N_ASSERT}")
if FAILS:
    print(f"{len(FAILS)} FAILED")
    for f in FAILS:
        print("  " + f)
    raise SystemExit(1)
print("PASS")
