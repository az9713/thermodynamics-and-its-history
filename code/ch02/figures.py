"""Make the drawn figures of chapter 2 as SVG files in ch02/img/fig-*.svg (dark page palette, as code/ch01/figures.py).
Usage: python -X utf8 code/ch02/figures.py      (PREVIEW=<folder> also writes PNG copies for a visual check)
Every number drawn here is a number printed in ch02/chapter02.md. Each one is recomputed here and asserted against
the printed value, and the printed string itself is asserted to stand in the chapter (function `printed`).
The tables are not typed again: Beighton's table of 1717 comes from code/ch02/ep29_numbers.py and Smeaton's Table I
from code/ch02/ep210_checks.py (both imported with their output silenced; their own asserts run on import).
The cycle of 1690 and the drum of the fire mill are schematics by this book; the cycle is not to scale.
"""
import contextlib, importlib.util, io, os, pathlib, re
from datetime import date
from fractions import Fraction as F
from math import log, pi, sqrt
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Wedge, Circle, FancyArrowPatch

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch02" / "img"
CHAP = re.sub(r"<!--.*?-->", "", (ROOT / "ch02" / "chapter02.md").read_text(encoding="utf-8"), flags=re.S)
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK, BLUE = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6", "#60a5fa"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch02"})   # fixed ids: a rerun with no change rewrites no byte
N_ASSERT = 0
def check(c, label):
    global N_ASSERT
    assert c, "FAILED: " + label
    N_ASSERT += 1
def near(a, b, tol, label):
    check(abs(float(a) - float(b)) <= tol, f"{label}: {float(a)} vs {b}")
