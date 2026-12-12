"""Make the drawn figures of chapter 3 as SVG files in ch03/fig/fig-*.svg (dark page palette, as code/ch02/figures.py).
Usage: python -X utf8 code/ch03/figures.py      (PREVIEW=<folder> also writes PNG copies for a visual check)
Every number drawn here is a number printed in the episode drafts ch03/ep31.md ... ch03/ep310.md (the string CHAP below is
their text with the comments removed; the assembled ch03/chapter03.md has the same text). Each one is recomputed here and
asserted against the printed value, and the printed string itself is asserted to stand in the drafts (function `printed`).
The tables are not typed again where a script of the chapter holds them: Newton's table and the oil volumes (ep31_numbers.py),
Martine's four tables (ep34_numbers.py), Richmann's Tables I and II and Exps. III to IX (ep35_numbers.py) are imported with their
output silenced; their own asserts run on import.
Four figures are schematics or models of this book and say so in their captions: the particle box of Bernoulli (not drawn),
the cooling curves of Martine (fits of (3.71)), the warming of the water glass of Black (Newton's rule, (3.137)), and Irvine's
Z(r) of (3.230).
"""
import contextlib, importlib.util, io, os, pathlib, re
from datetime import date
from fractions import Fraction as F
from math import exp, log, pi
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch03" / "fig"
OUT.mkdir(exist_ok=True)
EPS = [ROOT / "ch03" / f"ep3{k}.md" for k in range(1, 11)]
CHAP = re.sub(r"<!--.*?-->", "", "\n".join(p.read_text(encoding="utf-8") for p in EPS) + "\n" + (ROOT / "ch03" / "chapter03.md").read_text(encoding="utf-8"), flags=re.S)
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK, BLUE = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6", "#60a5fa"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch03"})   # fixed ids: a rerun with no change rewrites no byte
N_ASSERT = 0
def check(c, label):
    global N_ASSERT
    assert c, "FAILED: " + label
    N_ASSERT += 1
def near(a, b, tol, label):
    check(abs(float(a) - float(b)) <= tol, f"{label}: {float(a)} vs {b}")
def printed(s, label=None):
    """The string s stands in the drafts (comments removed)."""
    check(s in CHAP, f"not printed in the drafts: {label or s!r}")
