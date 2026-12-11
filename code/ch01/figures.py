"""Make the drawn figures of chapter 1 as SVG files in ch01/img/fig-*.svg (dark page palette, as code/ch17/figures.py).
Usage: python code/ch01/figures.py          (PREVIEW=<folder> also writes PNG copies for a visual check)
Every number drawn here is a number printed in ch01/chapter01.md; the equation or table is named next to it.
The tables are typed inline as printed (fractions.Fraction); the bounds are recomputed with (1.46), (1.19),
(1.20) and asserted against the values that the chapter prints. Fig. "apparatus" is a schematic, not to scale.
"""
import os, pathlib
from datetime import date
from fractions import Fraction as F
from math import log, exp
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch

OUT = pathlib.Path(__file__).resolve().parents[2] / "ch01" / "img"
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch01"})   # fixed ids: a rerun with no change of content rewrites no byte
N_ASSERT = 0
def check(c, label):
    global N_ASSERT
    assert c, "FAILED: " + label
    N_ASSERT += 1
def near(a, b, tol, label):
    check(abs(float(a) - float(b)) <= tol, f"{label}: {float(a)} vs {b}")
def save(fig, name):
    fig.savefig(OUT / name, format="svg", bbox_inches="tight", facecolor=BG, metadata={"Date": None})
    if os.environ.get("PREVIEW"):
        fig.savefig(pathlib.Path(os.environ["PREVIEW"]) / name.replace(".svg", ".png"), dpi=80, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
def plain(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
def mixed(s):
    return sum((F(t) for t in s.split()), F(0))

# ---------------------------------------------------------------------------------------------------------
# Fig. timeline: dated events 1654 to 1681, each from the section named. Year-only events are bars over the year.
EV = [  # (start, end or None, label, colour)
 (date(1654, 6, 15), date(1654, 6, 30), "end of June 1654: Boyle goes to reside at Oxford (§1.1)", ORANGE),
 (date(1659, 12, 20), None, "20 Dec 1659: Boyle signs his letter at Beaconsfield (§1.1)", ORANGE),
 (date(1660, 1, 1), date(1660, 12, 31), "1660: New Experiments printed at Oxford (§1.1)", ORANGE),
 (date(1660, 1, 1), date(1661, 12, 31), "1660 to 1661: trials at Townley Hall (§1.2)", VIOLET),
 (date(1661, 1, 1), date(1661, 12, 31), "1661: Linus, Tractatus, printed at London (§1.3)", PINK),
 (date(1661, 4, 27), None, "27 Apr 1661: Power's readings on Pendle Hill (§1.2)", VIOLET),
 (date(1661, 8, 2), None, "2 Aug 1661: Hooke has heard of Towneley's hypothesis (§1.4, §1.5)", TEAL),
 (date(1662, 1, 1), date(1662, 12, 31), "1662: Boyle's Defence printed at London (§1.4)", ORANGE),
 (date(1662, 7, 15), None, "15 Jul 1662: charter; Brouncker president, Boyle on the council (§1.4)", INK),
 (date(1662, 11, 12), None, "12 Nov 1662: Hooke made curator of experiments (§1.4, §1.5)", TEAL),
 (date(1663, 8, 5), None, "5 Aug 1663: Power's book licensed (§1.2)", VIOLET),
 (date(1664, 1, 1), date(1664, 12, 31), "1664: Power's Experimental Philosophy printed (§1.2)", VIOLET),
 (date(1665, 1, 1), date(1665, 12, 31), "1665: Hooke's Micrographia printed (§1.5)", TEAL),
 (date(1668, 4, 1), date(1668, 4, 30), "Apr 1668: Boyle settles in London (§1.6)", ORANGE),
 (date(1673, 1, 1), date(1673, 12, 31), "1673: Boyle, Fire and Flame, printed (§1.6)", ORANGE),
 (date(1675, 11, 15), date(1675, 11, 25), "Nov 1675: Linus dies at Liège (§1.3)", PINK),
 (date(1679, 1, 1), date(1679, 12, 31), "1679: Mariotte, De la nature de l'air (§1.7)", INK),
 (date(1679, 5, 22), None, "22 May 1679: Hooke introduces Papin (§1.8)", TEAL),
 (date(1680, 1, 1), date(1680, 12, 31), "1680: Boyle's Continuation, Latin (§1.8)", ORANGE),
 (date(1680, 12, 8), None, "8 Dec 1680: Papin's Digester ordered printed (§1.8)", INK),
 (date(1681, 1, 1), date(1681, 12, 31), "1681: Papin's Digester printed (§1.8)", INK),
]
def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / 365.25
fig, ax = plt.subplots(figsize=(10, 8.4))
n = len(EV)
for i, (d0, d1, lab, col) in enumerate(EV):
    y = n - i
    x0 = yr(d0)
    if d1 is None:
        ax.plot(x0, y, "o", ms=7, color=col, mec=BG, mew=1.5, zorder=3)
        xe = x0
    else:
        x1 = yr(d1) + 1 / 365.25
        ax.add_patch(Rectangle((x0, y - 0.22), max(x1 - x0, 0.12), 0.44, color=col, alpha=0.85, lw=0, zorder=3))
        xe = x1
    ax.plot([x0, x0], [0.4, y], color=GRID, lw=0.6, zorder=1)
    if x0 < 1670:
        ax.text(xe + 0.25, y, lab, va="center", fontsize=9.6, color=INK)
    else:
        ax.text(x0 - 0.25, y, lab, va="center", ha="right", fontsize=9.6, color=INK)
ax.axhline(0.4, color=GRID, lw=1.5)
for t in range(1655, 1685, 5):
    ax.text(t, 0.05, str(t), ha="center", va="top", fontsize=10, color=MUTED)
    ax.plot([t, t], [0.4, 0.25], color=GRID, lw=1)
ax.set_xlim(1653.5, 1682.3); ax.set_ylim(-0.6, n + 1.6); ax.axis("off")
for k, (lab, col) in enumerate([("Boyle", ORANGE), ("Hooke", TEAL), ("Power and Towneley", VIOLET),
                                 ("Linus", PINK), ("others and the Society", INK)]):
    ax.text(1654 + [0, 3.2, 6.4, 12.6, 16.4][k], n + 1.1, "● " + lab, color=col, fontsize=10)
save(fig, "fig-timeline.svg")
check(len(EV) == 21, "21 timeline events")

# ---------------------------------------------------------------------------------------------------------
# Boyle's tables (§1.4). Bound (1.46): b = dh + |1 - V0/V| dp0 + phat (dV/V + dV0/V0).
def bound(phat, V, V0, dh, dp0, dV):
    return dh + abs(1 - V0 / V) * dp0 + phat * (dV / V + dV / V0)
# Condensation, p. 60: (AA, B, printed D). p0 = 29 2/16, V0 = 12 in, V = AA/4.  (1.43)
COND = [(48, "00", "29 2/16"), (46, "01 7/16", "30 9/16"), (44, "02 13/16", "31 15/16"), (42, "04 6/16", "33 8/16"),
        (40, "06 3/16", "35 5/16"), (38, "07 14/16", "37"), (36, "10 2/16", "39 4/16"), (34, "12 8/16", "41 10/16"),
        (32, "15 1/16", "44 3/16"), (30, "17 15/16", "47 1/16"), (28, "21 3/16", "50 5/16"), (26, "25 3/16", "54 5/16"),
        (24, "29 11/16", "58 13/16"), (23, "32 3/16", "61 5/16"), (22, "34 15/16", "64 1/16"), (21, "37 15/16", "67 1/16"),
        (20, "41 9/16", "70 11/16"), (19, "45", "74 2/16"), (18, "48 12/16", "77 14/16"), (17, "53 11/16", "82 12/16"),
        (16, "58 2/16", "87 14/16"), (15, "63 15/16", "93 1/16"), (14, "71 5/16", "100 7/16"), (13, "78 11/16", "107 13/16"),
        (12, "88 7/16", "117 9/16")]
p0c, V0c = mixed("29 2/16"), F(12)
cV, cp, cr, cb = [], [], [], []
for AA, B, D in COND:
    V = F(AA, 4); p = mixed(D); ph = p0c * V0c / V
    cV.append(V); cp.append(p); cr.append(p - ph)
    cb.append(bound(ph, V, V0c, F(1, 8), F(1, 32), F(1, 8)))
near(cr[-1], 1.0625, 1e-9, "(1.45) r at AA = 12")
near(cb[-1], 6.29, 0.005, "(1.46) bound at AA = 12")
ratio = [abs(r) / b for r, b in zip(cr, cb)]
near(max(ratio), 0.433, 0.0005, "largest |r|/b"); check(COND[ratio.index(max(ratio))][0] == 34, "at AA = 34")
check(all(abs(r) <= b for r, b in zip(cr, cb)), "all 25 inside (1.46)")
FAULT = {42: "fault (1.44)", 17: "fault (1.44)", 16: "fault (1.44)"}

fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.6))
x = [1 / float(v) for v in cV]
xx = np.linspace(0, 0.36, 50)
a1.plot(xx, float(p0c * V0c) * xx, color=MUTED, lw=1.5, zorder=1)
for AA, xi, pi in zip([c[0] for c in COND], x, cp):
    a1.plot(xi, float(pi), "o", color=PINK if AA in FAULT else ORANGE, ms=6, mec=BG, mew=1, zorder=2)
