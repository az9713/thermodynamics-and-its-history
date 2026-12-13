"""Make the drawn figures of chapter 11 as SVG files in ch11/fig/fig-*.svg (dark page palette, as code/ch12/figures.py).
Usage: python -X utf8 code/ch11/figures.py      (PREVIEW=<folder> also writes PNG copies for a visual check)
Every number drawn here is a number printed in ch11/chapter11.md (the string CHAP below is its text without the comments and
without the figure blocks). Each one is recomputed here where the chapter gives its inputs, and asserted against the printed value;
the printed string itself is asserted to stand in the chapter (function `printed`: a whole phrase or a whole table row, not a bare number).
The data are typed here from the printed text; none comes from a file outside the chapter text.
The figures say in their captions that they are drawn by this book (see ch11/FIGURES.md).
"""
import math, os, pathlib, re
from datetime import date
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch11" / "fig"
OUT.mkdir(exist_ok=True)
_t = (ROOT / "ch11" / "chapter11.md").read_text(encoding="utf-8").replace("\r\n", "\n")
_t = re.sub(r"<figure id=.*?</figure>", "", _t, flags=re.S)
CHAP = re.sub(r"<!--.*?-->", "", _t, flags=re.S)
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK, BLUE, YELLOW, GREEN = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6", "#60a5fa", "#fbbf24", "#4ade80"
MINUS = "−"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch11"})   # fixed ids: a rerun with no change rewrites no byte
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
# Fig. timeline: dated events 1687 to April 1823. The paragraph "Years." of the head of the chapter lists them by year; each event
# carries the phrase of that paragraph (or of its section) that prints it, and the year under which the paragraph prints it.
YEARS = next(l for l in CHAP.split("\n") if l.startswith("**Years.**"))
HEAD = [(m.start(), int(m.group(1))) for m in re.finditer(r"(?<![\d,])(1[6-8]\d\d) \(", YEARS)]
def year_of(phrase):
    """The year header of the Years paragraph under which `phrase` stands."""
    i = YEARS.find(phrase)
    check(i >= 0, f"phrase not in the Years paragraph: {phrase!r}")
    return [y for p, y in HEAD if p <= i][-1]