def printed(s, label=None):
    """The string s stands in the chapter (comments removed)."""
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
    spec = importlib.util.spec_from_file_location(name, ROOT / "code" / "ch02" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod

# ---------------------------------------------------------------------------------------------------------
# Fig. timeline: dated events 1673 to 1759. Each event carries a string that must stand in the chapter.
EV = [  # (start, end or None, label, colour, string printed in the chapter)
 (date(1673, 2, 10), None, "10 Feb 1673: Huygens's note, 27½ pouces, 1/6 of the air left (§2.1)", TEAL, "10 February 1673"),
 (date(1673, 12, 23), None, "23 Dec 1673: Huygens's trial with powder (§2.1)", TEAL, "23 December 1673"),
 (date(1675, 7, 11), None, "11 Jul 1675: Huygens to Oldenburg about Papin (§2.1)", TEAL, "11 Jul"),
 (date(1679, 5, 25), None, "25 May 1679 OS: Papin to Huygens from London (§2.2)", ORANGE, "25 May 1679"),
 (date(1681, 1, 1), date(1681, 12, 31), "1681: the digester and its lever valve (§2.2)", ORANGE, "1681"),
 (date(1684, 4, 2), None, "2 Apr 1684 OS: Papin temporary curator (§2.2)", ORANGE, "2 April 1684"),
 (date(1687, 11, 23), None, "23 Nov 1687 OS: the Council pays Papin on his leaving (§2.2)", ORANGE, "23 November 1687"),
 (date(1688, 9, 1), date(1688, 9, 30), "Sep 1688: Acta, the fifth of air (§2.3)", ORANGE, "September 1688"),
 (date(1690, 8, 1), date(1690, 8, 31), "Aug 1690: Acta, the steam piston (§2.4)", ORANGE, "August 1690"),
 (date(1695, 3, 1), date(1695, 3, 31), "Mar 1695: Papin at Kassel; Fasciculus (§2.4)", ORANGE, "Kassel from March 1695"),
 (date(1698, 7, 25), None, "25 Jul 1698 OS: Savery's patent (§2.5)", VIOLET, "25 July 1698"),
 (date(1699, 6, 14), None, "14 Jun 1699 OS: Savery's model at the Royal Society (§2.5)", VIOLET, "14 June 1699"),
 (date(1699, 6, 20), None, "20 Jun 1699: Amontons's fire mill read at Paris (§2.6)", PINK, "20 June 1699"),
 (date(1702, 1, 1), date(1702, 12, 31), "1702: Savery, The Miners Friend (§2.5)", VIOLET, "1702"),
 (date(1705, 1, 15), None, "15 Jan 1705: Papin on Savery's engine (§2.7)", ORANGE, "15 January 1705"),
 (date(1707, 9, 25), None, "25 Sep 1707: Papin's boat at Münden (§2.7)", ORANGE, "25 September 1707"),
 (date(1708, 2, 11), None, "11 Feb 1708 OS: Papin's proposition (§2.7)", ORANGE, "11 February 1708"),
 (date(1712, 1, 1), date(1712, 12, 31), "1712: the engine near Dudley Castle (§2.8)", BLUE, "Dudley Castle, 1712"),
 (date(1713, 8, 26), None, "26 Aug 1713: burial of \"Denys Papin\", St Bride's (head)", ORANGE, "26 August 1713"),
 (date(1717, 1, 1), date(1717, 12, 31), "1717: Beighton's table (§2.9)", BLUE, "Hen. Beighton*, 1717"),
 (date(1729, 1, 1), date(1729, 12, 31), "1729: Switzer; Newcomen dies in August (§2.9)", BLUE, "August 1729"),
 (date(1739, 1, 1), date(1739, 12, 31), "1739: Bélidor, Architecture hydraulique II (§2.9)", BLUE, "1739"),
 (date(1744, 1, 1), date(1744, 12, 31), "1744: Desaguliers, Course, vol. II (§2.8, §2.9)", BLUE, "1744"),
 (date(1751, 5, 23), None, "23 May 1751: Blake's cylinders read (§2.10)", INK, "23 May 1751"),
 (date(1757, 2, 17), None, "17 Feb 1757: Fitz-Gerald, air through the boiler (§2.10)", INK, "17 February 1757"),
 (date(1757, 11, 24), None, "24 Nov 1757: Fitz-Gerald's withdrawal (§2.10)", INK, "24 November 1757"),
 (date(1759, 5, 3), date(1759, 5, 10), "3 and 10 May 1759: Smeaton's paper read (§2.10)", INK, "3 and 10 May 1759"),
]
for e in EV:
    printed(e[4])
check(len(EV) == 27 and EV[0][0].year == 1673 and EV[-1][0].year == 1759, "27 events, 1673 to 1759")
check(all(EV[i][0] <= EV[i + 1][0] for i in range(len(EV) - 1)), "events in time order")
def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / 365.25
fig, ax = plt.subplots(figsize=(10, 10.2))
n = len(EV)
for i, (d0, d1, lab, col, _) in enumerate(EV):
    y = n - i
    x0 = yr(d0)
    if d1 is None:
        ax.plot(x0, y, "o", ms=7, color=col, mec=BG, mew=1.5, zorder=3)
        xe = x0
    else:
        x1 = yr(d1) + 1 / 365.25
        ax.add_patch(Rectangle((x0, y - 0.22), max(x1 - x0, 0.35), 0.44, color=col, alpha=0.85, lw=0, zorder=3))
        xe = x0 + max(x1 - x0, 0.35)
    ax.plot([x0, x0], [0.4, y], color=GRID, lw=0.6, zorder=1)
    if x0 < 1712:
        ax.text(xe + 0.8, y, lab, va="center", fontsize=9.6, color=INK)
    else:
        ax.text(x0 - 0.8, y, lab, va="center", ha="right", fontsize=9.6, color=INK)
ax.axhline(0.4, color=GRID, lw=1.5)
for t in range(1675, 1765, 10):
    ax.text(t, 0.05, str(t), ha="center", va="top", fontsize=10, color=MUTED)
    ax.plot([t, t], [0.4, 0.25], color=GRID, lw=1)
ax.set_xlim(1671.5, 1761); ax.set_ylim(-0.6, n + 2.6); ax.axis("off")
for k, (lab, col) in enumerate([("Huygens", TEAL), ("Papin", ORANGE), ("Savery", VIOLET), ("Amontons", PINK),
                                 ("Newcomen engine, Beighton, Bélidor, Desaguliers", BLUE), ("Blake, Fitz-Gerald, Smeaton", INK)]):
    ax.text(1672 + [0, 11, 21, 31, 0, 38][k], n + 2.1 if k < 4 else n + 1.35, "● " + lab, color=col, fontsize=10)
save(fig, "fig-timeline.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. cycle: Papin's cycle of 1690 (p. 411), four states of the one vessel AA. Schematic, not to scale.
for s in ("3 or 4 lineae", "sexaginta", "2½ digitos", "tempus unius minuti", "virga EE", "per foramen L"):
    printed(s)
STATES = [  # (title, piston height as a fraction of the tube, fire, rod EE in H, arrow, note)
 ("1. Water in; piston pushed\nto the bottom; L stopped by MM", 0.0, False, False, None, "water 3 or 4 lineae"),
 ("2. Fire: the vapour lifts\nthe piston; EE springs into H", 1.0, True, True, "up", "vapour, p > p₀"),
 ("3. Fire removed: the vapour\nturns back into water", 1.0, False, True, None, "p ≈ 0 (Papin)"),
 ("4. EE turned out: the air\npresses the piston down", 0.0, False, False, "down", "load lifted"),
]
fig, axs = plt.subplots(1, 4, figsize=(11, 4.6))
for ax, (title, z, fire, held, arrow, note) in zip(axs, STATES):
    ax.set_xlim(-1.6, 1.6); ax.set_ylim(-1.1, 4.4); ax.axis("off"); ax.set_aspect("equal")
    ax.plot([-0.7, -0.7, 0.7, 0.7], [3.0, 0, 0, 3.0], color=INK, lw=2)          # tube AA, closed below
    ax.plot([-0.85, 0.85], [3.0, 3.0], color=MUTED, lw=2)                       # lid II
    ax.add_patch(Rectangle((-0.7, 0), 1.4, 0.12, color=BLUE, alpha=0.9, lw=0))  # the thin layer of water
    py = 0.14 + z * 2.55
    if fire or (z > 0.5 and not arrow == "down" and title.startswith("2")):
        ax.add_patch(Rectangle((-0.68, 0.12), 1.36, py - 0.12, color=ORANGE, alpha=0.22, lw=0))
    ax.add_patch(Rectangle((-0.68, py), 1.36, 0.16, color=TEAL, lw=0))           # piston BB
    ax.plot([0, 0], [py + 0.16, py + 1.25], color=TEAL, lw=3)                    # handle DD
    hy = py + 0.95
    ax.plot([0.55, 0.12 if held else 0.42], [3.35, hy if held else 3.6], color=VIOLET, lw=2.4)  # rod EE about F
    ax.plot(0.6, 3.35, "o", color=VIOLET, ms=4)
    ax.text(0.68, 3.4, "EE", color=VIOLET, fontsize=9)
    if fire:
        for x in (-0.45, 0, 0.45):
            ax.plot([x, x + 0.08, x - 0.05, x], [-0.75, -0.45, -0.3, -0.05], color=ORANGE, lw=2)
        ax.text(0.85, -0.55, "fire", color=ORANGE, fontsize=9)
    if arrow == "up":
        ax.add_patch(FancyArrowPatch((-1.15, 0.8), (-1.15, 2.4), arrowstyle="-|>", mutation_scale=14, color=ORANGE, lw=1.6))
    if arrow == "down":
        ax.add_patch(FancyArrowPatch((-1.15, 2.6), (-1.15, 0.9), arrowstyle="-|>", mutation_scale=14, color=TEAL, lw=1.6))
        ax.add_patch(FancyArrowPatch((1.25, 0.6), (1.25, 2.2), arrowstyle="-|>", mutation_scale=14, color=PINK, lw=1.6))
        ax.text(-1.5, 2.85, "weight of\nthe air", color=TEAL, fontsize=8.5)
    ax.text(0, -1.05, note, ha="center", color=MUTED, fontsize=9)
    ax.set_title(title, fontsize=9.6, color=INK)
check(len(STATES) == 4 and [s[1] for s in STATES] == [0.0, 1.0, 1.0, 0.0], "piston at the bottom, top, top, bottom")
save(fig, "fig-cycle-1690.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. residual air: (2.45) W(s)/(Lambda h) = s + r ln(1 - s), and kappa(r) = 1 - r + r ln r, (2.54).
def W(s, r):
    return s + r * log(1 - s)
def kappa(r):
    return 1 - r + r * log(r)
TAB = [(0.5, "0.3614"), (0.6, "0.4167"), (0.7, "0.4592"), (0.75, "0.4727"), (0.8, "0.4781")]
for s, v in TAB:
    near(W(s, 0.2), float(v), 5e-5, f"(2.45) table at s = {s}")
    printed(v)
near(kappa(0.2), 0.4781, 5e-5, "(2.46)"); printed("0.4781")
near(kappa(1 / 6), 0.5347, 5e-5, "(2.47)"); printed("0.5347")
near(kappa(0.1867), 0.5, 5e-5, "(2.53) 0.1867"); near(kappa(0.15), 0.5654, 5e-5, "(2.53) 0.15"); near(kappa(0.25), 0.4034, 5e-5, "(2.53) 0.25")
for v in ("0.1867", "0.5654", "0.4034", "4.38 %"):
    printed(v)
near((0.5 - kappa(0.2)) / 0.5 * 100, 4.38, 0.005, "4.38 % below Papin's 1/2")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.4))
s = np.linspace(0, 0.95, 400)
for r, col, lab in ((0.2, ORANGE, "r = 1/5 (Papin 1688)"), (1 / 6, TEAL, "r = 1/6 (Huygens 1673)")):
    a1.plot(s, [W(x, r) for x in s], color=col, lw=2, label=lab)
    a1.plot(1 - r, kappa(r), "o", color=col, ms=7, mec=BG)
a1.plot([x for x, _ in TAB], [float(v) for _, v in TAB], "s", color=ORANGE, ms=5, mfc=BG, label="table of §2.3, r = 1/5")
a1.axhline(0.5, color=PINK, lw=1, ls="--"); a1.text(0.02, 0.51, "Papin's \"subduplum\", ½", color=PINK, fontsize=9.5)
a1.annotate("0.4781 at s = 0.8", (0.8, 0.4781), (0.3, 0.24), color=ORANGE, fontsize=9.5, arrowprops=dict(arrowstyle="-", color=ORANGE, lw=0.8))
a1.annotate("0.5347 at s = 5/6", (5 / 6, kappa(1 / 6)), (0.5, 0.62), color=TEAL, fontsize=9.5, arrowprops=dict(arrowstyle="-", color=TEAL, lw=0.8))
a1.set_xlabel("fraction of the stroke run, s"); a1.set_ylabel("work / work on a void, W(s)/(Λh)")
a1.set_xlim(0, 1); a1.set_ylim(0, 0.7); a1.grid(color=GRID, lw=0.5); plain(a1)
a1.legend(frameon=False, fontsize=9, loc="lower right")
rr = np.linspace(0.005, 0.995, 400)
a2.plot(rr, [kappa(x) for x in rr], color=INK, lw=2)
for r, v, col in ((0.15, 0.5654, MUTED), (1 / 6, 0.5347, TEAL), (0.1867, 0.5, PINK), (0.2, 0.4781, ORANGE), (0.25, 0.4034, MUTED)):
    a2.plot(r, v, "o", color=col, ms=6, mec=BG)
a2.text(0.27, 0.42, "r = 0.25: 0.4034", color=MUTED, fontsize=9); a2.text(0.17, 0.6, "r = 0.15: 0.5654", color=MUTED, fontsize=9)
a2.text(0.205, 0.5, "κ = ½ at r = 0.1867", color=PINK, fontsize=9)
a2.set_xlabel("fraction of the air left, r"); a2.set_ylabel("best work / work on a void, κ(r)")
a2.set_xlim(0, 1); a2.set_ylim(0, 1); a2.grid(color=GRID, lw=0.5); plain(a2)
save(fig, "fig-residual-air.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. loads: Newcomen's rule (2.181), (2.182); Griff (2.183); Beighton (2.188); Belidor (2.191) to (2.194).
def rule(d, c):
    q, rho = divmod(d * d, 10)
    return F(c * q + 10 * rho, d * d)
near(rule(22, 112), 11.19, 0.005, "N(22), c = 112"); check(rule(22, 112) == F(1354, 121), "1354/121")
near(rule(22, 120), 11.98, 0.005, "N(22), c = 120"); check(rule(22, 120) * 484 == 5800, "5800 lb")
check(all(rule(d, 100) == 10 for d in range(1, 41)), "c = 100: 10 everywhere")
check(all(rule(d, 112) > 11 for d in range(8, 41)) and rule(6, 112) == 11 and rule(7, 112) < 11, "(2.181) (ii)")
modern_round = 14.735 * pi / 4
near(modern_round, 11.573, 0.0005, "modern round inch at 30 in")
for v in ("11.19", "11.98", "11.573", "5416", "5800"):
    printed(v)
griff = F(32, 48); check(griff == F(2, 3), "(2.183)")
atm_b = 14 + F(13, 16)
beig_found = F(8) / atm_b; near(beig_found, 0.54, 0.005, "8/14.8125 = 0.54"); printed("8/14.8125 = 0.54")
psi27 = 4500 / (pi / 4 * 27 ** 2); near(psi27, 7.86, 0.005, "(2.188) 7.86"); printed("7.86")
bel_L = F(275, 56) * 2205; check(bel_L == F(86625, 8), "(2.191)")
bel_pr, bel_own = F(9165), F(5462 + 4000)
near(F(10828) / bel_pr, 1.18, 0.005, "1.18"); near(F(10828) / bel_own, 1.14, 0.005, "1.14")
printed("\\frac{10\\,828}{9165} = 1.18"); printed("\\frac{10\\,828}{9462} = 1.14")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1.1, 1]})
ds = np.arange(1, 41)
for c, col, lab in ((120, TEAL, "hundred of 120 lb"), (112, ORANGE, "hundred of 112 lb, (2.181)"), (100, MUTED, "hundred of 100 lb")):
    a1.plot(ds, [float(rule(int(d), c)) for d in ds], "o-", color=col, ms=3.5, lw=1, label=lab)