a1.text(0.19, 30, r"$\hat p = p_0V_0/V$, $p_0V_0 = 349\frac{1}{2}$", color=MUTED, fontsize=10.5)
a1.set_xlabel(r"$1/V$ (1/in)"); a1.set_ylabel(r"$p = $ D (in of mercury)")
a1.set_xlim(0, 0.36); a1.set_ylim(0, 125); a1.grid(color=GRID, lw=0.5); plain(a1)
a1.set_title("p against 1/V, p. 60", fontsize=11.5, color=INK)
for AA, V, r, b in zip([c[0] for c in COND], cV, cr, cb):
    col = PINK if AA in FAULT else ORANGE
    a2.errorbar(float(V), float(r), yerr=float(b), fmt="o", color=col, ms=5, mec=BG, mew=1, elinewidth=1, capsize=2, ecolor=GRID)
    a2.plot(float(V), float(r), "o", color=col, ms=5, mec=BG, mew=1, zorder=3)
a2.axhline(0, color=MUTED, lw=1)
a2.set_xlabel(r"$V$ (in)"); a2.set_ylabel(r"$r = p - \hat p$ (in)")
a2.set_ylim(-7, 7); a2.set_xlim(2.5, 12.5); a2.grid(color=GRID, lw=0.5); plain(a2)
a2.set_title("residual and its bound (1.46)", fontsize=11.5, color=INK)
a2.text(3.1, 5.0, "AA = 12: r = 1.0625 in, bound 6.29 in", fontsize=9.5, color=MUTED)
a2.plot([], [], "o", color=PINK, label="row with a fault (1.44)"); a2.legend(frameon=False, fontsize=9.5, loc="lower right", labelcolor=INK)
save(fig, "fig-boyle-condensation.svg")