WD = {"Monday": 0, "Tuesday": 1, "Wednesday": 2, "Thursday": 3, "Friday": 4, "Saturday": 5, "Sunday": 6}
GL, LA, NA, BP, DB, CD, BU = TEAL, VIOLET, ORANGE, BLUE, PINK, YELLOW, GREEN
# a day event: ("day", date, label, colour, phrase that prints it, year header or None, weekday word, printed date with weekday)
# a bar event: ("bar", date from, date to, label, colour, phrase that prints it, year header or None)
EV = [
 ("bar", date(1687, 1, 1), date(1687, 12, 31), "1687: first edition of the Principia: 968 English feet a second (11.2)", NA,
  "1687 (the first edition: 968 English feet per second)", 1687),
 ("bar", date(1726, 1, 1), date(1726, 12, 31), "1726: third edition: 979, corrected to 1088 and 1142 (11.2)", NA,
  "1726 (the third edition: 979, corrected to 1088 and 1142)", 1726),
 ("bar", date(1738, 3, 13), date(1738, 3, 25), "Thu 13 to Tue 25 March 1738: the Académie's nights; 173 toises, 1038 pieds de roi (11.2)", NA,
  "Thursday 13 to Tuesday 25 March: 173 toises, 1038 pieds de roi per second", 1738),
 ("bar", date(1802, 8, 19), date(1802, 9, 17), "19 Aug to 17 Sep 1802 (fructidor an X): Biot's paper on sound (11.3)", BP,
  "fructidor an X, which is 19 August to 17 September 1802", 1802),
 ("day", date(1806, 9, 15), "Mon 15 Sep 1806: Gay-Lussac's paper on the two flasks is read (11.1)", GL,
  "Gay-Lussac's paper read on Monday 15 September", 1806, "Monday", "Monday 15 September"),
 ("day", date(1807, 8, 17), "Mon 17 Aug 1807: Poisson reads his memoir on sound (11.3)", BP,
  "Poisson reads his memoir on sound on Monday 17 August", 1807, "Monday", "Monday 17 August"),
 ("day", date(1811, 1, 7), "Mon 7 Jan 1811: the Institut sets the prize question on the gases (11.4)", DB,
  "the question that the Institut sets on Monday 7 January", 1811, "Monday", "Monday 7 January"),
 ("day", date(1812, 1, 20), "Mon 20 Jan 1812: Gay-Lussac reads his memoir (11.4)", GL,
  "Gay-Lussac's memoir read on Monday 20 January", 1812, "Monday", "Monday 20 January"),
 ("day", date(1812, 2, 3), "Mon 3 Feb 1812: the deposit that Delaroche and Bérard claim (11.4)", DB,
  "the deposit that Delaroche and Bérard claim on 3 February", 1812, "Monday", "Monday 3 February 1812"),
 ("bar", date(1812, 9, 1), date(1812, 9, 30), "Sep 1812: Clément and Desormes submit their memoir (11.6)", CD,
  "the memoir that Clément and Desormes submit in September", 1812),
 ("day", date(1813, 1, 31), "Sun 31 Jan 1813: the cahier with the memoir of Delaroche and Bérard (11.4)", DB,
  "the cahier dated Sunday 31 January with the memoir of Delaroche and Bérard", 1813, "Sunday", "Sunday 31 January"),
 ("day", date(1813, 12, 23), "Thu 23 Dec 1813: Delaroche dies (11.4)", DB,
  "died Thursday 23 December 1813", None, "Thursday", "Thursday 23 December 1813"),
 ("day", date(1816, 11, 25), "Mon 25 Nov 1816: Laplace's note on the pendulums and the speed of sound (11.5)", LA,
  "Laplace's notes of Monday 25 November and Monday 23 December", 1816, "Monday", "Monday 25 November"),
 ("day", date(1816, 12, 23), "Mon 23 Dec 1816: Laplace's theorem, with no proof (11.5)", LA,
  "Laplace's notes of Monday 25 November and Monday 23 December", 1816, "Monday", "Monday 23 December"),
 ("bar", date(1819, 11, 1), date(1819, 11, 30), "Nov 1819: Clément and Desormes are printed (11.6)", CD,
  "1819 (the print of Clément and Desormes in November)", 1819),
 ("day", date(1821, 9, 10), "Mon 10 Sep 1821: Laplace's memoir (11.7)", LA,
  "Laplace's memoir of Monday 10 September", 1821, "Monday", "Monday 10 September"),
 ("bar", date(1822, 6, 21), date(1822, 6, 22), "Fri 21 and Sat 22 June 1822: the cannon of the Bureau des longitudes (11.7)", BU,
  "the experiment of the Bureau des longitudes on Friday 21 and Saturday 22 June", 1822),
 ("day", date(1822, 11, 6), "Wed 6 Nov 1822: Berthollet dies (11.7)", BU,
  "died Wednesday 6 November 1822", None, "Wednesday", "Wednesday 6 November 1822"),
 ("bar", date(1823, 4, 1), date(1823, 4, 30), "Apr 1823: the sheet \"AVRIL 1823\" of the Mécanique céleste, with the derivation (11.8)", LA,
  "the sheet \"AVRIL 1823\"", 1823),
]
def ev_date(e):
    return e[1]
for e in EV:
    if e[0] == "bar":
        _, d0, d1, lab, col, ph, yh = e
        if yh is None:
            printed(ph)
        else:
            check(year_of(ph) == yh, f"{ph!r} is under {year_of(ph)} not {yh}")
    else:
        _, d0, lab, col, ph, yh, wd, ptxt = e
        check(d0.weekday() == WD[wd], f"weekday of {d0}: {wd}")
        printed(ptxt)
        if yh is None:
            printed(ph)
        else:
            check(year_of(ph) == yh, f"{ph!r} is under {year_of(ph)} not {yh}")
            check(d0.year == yh, f"{d0} is in {yh}")