a1.axhspan(11, 12, color=VIOLET, alpha=0.12, lw=0); a1.text(1.5, 11.75, "\"between 11 and 12\" (N.B., p. 482)", color=VIOLET, fontsize=9)
a1.axhline(modern_round, color=PINK, lw=1, ls="--"); a1.text(24, modern_round - 0.2, "30 in of mercury, modern: 11.573", color=PINK, fontsize=9)
a1.axvline(22, color=GRID, lw=1); a1.text(21.6, 9.75, "Griff, 22 in", color=MUTED, fontsize=9, ha="right")
a1.annotate("11.19", (22, 11.19), (25, 10.75), color=ORANGE, fontsize=9.5, arrowprops=dict(arrowstyle="-", color=ORANGE, lw=0.8))
a1.annotate("11.98 (5800 lb, p. 468)", (22, 11.98), (25, 12.3), color=TEAL, fontsize=9.5, arrowprops=dict(arrowstyle="-", color=TEAL, lw=0.8))
a1.set_xlabel("diameter of the cylinder, inches"); a1.set_ylabel("lb on one round inch, N(d)")
a1.set_ylim(9.6, 12.6); a1.set_xlim(0, 41); a1.grid(color=GRID, lw=0.5); plain(a1); a1.legend(frameon=False, fontsize=8.8, loc="lower right", bbox_to_anchor=(1, 0.12))
BARS = [  # (label, fraction of the atmosphere carried, colour)
 ("Griff (Desaguliers, p. 482): 32 of 48 hundred", float(griff), ORANGE),
 ("Beighton 1717: about 8 lb on an inch", float(beig_found), BLUE),
 ("Beighton's example: 7.86 lb on a sq. in", psi27 / float(atm_b), BLUE),
 ("Bélidor, printed total 9165 of 10 828 livres", float(bel_pr / F(10828)), VIOLET),
 ("Bélidor, sum of his terms 9462 of 10 828", float(bel_own / F(10828)), VIOLET),
]
for k, (lab, v, col) in enumerate(BARS):
    y = len(BARS) - k
    a2.barh(y, v, color=col, height=0.55, alpha=0.9)
    a2.text(0.02, y + 0.42, lab, fontsize=8.8, color=INK, va="center")
    a2.text(v + 0.01, y, f"{v:.3f}", fontsize=8.8, color=MUTED, va="center")
