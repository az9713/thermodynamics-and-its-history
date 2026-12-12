"""Make the drawn figures of chapter 6 as SVG files in ch06/fig/fig-*.svg (dark page palette, as code/ch05/figures.py).
Usage: python -X utf8 code/ch06/figures.py      (PREVIEW=<folder> also writes PNG copies for a visual check)
Every number drawn here is a number printed in ch06/chapter06.md (the string CHAP below is its text without the comments and
without the figure blocks). Each one is recomputed here and asserted against the printed value, and the printed string itself is
asserted to stand in the chapter (function `printed`).
Where a script of the chapter holds the data, it is imported and its own checks run on import or by its section functions:
ep64_numbers.py (Monge, sections s2 and s3). The other tables are typed here from the chapter text and recomputed.
The figures say in their captions that they are drawn by this book (see ch06/FIGURES.md).
"""
import contextlib, importlib.util, io, os, pathlib, re
from datetime import date
from fractions import Fraction as F
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch06" / "fig"
OUT.mkdir(exist_ok=True)
_t = (ROOT / "ch06" / "chapter06.md").read_text(encoding="utf-8")
_t = re.sub(r"<figure id=.*?</figure>", "", _t, flags=re.S)
CHAP = re.sub(r"<!--.*?-->", "", _t, flags=re.S)
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK, BLUE = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6", "#60a5fa"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch06"})   # fixed ids: a rerun with no change rewrites no byte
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
def printed_line(prefix, who):
    """A line of the chapter starts with prefix and holds `who` in its first 260 characters."""
    hits = [l for l in CHAP.split("\n") if l.startswith(prefix)]
    check(len(hits) >= 1 and any(who in h[:260] for h in hits), f"line {prefix!r} with {who!r}")
