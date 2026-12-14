"""Make the plotted figures of chapter 19 as SVG files in ch19/fig/ (dark page palette).
Usage: python code/ch19/figures.py
Every number drawn here is a number printed in ch19/chapter19.md; the table or equation is named next to it.
Fig. timeline: dated documents 1850 to 1859 (weekdays and the day counts 441, 1445, 461, 330, 110 and 540 are asserted).
Fig. cycle: the four corner points of the closed cycle of Rankine's art. 44, table (19.127) and (19.128).
Fig. clausius-pambour: the tables of pp. 548 and 552 of Clausius 1856, work of Clausius against work by Pambour's law, (19.327).
Fig. hirn-cases: the seven cases of Hirn 1865 pp. 44 to 46, tables of (19.198), (19.199) and (19.190).
Fig. admiral-thetis: the mean effective pressures of the Manual of 1859, pp. 405 to 407, (19.541) to (19.547).
"""
import os, pathlib
from datetime import date
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

OUT = pathlib.Path(__file__).resolve().parents[2] / "ch19" / "fig"
OUT.mkdir(exist_ok=True)
BG, INK, MUTED, GRID = "#0f172a", "#cbd5e1", "#94a3b8", "#334155"
ORANGE, TEAL, VIOLET, PINK = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm"})

def save(fig, name):
    fig.savefig(OUT / name, format="svg", bbox_inches="tight", facecolor=BG)
    b = (OUT / name).read_bytes(); (OUT / name).write_bytes(b.replace(b"\r\n", b"\n"))   # LF on Windows
    if os.environ.get("PREVIEW"):  # PNG copies for a visual check
        fig.savefig(pathlib.Path(os.environ["PREVIEW"]) / name.replace(".svg", ".png"), dpi=80, bbox_inches="tight", facecolor=BG)
    plt.close(fig)

def nospine(ax, *names):
    for s in names: ax.spines[s].set_visible(False)

# ---- Fig. timeline: the dated documents of the chapter, 1850 to 1859.
D = date
EV = [(D(1850, 2, 4), "Mon", "Rankine's paper of Trans. RSE 20 is read (§19.1)", ORANGE, True),
      (D(1851, 4, 21), "Mon", "Rankine's paper on single-acting engines is read (§19.1)", ORANGE, True),
      (D(1853, 6, 9), "Thu", "Patent No. 1416, Napier and Rankine (§19.2)", ORANGE, True),
      (D(1853, 12, 5), "Mon", "Rankine's paper of Phil. Trans. 144 is received (§19.3)", ORANGE, True),
      (D(1854, 1, 19), "Thu", "Rankine's paper of Phil. Trans. 144 is read (§19.3)", ORANGE, True),
      (D(1855, 4, 25), "Wed", "Hirn's memoir is read at Mulhouse; secondary source (§19.4)", PINK, True),
      (D(1855, 11, 7), "Wed", "Rankine's commission as professor; secondary source (§19.8)", VIOLET, True),
      (D(1856, 3, 15), None, "Clausius, Annalen 97 No. 3; month only (§19.5)", TEAL, False),
      (D(1856, 4, 15), None, "Clausius, Annalen 97 No. 4; month only (§19.6)", TEAL, False),
      (D(1857, 3, 22), "Sun", "Clausius signs the report on Hirn's essay (§19.7)", TEAL, True),
      (D(1857, 7, 10), "Fri", "The commission at Berlin signs (§19.7)", TEAL, True),
      (D(1857, 10, 28), "Wed", "First meeting of the Institution of Engineers in Scotland (§19.8)", VIOLET, True),
      (D(1858, 3, 31), "Wed", "Seventh Meeting; Rankine's words on Clausius (§19.8)", VIOLET, True),
      (D(1859, 9, 22), "Thu", "Preface of Rankine's Manual (§19.9)", ORANGE, True)]
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for d, wd, _, _, _ in EV:
    if wd: assert WD[d.weekday()] == wd, (d, wd)          # the weekdays that the chapter prints
byd = {(d.year, d.month, d.day): d for d, *_ in EV}
assert (D(1851, 4, 21) - D(1850, 2, 4)).days == 441 and (D(1854, 1, 19) - D(1850, 2, 4)).days == 1445
assert (D(1855, 4, 25) - D(1854, 1, 19)).days == 461 and (D(1856, 3, 20) - D(1855, 4, 25)).days == 330
assert (D(1857, 7, 10) - D(1857, 3, 22)).days == 110 and (D(1857, 10, 28) - D(1857, 7, 10)).days == 110
assert (D(1859, 9, 22) - D(1858, 3, 31)).days == 540
n = len(EV)
fig, (axt, axd) = plt.subplots(1, 2, figsize=(11.6, 6.2), sharey=True, gridspec_kw={"width_ratios": [1.75, 1], "wspace": 0.02})
axt.axis("off")
for i, (d, wd, lab, col, exact) in enumerate(EV):
    y = n - 1 - i
    when = f"{d.day} {d:%b %Y}" if exact else f"{d:%b %Y}"
    axt.text(0.0, y, when, va="center", ha="left", fontsize=9.5, color=MUTED)
    axt.text(0.15, y, lab, va="center", ha="left", fontsize=9.5, color=INK)
    axd.plot([mdates.date2num(D(1849, 7, 1)), mdates.date2num(d)], [y, y], color=GRID, lw=0.8)
    axd.plot(mdates.date2num(d), y, "o" if exact else "o", ms=7.5, color=col if exact else BG, mec=col, mew=1.8)
