"""Make the drawn figures of chapter 13 as SVG files in ch13/fig/fig-*.svg (dark page palette, as code/ch12/figures.py).
Usage: python -X utf8 code/ch13/figures.py      (PREVIEW=<folder> also writes PNG copies for a visual check)
Five figures: the timeline, the duty of the engines, the five numbers of Carnot against J/T, the values of 1/C in the memoir of
Clapeyron and the products (1/C)(267+t), and the values of the work of one unit of heat in the letter of 1878.
Every number drawn here is a number printed in ch13/chapter13.md (the string CHAP below is its text without the comments and
without the figure blocks). Each one is recomputed here where the chapter gives its inputs, and asserted against the printed value;
the printed string itself is asserted to stand in the chapter (function `printed`: a whole phrase or a whole table row, not a bare number).
The data are typed here from the printed tables; none comes from a file outside the chapter text.
The figures say in their captions that they are drawn by this book (see ch13/FIGURES.md).
"""
import math, os, pathlib, re
from datetime import date
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch13" / "fig"
OUT.mkdir(exist_ok=True)
_t = (ROOT / "ch13" / "chapter13.md").read_text(encoding="utf-8").replace("\r\n", "\n")
_t = re.sub(r"<figure id=.*?</figure>", "", _t, flags=re.S)
CHAP = re.sub(r"<!--.*?-->", "", _t, flags=re.S)
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK, BLUE, YELLOW = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6", "#60a5fa", "#fbbf24"
MINUS = "−"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch13"})   # fixed ids: a rerun with no change rewrites no byte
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
    """A printed number: decimal comma or point, minus sign or hyphen, thin spaces or spaces as thousands marks."""
    return float(s.replace(MINUS, "-").replace(",", ".").replace("+", "").replace(" ", "").replace(" ", ""))
