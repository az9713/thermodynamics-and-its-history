"""Make the figures of chapter 17 as SVG files in ch17/img/ (dark page palette).
Usage: python code/ch17/figures.py
Every number drawn here is a number printed in ch17/chapter17.md; the equation or table is named next to it.
Fig. 17.3 is a shape sketch only (air, k = 1.421 from D11.2); its axes carry no scale.
"""
import os, pathlib
from datetime import date
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = pathlib.Path(__file__).resolve().parents[2] / "ch17" / "img"
OUT.mkdir(exist_ok=True)
BG, INK, MUTED, GRID = "#0f172a", "#cbd5e1", "#94a3b8", "#334155"
ORANGE, TEAL, VIOLET = "#fb923c", "#2dd4bf", "#a78bfa"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm"})

def save(fig, name):
    fig.savefig(OUT / name, format="svg", bbox_inches="tight", facecolor=BG)
    if os.environ.get("PREVIEW"):  # PNG copies for a visual check
        fig.savefig(pathlib.Path(os.environ["PREVIEW"]) / name.replace(".svg", ".png"), dpi=80, bbox_inches="tight", facecolor=BG)
    plt.close(fig)

# Fig. 17.1 Timeline of the chapter (dates from the section heads and the text of 17.1 to 17.8).
EV = [(date(1850, 2, 4), "4 Feb 1850, Edinburgh: Rankine's paper read (§17.1)"),
      (date(1850, 2, 18), "18 Feb 1850, Berlin: Clausius's paper read (§17.2)"),
      (date(1850, 5, 3), "12 Apr and 3 May 1850: Annalen 79, Nos. 3 and 4 closed (§17.3, §17.4)"),
      (date(1850, 9, 14), "14 Sep 1850, Glasgow: Rankine writes to Poggendorff (§17.5)"),
      (date(1850, 10, 15), "15 Oct 1850, Paris: Thomson writes to Joule (§17.5)"),
      (date(1851, 2, 17), "17 Feb 1851: Clausius on steam, Annalen 82 No. 2 closed (§17.8)"),
      (date(1851, 3, 17), "17 Mar 1851, Edinburgh: Thomson's Dynamical Theory read (§17.6)"),
      (date(1851, 4, 21), "21 Apr 1851: Rankine's fifth section read (§17.7)"),
      (date(1851, 5, 10), "10 May 1851, London: Thomson's note on fluid friction (§17.8)"),
      (date(1851, 8, 1), "Aug 1851: Clausius replies in the Phil. Mag. (§17.8)")]
fig, ax = plt.subplots(figsize=(9, 5.6))
x0 = date(1850, 1, 1)
days = [(d - x0).days for d, _ in EV]
ax.axhline(0, color=GRID, lw=2)
for i, (dd, (_, lab)) in enumerate(zip(days, EV)):
    y = 0.55 + 0.42 * (len(EV) - 1 - i)
    col = ORANGE if "Rankine" in lab else TEAL if "Clausius" in lab or "Annalen" in lab else VIOLET
    ax.plot([dd, dd], [0, y], color=GRID, lw=1)
    ax.plot(dd, 0, "o", ms=8, color=col, mec=BG, mew=2)
    ax.text(dd + 6, y, lab, va="center", fontsize=10.5, color=INK)
for m, lab in [(0, "Jan 1850"), (181, "Jul 1850"), (365, "Jan 1851"), (546, "Jul 1851")]:
    ax.text(m, -0.25, lab, ha="center", va="top", fontsize=10, color=MUTED)
ax.set_xlim(-10, 820); ax.set_ylim(-0.6, 0.55 + 0.42 * len(EV))
ax.axis("off")
ax.text(0, 0.55 + 0.42 * len(EV), "Rankine", color=ORANGE, fontsize=11)
ax.text(90, 0.55 + 0.42 * len(EV), "Clausius", color=TEAL, fontsize=11)
ax.text(190, 0.55 + 0.42 * len(EV), "Thomson", color=VIOLET, fontsize=11)
save(fig, "fig-timeline.svg")

