"""Make the drawn figures of chapter 12 as SVG files in ch12/fig/fig-*.svg (dark page palette, as code/ch10/figures.py).
Usage: python -X utf8 code/ch12/figures.py      (PREVIEW=<folder> also writes PNG copies for a visual check)
Every number drawn here is a number printed in ch12/chapter12.md (the string CHAP below is its text without the comments and
without the figure blocks). Each one is recomputed here where the chapter gives its inputs, and asserted against the printed value;
the printed string itself is asserted to stand in the chapter (function `printed`: a whole phrase or a whole table row, not a bare number).
The data are typed here from the printed tables; none comes from a file outside the chapter text.
The figures say in their captions that they are drawn by this book (see ch12/FIGURES.md).
"""
import math, os, pathlib, re
from datetime import date
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch12" / "fig"
OUT.mkdir(exist_ok=True)
_t = (ROOT / "ch12" / "chapter12.md").read_text(encoding="utf-8").replace("\r\n", "\n")
_t = re.sub(r"<figure id=.*?</figure>", "", _t, flags=re.S)
CHAP = re.sub(r"<!--.*?-->", "", _t, flags=re.S)
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK, BLUE, YELLOW = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6", "#60a5fa", "#fbbf24"
MINUS = "−"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch12"})   # fixed ids: a rerun with no change rewrites no byte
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
    """A printed number: decimal comma or point, minus sign or hyphen."""
    return float(s.replace(MINUS, "-").replace(",", ".").replace("+", ""))