a2.axvspan(2 / 3, 3 / 4, color=ORANGE, alpha=0.12, lw=0); a2.text(0.672, 0.25, "2/3 to 3/4 (p. 482)", color=ORANGE, fontsize=8.8)
a2.axvline(5 / 6, color=PINK, lw=1, ls="--"); a2.text(0.835, 5.85, "Bélidor's\nrule, 5/6", color=PINK, fontsize=8.8)
a2.set_xlim(0, 1); a2.set_ylim(0, 6.4); a2.set_yticks([]); a2.set_xlabel("load / load of the atmosphere on the piston")
a2.grid(axis="x", color=GRID, lw=0.5); plain(a2)
save(fig, "fig-loads.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. Beighton: steam ratio (2.185), (2.185b) and the hour column of the table of 1717 (p. 535).
e29 = load("ep29_numbers")
beta = e29.beta; lo, hi = e29.lo, e29.hi
near(beta, 2669.4, 0.05, "beta"); near(lo, 2426.7, 0.05, "lo"); near(hi, 2966.0, 0.05, "hi"); near(e29.beta_mod, 1671.7, 0.06, "modern")
for v in ("2669.4", "2426.7", "2966.0", "13 338", "1672"):
    printed(v)
rows = sorted(e29.T.items())
check(len(rows) == 15, "15 rows of the table")
hour_pc = []
for d, r in rows:
    hour = r[5][0] * 63 + r[5][1]
    hour_pc.append((float(d), (hour / (60 * float(F(r[3]))) - 1) * 100))
near(dict(hour_pc)[11.0], (23280 / 20280 - 1) * 100, 1e-9, "11 in")
check(sum(abs(F(rr[5][0] * 63 + rr[5][1]) - 60 * F(rr[3])) <= 6 for _, rr in rows) == 10, "10 of 15 hour cells within 6 gallons")
printed("in 10 of 15 rows")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw={"width_ratios": [1, 1.25]})
vals = [("printed, p. 534", 13338, PINK), ("his own data, (2.185)", float(beta), ORANGE), ("modern, 100 °C [assumption]", e29.beta_mod, MUTED)]
for k, (lab, v, col) in enumerate(vals):
    a1.barh(3 - k, v, color=col, height=0.55)
    a1.text(max(v, float(hi) if k == 1 else v) + 250, 3 - k, f"{v:,.1f}".replace(",", " ").replace(".0", "") if k == 0 else f"{v:.1f}", va="center", color=INK, fontsize=9.5)
    a1.text(150, 3 - k + 0.42, lab, fontsize=9, color=INK)