# Rarefaction, p. 64: (A, printed D) for the 17 rows with a resolved D. p0 = 29 3/4, V0 = 1 in.  (1.51)
RAR = [("1", "29 3/4"), ("2", "14 3/8"), ("3", "9 4/8"), ("4", "7 1/8"), ("5", "5 5/8"), ("6", "4 7/8"), ("7", "4 2/8"),
       ("8", "3 6/8"), ("9", "3 3/8"), ("10", "3"), ("12", "2 5/8"), ("16", "2"), ("18", "1 7/8"), ("20", "1 6/8"),
       ("24", "1 4/8"), ("28", "1 3/8"), ("32", "1 2/8")]
p0r, V0r = mixed("29 3/4"), F(1)
rV, rp, rr, rb = [], [], [], []
for A, D in RAR:
    V = mixed(A); p = mixed(D); ph = p0r * V0r / V
    rV.append(V); rp.append(p); rr.append(p - ph); rb.append(bound(ph, V, V0r, F(1, 16), F(1, 8), F(1, 16)))
out = [int(v) for v, r, b in zip(rV, rr, rb) if abs(r) > b]
check(out == [28, 32], "(1.53) outside at A = 28, 32")
i28, i32, i24, i4 = (rV.index(F(k)) for k in (28, 32, 24, 4))
near(rb[i28], 0.2518, 0.00005, "bound A = 28"); near(rb[i32], 0.2435, 0.00005, "bound A = 32")
near(rb[i24], 0.2630, 0.00005, "bound A = 24"); near(rb[i4], 0.7373, 0.00005, "bound A = 4 (1.54)")
near(rr[i32], 0.3203, 0.00005, "r A = 32")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.6))
xx = np.linspace(0, 1.05, 50)
a1.plot(xx, float(p0r) * xx, color=MUTED, lw=1.5)
for V, p in zip(rV, rp):
    a1.plot(1 / float(V), float(p), "o", color=ORANGE, ms=6, mec=BG, mew=1)
