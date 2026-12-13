"""Make the drawn figures of chapter 14 as SVG files in ch14/fig/fig-*.svg (dark page palette, as code/ch13/figures.py).
Usage: python -X utf8 code/ch14/figures.py      (PREVIEW=<folder> also writes PNG copies for a visual check)
Five figures: the timeline 1836 to 1878; the five series of the coefficient of expansion of air with the numbers of the other authors;
the pressure of saturated steam (the data of the formulas (E), (D), (F), (H) and the curve of (H)); the specific heat of air in every
print that section 14.8 meets; and the specific heats of fourteen gases per unit weight and per unit volume (1862).
Every number drawn here is a number printed in ch14/chapter14.md (the string CHAP below is its text without the comments and without the
figure blocks). The curve of formula (H) is computed here from the constants that the chapter prints, and is asserted against the five
values that the chapter prints for it. The printed string of each number is asserted to stand in the chapter (function `printed`: a
whole phrase or a whole table row, not a bare number). The data are typed here from the printed tables; none comes from a file outside
the chapter text. The figures say in their captions that they are drawn by this book (see ch14/FIGURES.md).
"""
import math, os, pathlib, re
from datetime import date
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch14" / "fig"
OUT.mkdir(exist_ok=True)
_t = (ROOT / "ch14" / "chapter14.md").read_text(encoding="utf-8").replace("\r\n", "\n")
_t = re.sub(r"<figure id=.*?</figure>", "", _t, flags=re.S)
CHAP = re.sub(r"<!--.*?-->", "", _t, flags=re.S)
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK, BLUE, YELLOW = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6", "#60a5fa", "#fbbf24"
MINUS = "−"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch14"})   # fixed ids: a rerun with no change rewrites no byte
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
def num(s):
    """A printed number: decimal comma or point, minus sign or hyphen, spaces as thousands marks."""
    return float(s.replace(MINUS, "-").replace(",", ".").replace("+", "").replace(" ", ""))