a1.errorbar(float(beta), 2, xerr=[[float(beta - lo)], [float(hi - beta)]], fmt="none", ecolor=INK, capsize=4, lw=1.2)
a1.set_xlim(0, 16500); a1.set_ylim(0.4, 3.75); a1.set_yticks([]); a1.set_xlabel("volume of steam / volume of water")
a1.grid(axis="x", color=GRID, lw=0.5); plain(a1)
xs = [d for d, _ in hour_pc]; ys = [v for _, v in hour_pc]
cols = [PINK if abs(v) > 0.5 else TEAL for v in ys]
a2.scatter(xs, ys, c=cols, s=30, zorder=3)
a2.axhline(0, color=GRID, lw=1)
a2.annotate("11 in: 369 hhd 33 gal = 388 × 60;\nthe printed \"338.\" a minute", (11, dict(hour_pc)[11.0]), (6.6, 11.5), fontsize=8.8, color=PINK,
            arrowprops=dict(arrowstyle="-", color=PINK, lw=0.8))
a2.annotate("5 in: follows the cell \"1.7\"", (5, dict(hour_pc)[5.0]), (5.6, -11), fontsize=8.8, color=PINK, arrowprops=dict(arrowstyle="-", color=PINK, lw=0.8))
a2.set_xlabel("bore of the pump, inches"); a2.set_ylabel("hour cell / (60 × gal a minute) − 1, %")
a2.set_xlim(3.5, 12.5); a2.grid(color=GRID, lw=0.5); plain(a2)
save(fig, "fig-beighton.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. Smeaton: Table I, p. 115, each printed Power and Effect against its own product (2.233).
e210 = load("ep210_checks")
T1 = e210.T1
check(len(T1) == 27, "27 rows")
def lbs(p):
    return F(p[0]) + F(p[1], 16)
def half(s):
    return F(1, 2) / 10 ** len(s.split(".")[1]) if "." in s else F(1, 2)
dP, dE, bP, bE = [], [], [], []
for (n_, hd, tu, vh, tm, leq, lmax, wat, Pp, Ep, PE, vr, Lr) in T1:
    Pc, Ec = F(wat) * F(vh), lbs(lmax) * F(tm) * F(9, 2)
    dP.append(float((F(Pp) - Pc) / Pc) * 100); dE.append(float((F(Ep) - Ec) / Ec) * 100)
    bP.append(float(half(wat) / F(wat) + half(vh) / F(vh) + half(Pp) / F(Pp)) * 100)
    bE.append(float(F(1, 32) / lbs(lmax) + half(tm) / F(tm) + half(Ep) / F(Ep)) * 100)
flag = [k + 1 for k in range(27) if abs(dP[k]) > 0.5 or abs(dE[k]) > 0.5]
beyond = [k for k in flag if abs(dP[k - 1]) > bP[k - 1] or abs(dE[k - 1]) > bE[k - 1]]
check(flag == [1, 3, 4, 6, 7, 11, 13, 16, 18, 19, 20, 21, 22], "(2.233) 13 rows")
check(beyond == [4, 6, 7, 11, 19, 20], "6 rows beyond the digit bound")
printed("13 of 27 rows: } 1, 3, 4, 6, 7, 11, 13, 16, 18, 19, 20, 21, 22")
near(dE[19], -1.86, 0.005, "row 20 Effect -1.86 %"); printed("−1.86 %")
near(dP[10], 0.69, 0.005, "row 11 Power +0.69 %"); printed("+0.69 %")
fig, axs = plt.subplots(2, 1, figsize=(11, 6.4), sharex=True)
rowsx = np.arange(1, 28)
for ax, d, b, lab in ((axs[0], dP, bP, "Power, col. 9"), (axs[1], dE, bE, "Effect, col. 10")):
    ax.axhspan(-0.5, 0.5, color=TEAL, alpha=0.12, lw=0)
    ax.axhline(0, color=GRID, lw=1)
    for k in range(27):
        col = PINK if (k + 1) in beyond else (ORANGE if (k + 1) in flag else TEAL)
        ax.errorbar(k + 1, d[k], yerr=b[k], fmt="o", color=col, ecolor=col, ms=5, capsize=2, lw=1)
    ax.set_ylabel(f"{lab}:\nprinted / product − 1, %", fontsize=10)
    ax.set_ylim(-3.6, 3.6); ax.grid(color=GRID, lw=0.5); plain(ax)
    for x in (10.5, 17.5, 21.5, 24.5, 26.5):
        ax.axvline(x, color=GRID, lw=0.8, ls=":")
axs[0].text(0.6, 2.75, "band ±0.5 % (the criterion of (2.233)); bar: bound of the printed digits of the row", color=MUTED, fontsize=9)
axs[1].text(0.6, 2.75, "teal: inside 0.5 %; orange: outside 0.5 %, inside the digit bound; pink: outside both", color=MUTED, fontsize=9)
for x, t in ((5.5, "1st hole"), (14, "2d"), (19.5, "3d"), (23, "4th"), (25.5, "5th"), (27, "6th")):
    axs[1].text(x, -3.35, t, ha="center", fontsize=8.8, color=MUTED)
axs[1].set_xticks(rowsx); axs[1].tick_params(axis="x", labelsize=8.5); axs[1].set_xlabel("row of Table I")
save(fig, "fig-smeaton.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. fire mill: Amontons 1699, pp. 123 to 125; (2.118), (2.117), (2.121), (2.119), (2.120), (2.129), (2.133).
P7 = F(22, 7)
vol = P7 * (36 - 16) * 12; check(vol == F(5280, 7) and vol == 754 + F(2, 7), "(2.118) 754 2/7")
quarter = vol / 4; check(quarter == 188 + F(4, 7), "188 4/7")
check(quarter * 70 == 13200 and quarter * 70 - 1200 == 12000, "13 200 and 12 000 livres")
force = 12000 * F(11, 14); check(force == 9428 + F(4, 7), "(2.117)")
h157 = force / 60; check(h157 == 157 + F(1, 7), "157 1/7 horses")
h39 = h157 * F(9, 36); check(h39 == 39 + F(2, 7), "(2.121) 39 2/7")
h_alt = 12000 * F(7, 11) / 60 * F(9, 36); near(h_alt, 31.82, 0.005, "(2.120) 31.82")
h_thick_alt = h_alt * F(76, 75); near(h_thick_alt, 32.24, 0.005, "(2.129) 32.24")
h_thick = h39 * F(76, 75); near(h_thick, 39.81, 0.005, "(2.129) 39.81")
check(F(76, 15) == (F(216 - 64, 3)) / (F(36 - 16, 2)), "(2.129) 76/15")
circ = P7 * 10; check(circ == 31 + F(3, 7), "31 3/7 pieds")
Wmill = force * circ / 36; near(Wmill, 8231.3, 0.05, "(2.133)")
h_paris = Wmill / (F(60 * 12000, 3600)); near(h_paris, 41.16, 0.005, "lieue de Paris 41.16")
for v in ("754 2/7", "188 4/7", "13 200", "9428 4/7", "39\\tfrac27", "31.82", "32.24", "39.81", "41.16", "8231.3", "234 men"):
    printed(v)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 5), gridspec_kw={"width_ratios": [1, 1.15]})