def save(fig, name):
    fig.savefig(OUT / name, format="svg", bbox_inches="tight", facecolor=BG, metadata={"Date": None})
    if os.environ.get("PREVIEW"):
        fig.savefig(pathlib.Path(os.environ["PREVIEW"]) / name.replace(".svg", ".png"), dpi=80, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
def plain(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)

# ---------------------------------------------------------------------------------------------------------
# Fig. timeline: dated events 1815 to 1838. Each event carries the strings that must stand in the chapter together:
# the date as printed with its weekday. A year-only event is drawn as a bar over the year.
JT, PE, BZ, DU, OT = TEAL, PINK, VIOLET, ORANGE, BLUE   # joint work of Dulong and Petit, Petit alone, Berzelius, Dulong alone, others
WD = {"Monday": 0, "Tuesday": 1, "Wednesday": 2, "Thursday": 3, "Friday": 4, "Saturday": 5, "Sunday": 6}
EV = [  # (date, label, colour, date text as printed, weekday word)
 (date(1815, 5, 29), "Mon 29 May 1815: the paper on expansion and thermometers is read (12.1)", JT, "Monday 29 May 1815", "Monday"),
 (date(1818, 3, 2), "Mon 2 Mar 1818: report of the commission; sealed note opened (12.1)", JT, "Monday 2 March 1818", "Monday"),
 (date(1818, 3, 16), "Mon 16 Mar 1818: the prize of physics to Dulong and Petit (12.1)", JT, "Monday 16 March 1818", "Monday"),
 (date(1818, 7, 27), "Mon 27 Jul 1818: Thénard's paper read; Petit's paper in the same cahier (12.3)", PE, "Monday 27 July 1818", "Monday"),
 (date(1818, 8, 24), "Mon 24 Aug 1818: Berzelius reaches Paris (12.4)", BZ, "Monday 24 August 1818", "Monday"),
 (date(1819, 1, 15), "Fri 15 Jan 1819: Berzelius gives Dulong half a copy of his tables (12.4)", BZ, "Friday 15 January 1819", "Friday"),
 (date(1819, 3, 1), "Mon 1 Mar 1819: Berzelius writes of the water work with Dulong (12.4)", BZ, "Monday 1 March 1819", "Monday"),
 (date(1819, 4, 12), "Mon 12 Apr 1819: the memoir with the table of 13 bodies (12.5)", JT, "Monday 12 April 1819", "Monday"),
 (date(1819, 5, 2), "Sun 2 May 1819: Berzelius writes on the law (12.6)", BZ, "Sunday 2 May 1819", "Sunday"),
 (date(1820, 6, 21), "Wed 21 Jun 1820: Petit dies (12.6)", PE, "Wednesday 21 June 1820", "Wednesday"),
 (date(1821, 2, 15), "Thu 15 Feb 1821: Biot reads his notice on Petit (12.6)", OT, "Thursday 15 February 1821", "Thursday"),
 (date(1823, 1, 27), "Mon 27 Jan 1823: Dulong is elected to the Académie (12.7)", DU, "Monday 27 January 1823", "Monday"),
 (date(1823, 10, 9), "Thu 9 Oct 1823: the ordinance on steam engines (12.8)", OT, "Thursday 9 October 1823", "Thursday"),
 (date(1828, 5, 18), "Sun 18 May 1828: the date in the head of Dulong's memoir on gases (12.7)", DU, "Sunday 18 May 1828", "Sunday"),
 ("bar", date(1829, 1, 1), date(1829, 12, 31), "1829: the memoir on gases is printed (12.7)", DU, "1829 (the memoir is printed)"),
 ("bar", date(1830, 1, 1), date(1830, 12, 31), "1830: the steam text is printed (12.8)", OT, "1830 (the steam text)"),
 (date(1838, 7, 20), "Fri 20 Jul 1838: Dulong's funeral; Arago speaks (12.9)", DU, "Friday 20 July 1838", "Friday"),
 (date(1838, 7, 23), "Mon 23 Jul 1838: the first sitting after the funeral (12.9)", OT, "Monday 23 July 1838", "Monday"),
 (date(1838, 9, 17), "Mon 17 Sep 1838: Arago reports the papers and the scrap (12.9)", OT, "Monday 17 September 1838", "Monday"),
 (date(1838, 10, 24), "Wed 24 Oct 1838, if Julian (assumed): the letter of Hess dated 12 Oct (12.9)", OT, "Wednesday 24 October 1838", "Wednesday"),
 (date(1838, 11, 19), "Mon 19 Nov 1838: the table of heats of combustion (12.9)", DU, "Monday 19 November 1838", "Monday"),
 (date(1838, 12, 3), "Mon 3 Dec 1838: the election to his place is put off six months (12.9)", OT, "Monday 3 December 1838", "Monday"),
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
# The letter of Hess is dated 12 October 1838 (a Friday as the date stands) and names no calendar. The chapter reads the date as Julian only as an assumption (12.9);
# on that assumption the New Style day is Wednesday 24 October 1838. Only that assumed day is drawn, and its label says so.
printed("Wednesday 24 October 1838"); check(date(1838, 10, 24).weekday() == 2, "24 Oct 1838 New Style is a Wednesday")
INT = (  # (from, to, days, phrase printed)
 (date(1815, 5, 29), date(1818, 3, 16), 1022, "1022 days"),
 (date(1818, 3, 16), date(1819, 4, 12), 392, "392 days"),
 (date(1818, 8, 24), date(1819, 4, 12), 231, "231 days"),
 (date(1819, 4, 12), date(1820, 6, 21), 436, "436 days"),
 (date(1819, 4, 12), date(1821, 2, 15), 675, "675 days"),
 (date(1838, 7, 20), date(1838, 9, 17), 59, "59 days after the funeral"),
 (date(1838, 9, 17), date(1838, 11, 19), 63, "From 17 September to 19 November: 63 days"),
 (date(1838, 7, 20), date(1838, 12, 3), 136, "136 days"))
for a, b, n, ph in INT:
    check((b - a).days == n, f"{a} to {b}: {n} days")
    printed(ph)
def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / (366.0 if d.year % 4 == 0 else 365.0)
fig, ax = plt.subplots(figsize=(10.4, 9.6))
n = len(EV)
for i, e in enumerate(EV):
    y = n - i
    if e[0] == "bar":
        x0, x1, lab, col = yr(e[1]), yr(e[2]) + 1 / 365.0, e[3], e[4]
        ax.plot([x0, x1], [y, y], color=col, lw=7, solid_capstyle="butt", zorder=3)
        ax.plot([x0, x0], [0.4, y], color=GRID, lw=0.5, zorder=1)
    else:
        x0, lab, col = yr(e[0]), e[1], e[2]
        ax.plot(x0, y, "o", ms=7, color=col, mec=BG, mew=1.5, zorder=3)
        ax.plot([x0, x0], [0.4, y], color=GRID, lw=0.5, zorder=1)
    if x0 < 1827:
        ax.text(x0 + 0.35, y, lab, va="center", fontsize=8.8, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
    else:
        ax.text(x0 - 0.35, y, lab, va="center", ha="right", fontsize=8.8, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
ax.axhline(0.4, color=GRID, lw=1.5)
for t in range(1815, 1839):
    ax.text(t, 0.05, str(t), ha="center", va="top", fontsize=7.4, color=MUTED, rotation=90)
    ax.plot([t, t], [0.4, 0.25], color=GRID, lw=1)
ax.set_xlim(1813.8, 1839.6); ax.set_ylim(-0.6, n + 2.2); ax.axis("off")
for k, (lab, col) in enumerate([("Dulong and Petit together", JT), ("Petit alone", PE), ("Berzelius", BZ), ("Dulong alone", DU), ("others", OT)]):
    ax.plot(1814.4 + k * 5.6, n + 1.5, "o", ms=7, color=col, mec=BG)
    ax.text(1814.9 + k * 5.6, n + 1.5, lab, va="center", fontsize=9, color=INK)
save(fig, "fig-timeline.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. mercury-air: the difference of the mercury and air readings in three printings (Table 12.3 and Table 12.1 of the chapter).
# delta = mercury reading minus air reading, in degrees, at a mercury reading t_Hg.
for s in ("| 150 | not printed | 1.30 | 1.30 |", "| 200 | not printed | 2.95 | 2.95 |", "| 250 | not printed | 5.83 | 4.95 |",
          "| 300 | 8 1/3 | 8.23 | 7.30 |", "| 360 | not printed | not in the translation | 10.00 |"):
    printed(s)
printed("| 100 | 100 | 0 |"); printed("| 250 | 244,17 | 5,83 |"); printed("| 300 | 291,77 | 8,23 |")
printed("and 1.30, 2.95, 4.95, 7.30, 10.00 at 150, 200, 250, 300 and 360")
# the 1818 differences are the prints minus the printed air readings of Table 12.1
AIR1818 = {150: "148,70", 200: "197,05", 250: "245,05", 300: "292,70", 360: "350,00"}
for th, a in AIR1818.items():
    printed(f"| {th} |"); printed(f"| {a} |")
D1818 = {0: 0.0, 100: 0.0}
for th, a in AIR1818.items():
    D1818[th] = round(th - num(a), 2)
check([D1818[k] for k in (150, 200, 250, 300, 360)] == [1.30, 2.95, 4.95, 7.30, 10.00], "1818 differences from the printed air readings")
D1816 = {100: 0.0, 150: 1.30, 200: 2.95, 250: 5.83, 300: 8.23}
for th, a in (("250", "244,17"), ("300", "291,77")):
    near(int(th) - num(a), D1816[int(th)], 0.0051, "1816 difference from the printed air reading")
D1815 = {300: 25 / 3}
near(D1815[300], 8.3333, 0.0001, "8 1/3")
printed("The air reading for mercury 300 is 291.67 in 1815, 291.77 in 1816 and 292.70 in 1818")
near(300 - D1815[300], 291.67, 0.005, "air reading 1815")
near(D1816[300] - D1818[300], 0.93, 0.0001, "revision at 300"); near(D1816[250] - D1818[250], 0.88, 0.0001, "revision at 250")
near(D1815[300] - D1816[300], 0.10333, 0.00001, "revision 1815 to 1816")
printed(f"by 8.23 {MINUS} 7.30 = 0.93 from 1816 to 1818"); printed(f"At 250 it falls by 5.83 {MINUS} 4.95 = 0.88 from 1816 to 1818")
printed(f"25/3 {MINUS} 8.23 = 31/300 = 0.10333 from 1815 to 1816")
fig, ax = plt.subplots(figsize=(9.2, 4.9))
k18 = sorted(D1818); k16 = sorted(D1816)
ax.plot(k18, [D1818[k] for k in k18], "-D", color=TEAL, ms=6, lw=1.4, label="1818, tome 7 (7 rows)")
ax.plot(k16, [D1816[k] for k in k16], "--o", color=ORANGE, ms=6, lw=1.2, label="1816, translation of 1894 (5 rows)")
ax.plot([300], [D1815[300]], "s", color=PINK, ms=9, label="June 1815, extract of a report (8 1/3 at 300)")
for th, a, b, txt in ((250, D1816[250], D1818[250], "0.88"), (300, D1816[300], D1818[300], "0.93")):
    ax.annotate("", xy=(th, b), xytext=(th, a), arrowprops=dict(arrowstyle="->", color=INK, lw=1.0))
    ax.text(th + 4, (a + b) / 2, txt, fontsize=9.5, color=INK, va="center")
ax.annotate("1815 to 1816: 0.10333", xy=(300, D1815[300]), xytext=(168, 9.2), fontsize=9, color=MUTED, arrowprops=dict(arrowstyle="-", color=GRID))
ax.set_xlabel("mercury thermometer reading, degrees (both scales read 0 at melting ice and 100 at boiling water)", fontsize=9.5)
ax.set_ylabel("mercury reading minus air reading, degrees", fontsize=9.5)
ax.set_xlim(-8, 372); ax.set_ylim(-0.5, 10.8); ax.grid(color=GRID, lw=0.5); plain(ax)
ax.legend(loc="upper left", fontsize=9, frameon=False)
save(fig, "fig-mercury-air.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. cooling: Table 12.9 of the chapter, the series in vacuum at theta = 0 for glass (p. 253), and the tests of Richmann.
# V(excess) = 2.037 (1.165^(excess/20) - 1), in degrees a minute; a = 1.165^(1/20).
EXC = [240, 220, 200, 180, 160, 140, 120, 100, 80]
OBS = [10.69, 8.81, 7.40, 6.10, 4.89, 3.88, 3.02, 2.30, 1.74]
CAL = [10.68, 8.89, 7.34, 6.03, 4.87, 3.89, 3.05, 2.33, 1.72]
CMP = [10.695, 8.892, 7.344, 6.015, 4.875, 3.896, 3.056, 2.334, 1.715]
ROWS = ["| 240 | 10.69 | 10.68 | 10.695 | D |", "| 220 | 8.81 | 8.89 | 8.892 | H, D |", "| 200 | 7.40 | 7.34 | 7.344 | H, D |",
        "| 180 | 6.10 | 6.03 | 6.015 | D |", "| 160 | 4.89 | 4.87 | 4.875 | H, D |", "| 140 | 3.88 | 3.89 | 3.896 | U, D |",
        "| 120 | 3.02 | 3.05 | 3.056 | U, D |", "| 100 | 2.30 | 2.33 | 2.334 | H, D |", "| 80 | 1.74 | 1.72 | 1.715 | H, D |"]
for r in ROWS:
    printed(r)
A20 = 1.165
for e, c in zip(EXC, CMP):
    near(2.037 * (A20 ** (e / 20) - 1), c, 0.0006, f"computed value at excess {e}")
printed("2.037\\,(1.165^{\\Delta t/20} - 1)")
printed("The ratios of the printed speeds are 7.40/2.30 = 3.2174 and 10.69/1.74 = 6.1437")
printed("The law (12.41) gives 3.146 and 6.235")
near(7.40 / 2.30, 3.2174, 0.00005, "ratio 200/100"); near(10.69 / 1.74, 6.1437, 0.00005, "ratio 240/80")
near((A20 ** 10 - 1) / (A20 ** 5 - 1), 3.146, 0.0006, "law ratio 200/100"); near((A20 ** 12 - 1) / (A20 ** 4 - 1), 6.235, 0.0006, "law ratio 240/80")
printed("the law of Richmann gives 2 and 3")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.7), gridspec_kw={"width_ratios": [1.45, 1.0]})
ax.plot(EXC, CMP, "-", color=TEAL, lw=1.5, label="law, $2.037\\,(1.165^{\\,\\Delta t/20}-1)$")
ax.plot(EXC, CAL, "x", color=YELLOW, ms=7, mew=1.6, label="calculated column, as printed")
ax.plot(EXC, OBS, "o", color=ORANGE, ms=6, label="observed column, as printed")
xs = [0, 250]
ax.plot(xs, [2.30 * x / 100 for x in xs], "--", color=PINK, lw=1.2, label="Richmann: speed in proportion to excess,\ndrawn through 2.30 at 100")
ax.set_xlabel("excess of the bulb over the enclosure, degrees", fontsize=9.5); ax.set_ylabel("speed of cooling, degrees a minute", fontsize=9.5)
ax.set_xlim(0, 255); ax.set_ylim(0, 12); ax.grid(color=GRID, lw=0.5); plain(ax); ax.legend(loc="upper left", fontsize=8.3, frameon=False)
w = 0.26
obs_r, law_r, ric_r = [7.40 / 2.30, 10.69 / 1.74], [(A20 ** 10 - 1) / (A20 ** 5 - 1), (A20 ** 12 - 1) / (A20 ** 4 - 1)], [2, 3]
for k, (vals, col, lab) in enumerate(((obs_r, ORANGE, "printed speeds"), (law_r, TEAL, "law of the memoir"), (ric_r, PINK, "Richmann"))):
    bx.bar([i + (k - 1) * w for i in range(2)], vals, w * 0.92, color=col, label=lab)
    for i, v in enumerate(vals):
        bx.text(i + (k - 1) * w, v + 0.12, {0: f"{v:.4f}", 1: f"{v:.3f}", 2: f"{v:.0f}"}[k], ha="center", fontsize=8.2, color=INK)
bx.set_xticks([0, 1]); bx.set_xticklabels(["speed at 200\nover speed at 100", "speed at 240\nover speed at 80"], fontsize=9)
bx.set_ylim(0, 7.4); bx.grid(axis="y", color=GRID, lw=0.5); plain(bx); bx.legend(loc="upper left", fontsize=8.3, frameon=False)
fig.tight_layout()
save(fig, "fig-cooling.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. products: the 13 printed products of the table of p. 403 against c x m with every printed digit at its half-unit
# (items 12.183, 12.184 and 12.185 of the chapter). Rows: body, name as printed, c, m, printed product, c x m, bound low, bound high.
PR = [("bismuth", "Bismuth", "0,0288", "13,30", "0,3830", "0.383040", "0.382231", "0.383849"),
      ("lead", "Plomb", "0,0293", "12,95", "0,3794", "0.379435", "0.378641", "0.380229"),
      ("gold", "Or", "0,0298", "12,43", "0,3704", "0.370414", "0.369644", "0.371185"),
      ("platinum", "Platine", "0,0314", "11,16", "0,3740", "0.350424", "0.349709", "0.351139"),
      ("tin", "Etain", "0,0514", "7,35", "0,3779", "0.377790", "0.377166", "0.378415"),
      ("silver", "Argent", "0,0557", "6,75", "0,3759", "0.375975", "0.375359", "0.376591"),
      ("zinc", "Zinc", "0,0927", "4,03", "0,3736", "0.373581", "0.372916", "0.374246"),
      ("tellurium", "Tellure", "0,0912", "4,03", "0,3675", "0.367536", "0.366879", "0.368194"),
      ("copper", "Cuivre", "0,0949", "3,957", "0,3755", "0.375519", "0.375274", "0.375765"),
      ("nickel", "Nickel", "0,1035", "3,69", "0,3819", "0.381915", "0.381213", "0.382617"),
      ("iron", "Fer", "0,1100", "3,392", "0,3731", "0.373120", "0.372895", "0.373345"),
      ("cobalt", "Cobalt", "0,1498", "2,46", "0,3685", "0.368508", "0.367636", "0.369380"),
      ("sulphur", "Soufre", "0,1880", "2,011", "0,3780", "0.378068", "0.377873", "0.378263")]
def halfunit(s):
    """Half of the last printed digit of a number written with a decimal comma."""
    return 0.5 * 10 ** (-len(s.split(",")[1])) if "," in s else 0.5
for en, fr, c, m, pr, cm, lo, hi in PR:
    printed(f"| {fr} | {c} | {m} | {pr} |")
    printed(f"| {fr} | {cm} | {lo} to {hi} |")
    cc, mm = num(c), num(m)
    near(cc * mm, float(cm), 0.0000006, f"c x m of {en}")
    hc, hm = halfunit(c), halfunit(m)
    near((cc - hc) * (mm - hm), float(lo), 0.0000006, f"low end of the bound of {en}")
    near((cc + hc) * (mm + hm), float(hi), 0.0000006, f"high end of the bound of {en}")
PRN = [num(r[4]) for r in PR]
mean = sum(PRN) / 13
near(sum(PRN), 4.8787, 0.00005, "sum of the 13 printed products"); near(mean, 0.3752846, 0.0000001, "mean")
printed("The sum of the 13 printed products is 4.8787 and their mean is $48787/130000 = 0.3752846$")
near((max(PRN) - min(PRN)) / mean * 100, 4.130, 0.0006, "spread"); printed("the spread $(\\max-\\min)/\\text{mean}$ is 4.130 per cent")
DEV = [2.056, 1.097, -1.302, -0.342, 0.697, 0.164, -0.449, -2.074, 0.057, 1.763, -0.582, -1.808, 0.724]
for p, d in zip(PRN, DEV):
    near((p - mean) / mean * 100, d, 0.0006, "deviation from the mean")
printed(f"bismuth +2.056, lead +1.097, gold -1.302, platinum -0.342, tin +0.697, silver +0.164, zinc -0.449, tellurium -2.074, copper +0.057, nickel +1.763, iron -0.582, cobalt -1.808, sulphur +0.724")
near((0.3740 - 0.350424) / 0.350424 * 100, 6.73, 0.006, "platinum print over c x m")
printed("Its print, 0,3740, is 6.73 per cent above $c\\times m = 0.0314\\times 11.16 = 0.350424$")
fig, ax = plt.subplots(figsize=(10.4, 5.0))
for i, (en, fr, c, m, pr, cm, lo, hi) in enumerate(PR):
    ax.add_patch(Rectangle((i - 0.33, float(lo)), 0.66, float(hi) - float(lo), fc=TEAL, ec="none", alpha=0.55, zorder=2))
    ax.plot(i, num(pr), "o", color=ORANGE, ms=7.5, mec=BG, zorder=4)
ax.axhline(mean, color=MUTED, lw=1.0, ls="--", zorder=1)
ax.text(12.45, mean + 0.0007, "mean of the 13 prints 0.3752846", ha="right", fontsize=8.6, color=MUTED)
ax.annotate("print 0,3740;  $c\\times m$ = 0.350424,\n6.73 per cent below the print", xy=(3, 0.3504), xytext=(3.6, 0.3485), fontsize=9, color=INK, va="center",
            arrowprops=dict(arrowstyle="-", color=GRID))
ax.set_xticks(range(13)); ax.set_xticklabels([f"{r[0]}\n{r[2]}" for r in PR], fontsize=8.3)
ax.set_xlim(-0.7, 12.7); ax.set_ylim(0.3455, 0.3875)
ax.set_ylabel("product of specific heat and weight of the atom", fontsize=9.5)
ax.set_xlabel("body, with its printed specific heat (water = 1), in the order of the table", fontsize=9.5)
ax.grid(axis="y", color=GRID, lw=0.5); plain(ax)
ax.legend(handles=[plt.Line2D([], [], marker="o", color=ORANGE, ls="", ms=7, label="printed product"),
                   Rectangle((0, 0), 1, 1, fc=TEAL, alpha=0.55, label="range of $c\\times m$ with every printed digit at its half-unit")],
          loc="lower right", fontsize=8.8, frameon=False)
save(fig, "fig-products.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. ratio: the weight of the memoir over the weight of the Essai divided by 100 (item 12.240), against the six factors.
RT = [("bismuth", "Bismuth", "13,30", "1773,8", "0.7498", "0.7495", "0.7501"), ("lead", "Plomb", "12,95", "2589,00", "0.5002", "0.5000", "0.5004"),
      ("gold", "Or", "12,43", "2486,0", "0.5000", "0.4998", "0.5002"), ("platinum", "Platine", "11,16", "1215,226", "0.9183", "0.9179", "0.9188"),
      ("tin", "Etain", "7,35", "1470,68", "0.4998", "0.4994", "0.5001"), ("silver", "Argent", "6,75", "2703,21", "0.2497", "0.2495", "0.2499"),
      ("zinc", "Zinc", "4,03", "806,45", "0.4997", "0.4991", "0.5003"), ("tellurium", "Tellure", "4,03", "806,45", "0.4997", "0.4991", "0.5003"),
      ("copper", "Cuivre", "3,957", "791,39", "0.5000", "0.4999", "0.5001"), ("nickel", "Nickel", "3,69", "739,51", "0.4990", "0.4983", "0.4997"),
      ("iron", "Fer", "3,392", "678,43", "0.5000", "0.4999", "0.5001"), ("cobalt", "Cobalt", "2,46", "738,00", "0.3333", "0.3327", "0.3340"),
      ("sulphur", "Soufre", "2,011", "201,166", "0.9997", "0.9994", "0.9999")]
for en, fr, m, me, rho, lo, hi in RT:
    printed(f"| {fr} | {m} | {me} |")
    printed(f"| {rho} | {lo} to {hi} |")
    mm, mE = num(m), num(me)
    near(mm / (mE / 100), float(rho), 0.00006, f"ratio of {en}")
    near((mm - halfunit(m)) / ((mE + halfunit(me)) / 100), float(lo), 0.00006, f"low end of the bound of {en}")
    near((mm + halfunit(m)) / ((mE - halfunit(me)) / 100), float(hi), 0.00006, f"high end of the bound of {en}")
printed("the nearest of the six numbers $1, 3/4, 2/3, 1/2, 1/3, 1/4$ to $\\varrho_X$")
printed("which is 8.17 per cent away"); near((1 - 11.16 / 12.15226) * 100, 8.17, 0.006, "platinum 8.17 per cent from 1")
printed("The largest distance of a ratio from its factor is that of nickel, 0.204 per cent")
FACT = [(1, "1"), (3 / 4, "3/4"), (2 / 3, "2/3"), (1 / 2, "1/2"), (1 / 3, "1/3"), (1 / 4, "1/4")]
fig, ax = plt.subplots(figsize=(10.4, 4.9))
for f, lab in FACT:
    ax.axhline(f, color=GRID, lw=0.9, zorder=1)
    ax.text(12.75, f, lab, va="center", fontsize=9.5, color=MUTED)
for i, (en, fr, m, me, rho, lo, hi) in enumerate(RT):
    col = PINK if en == "platinum" else TEAL
    ax.plot([i, i], [float(lo), float(hi)], color=col, lw=3.2, solid_capstyle="butt", zorder=3)
    ax.plot(i, float(rho), "o", color=col, ms=5.5, mec=BG, zorder=4)
ax.annotate("platinum 0.9183: the nearest factor, 1,\nis 8.17 per cent away", xy=(3, 0.9183), xytext=(4.2, 0.83), fontsize=9, color=INK, va="center",
            arrowprops=dict(arrowstyle="-", color=GRID))
ax.set_xticks(range(13)); ax.set_xticklabels([r[0] for r in RT], rotation=40, ha="right", fontsize=8.8)
ax.set_xlim(-0.7, 13.3); ax.set_ylim(0.15, 1.07)
ax.set_ylabel("weight of the memoir over the weight of the Essai / 100", fontsize=9.5)
ax.grid(False); plain(ax)
save(fig, "fig-ratio.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. kprime: the eleven values of k' of the table of p. 150 (items 12.302 to 12.306): the print, the value computed from the printed
# inputs by (12.301), and the bound that the half-units of the printed inputs allow. k' = k rho (nu'/nu)^2 (1+beta t)/(1+beta t'),
# k = 1,421, nu = 500,4 at 22 degrees, beta = 0,00375.
for s in ("| Gaz oxigène | 474,9; 475,2; 474,5 | 21 | 1,1026 |", "| Hydrogène | 1883,6; 1881 | 17 | 0,0688 |",
          "| Acide carbonique | 393,18; 392,68 | 22; 20,5 | 1,524 |", "| Oxide de carbone | 501,3; 503,07 | 15 | 0,974 |",
          "| Oxide d'azote | 392,7 | 20,5 | 1,527 |", "| Gaz oléfiant | 466,9 | 16 | 0,981 |", "| Air atmosphérique | 500,4 | 22° | 1 | 279,29 | 333 | 1,421 |"):
    printed(s)
RHO = {"oxygen": 1.1026, "hydrogen": 0.0688, "carbonic acid": 1.524, "carbonic oxide": 0.974, "oxide of azote": 1.527, "olefiant gas": 0.981}
KP = [("oxygen", "474,9", "21", "1,4161", "1,4100", "1,4222", "1,415"), ("oxygen", "475,2", "21", "1,4179", "1,4118", "1,4240", "1,417"),
      ("oxygen", "474,5", "21", "1,4137", "1,4077", "1,4198", "1,413"), ("hydrogen", "1883,6", "17", "1,4097", "1,4028", "1,4165", "1,409"),
      ("hydrogen", "1881", "17", "1,4058", "1,3983", "1,4133", "1,405"), ("carbonic acid", "393,18", "22", "1,3370", "1,3312", "1,3428", "1,337"),
      ("carbonic acid", "392,68", "20,5", "1,3406", "1,3368", "1,3443", "1,340"), ("carbonic oxide", "501,3", "15", "1,4236", "1,4167", "1,4304", "1,423"),
      ("carbonic oxide", "503,07", "15", "1,4336", "1,4270", "1,4403", "1,433"), ("oxide of azote", "392,7", "20,5", "1,3433", "1,3392", "1,3474", "1,343"),
      ("olefiant gas", "466,9", "16", "1,2394", "1,2334", "1,2453", "1,240")]
BETA = 0.00375
for g, nu, t, comp, lo, hi, pr in KP:
    printed(f"| {g}, {nu} | {t} | {comp} | {lo} to {hi} | {pr} |")
    kk = 1.421 * RHO[g] * (num(nu) / 500.4) ** 2 * (1 + BETA * 22) / (1 + BETA * num(t))
    near(kk, num(comp), 0.00006, f"k' computed for {g} {nu}")
    check(num(lo) <= num(pr) <= num(hi), f"the print of {g} {nu} lies inside its bound")
near((333 / 279.29) ** 2, 1.4216, 0.00005, "k of air from the two speeds")
printed("With both half-units the value lies between 1,4173 and 1,4259")
printed("Their printed values of $k$ run from 1,405 (hydrogen) to 1,421 (air)"); printed("The spread is 0,016")
fig, ax = plt.subplots(figsize=(10.4, 4.9))
ax.axhspan(1.4173, 1.4259, color=TEAL, alpha=0.16, lw=0, zorder=0)
ax.axhline(1.421, color=TEAL, lw=1.0, ls="--", zorder=1)
ax.text(-0.5, 1.4268, "air, printed 1,421 (range 1,4173 to 1,4259)", ha="left", va="bottom", fontsize=8.6, color=TEAL)
SIMPLE = ("oxygen", "hydrogen")
for i, (g, nu, t, comp, lo, hi, pr) in enumerate(KP):
    col = ORANGE if g in SIMPLE else BLUE
    ax.plot([i, i], [num(lo), num(hi)], color=col, lw=2.4, alpha=0.55, solid_capstyle="butt", zorder=2)
    ax.plot([i - 0.17, i + 0.17], [num(comp)] * 2, color=INK, lw=1.4, zorder=3)
    ax.plot(i, num(pr), "o", color=col, ms=7, mec=BG, zorder=4)
ax.set_xticks(range(11)); ax.set_xticklabels([f"{g.replace(' ', chr(10), 1)}\n{nu}" for g, nu, *_ in KP], fontsize=8.2)
ax.set_xlim(-0.6, 10.6); ax.set_ylim(1.22, 1.45)
ax.set_ylabel("ratio $k'$ of the two specific heats", fontsize=10); ax.grid(axis="y", color=GRID, lw=0.5); plain(ax)
ax.legend(handles=[plt.Line2D([], [], marker="o", color=ORANGE, ls="", ms=7, label="printed, simple gas"),
                   plt.Line2D([], [], marker="o", color=BLUE, ls="", ms=7, label="printed, compound gas"),
                   plt.Line2D([], [], color=INK, lw=1.4, label="computed from the printed inputs"),
                   plt.Line2D([], [], color=ORANGE, lw=2.4, alpha=0.55, label="range from the half-units of the inputs")],
          loc="lower left", fontsize=8.4, frameon=False, ncol=2)
save(fig, "fig-kprime.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. steam: the table of p. 108 (item 12.371): observed temperature against the pressure in atmospheres, the adopted formula
# e = (1 + 0.7153 tau)^5 with tau = (theta - 100)/100 (item 12.373), and the temperature at 50 atmospheres that each row alone would give (12.375).
STROWS = ["| 1 | 1.62916 | 2.14 | 123.7 | 123.54 | 123.58 | 123.45 | 122.97 |", "| 3 | 2.1816 | 2.8705 | 133.3 | 133.54 | 133.43 | 133.34 | 132.9 |",
          "| 5 | 3.4759 | 4.5735 | 149.7 | 150.39 | 150.23 | 150.3 | 149.77 |", "| 8 | 4.9383 | 6.4977 | 163.4 | 164.06 | 163.9 | 164.1 | 163.47 |",
          "| 9 | 5.6054 | 7.3755 | 168.5 | 169.07 | 169.09 | 169.3 | 168.7 |", "| 15 | 8.840 | 11.632 | 188.5 | 188.44 | 188.63 | 189.02 | 188.6 |",
          "| 21 | 13.061 | 17.185 | 206.8 | 206.15 | 207.04 | 207.43 | 207.2 |", "| 22 | 13.137 | 17.285 | 207.4 | 206.3 | 206.94 | 207.68 | 207.5 |",
          "| 25 | 14.0634 | 18.504 | 210.5 | 209.55 | 210.3 | 211.06 | 210.8 |", "| 28 | 16.3816 | 21.555 | 218.4 | 216.29 | 218.01 | 218.66 | 218.5 |",
          "| 30 | 18.1894 | 23.934 | 224.15 | 222.09 | 233.4 | 224.0 | 224.02 |"]
for s in STROWS:
    printed(s)
SN = [int(s.split("|")[1]) for s in STROWS]
SA = [float(s.split("|")[3]) for s in STROWS]; SO = [float(s.split("|")[4]) for s in STROWS]; S4 = [float(s.split("|")[8]) for s in STROWS]
SF = [float(s.split("|")[2]) for s in STROWS]
for f, a in zip(SF, SA):
    near(f / 0.76, a, 0.0037, "atmospheres from metres of mercury")
def theta(a, c=0.7153):
    return 100 + 100 * (a ** 0.2 - 1) / c
printed("at 0.7153 the largest difference of the 11 rows is 0.103")
for a, o4 in zip(SA, S4):
    near(theta(a), o4, 0.104, "adopted column against the formula")
printed("The formula gives 100.00 at 1 atmosphere, 172.10 at 8, 224.17 at 24 and 265.91 at 50")
for a, v in ((1, 100.00), (8, 172.10), (24, 224.17), (50, 265.91)):
    near(theta(a), v, 0.006, f"formula at {a} atmospheres")
CROW = "| $c$ of the row alone | 0.69345 | 0.70506 | 0.71498 | 0.71602 | 0.71719 | 0.71587 | 0.71738 | 0.71528 | 0.71717 | 0.71624 | 0.71457 |"
TROW = "| $T_{50}$ | 271.13 | 268.31 | 265.98 | 265.74 | 265.47 | 265.77 | 265.43 | 265.91 | 265.47 | 265.69 | 266.08 |"
printed(CROW); printed(TROW)
CC = [float(x) for x in CROW.split("|")[2:-1]]; T50 = [float(x) for x in TROW.split("|")[2:-1]]
for c, t in zip(CC, T50):
    near(theta(50, c), t, 0.011, "T50 from the coefficient of a row")
printed("For $T_{50}$ to stay within one degree of 265.91, $c$ must lie between 0.71101 and 0.71964")
near(theta(50, 0.71101), 266.91, 0.02, "upper limit"); near(theta(50, 0.71964), 264.91, 0.02, "lower limit")
printed("The nine rows from row 5 up give $T_{50}$ from 265.43 to 266.08, a range of 0.65 degree")
check(min(T50[2:]) == 265.43 and max(T50[2:]) == 266.08, "range of the nine rows")
printed("which are 5.22 and 2.40 degrees above 265.91"); near(271.13 - 265.91, 5.22, 0.006, "row 1"); near(268.31 - 265.91, 2.40, 0.006, "row 3")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.8), gridspec_kw={"width_ratios": [1.3, 1.0]})
xs1 = [1 + (24 - 1) * i / 200 for i in range(201)]; xs2 = [24 + (50 - 24) * i / 100 for i in range(101)]
ax.plot(xs1, [theta(a) for a in xs1], "-", color=TEAL, lw=1.6, label="formula, 1 to 24 atmospheres")
ax.plot(xs2, [theta(a) for a in xs2], "--", color=PINK, lw=1.5, label="formula carried to 50 atmospheres (no observation)")
ax.plot(SA, SO, "o", color=ORANGE, ms=6, mec=BG, label="observed, 11 of the 30 observations")
for a, v, dx, dy in ((8, 172.10, 1.2, -9), (24, 224.17, 1.2, -11), (50, 265.91, -1.2, -11)):
    ax.plot(a, theta(a), "o", ms=4.5, color=INK, mec=BG, zorder=5)
    ax.text(a + dx, v + dy, f"{v:.2f}", fontsize=8.6, color=INK, ha="left" if dx > 0 else "right")
ax.axvline(24, color=GRID, lw=0.9, ls=":"); ax.text(24.5, 236, "observation stops", fontsize=8.4, color=MUTED, rotation=90, va="bottom")
ax.set_xlabel("pressure, atmospheres of 0.76 m of mercury", fontsize=9.5); ax.set_ylabel("temperature, degrees", fontsize=9.5)
ax.set_xlim(0, 52); ax.set_ylim(95, 275); ax.grid(color=GRID, lw=0.5); plain(ax); ax.legend(loc="lower right", fontsize=8.2, frameon=False)
bx.axhspan(264.91, 266.91, color=TEAL, alpha=0.16, lw=0)
bx.axhline(265.91, color=TEAL, lw=0.9, ls="--")
bx.plot(range(11), T50, "o", color=ORANGE, ms=6.5, mec=BG)
for i, v in enumerate(T50):
    if i < 2:
        bx.text(i + 0.18, v, f"{v:.2f}", fontsize=8.4, color=INK, va="center")
bx.set_xticks(range(11)); bx.set_xticklabels([str(n) for n in SN], fontsize=8.6)
bx.set_xlabel("number of the observation (row of the table)", fontsize=9.5)
bx.set_ylabel("temperature at 50 atmospheres, degrees", fontsize=9.5)
bx.set_xlim(-0.6, 10.9); bx.set_ylim(264, 272.5); bx.grid(axis="y", color=GRID, lw=0.5); plain(bx)
bx.text(10.8, 266.05, "265.91 and one degree either side", fontsize=8.2, color=TEAL, ha="right", va="bottom")
fig.tight_layout()
save(fig, "fig-steam.svg")

print(f"drawn figures: 7; assertions that held: {N_ASSERT}")