def save(fig, name):
    fig.savefig(OUT / name, format="svg", bbox_inches="tight", facecolor=BG, metadata={"Date": None})
    if os.environ.get("PREVIEW"):
        fig.savefig(pathlib.Path(os.environ["PREVIEW"]) / name.replace(".svg", ".png"), dpi=80, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
def plain(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "code" / "ch03" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod

# ---------------------------------------------------------------------------------------------------------
# Fig. timeline: dated events 1701 to 1805. Each event carries a string that must stand in the drafts.
EV = [  # (start, end or None, label, colour, string printed in the drafts)
 (date(1701, 1, 1), date(1701, 12, 31), "1701: Scala graduum caloris, Phil. Trans. 22, no. 270 (§3.1)", TEAL, "1701"),
 (date(1702, 6, 28), None, "28 Jun 1702: Amontons's memoir read at Paris (§3.1)", TEAL, "28 June 1702"),
 (date(1703, 1, 1), date(1703, 12, 31), "1703: Amontons, remarks on the scale (§3.1)", TEAL, "1703"),
 (date(1721, 3, 13), date(1721, 3, 15), "13 to 15 Mar 1721 NS: Fahrenheit's water below 32 (§3.2)", ORANGE, "13, 14 and 15 March 1721"),
 (date(1723, 1, 1), date(1723, 12, 31), "1723: Taylor, Phil. Trans. 32, p. 291 (§3.2)", ORANGE, "1723"),
 (date(1724, 1, 1), date(1724, 12, 31), "1724: Fahrenheit's papers, Phil. Trans. 33 (§3.2)", ORANGE, "1724"),
 (date(1730, 1, 1), date(1730, 12, 31), "1730: Réaumur, Mém. Acad. Sci. (Units, §3.1)", ORANGE, "1730"),
 (date(1732, 1, 5), None, "5 Jan 1732 NS: Bernoulli's coldest air at St Petersburg (§3.3)", VIOLET, "5 January 1732"),
 (date(1732, 1, 1), date(1732, 12, 31), "1732: Boerhaave, Elementa chemiae, Leiden (§3.2)", ORANGE, "1732"),
 (date(1738, 1, 1), date(1738, 12, 31), "1738: Bernoulli, Hydrodynamica, Strasbourg (§3.3)", VIOLET, "1738"),
 (date(1739, 1, 1), date(1739, 12, 31), "1739: Krafft's experiments (§3.5)", VIOLET, "1739"),
 (date(1740, 1, 1), date(1740, 12, 31), "1740: Martine, Essays Medical and Philosophical (§3.4)", PINK, "1740"),
 (date(1744, 10, 19), None, "19 Oct 1744: Richmann's formula (§3.5)", VIOLET, "19 October 1744"),
 (date(1750, 1, 1), date(1750, 12, 31), "1750: Richmann in Novi Comm. Petrop. 1 (§3.5)", VIOLET, "1750"),
 (date(1753, 7, 26), None, "26 Jul 1753 OS: Richmann killed (§3.5)", VIOLET, "26 July 1753"),
 (date(1755, 5, 1), None, "1 May 1755: Cullen's footnote (§3.6)", BLUE, "May 1. 1755"),
 (date(1755, 6, 5), None, "5 Jun 1755: footnote of Black's paper, printed 1756 (§3.6)", BLUE, "June 5. 1755"),
 (date(1757, 1, 1), date(1759, 12, 31), "1757-58 or 1758-59: Black's first latent-heat lectures (§3.7)", BLUE, "1757-58"),
 (date(1760, 3, 28), None, "28 Mar 1760: Robison's date of Black's paper on the scale (§3.7)", BLUE, "28th of March 1760"),
 (date(1762, 4, 23), None, "23 Apr 1762: Black's paper in the Glasgow club, by Robison (§3.7)", BLUE, "23 April 1762"),
 (date(1762, 10, 4), None, "4 Oct 1762: first experiment on steam (§3.8)", BLUE, "4th October 1762"),
 (date(1764, 10, 9), None, "9 Oct 1764: the distillation with Irvine (§3.8)", BLUE, "9 October 1764"),
 (date(1770, 1, 1), date(1770, 12, 31), "1770: An Enquiry into the General Effects of Heat, London (§3.9)", INK, "1770"),
 (date(1772, 1, 1), date(1772, 12, 31), "1772: Wilcke's paper, Swedish Academy (§3.9)", INK, "1772"),
 (date(1780, 3, 9), None, "9 Mar 1780: Watt writes to Black (§3.10)", BLUE, "9 March 1780"),
 (date(1780, 3, 15), None, "15 Mar 1780: Black answers (§3.10)", BLUE, "15 March 1780"),
 (date(1783, 5, 1), None, "1 May 1783: Cavendish's paper read (§3.9)", INK, "1 May 1783"),
 (date(1799, 11, 26), None, "26 Nov 1799: Black dies (§3.10)", BLUE, "26 November 1799"),
 (date(1803, 4, 7), None, "7 Apr 1803: dedication of Robison's Lectures (§3.10)", BLUE, "7 April 1803"),
 (date(1805, 1, 1), date(1805, 12, 31), "1805: Irvine's Essays; Robison's death at the end of January (§3.10)", BLUE, "1805"),
]
for e in EV:
    printed(e[4])
check(len(EV) == 30 and EV[0][0].year == 1701 and EV[-1][0].year == 1805, "30 events, 1701 to 1805")
def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / 365.25
fig, ax = plt.subplots(figsize=(10.4, 10.6))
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
    if x0 < 1745:
        ax.text(xe + 1.2, y, lab, va="center", fontsize=9.4, color=INK)
    else:
        ax.text(x0 - 1.2, y, lab, va="center", ha="right", fontsize=9.4, color=INK)
ax.axhline(0.4, color=GRID, lw=1.5)
for t in range(1700, 1810, 10):
    ax.text(t, 0.05, str(t), ha="center", va="top", fontsize=10, color=MUTED)
    ax.plot([t, t], [0.4, 0.25], color=GRID, lw=1)
ax.set_xlim(1698, 1807); ax.set_ylim(-0.6, n + 2.6); ax.axis("off")
for k, (lab, col) in enumerate([("Newton, Amontons", TEAL), ("Taylor, Fahrenheit, Réaumur, Boerhaave", ORANGE), ("Bernoulli, Krafft, Richmann", VIOLET),
                                 ("Martine", PINK), ("Cullen, Black, Robison, Irvine, Watt", BLUE), ("Enquiry, Wilcke, Cavendish", INK)]):
    ax.text(1699 + 55 * (k % 2), n + 2.4 - 0.75 * (k // 2), "● " + lab, color=col, fontsize=9.6)
save(fig, "fig-timeline.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. scales: the fixed points of the scales of 1701 to 1776, each as the source prints it, on one axis from the freezing to the
# boiling of water; and Newton's printed multiples of body heat against column 1 (§D of ep31_numbers.py).
for s in ("calor quo aqua incipit gelu rigescere", "sal ammoniac", "mouth or armpit", "1000", "1080", "Celsius nannte den Siedepunkt 0", "boiling water 100",
          "73 pouces", "51½ pouces", "fere triplo", "sextuplo", "octuplo", "duodecuplo", "sexdecim vel septemdecim"):
    printed(s)
printed("1742"); printed("1776")
e31 = load("ep31_numbers")
def pct(v, frz, boil):
    return 100.0 * (v - frz) / (boil - frz)
SC = [  # (title, [(value, label, y in per cent of freezing-to-boiling)], note)
 ("Newton\n1701", [(0, "0 freezing", pct(0, 0, 33)), (12, "12 body", pct(12, 0, 33)), (33, "33 boils", 100.0)], "oil"),
 ("Amontons\n1703", [(F(103, 2), "51½ freezing", 0.0), (54, "54 tempéré", pct(54, F(103, 2), 73)), (73, "73 boiling", 100.0)], "pouces,\nmercury"),
 ("Fahrenheit\n1724", [(0, "0 salt", pct(0, 32, 212)), (32, "32 ice", 0.0), (96, "96 man", pct(96, 32, 212)), (212, "212 boiling", 100.0)], ""),
 ("Réaumur\n1730", [(0, "0 freezing", 0.0), (80, "80 boiling", 100.0)], "spirit of wine"),
 ("Celsius\n1742", [(100, "100 freezing", 0.0), (0, "0 boiling", 100.0)], "reversed"),
 ("Wilcke\n1776", [(0, "0 ice", 0.0), (100, "100 boiling", 100.0)], "Swedish"),
]
near(pct(12, 0, 33), 36.36, 0.01, "Newton body heat"); near(pct(96, 32, 212), 35.56, 0.01, "Fahrenheit 96 at 35.56 per cent")
near(pct(54, F(103, 2), 73), 11.63, 0.01, "Amontons tempere")
near(pct(0, 32, 212), -17.78, 0.01, "Fahrenheit 0")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.6, 6.2), gridspec_kw={"width_ratios": [1.75, 1]})
cols = [TEAL, TEAL, ORANGE, ORANGE, PINK, VIOLET]
for k, ((title, pts, note), col) in enumerate(zip(SC, cols)):
    x = 1.35 * k
    ys = [p[2] for p in pts]
    a1.plot([x, x], [min(ys), max(ys)], color=col, lw=3, alpha=0.5)
    for v, lab, y in pts:
        a1.plot(x, y, "o", color=col, ms=6, mec=BG)
        a1.text(x + 0.09, y, lab, fontsize=8.2, va="center", color=INK)
    a1.text(x, -26, title, ha="center", va="top", fontsize=9.4, color=col)
    if note:
        a1.text(x, -45, note, ha="center", va="top", fontsize=8, color=MUTED)
a1.axhline(0, color=GRID, lw=0.8, ls="--"); a1.axhline(100, color=GRID, lw=0.8, ls="--")
a1.text(-0.6, 4, "freezing of water", fontsize=8.6, color=MUTED); a1.text(-0.6, 104, "boiling of water", fontsize=8.6, color=MUTED)
a1.set_xlim(-0.65, 8.3); a1.set_ylim(-58, 112); a1.set_xticks([]); a1.set_ylabel("per cent of the way from the freezing to the boiling of water")
a1.grid(axis="y", color=GRID, lw=0.4); plain(a1)
MULT = [("water boils", 34, 3, "fere triplo"), ("tin melts", 72, 6, "sextuplo"), ("lead melts", 96, 8, "octuplo"),
        ("regulus melts", 146, 12, "duodecuplo"), ("kitchen fire", 192, 16, "sexdecim vel septemdecim")]
for nm, c1, mult, word in MULT:
    check(any(t[1] == c1 and t[2] == mult for t in e31.claims), f"printed multiple of {nm}")
    printed(word)
    a2.plot(mult, c1 / 12, "o", color=TEAL, ms=7, mec=BG)
    a2.text(mult + 0.25, c1 / 12 - 0.45, f"{nm}: {c1}/12 = {c1/12:.2f}", fontsize=8.4, color=INK)
a2.plot([0, 17], [0, 17], color=GRID, lw=1, ls="--"); a2.text(1.1, 15.2, "col. 1 / 12 = printed multiple", color=MUTED, fontsize=8.6)
a2.set_xlim(0, 17.5); a2.set_ylim(0, 17.5); a2.set_xlabel("multiple of body heat, as printed (p. 827)"); a2.set_ylabel("column 1 / 12, as printed (p. 825)")
a2.grid(color=GRID, lw=0.4); plain(a2)
save(fig, "fig-scales.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. Newton's table: column 1 against 12 * 2**(g - 1), and the oil degrees 12 (V - 10000)/256 (§B, §C of ep31_numbers.py).
printed("0.452")
tab = e31.table
check(len(tab) == 17, "17 rows")
diffs = [(float(g), float(a) - f) for g, a, f, d in tab]
ranked = sorted(diffs, key=lambda t: -abs(t[1]))
near(abs(ranked[0][1]), 0.4521, 5e-5, "161")
check([int(round(float(a))) for g, a, f, d in tab if abs(float(g) - 4.75) < 1e-9] == [161], "g = 19/4 row is 161")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.4), gridspec_kw={"width_ratios": [1.25, 1]})
gs = [d[0] for d in diffs]; ds = [d[1] for d in diffs]
a1.bar(gs, ds, width=0.17, color=[PINK if abs(v) > 0.2 else TEAL for v in ds])
for g, a, f, d in tab:
    if abs(d) > 0.2:
        a1.text(float(g), float(d) + (0.03 if d > 0 else -0.07), f"{float(a):.0f}", ha="center", fontsize=8.6, color=PINK)
a1.axhline(0, color=GRID, lw=1); a1.set_xlim(0.8, 5.2); a1.set_ylim(-0.6, 0.4)
a1.set_xlabel("column 2, g (steps of 1/4)"); a1.set_ylabel("printed column 1 − 12·2^(g−1)")
a1.text(0.9, -0.55, "exact at g = 1, 2, 3, 4, 5 (12, 24, 48, 96, 192); largest 0.452 at 161 (g = 19/4)", fontsize=8.8, color=MUTED)
a1.grid(color=GRID, lw=0.5); plain(a1)
oil = [("body heat", 10256, 12), ("boils (begins)", 10705, 33), ("boils (vehement)", 10725, 34), ("tin begins to set", 11516, 72), ("tin wholly set", 11496, 70)]
half = float(e31.half_part)
near(half, 0.0234, 5e-5, "half a part")
for k, (nm, V, pr) in enumerate(oil):
    c = float(e31.newton_deg(V))
    a2.plot(pr, c - pr, "o", color=PINK if abs(c - pr) > 0.5 else TEAL, ms=8, mec=BG)
    a2.text(pr + 2, c - pr + (0.03 if c - pr >= 0 else -0.09), f"{nm}: V = {V}, {c:.3f}", fontsize=8.4, color=INK)
near(float(e31.newton_deg(11516)) - 72, -0.9375, 1e-9, "tin 71.0625")
near(float(e31.newton_deg(11496)) - 70, 0.125, 1e-9, "tin 70.125")
for v in ("33.05", "33.98", "71.06"):
    printed(v)
a2.axhline(0, color=GRID, lw=1); a2.axhspan(-half, half, color=TEAL, alpha=0.18, lw=0)
a2.set_xlim(0, 110); a2.set_ylim(-1.15, 0.3)
a2.set_xlabel("printed degree"); a2.set_ylabel("degree from 12(V − 10000)/256, minus printed")
a2.text(2, 0.18, "band: half a part of the oil volume, ±0.0234", fontsize=8.4, color=MUTED)
a2.grid(color=GRID, lw=0.5); plain(a2)
save(fig, "fig-newton-table.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. Newton's cooling rule in its two printed forms: "totus" (whole heat) and "excessus" (excess over the air), §E of ep31_numbers.py.
for v in ("38.3", "205.1", "13.10", "198.0"):
    printed(v)
printed("totus"); printed("excessus")
whole, excess, s_whole = e31.whole, e31.excess, e31.s_whole
ss = np.linspace(-0.62, 1.0, 600)
near(whole(0), 72, 1e-9, "whole at 72"); near(whole(1), 12, 1e-9, "whole at 12"); near(excess(1, 2), 12, 1e-9, "excess at 12")
near(excess(s_whole(192), 2), 205.10, 0.01, "row 192, air 2"); near(excess(s_whole(192), 1), 198.06, 0.01, "row 192, air 1")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1.15, 1]})
a1.plot(ss, whole(ss), color=TEAL, lw=2.2, label="whole heat, $t_1(t_2/t_1)^s$ (p. 827)")
for ta, col, ls in ((1, ORANGE, "-"), (2, PINK, "--")):
    a1.plot(ss, excess(ss, ta), color=col, lw=1.6, ls=ls, label=f"excess over the air, air at {ta} (p. 828)")