a1.set_aspect("equal"); a1.axis("off"); a1.set_xlim(-8.2, 8.2); a1.set_ylim(-8.4, 7.6)
a1.add_patch(Wedge((0, 0), 6, 0, 360, width=2, color=CARD, ec=INK, lw=1.2))
a1.add_patch(Wedge((0, 0), 6, -90, 0, width=2, color=BLUE, alpha=0.75, lw=0))    # a quarter of the cells, position schematic
a1.add_patch(Circle((0, 0), 5, fill=False, ec=ORANGE, lw=1, ls="--"))
for k in range(24):
    t = k * pi / 12
    a1.plot([4 * np.cos(t), 6 * np.cos(t)], [4 * np.sin(t), 6 * np.sin(t)], color=GRID, lw=0.8)
a1.plot([0, 0], [0, 4], color=MUTED, lw=1); a1.text(0.2, 2, "4", color=MUTED, fontsize=10)
a1.plot([0, -6 * np.cos(pi / 4)], [0, 6 * np.sin(pi / 4)], color=MUTED, lw=1); a1.text(-2.6, 2.8, "6", color=MUTED, fontsize=10)
a1.text(-7.9, -6.6, "radius 5: middle of the cells\n(circle 31 3/7 pieds at π = 22/7)", color=ORANGE, fontsize=8.8)
a1.text(3.6, -7.2, "¼ of the cells:\n188 4/7 cubic pieds,\n13 200 livres", color=BLUE, fontsize=8.8)
a1.add_patch(Rectangle((-8, -8.4), 16, 1.0, color=BLUE, alpha=0.18, lw=0)); a1.text(-7.8, -8.15, "cold water", color=MUTED, fontsize=8.5)
for y in (-1.5, 0, 1.5):
    a1.plot([-7.6, -7.0, -7.4, -6.9], [y - 0.5, y - 0.2, y + 0.1, y + 0.4], color=ORANGE, lw=2)