check([ev_date(e) for e in EV] == sorted(ev_date(e) for e in EV), "events in date order")
check(date(1738, 3, 13).weekday() == 3 and date(1738, 3, 25).weekday() == 1, "13 and 25 March 1738: Thursday and Tuesday")
check(date(1822, 6, 21).weekday() == 4 and date(1822, 6, 22).weekday() == 5, "21 and 22 June 1822: Friday and Saturday")
check(date(1802, 8, 19) < date(1802, 9, 17), "fructidor an X")
printed("the sheet \"AVRIL 1823\" of the *Mécanique céleste*")
INT = (  # (from, to, days, phrase printed)
 (date(1738, 3, 13), date(1738, 3, 25), 12, "12 days apart"),
 (date(1806, 9, 15), date(1807, 8, 17), 336, "336 days after Gay-Lussac's reading"),
 (date(1811, 1, 7), date(1812, 1, 20), 378, "378 days after the question"),
 (date(1812, 1, 20), date(1812, 2, 3), 14, "14 days later"),
 (date(1813, 1, 31), date(1816, 11, 25), 1394, "1394 days after the cahier of 31 January 1813"),
 (date(1816, 11, 25), date(1816, 12, 23), 28, "28 days after the note"))
for a, b, n, ph in INT:
    check((b - a).days == n, f"{a} to {b}: {n} days")
    printed(ph)
# the x scale is piecewise: 1685 to 1745 on the left, a break, 1800 to 1824 on the right
def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / (366.0 if d.year % 4 == 0 else 365.0)
def X(y):
    return (y - 1685) / 60.0 * 0.30 if y < 1760 else 0.38 + (y - 1800) / 24.0 * 0.62