# Fig. 17.2 Carnot's assumption against Clausius's first principle, (17.40) and (17.20).
fig, axs = plt.subplots(1, 2, figsize=(9, 4.2))
for ax, title, q2, w, note in [
        (axs[0], "Carnot 1824", r"$Q_2 = Q_1$", "work", "the heat passes; its quantity\nis not diminished (rejected)"),
        (axs[1], "Clausius 1850", r"$Q_2 = Q_1 - A\,W$", r"work $W$", "a part of the heat is consumed;\n" r"$A\,W = Q_1 - Q_2$")]:
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ax.text(5, 9.6, title, ha="center", fontsize=13, color=ORANGE)
    for y, lab in [(7.8, r"source $\mathcal{S}$ at $t_1$"), (2.2, r"refrigerator $\mathcal{R}$ at $t_2$")]:
        ax.add_patch(FancyBboxPatch((1.5, y - 0.6), 7, 1.2, boxstyle="round,pad=0.1", fc="#1e293b", ec=GRID))
        ax.text(5, y, lab, ha="center", va="center", fontsize=11)
    ax.add_patch(FancyBboxPatch((3.6, 4.3), 2.8, 1.4, boxstyle="round,pad=0.1", fc="#1e293b", ec=TEAL))
    ax.text(5, 5, "engine", ha="center", va="center", fontsize=11)
    ax.add_patch(FancyArrowPatch((5, 7.1), (5, 5.85), arrowstyle="-|>", mutation_scale=14, color=INK, lw=2.4))
    ax.text(5.25, 6.45, r"$Q_1$", fontsize=12)
    lw2 = 2.4 if "Carnot" in title else 1.4
    ax.add_patch(FancyArrowPatch((5, 4.15), (5, 2.9), arrowstyle="-|>", mutation_scale=14, color=INK, lw=lw2))
    ax.text(5.25, 3.45, q2, fontsize=12)
    ax.add_patch(FancyArrowPatch((6.5, 5), (8.6, 5), arrowstyle="-|>", mutation_scale=14, color=ORANGE, lw=2))
    ax.text(7.5, 5.3, w, ha="center", fontsize=11, color=ORANGE)
    ax.text(5, 0.6, note, ha="center", va="center", fontsize=10, color=MUTED)
save(fig, "fig-carnot-clausius.svg")

# Fig. 17.3 The cycle a-b-c-d of a gas in the (v, p) plane: isotherms ab (t1) and cd (t2), adiabats bc and da.
k = 1.421                      # D11.2 (Dulong), shape only
T1, T2 = 1.0, 0.8              # ratio T2/T1 chosen for a readable shape (shape only)
va, vb = 1.0, 3.0
vc = vb * (T1 / T2) ** (1 / (k - 1)); vd = va * (T1 / T2) ** (1 / (k - 1))
p_iso = lambda v, T: T / v
p_ad = lambda v, v0, T0: (T0 / v0) * (v0 / v) ** k
fig, ax = plt.subplots(figsize=(7.5, 5))
v = np.linspace(va, vb, 100); ax.plot(v, p_iso(v, T1), color=ORANGE, lw=2.2)
v = np.linspace(vb, vc, 100); ax.plot(v, p_ad(v, vb, T1), color=MUTED, lw=2)
v = np.linspace(vd, vc, 100); ax.plot(v, p_iso(v, T2), color=TEAL, lw=2.2)
v = np.linspace(va, vd, 100); ax.plot(v, p_ad(v, va, T1), color=MUTED, lw=2)
vv = np.concatenate([np.linspace(va, vb, 60), np.linspace(vb, vc, 60), np.linspace(vc, vd, 60), np.linspace(vd, va, 60)])
pp = np.concatenate([p_iso(np.linspace(va, vb, 60), T1), p_ad(np.linspace(vb, vc, 60), vb, T1),
                     p_iso(np.linspace(vc, vd, 60), T2), p_ad(np.linspace(vd, va, 60), va, T1)])
ax.fill(vv, pp, color=ORANGE, alpha=0.12, lw=0)
for (x, y, lab, dx, dy) in [(va, p_iso(va, T1), "a", -0.15, 0.02), (vb, p_iso(vb, T1), "b", 0.06, 0.02),
                            (vc, p_iso(vc, T2), "c", 0.06, 0.0), (vd, p_iso(vd, T2), "d", -0.18, -0.06)]:
    ax.plot(x, y, "o", color=INK, ms=5); ax.text(x + dx, y + dy, r"$\mathrm{%s}$" % lab, fontsize=14)
ax.text(1.4, 0.80, r"isotherm $t_1$: heat $Q_1$ received", color=ORANGE, fontsize=11)
ax.text((vd + vc) / 2 - 0.2, p_iso((vd + vc) / 2, T2) * 0.5, r"isotherm $t_2$: heat $Q_2$ given out", color=TEAL, fontsize=11)
ax.text(vb + 0.35, p_ad(vb + 0.35, vb, T1) * 1.04, r"adiabat bc, $\delta Q = 0$", color=MUTED, fontsize=10.5)
ax.text(va - 0.05, p_ad(1.4, va, T1) * 0.82, r"adiabat da", color=MUTED, fontsize=10.5)
ax.annotate(r"area $= W$", xy=(2.1, 0.43), xytext=(3.3, 0.62), color=ORANGE, fontsize=12,
            arrowprops=dict(arrowstyle="->", color=ORANGE))