axt.set_xlim(0, 1)
axd.set_ylim(-0.8, n - 0.2)
axd.set_xlim(mdates.date2num(D(1849, 7, 1)), mdates.date2num(D(1860, 3, 1)))
axd.set_xticks([mdates.date2num(D(y, 1, 1)) for y in range(1850, 1861, 2)])
axd.set_xticklabels([str(y) for y in range(1850, 1861, 2)], fontsize=10)
axd.grid(axis="x", color=GRID, lw=0.5)
axd.tick_params(axis="y", length=0, labelleft=False)
nospine(axd, "top", "right", "left")
for k, (lab, col) in enumerate([("Rankine", ORANGE), ("Clausius", TEAL), ("Hirn", PINK), ("Institution and chair", VIOLET)]):
    axt.text([0.0, 0.13, 0.27, 0.37][k], n + 0.35, lab, color=col, fontsize=10.5, va="center")
save(fig, "fig-timeline.svg")

# ---- Fig. cycle: Rankine 1854, art. 44, the four corner points of the closed cycle of one pound of water between 140 and 40 degrees.
PB, PC = 7557.0, 153.34            # lb per square foot at 140 and at 40 degrees Centigrade
VA, VB, VD, VC = 0.017, 8.004, 49.1, 258.1       # cubic feet per pound: liquid, saturated steam at 140, compression begins, expansion ends
assert abs(100 / 412.5 - 0.2424) < 5e-5 and abs(509.1 * 1389.6 - 707445.36) < 5e-3
assert abs(0.2424 * 707445.36 - 171484.755) < 5e-4 and abs(VC / VB - 32.25) < 5e-3
assert abs(140 + 272.5 - 412.5) < 1e-9 and abs(40 + 272.5 - 312.5) < 1e-9
fig, ax = plt.subplots(figsize=(8.2, 5.2))
pts = {"A": (VA, PB), "B": (VB, PB), "C": (VC, PC), "D": (VD, PC)}
ax.plot([VA, VB], [PB, PB], color=ORANGE, lw=2.2)               # AB: evaporation at 140 degrees
ax.plot([VD, VC], [PC, PC], color=TEAL, lw=2.2)                 # CD: condensation at 40 degrees
ax.plot([VB, VC], [PB, PC], color=MUTED, lw=1.3, ls=(0, (4, 3)))   # BC: curve of no transmission, only the end points are printed
ax.plot([VD, VA], [PC, PB], color=MUTED, lw=1.3, ls=(0, (4, 3)))   # DA: the same
off = {"A": (6, 8), "B": (-4, 8), "C": (6, -16), "D": (-6, -16)}
for k, (x, y) in pts.items():
    ax.plot(x, y, "o", ms=9, color=ORANGE if k in "AB" else TEAL, mec=BG, mew=2, zorder=3)
    ax.annotate(f"{k}  V = {x:g}, P = {y:g}", (x, y), textcoords="offset points", xytext=off[k], fontsize=9.5,
                ha={"A": "left", "B": "right", "C": "left", "D": "right"}[k], color=INK)
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(0.004, 3000); ax.set_ylim(60, 30000)
ax.set_xlabel("volume $V$ of one pound (cubic feet)")
ax.set_ylabel("pressure $P$ (pounds per square foot)")
ax.grid(color=GRID, lw=0.5, which="major")
ax.set_title("AB at 140 °C, CD at 40 °C; of BC and DA only the end points are printed", color=MUTED, fontsize=9.5)
nospine(ax, "top", "right")
save(fig, "fig-cycle.svg")

# ---- Fig. clausius-pambour: the tables of pp. 548 and 552 of Clausius 1856.
NC = ([0.3637, 0.3690, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0], [14990, 14450, 14100, 13020, 11960, 10910, 9880, 8860, 7840])
NP = ([0.3883, 0.3883, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0], [16000, 15200, 15050, 13780, 12520, 11250, 9980, 8710, 7440])
CC = ([0.992, 1.010, 1.2, 1.5, 1.8, 2.1], [34300, 32430, 31870, 31080, 30280, 29490])
CP = ([1.032, 1.032, 1.2, 1.5, 1.8, 2.1], [36650, 34090, 33570, 32640, 31710, 30780])
for (c, p), exp in [((NC[1], NP[1]), [1010, 750, 950, 760, 560, 340, 100, -150, -400]), ((CC[1], CP[1]), [2350, 1660, 1700, 1560, 1430, 1290])]:
    assert [b - a for a, b in zip(c, p)] == exp
