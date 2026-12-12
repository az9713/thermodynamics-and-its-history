"""Make the drawn figures of chapter 10 as SVG files in ch10/fig/fig-*.svg (dark page palette, as code/ch09/figures.py).
Usage: python -X utf8 code/ch10/figures.py      (PREVIEW=<folder> also writes PNG copies for a visual check)
Every number drawn here is a number printed in ch10/chapter10.md (the string CHAP below is its text without the comments and
without the figure blocks). Each one is recomputed here where the chapter gives its inputs, and asserted against the printed value;
the printed string itself is asserted to stand in the chapter (function `printed`: a whole phrase or a whole table row, not a bare number).
The data are typed here from the printed tables; none comes from a file outside the chapter text.
The figures say in their captions that they are drawn by this book (see ch10/FIGURES.md).
"""
import os, pathlib, re
from datetime import date
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch10" / "fig"
OUT.mkdir(exist_ok=True)
_t = (ROOT / "ch10" / "chapter10.md").read_text(encoding="utf-8")
_t = re.sub(r"<figure id=.*?</figure>", "", _t, flags=re.S)
CHAP = re.sub(r"<!--.*?-->", "", _t, flags=re.S)
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK, BLUE = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6", "#60a5fa"
MINUS = "−"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch10"})   # fixed ids: a rerun with no change rewrites no byte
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
def near_text(a, b, win=70):
    """The strings a and b stand within `win` characters of one another somewhere in the chapter."""
    for m in re.finditer(re.escape(a), CHAP):
        seg = CHAP[max(0, m.start() - win): m.end() + win]
        if b in seg:
            check(True, "")
            return
    check(False, f"{a!r} and {b!r} not together in the chapter")
def num(s):
    return float(s.replace(MINUS, "-").replace("+", ""))
