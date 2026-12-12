"""Make the drawn figures of chapter 5 as SVG files in ch05/fig/fig-*.svg (dark page palette, as code/ch04/figures.py).
Usage: python -X utf8 code/ch05/figures.py      (PREVIEW=<folder> also writes PNG copies for a visual check)
Every number drawn here is a number printed in ch05/chapter05.md (the string CHAP below is its text without the comments and
without the figure blocks). Each one is recomputed here and asserted against the printed value, and the printed string itself is
asserted to stand in the chapter (function `printed`).
Tables are not typed again where a script of the chapter holds them: the bladder and the loss trials (ep51_numbers.py), the tables of
fixed air (ep52_numbers.py), the sealed retorts (ep54_numbers.py), the nitrous test and the red lead (ep55_numbers.py), the calx of mercury
(ep56_numbers.py) are imported with their output silenced; their own asserts run on import.
The figures state in their captions that they are drawn by this book (see ch05/FIGURES.md).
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
OUT = ROOT / "ch05" / "fig"
OUT.mkdir(exist_ok=True)
_t = (ROOT / "ch05" / "chapter05.md").read_text(encoding="utf-8")
_t = re.sub(r"<figure id=.*?</figure>", "", _t, flags=re.S)
CHAP = re.sub(r"<!--.*?-->", "", _t, flags=re.S)
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK, BLUE = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6", "#60a5fa"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch05"})   # fixed ids: a rerun with no change rewrites no byte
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
    spec = importlib.util.spec_from_file_location(name, ROOT / "code" / "ch05" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod

# ---------------------------------------------------------------------------------------------------------
# Fig. timeline: dated events 1731 to 1778. Each event carries a string that must stand in the chapter.
EV = [  # (date, label, colour, string printed in the chapter)
 (date(1731, 10, 10), "10 Oct 1731: Cavendish born at Nice (§5.1)", TEAL, "10 October 1731"),
 (date(1743, 8, 26), "26 Aug 1743: Lavoisier born at Paris (§5.3)", ORANGE, "26 August 1743"),
 (date(1749, 12, 5), "5 Dec 1749 (24 Nov OS): Cavendish admitted at Peterhouse (§5.1)", TEAL, "24 November 1749"),
 (date(1766, 5, 12), "12 May 1766: Cavendish's paper received (§5.1)", TEAL, "12 May 1766"),
 (date(1766, 11, 13), "13 Nov 1766: the last reading of the paper (§5.2)", TEAL, "13 November 1766"),
 (date(1771, 12, 16), "16 Dec 1771: Lavoisier marries Marie-Anne Paulze (§5.3)", ORANGE, "16 December 1771"),
 (date(1773, 12, 7), "7 Dec 1773: report of the commissioners on the Opuscules (§5.3)", ORANGE, "7 December 1773"),
 (date(1774, 2, 14), "14 Feb 1774: first sealed experiment, tin in a retort (§5.4)", ORANGE, "14 February 1774"),
 (date(1774, 8, 1), "1 Aug 1774: Priestley extracts an air from a red calx (§5.5)", PINK, "1 August 1774"),
 (date(1774, 9, 30), "30 Sep 1774: Scheele's letter to Lavoisier (§5.7)", VIOLET, "30 September 1774"),
 (date(1774, 11, 12), "12 Nov 1774: Lavoisier reads the memoir on the sealed retort (§5.4)", ORANGE, "12 November 1774"),
 (date(1775, 3, 9), "9 Mar 1775: Priestley's nitrous-air test, two ninths (§5.5)", PINK, "9 March"),
 (date(1775, 4, 26), "26 Apr 1775: Lavoisier reads the memoir on the calx of mercury (§5.6)", ORANGE, "26 April 1775"),
 (date(1775, 5, 25), "25 May 1775: Priestley's letter read at the Royal Society (§5.5)", PINK, "25 May 1775"),
 (date(1777, 7, 13), "13 Jul 1777: Bergman's Vorbericht to Scheele's book (§5.7)", VIOLET, "13 July 1777"),
 (date(1778, 8, 8), "8 Aug 1778: Lavoisier's second reading of the calx memoir (§5.6)", ORANGE, "8 August 1778"),
]
for e in EV:
    printed(e[3])
check(len(EV) == 16 and EV[0][0].year == 1731 and EV[-1][0].year == 1778, "16 events, 1731 to 1778")
check([e[0] for e in EV] == sorted(e[0] for e in EV), "events in date order")
def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / 365.25
fig, ax = plt.subplots(figsize=(10.4, 7.6))
n = len(EV)
for i, (d0, lab, col, _) in enumerate(EV):
    y = n - i
    x0 = yr(d0)
    ax.plot(x0, y, "o", ms=7, color=col, mec=BG, mew=1.5, zorder=3)
    ax.plot([x0, x0], [0.4, y], color=GRID, lw=0.6, zorder=1)
    if x0 < 1760:
        ax.text(x0 + 1.0, y, lab, va="center", fontsize=9.2, color=INK)
    else:
        ax.text(x0 - 1.0, y, lab, va="center", ha="right", fontsize=9.2, color=INK)
ax.axhline(0.4, color=GRID, lw=1.5)
for t in range(1730, 1790, 10):
    ax.text(t, 0.05, str(t), ha="center", va="top", fontsize=10, color=MUTED)
    ax.plot([t, t], [0.4, 0.25], color=GRID, lw=1)
ax.set_xlim(1700, 1790); ax.set_ylim(-0.6, n + 2.2); ax.axis("off")
for k, (lab, col) in enumerate([("Cavendish", TEAL), ("Lavoisier", ORANGE), ("Priestley", PINK), ("Scheele and Bergman", VIOLET)]):
    ax.text(1702 + 40 * (k % 2), n + 2.0 - 0.8 * (k // 2), "● " + lab, color=col, fontsize=9.6)
save(fig, "fig-timeline.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. bladder: N as a function of d_a (5.3), the two printed bladder values and the loss result (5.20); the six printed N (5.13).
e51 = load("ep51_numbers")
V, DB = 38400, 41
Nf = lambda d: V / (V / d - DB)
near(Nf(800), 5485.71, 5e-3, "N at 800"); near(Nf(850), 9194.37, 5e-3, "N at 850"); near(float(e51.Nloss), 8411.53, 5e-3, "N loss")
near(float(e51.d_star), 842.75, 5e-3, "d_a*"); near(Nf(float(e51.d_star)), float(e51.Nloss), 1e-6, "N at d_a*")
near(float(e51.m6), 8756.83, 5e-3, "mean of six"); near(math.sqrt(float(sum((F(x) - e51.m6) ** 2 for x in e51.printed) / 5)), 316.16, 5e-3, "SD of six")
for s in ("5485.71", "9194.37", "8411.53", "842.75", "8756.83", "316.16", "129.07", "8909.13", "9073.05", "8917.38", "8973", "8410", "8300", "8910", "9030", "8918", "8760"):
    printed(s)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.6, 4.5), gridspec_kw={"width_ratios": [1.1, 1]})
dd = np.linspace(780, 880, 300)
a1.plot(dd, [Nf(d) for d in dd], color=TEAL, lw=2, label=r"$N = V/(V/d_a - \Delta_b)$, $V$ = 38 400, $\Delta_b$ = 41")
for d, c in ((800, ORANGE), (850, ORANGE)):
    a1.plot(d, Nf(d), "o", color=c, ms=8, mec=BG)
a1.text(802, Nf(800) - 560, "800: 5485.71 (printed 5490)", fontsize=8.8, color=ORANGE)
a1.text(790, Nf(850) + 150, "850: 9194.37 (printed 9200)", fontsize=8.8, color=ORANGE)
a1.axhline(float(e51.Nloss), color=PINK, lw=1.2, ls="--"); a1.text(781, float(e51.Nloss) + 140, "loss of weight, zinc: 8411.53 (printed 8410)", fontsize=8.8, color=PINK)
a1.plot(float(e51.d_star), float(e51.Nloss), "s", color=PINK, ms=8, mec=BG); a1.text(float(e51.d_star) + 2, float(e51.Nloss) - 1500, "d_a* = 842.75", fontsize=8.8, color=PINK, ha="left")
a1.set_xlabel("d_a, the weight of water over the weight of common air"); a1.set_ylabel("N, times lighter than water"); a1.set_xlim(780, 880); a1.set_ylim(3000, 16000)
a1.legend(frameon=False, fontsize=8.4, loc="upper left"); a1.grid(color=GRID, lw=0.5); plain(a1)
lab6 = ["zinc, vitriolic acid", "zinc, no inputs", "zinc, spirit of salt", "zinc, no inputs", "iron", "tin"]
check(list(e51.printed) == [8410, 8300, 8910, 9030, 8973, 8918], "six printed densities")
recomp = {0: float(e51.out["zinc 1"][2]), 2: float(e51.out["zinc 2 (spirit of salt)"][2]), 4: float(e51.out["iron"][2]), 5: float(e51.out["tin"][2])}
a2.plot(range(6), e51.printed, "o", color=TEAL, ms=8, mec=BG, label="printed (p. 155, p. 156)")
a2.plot(list(recomp), list(recomp.values()), "x", color=PINK, ms=9, mew=2, label="recomputed from the printed inputs")
a2.axhline(float(e51.m6), color=ORANGE, lw=1.2, ls="--", label="mean of the six: 8756.83 (printed 8760)")
a2.fill_between([-0.5, 5.5], float(e51.m6) - 129.07, float(e51.m6) + 129.07, color=ORANGE, alpha=0.15, lw=0)
a2.set_xticks(range(6)); a2.set_xticklabels(lab6, rotation=28, ha="right", fontsize=8.4); a2.set_xlim(-0.5, 5.5)
a2.text(2.0, 8210, "band: the standard error of the mean, 129.07", fontsize=8.4, color=ORANGE)
a2.annotate("iron: printed 8973,\nrecomputed 9073.05", xy=(4, 9073.05), xytext=(4.55, 9300), ha="center", fontsize=8.4, color=PINK, arrowprops=dict(arrowstyle="-", color=PINK, lw=0.8))
a2.set_ylim(8100, 9750); a2.set_ylabel("N, times lighter than water"); a2.legend(frameon=False, fontsize=8.2, loc="upper left"); a2.grid(color=GRID, lw=0.5); plain(a2)
fig.subplots_adjust(wspace=0.22)
save(fig, "fig-bladder.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. ratios: the ratio x_a/x_w of air to water (Tables 1 and 2) in the four portions (ep52_numbers.py section A).
e52 = load("ep52_numbers")
r1 = [float(r[1] / r[0]) for r in e52.tab(e52.T1)]; r2 = [float(r[1] / r[0]) for r in e52.tab(e52.T2)]
check([round(v, 2) for v in r1] == [1.16, 1.01, 0.59, 0.54] and [round(v, 2) for v in r2] == [2.19, 1.88, 1.39, 0.65], "ratios")
near(r1[0] / r1[3], 2.13, 5e-3, "2.13"); near(r2[0] / r2[3], 3.36, 5e-3, "3.36")
for s in ("1.16", "1.01", "0.59", "0.54", "2.19", "1.88", "1.39", "0.65", "2.13", "3.36"):
    printed(s)
fig, ax = plt.subplots(figsize=(7.4, 4.0))
ax.plot(range(1, 5), r1, "o-", color=TEAL, ms=7, lw=1.4, label="Table 1: water")
ax.plot(range(1, 5), r2, "s-", color=ORANGE, ms=7, lw=1.4, label="Table 2: spirit of wine")
for k in range(4):
    ax.text(k + 1.06, r1[k] - 0.02, f"{r1[k]:.2f}", fontsize=8.8, color=TEAL, va="top"); ax.text(k + 1.06, r2[k] + 0.04, f"{r2[k]:.2f}", fontsize=8.8, color=ORANGE, va="bottom")
ax.text(3.0, 2.05, "first ratio over last: 3.36", fontsize=8.8, color=ORANGE, ha="center"); ax.text(2.2, 0.34, "first ratio over last: 2.13", fontsize=8.8, color=TEAL, ha="center")
ax.set_xticks(range(1, 5)); ax.set_xticklabels(["portion 1", "portion 2", "portion 3", "portion 4"]); ax.set_xlim(0.7, 4.6); ax.set_ylim(0.25, 2.5)
ax.set_ylabel(r"$x_a/x_w$, air over water"); ax.legend(frameon=False, fontsize=9, loc="upper right"); ax.grid(color=GRID, lw=0.5); plain(ax)
save(fig, "fig-ratios.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. fractions: the weight fraction of fixed air in four substances, as printed and as recomputed (ep52_numbers.py section D).
chi_m = float(e52.chi_m)
near(chi_m, 0.40851, 5e-6, "marble"); near(134 / 254, 0.52756, 5e-6, "sal ammoniac"); near(93.5 / 328.25, 0.28484, 5e-6, "pearl ashes")
for s in ("0.4085", "0.5276", "0.2848", "0.423", "0.407", "0.408", "0.528", "0.538", "0.284", "0.287"):
    printed(s)
FR = [("marble", [0.407, 0.408], chi_m), ("sal ammoniac", [0.528, 0.538], 134 / 254), ("pearl ashes", [0.284, 0.287], 93.5 / 328.25), ("crystals", [0.423], None)]
fig, ax = plt.subplots(figsize=(8.6, 3.8))
for i, (nm, pr, cp) in enumerate(FR):
    y = len(FR) - i
    ax.plot(pr, [y] * len(pr), "D", color=TEAL, ms=8, mec=BG, label="printed" if i == 0 else None)
    if cp is not None:
        ax.plot([cp], [y], "o", mfc="none", mec=ORANGE, mew=2, ms=11, label="recomputed from the printed weights" if i == 0 else None)
        ax.text(cp, y + 0.27, f"{cp:.4f}", fontsize=8.8, color=ORANGE, ha="center")
    ax.text(0.62, y, nm, fontsize=9.6, va="center", ha="left", color=INK)
    ax.text(min(pr) - 0.012, y, " to ".join(f"{p:.3f}" for p in pr) if len(pr) > 1 else f"{pr[0]:.3f}", fontsize=8.8, color=TEAL, ha="right", va="center")
ax.set_xlim(0.2, 0.8); ax.set_ylim(0.4, len(FR) + 0.7); ax.set_yticks([])
ax.set_xlabel("weight of fixed air over weight of the substance")
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.5); ax.legend(frameon=False, fontsize=8.8, loc="lower left", bbox_to_anchor=(0.0, 0.0))
save(fig, "fig-fractions.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. retort: the change of the sealed weight u, against the two predictions (ep54_numbers.py sections 5, 6, 10).
e54 = load("ep54_numbers")
u1, u2h, u2n = float(e54.u1), -1.00, 1.62
near(u1, -0.27, 1e-12, "u1"); near(e54.se_u1, 0.357, 5e-4, "SE 1"); near(e54.se_u2, 0.412, 5e-4, "SE 2")
near(float(e54.g1) * 100, 0.0677, 5e-5, "0.0677"); near(float(e54.g2) * 100, 0.2170, 5e-5, "0.2170")
for s in ("0.27", "3.12", "1.00", "1.62", "10.00", "0.357", "0.412", "0.0677", "0.2170", "0.469", "1.25", "0.76 standard errors"):
    printed(s)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.6, 4.0), gridspec_kw={"width_ratios": [1.5, 1]})
a1.axvspan(-0.3, 0.3, color=VIOLET, alpha=0.0)
rows = [("first retort (43 pouces cubes)", 2, 0.0, 3.12, [("-0.27", u1, TEAL, float(e54.se_u1))]),
        ("larger retort (about 250 pouces cubes)", 1, 0.0, 10.00, [("-1.00 hot", u2h, TEAL, float(e54.se_u2)), ("+1.62 next day", u2n, PINK, float(e54.se_u2))])]
for nm, y, p_fix, p_fire, obs in rows:
    a1.plot([p_fix], [y], "D", color=MUTED, ms=9, mec=BG); a1.plot([p_fire], [y], "s", color=ORANGE, ms=9, mec=BG)
    a1.text(p_fire, y + 0.22, f"fire matter: {p_fire:.2f}", fontsize=8.8, color=ORANGE, ha="center")
    a1.text(p_fix, y + 0.22, "fixation of air: 0", fontsize=8.8, color=MUTED, ha="center")
    for k, (lb, v, c, se) in enumerate(obs):
        yy = y - 0.18 - 0.14 * k
        a1.errorbar([v], [yy], xerr=[se], fmt="o", color=c, ms=7, capsize=3, lw=1.2)
        a1.text(v + (0.35 if v >= 0 else -0.35), yy - 0.05, f"{lb}", fontsize=8.6, color=c, ha="left" if v >= 0 else "right", va="center")
    a1.text(-2.9, y + 0.52, nm, fontsize=9.2, color=INK, ha="left")
a1.axvline(0, color=GRID, lw=1)
a1.set_xlim(-3, 11.2); a1.set_ylim(0.3, 2.9); a1.set_yticks([]); a1.set_xlabel("u, the sealed weight after the fire minus before it, in grains")
a1.set_title("Observed change u (bars: one standard error) against the two predictions", fontsize=9.6, color=INK)
for s in ("left", "top", "right"):
    a1.spines[s].set_visible(False)
a1.grid(axis="x", color=GRID, lw=0.5)
a2.axvspan(0.469, 1.25, color=ORANGE, alpha=0.25, lw=0)
a2.text(0.86, 2.55, "Boyle's seven sealed trials,\n0.469 % to 1.25 %", fontsize=8.8, color=ORANGE, ha="center")
for y, v, nm in ((2, float(e54.g1) * 100, "Lavoisier, first retort: 0.0677 %"), (1, float(e54.g2) * 100, "Lavoisier, larger retort: 0.2170 %")):
    a2.plot(v, y, "o", color=TEAL, ms=9, mec=BG); a2.text(v + 0.04, y, nm, fontsize=8.8, color=TEAL, va="center")
a2.set_xlim(0, 1.4); a2.set_ylim(0.4, 3.2); a2.set_yticks([]); a2.set_xlabel("gain of the tin, per cent of its weight (8 onces)")
for s in ("left", "top", "right"):
    a2.spines[s].set_visible(False)
a2.grid(axis="x", color=GRID, lw=0.5)
fig.subplots_adjust(wspace=0.12)
save(fig, "fig-retort.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. nitrous: the bounds of phi and the weighings of red lead (ep55_numbers.py sections B, C).
e55 = load("ep55_numbers")
near(float(e55.phi), 2 / 9, 1e-12, "2/9"); near(float(e55.lo), 0.1176, 5e-5, "phi min"); near(float(e55.hi), 0.3158, 5e-5, "phi max")
check(float(e55.per_om_i) == 8.7 and float(e55.per_om_c) == 0.6 and float(e55.ratio_i) == 14.5, "8.7, 0.6, 14.5")
near(float(e55.per_om_ii), 0.8636, 5e-5, "0.8636"); near(float(e55.ratio_ii), 1.4394, 5e-5, "1.439")
for s in ("0.1176", "0.3158", "0.2222", "8.7", "0.6", "14.5", "0.8636", "1.439"):
    printed(s)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.2, 3.9), gridspec_kw={"width_ratios": [1.25, 1]})
a1.hlines(1, float(e55.lo), float(e55.hi), color=TEAL, lw=9, alpha=0.55)
a1.plot([float(e55.lo), float(e55.hi)], [1, 1], "|", color=TEAL, ms=18, mew=2)
a1.text(float(e55.lo), 1.2, "0.1176", fontsize=9, color=TEAL, ha="center"); a1.text(float(e55.hi), 1.2, "0.3158", fontsize=9, color=TEAL, ha="center")
for v, nm, c, dy in ((0.2, "1/5 = 0.2", MUTED, -0.34), (2 / 9, "2/9 = 0.2222 (printed)", ORANGE, 0.34), (0.25, "1/4 = 0.25", MUTED, -0.34)):
    a1.plot([v], [1], "D", color=c, ms=8, mec=BG)
    a1.annotate(nm, xy=(v, 1), xytext=(v + (0.012 if v >= 0.25 else (-0.012 if v <= 0.2 else 0)), 1 + dy * 1.3), fontsize=8.8, color=c, ha="left" if v >= 0.25 else ("right" if v <= 0.2 else "center"))
a1.set_xlim(0.08, 0.40); a1.set_ylim(0.3, 1.9); a1.set_yticks([]); a1.set_xlabel("phi: diminution, as a fraction of the reading 4 1/2")
a1.set_title("Bounds of phi from the last printed digit", fontsize=9.6, color=INK)
for s in ("left", "top", "right"):
    a1.spines[s].set_visible(False)
a1.grid(axis="x", color=GRID, lw=0.5)
a2.bar([0, 1, 2], [float(e55.per_om_i), float(e55.per_om_ii), float(e55.per_om_c)], color=[TEAL, TEAL, MUTED], width=0.6)
for k, v in enumerate([float(e55.per_om_i), float(e55.per_om_ii), float(e55.per_om_c)]):
    a2.text(k, v + 0.15, f"{v:.4g}", ha="center", fontsize=9, color=INK)
a2.text(0, 6.3, "14.5 times\ncommon air", ha="center", fontsize=8.8, color=TEAL); a2.text(1, 2.0, "1.439 times", ha="center", fontsize=8.8, color=TEAL)
a2.set_xticks([0, 1, 2]); a2.set_xticklabels(["(i) red lead,\nloss per ounce-measure", "(ii) red lead\nwith spirit of nitre", "common air,\nper ounce-measure"], fontsize=8.4)
a2.set_ylabel("grains per ounce-measure"); a2.set_ylim(0, 10); a2.grid(axis="y", color=GRID, lw=0.5); plain(a2)
fig.subplots_adjust(wspace=0.2)
save(fig, "fig-nitrous.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. calx: the weight per pouce cube of the air from the calx of mercury, against two thirds (ep56_numbers.py section A).
e56 = load("ep56_numbers")
near(float(e56.per), 0.69231, 5e-6, "9/13"); near(float(e56.lo_d), 0.6815, 5e-5, "lo"); near(float(e56.hi_d), 0.7032, 5e-5, "hi")
near(54 / 77, 0.7013, 5e-5, "54/77"); near(54 / 76, 0.7105, 5e-5, "54/76"); near(54 / 81, 2 / 3, 1e-12, "81"); near(52 / 78, 2 / 3, 1e-12, "52")
for s in ("0.6923", "0.6815", "0.7032", "0.7013", "0.7105", "50.7", "51.48", "81 pouces"):
    printed(s)
fig, ax = plt.subplots(figsize=(9.4, 3.9))
ax.axvspan(0.65, 0.66, color=PINK, alpha=0.35, lw=0)
ax.text(0.655, 4.55, "'a little under\ntwo thirds':\n0.65 to 0.66", fontsize=8.6, color=PINK, ha="center", va="top")
ax.axvline(2 / 3, color=MUTED, lw=1.4, ls="--"); ax.text(2 / 3 + 0.001, 0.55, "2/3 = 0.6667", fontsize=8.8, color=MUTED, ha="left")
ax.hlines(3, float(e56.lo_d), float(e56.hi_d), color=TEAL, lw=9, alpha=0.5)
ax.plot([float(e56.per)], [3], "o", color=TEAL, ms=9, mec=BG); ax.text(float(e56.per), 3.28, "54/78 = 9/13 = 0.6923", fontsize=9, color=TEAL, ha="center")
ax.text(float(e56.lo_d) - 0.001, 3, "0.6815", fontsize=8.6, color=TEAL, ha="right", va="center"); ax.text(float(e56.hi_d) + 0.001, 3, "0.7032", fontsize=8.6, color=TEAL, va="center")
ax.plot([54 / 77], [2], "s", color=ORANGE, ms=8, mec=BG); ax.text(54 / 77 + 0.003, 2, "54/77 = 0.7013 (1 pouce of the retort's air taken off)", fontsize=8.6, color=ORANGE, va="center")
ax.plot([54 / 76], [1.2], "s", color=ORANGE, ms=8, mec=BG); ax.text(54 / 76 + 0.003, 1.2, "54/76 = 0.7105 (2 pouces taken off)", fontsize=8.6, color=ORANGE, va="center")
ax.set_xlim(0.63, 0.80); ax.set_ylim(0.3, 4.6); ax.set_yticks([]); ax.set_xlabel("weight of one pouce cube of the gas, in grains (loss of 54 grains over 78 pouces cubes)")
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.5)
save(fig, "fig-calx.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. letter-days: days from Scheele's letter of 30 September 1774 to each later date (ep57_numbers.py section 2).
L0 = date(1774, 9, 30)
DY = [("1 Aug 1774: Priestley's extraction", date(1774, 8, 1), "1 August 1774"),
      ("12 Nov 1774: Lavoisier reads the memoir on the sealed retort", date(1774, 11, 12), "12 November 1774"),
      ("14 Jul 1775: 730 days before the Vorbericht ('almost two years')", date(1775, 7, 14), "14 July 1775"),
      ("13 Jul 1777: Bergman's Vorbericht", date(1777, 7, 13), "13 July 1777"),
      ("8 Aug 1778: Lavoisier's second reading of the calx memoir", date(1778, 8, 8), "8 August 1778")]
dv = [(d - L0).days for _, d, _ in DY]
check(dv == [-60, 43, 287, 1017, 1408], "days from the letter")
for _, _, s in DY:
    printed(s)
for s in ("60 days", "43 days", "287", "1017 days", "1408 days"):
    printed(s)
fig, ax = plt.subplots(figsize=(10.0, 3.9))
for i, ((nm, d, _), v) in enumerate(zip(DY, dv)):
    y = len(DY) - i
    ax.plot([0, v], [y, y], color=GRID, lw=2, zorder=1)
    ax.plot([v], [y], "o", color=VIOLET if "Bergman" in nm else (PINK if "Priestley" in nm else ORANGE), ms=9, mec=BG, zorder=3)
    ax.text(v + (25 if v >= 0 else -25), y + 0.0, f"{v:+d}" if v < 0 else f"{v}", fontsize=9.2, color=INK, va="center", ha="left" if v >= 0 else "right")
    ax.text(-100 if v >= 0 else 60, y, nm, fontsize=8.8, color=INK, va="center", ha="right" if v >= 0 else "left")
ax.plot([0], [len(DY) + 0.9], "v", color=VIOLET, ms=10); ax.text(30, len(DY) + 0.9, "30 Sep 1774: Scheele's letter (day 0)", fontsize=9.2, color=VIOLET, va="center")
ax.axvline(0, color=VIOLET, lw=1, ls=":")
ax.set_xlim(-1250, 1550); ax.set_ylim(0.3, len(DY) + 1.4); ax.set_yticks([]); ax.set_xlabel("days from the letter of 30 September 1774 (New Style)")
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.5)
save(fig, "fig-letter-days.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. names: the nine names of the table of §5.7 by the year of the print (ep57_numbers.py section 4).
NM = [("dephlogisticated air", "Priestley", 1775, PINK), ("plus respirable", "Lavoisier", 1775, ORANGE), ("Feuerluft", "Scheele", 1777, VIOLET),
      ("phlogisticirte Luft", "Bergman, of Priestley's air", 1777, BLUE), ("air éminemment pur", "Histoire 1775, of Lavoisier's air", 1778, TEAL),
      ("air déflogistiqué", "Histoire 1775, of Priestley's air", 1778, TEAL), ("air éminemment respirable", "Lavoisier, 8 Aug. 1778", 1778, ORANGE),
      ("air déphlogistiqué ou air éminemment respirable", "Lavoisier, memoir of 16 Apr. 1777", 1780, ORANGE), ("air vital", "Histoire 1777", 1780, TEAL)]
for nm, _, _, _ in NM:
    printed(nm)
check(len(NM) == 9 and sum(1 for x in NM if x[2] == 1780) == 2 and min(x[2] for x in NM) == 1775, "nine names; two printed in 1780; first print 1775")
check(not any("oxyg" in x[0].lower() for x in NM), "no name contains 'oxyg'")
fig, ax = plt.subplots(figsize=(10.0, 4.6))
for i, (nm, who, y_, c) in enumerate(NM):
    y = len(NM) - i
    ax.plot([y_], [y], "o", color=c, ms=9, mec=BG)
    ax.text(y_ + 0.12, y, f"“{nm}” ({who})", fontsize=8.8, color=INK, va="center")
ax.set_xlim(1774.3, 1783.4); ax.set_ylim(0.3, len(NM) + 0.8); ax.set_yticks([]); ax.set_xticks(range(1775, 1781)); ax.set_xlabel("year of the print")
ax.set_xticklabels([str(t) for t in range(1775, 1781)])
for s in ("left", "top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.5)
save(fig, "fig-names.svg")

print("figures.py PASS; asserts", N_ASSERT)