assert [round(100 * (b - a) / a, 2) for a, b in zip(NC[1], NP[1])] == [6.74, 5.19, 6.74, 5.84, 4.68, 3.12, 1.01, -1.69, -5.10]
assert [round(100 * (b - a) / a, 2) for a, b in zip(CC[1], CP[1])] == [6.85, 5.12, 5.33, 5.02, 4.72, 4.37]
vx = 0.8 + 0.1 * 100 / (100 + 150)                      # straight line between the rows V = 0.8 and V = 0.9
assert abs(vx - 0.84) < 1e-9
fig, axs = plt.subplots(1, 2, figsize=(10.4, 4.6))
for ax, (c, p), ttl, xl in [(axs[0], (NC, NP), "no condenser (p. 548)", (0.34, 1.04)), (axs[1], (CC, CP), "with a condenser (p. 552)", (0.95, 2.15))]:
    ax.plot(c[0], c[1], "o-", color=TEAL, ms=7, mec=BG, mew=1.5, lw=1.3, label="Clausius's equations")
    ax.plot(p[0], p[1], "s--", color=ORANGE, ms=7, mec=BG, mew=1.5, lw=1.3, label="Pambour's law")
    ax.set_title(ttl, color=INK, fontsize=11.5)
    ax.set_xlabel("volume $V$ (the unit of the print)")
    ax.set_xlim(*xl); ax.grid(color=GRID, lw=0.5); nospine(ax, "top", "right")
axs[0].set_ylabel("work $W$ (kilogram-metres)")
axs[0].axvline(vx, color=VIOLET, lw=0.9, ls=":")
axs[0].text(vx + 0.01, 15800, "crossing at 0.84\n(straight line\nbetween two rows)", color=VIOLET, fontsize=8.5, va="top")
axs[0].legend(loc="lower left", fontsize=9, frameon=False, labelcolor=INK)
save(fig, "fig-clausius-pambour.svg")

# ---- Fig. hirn-cases: the seven cases of Hirn 1865.
CASES = ["1A", "1B", "1C", "2A", "2B", "3A", "3B"]
Q0 = [228.16, 268.61, 286.38, 158.81, 214.88, 127.96, 152.23]
Q1 = [187.82, 228.35, 228.3, 128.3, 182.75, 106.81, 129.65]
DQ = [40.34, 40.26, 38.08, 30.51, 32.13, 21.5, 22.58]      # printed delta q
DIFF = [40.34, 40.26, 58.08, 30.51, 32.13, 21.15, 22.58]   # printed q0 - q1
F = [11250, 11250, 11250, 8700, 8700, 6750, 6750]
assert [round(a - b, 2) for a, b in zip(Q0, Q1)] == [40.34, 40.26, 58.08, 30.51, 32.13, 21.15, 22.58]
assert [d == r for d, r in zip(DQ, DIFF)] == [True, True, False, True, True, False, True]
QUO = [round(f / d, 1) for f, d in zip(F, DQ)]
assert QUO == [278.9, 279.4, 295.4, 285.2, 270.8, 314.0, 298.9]
assert round(11250 / 58.08, 1) == 193.7 and round(6750 / 21.15, 1) == 319.1
assert round(270.8 / 424, 2) == 0.64 and round(314.0 / 424, 2) == 0.74
x = list(range(7))
fig, axs = plt.subplots(1, 2, figsize=(10.4, 4.4), gridspec_kw={"width_ratios": [1, 1]})
ax = axs[0]
for i in x:
    ax.plot([i, i], [DQ[i], DIFF[i]], color=GRID, lw=2.5 if DQ[i] != DIFF[i] else 0)