a1.text(0.42, 9, r"$\hat p = p_0V_0/V = 29\frac{3}{4}/V$", color=MUTED, fontsize=10.5)
a1.set_xlabel(r"$1/V$ (1/in)"); a1.set_ylabel(r"$p = $ D (in of mercury)")
a1.set_xlim(0, 1.05); a1.set_ylim(0, 32); a1.grid(color=GRID, lw=0.5); plain(a1)
a1.set_title("p against 1/V, p. 64", fontsize=11.5, color=INK)
for A, V, r, b in zip([a for a, _ in RAR], rV, rr, rb):
    col = PINK if abs(r) > b else (MUTED if A == "16" else ORANGE)
    a2.errorbar(float(V), float(r), yerr=float(b), fmt="none", ecolor=GRID, elinewidth=1, capsize=2)
    a2.plot(float(V), float(r), "o", color=col, ms=6, mec=BG, mew=1, zorder=3)
a2.axhline(0, color=MUTED, lw=1); a2.set_xscale("log")
a2.set_xticks([1, 2, 4, 8, 16, 32]); a2.set_xticklabels(["1", "2", "4", "8", "16", "32"])
a2.set_xlabel(r"$V$ (in; $V_0 = 1$ in)"); a2.set_ylabel(r"$r = p - \hat p$ (in)")
a2.set_ylim(-1.6, 1.6); a2.grid(color=GRID, lw=0.5); plain(a2)
a2.set_title("residual and its bound (1.46)", fontsize=11.5, color=INK)
a2.plot([], [], "o", color=PINK, label="outside the bound: A = 28, 32 (1.53)")
a2.plot([], [], "o", color=MUTED, label="A = 16: B not resolved, printed D used")
a2.legend(frameon=False, fontsize=9.5, loc="lower right", labelcolor=INK)
save(fig, "fig-boyle-rarefaction.svg")

# ---------------------------------------------------------------------------------------------------------
# Power's runs, (1.15), (1.18) to (1.20): (label, AE, AD, BD, p_s, p_r, other reading?)
PW = [("Exp. 10, top", 50.15, 84.75, 11.26, 27.4, 27.4, False),
      ("Exp. 10, Barlow, new air", 50.15, 83.8, 11.78, 28.4, 28.4, False),
      ("Exp. 11, top", 9, 17.8, 13.86, 27.4, 27.4, False),
      ("Exp. 11, Barlow, mountain air", 9, 17.35, 14.31, 27.4, 28.4, False),
      ("Exp. 11, Barlow, valley air", 9, 17.58, 14.02, 28.4, 28.4, False),
      ("Exp. 10, Barlow, hilltop air (other reading)", 50.15, 83.8, 11.78, 27.4, 28.4, True)]
dV, dh, dp = 0.5, 0.005, 0.05
pw = []
for lab, V0, V, h, ps, pr, other in PW:
    ph = ps * V0 / V; r = (pr - h) - ph
    vol = ph * (dV / V0 + dV / V)
    b = ((1 - V0 / V) * dp if ps == pr else dp + V0 / V * dp) + dh + vol
    pw.append((lab, r, b, other))