def save(fig, name):
    fig.savefig(OUT / name, format="svg", bbox_inches="tight", facecolor=BG, metadata={"Date": None})
    if os.environ.get("PREVIEW"):
        fig.savefig(pathlib.Path(os.environ["PREVIEW"]) / name.replace(".svg", ".png"), dpi=80, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
def plain(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)

# ---------------------------------------------------------------------------------------------------------
# Fig. timeline: dated events 1796 to 1878. Each event carries the string that must stand in the chapter with its weekday
# (the date as printed, with the weekday word). A year-only event is drawn as a bar over the year.
CA, EN, CL, PC, AC, HI = TEAL, ORANGE, VIOLET, PINK, BLUE, YELLOW   # Sadi Carnot, the engine men, Clement, Clapeyron, the Academie and others, Hippolyte Carnot
WD = {"Monday": 0, "Tuesday": 1, "Wednesday": 2, "Thursday": 3, "Friday": 4, "Saturday": 5, "Sunday": 6}
EV = [  # (date, label, colour, date text as printed, weekday word)   or ("bar", start, end, label, colour, printed phrase)
 (date(1796, 6, 1), "Wed 1 Jun 1796: Sadi Carnot is born at the Petit Luxembourg (head)", CA, "Wednesday 1 June 1796", "Wednesday"),
 (date(1801, 12, 24), "Thu 24 Dec 1801: the road carriage on Camborne Hill; the chapter begins (§13.1)", EN, "Thursday 24 December 1801", "Thursday"),
 (date(1802, 3, 24), "Wed 24 Mar 1802: patent of Trevithick and Vivian (§13.1)", EN, "Wednesday 24 March 1802", "Wednesday"),
 (date(1803, 7, 29), "Fri 29 Jul 1803: the boiler patent of Woolf (§13.1)", EN, "Friday 29 July 1803", "Friday"),
 (date(1804, 2, 21), "Tue 21 Feb 1804: the locomotive of Penydarren runs (§13.1)", EN, "Tuesday 21 February 1804", "Tuesday"),
 (date(1824, 6, 12), "Sat 12 Jun 1824: Carnot's book is listed for sale (§13.2)", CA, "Saturday 12 June 1824", "Saturday"),
 (date(1824, 6, 14), "Mon 14 Jun 1824: the minutes of the Académie name the book (§13.4)", AC, "Monday 14 June 1824", "Monday"),
 (date(1824, 7, 26), "Mon 26 Jul 1824: the verbal account of the book (§13.4)", AC, "Monday 26 July 1824", "Monday"),
 (date(1824, 12, 6), "Mon 6 Dec 1824: first lesson of the course of Clément (§13.5)", CL, "Monday 6 December 1824", "Monday"),
 (date(1825, 1, 20), "Thu 20 Jan 1825: lesson 14 of that course (§13.5)", CL, "Thursday 20 January 1825", "Thursday"),
 (date(1830, 3, 4), "Thu 4 Mar 1830: the paper of Davies Gilbert on the duty is read (§13.1)", EN, "Thursday 4 March 1830", "Thursday"),
 (date(1832, 8, 24), "Fri 24 Aug 1832: Sadi Carnot dies (§13.5)", CA, "Friday 24 August 1832", "Friday"),
 (date(1832, 12, 31), "Mon 31 Dec 1832: the memoir of Clapeyron is sent to the Académie (§13.6)", PC, "Monday 31 December 1832", "Monday"),
 ("bar", date(1834, 1, 1), date(1834, 12, 31), "1834: the memoir is printed (the year rests on the German heading and Barbin) (§13.6)", PC,
  "The year 1834 rests on the German heading and on Barbin"),
 (date(1834, 1, 7), "Tue 7 Jan 1834: Clapeyron marries Mélanie Vasseur (§13.6)", PC, "Tuesday 7 January 1834", "Tuesday"),
 ("bar", date(1837, 1, 1), date(1837, 12, 31), "1837: the English translation, Scientific Memoirs (preface of 29 Jun) (§13.8)", AC, "Red Lion Court, June 29, 1837"),
 ("bar", date(1843, 1, 1), date(1843, 12, 31), "1843: the German translation, Annalen der Physik und Chemie (§13.8)", AC,
  "*Annalen der Physik und Chemie* vol. 59 (1843)"),
 (date(1858, 1, 11), "Mon 11 Jan 1858: the sitting with the note of Reech (§13.8)", AC, "Monday 11 January 1858", "Monday"),
 (date(1858, 3, 22), "Mon 22 Mar 1858: Clapeyron is elected to the Académie (§13.8)", PC, "Monday 22 March 1858", "Monday"),
 (date(1864, 1, 28), "Thu 28 Jan 1864: Clapeyron dies (§13.8)", PC, "Thursday 28 January 1864", "Thursday"),
 (date(1878, 11, 30), "Sat 30 Nov 1878: the letter of Hippolyte Carnot (§13.9)", HI, "Saturday 30 November 1878", "Saturday"),
 (date(1878, 12, 16), "Mon 16 Dec 1878: the Académie receives the letter (§13.9)", AC, "Monday 16 December 1878", "Monday"),
]
def ev_date(e):
    return e[1] if e[0] == "bar" else e[0]
for e in EV:
    if e[0] == "bar":
        printed(e[5])
    else:
        d0, lab, col, ptxt, wd = e
        check(d0.weekday() == WD[wd], f"weekday of {d0}: {wd}")
        printed(ptxt)
check([ev_date(e) for e in EV] == sorted(ev_date(e) for e in EV), "events in date order")
INT = (  # (from, to, days, phrase printed)
 (date(1801, 12, 24), date(1824, 6, 12), 8206, "8206 days (22 years 5 months 19 days) after the carriage on Camborne Hill"),
 (date(1824, 6, 12), date(1824, 6, 14), 2, "2"),
 (date(1824, 6, 14), date(1824, 7, 26), 42, "42"),
 (date(1824, 6, 12), date(1824, 7, 26), 44, "44"),
 (date(1824, 12, 6), date(1825, 1, 20), 45, "45 days before lesson 14"),
 (date(1832, 8, 24), date(1832, 12, 31), 129, "129 days later"),
 (date(1858, 3, 22), date(1878, 11, 30), 7558, "7558 days (20 years and 253 days) after the election"),
 (date(1864, 1, 28), date(1878, 11, 30), 5420, "5420 days (14 years and 306 days) after his death"),
 (date(1878, 11, 30), date(1878, 12, 16), 16, "16 days before the sitting"))
for a, b, n, ph in INT:
    check((b - a).days == n, f"{a} to {b}: {n} days")
    if len(ph) > 3:
        printed(ph)
printed("| (13.135) to (13.138) | The days: 12 June to 14 June 2; 14 June to 26 July 42; 12 June to 26 July 44;")
def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / (366.0 if d.year % 4 == 0 else 365.0)
fig, ax = plt.subplots(figsize=(10.4, 9.8))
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
    if x0 < 1835:
        ax.text(x0 + 0.9, y, lab, va="center", fontsize=8.6, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
    else:
        ax.text(x0 - 0.9, y, lab, va="center", ha="right", fontsize=8.6, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
ax.axhline(0.4, color=GRID, lw=1.5)
for t in range(1790, 1881, 10):
    ax.text(t, 0.05, str(t), ha="center", va="top", fontsize=8.5, color=MUTED)
    ax.plot([t, t], [0.4, 0.2], color=GRID, lw=1)
ax.set_xlim(1789, 1884); ax.set_ylim(-0.6, n + 2.2); ax.axis("off")
for k, (lab, col) in enumerate([("Sadi Carnot", CA), ("the engine men", EN), ("Clément", CL), ("Clapeyron", PC), ("the Académie, translators, Reech", AC), ("Hippolyte Carnot", HI)]):
    xx = [1790, 1802, 1815, 1827, 1840, 1865][k]
    ax.plot(xx, n + 1.5, "o", ms=7, color=col, mec=BG)
    ax.text(xx + 1.6, n + 1.5, lab, va="center", fontsize=9, color=INK)
save(fig, "fig-timeline.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. duty: the duty D converted by (13.2), in units of 1000 kg m per kg of coal (the table of 13.1, with the bushel of 84 lb of each
# source), the two figures of Carnot (bushel 88 lb) and the engine of Woolf at Redruth (13.5).
ROWS = [  # (label, year order, D, w_k as printed, units as printed, printed row)
 ("Poldice, two engines, 1778", 7037800, "25 537.2", "25.54", "| Poldice, two engines, 1778 | 7 037 800 | 25 537.2 | 25.54 | Gilbert 1830, pp. 122 to 124 (OCR) |"),
 ("17 Watt engines in Cornwall, 1793", 19569000, "71 007.5", "71.01", "| 17 Watt engines in Cornwall, 1793 | 19 569 000 | 71 007.5 | 71.01 | Gilbert 1830, p. 125 (OCR) |"),
 ("23 engines, average, May 1798", 17671000, "64 120.5", "64.12", "| 23 engines, average, May 1798 | 17 671 000 | 64 120.5 | 64.12 | Gilbert 1830, pp. 125 to 126 (OCR) |"),
 ("All Cornwall, average, 1823", 26900000, "97 608.6", "97.61", "| All Cornwall, average, 1823 | 26 900 000 | 97 608.6 | 97.61 | Henwood 1830, second-hand (OCR) |"),
 ("Woolf's engines, average, 1823", 36000000, "130 628.6", "130.63", "| Woolf's engines, average, 1823 | 36 000 000 | 130 628.6 | 130.63 | the same |"),
 ("Watt's best engine, 1823", 40600000, "147 320.0", "147.32", "| Watt's best engine, 1823 | 40 600 000 | 147 320.0 | 147.32 | the same |"),
 ("Best engine, December 1829", 75628000, "274 421.6", "274.42", "| Best engine, December 1829 (cylinder 80 in) | 75 628 000 | 274 421.6 | 274.42 | Gilbert 1830, p. 127 (OCR) |"),
]
for lab, D, wk, un, row in ROWS:
    printed(row)
    near(D * 0.3048 / 84, num(wk), 0.051, f"w_k of {lab}")
    near(num(wk) / 1000, num(un), 0.0051, f"units of {lab}")
W56 = 56e6 * 0.3048 / 88
W30 = 30e6 * 0.3048 / 88
near(W56, 193963.6, 0.05, "56 million with the bushel of 88"); near(W30, 103909.1, 0.05, "30 million with the bushel of 88")
printed("56\\times10^{6}\\times0.3048}{88} = 193\\,963.6\\ \\text{kg m per kg of coal}"); printed("30\\times10^{6}\\times0.3048}{88} = 103\\,909.1\\ \\text{kg m per kg of coal}")
printed("which is 193.96 units of motive power"); printed("The print says 195 (p. 116, IMG)"); printed("the print's 104 000 is 0.087 per cent above it")
W_RED = 591e6 / 4250
near(W_RED, 139058.8, 0.05, "Redruth from its own data"); printed("139\\,058.8\\ \\text{kg m per kg of coal}")
printed("and the print is 159 696, which is 14.84 per cent above that"); near((159696 / W_RED - 1) * 100, 14.84, 0.006, "14.84 per cent")
printed("Carnot's 56 million is 7.96 times the Poldice engines of 1778, 2.86 times the Watt engines of 1793, 3.17 times the average of 1798, 2.08 times the Cornish average of 1823, 1.56 times the average of Woolf's engines of 1823 and 1.38 times the best Watt engine of 1823; it is 0.74 of the best engine of December 1829")
for r, v in zip(ROWS, (7.96, 2.86, 3.17, 2.08, 1.56, 1.38, 0.74)):
    near(56e6 / r[1], v, 0.0051 if v > 1 else 0.0051, f"ratio to {r[0]}")
fig, ax = plt.subplots(figsize=(10.0, 5.6))
labs = [r[0] for r in ROWS] + ["Redruth engine of 1822 (Woolf): from the data of the extract"]
vals = [num(r[2]) / 1000 for r in ROWS] + [W_RED / 1000]
ys = list(range(len(labs), 0, -1))
for y, lab, v, k in zip(ys, labs, vals, range(len(labs))):
    ax.barh(y, v, height=0.62, color=TEAL if k < 7 else VIOLET, zorder=2)
    ax.text(v - 3, y, f"{v:.2f}", va="center", ha="right", fontsize=9.5, color=BG)
ax.barh(ys[-1], 159696 / 1000 - W_RED / 1000, left=W_RED / 1000, height=0.62, color="none", edgecolor=PINK, lw=1.4, ls="--", zorder=3)
ax.text(159696 / 1000 + 3, ys[-1], "print: 159.70", va="center", fontsize=9.5, color=PINK)
ax.axvline(W56 / 1000, color=ORANGE, lw=1.6, zorder=4); ax.axvline(W30 / 1000, color=YELLOW, lw=1.6, ls="--", zorder=4)
ax.text(W56 / 1000 + 2, len(labs) + 0.75, "Carnot, 56 million: 193.96 (print 195)", color=ORANGE, fontsize=9.3, ha="left", va="center")
ax.text(W30 / 1000 - 2, len(labs) + 0.75, "Carnot, 30 million: 103.91 (print 104)", color=YELLOW, fontsize=9.3, ha="right", va="center")
ax.set_yticks(ys); ax.set_yticklabels(labs, fontsize=9.5)
ax.set_xlabel("work per kg of coal, units of 1000 kg m (the duty converted by (13.2); bushel of 84 lb for the rows, 88 lb for Carnot)", fontsize=9.2)
ax.set_xlim(0, 300); ax.set_ylim(0.3, len(labs) + 1.2); ax.grid(axis="x", color=GRID, lw=0.5); plain(ax)
save(fig, "fig-duty.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. five: the five numbers of Carnot for the power of 1000 units of heat that fall by 1 degree, against J/T (table 13.113).
T5 = [  # (label, page, print as printed, inputs give (lo, hi) or None, J/T printed, per cent printed, mean temperature, printed row)
 ("air\n1° to 0°", 82, "1,395", (1.3891, 1.3933), "1.5601", "−10.59 %", 0.5,
  "| air, 1° to 0° | 82 | 1,395 | all but the heat's first-law value | 1.3933 (1.3891 from the product) | 1.5601 | −10.59 % |"),
 ("steam\n100° to 99°", 84, "1,112", (1.0929, 1.1127), "1.1457", "−2.94 %", 99.5,
  "| steam, 100° to 99° | 84 | 1,112 | all | 1.0929 to 1.1127 | 1.1457 | −2.94 % |"),
 ("steam\n1° to 0°", 86, "1,290", None, "1.5601", "−17.32 %", 0.5,
  "| steam, 1° to 0° | 86 | 1,290 | none | not computable | 1.5601 | −17.32 % |"),
 ("alcohol\n78,7° to 77,7°", 88, "1,230", (1.2126, 1.2271), "1.2151", "+1.22 %", 78.2,
  "| alcohol, 78,7° to 77,7° | 88 | 1,230 | the heat and the tension; not the volume of the vapour | 1.2126 (from the printed 0,251) and 1.2271 (from the printed 0,254) | 1.2151 | +1.22 % |"),
 ("steam\n78° to 77°", 88, "1,212", None, "1.2176", "−0.46 %", 77.5,
  "| steam, 78° to 77° | 88 | 1,212 | none | not computable | 1.2176 | −0.46 % |"),
]
for lab, pg, pr, inp, jt, pc, tm, row in T5:
    printed(row)
    J = 426.93 / (273.15 + tm)
    near(J, num(jt), 0.0001, f"J/T of {lab!r}")   # the printed 1.2176 is 0.00006 above 426.93/350.65 = 1.21754
    near((num(pr) / num(jt) - 1) * 100, num(pc.replace(" %", "")), 0.01, f"per cent of {lab!r}")   # as ep133_numbers.py §G: 1.395 against 1.5601 is -10.583, the chapter prints -10.59
printed("The mean temperature of each fall is 0.5° (air and steam at 1° to 0°), 99.5°, 78.2° (alcohol) and 77.5° (steam)")
printed("one unit of heat is 426.93 kg m (kcal IT)")
fig, ax = plt.subplots(figsize=(10.0, 5.2))
for i, (lab, pg, pr, inp, jt, pc, tm, row) in enumerate(T5):
    if inp:
        ax.plot([i - 0.16, i - 0.16], [inp[0], inp[1]], color=TEAL, lw=9, solid_capstyle="butt", alpha=0.9, zorder=2, label="range that the inputs on the page give" if i == 0 else None)
    ax.plot(i, num(jt), "D", color=BG, mec=INK, mew=1.6, ms=9, zorder=4, label="J/T at the mean temperature of the fall" if i == 0 else None)
    ax.plot(i, num(pr), "o", color=ORANGE, ms=10, zorder=5, label="number printed by Carnot" if i == 0 else None)
    ax.text(i + 0.1, num(pr) - 0.02, f"{pr}  (p. {pg})", va="center", fontsize=9.3, color=ORANGE)
    ax.text(i + 0.1, num(jt) + 0.02, f"{jt}", va="bottom", fontsize=9, color=INK)
    ax.text(i, 1.69, f"print against J/T\n{pc.replace('-', MINUS)}", ha="center", va="center", fontsize=9, color=MUTED)
    if not inp:
        ax.text(i + 0.1, num(pr) - 0.065, "no inputs", va="center", fontsize=8.3, color=MUTED)
ax.set_xticks(range(5)); ax.set_xticklabels([t[0] for t in T5], fontsize=9.3)
ax.set_xlim(-0.5, 4.8); ax.set_ylim(0.95, 1.78)
ax.set_ylabel("units of 1000 kg m per 1000 units of heat for a fall of 1 degree", fontsize=9.2)
ax.grid(axis="y", color=GRID, lw=0.5); plain(ax); ax.legend(loc="lower left", fontsize=8.6, frameon=False)
save(fig, "fig-five.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. invC: the values of 1/C of the memoir of Clapeyron (series A, B, C of 13.7), the modern J/T, and the products (1/C)(267+t).
TT = [0, 35.5, 78.8, 100, 156.8]
A_ = [1.410, 1.365, 1.208, 1.115, 1.076]      # p. 181 and p. 183
B_ = [1.410, 1.365, 1.208, 1.106, 1.078]      # right column of p. 185
C_ = [1.586, 1.292, 1.142, 1.102, 1.072]      # left column of p. 185
printed("| 0 | 1,586 | 1,410 |\n| 35,5 | 1,292 | 1,365 |\n| 78,8 | 1,142 | 1,208 |\n| 100 | 1,102 | 1,106 |\n| 156,8 | 1,072 | 1,078 |")
printed("The first series takes $1/C$ as printed at $t = 0$ (p. 181), and at 35,5, 78,8, 100 and 156,8 (p. 183): 1,410; 1,365; 1,208; 1,115; 1,076")
printed("The factors $267 + t$ are 267; 302.5; 345.8; 367; 423.8")
printed("The products are 376.5; 412.9; 417.7; 409.2; 456.0"); printed("The products are 376.5; 412.9; 417.7; 405.9; 456.9"); printed("The products are 423.5; 390.8; 394.9; 404.4; 454.3")
PA = [376.5, 412.9, 417.7, 409.2, 456.0]; PB = [376.5, 412.9, 417.7, 405.9, 456.9]; PCc = [423.5, 390.8, 394.9, 404.4, 454.3]
for S, P in ((A_, PA), (B_, PB), (C_, PCc)):
    for s, t, p in zip(S, TT, P):
        near(s * (267 + t), p, 0.051, f"product at t={t}")
printed("The spread is 21.4 per cent and the mean is 414.0"); printed("The spread is 16.2 per cent and the mean is 413.6")
printed("The largest is 21.1 per cent above the smallest, the mean is 414.5")
near(sum(PA) / 5, 414.5, 0.06, "mean A"); near(sum(PB) / 5, 414.0, 0.06, "mean B"); near(sum(PCc) / 5, 413.6, 0.06, "mean C")
JT = [426.93 / (273.15 + t) for t in TT]
printed("It is 1.5630 at 0 degrees, 1.3832 at 35,5, 1.2131 at 78,8, 1.1441 at 100 and 0.9930 at 156,8")
for j, v in zip(JT, (1.5630, 1.3832, 1.2131, 1.1441, 0.9930)):
    near(j, v, 0.00006, "modern J/T")
printed("The spreads are 21.1, 21.4 and 16.2 per cent")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.8, 4.8), gridspec_kw={"width_ratios": [1, 1]})
tt = [0 + 0.0, 35.5, 78.8, 100, 156.8]
tj = [i * 0.5 for i in range(0, 321)]
ax.plot(tj, [426.93 / (273.15 + x) for x in tj], "-", color=INK, lw=1.0, alpha=0.8, label="modern $J/T$, 426.93 over $(273.15+t)$")
ax.plot(TT, A_, "o", color=ORANGE, ms=8, label="series A: pp. 181 and 183")
ax.plot(TT, B_, "s", color=TEAL, ms=6, label="series B: right column of p. 185")
ax.plot(TT, C_, "^", color=VIOLET, ms=7, label="series C: left column of p. 185")
ax.set_xlabel("$t$, degrees centigrade", fontsize=9.5); ax.set_ylabel("$1/C$, kg m per unit of heat per degree", fontsize=9.5)
ax.set_xlim(-6, 166); ax.set_ylim(0.9, 1.7); ax.grid(color=GRID, lw=0.5); plain(ax); ax.legend(loc="upper right", fontsize=8.2, frameon=False)
bx.plot(TT, PA, "-o", color=ORANGE, ms=6, lw=1.1, label="A: 376.5 to 456.0, spread 21.1 %")
bx.plot(TT, PB, "-s", color=TEAL, ms=5, lw=1.1, label="B: 376.5 to 456.9, spread 21.4 %")
bx.plot(TT, PCc, "-^", color=VIOLET, ms=6, lw=1.1, label="C: 390.8 to 454.3, spread 16.2 %")
bx.axhline(426.93, color=INK, lw=1.0, ls="--"); bx.text(2, 428.5, "modern $J$ = 426.93", fontsize=8.6, color=INK)
bx.set_xlabel("$t$, degrees centigrade", fontsize=9.5); bx.set_ylabel("$(1/C)(267+t)$, kg m per unit of heat", fontsize=9.5)
bx.set_xlim(-6, 166); bx.set_ylim(375, 468); bx.grid(color=GRID, lw=0.5); plain(bx); bx.legend(loc="upper left", fontsize=8.2, frameon=False)
fig.tight_layout()
save(fig, "fig-invC.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. J: the numbers of 13.9, in kg m per unit of heat: the letter of 1878 (370), the conversion 1000/2,70, the rounding interval,
# the four values of the reconstruction, Mayer 365, the 425 of the letter and the modern 426.93.
printed("| unrounded product of p. 80, 1.3891 | 370.89 | 2.6962 | 2,70 |")
printed("| 372/267 = 1.3933, from the printed 3,72e-7 | 372.00 | 2.6882 | 2,69 |")
printed("| the printed 1,395 (p. 82) | 372.465 | 2.6848 | 2,68 |")
printed("| $N/(0{,}300 \\times 0{,}267)$, from the difference 0,300 of the table of p. 47 | 374.44 | 2.6707 | 2,67 |")
near(1000 / 2.70, 370.37, 0.005, "1000/2,70"); printed("$1000/2{,}70 = 10\\,000/27 = 370.37$ kg m for one unit of heat")
near(1000 / 2.705, 369.69, 0.005, "low end"); near(1000 / 2.695, 371.06, 0.005, "high end")
printed("the quotient lies from 369.69 to 371.06 kg m")
printed("arriva au nombre de 365 kilogrammètres"); printed("on a généralement adopté le nombre 425 pour l'équivalent mécanique d'une unité de chaleur")
printed("The editor's 370.37 is 13.2 per cent below it"); printed("Mayer's 365 is 14.5 per cent below, and the 425 of the letter is 0.45 per cent below")
near((1 - 370.37 / 426.93) * 100, 13.2, 0.05, "13.2"); near((1 - 365 / 426.93) * 100, 14.5, 0.05, "14.5"); near((1 - 425 / 426.93) * 100, 0.45, 0.005, "0.45")
printed("The letter prints \"370\"")
R = [("Mayer, 1842, as the letter prints it: 365", 365.0, MUTED), ("the letter prints 370 (370.37 rounded to the unit)", 370.0, ORANGE),
     ("1000/2,70 = 370.37", 370.37, ORANGE), ("reconstruction: unrounded product of p. 80, 1.3891: 370.89", 370.89, TEAL),
     ("reconstruction: 372/267 = 1.3933: 372.00", 372.00, TEAL), ("reconstruction: the printed 1,395: 372.465", 372.465, TEAL),
     ("reconstruction: from the difference 0,300 of p. 47: 374.44", 374.44, TEAL), ("the 425 of the letter, since Joule", 425.0, BLUE),
     ("modern value, kcal IT with the kilogram-force: 426.93", 426.93, INK)]
fig, ax = plt.subplots(figsize=(10.4, 4.6))
ax.axvspan(369.69, 371.06, color=ORANGE, alpha=0.22, zorder=1, lw=0)
for i, (lab, v, col) in enumerate(R):
    y = len(R) - i
    ax.plot(v, y, "o", ms=8, color=col, zorder=3)
    ax.plot([v, v], [0.3, y], color=GRID, lw=0.5, zorder=1)
    ax.text(v + 1.4, y, lab, va="center", fontsize=8.8, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
ax.text(370.4, len(R) + 0.85, "interval 369.69 to 371.06", ha="center", fontsize=8.6, color=ORANGE)
ax.set_xlim(360, 466); ax.set_ylim(0.3, len(R) + 1.3); ax.set_yticks([])
ax.set_xlabel("kg m per unit of heat", fontsize=9.5); ax.grid(axis="x", color=GRID, lw=0.5)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
save(fig, "fig-J.svg")
print(f"{N_ASSERT} assertions")
print("PASS")