def save(fig, name):
    fig.savefig(OUT / name, format="svg", bbox_inches="tight", facecolor=BG, metadata={"Date": None})
    if os.environ.get("PREVIEW"):
        fig.savefig(pathlib.Path(os.environ["PREVIEW"]) / name.replace(".svg", ".png"), dpi=80, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
from matplotlib.ticker import FuncFormatter
CF = FuncFormatter(lambda v, pos: f"{v:g}".replace(".", ","))   # the decimal comma of the prints
def plain(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)

# ---------------------------------------------------------------------------------------------------------
# Fig. timeline: dated events 1836 to 1878. Each dated event carries the string that must stand in the chapter with its weekday
# (the date as printed, with the weekday word). A year-only event is drawn as a bar over the year.
RO, WK, MA, TH, OT = TEAL, ORANGE, VIOLET, PINK, BLUE   # Regnault's office and life, his papers and tomes, Magnus, Thomson, other persons
WD = {"Monday": 0, "Tuesday": 1, "Wednesday": 2, "Thursday": 3, "Friday": 4, "Saturday": 5, "Sunday": 6}
EV = [  # (date, label, colour, date text as printed, weekday word)   or ("bar", start, end, label, colour, printed phrase)
 ("bar", date(1836, 1, 1), date(1836, 12, 31), "1836: répétiteur at the chair of Gay-Lussac, by recollections of 1881 and 1896 (§14.1)", RO,
  "In 1836, by Dumas and Lapparent, Regnault was a répétiteur attached to Gay-Lussac's chair of chemistry"),
 (date(1840, 7, 6), "Mon 6 Jul 1840: the vote of the Académie for Regnault, 45 of 50 (§14.1)", RO, "Monday 6 July 1840", "Monday"),
 (date(1840, 12, 11), "Fri 11 Dec 1840: the decision on the chair of Gay-Lussac (§14.1)", RO, "Friday 11 December 1840", "Friday"),
 (date(1841, 4, 12), "Mon 12 Apr 1841: the remark on a note of Pambour; no number printed (§14.2)", WK, "Monday 12 April 1841", "Monday"),
 (date(1841, 11, 25), "Thu 25 Nov 1841: Magnus reads his paper in Berlin; air 0,366508 (§14.2)", MA, "Thursday 25 November 1841", "Thursday"),
 (date(1841, 12, 13), "Mon 13 Dec 1841: Regnault's note; air about 0,3665 (§14.2)", WK, "Monday 13 December 1841", "Monday"),
 (date(1844, 4, 1), "Mon 1 Apr 1844: the first steam results; a printed memoir of Magnus has come (§14.4)", MA, "Monday 1 April 1844", "Monday"),
 (date(1845, 3, 3), "Mon 3 Mar 1845: Thomson, by his letter, is introduced to Regnault (§14.4)", TH, "Monday 3 March 1845", "Monday"),
 (date(1845, 5, 7), "Wed 7 May 1845: the day that Thomson states he will leave (§14.4)", TH, "Wednesday 7 May 1845", "Wednesday"),
 (date(1845, 12, 15), "Mon 15 Dec 1845: memoirs 8, 9 and 10 are read (§14.5, §14.6)", WK, "Monday 15 December 1845", "Monday"),
 ("bar", date(1847, 1, 1), date(1847, 12, 31), "1847: tome 1 of the Relation des expériences", WK,
  "the three tomes of the *Relation des expériences* of 1847, 1862 and 1870"),
 (date(1850, 5, 9), "Thu 9 May 1850: Gay-Lussac dies (§14.1)", OT, "Thursday 9 May 1850", "Thursday"),
 (date(1853, 4, 18), "Mon 18 Apr 1853: the note on the specific heats of elastic fluids (§14.8)", WK, "Monday 18 April 1853", "Monday"),
 (date(1856, 9, 1), "Mon 1 Sep 1856: Biot presents a copy of the memoir in his name (§14.8)", WK, "Monday 1 September 1856", "Monday"),
 (date(1858, 3, 22), "Mon 22 Mar 1858: Clapeyron is elected to the Académie (§14.1)", OT, "Monday 22 March 1858", "Monday"),
 (date(1858, 4, 19), "Mon 19 Apr 1858: Laboulaye's note; Regnault is a commissioner (§14.1)", OT, "Monday 19 April 1858", "Monday"),
 ("bar", date(1862, 1, 1), date(1862, 12, 31), "1862: tome 2 (the specific heat of air; the Introduction)", WK,
  "the three tomes of the *Relation des expériences* of 1847, 1862 and 1870"),
 (date(1864, 1, 28), "Thu 28 Jan 1864: Clapeyron dies (§14.1)", OT, "Thursday 28 January 1864", "Thursday"),
 ("bar", date(1870, 1, 1), date(1870, 12, 31), "1870: tome 3 (the speed of sound; 436,08 kg m) (§14.9)", WK,
  "the three tomes of the *Relation des expériences* of 1847, 1862 and 1870"),
 (date(1871, 1, 19), "Thu 19 Jan 1871: Henri Regnault is killed at Buzenval (§14.10)", RO, "Thursday 19 January 1871", "Thursday"),
 (date(1878, 1, 19), "Sat 19 Jan 1878: Regnault dies (§14.10)", RO, "Saturday 19 January 1878", "Saturday"),
 (date(1878, 1, 22), "Tue 22 Jan 1878: the funeral (§14.10)", RO, "Tuesday 22 January 1878", "Tuesday"),
 (date(1878, 11, 30), "Sat 30 Nov 1878: the letter of Hippolyte Carnot, chapter 13 (§14.1)", OT, "Saturday 30 November 1878", "Saturday"),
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
# the 14 026 days, the 158 and 122 days, 227 and 18, 840, 623, 2681, 1232, 2557, 3 and 65 days, each as printed
INT = (  # (from, to, days, phrase printed)
 (date(1840, 7, 6), date(1840, 12, 11), 158, "158 days after the vote of the Académie on 6 July and 122 days before"),
 (date(1840, 12, 11), date(1841, 4, 12), 122, "158 days after the vote of the Académie on 6 July and 122 days before"),
 (date(1841, 4, 12), date(1841, 11, 25), 227, "From Monday 12 April 1841 to Thursday 25 November 1841: 227 days. From 25 November to Monday 13 December 1841: 18 days."),
 (date(1841, 11, 25), date(1841, 12, 13), 18, "From Monday 12 April 1841 to Thursday 25 November 1841: 227 days. From 25 November to Monday 13 December 1841: 18 days."),
 (date(1841, 12, 13), date(1844, 4, 1), 840, "to Monday 1 April 1844 are 840 days, which is 120 weeks"),
 (date(1844, 4, 1), date(1845, 12, 15), 623, "From Monday 1 April 1844 to Monday 15 December 1845, the sitting of the next section, are 623 days"),
 (date(1845, 12, 15), date(1853, 4, 18), 2681, "2681 days after Monday 15 December 1845"),
 (date(1853, 4, 18), date(1856, 9, 1), 1232, "From 18 April 1853 to Monday 1 September 1856: 1232 days"),
 (date(1871, 1, 19), date(1878, 1, 19), 2557, "From Thursday 19 January 1871 to Saturday 19 January 1878 there are 2557 days"),
 (date(1878, 1, 19), date(1878, 1, 22), 3, "to Tuesday 22 January, the funeral, 3 days"),
 (date(1845, 3, 3), date(1845, 5, 7), 65, "from 3 March to 7 May are 65 days"),
 (date(1840, 7, 6), date(1878, 11, 30), 14026, "14 026 days, that is 38 years 4 months and 24 days"))
for a, b, n, ph in INT:
    check((b - a).days == n, f"{a} to {b}: {n} days")
    printed(ph)
def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / (366.0 if d.year % 4 == 0 else 365.0)
fig, ax = plt.subplots(figsize=(10.6, 9.6))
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
    if x0 < 1852:
        ax.text(x0 + 0.7, y, lab, va="center", fontsize=8.6, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
    else:
        ax.text(x0 - 0.7, y, lab, va="center", ha="right", fontsize=8.6, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
ax.axhline(0.4, color=GRID, lw=1.5)
for t in range(1830, 1881, 10):
    ax.text(t, 0.05, str(t), ha="center", va="top", fontsize=8.5, color=MUTED)
    ax.plot([t, t], [0.4, 0.2], color=GRID, lw=1)
ax.set_xlim(1826, 1882); ax.set_ylim(-0.6, n + 2.2); ax.axis("off")
for k, (lab, col) in enumerate([("Regnault: office and life", RO), ("Regnault: papers and tomes", WK), ("Magnus", MA), ("Thomson", TH), ("other persons", OT)]):
    xx = [1828, 1840, 1853, 1862, 1870][k]
    ax.plot(xx, n + 1.5, "o", ms=7, color=col, mec=BG)
    ax.text(xx + 0.9, n + 1.5, lab, va="center", fontsize=9, color=INK)
save(fig, "fig-timeline.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. air: the five series of the memoir 1 (14.26), as 100 alpha = R100 - 1, with the numbers of the other authors.
printed("\\bar R_1=1{,}36623,\\ \\bar R_2=1{,}36633,\\ \\bar R_3=1{,}36679,\\ \\bar R_4=1{,}36650,\\ \\bar R_5=1{,}36706")
printed("(on $100\\alpha$: 0,36623, 0,36633, 0,36679, 0,36650)")
printed("The table of 14 experiments prints $R_{100}$ from 1,36549 to 1,36689.")
printed("The three printed means are 1,36688, 1,36636 and 1,36715")
printed("The period means are 1,36655 and 1,36645")
printed("Four determinations give 1,36693, 1,36698, 1,36714 and 1,36718.")
printed("With $x=100\\alpha$: Gay-Lussac 0,375, Rudberg 0,3646, Regnault 0,3665")
printed("prints for air the mean 0,366508")
printed("Moyenne = 0,36457")
printed("\\alpha_V=0{,}003665,\\qquad \\alpha_p=0{,}003670")
printed("the number 0,366666")
S = [  # (label, mean R100 as printed, (low, high) of the values the page prints for the series, or None)
 ("series 1: air sealed hot, tip broken under mercury; 14 values", 1.36623, (1.36549, 1.36689)),
 ("series 2: nearly constant volume, glass balloons; 18 values", 1.36633, None),
 ("series 3: second apparatus of Rudberg; three group means", 1.36679, (1.36636, 1.36715)),
 ("series 4: balloon and siphon; two period means", 1.36650, (1.36645, 1.36655)),
 ("series 5: free expansion at about 755 mm; four values", 1.36706, (1.36693, 1.36718)),
]
near(sum(s[1] for s in S[:4]) / 4, 1.3664625, 1e-9, "mean of the first four printed means")   # printed in (14.27)
printed("the mean of the first four is 1,3664625")
for lab, m, rg in S:
    if rg:
        check(rg[0] <= m <= rg[1], f"the mean lies in the printed range: {lab}")
REF = [("Gay-Lussac 1802", 0.375, ORANGE), ("Rudberg, first paper, mean of nine", 0.3646, BLUE), ("Rudberg, second paper, printed mean", 0.36457, BLUE),
       ("Magnus 1841, air", 0.366508, VIOLET), ("Babinet's fraction 11/30 (0,366666)", 11 / 30, MUTED)]
comma = FuncFormatter(lambda v, pos: f"{v:.4f}".replace(".", ","))
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.2, 5.2), gridspec_kw={"width_ratios": [1, 1.5]})
for k, (lab, v, col) in enumerate(REF):
    ax.plot(v, 6 - k, "D", ms=8, color=col, zorder=4)
    txt = lab if v == 11 / 30 else f"{lab}: {str(round(v, 6)).replace('.', ',')}"
    ax.text(v - 0.0006 if v > 0.37 else v + 0.0006, 6 - k, txt, va="center", ha="right" if v > 0.37 else "left", fontsize=8.2, color=INK)
ax.plot([S[0][1] - 1, S[-1][1] - 1], [0.3, 0.3], color=TEAL, lw=7, solid_capstyle="butt", zorder=3)
ax.text(0.3668, 0.85, "Regnault: the five means", va="center", fontsize=8.2, color=TEAL)
ax.set_xlim(0.3630, 0.3790); ax.set_ylim(-0.3, 6.6); ax.set_yticks([]); ax.xaxis.set_major_formatter(comma)
ax.set_xlabel("$100\\alpha$ (the print's number; $R_{100}-1$)", fontsize=9.5); ax.grid(axis="x", color=GRID, lw=0.5)
for s_ in ("top", "right", "left"):
    ax.spines[s_].set_visible(False)
for i, (lab, m, rg) in enumerate(S):
    y = 7.5 - i * 1.2
    if rg:
        bx.plot([rg[0] - 1, rg[1] - 1], [y, y], color=TEAL, lw=7, alpha=0.45, solid_capstyle="butt", zorder=2)
    bx.plot(m - 1, y, "o", ms=9, color=ORANGE, zorder=4)
    bx.text(0.36445, y + 0.42, f"{lab}: mean {str(round(m - 1, 5)).replace('.', ',')}", va="center", fontsize=8.2, color=INK)
bx.axvline(0.3665, color=YELLOW, lw=1.3, ls="--"); bx.axvline(0.3670, color=PINK, lw=1.3, ls="--")
bx.text(0.36652, 0.45, "0,3665 adopted\n(constant volume)", color=YELLOW, fontsize=8.2, ha="left", va="center")
bx.text(0.36702, 0.45, "0,3670 adopted\n(free expansion)", color=PINK, fontsize=8.2, ha="left", va="center")
bx.plot(0.366508, 1.55, "D", ms=7, color=VIOLET, zorder=4); bx.text(0.36656, 1.55, "Magnus 0,366508", va="center", fontsize=8.2, color=VIOLET)
bx.plot(0.3646, 1.55, "D", ms=7, color=BLUE, zorder=4); bx.text(0.36465, 1.55, "Rudberg 0,3646", va="center", fontsize=8.2, color=BLUE)
bx.set_xlim(0.3644, 0.3676); bx.set_ylim(-0.2, 8.4); bx.set_yticks([]); bx.xaxis.set_major_formatter(comma)
bx.set_xlabel("$100\\alpha$, enlarged", fontsize=9.5); bx.grid(axis="x", color=GRID, lw=0.5)
for s_ in ("top", "right", "left"):
    bx.spines[s_].set_visible(False)
fig.tight_layout()
save(fig, "fig-air.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. steam: the pressure F of saturated steam, in mm of mercury, against the temperature (14.285) to (14.289).
printed("$t=0,25,50,75,100$ degrees and $F=4{,}60;\\ 23{,}55;\\ 91{,}98;\\ 288{,}50;\\ 760{,}00$ mm")
printed("$t=-32,-16,0$ with $F=0{,}32;\\ 1{,}29;\\ 4{,}60$ mm")
printed("$T=-20,40,100,160,220$ degrees with $F=0{,}91;\\ 54{,}91;\\ 760{,}00;\\ 4651{,}60;\\ 17\\,390{,}0$ mm")
printed("$T=100,130,160,190,220$ and $F=760{,}0;\\ 2030{,}0;\\ 4651{,}6;\\ 9426{,}0;\\ 17\\,390{,}0$ mm")
printed("$\\log\\alpha_1=\\bar1{,}994\\,049\\,292$, $\\log\\beta_1=\\bar1{,}998\\,343\\,862$, $\\log b=0{,}139\\,774\\,3$, $\\log c=0{,}692\\,435\\,1$, $a=6{,}264\\,034\\,8$")
printed("$\\log F=a-b\\alpha_1^{\\,x}-c\\beta_1^{\\,x}$ (H), $x=T+20$")
printed("0,910; 54,910; 760,001; 4651,615 and 17 390,368 mm")
printed("the table's 20 926,40")
printed("(18 746,07)"); printed("(19 097,04)")
E_T, E_F = [-32, -16, 0], [0.32, 1.29, 4.60]
D_T, D_F = [0, 25, 50, 75, 100], [4.60, 23.55, 91.98, 288.50, 760.00]
H_T, H_F = [-20, 40, 100, 160, 220], [0.91, 54.91, 760.00, 4651.60, 17390.0]
F_T, F_F = [100, 130, 160, 190, 220], [760.0, 2030.0, 4651.6, 9426.0, 17390.0]
T_T, T_F = [100, 224, 225, 230], [760.000, 18746.07, 19097.04, 20926.40]   # rows of the table that the chapter prints
LA, LB = -1 + 0.994049292, -1 + 0.998343862
LBc, LCc, AA = 0.1397743, 0.6924351, 6.2640348
def FH(T):
    x = T + 20.0
    return 10 ** (AA - 10 ** LBc * 10 ** (LA * x) - 10 ** LCc * 10 ** (LB * x))
for T, v in zip((-20, 40, 100, 160, 220), (0.910, 54.910, 760.001, 4651.615, 17390.368)):
    near(FH(T), v, max(0.0006, v * 1.5e-7), f"formula (H) at {T}")   # the five values that the chapter prints
near(FH(230), 20926.37, 0.01, "formula (H) at 230: 20 926,37 (printed '20 926,37/760 = 27,5347')")
printed("20 926,37/760 = 27,5347")
Tc = [-32 + 0.5 * i for i in range(0, 525)]
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 4.9))
for a in (ax, bx):
    a.plot(Tc, [FH(t) for t in Tc], "-", color=INK, lw=1.2, alpha=0.9, label="formula (H), from the constants of p. 606")
    a.plot(E_T, E_F, "s", ms=7, color=TEAL, label="(E): three values, $-32$ to 0")
    a.plot(D_T, D_F, "o", ms=7, mfc="none", mec=ORANGE, mew=1.6, label="(D): five values, 0 to 100")
    a.plot(H_T, H_F, "^", ms=7, color=VIOLET, label="(H): five values")
    a.plot(F_T[1:4:2], F_F[1:4:2], "v", ms=6, color=PINK, label="(F): values at 130 and 190")
    a.plot(T_T[1:], T_F[1:], "D", ms=6, color=YELLOW, label="table rows at 224, 225 and 230")
    a.set_xlabel("temperature on the air thermometer, degrees", fontsize=9.5); a.grid(color=GRID, lw=0.5); plain(a)
ax.set_ylabel("elastic force $F$ of saturated steam, mm of mercury", fontsize=9.5); ax.set_xlim(-40, 240); ax.set_ylim(-500, 22000)
bx.set_yscale("log"); bx.set_xlim(-40, 240); bx.set_ylim(0.2, 40000); bx.set_ylabel("$F$ on a logarithmic scale, mm of mercury", fontsize=9.5)
bx.plot([0, 100], [4.60, 760.00], "--", color=MUTED, lw=1.0)   # a straight line on this scale joins the data at 0 and 100
bx.text(52, 7.2, "straight line through the data\nat 0 and 100", fontsize=8.2, color=MUTED, ha="left")
ax.legend(loc="upper left", fontsize=8.2, frameon=False)
fig.tight_layout()
save(fig, "fig-steam.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. cpair: the specific heat of air in every print that 14.8 meets.
printed("entre " + MINUS + "30° et +10°, 0,2377; entre +10 et 100, 0,2379; entre +100 et 225, 0,2376")
printed("The summary printed on p. 108 repeats, for air, 0,23771, 0,23741 and 0,23751.")
printed("La moyenne de tous ces résultats est 0,2375")
printed("The smallest value is 0,23536 (experiment 3) and the largest is 0,23891 (experiment 19)")
printed("0,2300, 0,2267, 0,2325, dont la moyenne est 0,2296")
printed("The value used in tome 3 is 0,2377")
printed("0,2669 \"admis par Delaroche et Bérard\"")
printed("0,23779; 0,23719; 0,23697; 0,23889, mean 0,23771")
J3 = (0.2300, 0.2267, 0.2325)
near(sum(J3) / 3, 0.22973, 5e-6, "mean of Joule's three")
printed("The mean of the three is $0{,}22973$")
R53 = (("−30 to +10", 0.2377), ("+10 to 100", 0.2379), ("+100 to 225", 0.2376))
near(sum(v for _, v in R53) / 3, 0.23773, 5e-6, "mean of the three prints of 1853")
printed("their mean is 0,23773")
R62 = (("−30 to +10", 0.23771), ("0 to 100", 0.23741), ("0 to 200", 0.23751))
def cm(v, k=5):
    return f"{v:.{k}f}".rstrip("0").replace(".", ",") if k else str(v).replace(".", ",")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 4.6), gridspec_kw={"width_ratios": [1, 1.25]})
for v in J3:
    ax.plot(v, 4, "o", ms=8, color=PINK, zorder=4)
ax.plot(0.2296, 4, "|", ms=20, mew=2.2, color=PINK); ax.text(0.2296, 4.35, "printed mean 0,2296", ha="center", fontsize=8.4, color=PINK)
ax.plot(0.2669, 3, "o", ms=9, color=BLUE); ax.text(0.2669, 3.35, "Delaroche and Bérard 0,2669", ha="right", fontsize=8.4, color=BLUE)
for _, v in R53:
    ax.plot(v, 2, "o", ms=8, color=ORANGE, zorder=4)
for _, v in R62:
    ax.plot(v, 1, "o", ms=8, color=TEAL, zorder=4)
ax.plot(0.2377, 0, "o", ms=8, color=VIOLET)
ax.set_yticks([4, 3, 2, 1, 0]); ax.set_yticklabels(["Joule: three series", "Delaroche and Bérard", "Regnault 1853: three ranges", "Regnault 1862: three prints", "Regnault 1870"], fontsize=8.8)
ax.set_xlim(0.224, 0.272); ax.set_ylim(-0.7, 4.9); ax.grid(axis="x", color=GRID, lw=0.5); plain(ax)
ax.set_xlabel("specific heat of air, units of heat per kg per degree", fontsize=9.3); ax.xaxis.set_major_formatter(CF)
rows = [(4, VIOLET, "1870, tome 3: 0,2377", [0.2377]),
        (3, ORANGE, "1853, note: " + "; ".join(f"{cm(v, 4)} ({lab})" for lab, v in R53), [v for _, v in R53]),
        (2, TEAL, "1862, memoir: " + "; ".join(f"{cm(v)} ({lab})" for lab, v in R62), [v for _, v in R62])]
for y, col, txt, vals in rows:
    for v in vals:
        bx.plot(v, y, "o", ms=8, color=col, zorder=4)
    bx.text(0.2352, y + 0.33, txt, fontsize=8.2, va="center", color=INK)
bx.axvspan(0.23536, 0.23891, ymin=0.10, ymax=0.22, color=TEAL, alpha=0.25, lw=0)
bx.plot(0.2375, 1.0, "D", ms=9, color=TEAL, zorder=5)
bx.text(0.2352, 1.55, "1862, table III: mean of the 33 experiments 0,2375;\nband: smallest 0,23536 and largest 0,23891", fontsize=8.2, va="center", color=INK)
bx.set_xlim(0.2352, 0.2398); bx.set_ylim(0.4, 4.9); bx.set_yticks([]); bx.grid(axis="x", color=GRID, lw=0.5)
for s in ("top", "right", "left"):
    bx.spines[s].set_visible(False)
bx.set_xlabel("enlarged", fontsize=9.3); bx.xaxis.set_major_formatter(CF)
fig.tight_layout()
save(fig, "fig-cpair.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. gases: the specific heats of fourteen gases, 1862, per unit weight and per unit volume (14.427).
G = [  # (gas, weight value, density, product d c_p as printed, printed volume value, printed row)
 ("oxygen", "0,21751", "1,1056", "0,24048", "0,24049", "| oxygen | 0,21751 | 1,1056 | 0,24048 | 0,24049 | +0,00001 |"),
 ("nitrogen", "0,24380", "0,9713", "0,23680", "0,23680", "| nitrogen | 0,24380 | 0,9713 | 0,23680 | 0,23680 | 0,00000 |"),
 ("hydrogen", "3,40900", "0,0692", "0,23590", "0,23590", "| hydrogen | 3,40900 | 0,0692 | 0,23590 | 0,23590 | 0,00000 |"),
 ("chlorine", "0,12099", "2,4502", "0,29645", "0,29645", "| chlorine | 0,12099 | 2,4502 | 0,29645 | 0,29645 | 0,00000 |"),
 ("bromine", "0,05552", "5,4772", "0,30409", "0,30400", "| bromine | 0,05552 | 5,4772 | 0,30409 | 0,30400 | " + MINUS + "0,00009 |"),
 ("nitric oxide", "0,2317", "1,0384", "0,24060", "0,2406", "| nitric oxide | 0,2317 | 1,0384 | 0,24060 | 0,2406 | 0,00000 |"),
 ("carbon monoxide", "0,2450", "0,9673", "0,23699", "0,2370", "| carbon monoxide | 0,2450 | 0,9673 | 0,23699 | 0,2370 | +0,00001 |"),
 ("hydrochloric acid", "0,1852", "1,2596", "0,23328", "0,2333", "| hydrochloric acid | 0,1852 | 1,2596 | 0,23328 | 0,2333 | +0,00002 |"),
 ("carbon dioxide", "0,2169", "1,5201", "0,32971", "0,3307", "| carbon dioxide | 0,2169 | 1,5201 | 0,32971 | 0,3307 | **+0,00099** |"),
 ("nitrous oxide", "0,2262", "1,5241", "0,34475", "0,3447", "| nitrous oxide | 0,2262 | 1,5241 | 0,34475 | 0,3447 | " + MINUS + "0,00005 |"),
 ("water vapour", "0,4805", "0,6219", "0,29882", "0,2989", "| water vapour | 0,4805 | 0,6219 | 0,29882 | 0,2989 | +0,00008 |"),
 ("sulphur dioxide", "0,1544", "2,2113", "0,34142", "0,3414", "| sulphur dioxide | 0,1544 | 2,2113 | 0,34142 | 0,3414 | " + MINUS + "0,00002 |"),
 ("hydrogen sulphide", "0,2432", "1,1747", "0,28569", "0,2857", "| hydrogen sulphide | 0,2432 | 1,1747 | 0,28569 | 0,2857 | +0,00001 |"),
 ("carbon disulphide", "0,1569", "2,6258", "0,41199", "0,4122", "| carbon disulphide | 0,1569 | 2,6258 | 0,41199 | 0,4122 | +0,00021 |"),
]
for g, w, d, p, vv, row in G:
    printed(row)
    near(num(w) * num(d), num(p), 6e-6, f"product of {g}")
    near(num(vv) - num(p), num(row.split("|")[6].replace("**", "").strip()), 1.1e-5, f"printed minus product of {g}")
printed("Thirteen rows agree to 0,00021 or better (the largest of the thirteen is carbon disulphide, 0,00021), and the row of carbon dioxide is 0,00099 off, 0,30 per cent")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 5.4), gridspec_kw={"width_ratios": [1, 1]})
order = sorted(range(len(G)), key=lambda i: num(G[i][4]))   # by the printed volume value
for r, i in enumerate(order):
    g = G[i]
    ax.barh(r, num(g[1]), height=0.6, color=TEAL, zorder=2)
    ax.text(num(g[1]) * 1.12, r, g[1], va="center", fontsize=8.4, color=INK)
    bx.plot(num(g[4]), r, "o", ms=8, color=ORANGE, zorder=4)
    bx.plot(num(g[3]), r, "D", ms=6, mfc="none", mec=INK, mew=1.2, zorder=5)
bx.annotate("carbon dioxide: print 0,3307,\nproduct 0,32971", xy=(0.3307, order.index(8)), xytext=(0.385, order.index(8) - 3.2), fontsize=8.4, color=PINK,
            arrowprops=dict(arrowstyle="-", color=PINK, lw=0.8))
for a in (ax, bx):
    a.set_yticks(range(len(G))); a.set_yticklabels([G[i][0] for i in order] if a is ax else [], fontsize=8.8); a.set_ylim(-0.8, len(G) - 0.2)
ax.set_xscale("log"); ax.set_xlim(0.04, 8); ax.grid(axis="x", color=GRID, lw=0.5); plain(ax)
ax.set_xlabel("per unit weight (the column of 1862 'en poids')", fontsize=9.3)
bx.set_xlim(0.225, 0.43); bx.xaxis.set_major_formatter(CF); bx.grid(axis="x", color=GRID, lw=0.5); plain(bx)
bx.set_xlabel("per unit volume: orange dot, as printed; open diamond, density times weight value", fontsize=9.0)
fig.tight_layout()
save(fig, "fig-gases.svg")
print(f"{N_ASSERT} assertions")
print("PASS")