a1.plot([0, 1], [72, 12], "o", color=INK, ms=6, mec=BG)
a1.text(0.03, 76, "anchor: tin sets, 72", fontsize=8.8, color=MUTED); a1.text(0.55, 17, "anchor: body heat, 12", fontsize=8.8, color=MUTED)
for row in (96, 136, 161, 192):
    s = s_whole(row); a1.plot(s, row, "s", color=TEAL, ms=5, mec=BG)
a1.text(-0.6, 197, "rows 96, 136, 161, 192", fontsize=8.8, color=TEAL)
a1.set_xlabel("time s, in units of the time from 72 to 12 (iron cooling)"); a1.set_ylabel("degree of the table")
a1.set_xlim(-0.62, 1.0); a1.set_ylim(0, 215); a1.grid(color=GRID, lw=0.5); plain(a1); a1.legend(frameon=False, fontsize=8.2, loc="upper right")
rows = [96, 136, 161, 192]
dif2 = [excess(s_whole(r), 2) - r for r in rows]; dif1 = [excess(s_whole(r), 1) - r for r in rows]
x = np.arange(4)
a2.bar(x - 0.18, dif1, width=0.34, color=ORANGE, label="air at 1"); a2.bar(x + 0.18, dif2, width=0.34, color=PINK, label="air at 2")
for k in range(4):
    a2.text(x[k] + 0.18, dif2[k] + 0.3, f"{dif2[k]:+.2f}", ha="center", fontsize=8.6, color=PINK)
    a2.text(x[k] - 0.18, dif1[k] + 0.3, f"{dif1[k]:+.2f}", ha="center", fontsize=8.6, color=ORANGE)