near(pw[0][1], -0.074, 0.0005, "r Exp. 10 top"); near(pw[1][1], -0.376, 0.0005, "r Barlow new air")
near(pw[1][2], 0.296, 0.0005, "(1.18) bound 0.296"); near(pw[5][2], 0.346, 0.0005, "(1.18) bound 0.346")
near(pw[5][1], 0.223, 0.0005, "r other reading")
lesser = [b for (lab, r, b, o), row in zip(pw, PW) if row[1] == 9]
near(min(lesser), 1.189, 0.0005, "lesser-tube bound low"); near(max(lesser), 1.280, 0.0005, "lesser-tube bound high")
check([abs(r) > b for _, r, b, _ in pw] == [False, True, False, False, False, False], "only Barlow new air outside")
fig, ax = plt.subplots(figsize=(9, 3.9))
for i, (lab, r, b, other) in enumerate(pw):
    y = len(pw) - 1 - i
    col = PINK if abs(r) > b else (MUTED if other else VIOLET)
    ax.errorbar(r, y, xerr=b, fmt="none", ecolor=GRID, elinewidth=1.5, capsize=3)
    ax.plot(r, y, "o", color=col, ms=8, mec=col if other else BG, mew=1.5, mfc=BG if other else col, zorder=3)
    ax.text(r, y + 0.25, f"{r:+.3f} ± {b:.3f}", ha="center", fontsize=9, color=MUTED)
ax.axvline(0, color=MUTED, lw=1)
ax.set_yticks(range(len(pw))); ax.set_yticklabels([l for l, *_ in reversed(pw)], fontsize=10, color=INK)
ax.set_xlabel(r"residual $r = (p_r - h) - p_sV_0/V$ (in), with its bound (1.19) or (1.20)")
ax.set_xlim(-1.6, 1.6); ax.set_ylim(-0.6, len(pw) - 0.2); ax.grid(axis="x", color=GRID, lw=0.5); plain(ax)
ax.tick_params(axis="y", length=0)
save(fig, "fig-power.svg")

# ---------------------------------------------------------------------------------------------------------
# Hooke, p. 224: (h, V, printed r, bound full, bound V0 exact); p0 = 30, V0 = 1.  (1.71), (1.76)
H224 = [("0", "1", 0.000, 30.500, 15.500), ("2", "1 1/16", -0.235, 15.478, 1.360), ("4", "1 1/7", -0.250, 15.328, 2.203),
        ("6", "1 2/9", -0.545, 13.979, 1.707), ("8", "1 1/3", -0.500, 14.688, 3.438), ("10", "1 1/2", 0.000, 14.000, 4.000),
        ("12", "1 2/3", 0.000, 11.500, 2.500), ("14", "1 5/6", -0.364, 9.653, 1.471), ("16", "2 2/27", -0.464, 8.120, 0.888),
        ("18", "2 4/9", -0.273, 7.211, 1.074), ("20", "3", 0.000, 7.500, 2.500), ("22", "3 7/9", 0.059, 4.955, 0.984),
        ("24", "5 7/18", 0.433, 3.719, 0.936), ("25", "6 2/3", 0.500, 3.288, 1.038), ("26", "8 1/2", 0.471, 2.810, 1.045),
        ("26 1/4", "9 1/2", 0.592, 2.234, 0.655), ("26 1/2", "10 3/4", 0.709, 2.131, 0.736),
        ("26 3/4", "13", 0.942, 1.829, 0.675), ("27", "15 1/2", 1.065, 1.967, 0.999)]
# Hooke, p. 226: (V, printed col. 4 p, computed phat = 29*24/V, bound full, bound V0 exact).  (1.72), (1.76)
H226 = [(12, "58", 1.0000, 4.6250, 3.4167), (13, "53 11/16", 1.0028, 3.6289, 2.5135), (14, "49 3/16", 0.9894, 3.1996, 2.1639),
        (16, "43", 0.9885, 3.0156, 2.1094), (18, "38 1/8", 0.9860, 2.1088, 1.3032), (20, "34 3/16", 0.9824, 1.7263, 1.0012),
        (24, "29", 1.0000, 1.7083, 1.1042), (48, "14 3/8", 0.9914, 0.7656, 0.4635), (96, "6 7/8", 0.9483, 0.6263, 0.4753),
        (192, "3 3/8", 0.9310, 0.5850, 0.5094), (384, "1 6/8", 0.9655, 0.5714, 0.5336), (576, "1 1/8", 0.9310, 0.5679, 0.5427),
        (768, "7/8", 0.9655, 0.5663, 0.5475), (960, "5/8", 0.8621, 0.5655, 0.5504), (1152, "9/16", 0.9310, 0.5337, 0.5211)]