fig, ax = plt.subplots(figsize=(10.4, 8.6))
n = len(EV)
for i, e in enumerate(EV):
    y = n - i
    if e[0] == "bar":
        x0, x1, lab, col = X(yr(e[1])), X(yr(e[2]) + 1 / 365.0), e[3], e[4]
        if x1 - x0 < 0.006:
            x1 = x0 + 0.006
        ax.plot([x0, x1], [y, y], color=col, lw=8, solid_capstyle="butt", zorder=3)
    else:
        x0, lab, col = X(yr(e[1])), e[2], e[3]
        ax.plot(x0, y, "o", ms=7, color=col, mec=BG, mew=1.5, zorder=3)
    ax.plot([x0, x0], [0.4, y], color=GRID, lw=0.5, zorder=1)
    if x0 < 0.5:
        ax.text(x0 + 0.014, y, lab, va="center", fontsize=8.8, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
    else:
        ax.text(x0 - 0.014, y, lab, va="center", ha="right", fontsize=8.8, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
ax.axhline(0.4, color=GRID, lw=1.5)
for t in (1687, 1726, 1738):
    ax.plot([X(t), X(t)], [0.4, 0.25], color=GRID, lw=1)
    ax.text(X(t), 0.05, str(t), ha="center", va="top", fontsize=7.8, color=MUTED, rotation=90)
for t in range(1800, 1824):
    ax.plot([X(t), X(t)], [0.4, 0.25], color=GRID, lw=1)
    ax.text(X(t), 0.05, str(t), ha="center", va="top", fontsize=7.4, color=MUTED, rotation=90)
ax.text(0.345, 0.55, "//", ha="center", va="center", fontsize=11, color=MUTED, zorder=5, bbox=dict(fc=BG, ec="none", pad=0.5))
ax.text(0.345, -1.5,"(1745 to 1800 not drawn)", ha="center", va="top", fontsize=7.4, color=MUTED)
ax.set_xlim(-0.01, 1.02); ax.set_ylim(-2.2, n + 3.4); ax.axis("off")
LEG = [("Newton and the Académie", NA), ("Biot and Poisson", BP), ("Gay-Lussac", GL), ("Delaroche and Bérard", DB),
       ("Clément and Desormes", CD), ("Laplace", LA), ("the Bureau and Berthollet", BU)]
for k, (lab, col) in enumerate(LEG):
    xx, yy = (k % 4) * 0.255, n + 2.9 - (k // 4) * 1.0
    ax.plot(xx, yy, "o", ms=7, color=col, mec=BG)
    ax.text(xx + 0.014, yy, lab, va="center", fontsize=9, color=INK)
save(fig, "fig-timeline.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. speeds: the speeds that each rule or ratio gives, each against the observed speed to which the chapter compares it
# (result (11.374), the head of the chapter, section 11.7 and section 11.8). Units: metres per second.
printed("a difference of 54.76 metres per second, a ratio of 1.1939")
printed("is above the observation by 8.17 (printed) or 8.71 (computed)")
printed("below it by 7.5 (observed 340.4 against 332.9)")
printed("below by 5.2 (340.4 against 335.2)")
printed("below by 3.174 (340.889 against 337.715)")
printed("below by 8.92 (340.89 against 331.97)")
printed("In the order of size the gaps are 8.92, 8.71, 8.17, 7.5, 5.2, 3.174.")
printed("the first two use the speed of 1738 brought to 12.5 degrees by a factor that the print does not state")
printed("multiplies by the square root of 1,3748, adds 0.574, and finds 337.776, a gap of 3.1")
printed("337.2046 against 337,202, 337.776, 3.124")
# (row label, predicted speed, observed speed, printed gap, label of the ratio)
SP = [
 ("Newton's rule (11.2)", 282.42, 337.18, 54.76, "Newton"),
 ("Laplace 1816, ratio 3/2 (11.5): printed 345.35", 345.35, 337.18, 8.17, "3/2"),
 ("Laplace 1822, ratio 1,3748 (11.7)", 337.776, 340.9, 3.124, "1,3748"),
 ("Laplace's sheet, ratio 1,354 (11.8)", 332.9, 340.4, 7.5, "1,354"),
 ("Laplace's sheet, ratio 1,37244 (11.8)", 335.2, 340.4, 5.2, "1,37244"),
 ("Laplace's sheet, ratio 1,3748, with the hygrometric term (11.8)", 337.715, 340.889, 3.174, "1,3748"),
 ("Poisson 1823, ratio 1,3492 (11.8)", 331.97, 340.89, 8.92, "1,3492"),
]
for lab, pred, obs, gap, ratio in SP:
    near(abs(obs - pred), gap, 0.0006, f"gap of {lab}")
    for v in (pred, obs):
        s = f"{v:g}"
        check(s in CHAP or s.replace(".", ",") in CHAP, f"speed {s} not printed")
near(337.18 / 282.42, 1.1939, 0.00005, "1.1939")
near(345.892 - 337.18, 8.71, 0.005, "8.71 computed")
near(0.5424, 345.892 - 345.35, 0.0006, "0.5424")
printed("**345,35** printed against **345.892** computed (Laplace 1816; 0.5424)")
near(math.sqrt(1.5) * 282.42, 345.892, 0.0006, "282.42 times the square root of 3/2")
fig, ax = plt.subplots(figsize=(10.4, 4.9))
m = len(SP)
for k, (lab, pred, obs, gap, ratio) in enumerate(SP):
    y = m - k
    ax.plot([pred, obs], [y, y], color=GRID, lw=2.2, zorder=1)
    ax.plot(pred, y, "o", ms=9, color=TEAL if k else ORANGE, mec=BG, mew=1.2, zorder=3)
    ax.plot(obs, y, "D", ms=8, color=YELLOW, mec=BG, mew=1.2, zorder=3)
    lo, hi = (pred, obs) if pred < obs else (obs, pred)
    clo, chi = (INK, YELLOW) if pred < obs else (YELLOW, INK)
    ax.text(lo - 0.9, y, f"{lo:g}", ha="right", va="center", fontsize=8.8, color=clo)
    ax.text(hi + 0.9 if k != 1 else 347.4, y, f"{hi:g}" if k != 1 else "345.35 (computed 345.892)", ha="left", va="center", fontsize=8.8, color=chi)
    ax.text((pred + obs) / 2, y - 0.2, f"gap {gap:g}", ha="center", va="top", fontsize=8.6, color=MUTED)
ax.plot(345.892, m - 1, "o", ms=9, mfc=BG, mec=TEAL, mew=1.6, zorder=4)
ax.plot([345.35, 345.892], [m - 1, m - 1], color=GRID, lw=2.2, zorder=1)
ax.set_xlim(272, 366); ax.set_ylim(0.15, m + 1.15)
ax.set_xlabel("speed of sound, metres per second\n(dot: the speed that the rule or ratio gives; diamond: the observed speed it is compared with)", fontsize=8.8)
ax.set_yticks([m - k for k in range(m)]); ax.set_yticklabels([r[0] for r in SP], fontsize=8.8, color=INK)
ax.tick_params(axis="y", length=0); plain(ax); ax.spines["left"].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.5)
ax.set_xticks([x for x in range(280, 351, 10)])
ax.set_xlim(272, 366)
save(fig, "fig-speeds.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. ratios: the eight prints of a ratio of the specific heats k, or of a ratio that a speed needs, in the order of print.
printed("k=\\frac{1.36-1}{1.24-1}=\\frac{0.36}{0.24}=\\frac32")
near(0.36 / 0.24, 1.5, 1e-12, "3/2")
printed("1.425387"); printed("1,4254")
near((337.18 / 282.42) ** 2, 1.425387, 0.0000005, "k obs 1816")
printed("he prints 1,3748, 1,3750, 1,354, 1.5 and 1,4254")
printed("The extreme results of the four experiments differ from 1,3748 \"d'un cent trente-sixième de sa valeur\"")
printed("so the range is 1.3647 to 1.3849")
near(1.3748 - 1.3748 / 136, 1.3647, 0.00005, "low end of the range"); near(1.3748 + 1.3748 / 136, 1.3849, 0.00005, "high end of the range")
printed("\"égal à 1,3750\" on p. 97 and \"1,3748\" on pp. 126 to 127")
printed("1.37245"); printed("1,37244")
near(16.3644 / (16.3644 - 4.4409), 1.37245, 0.000005, "one experiment of Gay-Lussac and Welter")
printed("\\frac{13.81}{13.81-3.611}=\\frac{13.81}{10.199}=1.35405")
near(13.81 / (13.81 - 3.611), 1.35405, 0.000005, "Laplace's quotient")
P0, D1, D2 = 766.5, 13.81, 3.611
P1, P2 = P0 - D1, P0 - D2
KP = 1 + D2 * (P0 - D1) / ((P2 - P1) * P2)
printed("1.34932"); printed("1,3492")
near(KP, 1.34932, 0.00001, "Poisson's finite form")
printed("$\\bigl((340.889-0.571)/287.538\\bigr)^2=1.4008$")
KCLOSE = ((340.889 - 0.571) / 287.538) ** 2
near(KCLOSE, 1.4008, 0.00005, "the ratio that closes the gap")
# (label of the print, value, text printed with the dot, colour, the three lines under the dot)
RT = [
 (1.5, "1.5", TEAL, "1816, Laplace\npressures of\nDelaroche, Bérard\n(11.5)"),
 (1.4254, "1,4254", PINK, "1816, Laplace\nneeded by the\nobserved 337.18\n(11.5)"),
 (1.3748, "1,3748", TEAL, "1822, Laplace\nmean of four,\nGay-Lussac, Welter\n(11.7)"),
 (1.3750, "1,3750", TEAL, "1823, Laplace\np. 97, Gay-Lussac,\nWelter\n(11.8)"),
 (1.3748, "1,3748", TEAL, "1823, Laplace\npp. 126 to 127,\nGay-Lussac, Welter\n(11.8)"),
 (1.37244, "1,37244", TEAL, "1823, Laplace\none experiment,\nGay-Lussac, Welter\n(11.8)"),
 (1.354, "1,354", TEAL, "1823, Laplace\nClément and\nDesormes\n(11.8)"),
 (1.3492, "1,3492", ORANGE, "1823, Poisson\nClément and\nDesormes, finite\nform (11.8)"),
]
fig, ax = plt.subplots(figsize=(11.4, 5.2))
ax.axhline(KCLOSE, color=YELLOW, lw=1.0, ls=(0, (5, 3)), zorder=1)
ax.text(7.45, KCLOSE + 0.0035, "1.4008: the ratio that closes the gap of 3.174 (11.8), computed by this book", ha="right", va="bottom", fontsize=8.6, color=YELLOW)
ax.plot([2, 2], [1.3647, 1.3849], color=TEAL, lw=1.4, zorder=2)
for cap in (1.3647, 1.3849):
    ax.plot([1.93, 2.07], [cap, cap], color=TEAL, lw=1.4, zorder=2)
ax.text(2.09, 1.3849, "range\n1.3647 to 1.3849", fontsize=7.6, color=MUTED, va="bottom", linespacing=1.15)
for k, (v, txt, col, tick) in enumerate(RT):
    ax.plot(k, v, "o", ms=9, color=col, mec=BG, mew=1.2, zorder=3)
    if k == 2:
        ax.text(k - 0.1, v, txt, ha="right", va="center", fontsize=9.4, color=INK)
    else:
        ax.text(k, v + 0.006, txt, ha="center", va="bottom", fontsize=9.4, color=INK)
ax.plot([0, 1, 2, 4, 7], [1.5, 1.4254, 1.3748, 1.3748, 1.3492], color=GRID, lw=0.9, zorder=1)
ax.set_xticks(range(len(RT))); ax.set_xticklabels([r[3] for r in RT], fontsize=7.4, color=MUTED, linespacing=1.25)
ax.tick_params(axis="x", length=0)
ax.set_ylabel("ratio of the specific heats (or the ratio that a speed needs)", fontsize=9)
ax.set_xlim(-0.6, 7.6); ax.set_ylim(1.33, 1.525); ax.grid(axis="y", color=GRID, lw=0.5); plain(ax)
save(fig, "fig-ratios.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. pressures: the experiment of Clement and Desormes (section 11.6): the pressures in the flask in millimetres of mercury and
# the volumes in litres, as printed and as computed from V = 28.40 litres.
V = 28.40
for s in ("$P_0=766.5$ mm of mercury, $\\Delta_1=13.81$ mm and $\\Delta_2=3.611$ mm", "$V=28.40$ L",
          "| $P_1=766.5-13.81$ | 752.69 | 752,69 (p. 331) | none, equal | equal |",
          "| $V_1=V\\,P_1/P_0$, volume of the air left, at the atmospheric pressure | 27.8883 | 27,888 and, in the next line, 27,880 | 27.8832 to 27.8934 | 27.888 HD; 27.880 none |",
          "| $v_1=V-V_1$, the vacuum made | 0.5117 | 0,52 | 0.5114 to 0.5120 | U |",
          "| $P_2=766.5-3.611$ | 762.889 | 762,88 (p. 332) | 762.8385 to 762.9395 | UD |",
          "| $V_2=V\\,P_2/P_0$ | 28.2662 | 28,26 | 28.2612 to 28.2712 | U |",
          "| $v=V_2-V_1=V(\\Delta_1-\\Delta_2)/P_0$, the air that entered | 0.3779 | 0,377 | 0.3776 to 0.3782 | U |"):
    printed(s)
printed("the pressure in the flask falls from $P_0=766.5$ mm, the pressure at the closing, to $P_2=762.889$ mm")
V1, V2 = V * P1 / P0, V * P2 / P0
near(P1, 752.69, 0.0001, "P1"); near(P2, 762.889, 0.0001, "P2"); near(V1, 27.8883, 0.00005, "V1"); near(V2, 28.2662, 0.00005, "V2")
near(V - V1, 0.5117, 0.00005, "v1"); near(V2 - V1, 0.3779, 0.00005, "v"); near(V * (D1 - D2) / P0, 0.3779, 0.00005, "v by the second form")
fig, (axl, axr) = plt.subplots(1, 2, figsize=(11.4, 4.6), gridspec_kw={"width_ratios": [1.1, 1], "wspace": 0.9})
stages = [("pumped down\n$P_1$", P1, ORANGE), ("opened and closed:\nthe barometer\n$P_0$", P0, TEAL), ("cooled to the\nroom: $P_2$", P2, PINK)]
axl.plot([0, 1, 2], [P1, P0, P2], color=GRID, lw=1.2, zorder=1)
for k, (lab, p, col) in enumerate(stages):
    axl.plot(k, p, "o", ms=10, color=col, mec=BG, mew=1.2, zorder=3)
axl.text(0, P1 - 1.7, "752.69\n= 766.5 $-$ 13.81", ha="center", va="top", fontsize=9, color=INK)
axl.text(1, P0 + 1.0, "766.5", ha="center", va="bottom", fontsize=9.4, color=INK)
axl.text(2, P2 - 1.7, "762.889\n= 766.5 $-$ 3.611", ha="center", va="top", fontsize=9, color=INK)
axl.axhline(P0, color=TEAL, lw=0.8, ls=(0, (4, 3)), zorder=0)
axl.set_xticks([0, 1, 2]); axl.set_xticklabels([s[0] for s in stages], fontsize=8.8, color=MUTED)
axl.set_xlim(-0.5, 2.5); axl.set_ylim(745, 772)
axl.set_ylabel("pressure in the flask, mm of mercury", fontsize=9.5); axl.grid(axis="y", color=GRID, lw=0.5); plain(axl)
axl.set_title("pressures (11.260 to 11.261)", fontsize=9.6, color=MUTED)
names = ["$V_1$: air left at $P_0$", "$V_2$: air at $P_0$ after cooling", "$V$: the flask"]
vals = [V1, V2, V]
axr.barh([2, 1, 0], vals, color=[ORANGE, PINK, GRID], height=0.5, zorder=2)
for yv, (nm, vv) in zip([2, 1, 0], zip(names, vals)):
    axr.text(27.52, yv, f"{vv:.4f}" if vv != V else "28.40", ha="left", va="center", fontsize=9.2, color=BG if vv != V else INK, zorder=4)
axr.set_yticks([2, 1, 0]); axr.set_yticklabels(names, fontsize=8.8, color=INK)
axr.tick_params(axis="y", length=0)
axr.annotate("", xy=(V2, 1.55), xytext=(V1, 1.55), arrowprops=dict(arrowstyle="<->", color=YELLOW, lw=1.1))
axr.text((V1 + V2) / 2, 1.62, "0.3779 entered", ha="center", va="bottom", fontsize=8.6, color=YELLOW)
axr.set_xlim(27.5, 28.5); axr.set_ylim(-0.6, 2.9)
axr.set_xlabel("volume, litres (V = 28.40)", fontsize=9.5); plain(axr); axr.grid(axis="x", color=GRID, lw=0.5)
axr.set_title("volumes at the pressure $P_0$ (11.261)", fontsize=9.6, color=MUTED)
save(fig, "fig-pressures.svg")
print(f"PASS: {N_ASSERT} assertions; drawn figures written to {OUT}")