ax.set_xlabel(r"volume $v$"); ax.set_ylabel(r"pressure $p$")
ax.set_xticks([]); ax.set_yticks([])
for s in ("top", "right"): ax.spines[s].set_visible(False)
save(fig, "fig-cycle.svg")

# Fig. 17.4 h of saturated steam: Clausius (33.) = (17.70), Table VI printed, and the two Rankine columns of §17.5.
t = np.linspace(0, 200, 201)
h = 0.305 - (606.5 - 0.695 * t - 0.00002 * t ** 2 - 0.0000003 * t ** 3) / (273 + t)   # (17.70)
tt = [0, 50, 100, 150, 200]
printed = [-1.916, -1.465, -1.133, -0.879, -0.676]          # Table VI, p. 521
rank50 = [-2.167, -1.669, -1.330, -1.087, -0.905]           # Rankine (17.81), 1850 constants, J = 1252 ft
rank_letter = [-1.929, -1.479, -1.173, -0.954, -0.789]      # Rankine (17.81), constants of the letter, J = 1389.6 ft
fig, ax = plt.subplots(figsize=(7.5, 4.6))
ax.axhline(0, color=GRID, lw=1)
l0, = ax.plot(t, h, color=TEAL, lw=2, zorder=1)
l1, = ax.plot(tt, printed, "o", color=TEAL, ms=8, mec=BG, mew=2)
l2, = ax.plot(tt, rank50, "s", color=ORANGE, ms=8, mec=BG, mew=2)
l3, = ax.plot(tt, rank_letter, "D", color=VIOLET, ms=7, mec=BG, mew=2)
ax.legend([l0, l1, l2, l3], ["Clausius (33.) = (17.70)", "Clausius, Table VI, printed", "Rankine (17.81), 1850 constants, J = 1252 ft",
           "Rankine (17.81), constants of the letter, J = 1389·6 ft"], loc="lower right", fontsize=9.5,
          frameon=False, labelcolor=INK)
ax.set_xlim(-5, 205); ax.set_ylim(-2.35, 0.15)
ax.set_xlabel(r"temperature $t$ (°C)"); ax.set_ylabel(r"$h$ (heat units per kg and degree)")
ax.text(5, 0.04, r"$h < 0$: steam kept saturated while it expands must give out heat", color=MUTED, fontsize=10)
ax.grid(axis="y", color=GRID, lw=0.6)
for s in ("top", "right"): ax.spines[s].set_visible(False)
save(fig, "fig-h-steam.svg")

# Fig. 17.5 Values of 1/A = J in kg-m per heat unit, as printed in the chapter.
VAL = [("Clausius, from air (17.75)", 370, TEAL), ("Rankine 1850, (17.11)", 381.64, ORANGE),
       ("Clausius, from steam (17.75)", 421, TEAL), ("Rankine 1850, the letter, (17.82)", 423.55, ORANGE),
       ("Thomson 1851, (17.117)", 423.67, VIOLET), ("Joule, friction, as Clausius gives it (17.75)", 425, INK),
       ("Clausius, from steam, gas-law density (17.74)", 437, TEAL),
       ("Joule, air, as Clausius gives it (17.75)", 438, INK),
       ("Joule, magneto-electric, as Clausius gives it (17.75)", 460, INK)]
fig, ax = plt.subplots(figsize=(8.5, 4.6))
for i, (lab, x, c) in enumerate(VAL):
    y = len(VAL) - 1 - i
    ax.plot([360, x], [y, y], color=GRID, lw=1)
    ax.plot(x, y, "o", color=c, ms=9, mec=BG, mew=2)
    ax.text(x + 2.5, y, f"{x:g}", va="center", fontsize=10, color=INK)
ax.set_yticks(range(len(VAL))); ax.set_yticklabels([l for l, _, _ in reversed(VAL)], fontsize=10, color=INK)
ax.set_xlim(360, 475); ax.set_xlabel(r"$J = 1/A$ (kg·m per heat unit)")
ax.grid(axis="x", color=GRID, lw=0.6)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.tick_params(axis="y", length=0)
save(fig, "fig-values-J.svg")

assert abs(h[0] - printed[0]) < 0.001 and abs(h[200] - printed[4]) < 0.001, "curve (17.70) off Table VI"
print("figures written to", OUT, "PASS")