a2.set_xticks(x); a2.set_xticklabels([f"row {r}" for r in rows]); a2.set_ylabel("excess form minus whole form, degrees")
a2.set_ylim(0, 16); a2.grid(axis="y", color=GRID, lw=0.5); plain(a2); a2.legend(frameon=False, fontsize=8.6, loc="upper left")
save(fig, "fig-newton-cooling.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. Amontons's zero of the air thermometer (§F of ep31_numbers.py): 51 1/2 and 73 pouces; zero by the straight line.
h_frz, h_boil = F(103, 2), F(73)
iv = h_boil - h_frz
zero_F = h_frz / iv * 180
lo, hi = F(51) / (F(147, 2) - 51) * 180, F(52) / (F(145, 2) - 52) * 180
lo2, hi2 = F(205, 4) / (F(147, 2) - F(205, 4)) * 180, F(207, 4) / (F(145, 2) - F(207, 4)) * 180
near(zero_F, 431.16, 0.005, "Amontons zero"); near(lo, 408.0, 0.05, "lo"); near(hi, 456.59, 0.05, "hi"); near(lo2, 414.6, 0.05, "lo2"); near(hi2, 448.9, 0.05, "hi2")
MODZ = F("273.15") * F(9, 5)
near(MODZ, 491.67, 0.005, "modern zero")
check(MODZ > hi, "the modern zero lies above the upper bound")
for v in ("431.16", "408.0", "456.6", "414.6", "448.9", "491.67", "1.4175", "1.3661"):
    printed(v)
near(h_boil / h_frz, 1.4175, 5e-5, "pressure ratio"); near(F("373.15") / F("273.15"), 1.3661, 5e-5, "modern ratio")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.8), gridspec_kw={"width_ratios": [1.6, 1]})
a1.hlines(2, float(lo), float(hi), color=TEAL, lw=9, alpha=0.4); a1.hlines(1, float(lo2), float(hi2), color=TEAL, lw=9, alpha=0.7)
a1.plot([float(zero_F)] * 2, [1, 2], "o", color=TEAL, mec=BG, ms=8); a1.axvline(float(MODZ), color=ORANGE, lw=2)
a1.text(float(lo), 2.28, "half a pouce on each reading: 408.0 to 456.6", fontsize=9, color=INK)
a1.text(float(lo2), 1.28, "1/4 pouce on 51 1/2, 1/2 pouce on 73: 414.6 to 448.9", fontsize=9, color=INK)
a1.text(float(zero_F) - 1, 0.55, "straight line through the two printed readings: 431.16", fontsize=9, color=TEAL, ha="center")
a1.text(float(MODZ) - 1.5, 2.6, "modern 273.15 K = 491.67", fontsize=9, color=ORANGE, ha="right")
a1.set_xlim(395, 520); a1.set_ylim(0.3, 2.9); a1.set_yticks([]); a1.set_xlabel("zero of the air thermometer, Fahrenheit degrees below freezing"); plain(a1)
a2.bar([0, 1], [float(h_boil / h_frz), 373.15 / 273.15], color=[TEAL, ORANGE], width=0.5)
a2.text(0, 1.43, "1.4175", ha="center", fontsize=10, color=TEAL); a2.text(1, 1.375, "1.3661", ha="center", fontsize=10, color=ORANGE)
a2.set_xticks([0, 1]); a2.set_xticklabels(["Amontons\n73 / 51 1/2", "modern gas at fixed\nvolume, 373.15 / 273.15"], fontsize=9); a2.set_ylim(1.0, 1.5)
a2.set_ylabel("pressure ratio, boiling to freezing water"); plain(a2)
fig.subplots_adjust(wspace=0.3)
save(fig, "fig-amontons-zero.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. Richmann Exps. III to VI (§E of ep35_numbers.py): observed degree against the plain mean and Krafft's weighted value.
e35 = load("ep35_numbers")
EX = e35.exps
for v in ("0.0588", "0.0714", "0.0579", "0.0700", "94 2/5", "123 7/19"):
    pass
rows_ex = []
for nm, a, m, b, nn, obs, p1, p2 in EX:
    R = e35.mean_(a, m, b, nn)
    K = F(11 * a * m + 8 * b * nn, 11 * a + 8 * b)
    rows_ex.append((nm, float(obs - R), float(obs - K), float((R - obs) / (obs - 66))))
check([round(r[1], 3) for r in rows_ex] == [-2.0, -4.0, -3.667, -2.0], "obs - mean: -2, -4, -3 2/3, -2")
near(rows_ex[1][2], 126 - (F(2344, 19)), 1e-9, "Exp IV obs - Krafft: 126 - 123 7/19")
near(min(r[3] for r in rows_ex), 0.0588, 5e-5, "ratio low"); near(max(r[3] for r in rows_ex), 0.0714, 5e-5, "ratio high")
printed("0.0588"); printed("0.0714"); printed("0.0579"); printed("0.0700")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw={"width_ratios": [1.3, 1]})
x = np.arange(4)
a1.bar(x - 0.19, [r[1] for r in rows_ex], width=0.36, color=ORANGE, label="observed minus Richmann's mean")
a1.bar(x + 0.19, [r[2] for r in rows_ex], width=0.36, color=TEAL, label="observed minus Krafft's value (11 : 8)")
for k, r in enumerate(rows_ex):
    a1.text(k - 0.19, r[1] - 0.45, f"{r[1]:+.2f}", ha="center", fontsize=8.8, color=ORANGE)
    a1.text(k + 0.19, r[2] + 0.18, f"{r[2]:+.2f}", ha="center", fontsize=8.8, color=TEAL)