ax.plot(x, DQ, "o", color=ORANGE, ms=9, mec=BG, mew=1.6, label="printed $\\Delta q$")
ax.plot(x, DIFF, "D", color=TEAL, ms=6.5, mec=BG, mew=1.2, label="printed $q_0 - q_1$")
ax.set_xticks(x); ax.set_xticklabels(CASES)
ax.set_xlabel("case"); ax.set_ylabel("heat units per second (as printed)")
ax.annotate("38.08 and 58.08", (2, 58.08), textcoords="offset points", xytext=(8, 0), fontsize=9, color=INK, va="center")
ax.annotate("21.5 and 21.15", (5, 21.5), textcoords="offset points", xytext=(-8, 12), ha="right", fontsize=9, color=INK, va="center")
ax.set_ylim(10, 66); ax.set_xlim(-0.5, 6.9)
ax.legend(loc="upper left", fontsize=9, frameon=False, labelcolor=INK)
ax.grid(axis="y", color=GRID, lw=0.5); nospine(ax, "top", "right")
ax = axs[1]
ax.axhspan(424, 432, color=VIOLET, alpha=0.18, lw=0)
ax.plot(x, QUO, "o", color=ORANGE, ms=9, mec=BG, mew=1.6)
ax.plot([2, 5], [193.7, 319.1], "o", color=BG, ms=8, mec=TEAL, mew=1.6)
for i, q in enumerate(QUO):
    ax.annotate(f"{q:g}", (i, q), textcoords="offset points", xytext=(0, -16) if i == 5 else (0, 9), ha="center", fontsize=8.5, color=INK)
ax.annotate("193.7", (2, 193.7), textcoords="offset points", xytext=(0, -15), ha="center", fontsize=8.5, color=TEAL)
ax.annotate("319.1", (5, 319.1), textcoords="offset points", xytext=(0, 10), ha="center", fontsize=8.5, color=TEAL)
ax.text(6.4, 428, "424 to 432", ha="right", va="center", fontsize=9, color=VIOLET)
ax.set_xticks(x); ax.set_xticklabels(CASES)
ax.set_xlabel("case"); ax.set_ylabel("$F/\\Delta q$ (kilogram-metres per heat unit)")
ax.set_ylim(150, 450); ax.set_xlim(-0.5, 6.5)
ax.grid(axis="y", color=GRID, lw=0.5); nospine(ax, "top", "right")
fig.tight_layout()
save(fig, "fig-hirn-cases.svg")

# ---- Fig. admiral-thetis: mean effective pressures, pounds on the square inch.
assert abs((15.1 + 10.95) / 2 - 13.025) < 1e-9 and round(13.03 - 13.10, 2) == -0.07 and round(0.07 / 13.10 * 100, 2) == 0.53
assert abs((20.7 + 21.6) / 2 - 21.15) < 1e-9 and round(21.15 - 21.00, 2) == 0.15 and round(0.15 / 21.00 * 100, 2) == 0.71
ADM = {"printed bottom and top": [15.1, 10.95], "recomputed bottom and top": [15.11, 10.97]}
THE = {"printed bottom and top": [20.7, 21.6], "recomputed bottom and top": [20.70, 21.46]}
fig, axs = plt.subplots(1, 2, figsize=(10.4, 4.3))
for ax, name, d, mean, obs, ylim, extra in [(axs[0], "Admiral (Manual p. 405)", ADM, 13.03, 13.10, (9.5, 16.0), ("approximate formulae", 13.17)),
                                             (axs[1], "Thetis (Manual p. 407)", THE, 21.15, 21.00, (19.8, 22.4), None)]:
    ax.axhline(obs, color=VIOLET, lw=1.2, ls="--")
    ax.text(1.55, obs, f"observed {obs:.2f}", color=VIOLET, fontsize=9, va="top", ha="right")
    ax.plot([0, 0], d["printed bottom and top"], "o", color=ORANGE, ms=9, mec=BG, mew=1.6)
    ax.plot([1, 1], d["recomputed bottom and top"], "s", color=TEAL, ms=8, mec=BG, mew=1.6)
    for xx, vals in [(0, d["printed bottom and top"]), (1, d["recomputed bottom and top"])]:
        for v in vals:
            ax.annotate(f"{v:g}" if xx == 0 else f"{v:.2f}", (xx, v), textcoords="offset points", xytext=(11, -3), fontsize=8.5, color=INK)
    ax.plot(0, mean, "D", color=BG, ms=8, mec=ORANGE, mew=1.8)
    ax.annotate(f"printed mean {mean:g}", (0, mean), textcoords="offset points", xytext=(-11, -17), ha="right", fontsize=8.5, color=ORANGE)
    if extra:
        ax.plot(0.5, extra[1], "^", color=PINK, ms=8, mec=BG, mew=1.4)
        ax.annotate(f"{extra[0]}: {extra[1]}", (0.5, extra[1]), textcoords="offset points", xytext=(8, 6), fontsize=8.5, color=PINK)
    ax.set_title(name, color=INK, fontsize=11.5)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["printed", "recomputed"])
    ax.set_xlim(-0.9, 1.6); ax.set_ylim(*ylim)
    ax.grid(axis="y", color=GRID, lw=0.5); nospine(ax, "top", "right")
axs[0].set_ylabel("mean effective pressure (pounds on the square inch)")
fig.tight_layout()
save(fig, "fig-admiral-thetis.svg")
print("figures written to", OUT, "PASS")