def save(fig, name):
    fig.savefig(OUT / name, format="svg", bbox_inches="tight", facecolor=BG, metadata={"Date": None})
    if os.environ.get("PREVIEW"):
        fig.savefig(pathlib.Path(os.environ["PREVIEW"]) / name.replace(".svg", ".png"), dpi=80, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
def plain(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)

# ---------------------------------------------------------------------------------------------------------
# Fig. timeline: dated events 1805 to 1822. Each event carries the strings that must stand in the chapter together:
# the date as printed and the weekday that the chapter prints for it. A month-only event is drawn as a bar over its month(s).
GL, DA, AV, AM, OT = TEAL, ORANGE, VIOLET, PINK, BLUE   # Gay-Lussac and Humboldt, Dalton, Avogadro, Ampère, others
WD = {"Monday": 0, "Tuesday": 1, "Wednesday": 2, "Thursday": 3, "Friday": 4, "Saturday": 5, "Sunday": 6}
EV = [  # (date, label, colour, date text as printed, weekday word)
 (date(1805, 1, 21), "Mon 21 Jan 1805: Humboldt and Gay-Lussac read the water paper (10.1)", GL, "Monday 21 January 1805", "Monday"),
 (date(1807, 7, 9), "Thu 9 Jul 1807: preface of the first volume of Arcueil (10.2)", OT, "9 juillet 1807", "Thursday"),
 (date(1808, 12, 31), "Sat 31 Dec 1808: Gay-Lussac reads the memoir of 16 pairs (10.1)", GL, "Saturday 31 December 1808", "Saturday"),
 (date(1809, 6, 7), "Wed 7 Jun 1809: list of 10 members, second volume (10.2)", OT, "7 juin 1809", "Wednesday"),
 (date(1809, 11, 13), "Mon 13 Nov 1809: Thomson to Dalton on the memoir (10.2)", DA, "Monday 13 November 1809", "Monday"),
 (date(1809, 12, 11), "Mon 11 Dec 1809: Dalton to his brother, \"very valuable papers\" (10.2)", DA, "Monday 11 December 1809", "Monday"),
 (date(1810, 9, 28), "Fri 28 Sep 1810: Berthollet to Berzelius, the society at Arcueil (10.2)", OT, "Friday 28 September 1810", "Friday"),
 ("bar", date(1810, 11, 1), date(1810, 11, 30), "Nov 1810: preface of Dalton's Part II (10.3)", DA, "Nov. 1810"),
 (date(1811, 2, 21), "Thu 21 Feb 1811: Davy's memoir read at the Royal Society (10.4)", OT, "Thursday 21 February 1811", "Thursday"),
 ("bar", date(1811, 7, 1), date(1811, 7, 31), "Jul 1811: Avogadro's essay, no day printed (10.4)", AV, "JUILLET an 1811"),
 (date(1813, 11, 4), "Thu 4 Nov 1813: Wollaston reads his scale (10.7)", OT, "Thursday 4 Nov. 1813", "Thursday"),
 (date(1813, 11, 23), "Tue 23 Nov 1813: Ampère, Clément, Désormes show iodine to Davy (10.6)", AM, "Tuesday 23 Nov. 1813", "Tuesday"),
 ("bar", date(1814, 1, 1), date(1814, 2, 28), "Jan to Feb 1814: Avogadro's second memoir sent, printed (10.7)", AV, "en janvier 1814"),
 (date(1814, 3, 11), "Fri 11 Mar 1814: Ampère to Roux (10.6)", AM, "Friday 11 Mar. 1814", "Friday"),
 (date(1814, 4, 30), "Sat 30 Apr 1814: date of the volume with Ampère's letter (10.6)", AM, "Saturday 30 April 1814", "Saturday"),
 (date(1814, 10, 8), "Sat 8 Oct 1814: Berzelius to Gilbert names \"Avogrado\" (10.7)", OT, "Saturday 8 Oct. 1814", "Saturday"),
 (date(1819, 4, 12), "Mon 12 Apr 1819: Dulong and Petit read their memoir (chapter 12)", OT, "Monday 12 April 1819", "Monday"),
 (date(1820, 11, 6), "Mon 6 Nov 1820: patents found the chair of sublime physics (10.8)", AV, "Monday 6 Nov. 1820", "Monday"),
 (date(1821, 2, 14), "Wed 14 Feb 1821: Avogadro reads the third memoir (10.8)", AV, "Wednesday 14 February 1821", "Wednesday"),
 (date(1821, 3, 8), "Thu 8 Mar 1821: the rising in Piedmont begins, one source (10.8)", OT, "Thursday 8 Mar. 1821", "Thursday"),
 (date(1822, 7, 24), "Wed 24 Jul 1822: decree suppresses four chairs (10.8)", AV, "Wednesday 24 July 1822", "Wednesday"),
 (date(1822, 11, 6), "Wed 6 Nov 1822: Berthollet dies (10.8)", OT, "Wednesday 6 Nov. 1822", "Wednesday"),
]
def ev_date(e):
    return e[1] if e[0] == "bar" else e[0]
for e in EV:
    if e[0] == "bar":
        printed(e[5])
    else:
        d0, lab, col, ptxt, wd = e
        check(d0.weekday() == WD[wd], f"weekday of {d0}: {wd}")
        near_text(ptxt, wd)
check([ev_date(e) for e in EV] == sorted(ev_date(e) for e in EV), "events in date order")
printed("Saturday 31 December 1808"); printed("Wednesday 6 Nov. 1822")
INT = (  # (from, to, days, phrase printed)
 (date(1805, 1, 21), date(1808, 12, 31), 1440, "1440 days"),
 (date(1808, 12, 31), date(1809, 11, 13), 317, "317 days"),
 (date(1814, 10, 8), date(1821, 2, 14), 2321, "2321 days"),
 (date(1819, 4, 12), date(1821, 2, 14), 674, "674 days"),
 (date(1821, 2, 14), date(1822, 7, 24), 525, "525 days"),
 (date(1822, 7, 24), date(1822, 11, 6), 105, "105 days"))
for a, b, n, ph in INT:
    check((b - a).days == n, f"{a} to {b}: {n} days")
    printed(ph)
def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / 365.25
fig, ax = plt.subplots(figsize=(10.4, 9.0))
n = len(EV)
for i, e in enumerate(EV):
    y = n - i
    if e[0] == "bar":
        x0, x1, lab, col = yr(e[1]), yr(e[2]), e[3], e[4]
        ax.plot([x0, x1], [y, y], color=col, lw=7, solid_capstyle="butt", zorder=3)
        ax.plot([x0, x0], [0.4, y], color=GRID, lw=0.5, zorder=1)
    else:
        x0, lab, col = yr(e[0]), e[1], e[2]
        ax.plot(x0, y, "o", ms=7, color=col, mec=BG, mew=1.5, zorder=3)
        ax.plot([x0, x0], [0.4, y], color=GRID, lw=0.5, zorder=1)
    if x0 < 1812:
        ax.text(x0 + 0.35, y, lab, va="center", fontsize=8.8, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
    else:
        ax.text(x0 - 0.35, y, lab, va="center", ha="right", fontsize=8.8, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
ax.axhline(0.4, color=GRID, lw=1.5)
for t in range(1805, 1823):
    ax.text(t, 0.05, str(t), ha="center", va="top", fontsize=8.6, color=MUTED)
    ax.plot([t, t], [0.4, 0.25], color=GRID, lw=1)
ax.set_xlim(1803.8, 1823.4); ax.set_ylim(-0.6, n + 2.0); ax.axis("off")
for k, (lab, col) in enumerate([("Gay-Lussac and Humboldt", GL), ("Dalton", DA), ("Avogadro", AV), ("Ampère", AM), ("others", OT)]):
    ax.text(1804.0 + 4.3 * k, n + 1.5, "● " + lab, color=col, fontsize=9.4)
save(fig, "fig-timeline.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. ratio: left, the twelve residues of the first set of 1805 (10.1); right, the hydrogen taken by 100 of oxygen, three bounds of the
# paper of 1805, the print 199.89, the round 200, the 205 of Fourcroy, Vauquelin and Seguin and the 1.97 of Dalton (10.3).
RES = [100.8, 101.4, 100.5, 101.0, 101.0, 101.7, 102.0, 101.5, 102.0, 102.0, 101.0, 101.5]
printed("100.8, 101.4, 100.5, 101.0, 101.0, 101.7, 102.0, 101.5, 102.0, 102.0, 101.0, 101.5")
near(sum(RES), 1216.4, 1e-9, "sum 1216.4"); printed("Their sum is 1216.4 and the mean is 101.3667")
MEAN = sum(RES) / 12
near(MEAN, 101.3667, 5e-5, "mean 101.3667")
check(len(RES) == 12 and round(max(RES) - min(RES), 6) == 1.5, "12 residues, span 1.5"); printed("The largest minus the smallest is 1.5")
printed("the mean lies between 101.3167 and 101.4167")
near(MEAN - 0.05, 101.3167, 5e-5, "mean low"); near(MEAN + 0.05, 101.4167, 5e-5, "mean high")
printed("The mean printed is 101.3")
near(199.1 / (1 - 0.004), 199.8996, 5e-5, "199.8996")
lo1 = (199.1 - 0.05) / (1 - (0.004 - 0.0005)); hi1 = (199.1 + 0.05) / (1 - (0.004 + 0.0005))
near(lo1, 199.749, 5e-4, "bound 1 low"); near(hi1, 200.050, 5e-4, "bound 1 high"); printed("199.749 to 200.050")
printed("the bound is 199.632 to 200.033"); printed("198.141 to 201.541")
printed("The print 199.89 lies inside it (D)")
printed("205 of the second"); printed("The two figures differ by 5 in 200, 2.5 per cent")
printed("gave 1.97 hydrogen to 1 oxygen"); printed("so 196.5 to 197.5")
near(197 - 0.5, 196.5, 1e-9, "196.5"); near(197 + 0.5, 197.5, 1e-9, "197.5")
printed("1.97 is 1.5 per cent below 2"); near((2 - 1.97) / 2 * 100, 1.5, 1e-9, "1.5 per cent")
printed("The print 199.89 is 0.055 per cent below 200"); near((200 - 199.89) / 200 * 100, 0.055, 5e-4, "0.055")
printed("The ratio of the two deviations, 1.5 to 0.055, is 27.3"); near(1.5 / 0.055, 27.3, 0.05, "27.3")
fig, (axa, axb) = plt.subplots(1, 2, figsize=(10.8, 4.6), gridspec_kw={"width_ratios": [1.0, 1.55]})
xs = list(range(1, 13))
axa.axhspan(101.3167, 101.4167, color=BLUE, alpha=0.25, lw=0)
axa.axhline(101.3, color=PINK, lw=1.4, ls="--")
axa.axhline(MEAN, color=TEAL, lw=1.0)
axa.plot(xs, RES, "o", color=ORANGE, ms=6, mec=BG)
axa.text(12.4, 101.3 - 0.07, "print 101.3", color=PINK, fontsize=8.8, ha="right", va="top")
axa.text(0.7, 102.3, "teal line: mean 101.3667", color=TEAL, fontsize=8.8, va="top")
axa.text(0.7, 100.35, "shaded: bound of the mean,\n101.3167 to 101.4167", color=BLUE, fontsize=8.6, va="top")
axa.set_xlabel("experiment (12 of the first set, in the order printed)"); axa.set_ylabel("residue after the spark")
axa.set_xlim(0.5, 12.6); axa.set_ylim(99.9, 102.4); axa.set_xticks([1, 4, 8, 12]); axa.grid(color=GRID, lw=0.5); plain(axa)
rows = [("print 199.89", 199.89, None, ORANGE), ("bound: two printed inputs", None, (199.749, 200.050), TEAL),
        ("bound: raw residues, charges defined", None, (199.632, 200.033), TEAL), ("bound: charges as printed numbers", None, (198.141, 201.541), TEAL),
        ("Dalton 1.97 (per 100 of oxygen)", 197, (196.5, 197.5), PINK), ("Fourcroy, Vauquelin, Seguin", 205, None, VIOLET)]
for k, (lab, pt, bd, col) in enumerate(rows):
    y = len(rows) - k
    if bd:
        axb.plot(bd, [y, y], color=col, lw=5, solid_capstyle="butt")
    if pt is not None:
        axb.plot(pt, y, "o", color=col, ms=7, mec=BG, zorder=3)
    axb.text(194.6, y + 0.3, lab, ha="left", va="bottom", fontsize=8.8, color=INK)
axb.axvline(200, color=MUTED, lw=1.0, ls="--"); axb.text(200.0, 0.2, "200", color=MUTED, ha="center", fontsize=8.8)
axb.set_xlim(194.4, 206.2); axb.set_ylim(0, len(rows) + 1.0); axb.set_yticks([])
axb.set_xlabel("hydrogen taken by 100 of oxygen"); axb.grid(axis="x", color=GRID, lw=0.5)
for s in ("top", "right", "left"):
    axb.spines[s].set_visible(False)
axb.set_xticks([196, 198, 200, 202, 204, 206])
save(fig, "fig-ratio.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. pairs: deviations from the nearest simple ratio: Gay-Lussac's 6 printed deviations (Table 10.2) and Dalton's 7 (Table 10.5).
GLR = [  # (row, printed pair (first, second), nearest (first, second), printed row)
 (7, (100, 49.5), (1, 0.5), "| 7 | 100 : 49.5 | 1 : 1/2 | " + MINUS + "1.0 | no |", MINUS + "1.0"),
 (8, (100, 108.9), (1, 1), "| 8 | 100 : 108.9 | 1 : 1 | +8.9 | no |", "+8.9"),
 (9, (100, 204.7), (1, 2), "| 9 | 100 : 204.7 | 1 : 2 | +2.35 | no |", "+2.35"),
 (12, (300.0, 103.2), (3, 1), "| 12 | 300.0 : 103.2 | 3 : 1 | +3.2 | no |", "+3.2"),
 (14, (100, 93), (1, 1), "| 14 | 100 : 93 | 1 : 1 | " + MINUS + "7.0 | no |", MINUS + "7.0"),
 (15, (100, 97.5), (1, 1), "| 15 | 100 : 97.5 | 1 : 1 | " + MINUS + "2.5 | no |", MINUS + "2.5"),
]
def dev(pair, simple):
    return ((pair[1] / pair[0]) / (simple[1] / simple[0]) - 1) * 100
gl_dev = []
for row, pr, sm, ptxt, dtxt in GLR:
    printed(ptxt)
    d = dev(pr, sm)
    near(d, num(dtxt), 0.006, f"Gay-Lussac row {row}")
    gl_dev.append(num(dtxt))
DAL = [  # (compound, printed measures, nearest simple (first, second), printed row text, deviation as printed)
 ("subcarbonate of ammonia", (100, 160), (1, 1.5), "| subcarbonate of ammonia | 100 : 160 | 1 : 1.5 | +6.7 |", "+6.7"),
 ("nitric acid", (180, 100), (2, 1), "| nitric acid | 180 : 100 (nitrous gas : oxygen) | 2 : 1 | +11.1 |", "+11.1"),
 ("nitrous oxide", (99, 58), (3, 2), "| nitrous oxide | 99 : 58 (azote : oxygen) | 3 : 2 | " + MINUS + "12.1 |", MINUS + "12.1"),
 ("ammonia", (52, 133), (1, 3), "| ammonia | 52 : 133 (azote : hydrogen) | 1 : 3 | " + MINUS + "14.7 |", MINUS + "14.7"),
 ("nitrous acid", (360, 100), (3, 1), "| nitrous acid | 360 : 100 | 3 : 1 | " + MINUS + "16.7 |", MINUS + "16.7"),
 ("nitrous gas", (46, 55), (1, 1), "| nitrous gas | 46 : 55 (azote : oxygen) | 1 : 1 | +19.6 |", "+19.6"),
]
dal_dev = []
for name, pr, sm, ptxt, dtxt in DAL:
    printed(ptxt)
    near(dev(pr, sm), num(dtxt), 0.06, f"Dalton {name}")
    dal_dev.append(num(dtxt))
printed("| carbonate of ammonia | 100 : 80 | 1 : 1 or 3 : 2 | " + MINUS + "20.0 or +20.0 |")
near(dev((100, 80), (1, 1)), -20.0, 1e-9, "carbonate 1:1"); near((0.8 / (2 / 3) - 1) * 100, 20.0, 1e-9, "carbonate 2:3")
printed("Four of the 11 pairs are exact simple ratios and 7 are not, with deviations of 6.7 to 20.0 per cent")
printed("None of the six printed ratios agrees with its simple ratio inside its own half-units")
fig, (axa, axb) = plt.subplots(1, 2, figsize=(10.8, 4.4), gridspec_kw={"width_ratios": [1.0, 1.15]}, sharex=True)
labs = [f"row {r}: {p[0]:g} : {p[1]:g}" for r, p, s, t, d in GLR]
axa.barh(range(len(gl_dev), 0, -1), gl_dev, color=TEAL, height=0.62)
for k, (lab, d) in enumerate(zip(labs, gl_dev)):
    y = len(gl_dev) - k
    axa.text(-0.4 if d > 0 else 0.4, y, lab, ha="right" if d > 0 else "left", va="center", fontsize=8.6, color=INK)
    axa.text(d + (0.3 if d > 0 else -0.3), y, GLR[k][4], ha="left" if d > 0 else "right", va="center", fontsize=8.6, color=TEAL)
axa.set_title("Gay-Lussac 1808: the 6 printed deviations", fontsize=10, color=INK)
dlabs = [n_ for n_, *_ in DAL] + ["carbonate of ammonia"]
vals = dal_dev
axb.barh(range(len(vals), 0, -1), vals, color=ORANGE, height=0.62)
for k, (lab, d) in enumerate(zip(dlabs[:-1], vals)):
    y = len(vals) - k
    axb.text(-0.4 if d > 0 else 0.4, y, lab, ha="right" if d > 0 else "left", va="center", fontsize=8.6, color=INK)
    axb.text(d + (0.3 if d > 0 else -0.3), y, DAL[k][4], ha="left" if d > 0 else "right", va="center", fontsize=8.6, color=ORANGE)
y = 0
axb.plot([-20.0, 20.0], [0.0, 0.0], "o", color=ORANGE, ms=7, mec=BG)
axb.text(0, 0.0, "carbonate of ammonia: " + MINUS + "20.0 or +20.0", ha="center", va="center", fontsize=8.6, color=INK, bbox=dict(fc=BG, ec="none", pad=1))
axb.set_ylim(-0.7, len(vals) + 0.7); axa.set_ylim(0.3, len(gl_dev) + 0.7)
axb.set_title("Dalton 1810: 7 of the 11 pairs of Table 2", fontsize=10, color=INK)
for ax_ in (axa, axb):
    ax_.axvline(0, color=MUTED, lw=1.0); ax_.set_yticks([]); ax_.grid(axis="x", color=GRID, lw=0.5)
    ax_.set_xlabel("deviation from the nearest simple ratio, per cent")
    for s in ("top", "right", "left"):
        ax_.spines[s].set_visible(False)
axb.set_xlim(-26, 26)
save(fig, "fig-pairs.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. arcueil: the three printed lists of members.
L07 = ["Laplace", "C.-L. Berthollet", "Biot", "Gay-Lussac", "Humboldt", "Thénard", "Decandolle", "Collet-Descostils", "A.-B. Berthollet"]
L09 = L07 + ["Malus"]
L17 = ["Arago", "Bérard", "C.-L. Berthollet", "Biot", "Chaptal", "Decandolle", "Dulong", "Gay-Lussac", "Humboldt", "Laplace", "Poisson", "Thénard"]
check((len(L07), len(L09), len(L17)) == (9, 10, 12), "9, 10, 12 names")
printed("The list of 1807 has 9 names"); printed("The list of the second volume has 10 names"); printed("has 12 names")
printed("Laplace, C.-L. Berthollet, Biot, Gay-Lussac, Humboldt, Thénard, Decandolle, Collet-Descostils and A.-B. Berthollet")
printed("Arago, Bérard, Berthollet, Biot, Chaptal, Decandolle, Dulong, Gay-Lussac, Humboldt, Laplace, Poisson and Thénard")
ALL3 = [x for x in L07 if x in L09 and x in L17]
ONLY09 = [x for x in L09 if x not in L17]
ONLY17 = [x for x in L17 if x not in L09]
check((len(ALL3), len(ONLY09), len(ONLY17)) == (7, 3, 5), "7 on all three, 3 and 5")
printed("7 names are on all three lists"); printed("3 names are on the list of 1809 and not on that of 1817"); printed("5 names are on the list of 1817 and not on that of 1809")
printed("$10 - 3 + 5 = 12$")
printed("Ampère, Avogadro, Plana, Botto and Dalton are on none of the three lists")
ROWS = ALL3 + ONLY09 + ONLY17
fig, ax = plt.subplots(figsize=(7.6, 6.4))
for k, name in enumerate(ROWS):
    y = len(ROWS) - k
    for xi, (lst, yr_) in enumerate(((L07, "1807"), (L09, "1809"), (L17, "1817"))):
        if name in lst:
            ax.plot(xi, y, "o", ms=9, color=TEAL if name in ALL3 else (ORANGE if name in ONLY09 else VIOLET), mec=BG)
        else:
            ax.plot(xi, y, "o", ms=9, mfc="none", mec=GRID)
    ax.text(-0.4, y, name, ha="right", va="center", fontsize=10, color=INK)
ax.text(-0.4, 0.0, "on no list: Ampère, Avogadro, Plana, Botto, Dalton", ha="left", va="center", fontsize=9, color=MUTED)
for xi, t in enumerate(("1807\n(9 names)", "1809\n(10 names)", "1817\n(12 names)")):
    ax.text(xi, len(ROWS) + 1.0, t, ha="center", va="bottom", fontsize=10, color=INK)
ax.text(2.75, len(ROWS) - 3, "7 on all three", rotation=270, ha="left", va="center", fontsize=9, color=TEAL)
ax.text(2.75, len(ROWS) - 8.5, "3 not in 1817", rotation=270, ha="left", va="center", fontsize=9, color=ORANGE)
ax.text(2.75, len(ROWS) - 12.5, "5 not in 1809", rotation=270, ha="left", va="center", fontsize=9, color=VIOLET)
ax.set_xlim(-2.6, 3.1); ax.set_ylim(-1.0, len(ROWS) + 2.4); ax.axis("off")
save(fig, "fig-arcueil.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. masses: Table 10.8, the seven printed masses of Avogadro against the IUPAC table (the bound of each difference is printed).
MS = [  # (body, printed mass, modern mass, delta as printed, bound as printed, the table row)
 ("oxygen", 15.074, 15.872, MINUS + "5.03", (MINUS + "5.06", MINUS + "5.00"), "| oxygen | 15,074 | 15.872 | " + MINUS + "5.03 | " + MINUS + "5.06 to " + MINUS + "5.00 |"),
 ("azote", 13.238, 13.896, MINUS + "4.73", (MINUS + "4.76", MINUS + "4.71"), "| azote | 13,238 | 13.896 | " + MINUS + "4.73 | " + MINUS + "4.76 to " + MINUS + "4.71 |"),
 ("water", 8.537, 8.936, MINUS + "4.47", (MINUS + "4.49", MINUS + "4.44"), "| water | 8,537 | 8.936 | " + MINUS + "4.47 | " + MINUS + "4.49 to " + MINUS + "4.44 |"),
 ("ammonia", 8.119, 8.448, MINUS + "3.89", (MINUS + "3.92", MINUS + "3.87"), "| ammonia | 8,119 | 8.448 | " + MINUS + "3.89 | " + MINUS + "3.92 to " + MINUS + "3.87 |"),
 ("nitrous gas", 14.156, 14.884, MINUS + "4.89", (MINUS + "4.92", MINUS + "4.86"), "| nitrous gas | 14,156 | 14.884 | " + MINUS + "4.89 | " + MINUS + "4.92 to " + MINUS + "4.86 |"),
 ("oxide of azote", 20.775, 21.832, MINUS + "4.84", (MINUS + "4.87", MINUS + "4.81"), "| oxide of azote | 20,775 | 21.832 | " + MINUS + "4.84 | " + MINUS + "4.87 to " + MINUS + "4.81 |"),
 ("oxymuriatic gas", 33.74, 35.169, MINUS + "4.06", (MINUS + "4.12", MINUS + "4.00"), "| oxymuriatic gas | 33,74 | 35.169 | " + MINUS + "4.06 | " + MINUS + "4.12 to " + MINUS + "4.00 |"),
]
q = []
for body, pm, mm, dtxt, (blo, bhi), row in MS:
    printed(row)
    near(100 * (pm / mm - 1), num(dtxt), 0.0105, f"delta of {body}")
    q.append(pm / mm)
printed("All seven printed masses are lower than the modern masses, by 3.89 to 5.03 per cent")
near(sum(q) / 7, 0.9544, 5e-4, "mean quotient 0.9544"); printed("The mean of the seven quotients printed over modern is 0.9544, that is 4.56 per cent low")
near(max(abs(x / (sum(q) / 7) - 1) for x in q) * 100, 0.70, 0.01, "0.70 per cent")
printed("the largest departure of one quotient from the mean is 0.70 per cent")
near(15.999 / 1.0080, 15.872, 5e-4, "15.872")
fig, ax = plt.subplots(figsize=(8.6, 4.6))
for k, (body, pm, mm, dtxt, (blo, bhi), row) in enumerate(MS):
    y = len(MS) - k
    ax.plot([num(blo), num(bhi)], [y, y], color=TEAL, lw=6, solid_capstyle="butt")
    ax.plot(num(dtxt), y, "o", color=ORANGE, ms=6, mec=BG, zorder=3)
    ax.text(0.15, y, f"{body}  {pm:g} on {mm:g}", ha="left", va="center", fontsize=8.8, color=INK)
    ax.text(num(dtxt), y + 0.32, dtxt.replace(MINUS, "−"), ha="center", va="bottom", fontsize=8.2, color=ORANGE)
ax.axvline(0, color=MUTED, lw=1.0); ax.axvline(-4.56, color=PINK, lw=1.0, ls="--")
ax.text(-4.56, 0.15, "mean " + MINUS + "4.56", color=PINK, ha="center", va="top", fontsize=8.6)
ax.set_xlim(-6.0, 4.6); ax.set_ylim(-0.2, len(MS) + 0.9); ax.set_yticks([])
ax.set_xlabel("printed mass against the IUPAC table of 2023, per cent (dot: the difference; bar: its bound)")
ax.grid(axis="x", color=GRID, lw=0.5)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
save(fig, "fig-masses.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. polyhedra: the 23 forms of Ampère's table of p. 71, counted by number of molecules (vertices).
PH = [  # (form, tetrahedra, octahedra, vertices, faces) as printed in the chapter table
 ("Tétraèdre", 1, 0, 4, 4), ("Octaèdre", 0, 1, 6, 8), ("Parallélipipède", 2, 0, 8, 6), ("Prisme hexaèdre", 0, 2, 12, 8),
 ("Dodécaèdre", 2, 1, 14, 12), ("Hexadécaèdre", 1, 1, 10, 16), ("Triacontaèdre", 2, 2, 20, 30), ("Trioctaèdre", 0, 3, 18, 32),
 ("Trapézoïdal", 2, 3, 26, 24), ("Tétra-tétraèdre", 4, 0, 16, 28), ("Penta-tétraèdre", 5, 0, 20, 24), ("Hexa-tétraèdre", 6, 0, 24, 14),
 ("Hexa-tétraèdre pyramidé", 6, 1, 30, 32), ("Cubo-hexa-tétraèdre", 8, 0, 32, 54), ("Amphièdre", 8, 1, 38, 48),
 ("Pentacontaèdre", 6, 2, 36, 50), ("Octocontaèdre", 6, 3, 42, 80), ("Octo-tétraèdre", 8, 0, 32, 18), ("Eptacontaèdre", 8, 2, 44, 70),
 ("Trioctaèdre pyramidé", 8, 3, 50, 72), ("Tétra-octaèdre", 0, 4, 24, 14), ("Penta-octaèdre", 0, 5, 30, 56), ("Epta-octaèdre", 0, 7, 42, 80)]
for f, t, o, v, fa in PH:
    printed(f"| {f} | {t} | {o} | {v} | {fa} |")
    check(v == 4 * t + 6 * o, f"vertices of {f}")
check(len(PH) == 23, "23 forms")
counts = {}
for f, t, o, v, fa in PH:
    counts.setdefault(v, []).append((f, t, o))
check(len(counts) == 18 and min(counts) == 4 and max(counts) == 50, "18 numbers from 4 to 50")
check(sorted(v for v, l in counts.items() if len(l) == 2) == [20, 24, 30, 32, 42] and all(len(l) <= 2 for l in counts.values()), "five numbers with two forms")
absent = [v for v in range(4, 51, 2) if v not in counts]
check(absent == [22, 28, 34, 40, 46, 48] and all(v % 2 == 0 for v in counts), "six even numbers absent, all even")
only_t = sum(1 for f, t, o, v, fa in PH if o == 0); only_o = sum(1 for f, t, o, v, fa in PH if t == 0); both = 23 - only_t - only_o
check((only_t, only_o, both) == (7, 6, 10), "7, 6, 10")
printed("the 23 forms have 18 different numbers of molecules, from 4 to 50")
printed("five numbers (20, 24, 30, 32 and 42) belong to two forms each")
printed("namely 22, 28, 34, 40, 46 and 48"); printed("Seven forms are built of tetrahedra only, six of octahedra only and ten of both")
GASES = [("nitrous gas", 4, "2 + 2 = 4"), ("nitrous oxide", 6, "4 + 2 = 6"), ("steam", 6, "4 + 2 = 6"), ("ammonia", 8, "2 + 6 = 8"), ("hydrochloric gas", 6, "2 + 4 = 6")]
for g, v, ph in GASES:
    printed(ph)
    check(v in counts, f"{g} count {v} is in the table")
printed("4 × (2 + 6) = 32 molecules, of which 8 are of oxygen (2 particles of 4) and 24 of chlorine (3 particles of 8)")
check(4 * (2 + 6) == 32 and 2 * 4 == 8 and 3 * 8 == 24 and 32 in counts and 8 in counts, "euchlorine counts in the table")
fig, ax = plt.subplots(figsize=(10.4, 4.6))
KC = {"T": ORANGE, "O": TEAL, "B": VIOLET}
for v, lst in sorted(counts.items()):
    for j, (f, t, o) in enumerate(lst):
        kind = "T" if o == 0 else ("O" if t == 0 else "B")
        ax.add_patch(plt.Rectangle((v - 0.8, j + 0.1), 1.6, 0.8, color=KC[kind]))
for v in absent:
    ax.plot(v, 0.5, "x", color=PINK, ms=7)
marks = [(8, -1.0, "8: ammonia; the 8 of oxygen in euchlorine"), (6, -1.55, "6: nitrous oxide, steam, hydrochloric gas"), (4, -2.1, "4: nitrous gas"), (32, -1.0, "32: euchlorine")]
for v, yy, lab in marks:
    ax.plot([v, v], [0.1, yy], color=BLUE, lw=0.8)
    ax.text(v + 0.4, yy, lab, ha="left", va="center", fontsize=8.4, color=BLUE)
ax.set_xlim(2, 52); ax.set_ylim(-2.5, 2.6)
ax.set_xticks(range(4, 51, 2)); ax.tick_params(axis="x", labelsize=8); ax.set_yticks([])
ax.set_xlabel("number of molecules of the particle (vertices of the form), even numbers 4 to 50")
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.text(2.4, 2.5, "● tetrahedra only (7)", color=ORANGE, fontsize=9, va="top"); ax.text(14, 2.5, "● octahedra only (6)", color=TEAL, fontsize=9, va="top")
ax.text(26, 2.5, "● both (10)", color=VIOLET, fontsize=9, va="top"); ax.text(35, 2.5, "x  no form (22, 28, 34, 40, 46, 48)", color=PINK, fontsize=9, va="top")
save(fig, "fig-polyhedra.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. berzelius: left, Davy's numbers over Avogadro's; right, Berzelius's numbers rescaled over Avogadro's, with the printed bounds.
DV = [("oxygen", 15, 15.074, "−0.49", "yes"), ("carbon", 11.4, 11.364, "+0.32", "yes"), ("potassium", 75, 74, "+1.35", "yes"),
      ("lead", 398, 391.5, "+1.66", "no"), ("iron", 103, 106.5, "−3.29", "no"), ("manganese", 113, 107.6, "+5.02", "no")]
for b, dv, av, ptxt, zin in DV:
    printed(f"| {b} | {dv:g} | {av:g} | {ptxt.replace(chr(0x2212), MINUS)} | {zin} |")
    near(100 * (dv / av - 1), num(ptxt), 0.006, f"Davy {b}")
printed("Three of the six pairs agree inside the bound, and three do not")
BZ = [("hydrogen", "1.00031", "1.00020", "1.00042", "no"), ("carbon", "0.99618", "0.99544", "0.99692", "no"), ("sulphur", "0.99204", "0.99196", "0.99211", "no"),
      ("mercury", "1.03139", "1.02994", "1.03284", "no"), ("iron", "0.98178", "0.98128", "0.98228", "no"), ("phosphorus", "1.26254", "1.2317", "1.29496", "no")]
for b, r, lo, hi, ins in BZ:
    printed(f"| {b} | {r} | {lo} | {hi} | {ins} |")
near(6.636 / (1 * (100 / 15.074)), 1.00031, 5e-5, "hydrogen ratio"); near(75.1 / (11.364 * 100 / 15.074), 0.99618, 5e-5, "carbon ratio")
near(201.00 / (30.542 * 100 / 15.074), 0.99204, 5e-5, "sulphur ratio"); near(100 / 15.074, 6.6339, 5e-5, "factor 6.6339")
printed("Phosphorus is 26.25 per cent above 1, which is a real difference")
printed("hydrogen +0.031, carbon " + MINUS + "0.382, sulphur " + MINUS + "0.796, mercury +3.139, iron " + MINUS + "1.822 per cent")
fig, (axa, axb) = plt.subplots(1, 2, figsize=(10.8, 4.4), gridspec_kw={"width_ratios": [1.0, 1.15]})
for k, (b, dv, av, ptxt, zin) in enumerate(DV):
    y = len(DV) - k
    col = TEAL if zin == "yes" else ORANGE
    axa.barh(y, num(ptxt), color=col, height=0.6)
    axa.text(0.25 if num(ptxt) < 0 else -0.25, y, b, ha="left" if num(ptxt) < 0 else "right", va="center", fontsize=9, color=INK)
    axa.text(num(ptxt) + (0.2 if num(ptxt) > 0 else -0.2), y, ptxt, ha="left" if num(ptxt) > 0 else "right", va="center", fontsize=8.6, color=col)
axa.axvline(0, color=MUTED, lw=1.0); axa.set_yticks([]); axa.set_xlim(-6, 7.5)
axa.set_title("Davy over Avogadro (teal: zero inside the bound; orange: outside)", fontsize=9, color=INK)
axa.set_xlabel("per cent"); axa.grid(axis="x", color=GRID, lw=0.5)
for k, (b, r, lo, hi, ins) in enumerate(BZ):
    y = len(BZ) - k
    pc = lambda s: (float(s) - 1) * 100
    axb.plot([pc(lo), pc(hi)], [y, y], color=TEAL, lw=6, solid_capstyle="butt")
    axb.plot(pc(r), y, "o", color=ORANGE, ms=6, mec=BG, zorder=3)
    axb.text(pc(r) + (1.2 if pc(r) < 20 else -1.2), y + 0.34, f"{b} {('+' if pc(r) > 0 else MINUS)}{abs(pc(r)):.3f}", ha="left" if pc(r) < 20 else "right", va="bottom", fontsize=8.4, color=INK)
axb.axvline(0, color=MUTED, lw=1.0); axb.set_yticks([]); axb.set_xlim(-4, 30); axb.set_ylim(0.2, len(BZ) + 1.0)
axb.set_title("Berzelius (O = 100, rescaled) over Avogadro: ratio minus 1", fontsize=9, color=INK)
axb.set_xlabel("per cent (bar: bound; zero is outside every bound)"); axb.grid(axis="x", color=GRID, lw=0.5)
for ax_ in (axa, axb):
    for s in ("top", "right", "left"):
        ax_.spines[s].set_visible(False)
save(fig, "fig-berzelius.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. sets: Table of 10.9, oxygen on hydrogen = 1 against the IUPAC ratio 15.872, the printed bounds.
SETS = [  # (label, value, per cent as printed, bound as printed, row text)
 ("Dalton 1808", 7, MINUS + "55.9", (MINUS + "59.1", MINUS + "52.7"), "| Dalton 1808 | Part I, Plate IV, p. 219 | H = 1 | 7 | " + MINUS + "55.9 | " + MINUS + "59.1 to " + MINUS + "52.7 |"),
 ("Dalton 1810", 7, MINUS + "55.9", (MINUS + "59.1", MINUS + "52.7"), "| Dalton 1810 | Part II, Table 1, p. 560 | H = 1 | 7 | " + MINUS + "55.9 | " + MINUS + "59.1 to " + MINUS + "52.7 |"),
 ("Avogadro 1811", 15.074, MINUS + "5.03", (MINUS + "5.06", MINUS + "5.00"), "| Avogadro 1811 | *Journal de physique* 73, p. 59 | H = 1 | 15.074 | " + MINUS + "5.03 | " + MINUS + "5.06 to " + MINUS + "5.00 |"),
 ("Avogadro 1814", 15.074, MINUS + "5.03", (MINUS + "5.06", MINUS + "5.00"), "| Avogadro 1814 | *Journal de physique* 78, p. 136 | H = 1 | 15.074 | " + MINUS + "5.03 | " + MINUS + "5.06 to " + MINUS + "5.00 |"),
 ("Davy 1812", 15, MINUS + "5.49", (MINUS + "8.67", MINUS + "2.32"), "| Davy 1812 | *Elements*, p. 113 | H = 1 (O = 15) | 15 | " + MINUS + "5.49 | " + MINUS + "8.67 to " + MINUS + "2.32 |"),
 ("Berzelius 1814", 100 / 6.636, MINUS + "5.06", (MINUS + "5.09", MINUS + "5.03"), "| Berzelius 1814 | *Annals of Philosophy*, pp. 362 to 363 | O = 100 | 15.0693 (from 6.636) | " + MINUS + "5.06 | " + MINUS + "5.09 to " + MINUS + "5.03 |"),
 ("Wollaston 1813 to 1814", 10 / 1.32, MINUS + "52.3", (MINUS + "52.5", MINUS + "52.1"), "| Wollaston 1813 to 1814 | *Philosophical Transactions* 104, p. 18 | O = 10 | 7.576 (from 1.32); 7.536 (from 1.327) | " + MINUS + "52.3 (from 1.32) | " + MINUS + "52.5 to " + MINUS + "52.1 |"),
 ("Avogadro 1821", 16.026, "+0.97", ("+0.941", "+1.000"), "| Avogadro 1821 | *Memorie* 26, p. 49 | H = 1 (also O = 1) | 16.026 | +0.97 | +0.941 to +1.000 |"),
]
R = 15.999 / 1.0080
near(R, 15.872, 5e-4, "IUPAC ratio 15.872"); printed("the ratio is 15.872, with a bound of 15.8679 to 15.8762")
near(100 / 6.636, 15.0693, 5e-5, "15.0693")
for lab, v, ptxt, (blo, bhi), row in SETS:
    printed(row)
    near(100 * (v / R - 1), num(ptxt), 0.06 if "Davy" not in lab else 0.011, f"set {lab}")
printed("| Ampère 1814 | *Annales de chimie* 90, pp. 43 to 86 | none | none | none | none |")
printed("eight of them print a weight of oxygen, and on the one scale of oxygen on hydrogen = 1 they lie between " + MINUS + "55.9 and +0.97 per cent of the 2023 ratio")
fig, ax = plt.subplots(figsize=(8.8, 4.8))
for k, (lab, v, ptxt, (blo, bhi), row) in enumerate(SETS):
    y = len(SETS) - k
    col = {"Dalton": ORANGE, "Avogadro": VIOLET, "Davy": BLUE, "Berzelius": BLUE, "Wollaston": BLUE}[lab.split()[0]]
    ax.plot([num(blo), num(bhi)], [y, y], color=col, lw=6, solid_capstyle="butt", alpha=0.55)
    ax.plot(num(ptxt), y, "o", color=col, ms=7, mec=BG, zorder=3)
    ax.text(num(bhi) + 1.5, y, ptxt, ha="left", va="center", fontsize=8.6, color=col)
ax.axvline(0, color=MUTED, lw=1.0)
ax.text(-62, 0.0, "Ampère 1814: no weight printed", color=MUTED, fontsize=8.8, va="center")
ax.set_xlim(-64, 14); ax.set_ylim(-0.5, len(SETS) + 0.8)
ax.set_yticks(range(len(SETS), 0, -1)); ax.set_yticklabels([x[0] for x in SETS], fontsize=9, color=INK)
ax.set_xlabel("oxygen on hydrogen = 1, against the IUPAC ratio 15.872 of 2023, per cent (bar: printed bound)")
ax.grid(axis="x", color=GRID, lw=0.5)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
save(fig, "fig-sets.svg")

# ---------------------------------------------------------------------------------------------------------
# Checks of statements that the captions of ch10/FIGURES.md make about the figures and the images.
printed("whose widest width is 0.12 per cent")
printed("Dalton's 7 is " + MINUS + "11.8 per cent (bound " + MINUS + "18.1 to " + MINUS + "5.5)")
printed("Wollaston's 7.576 is " + MINUS + "4.54 per cent (bound " + MINUS + "4.93 to " + MINUS + "4.15)")
near((7 / (R / 2) - 1) * 100, -11.8, 0.06, "Dalton 7 against half the ratio"); near((7.576 / (R / 2) - 1) * 100, -4.54, 0.02, "Wollaston 7.576 against half the ratio")
near(R / 2, 7.936, 5e-4, "7.936")
# the page 548 of Dalton Part II lists 16 gases for Plate 8 (read by eye, in this order, Fig. 1 largest to Fig. 16 smallest);
# Table 10.4 of the chapter prints 16 rows with a diameter column: the same 16 names, and the diameters do not rise along the page.
PLATE8 = ["superfluate of silex", "muriatic acid", "carbonic oxide", "carbonic acid", "sulphuretted hydrogen", "phosphuretted hydrogen", "hydrogen",
          "carburetted hydrogen", "oxymuriatic acid", "nitrous gas", "sulphurous acid", "nitrous oxide", "ammonia", "olefiant gas", "oxygen", "azote"]
DIAM = {}
for m in re.finditer(r"^\| ([a-z ]+) \| ([\d.]+) \| ([\d.]+) \| (\.?[\d.]+) \| (\.?[\d.]+) \| (\d+) \|$", CHAP, flags=re.M):
    DIAM[m.group(1)] = float(m.group(5))
check(sorted(DIAM) == sorted(PLATE8) and len(DIAM) == 16, f"Table 10.4 has the 16 names of the page: {sorted(set(PLATE8) ^ set(DIAM))}")
d8 = [DIAM[x] for x in PLATE8]
check(all(a >= b for a, b in zip(d8, d8[1:])) and d8[0] == 1.15 and d8[-1] == 0.747, "diameters fall from 1.15 to .747 along the page")
print(f"{N_ASSERT} assertions")
print("PASS")
