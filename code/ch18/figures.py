"""Make the plotted figures of chapter 18 as SVG files in ch18/fig/ (dark page palette).
Usage: python code/ch18/figures.py
Every number drawn here is a number printed in ch18/chapter18.md; the paragraph or equation is named next to it.
Fig. timeline: dates of the head and of the section heads (weekdays and day counts are asserted).
Fig. zeros: the values of the zero of temperature of (18.192), (18.198), (18.199) and the head table.
Fig. table349: the last column of the table of p. 349 of Part II, the sum rule of (18.187), the second calculation of (18.189).
Fig. part4: the tables of p. 587 of Part IV, with the two formulas of (18.195).
"""
import os, pathlib
from datetime import date
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

OUT = pathlib.Path(__file__).resolve().parents[2] / "ch18" / "fig"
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

# ---- Fig. timeline: the dated documents of the chapter (head of the chapter, section heads, day counts).
D = date
EV = [(D(1851, 12, 15), "Mon", "Thomson reads Part V, vol. 20 (§18.1)", VIOLET),
      (D(1852, 4, 19), "Mon", "Thomson reads the dissipation paper (§18.2)", VIOLET),
      (D(1852, 9, 3), "Fri", "Belfast: Joule and Thomson, the Supplement (§18.3)", PINK),
      (D(1852, 12, 11), "Sat", "Rankine writes to Joule, 274.6 (§18.3)", ORANGE),
      (D(1853, 1, 17), "Mon", "Rankine reads the heat-potential (§18.5)", ORANGE),
      (D(1853, 6, 16), "Thu", "Joule and Thomson, Part I read (§18.4)", PINK),
      (D(1854, 1, 19), "Thu", "Rankine reads the thermo-dynamic function (§18.5)", ORANGE),
      (D(1854, 5, 1), "Mon", "Thomson reads Part V, vol. 21 (§18.6)", VIOLET),
      (D(1854, 6, 15), "Thu", "Joule and Thomson, Part II read (§18.4)", PINK),
      (D(1855, 7, 24), "Tue", "Thomson writes to Helmholtz (§18.8)", VIOLET),
      (D(1856, 3, 20), "Thu", "Clausius writes to the Phil. Mag. (§18.8)", TEAL),
      (D(1856, 5, 12), "Mon", "Thomson answers, 53 days later (§18.8)", VIOLET),
      (D(1856, 10, 20), "Mon", "Joule's note (§18.8)", PINK),
      (D(1856, 11, 16), "Sun", "Clausius replies, 27 days later (§18.8)", TEAL),
      (D(1860, 6, 21), "Thu", "Joule and Thomson, Part III read (§18.4)", PINK),
      (D(1862, 1, 27), "Mon", "Clausius presents his paper at Zürich (§18.9)", TEAL),
      (D(1862, 4, 28), "Mon", "Thomson reads the paper on the Earth (§18.9)", VIOLET),
      (D(1862, 6, 19), "Thu", "Joule and Thomson, Part IV read (§18.4)", PINK),
      (D(1863, 8, 25), "Tue", "Clausius's paper that answers Hirn (§18.9)", TEAL),
      (D(1865, 4, 24), "Mon", "Clausius reads at Zürich; the name Entropie (§18.10)", TEAL),
      (D(1865, 8, 22), "Tue", "Clausius reads at Geneva (§18.10)", TEAL),
      (D(1865, 9, 4), "Mon", "Rankine's paper of 4 September, \"entropie\" (§18.10)", ORANGE)]
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for d, wd, _, _ in EV:
    assert WD[d.weekday()] == wd, (d, wd)          # the weekdays that the chapter prints
byd = {d: d for d, _, _, _ in EV}
assert (D(1854, 5, 1) - D(1854, 1, 19)).days == 102 and (D(1856, 5, 12) - D(1856, 3, 20)).days == 53
assert (D(1856, 11, 16) - D(1856, 10, 20)).days == 27
n = len(EV)
fig, (axt, axd) = plt.subplots(1, 2, figsize=(10.6, 8.0), sharey=True,
                               gridspec_kw={"width_ratios": [1.4, 1], "wspace": 0.02})