def save(fig, name):
    fig.savefig(OUT / name, format="svg", bbox_inches="tight", facecolor=BG, metadata={"Date": None})
    if os.environ.get("PREVIEW"):
        fig.savefig(pathlib.Path(os.environ["PREVIEW"]) / name.replace(".svg", ".png"), dpi=80, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
def plain(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "code" / "ch06" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod

# ---------------------------------------------------------------------------------------------------------
# Fig. timeline: dated events 1781 to 1789. Each event carries a string that must stand in the chapter.
EV = [  # (date, label, colour, string printed in the chapter)
 (date(1781, 4, 18), "18 Apr 1781: Warltire's letter, the copper flask (§6.1)", ORANGE, "18 April 1781"),
 (date(1782, 11, 28), "28 Nov 1782: Blagden at the eudiometer, Hampstead; a diary seen through a biography (§6.1)", TEAL, "28 November 1782"),
 (date(1783, 1, 16), "16 Jan 1783: Cavendish's eudiometer paper read (§6.1)", TEAL, "16 January 1783"),
 (date(1783, 4, 26), "26 Apr 1783: Watt's letter to Priestley (§6.2)", ORANGE, "26 April 1783"),
 (date(1783, 4, 28), "28 Apr 1783: death of Lord Charles Cavendish (§6.1)", TEAL, "28 April 1783"),
 (date(1783, 6, 23), "23 Jun 1783: Watt withdraws his paper (§6.2)", ORANGE, "23 June 1783"),
 (date(1783, 6, 24), "24 Jun 1783: the experiment in which the water was weighed (§6.3)", PINK, "24 June 1783"),
 (date(1783, 11, 26), "26 Nov 1783: Watt to De Luc, the Thoughts on the Constituent Parts of Water (§6.6)", ORANGE, "26 Nov. 1783"),
 (date(1784, 1, 15), "15 Jan 1784: Cavendish's paper read at the Royal Society (§6.5)", TEAL, "15 January 1784"),
 (date(1784, 4, 21), "21 Apr 1784: memoir of Meusnier and Lavoisier read at Paris (§6.7)", PINK, "21 April 1784"),
 (date(1784, 4, 22), "22 Apr 1784: Watt's letter to Priestley read (§6.2)", ORANGE, "22 April 1784"),
 (date(1784, 5, 5), "5 May 1784: Blagden elected Secretary of the Royal Society (§6.6)", VIOLET, "5 May 1784"),
 (date(1785, 6, 2), "2 Jun 1785: Cavendish's second paper on air read (§6.8)", TEAL, "2 June 1785"),
 (date(1788, 10, 26), "26 Oct 1788: first of the two days of the powder trial at Essonnes (§6.9)", PINK, "26 Oct. 1788"),
 (date(1789, 3, 1), "Mar 1789: the Traité on sale; 1 March is the book's reference day, not a date of a source (§6.9)", PINK, "March 1789"),
]
for e in EV:
    printed(e[3])
check(len(EV) == 15 and EV[0][0].year == 1781 and EV[-1][0].year == 1789, "15 events, 1781 to 1789")
check([e[0] for e in EV] == sorted(e[0] for e in EV), "events in date order")
for s in ("Wednesday", "Thursday", "Saturday"):
    printed(s)
check(date(1781, 4, 18).strftime("%A") == "Wednesday" and date(1782, 11, 28).strftime("%A") == "Thursday" and date(1783, 4, 26).strftime("%A") == "Saturday", "weekdays")
def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / 365.25
fig, ax = plt.subplots(figsize=(10.4, 7.2))
n = len(EV)
for i, (d0, lab, col, _) in enumerate(EV):
    y = n - i
    x0 = yr(d0)
    ax.plot(x0, y, "o", ms=7, color=col, mec=BG, mew=1.5, zorder=3)
    ax.plot([x0, x0], [0.4, y], color=GRID, lw=0.6, zorder=1)
    if x0 < 1785:
        ax.text(x0 + 0.25, y, lab, va="center", fontsize=9.0, color=INK)
    else:
        ax.text(x0 - 0.25, y, lab, va="center", ha="right", fontsize=9.0, color=INK)
ax.axhline(0.4, color=GRID, lw=1.5)
for t in range(1781, 1790):
    ax.text(t, 0.05, str(t), ha="center", va="top", fontsize=10, color=MUTED)
    ax.plot([t, t], [0.4, 0.25], color=GRID, lw=1)
ax.set_xlim(1779.6, 1790.6); ax.set_ylim(-0.6, n + 2.0); ax.axis("off")
for k, (lab, col) in enumerate([("Cavendish and Blagden", TEAL), ("Watt", ORANGE), ("Lavoisier, Monge, Meusnier", PINK), ("Royal Society office", VIOLET)]):
    ax.text(1780.0 + 5.0 * (k % 2), n + 1.8 - 0.8 * (k // 2), "● " + lab, color=col, fontsize=9.6)
save(fig, "fig-timeline.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. eudiometer: the table of p. 131 (6.13): test by the first method against standard, with the least-squares line of the book.
STD = [4.8, 3.61, 2.39, 2.39, 1.00, 1.00, .75, .5, .25, .0]
TST = [5.02, 3.72, 2.55, 2.45, 1.11, 1.08, .81, .57, .32, .07]
check(len(STD) == len(TST) == 10, "ten entries")
slope, icpt = np.polyfit(STD, TST, 1)
res = [t - (icpt + slope * s) for s, t in zip(STD, TST)]
near(icpt, 0.058, 5e-4, "intercept 0.058"); near(slope, 1.0258, 5e-5, "slope 1.0258"); near(max(abs(r) for r in res), 0.060, 5e-4, "largest departure 0.060")
check(int(np.argmax(np.abs(res))) == 3, "the largest departure is the 2.45 entry")
near(5.02 - 4.8, 0.22, 1e-9, ".22 at 4.8"); near(0.07 - 0.0, 0.07, 1e-9, ".07 at .0")
for s in ("0.058 + 1.0258", "0.060", "1.082", ".22 at 4.8", ".07 at .0", "2.45 (middle bottle)", "5.02", "3.72", "2.55 (large bottle)"):
    printed(s)
fig, ax = plt.subplots(figsize=(7.4, 4.8))
xs = np.linspace(-0.1, 5.0, 50)
ax.plot(xs, icpt + slope * xs, color=ORANGE, lw=1.4, label=r"line of the book: test = 0.058 + 1.0258 standard")
ax.plot(xs, xs, color=GRID, lw=1, ls="--", label="test = standard")
ax.plot(STD, TST, "o", color=TEAL, ms=8, mec=BG, label="the ten entries of the table of p. 131")
ax.annotate("2.39, 2.45 (middle bottle):\nthe largest departure, 0.060", xy=(2.39, 2.45), xytext=(2.65, 1.35), fontsize=8.8, color=PINK,
            arrowprops=dict(arrowstyle="-", color=PINK, lw=0.8))
ax.annotate("standard 1.00: 1.11 and 1.08,\nmean of the 60 days 1.082", xy=(1.0, 1.095), xytext=(1.5, 0.35), fontsize=8.8, color=TEAL,
            arrowprops=dict(arrowstyle="-", color=TEAL, lw=0.8))
ax.set_xlabel("standard of the air"); ax.set_ylabel("test, first method"); ax.set_xlim(-0.1, 5.0); ax.set_ylim(-0.1, 5.4)
ax.legend(frameon=False, fontsize=8.6, loc="upper left"); ax.grid(color=GRID, lw=0.5); plain(ax)
save(fig, "fig-eudiometer.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. monge: the run of Monge, Mezieres 1783: weights of the gases, the corrected total and the products (ep64_numbers.py s2, s3).
e64 = load("ep64_numbers")
e64.s2(); e64.s3()
check(not e64.FAILS, "ep64 checks: " + "; ".join(e64.FAILS))
p64 = e64.pinte()
wi, wd_ = e64.V_I * p64["inflam"], e64.V_D * p64["dephlog"]
near(float(wi), 442.03, 5e-3, "442.03"); near(float(wd_), 1786.53, 5e-3, "1786.53"); near(float(wi + wd_), 2228.56, 5e-3, "2228.56")
corr_printed, liq, rest = 2187.56, 1917.1, 171.91
near(corr_printed - liq - rest, 98.55, 5e-3, "shortfall 98.55"); near(98.55 / 2187.56 * 100, 4.51, 5e-3, "4.51 per cent")
near(liq + rest, 2089.01, 5e-3, "2089.01")
for s in ("442.03", "1786.53", "2228.56", "2187.56", "1917.1", "171.91", "2089.01", "98.55", "4.51 per cent", "2187.92"):
    printed(s)
fig, ax = plt.subplots(figsize=(9.6, 4.6))
ax.barh([3], [442.03], color=PINK, height=0.5, left=0); ax.barh([3], [1786.53], color=TEAL, height=0.5, left=442.03)
ax.text(221, 3, "inflammable air\n442.03", ha="center", va="center", fontsize=8.2, color=BG)
ax.text(442.03 + 893, 3, "dephlogisticated air 1786.53", ha="center", va="center", fontsize=9, color=BG)
ax.text(2228.56 + 30, 3, "sum 2228.56", va="center", fontsize=9, color=INK)
ax.barh([2], [corr_printed], color=BLUE, height=0.5); ax.text(corr_printed + 30, 2, "corrected for the barometer: printed 2187.56 (computed 2187.92)", va="center", fontsize=8.8, color=INK)
ax.barh([1], [liq], color=ORANGE, height=0.5); ax.barh([1], [rest], left=liq, color=VIOLET, height=0.5)
ax.text(liq / 2, 1, "liquor 1917.1", ha="center", va="center", fontsize=9, color=BG)
ax.text(liq + rest + 30, 1.0, "extracted air 171.91 (end 2089.01)", va="center", fontsize=8.8, color=INK)
ax.plot([2089.01, 2187.56], [1.45, 1.45], color=PINK, lw=3); ax.text(2140, 1.62, "98.55 missing = 4.51 per cent", fontsize=8.8, color=PINK, ha="center")
ax.set_yticks([3, 2, 1]); ax.set_yticklabels(["weights of the\ntwo gases", "corrected\ntotal", "products"], fontsize=9)
ax.set_xlim(0, 3300); ax.set_ylim(0.45, 3.5); ax.set_xlabel("grains, poids de marc"); ax.grid(axis="x", color=GRID, lw=0.5)
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.tick_params(axis="y", length=0)
save(fig, "fig-monge.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. ratios: the ratio of the 135 grains of water to the weight of the two airs, 12 cases (6.137), (6.138).
GAM, NINF = 135, 8410
READ = {"A": (500000, 1250000), "B": (297600, 744000), "C": (142857, 357143)}
CASES = [(800, 1.0), (800, 1.1247), (850, 1.0), (850, 1.1247)]
PRINT = {"A": [0.363, 0.329, 0.382, 0.346], "B": [0.610, 0.552, 0.641, 0.581], "C": [1.270, 1.150, 1.336, 1.211]}
rat = {}
for k, (Vi, Vc) in READ.items():
    rat[k] = []
    for da, dv in CASES:
        Mi, Md = Vi / NINF, 0.2 * Vc * dv / da
        rat[k].append(GAM / (Mi + Md))
    for got, want in zip(rat[k], PRINT[k]):
        near(got, want, 6e-4, f"reading {k} ratio")
near(500000 / NINF, 59.45, 5e-3, "Mi A"); near(0.2 * 1250000 / 800, 312.5, 1e-9, "Md A"); near(500000 / NINF + 312.5, 371.95, 5e-3, "371.95")
near(297600 / NINF + 0.2 * 744000 / 800, 221.39, 5e-3, "221.39"); near(142857 / NINF + 0.2 * 357143 / 800, 106.27, 5e-3, "106.27")
near(371.95 / 106.27, 3.50, 5e-3, "3.50")
check(min(min(v) for v in rat.values()) > 0.3285 and max(max(v) for v in rat.values()) < 1.3365, "range 0.329 to 1.336")
for s in ("0.363", "0.329", "0.382", "0.346", "0.610", "0.552", "0.641", "0.581", "1.270", "1.150", "1.336", "1.211", "371.95", "106.27", "3.50"):
    printed(s)
fig, ax = plt.subplots(figsize=(8.4, 4.2))
cols = {"A": TEAL, "B": VIOLET, "C": ORANGE}
labs = ["800, 1", "800, 1.1247", "850, 1", "850, 1.1247"]
for j, k in enumerate("ABC"):
    xs_ = np.arange(4) + (j - 1) * 0.26
    ax.bar(xs_, rat[k], width=0.24, color=cols[k], label=f"reading {k}")
    for x_, v in zip(xs_, rat[k]):
        ax.text(x_, v + 0.02, f"{v:.3f}", ha="center", fontsize=7.4, color=INK, rotation=90, va="bottom")
ax.axhline(1.0, color=PINK, lw=1.2, ls="--"); ax.text(-0.45, 1.02, "ratio 1: water equal to the two airs", fontsize=8.4, color=PINK, ha="left", va="bottom")
ax.set_xticks(range(4)); ax.set_xticklabels(labs, fontsize=9); ax.set_xlabel(r"premise $d_a$, $d_v$   ($N$ = 8410)")
ax.set_ylabel(r"$\Gamma/(M_i + M_d)$, with $\Gamma$ = 135 grains"); ax.set_ylim(0, 1.75); ax.legend(frameon=False, fontsize=8.8, loc="upper left")
ax.grid(axis="y", color=GRID, lw=0.5); plain(ax)
save(fig, "fig-ratios.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. shares: shares of hydrogen in water, as the chapter lists them (N3 and (6.193)); the modern reference is the book's [assumption].
mod_ = 2 * 1.008 / (2 * 1.008 + 15.999) * 100
near(mod_, 11.19, 5e-3, "11.19"); near(100 / 6, 16.7, 5e-2, "1/6"); near(100 / 7, 14.3, 5e-2, "1/7"); near(442.03 / 2228.56 * 100, 19.8, 5e-2, "19.8")
near(0.13133727 * 100, 13.13, 5e-3, "13.13")
SH = [("Lavoisier, Mém. 1781 p. 474 (§6.3)", 13.13, TEAL, "13.13 per cent"), ("Meusnier, Mém. 1781, one sixth (§6.7)", 16.7, ORANGE, "16.7 per cent"),
      ("Meusnier, Mém. 1781, one seventh (§6.7)", 14.3, ORANGE, "14.3 per cent"), ("Monge, from his weights (§6.4), computed by this book", 19.8, PINK, "19.8 per cent"),
      ("Traité, tome 1 p. 100 (§6.9)", 15.0, VIOLET, "15 per cent"), ("modern reference, [assumption] H 1.008, O 15.999", 11.19, MUTED, "11.19 per cent")]
for _, _, _, s in SH:
    printed(s)
printed("0.13133727")
fig, ax = plt.subplots(figsize=(9.2, 3.9))
for i, (nm, v, c, _) in enumerate(SH):
    y = len(SH) - i
    ax.barh(y, v, color=c, height=0.55); ax.text(v + 0.2, y, f"{v:g} per cent", va="center", fontsize=9, color=INK)
    ax.text(-0.3, y, nm, va="center", ha="right", fontsize=8.8, color=INK)
ax.set_xlim(0, 24); ax.set_ylim(0.3, len(SH) + 0.7); ax.set_yticks([]); ax.set_xlabel("share of hydrogen in the weight of water, per cent")
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.5)
save(fig, "fig-shares.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. fermentation: out minus in, by element, in the table of the Traite (p. 144 against p. 148); the sum is 510 livres each side.
ONCE, GROS = 576, 72
LIV = 16 * ONCE
def og(l, o, g, gr):
    return F(l) * LIV + o * ONCE + g * GROS + F(str(gr))
ROWS = [("oxygène", og(411, 12, 6, "1.36"), og(409, 10, 0, 54), "19963.36"), ("hydrogène", og(69, 6, 0, "8.70"), og(71, 8, 6, 66), "20073.30"),
        ("carbone", og(28, 12, 4, 59), og(28, 12, 5, 59), "72"), ("azote", og(0, 0, 5, "2.94"), og(0, 0, 2, 37), "181.94")]
dif = [float(b - a) for _, a, b, _ in ROWS]
for (nm, a, b, s), d in zip(ROWS, dif):
    printed(s); near(abs(d), float(F(s)), 5e-3, "out minus in " + nm)
near(sum(dif), 0.0, 5e-3, "the four differences sum to 0")
check(float(sum(a for _, a, _, _ in ROWS)) == 510 * LIV and float(sum(b for _, _, b, _ in ROWS)) == 510 * LIV, "both sides total 510 livres")
check(dif[0] < 0 and dif[1] > 0 and dif[2] > 0 and dif[3] < 0, "signs of the table")
printed("510 l"); printed("510 livres")
fig, ax = plt.subplots(figsize=(8.2, 3.9))
cc = [PINK if d < 0 else TEAL for d in dif]
ax.bar(range(4), dif, color=cc, width=0.55)
for k, (d, (nm, _, _, s)) in enumerate(zip(dif, ROWS)):
    ax.text(k, d + (700 if d >= 0 else -700), f"{d:+.2f}".replace(".00", "").replace("-", "−") + " grains", ha="center", va="bottom" if d >= 0 else "top", fontsize=9, color=INK)
ax.axhline(0, color=MUTED, lw=1)
ax.set_xticks(range(4)); ax.set_xticklabels([f"“{r[0]}”" for r in ROWS], fontsize=10)
ax.set_ylim(-26000, 26000); ax.set_ylabel("out minus in, grains (poids de marc)")
ax.text(1.5, -23500, "the four differences sum to 0: 510 livres in, 510 livres out", ha="center", fontsize=8.8, color=MUTED)
ax.set_axisbelow(True); ax.grid(axis="y", color=GRID, lw=0.5); plain(ax)
save(fig, "fig-fermentation.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. letters: the dated letters and readings of §6.6, by date, coloured by sender. Each entry is a line of the chapter list.
LT = [  # (date, short label, kind, line prefix in the chapter, string in that line)
 (date(1783, 4, 26), "Watt to Priestley", "W", "- **26 Apr. 1783 (Saturday).**", "Watt wrote to Priestley"),
 (date(1783, 11, 26), "Watt to De Luc", "W", "- **26 Nov. 1783 (Wednesday).**", "Watt wrote to De Luc"),
 (date(1783, 12, 1), "Watt to Kirwan", "W", "- **1 Dec. 1783 (Monday).**", "Watt to Kirwan"),
 (date(1783, 12, 13), "Kirwan to Watt", "O", "- **13 Dec. 1783 (Saturday).**", "Kirwan to Watt"),
 (date(1783, 12, 30), "Watt to De Luc", "W", "- **30 Dec. 1783 (Tuesday).**", "Watt to De Luc"),
 (date(1784, 2, 9), "De Luc to Watt", "O", "- **9 Feb. 1784 (Monday).**", "De Luc, in London, to Watt"),
 (date(1784, 2, 22), "Watt to De Luc", "W", "- **22 Feb. 1784 (Sunday).**", "Watt to De Luc"),
 (date(1784, 3, 1), "De Luc to Watt", "O", "- **1 Mar. 1784 (Monday).**", "De Luc to Watt"),
 (date(1784, 3, 6), "Watt to De Luc", "W", "- **6 Mar. 1784 (Saturday).**", "Watt to De Luc"),
 (date(1784, 4, 4), "Watt to De Luc", "W", "- **4 Apr. 1784 (Sunday).**", "Watt to De Luc"),
 (date(1784, 4, 12), "Watt to De Luc", "W", "- **12 Apr. 1784 (Monday).**", "Watt to De Luc"),
 (date(1784, 4, 15), "Banks to Watt", "O", "- **15 Apr. 1784 (Thursday).**", "Banks to Watt"),
 (date(1784, 4, 17), "Watt to De Luc and Banks", "W", "- **17 Apr. 1784 (Saturday).**", "Watt to De Luc and to Banks"),
 (date(1784, 4, 22), "letter to Priestley read", "R", "- **22 Apr. 1784 (Thursday).**", "is read at the Royal Society"),
 (date(1784, 4, 29), "letter to De Luc read", "R", "- **29 Apr. 1784 and 6 May 1784 (Thursdays).**", "The letter to De Luc is read on the 29th"),
 (date(1784, 5, 6), "its Sequel read", "R", "- **29 Apr. 1784 and 6 May 1784 (Thursdays).**", "its Sequel"),
 (date(1784, 5, 15), "Watt to Fry", "W", "- **15 May 1784 (Saturday).**", "Watt to Fry"),
 (date(1784, 5, 25), "Blagden to Watt", "O", "- **25 May 1784 (Tuesday).**", "Blagden to Watt"),
 (date(1784, 5, 27), "Watt to Blagden", "W", "- **27 May 1784 (Thursday).**", "Watt to Blagden"),
 (date(1784, 5, 31), "Watt to Robison", "W", "- **31 May 1784 (Monday).**", "Watt to Robison"),
 (date(1784, 6, 6), "Watt to De Luc", "W", "- **6 June 1784 (Sunday).**", "Watt to De Luc"),
 (date(1784, 8, 9), "Blagden (9 and 11 Aug.)", "O", "- **9 Aug. 1784 (Monday) and 11 Aug. 1784 (Wednesday).**", "Blagden"),
 (date(1784, 11, 11), "Watt to Black", "W", "- **11 Nov. 1784 (Thursday).**", "Watt to Black"),
]
for d0, lab, kind, pre, who in LT:
    printed_line(pre, who)
    wd = d0.strftime("%A")
    check(wd in pre, f"weekday of {d0} in the printed prefix")
check([e[0] for e in LT] == sorted(e[0] for e in LT), "letters in date order")
printed("362 days"); printed("105 days")
check((date(1784, 4, 22) - date(1783, 4, 26)).days == 362 and (date(1784, 4, 29) - date(1784, 1, 15)).days == 105, "362 and 105 days")
colk = {"W": ORANGE, "O": TEAL, "R": PINK}
fig, ax = plt.subplots(figsize=(10.0, 7.4))
n = len(LT)
t0 = date(1783, 4, 1)
for i, (d0, lab, kind, _, _) in enumerate(LT):
    y = n - i
    x0 = (d0 - t0).days
    ax.plot(x0, y, "o", ms=7, color=colk[kind], mec=BG, mew=1.2, zorder=3)
    ax.plot([x0, x0], [0.2, y], color=GRID, lw=0.5, zorder=1)
    txt = f"{d0.day} {d0.strftime('%b')} {d0.year}, {d0.strftime('%a')}: {lab}"
    if x0 < 300:
        ax.text(x0 + 6, y, txt, va="center", fontsize=8.6, color=INK)
    else:
        ax.text(x0 - 6, y, txt, va="center", ha="right", fontsize=8.6, color=INK)
ax.axhline(0.2, color=GRID, lw=1.5)
for m_ in (date(1783, 5, 1), date(1783, 7, 1), date(1783, 9, 1), date(1783, 11, 1), date(1784, 1, 1), date(1784, 3, 1), date(1784, 5, 1), date(1784, 7, 1), date(1784, 9, 1), date(1784, 11, 1)):
    ax.text((m_ - t0).days, -0.15, m_.strftime("%b %Y"), ha="center", va="top", fontsize=8.4, color=MUTED)
    ax.plot([(m_ - t0).days] * 2, [0.2, 0.05], color=GRID, lw=1)
ax.set_xlim(-60, 620); ax.set_ylim(-1.0, n + 2.0); ax.axis("off")
for k, (lab, col) in enumerate([("Watt writes", ORANGE), ("another person writes", TEAL), ("read at the Royal Society", PINK)]):
    ax.text(-50 + 190 * k, n + 1.4, "● " + lab, color=col, fontsize=9.4)
save(fig, "fig-letters.svg")

print("figures.py PASS; asserts", N_ASSERT)