a1.text(-8.1, 2.3, "fire\nat BB", color=ORANGE, fontsize=8.8)
a1.text(0, 7.1, "drum 12 pieds across, 12 pieds long; cells 2 pieds deep:\n754 2/7 cubic pieds, (2.118). Not to scale in angle.",
        ha="center", color=INK, fontsize=8.8)
BARS = [  # (label, horses, colour)
 ("Amontons, p. 125: 11/14, at 36 s a turn", float(h39), ORANGE),
 ("thick ring, 11/14 × 76/75, (2.129)", float(h_thick), ORANGE),
 ("water spread in angle, 7/11, (2.120)", float(h_alt), TEAL),
 ("thick ring, 7/11 × 76/75, (2.129)", float(h_thick_alt), TEAL),
 ("lieue de Paris, 12 000 pieds [assumption], (2.133)", float(h_paris), VIOLET),
]
for k, (lab, v, col) in enumerate(BARS):
    y = len(BARS) - k
    a2.barh(y, v, color=col, height=0.55, alpha=0.9)
    a2.text(0.6, y + 0.42, lab, fontsize=8.8, color=INK, va="center")
    a2.text(v + 0.5, y, f"{v:.2f}", fontsize=8.8, color=MUTED, va="center")
a2.set_xlim(0, 50); a2.set_ylim(0.3, 6.1); a2.set_yticks([]); a2.set_xlabel("horses in place of which the mill stands")
a2.grid(axis="x", color=GRID, lw=0.5); plain(a2)
a2.text(0.6, 5.85, "force 12 000 livres × factor; 60 livres a horse; 9/36 of the 157 1/7 at 400 turns", fontsize=8.6, color=MUTED)
save(fig, "fig-fire-mill.svg")

made = sorted(p.name for p in OUT.glob("fig-*.svg"))
check(made == sorted(["fig-timeline.svg", "fig-cycle-1690.svg", "fig-residual-air.svg", "fig-loads.svg", "fig-beighton.svg",
                      "fig-smeaton.svg", "fig-fire-mill.svg"]), f"figure files {made}")
print(f"figures {len(made)}: {', '.join(made)}; asserts {N_ASSERT}")
print("PASS")