a1.axhline(0, color=GRID, lw=1); a1.set_xticks(x); a1.set_xticklabels([f"Exp. {r[0]}" for r in rows_ex]); a1.set_ylim(-5, 8.5)
a1.set_ylabel("degrees"); a1.legend(frameon=False, fontsize=8.6, loc="upper left"); a1.grid(axis="y", color=GRID, lw=0.5); plain(a1)
a2.bar(x, [r[3] for r in rows_ex], color=VIOLET, width=0.5)
a2.axhspan(0.0579, 0.0700, color=TEAL, alpha=0.25, lw=0); a2.text(-0.4, 0.078, "teal band: common part of the four intervals,\n0.0579 to 0.0700", fontsize=8.4, color=TEAL)
for k, r in enumerate(rows_ex):
    a2.text(k, r[3] + 0.0015, f"{r[3]:.4f}", ha="center", fontsize=8.8, color=VIOLET)
a2.set_xticks(x); a2.set_xticklabels([f"Exp. {r[0]}" for r in rows_ex]); a2.set_ylim(0, 0.092)
a2.set_ylabel("shortfall / excess over the air (66)"); plain(a2)
save(fig, "fig-richmann-mixtures.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. the weight implied by each printed C.VII of Richmann's Tables I and II (§T of ep35_numbers.py).
W1, W2 = e35.W1, e35.W2
in1 = [n for n, w in W1 if abs(w - F(3, 2)) <= F(1, 4)]; in2 = [n for n, w in W2 if abs(w - 3) <= F(1, 4)]
check(len(in1) == 8 and len(in2) == 18 and [n for n, w in W1 if n not in in1] == [9, 14] and [n for n, w in W2 if n not in in2] == [58, 60], "8 of 10 and 18 of 20 rows")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.9), gridspec_kw={"width_ratios": [1, 2]}, sharey=False)
for ax, W, tgt, ins, ttl in ((a1, W1, 1.5, in1, "Table I: weight 1 1/2"), (a2, W2, 3.0, in2, "Table II: weight 3")):
    ns = [n for n, w in W]; ws = [float(w) for n, w in W]
    ax.axhspan(tgt - 0.25, tgt + 0.25, color=TEAL, alpha=0.2, lw=0); ax.axhline(tgt, color=TEAL, lw=1)
    ax.plot(range(len(ns)), ws, "o", color=PINK, ms=6, mec=BG)
    for i, (n, w) in enumerate(zip(ns, ws)):
        if n not in ins:
            ax.text(i, w + (0.12 if w < 6 else 0.3), f"{n}: {w:.2f}", ha="center", fontsize=8.4, color=PINK)
    ax.set_xticks(range(len(ns))); ax.set_xticklabels(ns, fontsize=8.4); ax.set_xlabel("row (number of measures N)"); ax.set_title(ttl, fontsize=10, color=INK)
    ax.grid(axis="y", color=GRID, lw=0.5); plain(ax)