h4 = []
for h, V, rpr, bf, be in H224:
    hh, VV = mixed(h), mixed(V); r = (30 - hh) - F(30) / VV
    near(r, rpr, 0.0005, f"p. 224 r at h = {h}")
    h4.append((float(VV), float(r), bf, be))
check(sum(abs(r) > be for _, r, _, be in h4) == 2 and all(abs(r) <= bf for _, r, bf, _ in h4), "(1.76) p. 224")
h6 = []
for V, p, q, bf, be in H226:
    ph = F(29 * 24, V); pp = mixed(p); r = pp - ph
    near(pp / ph, q, 0.00005, f"p. 226 p/phat at V = {V}")
    h6.append((V / 24, float(r), bf, be))
check(all(abs(r) <= bf and abs(r) <= be for _, r, bf, be in h6), "(1.76) p. 226")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.6), sharey=False)
for ax, rows, title, col in ((a1, h4, "p. 224 (first series, (M−), p₀ = 30)", TEAL), (a2, h6, "p. 226 (second series, p₀ = 29)", TEAL)):
    for v, r, bf, be in rows:
        ax.errorbar(v, r, yerr=bf, fmt="none", ecolor=GRID, elinewidth=1, capsize=2)
        ax.errorbar(v, r, yerr=be, fmt="none", ecolor=MUTED, elinewidth=2.2, capsize=0)
        ax.plot(v, r, "o", color=PINK if abs(r) > be else col, ms=6, mec=BG, mew=1, zorder=3)
    ax.axhline(0, color=MUTED, lw=1); ax.set_xscale("log"); ax.grid(color=GRID, lw=0.5); plain(ax)
    ax.set_title(title, fontsize=11.5, color=INK); ax.set_ylabel(r"$r = p - \hat p$ (in)")
a1.set_xlabel(r"$V/V_0$ ($V_0$ = 1 inch)"); a2.set_xlabel(r"$V/V_0$ ($V_0$ = 24 units of col. 1)")
a1.set_ylim(-4, 4); a2.set_ylim(-5, 5)
a2.set_xticks([0.5, 1, 2, 4, 8, 16, 32, 48]); a2.set_xticklabels(["½", "1", "2", "4", "8", "16", "32", "48"])
save(fig, "fig-hooke-tables.svg")

# ---------------------------------------------------------------------------------------------------------
# Hooke's slices (1.81), (1.85), (1.86) against the continuous column (1.84). H0 = 35000 ft, N = 1000.
H0, N = 35000.0, 1000
Z = np.cumsum([H0 / (N - j) for j in range(1, N)])                       # Z_1 .. Z_999
near(Z[499], 24277.7, 0.05, "(1.85) Z_500"); near(H0 * log(2), 24260.2, 0.05, "H0 ln 2")
near(Z[-1], 261956, 0.5, "(1.86) Z_999"); near(H0 * log(N), 241771, 0.5, "H0 ln 1000")
Zb = H0 * sum(1 / k for k in range(1, N + 1)); near(Zb, 261991, 0.5, "(1.88) Z'_N")
fig, ax = plt.subplots(figsize=(9, 5))
P = np.array([(N - n) / N for n in range(1, N)])
z = np.linspace(0, 275000, 600)
ax.plot(z / 1000, np.exp(-z / H0), color=MUTED, lw=2, label=r"continuous column (1.84): $p/p_0 = e^{-z/H_0}$")
ax.plot(Z / 1000, P, color=TEAL, lw=0, marker="o", ms=2.2, label=r"Hooke's slices (1.81): top of slice $n$ at $Z_n$, $P_n/N = (N - n)/N$")
ax.set_yscale("log"); ax.set_ylim(5e-4, 1.3); ax.set_xlim(0, 275)
ax.set_xlabel("height above the ground (thousand feet)"); ax.set_ylabel(r"pressure as a fraction of $p_0$")
for zz, pp, lab, dx, dy in [(Z[499], 0.5, "n = 500: 24277.7 ft against 24260.2 ft", 6, 1.25),
                            (Z[-1], 0.001, "n = 999: 261956 ft", -95, 1.9),
                            (H0 * log(N), 0.001, "1/1000 of p₀ at 241771 ft", -105, 0.5)]:
    ax.annotate(lab, xy=(zz / 1000, pp), xytext=(zz / 1000 + dx, pp * dy), fontsize=9.5, color=INK,
                arrowprops=dict(arrowstyle="->", color=MUTED, lw=0.8))
