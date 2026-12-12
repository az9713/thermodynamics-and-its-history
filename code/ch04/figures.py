"""Make the drawn figures of chapter 4 as SVG files in ch04/fig/fig-*.svg (dark page palette, as code/ch03/figures.py).
Usage: python -X utf8 code/ch04/figures.py      (PREVIEW=<folder> also writes PNG copies for a visual check)
Every number drawn here is a number printed in ch04/chapter04.md (the string CHAP below is its text without the comments and
without the figure blocks). Each one is recomputed here and asserted against the printed value, and the printed string itself is
asserted to stand in the chapter (function `printed`).
Tables are not typed again where a script of the chapter holds them: Robison's and Watt's tables against NIST (ep42_numbers.py),
the eleven rows of 1781 and the NIST latent heats (ep46_numbers.py), the volume ratios (ep48_numbers.py) are imported with their
output silenced; their own asserts run on import.
Four figures state that they are models or comparisons of this book in their captions (see ch04/FIGURES.md).
"""
import contextlib, importlib.util, io, math, os, pathlib, re
from datetime import date
from fractions import Fraction as F
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch04" / "fig"
OUT.mkdir(exist_ok=True)
_t = (ROOT / "ch04" / "chapter04.md").read_text(encoding="utf-8")
_t = re.sub(r"<figure id=.*?</figure>", "", _t, flags=re.S)
CHAP = re.sub(r"<!--.*?-->", "", _t, flags=re.S)
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK, BLUE = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6", "#60a5fa"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch04"})   # fixed ids: a rerun with no change rewrites no byte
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
    spec = importlib.util.spec_from_file_location(name, ROOT / "code" / "ch04" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod

# ---------------------------------------------------------------------------------------------------------
# Fig. timeline: dated events 1736 to 1822. Each event carries a string that must stand in the chapter.
EV = [  # (start, end or None, label, colour, string printed in the chapter)
 (date(1736, 1, 19), None, "19 Jan 1736: Watt born at Greenock", TEAL, "19 January 1736"),
 (date(1765, 4, 29), None, "29 Apr 1765: Watt to Lind (§4.1)", TEAL, "29 April 1765"),
 (date(1765, 8, 23), None, "23 Aug 1765: Watt to Roebuck, the trial (§4.1)", TEAL, "23 August 1765"),
 (date(1765, 10, 2), None, "2 Oct 1765: steam of one stroke, 125.8 ft³ (§4.1)", TEAL, "2 Oct. 1765"),
 (date(1769, 1, 5), None, "5 Jan 1769: Letters Patent (§4.3)", ORANGE, "5 January 1769"),
 (date(1769, 11, 28), None, "28 Nov 1769: Roebuck offers a third (§4.3)", ORANGE, "28 November 1769"),
 (date(1773, 5, 17), None, "17 May 1773: discharge of Roebuck's debt (§4.2)", TEAL, "17 May 1773"),
 (date(1775, 2, 14), None, "14 Feb 1775: Smeaton's estimate for Chacewater (§4.4)", VIOLET, "14 February 1775"),
 (date(1775, 5, 8), None, "8 May 1775: Watt to his father on the Act (§4.9)", ORANGE, "8 May 1775"),
 (date(1777, 8, 4), None, "4 Aug 1777: Watt meets a Hornblower at Chacewater (§4.5)", PINK, "4 August 1777"),
 (date(1778, 12, 12), None, "12 Dec 1778: Watt to Black from Redruth (§4.4)", TEAL, "12 December 1778"),
 (date(1781, 7, 13), None, "13 Jul 1781: Hornblower's patent (§4.5)", PINK, "13 July 1781"),
 (date(1781, 11, 19), None, "19 Nov 1781: Watt's letter on expansive working (§4.5)", TEAL, "19 November 1781"),
 (date(1782, 3, 12), None, "12 Mar 1782: Watt's patent (§4.5)", ORANGE, "12 March 1782"),
 (date(1783, 2, 13), None, "13 Feb 1783: Black's letter (§4.6)", BLUE, "13 February 1783"),
 (date(1784, 8, 27), None, "27 Aug 1784: the horse at 200 lb, letter 264 (§4.7)", TEAL, "27 August 1784"),
 (date(1786, 9, 23), None, "23 Sep 1786: 10 lb of coal a horse-hour (§4.7)", TEAL, "23 Sept. 1786"),
 (date(1787, 7, 1), None, "1 Jul 1787: Whitbread, 66 lb for 0.8 bushel (§4.7)", TEAL, "1 July 1787"),
 (date(1789, 11, 24), None, "24 Nov 1789: postscript on the volume of steam (§4.8)", TEAL, "24 November 1789"),
 (date(1792, 10, 28), None, "28 Oct 1792: Smeaton dies (§4.4)", VIOLET, "28 October 1792"),
 (date(1796, 12, 16), None, "16 Dec 1796: the trial of Bull (§4.9)", ORANGE, "16 December 1796"),
 (date(1799, 11, 26), None, "26 Nov 1799: Black dies (chapter 3)", BLUE, "26 November 1799"),
 (date(1809, 8, 17), None, "17 Aug 1809: Boulton dies (§4.4)", VIOLET, "17 August 1809"),
 (date(1814, 3, 26), None, "26 Mar 1814: Southern's letter (§4.10)", PINK, "26 March 1814"),
 (date(1819, 8, 19), None, "19 Aug 1819: Watt dies at Heathfield (§4.11)", TEAL, "19 August 1819"),
 (date(1822, 1, 1), date(1822, 12, 31), "1822: Robison's System, ed. Brewster, with Watt's notes (§4.11)", INK, "1822"),
]
for e in EV:
    printed(e[4])
check(len(EV) == 26 and EV[0][0].year == 1736 and EV[-1][0].year == 1822, "26 events, 1736 to 1822")
def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / 365.25
fig, ax = plt.subplots(figsize=(10.4, 9.6))
n = len(EV)
for i, (d0, d1, lab, col, _) in enumerate(EV):
    y = n - i
    x0 = yr(d0)
    if d1 is None:
        ax.plot(x0, y, "o", ms=7, color=col, mec=BG, mew=1.5, zorder=3)
        xe = x0
    else:
        x1 = yr(d1) + 1 / 365.25
        ax.add_patch(Rectangle((x0, y - 0.22), max(x1 - x0, 0.9), 0.44, color=col, alpha=0.85, lw=0, zorder=3))
        xe = x0 + max(x1 - x0, 0.9)
    ax.plot([x0, x0], [0.4, y], color=GRID, lw=0.6, zorder=1)
    if x0 < 1790:
        ax.text(xe + 1.2, y, lab, va="center", fontsize=9.2, color=INK)
    else:
        ax.text(x0 - 1.2, y, lab, va="center", ha="right", fontsize=9.2, color=INK)
ax.axhline(0.4, color=GRID, lw=1.5)
for t in range(1730, 1840, 10):
    ax.text(t, 0.05, str(t), ha="center", va="top", fontsize=10, color=MUTED)
    ax.plot([t, t], [0.4, 0.25], color=GRID, lw=1)
ax.set_xlim(1727, 1832); ax.set_ylim(-0.6, n + 2.6); ax.axis("off")
for k, (lab, col) in enumerate([("Watt's own letters and notes", TEAL), ("Patents and the Act", ORANGE), ("Smeaton, Boulton", VIOLET),
                                 ("Hornblower, Southern", PINK), ("Black", BLUE), ("the volume of 1822", INK)]):
    ax.text(1729 + 52 * (k % 2), n + 2.4 - 0.75 * (k // 2), "● " + lab, color=col, fontsize=9.6)
save(fig, "fig-timeline.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. stroke: the steam of one stroke on Roebuck's engine (§A of ep41_numbers.py): 125.8 ft^3 of steam, 29.0423 ft^3 of cylinder.
V_st = F(629, 5)                       # 125 4/5 solid feet
d_, ell = F(8, 3), F(26, 5)
V_cyl = math.pi * float(d_) ** 2 / 4 * float(ell)
ns = float(V_st) / V_cyl
near(V_st, 125.8, 1e-12, "125 4/5"); near(V_cyl, 29.0423, 5e-5, "cylinder"); near(ns, 4.332, 5e-4, "4.332 cylinder volumes")
near(1 - 1 / ns, 0.769, 5e-4, "0.769"); near(1 / ns, 0.231, 5e-4, "0.231")
for s in ("125.8", "29.0423", "4.332", "0.769", "0.231"):
    printed(s)
fig, ax = plt.subplots(figsize=(10.2, 2.7))
ax.barh([0], [1], color=TEAL, height=0.5, alpha=0.85, edgecolor=BG)
ax.barh([0], [ns - 1], left=[1], color=ORANGE, height=0.5, alpha=0.85, edgecolor=BG)
ax.text(0.5, 0, "one cylinder-full\n0.231 of the stroke", ha="center", va="center", fontsize=9.4, color=BG)
ax.text(1 + (ns - 1) / 2, 0, "the steam beyond one cylinder-full: 0.769 of the stroke (3.332 cylinder volumes)", ha="center", va="center", fontsize=9.6, color=BG)
for xx in range(0, 5):
    ax.plot([xx, xx], [-0.34, -0.28], color=MUTED, lw=1); ax.text(xx, -0.4, str(xx), ha="center", va="top", fontsize=9.4, color=MUTED)
ax.plot([ns, ns], [-0.3, 0.3], color=INK, lw=1.2); ax.text(ns, 0.34, "4.332 = 125.8 / 29.0423", ha="center", fontsize=9.6, color=INK)
ax.set_xlim(-0.1, 4.7); ax.set_ylim(-0.95, 0.75); ax.axis("off")
ax.text(2.2, -0.82, "volume of steam of one stroke, in cylinder volumes (29.0423 ft³ each)", ha="center", fontsize=9.2, color=MUTED)
save(fig, "fig-stroke.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. pressure tables: Robison's table (p. 29), Watt's Table IV (p. 34) and Table I (p. 32) against NIST (§A, §B, §D of ep42_numbers.py).
e42 = load("ep42_numbers")
check(len(e42.ROB) == 25 and len(e42.IV) == 36 and len(e42.TI) == 9, "25, 36 and 9 rows")
near(min(e42.rr.values()), 0.403, 5e-4, "Robison min"); near(max(e42.rr.values()), 1.112, 5e-4, "Robison max")
near(min(e42.ivr), 0.919, 5e-4, "IV min"); near(max(e42.ivr), 0.982, 5e-4, "IV max")
near(min(e42.r0), 0.344, 5e-4, "I min"); near(max(e42.r0), 0.990, 5e-4, "I max"); near(min(e42.r1), 0.802, 5e-4, "I+0.2 min"); near(max(e42.r1), 1.003, 5e-4, "I+0.2 max")
for s in ("0.403", "1.112", "0.919", "0.982", "0.344", "0.990", "0.802", "1.003"):
    printed(s)
fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(12.6, 4.2), sharey=True)
a1.plot(list(e42.rr), list(e42.rr.values()), "o-", color=TEAL, ms=4.5, lw=1)
a1.set_title("Robison's table (p. 29), 25 rows", fontsize=10, color=INK)
a1.text(41, 0.44, "0.403 at 40 °F", fontsize=8.6, color=TEAL); a1.text(214, 1.135, "1.112 at 260 °F", fontsize=8.6, color=TEAL, ha="right")
a2.plot(list(e42.IV), e42.ivr, "o-", color=ORANGE, ms=4, lw=1)
a2.set_title("Watt's Table IV (p. 34), 36 rows", fontsize=10, color=INK)
a2.text(215, 0.84, "0.919 to 0.982:\nall 36 below NIST", fontsize=8.8, color=ORANGE)
a3.plot([t for t, e in e42.TI], e42.r0, "o-", color=VIOLET, ms=5, lw=1, label="as printed")
a3.plot([t for t, e in e42.TI], e42.r1, "s--", color=PINK, ms=5, lw=1, label="with 0.2 inch added")
a3.set_title("Watt's Table I (p. 32), 9 rows", fontsize=10, color=INK); a3.legend(frameon=False, fontsize=8.6, loc="lower right")
for a in (a1, a2, a3):
    a.axhline(1, color=MUTED, lw=1, ls="--"); a.set_xlabel("heat of the steam, °F"); a.grid(color=GRID, lw=0.4); plain(a)
a1.set_ylim(0.3, 1.2); a1.set_ylabel("printed elasticity / NIST pressure")
fig.subplots_adjust(wspace=0.08)
save(fig, "fig-pressure-tables.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. cut-off: f(c) = c(1 + ln(1/c)) and g(c) = 1 + ln(1/c) (§A of ep45_numbers.py), and Watt's sum of twenty ordinates.
cc = np.linspace(0.04, 1.0, 400)
f_ = lambda c: c * (1 + np.log(1 / c)); g_ = lambda c: 1 + np.log(1 / c)
val = {F(1, 4): (float(f_(0.25)), float(g_(0.25))), F(1, 3): (float(f_(1 / 3)), float(g_(1 / 3))), F(1, 2): (float(f_(0.5)), float(g_(0.5)))}
near(val[F(1, 4)][0], 0.5966, 5e-5, "f(1/4)"); near(val[F(1, 3)][0], 0.6995, 5e-5, "f(1/3)"); near(val[F(1, 2)][0], 0.8466, 5e-5, "f(1/2)")
near(val[F(1, 4)][1], 2.386, 5e-4, "g(1/4)"); near(val[F(1, 3)][1], 2.099, 5e-4, "g(1/3)"); near(val[F(1, 2)][1], 1.693, 5e-4, "g(1/2)")
ords = [F(1)] * 5 + [F(5, k) for k in range(6, 21)]
near(sum(ords) / 20, 0.5786, 5e-5, "Watt's mean of twenty ordinates")
for s in ("0.5966", "0.6995", "0.8466", "2.386", "2.099", "1.693", "0.5786"):
    printed(s)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.3))
a1.plot(cc, f_(cc), color=TEAL, lw=2, label=r"$f(c) = c\,(1+\ln(1/c))$")
a1.axhline(0.5, color=MUTED, lw=1, ls=":"); a1.text(0.05, 0.515, "one half (Watt: 'more than one-half')", fontsize=8.8, color=MUTED)
a1.axhline(float(sum(ords) / 20), color=PINK, lw=1.2, ls="--"); a1.text(0.63, 0.52, "Watt's sum: 0.5786", fontsize=8.8, color=PINK)
for c, (fv, gv) in val.items():
    a1.plot(float(c), fv, "o", color=ORANGE, ms=7, mec=BG)
    a1.text(float(c) + (0.015 if c != F(1, 4) else 0.0), fv - (0.055 if c != F(1, 4) else 0.21), f"c = {c}: {fv:.4f}", fontsize=8.8, color=ORANGE)
a1.set_xlabel("c, the fraction of the stroke with steam admitted"); a1.set_ylabel("mean pressure / admission pressure"); a1.set_xlim(0, 1.02); a1.set_ylim(0, 1.05)
a1.legend(frameon=False, fontsize=9, loc="upper left"); a1.grid(color=GRID, lw=0.5); plain(a1)
a2.plot(cc, g_(cc), color=VIOLET, lw=2, label=r"$g(c) = f(c)/c = 1+\ln(1/c)$")
for c, (fv, gv) in val.items():
    a2.plot(float(c), gv, "o", color=ORANGE, ms=7, mec=BG); a2.text(float(c) + 0.02, gv + 0.06, f"c = {c}: {gv:.3f}", fontsize=8.8, color=ORANGE)
a2.plot(1, 1, "o", color=INK, ms=6, mec=BG); a2.text(0.98, 1.1, "c = 1: 1", fontsize=8.8, color=INK, ha="right")
a2.set_xlabel("c"); a2.set_ylabel("work per unit of steam / work of full admission"); a2.set_xlim(0, 1.02); a2.set_ylim(0.8, 4.4)
a2.legend(frameon=False, fontsize=9, loc="upper right"); a2.grid(color=GRID, lw=0.5); plain(a2)
save(fig, "fig-cutoff.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. duty: the duties of §4.4 (§D of ep44_numbers.py), in millions of pound-feet of water per bushel of coal.
RHO, BU = F(125, 2), 84
HPW = 33000
d_watt = F(500000) * RHO * BU / 112
d_sm = F(232937) * 60 / 65 * BU
d_hull = F(10) * HPW * 60 / 90 * BU
d_haw = F(406000) * RHO * BU / 112
d_lb = F(40) * HPW * 60 / F("7.56")
d_40 = F(40) * HPW * 60 / 4
near(d_watt / 1e6, 23.4375, 1e-9, "Watt 23.44"); near(d_sm / 1e6, 18.0616, 5e-5, "Smeaton Birmingham 18.06"); near(d_hull / 1e6, 18.48, 5e-6, "Hull")
near(d_haw / 1e6, 19.03125, 5e-6, "Hawkesbury"); near(d_lb / 1e6, 10.4762, 5e-5, "Long Benton"); near(d_40 / 1e6, 19.8, 1e-9, "40-horse engine")
for s in ("23.44", "18.06", "18.48", "19.03", "10.48", "19.8", "24 to 32 millions"):
    printed(s)
DU = [("Watt's proposal of 1778 (Farey): 500,000 ft³ for 112 lb", d_watt, TEAL), ("Smeaton, Birmingham canal engine, 1778", d_sm, ORANGE),
      ("Smeaton, Hull, 1779", d_hull, ORANGE), ("Hawkesbury, 1778", d_haw, ORANGE), ("Long Benton, a Newcomen engine of 40 hp", d_lb, PINK),
      ("the 40-horse engine of p. 145 (4 bushels an hour)", d_40, VIOLET)]
fig, ax = plt.subplots(figsize=(10.4, 4.3))
ax.axvspan(24, 32, color=VIOLET, alpha=0.15, lw=0)
ax.text(28, len(DU) + 0.55, "Watt's note: '24 to 32 millions' (no year, no mine)", fontsize=8.8, color=VIOLET, ha="center")
for i, (nm, v, col) in enumerate(DU):
    y = len(DU) - i
    ax.plot(float(v) / 1e6, y, "o", color=col, ms=9, mec=BG)
    ax.text(float(v) / 1e6 + 0.5, y, f"{float(v) / 1e6:.2f}", fontsize=9, va="center", color=col)
    ax.text(8.6, y, nm, fontsize=8.8, va="center", ha="right", color=INK)
ax.set_xlim(8.7, 33.5); ax.set_ylim(0.3, len(DU) + 1.1); ax.set_yticks([]); ax.set_xlabel("duty D_u, millions of lb of water raised one foot by one bushel of coal (84 lb) [definition by this book]")
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.5)
save(fig, "fig-duty.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. heat of steam: the eleven rows of 1781 and the comparison with NIST (§B, §D of ep46_numbers.py).
e46 = load("ep46_numbers")
L11 = [float(r[6]) for r in e46.T1781]
near(float(e46.mean_all), 945.0964, 5e-5, "mean of eleven"); near(float(e46.mean_9), 949.9067, 5e-5, "mean of nine")
near(e46.hfg(212), 970.72, 0.005, "NIST L at 212"); near(e46.hfg(146), 1010.77, 0.005, "NIST L at 146"); near(float(e46.exact_L), 1006.7977, 5e-5, "vacuum chain")
for s in ("945.10", "949.907", "970.7", "1006.79", "1010.77", "945.3"):
    printed(s)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.6, 4.5), gridspec_kw={"width_ratios": [1.15, 1]})
for r, v in zip(e46.T1781, L11):
    out = r[0] in (2, 11)
    a1.plot(r[0], v, "o", color=PINK if out else TEAL, ms=8, mec=BG)
a1.axhline(float(e46.mean_all), color=TEAL, lw=1.2, ls="--", label="mean of 11: 945.10")
a1.axhline(float(e46.mean_9), color=ORANGE, lw=1.2, ls="--", label="mean of 9 (without rows 2 and 11, in pink): 949.907")
a1.axhline(e46.hfg(212), color=INK, lw=1.4, label="NIST at 212 °F: 970.7 [assumption: Btu per lb as degrees]")
a1.set_xlim(0.4, 11.6); a1.set_xticks(range(1, 12)); a1.set_xlabel("experiment of 1781 (p. 7), row number"); a1.set_ylabel("latent heat L, column VIII (degrees)"); a1.set_ylim(915, 1010)
a1.legend(frameon=False, fontsize=8.2, loc="upper left")
a1.grid(color=GRID, lw=0.5); plain(a1)
TT = [70, 146, 212, 229, 270, 295]
a2.plot(TT, [e46.hfg(t) for t in TT], "o-", color=INK, lw=1.4, ms=5, label="NIST L(T) [assumption]")
a2.plot([212], [float(e46.mean_all)], "o", color=TEAL, ms=9, mec=BG, label="eleven experiments, 212 °F: 945.10")
a2.plot([146], [float(e46.exact_L)], "s", color=ORANGE, ms=9, mec=BG, label="vacuum experiment 1783, 146 °F: 1006.79")
a2.plot([70], [1000], "^", color=VIOLET, ms=9, mec=BG, label="'about 1000' at 70 °F")
tt = np.linspace(60, 300, 50); a2.plot(tt, float(e46.CW) - tt, color=PINK, lw=1.1, ls="--", label="Watt's rule L + T = 1157.10")
a2.set_xlabel("heat of the steam T, °F"); a2.set_ylabel("latent heat L (degrees)"); a2.legend(frameon=False, fontsize=8, loc="lower left"); a2.grid(color=GRID, lw=0.5); plain(a2)
a2.set_ylim(840, 1100)
save(fig, "fig-heat-rows.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. horse: the rating of the horse and the three engines (§A, §C of ep47_numbers.py).
MILE = (5000, 5280, 5300)
rate = [F(5, 2) * m / 60 * 150 for m in MILE]
check(rate == [31250, 33000, 33125], "31,250 / 33,000 / 33,125")
w84 = F(200) * F(3, 2) * 5280 / 60
check(w84 == 26400, "26,400")
for s in ("31,250", "33,000", "33,125", "26,400"):
    printed(s)
def hp(d, L, Nn, p=7, k=1):
    return p * math.pi * d ** 2 / 4 * L * Nn * k / 33000
ENG = [("40", 31.5, 7, 17.5), ("20", 23.75, 5, 21.5), ("10", 17.5, 4, 25)]
k1 = [hp(d, L, N_) for _, d, L, N_ in ENG]; k2 = [hp(d, L, N_, k=2) for _, d, L, N_ in ENG]
near(k1[0], 20.25, 0.005, "20.25"); near(k2[0], 40.50, 0.005, "40.50"); near(k1[1], 10.10, 0.005, "10.10"); near(k2[1], 20.20, 0.005, "20.20")
near(k1[2], 5.10, 0.005, "5.10"); near(k2[2], 10.20, 0.005, "10.20")
for s in ("40.50", "20.20", "10.20", "20.25", "10.10", "5.10"):
    printed(s)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw={"width_ratios": [1, 1.15]})
lab1 = ["note p. 145\nmile of 5000 ft", "note p. 145\nmile of 5280 ft", "note p. 145\nmile of 5300 ft", "letter 264, 1784\n200 lb at 1½ mi/h"]
v1 = [float(r) for r in rate] + [float(w84)]
a1.bar(range(4), v1, color=[TEAL, TEAL, TEAL, ORANGE], width=0.6)
for k, v in enumerate(v1):
    a1.text(k, v + 400, f"{v:,.0f}", ha="center", fontsize=9, color=INK)
a1.set_xticks(range(4)); a1.set_xticklabels(lab1, fontsize=8.2); a1.set_ylim(0, 36500); a1.set_ylabel("horse's rating, lb·ft a minute")
a1.axhline(33000, color=MUTED, lw=1, ls=":"); a1.grid(axis="y", color=GRID, lw=0.5); plain(a1)
x = np.arange(3)
a2.bar(x - 0.28, [40, 20, 10], width=0.26, color=MUTED, label="printed horse power")
a2.bar(x, k1, width=0.26, color=PINK, label="computed, single strokes (k = 1)")
a2.bar(x + 0.28, k2, width=0.26, color=TEAL, label="computed, double strokes (k = 2)")
for k in range(3):
    a2.text(k, k1[k] + 0.8, f"{k1[k]:.2f}", ha="center", fontsize=8.4, color=PINK); a2.text(k + 0.3, k2[k] + 0.8, f"{k2[k]:.2f}", ha="center", fontsize=8.4, color=TEAL)
a2.set_xticks(x); a2.set_xticklabels(["40-horse engine", "20-horse engine", "10-horse engine"], fontsize=9); a2.set_ylabel("horse power, 33,000 lb·ft a minute")
a2.legend(frameon=False, fontsize=8.6, loc="upper right"); a2.grid(axis="y", color=GRID, lw=0.5); plain(a2); a2.set_ylim(0, 48)
fig.subplots_adjust(wspace=0.22)
save(fig, "fig-horse.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. volume of steam: the ratio R of the volume of steam to the volume of the water (§A to §E of ep48_numbers.py).
e48 = load("ep48_numbers")
Rh, Rc = e48.R_hot(212), e48.R_cold(212)
near(Rh, 1601.6, 0.05, "R_hot(212)"); near(Rc, 1673.1, 0.05, "R_cold(212)")
r5 = float(e48.r5); near(r5, 2669.4, 0.05, "Beighton on his data")
fl = {k: float(v) for k, v in e48.flask.items()}
near(fl[F(0)], 1859.375, 1e-3, "flask f=0"); printed("1859"); near(float(e48.r_b), 1701.4, 0.05, "flask 1701.4"); near(float(e48.r_a), 1801.5, 0.05, "1801.5")
for s in ("1601.6", "1673.1", "13,338", "2669.4", "14,000", "1800", "1701.4", "1801.5", "1.032", "1.004", "1.012", "0.981", "0.935", "0.931"):
    printed(s)
VL = [("Desaguliers 1744: 14,000", 14000, None), ("Beighton 1744, as printed: 13,338", 13338, None), ("Beighton on his own data: 2669.4", r5, None),
      ("Watt 1789: 1800", 1800, None), ("Watt's flask: 17 1/2 oz, 4 1/4 gr: 1801.5", float(e48.r_a), None),
      ("Watt's flask, same fraction after 17 and 4: 1701.4 to 1859", None, (float(e48.r_b), fl[F(0)]))]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.4), gridspec_kw={"width_ratios": [1.5, 1]})
a1.axvspan(Rh, Rc, color=ORANGE, alpha=0.25, lw=0)
a1.text(Rh * 1.04, len(VL) + 0.75, "NIST at 212 °F: 1601.6 (own heat) to 1673.1 (cold water, 62.5 lb/ft³)", fontsize=8.6, color=ORANGE, ha="left")
for i, (nm, v, rng) in enumerate(VL):
    y = len(VL) - i
    if rng:
        a1.hlines(y, rng[0], rng[1], color=TEAL, lw=7, alpha=0.6); xx = rng[1]
    else:
        a1.plot(v, y, "o", color=TEAL, ms=8, mec=BG); xx = v
    a1.text(500, y + 0.32, nm, fontsize=8.6, va="center", ha="left", color=INK)
a1.set_xscale("log"); a1.set_xlim(480, 24000); a1.set_ylim(0.3, len(VL) + 1.4); a1.set_yticks([])
a1.set_xlabel("R, volume of the steam over volume of the water (log scale)")
a1.xaxis.set_major_locator(matplotlib.ticker.FixedLocator([1000, 2000, 5000, 10000])); a1.xaxis.set_major_formatter(matplotlib.ticker.FixedFormatter(["1000", "2000", "5000", "10000"]))
a1.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
for s in ("left", "top", "right"):
    a1.spines[s].set_visible(False)
a1.grid(axis="x", color=GRID, lw=0.5)
rowsS = e48.rows
TS = [r[0] for r in rowsS]
rh = [r[2] / e48.R_hot(r[0]) for r in rowsS]; rc = [r[2] / e48.R_cold(r[0]) for r in rowsS]
check([round(v, 3) for v in rh][:3] != [] and [round(v, 2) for v in rh] == [1.03, 1.0, 1.01] and [round(v, 3) for v in rc] == [0.981, 0.935, 0.931], "Southern ratios")
xx = np.arange(3)
a2.bar(xx - 0.19, rh, width=0.35, color=ORANGE, label="own-heat convention, v_g / v_f")
a2.bar(xx + 0.19, rc, width=0.35, color=TEAL, label="cold-water convention, v_g x 62.5")
for k in range(3):
    a2.text(k - 0.19, rh[k] + 0.012, f"{rh[k]:.3f}", ha="center", fontsize=8.4, color=ORANGE); a2.text(k + 0.19, rc[k] + 0.012, f"{rc[k]:.3f}", ha="center", fontsize=8.4, color=TEAL)
a2.axhline(1, color=MUTED, lw=1, ls="--"); a2.set_xticks(xx); a2.set_xticklabels([f"{t} °F\nR = {p}" for t, p in zip(TS, (1208, 588, 404))], fontsize=8.8)
a2.set_ylim(0.8, 1.2); a2.set_ylabel("Southern's printed R / NIST"); a2.legend(frameon=False, fontsize=8, loc="upper left"); a2.grid(axis="y", color=GRID, lw=0.5); plain(a2)
fig.subplots_adjust(wspace=0.12)
save(fig, "fig-volume.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. two rules: Southern's values of 1814 against Watt's rule L + T = 1157.10, the constant 945.3 and NIST (§C, §E of ep410_numbers.py).
Ts3 = [229, 270, 295]
S1 = [928, 974, 961]; S2 = [942, 942, 950]
CWv = float(e46.CW)
near(CWv, 1157.10, 0.005, "C_W")
check([round(CWv - t, 1) for t in Ts3] == [928.1, 887.1, 862.1], "Watt's rule at 229, 270, 295")
check([round(e46.hfg(t), 1) for t in Ts3] == [959.9, 932.4, 914.5], "NIST L at 229, 270, 295")
for s in ("928.1", "887.1", "862.1", "945.3", "959.9", "932.4", "914.5", "1157.10"):
    printed(s)
fig, ax = plt.subplots(figsize=(9.6, 5.0))
tt = np.linspace(215, 305, 50)
ax.plot(tt, CWv - tt, color=PINK, lw=1.6, ls="--", label="Watt's rule, L = 1157.10 − T")
ax.axhline(945.3, color=ORANGE, lw=1.6, ls="-.", label="Southern's constant, L = 945.3 (the book's reading of his phrase)")
ax.plot(TT[3:], [e46.hfg(t) for t in TT[3:]], "o-", color=INK, lw=1.4, ms=6, label="NIST L(T) [assumption]")
ax.plot([212] + Ts3, [e46.hfg(212)] + [e46.hfg(t) for t in Ts3], "-", color=INK, lw=1.4)
ax.plot(Ts3, S1, "x", color=BLUE, ms=9, mew=2, label="Southern, first set: 928, 974, 961")
ax.plot(Ts3, S2, "o", color=TEAL, ms=8, mec=BG, label="Southern, second set, corrected: 942, 942, 950")
ax.plot([212], [float(e46.mean_all)], "s", color=VIOLET, ms=8, mec=BG, label="Watt's eleven experiments, 212 °F: 945.10")
for t, a_, b_ in zip(Ts3, S2, [CWv - t for t in Ts3]):
    ax.text(t + 1.5, b_ - 6, f"{b_:.1f}", fontsize=8.4, color=PINK)
ax.set_xlim(205, 305); ax.set_ylim(840, 1000); ax.set_xlabel("heat of the steam T, °F"); ax.set_ylabel("latent heat L (degrees)")
ax.legend(frameon=False, fontsize=8.2, loc="lower left"); ax.grid(color=GRID, lw=0.5); plain(ax)
save(fig, "fig-two-rules.svg")

print("figures.py PASS; asserts", N_ASSERT)