a1.set_ylabel("implied weight w")
save(fig, "fig-richmann-weights.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. Richmann Exp. IX (pp. 183-184, §X of ep35_numbers.py): observed, printed calculation and the law with a = 162, b = 9.
allr = e35.IX0 + e35.IX
check(len(allr) == 36 and sum(1 for r in allr[1:] if r[4] > r[2]) == 13 and sum(1 for r in allr[1:] if r[4] < r[2]) == 22, "13 rows above, 22 below")
a_, b_ = e35.a_, e35.b_
check((a_, b_) == (162, 9), "a = 162, b = 9")
printed("0.9444", "17/18")
fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 6.4), gridspec_kw={"height_ratios": [2.2, 1]}, sharex=True)
nn_ = np.arange(1, 43)
a1.plot(nn_ * 5, 20 + (a_ - b_) ** nn_ / float(a_) ** (nn_ - 1), color=TEAL, lw=1.6, label="law with a = 162, b = 9, air 20")
a1.plot([r[1] for r in allr], [float(r[2]) for r in allr], "o", color=ORANGE, ms=4.5, label="observed (p. 183, 184)")
a1.plot([r[1] for r in allr[1:]], [float(r[4]) for r in allr[1:]], "x", color=PINK, ms=4.5, label="printed calculation")
a1.set_ylabel("degree of the thermometer"); a1.legend(frameon=False, fontsize=9); a1.grid(color=GRID, lw=0.5); plain(a1)
dd = [(r[1], float(r[4] - r[2])) for r in allr[1:]]
a2.bar([d[0] for d in dd], [d[1] for d in dd], width=3.6, color=[PINK if d[1] > 0 else TEAL for d in dd])
a2.axhline(0, color=GRID, lw=1); a2.set_xlabel("minutes after the start"); a2.set_ylabel("printed calc. minus observed")
a2.set_ylim(-7.6, 3.2)
a2.text(8, 2.2, "calc. above observed: 13 rows (rows 2 to 13, 42)", fontsize=8.6, color=PINK); a2.text(8, -6.9, "calc. below observed: 22 rows (rows 14 to 38)", fontsize=8.6, color=TEAL)
a2.grid(axis="y", color=GRID, lw=0.5); plain(a2)
save(fig, "fig-richmann-exp9.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. Martine's four tables with a relaxation fit of the heating and the exponential fit of the cooling (§1, §4 of ep34_numbers.py).
e34 = load("ep34_numbers")
fig, ax = plt.subplots(2, 2, figsize=(11, 7))
for a, (tt, w, m, nm) in zip(ax[0], ((e34.heat1_t, e34.heat1_w, e34.heat1_m, "table 1, heating"), (e34.heat2_t, e34.heat2_w, e34.heat2_m, "table 3, heating"))):
    a.plot(tt, [float(v) for v in w], "o", color=BLUE, ms=5, label="water"); a.plot(tt, [float(v) for v in m], "s", color=ORANGE, ms=5, label="mercury")
    key = "table 1" if "1" in nm else "table 3"
    tau = np.linspace(0, tt[-1], 200)
    for y, col, nmm in ((w, BLUE, "water"), (m, ORANGE, "mercury")):
        te, K, rms = e34.fits[f"{key} {nmm}"]
        a.plot(tau, e34.model(tau, te, K, float(y[0])), color=col, lw=1, alpha=0.8)
    a.set_title(nm + " (lines: fit of a relaxation, this book)", fontsize=9.4, color=INK); a.set_xlabel("minutes"); a.set_ylabel("degree"); a.grid(color=GRID, lw=0.5); plain(a)
    a.legend(frameon=False, fontsize=8.6, loc="lower right")
for a, (tt, w, m, air, nm, kk) in zip(ax[1], ((e34.cool1_t, e34.cool1_w, e34.cool1_m, 52, "table 2, cooling, air 52", (e34.kw1, e34.km1)),
                                             (e34.cool2_t, e34.cool2_w, e34.cool2_m, 51, "table 4, cooling, air 51", (e34.kw2, e34.km2)))):
    tt_ = np.array(tt, dtype=float); tf = np.linspace(0, tt_[-1], 100)
    for y, col, k_, nmm in ((w, BLUE, kk[0], "water"), (m, ORANGE, kk[1], "mercury")):
        yy = np.array([float(v) for v in y]) - air
        a.plot(tt_, np.log(yy / yy[0]), "o" if nmm == "water" else "s", color=col, ms=5, label=f"{nmm}: k = {k_:.4f} per minute")
        a.plot(tf, -k_ * tf, color=col, lw=1, alpha=0.8)
    a.set_title(nm + " (ln of the excess over the air; line: Newton's law)", fontsize=9.4, color=INK); a.set_xlabel("minutes"); a.set_ylabel("ln (excess / first excess)")
    a.grid(color=GRID, lw=0.5); plain(a); a.legend(frameon=False, fontsize=8.6, loc="lower left")
fig.subplots_adjust(hspace=0.42, wspace=0.22)
for k_, v in zip((e34.kw1, e34.km1, e34.kw2, e34.km2), (0.0396, 0.0715, 0.0207, 0.0411)):
    near(k_, v, 0.0021, "Martine k")
    printed(f"{k_:.4f}")
save(fig, "fig-martine-curves.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. Black: the glass of water (33 to 40 in half an hour, p. 121) and the totals of heat in the ice glass (§B, §D of ep37_numbers.py).
e37 = load("ep37_numbers")
kap = e37.kappa
near(kap, 1.3863, 1e-4, "kappa"); near(e37.rate_water_end / (kap * 14), 0.5, 1e-12, "rate at 40 is half that at 33")
lo_d, hi_d = F(13, 2) * F(41, 2) - F(17, 2), F(15, 2) * F(43, 2) - F(15, 2)
check((lo_d, hi_d) == (F("124.75"), F("153.75")), "method (d) 124.75 to 153.75")
bal = [float(v) for v in e37.Ls]
near(min(bal), 140.11, 0.005, "balance low"); near(max(bal), 147.20, 0.005, "balance high")
near(e37.Q_hold40 - 8, 93.9, 0.05, "model low"); near(e37.Q_hold32 - 8, 210.3, 0.05, "model high"); near(e37.L_frame, 206.9, 0.05, "frame"); near(e37.Q_lin - 8, 152.1, 0.05, "linear")
for v in ("124.75", "153.75", "140.11", "147.20", "93.9", "210.3", "206.9", "152.1"):
    printed(v)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.4, 4.4), gridspec_kw={"width_ratios": [1, 1.5]})
tm = np.linspace(0, 1.0, 100)
a1.plot(tm, 47 - 14 * np.exp(-kap * tm), color=TEAL, lw=1.8, label="Newton's rule, air at 47 (this book)")
a1.plot([0, 0.5], [33, 40], "o", color=ORANGE, ms=8, mec=BG, label="printed: 33, then 40 after half an hour")
a1.axhline(47, color=GRID, lw=1, ls="--"); a1.text(0.02, 47.3, "air, 47", fontsize=8.8, color=MUTED)
a1.set_xlabel("hours"); a1.set_ylabel("degree of the water glass"); a1.set_ylim(30, 49); a1.legend(frameon=False, fontsize=8.4, loc="lower right"); a1.grid(color=GRID, lw=0.5); plain(a1)
RG = [("first experiment: 7 x 21 - 8, printed 139", float(lo_d), float(hi_d), 139.0, ORANGE),
      ("second experiment: heat balance, printed 143", min(bal), max(bal), 143.0, ORANGE),
      ("first experiment under Newton's rule: surface held at 40 to 32", float(e37.Q_hold40 - 8), float(e37.Q_hold32 - 8), float(e37.Q_lin - 8), VIOLET)]