ax.axvline(H0 / 1000, color=GRID, lw=1, ls="--"); ax.text(H0 / 1000 + 2, 0.0016, r"$H_0$ = 35000 ft (1.80)", fontsize=9.5, color=MUTED)
ax.legend(frameon=False, fontsize=9.5, loc="lower left", labelcolor=INK)
ax.grid(color=GRID, lw=0.5); plain(ax)
save(fig, "fig-hooke-atmosphere.svg")

# ---------------------------------------------------------------------------------------------------------
# Mariotte's bent tube (1.116): V = 336/(28 + h); four cases computed from the rule, pp. 29 to 33.
CASES = [(14, 8, 18), (28, 6, 34), (56, 4, 64), (84, 3, 93)]   # (h, V, level of the long branch)
for h, V, lev in CASES:
    check(F(336, 28 + h) == V and (12 - V) + h == lev, f"(1.116) case h = {h}")
fig, (a0, ax) = plt.subplots(1, 2, figsize=(11, 4.8), gridspec_kw={"width_ratios": [1, 2.2]})
# left: schematic of the bent tube (not to scale)
a0.set_xlim(0, 10); a0.set_ylim(-1, 13); a0.axis("off")
a0.add_patch(Rectangle((2, 0), 1, 6, fc="none", ec=INK, lw=1.5))
a0.add_patch(Rectangle((6, 0), 1, 12.5, fc="none", ec=INK, lw=1.5))
a0.add_patch(Rectangle((2, -0.6), 5, 0.6, fc=MUTED, ec=INK, lw=1.2))
a0.add_patch(Rectangle((2, 0), 1, 3, fc=MUTED, ec="none"))
a0.add_patch(Rectangle((6, 0), 1, 9.5, fc=MUTED, ec="none"))
a0.add_patch(Rectangle((2, 3), 1, 3, fc=CARD, ec="none"))
a0.plot([2, 3], [6, 6], color=INK, lw=3)
a0.text(1.8, 4.5, "air $V$", ha="right", va="center", fontsize=11, color=ORANGE)
a0.text(1.8, 6.3, "sealed", ha="right", fontsize=9.5, color=MUTED)
a0.text(7.3, 12.3, "open: $p_0$ = 28", fontsize=9.5, color=MUTED)
a0.annotate("", xy=(8.2, 9.5), xytext=(8.2, 3), arrowprops=dict(arrowstyle="<->", color=TEAL))
a0.text(8.4, 6.2, "$h$", fontsize=12, color=TEAL)
a0.plot([3, 8.4], [3, 3], color=GRID, lw=0.8, ls=":"); a0.plot([7, 8.4], [9.5, 9.5], color=GRID, lw=0.8, ls=":")
a0.text(5, -1.0, "schematic, not to scale", ha="center", va="top", fontsize=9, color=MUTED)
hh = np.linspace(0, 90, 200)
ax.plot(hh, 336 / (28 + hh), color=MUTED, lw=2, label=r"$V = 336/(28 + h)$, (1.116)")
for h, V, lev in CASES:
    ax.plot(h, V, "o", color=ORANGE, ms=8, mec=BG, mew=1.5)
    ax.text(h + 1.5, V + 0.35, f"h = {h}, V = {V}; load {28 + h} = {F(12, V)}·28", fontsize=9.5, color=INK)
ax.plot([], [], "o", color=ORANGE, label="Mariotte's four cases, computed from the rule (not readings)")
ax.set_xlabel(r"$h$ (pouces of mercury above the short branch)"); ax.set_ylabel(r"$V$ (pouces of air; $V_0$ = 12)")
ax.set_xlim(0, 100); ax.set_ylim(0, 13); ax.grid(color=GRID, lw=0.5); plain(ax)
ax.legend(frameon=False, fontsize=9.5, loc="upper right", labelcolor=INK)
save(fig, "fig-mariotte.svg")