axt.axis("off")
for i, (d, wd, lab, col) in enumerate(EV):
    y = n - 1 - i
    axt.text(0.0, y, f"{d.day} {d:%b %Y}", va="center", ha="left", fontsize=9.5, color=MUTED)
    axt.text(0.21, y, lab, va="center", ha="left", fontsize=9.5, color=INK)
    axd.plot([mdates.date2num(D(1851, 7, 1)), mdates.date2num(d)], [y, y], color=GRID, lw=0.8)
    axd.plot(mdates.date2num(d), y, "o", ms=7.5, color=col, mec=BG, mew=1.5)
axt.set_xlim(0, 1)
axd.set_ylim(-0.8, n - 0.2)
axd.set_xlim(mdates.date2num(D(1851, 7, 1)), mdates.date2num(D(1866, 3, 1)))
axd.set_xticks([mdates.date2num(D(y, 1, 1)) for y in range(1852, 1867, 2)])
axd.set_xticklabels([str(y) for y in range(1852, 1867, 2)], fontsize=10)
axd.grid(axis="x", color=GRID, lw=0.5)
axd.tick_params(axis="y", length=0, labelleft=False)
for s in ("top", "right", "left"): axd.spines[s].set_visible(False)
for k, (lab, col) in enumerate([("Thomson", VIOLET), ("Joule and Thomson", PINK), ("Rankine", ORANGE), ("Clausius", TEAL)]):
    axt.text([0.0, 0.15, 0.43, 0.57][k], n + 0.35, lab, color=col, fontsize=10.5, va="center")
save(fig, "fig-timeline.svg")

# ---- Fig. zeros: the zero of temperature as printed or as computed in the chapter.
Z = [("Clausius 1854: a = 1/α for α = .00367 (18.192)", 272.48, TEAL),
     ("Rankine 1850: zero of heat, \"about 272½\", p. 584 (head table)", 272.5, ORANGE),
     ("Part II p. 350, second calculation: 288.82 − 16 (18.189)", 272.82, PINK),
     ("1/E for E = .003665; Clausius's a (18.192)", 272.851, TEAL),
     ("Part II p. 349, first calculation: 289.68 − 16 (18.186)", 273.68, PINK),
     ("Part II p. 352, Part IV, Thomson 1854: 273.7 (18.191, 18.199)", 273.7, VIOLET),
     ("Part II p. 358, equation (30) (18.190)", 273.72, PINK),
     ("Rankine, extract of 9 May 1854: C = 274 (18.193)", 274.0, ORANGE),
     ("Rankine to Joule, 11 Dec 1852, and p. 349: C = 274.6 (18.198)", 274.6, ORANGE)]
assert abs(1 / 0.003665 - 272.851) < 5e-4 and abs(1 / 0.00367 - 272.48) < 5e-3
assert abs(289.68 - 16 - 273.68) < 1e-9 and abs(288.82 - 16 - 272.82) < 1e-9 and abs(274.6 - 2.1 - 272.5) < 1e-9
assert abs(1 / 0.00365343 - 273.72) < 5e-3
fig, ax = plt.subplots(figsize=(9.6, 4.9))
ax.axvspan(273.4, 274.0, color=VIOLET, alpha=0.13, lw=0)
for i, (lab, x, c) in enumerate(Z):
    y = len(Z) - 1 - i
    ax.plot([272.2, x], [y, y], color=GRID, lw=1)
    ax.plot(x, y, "o", color=c, ms=9, mec=BG, mew=2)
    ax.text(x + 0.03, y + 0.27, f"{x:g}", va="center", fontsize=9.5, color=INK)
ax.set_yticks(range(len(Z))); ax.set_yticklabels([l for l, _, _ in reversed(Z)], fontsize=9.5, color=INK)
ax.set_xlim(272.2, 274.85); ax.set_ylim(-0.7, len(Z) + 0.1)
ax.set_xlabel("degrees from the zero named in the label")
ax.text(273.7, len(Z) - 0.45, "273.7 ± 0.3", ha="center", va="bottom", fontsize=9.5, color=VIOLET)
ax.grid(axis="x", color=GRID, lw=0.6)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.tick_params(axis="y", length=0)
save(fig, "fig-zeros.svg")