for i, (lab, l, h, pt, col) in enumerate(RG):
    y = 3 - i
    a2.hlines(y, l, h, color=col, lw=9, alpha=0.5); a2.plot(pt, y, "o", color=col, mec=BG, ms=8)
    a2.text(l, y + 0.22, f"{lab}: {l:.1f} to {h:.1f}", fontsize=8.8, color=INK)
a2.axvline(float(e37.L_frame), color=TEAL, lw=1, ls=":"); a2.text(float(e37.L_frame) - 1, 0.45, "206.9", color=TEAL, fontsize=8.6, ha="right")
a2.axvline(143.44, color=PINK, lw=1.6); a2.text(145, 0.45, "modern 143.44", color=PINK, fontsize=8.8)
a2.set_ylim(0.3, 3.8); a2.set_yticks([]); a2.set_xlim(85, 220); a2.set_xlabel("heat that melts ice, in Fahrenheit degrees of one unit mass of water"); plain(a2)
save(fig, "fig-black-ice.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. the ten values of the heat that melts ice (Part 1 table, §D of ep39_numbers.py) against the modern value.
e39 = load("ep39_numbers")
LM = float(e39.L_MOD)
near(LM, 143.44, 0.006, "modern fusion heat")
V10 = e39.vals
check(len(V10) == 10, "ten values")
fig, ax = plt.subplots(figsize=(10.4, 4.8))
for i, (nm, v) in enumerate(V10):
    y = len(V10) - i
    ax.plot(float(v), y, "o", color=PINK if abs(float(v) / LM - 1) > 0.05 else TEAL, ms=8, mec=BG)
    ax.text(float(v) + 1.2, y, f"{float(v):g}   ({float(v) / LM:.3f})", fontsize=8.6, va="center", color=INK)
    ax.text(121, y, nm, fontsize=8.8, va="center", ha="right", color=INK)
ax.axvline(LM, color=ORANGE, lw=1.6); ax.axvspan(LM * 0.95, LM * 1.05, color=ORANGE, alpha=0.12, lw=0)
ax.text(LM, len(V10) + 0.9, "modern 143.44 [assumption: 333.55 kJ/kg]; band: 5 per cent either side", fontsize=8.8, color=ORANGE, ha="center")
ax.set_xlim(60, 190); ax.set_ylim(0.3, len(V10) + 1.4); ax.set_yticks([]); ax.set_xlabel("heat that melts ice (ratio to the modern value in brackets)")
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "fig-ice-sources.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. the values of the heat of steam by source (§A, §B of ep38_numbers.py) against the modern value 970.4.
e38 = load("ep38_numbers")
LS = float(e38.L_s_modern_F)
near(LS, 970.4, 0.1, "modern steam heat")
near(e38.L1, 810, 1e-9, "trial 1"); near(e38.L2, 833.14, 0.005, "trial 2"); near(e38.L3a, 725.76, 0.005, "trial 3a"); near(e38.L3b, 751.68, 0.005, "trial 3b")
near(e38.lo1, 702.0, 0.05, "lo1"); near(e38.hi1, 948.86, 0.01, "hi1")
SV = [("Black, trial 1 (p. 158)", 810, (702.0, 948.9)), ("Black, trial 2", 833.1, (708.75, 999.0)), ("Black, trial 3, 28 and 29 minutes", 738.7, (660.0, 803.0)),
      ("Black, distillation 1764: 899 1/3 - 160", 739.3, None), ("Black, distillation: 899 1/3 - 125", 774.3, None), ("Black, Watt's trials (Lectures)", 825, None),
      ("Enquiry 1770: 5 x 158", 790, None), ("Robison's preface: 'not less than'", 850, None), ("Cavendish MS", 960, None), ("Cavendish MS, second value", 982, None)]
for nm, v, band in SV:
    printed(f"{v:g}".split(".")[0])
fig, ax = plt.subplots(figsize=(10.4, 4.8))
for i, (nm, v, band) in enumerate(SV):
    y = len(SV) - i
    if band:
        ax.hlines(y, band[0], band[1], color=TEAL, lw=7, alpha=0.3)
    ax.plot(v, y, "o", color=TEAL, ms=8, mec=BG)
    ax.text(1010, y, f"{v:g}  ({v / LS:.3f})", fontsize=8.6, va="center", color=INK)
    ax.text(640, y, nm, fontsize=8.8, va="center", ha="right", color=INK)
ax.axvline(LS, color=ORANGE, lw=1.6); ax.text(LS, len(SV) + 0.9, "modern 970.4 [assumption: 2256.4 kJ/kg]", fontsize=8.8, color=ORANGE, ha="center")
ax.set_xlim(500, 1090); ax.set_ylim(0.3, len(SV) + 1.4); ax.set_yticks([]); ax.set_xlabel("heat that turns water at 212 into steam (ratio to the modern value in brackets); bar: method (d) bound")
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "fig-steam-sources.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. Wilcke's rule of mixing snow and water (§B of ep39_numbers.py): the fall D of each of the 57 rows against 72/(k+1).
tbl = e39.tables
check(sum(len(v[0]) for v in tbl.values()) == 57, "57 rows")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw={"width_ratios": [1.5, 1]})
for k, (vals_, pm) in tbl.items():
    a1.plot([k] * len(vals_), [float(v) for v in vals_], "o", color=TEAL, ms=5, alpha=0.8, mec=BG)