# ---------------------------------------------------------------------------------------------------------
# The apparatus (§1.3, §1.4): Torricelli tube with Linus's cord, (1.33) and h = q + phi; Boyle's J-tube, (1.35).
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 5.6))
for a in (a1, a2):
    a.set_xlim(0, 10); a.set_ylim(-1.6, 13); a.axis("off")
# left: tube closed at the top, inverted in a dish
a1.add_patch(Rectangle((1.5, -0.2), 6, 1.4, fc=MUTED, ec=INK, lw=1.2))          # dish
a1.add_patch(Rectangle((4, 0.4), 1, 11.6, fc="none", ec=INK, lw=1.5))           # tube
a1.add_patch(Rectangle((4, 0.4), 1, 7.6, fc=MUTED, ec="none"))                  # mercury column
a1.plot([4, 5], [12, 12], color=INK, lw=3)
for yy in np.linspace(8.3, 11.7, 9):                                            # the cord (wavy line)
    pass
cy = np.linspace(8.0, 12.0, 80)
a1.plot(4.5 + 0.18 * np.sin(cy * 9), cy, color=PINK, lw=1.6)
a1.text(5.4, 10.6, "Linus's funiculus:\npull $\\varphi$ on the top\nof the column (F2)", fontsize=9.5, color=PINK)
a1.annotate("", xy=(3.3, 8.0), xytext=(3.3, 1.2), arrowprops=dict(arrowstyle="<->", color=TEAL))
a1.text(2.4, 4.6, "$h$", fontsize=13, color=TEAL)
a1.annotate("", xy=(6.6, 1.25), xytext=(6.6, 3.2), arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.6))
a1.text(6.8, 3.0, "outer air\npush $q$", fontsize=9.5, color=ORANGE)
a1.text(5, -1.2, "Torricelli tube, by (1.33) and (F2): $h = q + \\varphi$;\nstrict reading $q = 0$: $h = \\varphi$", ha="center", va="top", fontsize=10, color=INK)
# right: Boyle's J-tube
a2.add_patch(Rectangle((2, 0), 1, 5, fc="none", ec=INK, lw=1.5))               # short leg
a2.add_patch(Rectangle((6, 0), 1, 12.5, fc="none", ec=INK, lw=1.5))            # long leg
a2.add_patch(Rectangle((2, -0.6), 5, 0.6, fc=MUTED, ec=INK, lw=1.2))            # bend
a2.add_patch(Rectangle((2, 0), 1, 2.6, fc=MUTED, ec="none"))
a2.add_patch(Rectangle((6, 0), 1, 9.0, fc=MUTED, ec="none"))
a2.add_patch(Rectangle((2, 2.6), 1, 2.4, fc=CARD, ec="none"))
a2.plot([2, 3], [5, 5], color=INK, lw=3)
a2.text(1.8, 3.8, "shut-in\nair $V$", ha="right", va="center", fontsize=10, color=ORANGE)
a2.text(1.8, 5.3, "sealed", ha="right", fontsize=9.5, color=MUTED)
a2.annotate("", xy=(8.0, 9.0), xytext=(8.0, 2.6), arrowprops=dict(arrowstyle="<->", color=TEAL))
a2.text(8.2, 5.8, "$h$ = B", fontsize=12, color=TEAL)
a2.plot([3, 8.2], [2.6, 2.6], color=GRID, lw=0.8, ls=":"); a2.plot([7, 8.2], [9.0, 9.0], color=GRID, lw=0.8, ls=":")
a2.annotate("", xy=(6.5, 9.1), xytext=(6.5, 11.6), arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.6))
a2.text(7.2, 11.3, "outer air push $q$\n(open leg)", fontsize=9.5, color=ORANGE)
a2.text(5, -1.2, "Boyle's J-tube, Defence p. 58 to 60: no column hangs,\nso the air carries $p = q + h \\geq h$ (1.35)", ha="center", va="top", fontsize=10, color=INK)
save(fig, "fig-apparatus.svg")

print(f"figures written to {OUT}: 8; {N_ASSERT} checks PASS")