# ---- Fig. table349: eight experiments, last column of p. 349, the sum rule, and the second calculation of p. 350.
PR = [289.4, 289.3, 289.97, 290.065, 289.705, 289.59, 289.69, 289.73]        # printed, p. 349
SR = [289.418, 289.334, 289.341, 289.532, 289.340, 289.307, 289.152, 289.189]  # sum rule of (18.187)
S2 = [289.044, 289.008, 288.849, 289.112, 288.787, 288.722, 288.505, 288.559]  # printed, p. 350
for a, b, m, tol in [(PR, 289.68, "print", 0.0006), (SR, 289.33, "sum rule", 0.0035), (S2, 288.82, "p. 350", 0.0035)]:
    assert abs(sum(a) / 8 - b) < 0.005 + tol, (m, sum(a) / 8)
assert [round(s - p, 2) for s, p in zip(SR[2:], PR[2:])] == [-0.63, -0.53, -0.37, -0.28, -0.54, -0.54]
assert [round(p - q, 3) for p, q in zip(PR, S2)] == [0.356, 0.292, 1.121, 0.953, 0.918, 0.868, 1.185, 1.171]
x = np.arange(1, 9)
fig, ax = plt.subplots(figsize=(8.4, 4.8))
for vals, mean, col, mk, lab in [(PR, 289.68, ORANGE, "o", "printed last column, p. 349; mean 289.68"),
                                 (SR, 289.33, TEAL, "s", "sum rule of the table's own columns, (18.187); mean 289.33"),
                                 (S2, 288.82, VIOLET, "D", "second calculation, p. 350; mean 288.82")]:
    ax.axhline(mean, color=col, lw=0.9, ls="--", alpha=0.7)
    ax.plot(x, vals, mk, color=col, ms=8, mec=BG, mew=1.8, label=lab)
ax.set_xticks(x); ax.set_xticklabels(["I", "II", "III", "IV", "V", "VI", "VII", "VIII"])
ax.set_xlabel("experiment (row of the table)"); ax.set_ylabel(r"$J/\mu$ at 16 °C (as printed)")
ax.set_ylim(288.35, 290.75)
ax.legend(loc="upper left", fontsize=9, frameon=False, labelcolor=INK)
ax.grid(axis="y", color=GRID, lw=0.6)
for s in ("top", "right"): ax.spines[s].set_visible(False)
save(fig, "fig-table349.svg")

# ---- Fig. part4: the tables of p. 587 of Part IV and the two formulas.
f = lambda t, c: c * (273.7 / (273.7 + t)) ** 2
AIR = ([0, 7.1, 39.5, 92.8], [.92, .88, .75, .51], [.92, .87, .70, .51])
CO2 = ([0, 7.4, 35.6, 54.0, 93.5, 97.5], [4.64, 4.37, 3.41, 2.95, 2.16, 2.14], [4.64, 4.4, 3.63, 3.23, 2.57, 2.52])
for (t, act, th), c in [(AIR, .92), (CO2, 4.64)]:
    assert max(abs(f(np.array(t), c) - np.array(th))) < 0.015, "formula off the printed theoretical column"
tt = np.linspace(0, 100, 201)
fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.3))
for ax, (t, act, th), c, name in [(axs[0], AIR, .92, "air"), (axs[1], CO2, 4.64, "carbonic acid")]:
    ax.plot(tt, f(tt, c), color=TEAL, lw=2, zorder=1)
    ax.plot(t, th, "s", color=TEAL, ms=7, mec=BG, mew=1.5, zorder=2)
    ax.plot(t, act, "o", color=ORANGE, ms=8, mec=BG, mew=1.8, zorder=3)
    ax.set_title(name, color=INK, fontsize=12)
    ax.set_xlabel("temperature $t$ (°C)")
    ax.grid(axis="y", color=GRID, lw=0.6)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
axs[0].set_ylabel("cooling effect, as tabulated on p. 587")
axs[0].set_ylim(0.3, 1.05); axs[1].set_ylim(1.7, 5.0)
axs[0].text(40, 0.97, r"$.92\,(273.7/(273.7+t))^2$", color=TEAL, fontsize=10.5)
axs[1].text(30, 4.75, r"$4.64\,(273.7/(273.7+t))^2$", color=TEAL, fontsize=10.5)
l1, = axs[1].plot([], [], "o", color=ORANGE, ms=8); l2, = axs[1].plot([], [], "s", color=TEAL, ms=7)
axs[1].legend([l1, l2], ["actual (printed)", "theoretical (printed)"], loc="lower left", fontsize=9, frameon=False, labelcolor=INK)
fig.tight_layout()
save(fig, "fig-part4-law.svg")
print("figures written to", OUT, "PASS")