a1.plot(list(tbl), [72 / (k + 1) for k in tbl], "-", color=ORANGE, lw=1.4, label="72 / (k + 1)")
a1.plot(list(tbl), [float(v[1]) for v in tbl.values()], "D", color=PINK, ms=6, mec=BG, label="printed mean (Mittel)")
a1.text(6.12, 13.07, "13 1/14", fontsize=8.6, color=TEAL, va="center")
a1.set_xlabel("k, parts of snow to 1 part of water at 72 (k : 1)"); a1.set_ylabel("fall D of the water degree"); a1.legend(frameon=False, fontsize=9); a1.grid(color=GRID, lw=0.5); plain(a1)
a1.set_xlim(0.5, 6.9)
t11 = e39.t11
resid11 = [float(B - e39.rule(1, 1, A)) for A, B in t11 if e39.rule(1, 1, A) > 0]
check(resid11 == [0.5, -1.0, 0.75, 0.0, 0.0, -0.5, -0.5], "1:1 residuals")
a2.bar(range(7), resid11, color=[PINK if v else GRID for v in resid11], width=0.55)
a2.set_xticks(range(7)); a2.set_xticklabels([f"{float(A):g}" for A, B in t11 if e39.rule(1, 1, A) > 0], fontsize=8.4)
a2.set_xlabel("1 : 1, degree A of the warm water"); a2.set_ylabel("found minus rule (A - 72)/2"); a2.axhline(0, color=GRID, lw=1); a2.grid(axis="y", color=GRID, lw=0.5); plain(a2)
save(fig, "fig-wilcke-rule.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. Irvine's zero Z = L / (1 - r) (§A of ep310_numbers.py), L = 140.
L_, r0 = F(140), F(9, 10)
check(L_ / (1 - r0) == 1400 and [L_ / (1 - v) for v in (F(9, 10), F(8, 9), F(7, 8), F(6, 7))] == [1400, 1260, 1120, 980], "Z = 1400, 1260, 1120, 980")
r_mod = F("2.09") / F("4.1855")
near(L_ / (1 - r_mod), 279.63, 0.01, "Z at the modern r"); near(L_ / (1 - F("0.89")), 1272.73, 0.01, "r = 0.89"); near(L_ / (1 - F("0.91")), 1555.56, 0.01, "r = 0.91")
for v in ("1400", "1260", "279.63", "491.67", "1272.7", "1555.6"):
    printed(v)
rr = np.linspace(0.4, 0.93, 300)
fig, ax = plt.subplots(figsize=(9, 4.6))
ax.plot(rr, 140 / (1 - rr), color=TEAL, lw=1.8)
ax.axhspan(float(MODZ) - 4, float(MODZ) + 4, color=ORANGE, alpha=0.5, lw=0); ax.text(0.405, float(MODZ) + 25, "modern zero, 491.67 below 32 [assumption: 273.15 K x 9/5]", fontsize=8.8, color=ORANGE)
for v, lab in ((F(9, 10), "r = 9/10: Z = 1400"), (F(8, 9), "8/9: 1260"), (F(7, 8), "7/8: 1120"), (F(6, 7), "6/7: 980")):
    ax.plot(float(v), float(L_ / (1 - v)), "o", color=PINK, ms=7, mec=BG); ax.text(float(v) - 0.01, float(L_ / (1 - v)) + 50, lab, fontsize=8.8, ha="right", color=PINK)
ax.plot(float(r_mod), float(L_ / (1 - r_mod)), "o", color=ORANGE, ms=7, mec=BG); ax.text(float(r_mod) + 0.01, 210, "modern r = 0.4994: Z = 279.63", fontsize=8.8, color=ORANGE)
ax.axvspan(0.89, 0.91, color=PINK, alpha=0.15, lw=0); ax.text(0.885, 1650, "r from 0.89 to 0.91:\nZ from 1272.7 to 1555.6", fontsize=8.4, ha="right", color=PINK)
ax.set_xlim(0.4, 0.93); ax.set_ylim(0, 1750); ax.set_xlabel("r, the capacity of ice divided by the capacity of water"); ax.set_ylabel("Z = 140 / (1 - r), Fahrenheit degrees below 32")
ax.grid(color=GRID, lw=0.5); plain(ax)
save(fig, "fig-irvine-zero.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. mixing equal measures of water and mercury: the three rules against the printed value (§E of ep37_numbers.py).
for v in ("146.57", "0.9314", "125"):
    printed(v)
cases = [("water 100, mercury 150", F(100), F(150), 120), ("water 150, mercury 100", F(150), F(100), 130)]
fig, ax = plt.subplots(figsize=(9.6, 3.6))
for i, (nm, tw, tm_, printed_v) in enumerate(cases):
    y = 2 - i
    vol = e37.mix(tw, tm_, F(1)); mass = e37.mix(tw, tm_, e37.k_mass); cap = e37.mix(tw, tm_, F(2, 3))
    check(cap == printed_v, f"capacity 2/3 gives the printed {printed_v}")
    for v, col, lab, ha, dx, dy in ((vol, ORANGE, "by volume", "left", 0.8, 0.2), (mass, PINK, "by mass", "center", 0, -0.28), (cap, TEAL, "Black's 2/3", "right", -0.8, 0.2)):
        ax.plot(float(v), y, "o", color=col, ms=9, mec=BG); ax.text(float(v) + dx, y + dy, f"{lab}: {float(v):.2f}".rstrip("0").rstrip("."), fontsize=8.6, ha=ha, color=col)
    ax.text(97, y, nm, fontsize=9, ha="right", va="center", color=INK)
ax.set_xlim(70, 155); ax.set_ylim(0.3, 2.7); ax.set_yticks([]); ax.set_xlabel("degree of the mixture of equal measures"); plain(ax)
for s in ("left",):
    ax.spines[s].set_visible(False)
save(fig, "fig-mixture-rules.svg")

print("figures.py PASS; asserts", N_ASSERT)
