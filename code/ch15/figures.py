"""Make the drawn figures of chapter 15 as SVG files in ch15/fig/fig-*.svg (dark page palette, as code/ch14/figures.py).
Usage: python -X utf8 code/ch15/figures.py      (PREVIEW=<folder> also writes PNG copies for a visual check)
Nine figures: the dated documents 1814 to 1894; Joule's thirteen experiments of 1843; Mayer's chain from the inputs to 366.612 metres
and its dependence on k and on c_p; Holtzmann against Mayer (four factors, the limits 343 and 429); Joule's numbers of 1845 and 1847 in one
unit; the two checks of Helmholtz (the failure of the sum when the forces are not equal and opposite, and the table of p. 37); the paddle wheel of
1849 (the chain to 772.692 and Table IX); the tables of 1878 and their weights; the ten numbers of the chapter in one unit.
Every number drawn here is a number printed in ch15/chapter15.md (the string CHAP below is its text without the comments and without the
figure blocks). The printed string of each number is asserted to stand in the chapter (function `printed`: a whole phrase or a whole table row,
not a bare number). The chains, the weekdays, the day counts, the means and the curves are recomputed here from the printed numbers and asserted
against the numbers the chapter prints. The data are typed here from the printed tables; none comes from a file outside the chapter text.
The figures say in their captions that they are drawn by this book (see ch15/FIGURES.md).
"""
import math, os, pathlib, re
from datetime import date
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch15" / "fig"
OUT.mkdir(exist_ok=True)
_t = (ROOT / "ch15" / "chapter15.md").read_text(encoding="utf-8").replace("\r\n", "\n")
_t = re.sub(r"<figure id=.*?</figure>", "", _t, flags=re.S)
CHAP = re.sub(r"<!--.*?-->", "", _t, flags=re.S)
BG, INK, MUTED, GRID, CARD = "#0f172a", "#cbd5e1", "#94a3b8", "#334155", "#1e293b"
ORANGE, TEAL, VIOLET, PINK, BLUE, YELLOW = "#fb923c", "#2dd4bf", "#a78bfa", "#f472b6", "#60a5fa", "#fbbf24"
MINUS = "−"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "serif", "font.serif": ["Georgia", "DejaVu Serif"],
                     "font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "mathtext.fontset": "cm", "svg.hashsalt": "ch15"})   # fixed ids: a rerun with no change rewrites no byte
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
def noleft(ax):
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
def pct(v, ref):
    return (v / ref - 1) * 100
FT = 0.3048 * 1.8                    # kgf m per kg per degree C for one ft lb per lb per degree F
JNIST = 426.935                      # the comparison value of the chapter
printed("foot 0.3048 m (exact)")
printed("so that one foot-pound per pound per °F is $0.3048\\times1.8=0.54864$ kilogram-force metres per kilogram per °C")
printed("The modern value in Joule's unit is $426.935/0.54864=778.17$ foot-pounds per pound per degree of Fahrenheit's scale")
near(FT, 0.54864, 1e-9, "the factor")
near(JNIST / FT, 778.17, 0.005, "the modern value in Joule's unit")

# ---------------------------------------------------------------------------------------------------------
# Fig. timeline: the dated documents and lives. Each dated event carries the string that must stand in the chapter with its weekday.
MA, JO, HE, OT = TEAL, ORANGE, VIOLET, BLUE   # Mayer, Joule, Helmholtz, other persons
WD = {"Monday": 0, "Tuesday": 1, "Wednesday": 2, "Thursday": 3, "Friday": 4, "Saturday": 5, "Sunday": 6}
EV = [  # (date, label, colour, date text as printed, weekday word)
 (date(1814, 11, 25), "Fri 25 Nov 1814: Mayer is born at Heilbronn", MA, "born Friday 25 November 1814 at Heilbronn", "Friday"),
 (date(1818, 12, 24), "Thu 24 Dec 1818: Joule is born at Salford", JO, "born Thursday 24 December 1818 at Salford", "Thursday"),
 (date(1821, 8, 31), "Fri 31 Aug 1821: Helmholtz is born at Potsdam", HE, "born Friday 31 August 1821 at Potsdam", "Friday"),
 (date(1840, 12, 17), "Thu 17 Dec 1840: Joule's abstract, the heat of a current (§15.2)", JO, "Thursday 17 December 1840", "Thursday"),
 (date(1842, 5, 31), "Tue 31 May 1842: Mayer's paper is issued; 365 m (§15.1)", MA, "Tuesday 31 May 1842", "Tuesday"),
 (date(1843, 8, 21), "Mon 21 Aug 1843: Joule at Cork; 838 (§15.2)", JO, "Monday 21 August 1843", "Monday"),
 (date(1845, 8, 6), "Wed 6 Aug 1845: Joule's letter; 890 and 817 (§15.4)", JO, "Wednesday 6 August 1845", "Wednesday"),
 (date(1845, 9, 17), "Wed 17 Sep 1845: Griesinger has read Mayer's pamphlet (§15.3)", OT, "Wednesday 17 September 1845", "Wednesday"),
 (date(1847, 7, 23), "Fri 23 Jul 1847: Helmholtz's lecture in Berlin (§15.5)", HE, "Friday 23 July 1847", "Friday"),
 (date(1848, 10, 16), "Mon 16 Oct 1848: Mayer's note in the Comptes rendus (§15.7)", MA, "Monday 16 October 1848", "Monday"),
 (date(1849, 1, 22), "Mon 22 Jan 1849: Joule's note, by name (§15.7)", JO, "Monday 22 January 1849", "Monday"),
 (date(1849, 6, 4), "Mon 4 Jun 1849: Joule's paper of the paddle wheel is dated (§15.6)", JO, "Monday 4 June 1849", "Monday"),
 (date(1849, 11, 12), "Mon 12 Nov 1849: Mayer's second note (§15.7)", MA, "Monday 12 November 1849", "Monday"),
 (date(1855, 2, 5), "Mon 5 Feb 1855: Joule's note on the dispute (§15.7)", JO, "Monday 5 February 1855", "Monday"),
 (date(1858, 9, 15), "Wed 15 Sep 1858: Karlsruhe (§15.8)", OT, "Wednesday 15 September 1858", "Wednesday"),
 (date(1862, 6, 6), "Fri 6 Jun 1862: Tyndall's lecture in London (§15.8)", OT, "Friday 6 June 1862", "Friday"),
 (date(1862, 6, 15), "Sun 15 Jun 1862: Clausius writes to Mayer (§15.8)", OT, "Sunday 15 June 1862", "Sunday"),
 (date(1862, 6, 24), "Tue 24 Jun 1862: Mayer answers (§15.8)", MA, "Tuesday 24 June 1862", "Tuesday"),
 (date(1866, 1, 11), "Thu 11 Jan 1866: Tyndall's letter on Mayer's life (§15.8)", OT, "Thursday 11 January 1866", "Thursday"),
 (date(1869, 9, 18), "Sat 18 Sep 1869: the session at Innsbruck (§15.8)", OT, "Saturday 18 September 1869", "Saturday"),
 (date(1877, 11, 15), "Thu 15 Nov 1877: Joule's last paper is received (§15.8)", JO, "Thursday 15 November 1877", "Thursday"),
 (date(1878, 1, 24), "Thu 24 Jan 1878: it is read; 772.55 (§15.8)", JO, "Thursday 24 January 1878", "Thursday"),
 (date(1878, 3, 20), "Wed 20 Mar 1878: Mayer dies (§15.8)", MA, "died Wednesday 20 March 1878", "Wednesday"),
 (date(1878, 11, 30), "Sat 30 Nov 1878: the letter of Hippolyte Carnot (§15.8)", OT, "Saturday 30 November 1878", "Saturday"),
 (date(1889, 10, 11), "Fri 11 Oct 1889: Joule dies", JO, "died Friday 11 October 1889", "Friday"),
 (date(1894, 9, 8), "Sat 8 Sep 1894: Helmholtz dies", HE, "died Saturday 8 September 1894", "Saturday"),
]
for d0, lab, col, ptxt, wd in EV:
    check(d0.weekday() == WD[wd], f"weekday of {d0}: {wd}")
    printed(ptxt)
check([e[0] for e in EV] == sorted(e[0] for e in EV), "events in date order")
check(len(EV) == 26, "26 events (the caption of FIGURES.md says 26)")
printed("and no document of one of the three men to another")
printed("and again no letter of one of the three men to another")
printed("From 15 September 1858 to 6 June 1862 the record holds events in the life of each man")
check((date(1847, 7, 23) - date(1821, 8, 31)).days // 365 == 25 and date(1847, 7, 23) < date(1847, 8, 31), "Helmholtz is 25 years old on 23 July 1847")
INT = (  # (from, to, days, phrase printed)
 (date(1840, 12, 17), date(1843, 8, 21), 977, "From Thursday 17 December 1840 to Monday 21 August 1843: 977 days."),
 (date(1840, 12, 17), date(1842, 5, 31), 530, "From Thursday 17 December 1840 to Tuesday 31 May 1842: 530 days."),
 (date(1842, 5, 31), date(1843, 8, 21), 447, "From Tuesday 31 May 1842 to Monday 21 August 1843: 447 days"),
 (date(1842, 5, 31), date(1847, 7, 23), 1879, "Friday 23 July 1847 lies 1879 days after Tuesday 31 May 1842"),
 (date(1845, 8, 6), date(1847, 7, 23), 716, "It lies 716 days after Joule's letter of Wednesday 6 August 1845"),
 (date(1845, 9, 17), date(1847, 7, 23), 674, "674 days after Wednesday 17 September 1845"),
 (date(1847, 7, 23), date(1849, 6, 4), 682, "682 days after the lecture in Berlin"),
 (date(1848, 10, 16), date(1849, 6, 6), 233, "goes back 233 days from that day, to Monday 16 October 1848"),
 (date(1855, 2, 5), date(1858, 9, 15), 1318, "From Monday 5 February 1855 to Wednesday 15 September 1858: 1318 days."),
 (date(1858, 9, 15), date(1862, 6, 6), 1360, "the day of Tyndall's lecture in London: 1360 days."),
 (date(1866, 1, 11), date(1878, 1, 24), 4396, "the day on which Joule's paper was read: 4396 days."),
 (date(1877, 11, 15), date(1878, 1, 24), 70, "read 70 days later"),
 (date(1878, 1, 24), date(1878, 3, 20), 55, "From Thursday 24 January 1878 to Wednesday 20 March 1878, the day on which Mayer died: 55 days."),
 (date(1878, 3, 20), date(1878, 11, 30), 255, "From Wednesday 20 March 1878 to Saturday 30 November 1878, the day of the letter of Hippolyte Carnot: 255 days."),
 (date(1842, 5, 31), date(1878, 11, 30), 13332, "to Saturday 30 November 1878 are 13 332 days"))
for a, b, n, ph in INT:
    check((b - a).days == n, f"{a} to {b}: {n} days")
    printed(ph)
check((date(1878, 3, 20) - date(1814, 11, 25)).days == 23126, "Mayer's days")
check((date(1889, 10, 11) - date(1818, 12, 24)).days == 25859, "Joule's days")
check((date(1894, 9, 8) - date(1821, 8, 31)).days == 26671, "Helmholtz's days")
printed("died Wednesday 20 March 1878, 23 126 days later")
printed("died Friday 11 October 1889, 25 859 days")
printed("died Saturday 8 September 1894, 26 671 days")
def yr(d):
    return d.year + (d.timetuple().tm_yday - 1) / (366.0 if d.year % 4 == 0 else 365.0)
fig, ax = plt.subplots(figsize=(10.6, 10.4))
n = len(EV)
for i, (d0, lab, col, ptxt, wd) in enumerate(EV):
    y = n - i
    x0 = yr(d0)
    ax.plot(x0, y, "o", ms=7, color=col, mec=BG, mew=1.5, zorder=3)
    ax.plot([x0, x0], [0.4, y], color=GRID, lw=0.5, zorder=1)
    if x0 < 1860:
        ax.text(x0 + 0.8, y, lab, va="center", fontsize=8.6, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
    else:
        ax.text(x0 - 0.8, y, lab, va="center", ha="right", fontsize=8.6, color=INK, zorder=4, bbox=dict(fc=BG, ec="none", pad=1.0))
ax.axhline(0.4, color=GRID, lw=1.5)
for t in range(1810, 1901, 10):
    ax.text(t, 0.05, str(t), ha="center", va="top", fontsize=8.5, color=MUTED)
    ax.plot([t, t], [0.4, 0.2], color=GRID, lw=1)
ax.set_xlim(1806, 1900); ax.set_ylim(-0.6, n + 2.2); ax.axis("off")
for k, (lab, col) in enumerate([("Mayer", MA), ("Joule", JO), ("Helmholtz", HE), ("other persons", OT)]):
    xx = [1812, 1830, 1852, 1876][k]
    ax.plot(xx, n + 1.5, "o", ms=7, color=col, mec=BG)
    ax.text(xx + 1.2, n + 1.5, lab, va="center", fontsize=9.5, color=INK)
save(fig, "fig-timeline.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. joule1843: the thirteen experiments of the paper of 1843 and their mean (15.62) to (15.64); the six numbers in two units (15.67).
printed("the experiment of 896 and the two others \"conducted precisely in the same manner\", which gave 1001 and 1040, the experiment of 910, the experiment of 1026")
printed("which gave 587 (p. 439; OCR), the five first rows of Table IV, which the paper reduces together to 742, and the last two rows, which it reduces together to 860")
printed("That is $3+1+1+1+5+2=13$.")
V13 = [896, 1001, 1040, 910, 1026, 587] + [742] * 5 + [860] * 2
check(len(V13) == 13, "thirteen values")
mean13 = sum(V13) / 13
near(mean13, 837.69, 0.005, "mean of the thirteen")
check(sum(V13) == 10890, "sum 10 890")
distinct = sorted({896, 1001, 1040, 910, 1026, 587, 742, 860})
mean8 = sum(distinct) / 8
near(mean8, 882.75, 0.005, "mean of the eight")
printed("the plain mean of the eight numbers is 882.75")
sd = (sum((v - mean13) ** 2 for v in V13) / 12) ** 0.5
near(sd, 135.8, 0.05, "standard deviation of the thirteen")
near(sd / 13 ** 0.5, 37.7, 0.05, "standard error of the thirteen")
near(sd / mean13 * 100, 16.2, 0.05, "sd as a share of the mean")
near(sd / 13 ** 0.5 / mean13 * 100, 4.5, 0.05, "se as a share of the mean")
check(sorted(V13)[6] == 860, "median 860")
printed("the standard deviation (with $n-1$) is 135.8, which is 16.2 per cent of the mean, and the standard error of the mean is 37.7 or 4.5 per cent")
printed("The median is 860.")
printed("a range of 453 and 54 per cent of the mean, with a standard deviation of 135.8")
check(1040 - 587 == 453 and round(453 / 838 * 100) == 54, "range 453 is 54 per cent of 838")
printed("The 770 is 8.1 per cent below 838")
near(pct(770, 838), -8.1, 0.05, "770 against 838")
ROWS_J = [  # (label, ft lb, kgf m as printed, percent as printed, printed row)
 ("lowest (p. 439)", 587, 322.05, -24.6, "| lowest (p. 439) | 587 | 322.05 | $-24.6$ per cent |"),
 ("742 (first five rows of Table IV)", 742, 407.09, -4.6, "| 742 (first five rows of Table IV) | 742 | 407.09 | $-4.6$ per cent |"),
 ("about 770 (postscript)", 770, 422.45, -1.05, "| about 770 (postscript) | 770 | 422.45 | $-1.05$ per cent |"),
 ("mean of the paper", 838, 459.76, 7.69, "| the mean of the paper | 838 | 459.76 | $+7.69$ per cent |"),
 ("860 (last two rows)", 860, 471.83, 10.5, "| 860 (last two rows) | 860 | 471.83 | $+10.5$ per cent |"),
 ("highest (p. 437)", 1040, 570.59, 33.6, "| highest (p. 437) | 1040 | 570.59 | $+33.6$ per cent |"),
]
for lab, v, kg, pc, row in ROWS_J:
    printed(row)
    near(v * FT, kg, 0.006, f"{v} in kgf m")
    near(pct(kg, JNIST), pc, 0.06, f"{kg} against the modern value")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.4, 5.0), gridspec_kw={"width_ratios": [1.25, 1]})
ax.barh(-0.75, 1040 - 587, left=587, height=0.3, color=GRID, zorder=1)
ax.text(1050, -0.75, "range 587 to 1040: 453", fontsize=8.6, color=MUTED, ha="left", va="center")
used = {}
for v in V13:
    k = used.get(v, 0); used[v] = k + 1
    ax.plot(v, 0.2 + 0.5 * k, "o", ms=9, color=ORANGE, mec=BG, zorder=4)
for v, lab, col, yy, mk in ((mean13, "mean of the thirteen: 837.69 (print 838)", TEAL, -1.7, "D"), (860, "median of the thirteen: 860", YELLOW, -2.5, "D"),
                            (mean8, "mean of the eight numbers, each counted once: 882.75", PINK, -3.3, "D"),
                            (770, "about 770: one experiment, no data", INK, -4.1, "D"), (772.55, "772.55 of 1878", BLUE, -4.9, "D")):
    ax.plot([v, v], [yy, 0.0], color=col, lw=0.8, ls=":", zorder=2)
    ax.plot(v, yy, mk, ms=8, color=col, mfc=col if col != INK else "none", mec=col, mew=1.4, zorder=4)
    ax.text(v + 14, yy, lab, fontsize=8.6, color=col, va="center", bbox=dict(fc=BG, ec="none", pad=0.8))
ax.set_xlim(540, 1420); ax.set_ylim(-5.4, 3.0); ax.set_yticks([]); ax.grid(axis="x", color=GRID, lw=0.5); noleft(ax)
ax.set_xlabel("foot-pounds per pound per degree F (742 five times, 860 twice)", fontsize=8.8)
for r, (lab, v, kg, pc, row) in enumerate(ROWS_J):
    y = len(ROWS_J) - 1 - r
    bx.plot([JNIST, kg], [y, y], color=GRID, lw=1.2, zorder=1)
    bx.plot(kg, y, "o", ms=9, color=TEAL if kg < JNIST else ORANGE, zorder=3)
    bx.text(kg + (14 if kg > JNIST else -14), y, f"{kg:.2f} ({'+' if pc > 0 else MINUS}{abs(pc):g} per cent)",
            fontsize=8.2, va="center", ha="left" if kg > JNIST else "right", color=INK)
bx.axvline(JNIST, color=YELLOW, lw=1.3, ls="--"); bx.text(JNIST, len(ROWS_J) - 0.25, "426.935", color=YELLOW, fontsize=8.6, ha="center")
bx.set_yticks(range(len(ROWS_J))); bx.set_yticklabels([r[0] for r in ROWS_J][::-1], fontsize=8.4)
bx.set_xlim(110, 700); bx.set_ylim(-0.6, len(ROWS_J) + 0.1); bx.grid(axis="x", color=GRID, lw=0.5); plain(bx)
bx.set_xlabel("kilogram-force metres per kilogram per degree C (number x 0.54864)", fontsize=8.8)
fig.tight_layout()
save(fig, "fig-joule1843.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. mayer: the chain of the pamphlet of 1845 (15.121), (15.122) and the dependence of the number on k and on c_p (15.123), (15.131), (15.124).
RHO, CP, K, P, ALPHA = 0.0013, 0.267, 1.421, 1033.0, 1.0 / 274
printed("The book finds that $0.0013\\times0.267$ is 0.0003471, that $0.000347/1.421$ is 0.000244, and that the difference is 0.000103, as the print has it")
printed("Without the intermediate rounding, $y=0.000102835$, which rounds to the printed 0.000103")
printed("where $P\\alpha=1033/274=3.7701$ gram-centimeters")
printed("the quotient is 36 661 centimeters, which is 366.612 metres")
printed("With the rounded $y=0.000103$ the value is 366.027 metres")
heat = RHO * CP
cvpart = heat / K
y_exact = heat * (1 - 1 / K)
near(heat, 0.0003471, 5e-8, "rho c_p")
near(cvpart, 0.000244, 5e-7, "heat at constant volume")
near(y_exact, 0.000102835, 5e-10, "y")
near(P * ALPHA, 3.7701, 5e-5, "P alpha")
def EM(k=K, cp=CP, rho=RHO):
    return P * ALPHA / (rho * cp * (1 - 1 / k)) / 100.0   # metres
near(EM(), 366.612, 0.0006, "E_M")
near(P * ALPHA / 0.000103 / 100, 366.027, 0.0006, "E_M with the rounded y")
printed("With Holtzmann's $k=1.415$ in Mayer's formula, the number is 370.3 metres, which is $+1.0$ per cent above 366.612")
printed("the number is 412.149 metres, which is $+12.4$ per cent above 366.612")
near(EM(k=1.415), 370.3, 0.05, "E_M at k = 1.415")
near(EM(cp=0.2375), 412.149, 0.0006, "E_M at c_p = 0.2375")
near(pct(EM(k=1.415), EM()), 1.0, 0.05, "+1.0 per cent")
near(pct(EM(cp=0.2375), EM()), 12.4, 0.05, "+12.4 per cent")
printed("At $k=1.421$ the first derivative is $-2.375$")
near(-1 / (K - 1), -2.375, 0.0005, "the derivative of ln E by ln k")
printed("The number is inversely proportional to $c_p$")
printed("367 against $J_{\\rm NIST}=426.935$ is $-14.04$ per cent")
fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(12.6, 4.6), gridspec_kw={"width_ratios": [0.85, 1.1, 1.1]})
ax.bar([0], [heat * 1e4], width=0.55, color=GRID, zorder=1)
ax.bar([0], [cvpart * 1e4], width=0.55, color=TEAL, zorder=2)
ax.bar([0], [y_exact * 1e4], width=0.55, bottom=[cvpart * 1e4], color=ORANGE, zorder=2)
ax.text(0.34, cvpart * 1e4 / 2, "0.000244: warms the air\nat constant volume", fontsize=8.4, va="center", color=TEAL)
ax.text(0.34, cvpart * 1e4 + y_exact * 1e4 / 2, "y = 0.000103: the heat\nspent on the lifted weight", fontsize=8.4, va="center", color=ORANGE)
ax.text(0, heat * 1e4 + 0.06, "0.0013 x 0.267\n= 0.0003471", fontsize=8.4, ha="center", va="bottom", color=INK)
ax.text(0.0, -0.32, "E = P alpha / y\nP alpha = 1033/274 = 3.7701", fontsize=8.4, ha="center", va="top", color=MUTED)
ax.set_xlim(-0.45, 1.75); ax.set_ylim(0, 4.3); ax.set_xticks([]); ax.set_ylabel("heat in units of 0.0001 g of water warmed by 1 degree", fontsize=8.4)
plain(ax); ax.grid(axis="y", color=GRID, lw=0.5)
ks = [1.36 + 0.0025 * i for i in range(0, 41)]
bx.plot(ks, [EM(k=k) for k in ks], "-", color=INK, lw=1.3)
bx.plot([1.421], [EM()], "o", ms=9, color=TEAL, zorder=4); bx.plot([1.415], [EM(k=1.415)], "o", ms=9, color=PINK, zorder=4)
bx.text(1.426, EM() - 4, "$k=1.421$: 366.612", fontsize=8.6, color=TEAL, ha="left", va="top")
bx.text(1.4125, EM(k=1.415) + 9, "$k=1.415$: 370.3 (+1.0 per cent)", fontsize=8.6, color=PINK, ha="right", va="bottom")
bx.axhline(374.09, color=VIOLET, lw=1.0, ls=":"); bx.text(1.462, 374.09 + 2, "Holtzmann 374.09", fontsize=8.4, color=VIOLET, ha="right", va="bottom")
bx.set_xlabel("ratio of the specific heats $k$ ($c_p=0.267$)", fontsize=9); bx.set_ylabel("metres of fall", fontsize=9)
bx.set_xlim(1.355, 1.465); bx.grid(color=GRID, lw=0.5); plain(bx)
cps = [0.22 + 0.002 * i for i in range(0, 41)]
cx.plot(cps, [EM(cp=c) for c in cps], "-", color=INK, lw=1.3)
cx.plot([0.267], [EM()], "o", ms=9, color=TEAL, zorder=4); cx.plot([0.2375], [EM(cp=0.2375)], "o", ms=9, color=PINK, zorder=4)
cx.text(0.2700, EM() + 8, "$c_p=0.267$: 366.612", fontsize=8.6, color=TEAL, ha="left", va="bottom")
cx.text(0.2400, EM(cp=0.2375) + 2, "$c_p=0.2375$: 412.149 (+12.4 per cent)", fontsize=8.6, color=PINK, ha="left", va="bottom")
cx.axhline(JNIST, color=YELLOW, lw=1.1, ls="--"); cx.text(0.2995, JNIST + 3, "426.935", fontsize=8.4, color=YELLOW, ha="right", va="bottom")
cx.set_xlabel("specific heat of air $c_p$ ($k=1.421$)", fontsize=9); cx.set_xlim(0.218, 0.302); cx.grid(color=GRID, lw=0.5); plain(cx)
fig.tight_layout()
save(fig, "fig-mayer.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. holtzmann: Holtzmann's number against Mayer's (15.125), (15.135), (15.136).
printed("The values are 1.01017, 1.005032, 1.00111 and 1.00394, and their product is 1.02039")
printed("the shares are 50.1 per cent for $k$, 24.9 per cent for $\\alpha$, 19.5 per cent for the rounding of $c-c_1$ and 5.5 per cent for $P/\\rho$")
printed("that the smallest $a$ is 343 and the largest 429")
printed("With $b=0.290$ and $c/c_1=1.415$ the value is 343.1, and with $b=0.250$ and $c/c_1=1.372$ it is 430.5")
printed("The distances of 374 from the limits are 31 below and 55 above")
printed("The book finds that $10333/1.299=7954.58$, so that the printed 7955 is the rounded value, that $7955\\times0.003668=29.1789$, and that $29.1789/0.078=374.09$")
printed("the print's 343 and 429 follow")
FAC = [("ratio of the specific heats\n(1.415 against 1.421)", 1.01017, 50.1, TEAL), ("coefficient of expansion\n(0.003668 against 1/274)", 1.005032, 24.9, ORANGE),
       ("rounding of c - c_1 in the print", 1.00394, 19.5, PINK), ("height of the homogeneous atmosphere\n(7955 against 7946.154)", 1.00111, 5.5, BLUE)]
prod = 1.0
for lab, f, sh, col in FAC:
    prod *= f
near(prod, 1.02039, 6e-6, "product of the four factors")
tot = sum(math.log(f) for _, f, _, _ in FAC)
for lab, f, sh, col in FAC:
    near(math.log(f) / tot * 100, sh, 0.06, f"share of {lab!r}")
near(7955 * 0.003668 / 0.078, 374.09, 0.005, "Holtzmann's number")
near(10333 / 1.299, 7954.58, 0.005, "10333/1.299")
def EH(b, ratio):
    return 7955 * 0.003668 / (b - b / ratio)
near(EH(0.290, 1.415), 343.1, 0.06, "lower limit")
near(EH(0.250, 1.372), 430.5, 0.06, "upper limit")
near(374 - 343, 31, 0, "31 below"); near(429 - 374, 55, 0, "55 above")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.2, 4.4), gridspec_kw={"width_ratios": [1, 1.15]})
for i, (lab, f, sh, col) in enumerate(FAC):
    y = len(FAC) - i
    ax.barh(y, (f - 1) * 100, height=0.55, color=col, zorder=2)
    ax.text((f - 1) * 100 + 0.03, y, f"factor {f}  ({sh} per cent of the log)", va="center", fontsize=8.4, color=INK)
    ax.text(-0.04, y, lab, va="center", ha="right", fontsize=8.2, color=INK)
ax.set_xlim(-0.05, 2.9); ax.set_ylim(0.3, len(FAC) + 0.9); ax.set_yticks([]); ax.grid(axis="x", color=GRID, lw=0.5); noleft(ax)
ax.set_xlabel("each factor above 1, in per cent (the product is 1.02039: 374.09 against 366.612)", fontsize=8.6)
ax.spines["bottom"].set_position(("outward", 0))
bx.barh(2.0, 429 - 343, left=343, height=0.4, color=VIOLET, alpha=0.35, zorder=1)
bx.plot([343, 429], [2.0, 2.0], "|", ms=16, mew=2, color=VIOLET)
bx.plot(374.09, 2.0, "D", ms=9, color=VIOLET, zorder=4)
bx.text(343, 2.4, "Holtzmann 1845: 374 with limits 343 and 429", fontsize=8.4, color=VIOLET, ha="left")
for v, lab, col, yy in ((365, "Mayer 1842: 365", TEAL, 1.0), (367, "Mayer 1845: 367 (366.612 recomputed)", ORANGE, 0.5)):
    bx.plot(v, yy, "o", ms=9, color=col, zorder=4)
    bx.text(v + 4, yy, lab, va="center", fontsize=8.4, color=col)
bx.plot([374.09], [0.0], "D", ms=7, mfc="none", mec=VIOLET, mew=1.3)
bx.text(374.09 + 4, 0.0, "374.09 recomputed", va="center", fontsize=8.4, color=VIOLET)
bx.axvline(JNIST, color=YELLOW, lw=1.2, ls="--"); bx.text(JNIST + 3, 2.65, "426.935", color=YELLOW, fontsize=8.6, ha="left")
bx.set_xlim(335, 440); bx.set_ylim(-0.5, 2.95); bx.set_yticks([]); bx.grid(axis="x", color=GRID, lw=0.5); noleft(bx)
bx.set_xlabel("kilogram-force metres per kilogram per degree C", fontsize=8.8)
fig.tight_layout()
save(fig, "fig-holtzmann.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. joule1845: the numbers of the paper of 1845, the letter and the paper of 1847 in one unit (15.187).
R45 = [  # (label, ft lb, kgf m, percent, year, printed row)
 ("Table VI (p. 380)", 760, 416.97, -2.33, 1845, "| Table VI (p. 380) | 760 | 416.97 | $-2.33$ per cent |"),
 ("third class of the letter", 774, 424.65, -0.54, 1845, "| the third class of the letter | 774 | 424.65 | $-0.54$ per cent |"),
 ("Oxford, 1847 (footnote)", 775, 425.20, -0.41, 1847, "| Oxford, 1847 (footnote) | 775 | 425.20 | $-0.41$ per cent |"),
 ("water 1847", 781.5, 428.76, 0.43, 1847, "| water 1847 | 781.5 | 428.76 | $+0.43$ per cent |"),
 ("adopted number of 1847", 781.8, 428.93, 0.47, 1847, "| the adopted number of 1847 | 781.8 | 428.93 | $+0.47$ per cent |"),
 ("oil 1847", 782.1, 429.09, 0.51, 1847, "| oil 1847 | 782.1 | 429.09 | $+0.51$ per cent |"),
 ("rarefaction (Table II)", 795, 436.17, 2.16, 1845, "| rarefaction (Table II) | 795 | 436.17 | $+2.16$ per cent |"),
 ("mean of the last three", 798, 437.81, 2.55, 1845, "| the mean of the last three | 798 | 437.81 | $+2.55$ per cent |"),
 ("Table V", 814, 446.59, 4.60, 1845, "| Table V | 814 | 446.59 | $+4.60$ per cent |"),
 ("mean of the letter", 817, 448.24, 4.99, 1845, "| the mean of the letter | 817 | 448.24 | $+4.99$ per cent |"),
 ("Table IV", 820, 449.88, 5.38, 1845, "| Table IV | 820 | 449.88 | $+5.38$ per cent |"),
 ("condensation (Table I)", 823, 451.53, 5.76, 1845, "| condensation (Table I) | 823 | 451.53 | $+5.76$ per cent |"),
 ("paddle wheel of the letter", 890, 488.29, 14.37, 1845, "| the paddle wheel of the letter | 890 | 488.29 | $+14.37$ per cent |"),
]
for lab, v, kg, pc, yr_, row in R45:
    printed(row)
    near(v * FT, kg, 0.006, f"{v} in kgf m")
    near(pct(kg, JNIST), pc, 0.006, f"{kg} against the modern value")
printed("In one unit the numbers of 1845 run from 416.97 to 488.29 kilogram-force metres per kilogram per °C, and those of 1847 are within 0.51 per cent of 426.935")
printed("The 775 of Oxford is 425.20 in this unit.")
fig, ax = plt.subplots(figsize=(10.4, 5.6))
for r, (lab, v, kg, pc, yr_, row) in enumerate(R45):
    y = len(R45) - 1 - r
    col = ORANGE if yr_ == 1845 else TEAL
    ax.plot([JNIST, kg], [y, y], color=GRID, lw=1.2, zorder=1)
    ax.plot(kg, y, "o", ms=9, color=col, zorder=3)
    ax.text(kg + (4 if kg > JNIST else -4), y, f"{v:g} ft lb = {kg:.2f}  ({'+' if pc > 0 else MINUS}{abs(pc):.2f} per cent)", va="center",
            ha="left" if kg > JNIST else "right", fontsize=8.4, color=INK)
ax.axvline(JNIST, color=YELLOW, lw=1.3, ls="--"); ax.text(JNIST, len(R45) - 0.3, "426.935", color=YELLOW, fontsize=8.8, ha="center")
ax.set_yticks(range(len(R45))); ax.set_yticklabels([r[0] for r in R45][::-1], fontsize=8.6)
ax.set_xlim(370, 540); ax.set_ylim(-0.7, len(R45) - 0.1); ax.grid(axis="x", color=GRID, lw=0.5); plain(ax)
ax.set_xlabel("kilogram-force metres per kilogram per degree C (ft lb per lb per degree F x 0.54864)", fontsize=9)
ax.plot([], [], "o", color=ORANGE, label="paper of May 1845 and letter of 6 August 1845"); ax.plot([], [], "o", color=TEAL, label="Oxford and the paper of 1847")
ax.legend(loc="upper right", fontsize=8.6, frameon=False)
fig.tight_layout()
save(fig, "fig-joule1845.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. helmholtz: (a) the sum of the "lebendige Kraft" when the two forces are not equal (15.244), (b) the table of p. 37 (15.247).
printed("For $\\lambda=2$ the ratio is 5/9, and for $\\lambda=\\tfrac12$ it is 17/9, that is 1.889")
printed("which equals 1 only for $\\lambda=1$")
def TR(lam):
    return (4 + (1 - lam) ** 2) / (1 + lam) ** 2
near(TR(2), 5 / 9, 1e-12, "lambda = 2"); near(TR(0.5), 17 / 9, 1e-12, "lambda = 1/2"); near(TR(1), 1.0, 1e-12, "lambda = 1")
near(17 / 9, 1.889, 5e-4, "17/9")
# the ratio of the final to the initial sum, by the two-point motion itself (m = 1, constant forces c and lambda c, start at rest and with v)
def run(lam, c=1.0, v=1.0):
    ts = 2 * v / ((1 + lam) * c)
    v1 = c * ts
    v2 = v - lam * c * ts
    return (0.5 * v1 ** 2 + 0.5 * v2 ** 2) / (0.5 * v ** 2)
for lam in (0.5, 1.0, 2.0, 3.0):
    near(run(lam), TR(lam), 1e-12, f"the motion at lambda = {lam}")
printed("has 1.410 at 0°")
printed("has 1.365, 1.208, 1.115 and 1.076 at 35.5°, 78.8°, 100° and 156.8°")
printed("has 1.586, 1.292, 1.142, 1.102 and 1.072 at 0°, 35.5°, 78.8°, 100° and 156.8°")
printed("\"Nach der Formel\", has 1.544, 1.366, 1.198, 1.129 and 0.904")
printed("The rows give 1.3663, 1.1982, 1.1301 and 0.9807 at 35.5°, 78.8°, 100° and 156.8°, against the printed 1.366, 1.198, 1.129 and 0.904")
printed("The last row is 0.0767 lower in the print, 7.8 per cent below the recomputed number")
T5 = [0.0, 35.5, 78.8, 100.0, 156.8]
FORM = [1.544, 1.366, 1.198, 1.129, 0.904]
BCOL = [(35.5, 1.365), (78.8, 1.208), (100.0, 1.115), (156.8, 1.076)]
CCOL = [(0.0, 1.586), (35.5, 1.292), (78.8, 1.142), (100.0, 1.102), (156.8, 1.072)]
def REC(t):
    return 1.544 / (1 + t / 273)
for t, v in zip(T5[1:], (1.3663, 1.1982, 1.1301, 0.9807)):
    near(REC(t), v, 6e-5, f"recomputed at {t}")
near(REC(156.8) - 0.904, 0.0767, 6e-5, "0.0767 below")
near(pct(0.904, REC(156.8)), -7.8, 0.06, "7.8 per cent below")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.2, 4.7), gridspec_kw={"width_ratios": [1, 1.1]})
ls_ = [0.05 + 0.01 * i for i in range(0, 396)]
ax.plot(ls_, [TR(l) for l in ls_], "-", color=INK, lw=1.4)
for lam, lab, col in ((0.5, "lambda = 1/2: 17/9 = 1.889", PINK), (1.0, "lambda = 1: 1, the sum is constant", TEAL), (2.0, "lambda = 2: 5/9 = 0.556", ORANGE)):
    ax.plot(lam, TR(lam), "o", ms=9, color=col, zorder=4)
ax.text(0.58, TR(0.5) + 0.05, "lambda = 1/2: 17/9 = 1.889", fontsize=8.6, color=PINK, ha="left", va="bottom")
ax.text(1.06, 1.0 + 0.2, "lambda = 1: ratio 1,\nforces equal and opposite", fontsize=8.6, color=TEAL, ha="left", va="bottom")
ax.text(2.08, TR(2.0) + 0.15, "lambda = 2: 5/9 = 0.556", fontsize=8.6, color=ORANGE, ha="left", va="bottom")
ax.axhline(1.0, color=GRID, lw=0.8, ls="--")
ax.set_xlim(0, 4); ax.set_ylim(0, 4.3); ax.grid(color=GRID, lw=0.5); plain(ax)
ax.set_xlabel("lambda: the force on point 2 divided by the force on point 1 (each constant)", fontsize=8.6)
ax.set_ylabel("sum of the lebendige Kraft when the distance\nreturns to its first value, divided by the first sum", fontsize=8.6)
ts_ = [i * 1.0 for i in range(0, 161)]
bx.plot(ts_, [REC(t) for t in ts_], "-", color=INK, lw=1.2, label="the formula with 1/273, fixed at 1.544 for 0 degrees")
bx.plot(T5, FORM, "s", ms=8, color=ORANGE, label="column 'Nach der Formel', as printed")
bx.plot(T5[1:], [REC(t) for t in T5[1:]], "o", ms=6, mfc="none", mec=INK, mew=1.2, label="recomputed in this book")
bx.plot([0.0], [1.410], "^", ms=8, color=PINK, label="column a (Clapeyron): 1.410 at 0")
bx.plot([t for t, _ in BCOL], [v for _, v in BCOL], "v", ms=7, color=TEAL, label="column b: four values")
bx.plot([t for t, _ in CCOL], [v for _, v in CCOL], "D", ms=6, color=VIOLET, label="column c: five values")
bx.annotate("0.904 against 0.9807", xy=(156.8, 0.904), xytext=(95, 0.78), fontsize=8.6, color=ORANGE, arrowprops=dict(arrowstyle="-", color=ORANGE, lw=0.8))
bx.set_xlim(-5, 170); bx.set_ylim(0.7, 1.7); bx.grid(color=GRID, lw=0.5); plain(bx)
bx.set_xlabel("temperature, degrees Celsius", fontsize=9); bx.set_ylabel("1/C of the table of p. 37", fontsize=9)
bx.legend(loc="upper right", fontsize=7.8, frameon=False)
fig.tight_layout()
save(fig, "fig-helmholtz.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. paddle: the chain of the paper of 1850 and Table IX (15.301), (15.302), (15.306), (15.311).
printed("The chain, from the weights to the quotient, is: 406 152 grains less 2837 is 403 315; the fall of 1260.096 inches; 6050.19 foot-pounds; 6067.114 with the string; 7.842299 pound degrees of heat; 773.6397.")
printed("gives 6067.114 foot-pounds as the mean corrected force")
printed("or, in other words, 1° Fahr. in 7.842299 lbs. of water")
printed("water 93 229.7, copper as water 2430.2, brass as water 1810.3 (1800 and the 10.3 of the stopper), a total of 97 470.2")
printed("The book finds $773.640\\times0.998775=772.692$")
printed("The five values in vacuo run from 772.692 to 776.045, a spread of 3.353, which is 0.43 per cent of 772.692")
printed("The print's statement is 772; the recomputed 772.692 is 0.09 per cent above 772")
printed("The five values in vacuo all lie below the modern value, from 0.27 to 0.70 per cent")
printed("G: 7000 grains to the pound is not printed (the chain needs it in three places")
check(406152 - 2837 == 403315, "403 315")
check(203066 + 203086 == 406152 and (2955 + 3055) / 2 - 168 == 2837, "weights and friction")
near(403315 * 1260.096 / 12 / 7000, 6050.186, 0.005, "6050.19")
near(6050.186 + 0.8464 * 20, 6067.114, 1e-9, "6067.114")
near(93229.7 + 2430.2 + 1810.3, 97470.2, 1e-9, "capacity")
near(0.563209 * 97470.2 / 7000, 7.842299, 6e-6, "7.842299")
near(6067.114 / 7.842299, 773.6397, 5e-5, "773.6397")
near(773.640 * 0.998775, 772.692, 6e-4, "772.692")
near(0.563107 + 0.000102, 0.563209, 1e-9, "0.563209")
T9 = [  # (series, material, in air, in vacuo as printed, printed row)
 (1, "water", 773.640, 772.692, "| 1 | Water | 773.640 | 772.692 | 772.692 | 772.692 |"),
 (2, "mercury", 773.762, 772.814, "| 2 | Mercury | 773.762 | 772.814 | 772.814 | } 774.083 |"),
 (3, "mercury", 776.303, 775.352, "| 3 | Mercury | 776.303 | 775.352 | 775.352 | |"),
 (4, "cast iron", 776.997, 776.045, "| 4 | Cast iron | 776.997 | 776.045 | 776.045 | } 774.987 |"),
 (5, "cast iron", 774.880, 773.930, "| 5 | Cast iron | 774.880 | 773.930 | 773.931 | |"),
]
for s, m, air, vac, row in T9:
    printed(row)
    near(air * 0.998775, vac, 0.0011, f"series {s} in vacuo")
near((772.814 + 775.352) / 2, 774.083, 5e-4, "mercury mean"); near((776.045 + 773.930) / 2, 774.9875, 5e-4, "cast iron mean")
near(776.045 - 772.692, 3.353, 5e-4, "spread"); near(pct(776.045, 772.692), 0.43, 0.005, "0.43 per cent")
near(pct(772.692, 772), 0.09, 0.005, "0.09 per cent")
fig = plt.figure(figsize=(11.6, 5.2))
gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.0])
ax = fig.add_subplot(gs[0]); bx = fig.add_subplot(gs[1])
ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 12)
BOXES = [  # (y, text, colour)
 (11.0, "Work of the weights", ORANGE), (9.35, "406 152 grains of lead, less 2837 for the pulleys and the string\n= 403 315 grains of pull; mean fall 1260.096 inches", INK),
 (7.9, "403 315 x 1260.096 / 12 / 7000 = 6050.19 foot-pounds\n+ 16.928 for the string = 6067.114 foot-pounds", ORANGE), (6.35, "Heat of the water, the copper and the brass", TEAL),
 (4.9, "capacity 93 229.7 + 2430.2 + 1810.3 = 97 470.2 grains of water\nrise 0.563209 degree F: 0.563209 x 97 470.2 / 7000 = 7.842299 lb degrees", TEAL),
 (3.35, "Quotient: 6067.114 / 7.842299 = 773.6397 (in air)", YELLOW), (1.9, "In vacuo: 773.640 x 0.998775 = 772.692", PINK)]
for y, tx, col in BOXES:
    bold = tx in ("Work of the weights", "Heat of the water, the copper and the brass")
    ax.text(5.0, y, tx, ha="center", va="center", fontsize=9.6 if bold else 8.3, color=col, fontweight="bold" if bold else "normal",
            bbox=dict(fc=CARD if not bold else BG, ec=GRID if not bold else "none", boxstyle="round,pad=0.4"))
for y0, y1 in ((10.5, 9.95), (8.85, 8.45), (7.35, 6.85), (5.85, 5.5), (4.3, 3.8), (2.8, 2.3)):
    ax.annotate("", xy=(5.0, y1), xytext=(5.0, y0), arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.0))
ax.text(5.0, 0.55, "Joule 1850, pp. 69 to 82: the chain of series 1 (water)", ha="center", fontsize=8.4, color=MUTED)
for s, m, air, vac, row in T9:
    y = 5 - s
    bx.plot([air, vac], [y, y], color=GRID, lw=1.2, zorder=1)
    bx.plot(air, y, "o", ms=8, mfc="none", mec=INK, mew=1.4, zorder=3)
    bx.plot(vac, y, "o", ms=9, color=ORANGE, zorder=4)
    bx.text(779.9, y + 0.33, f"{vac:g} in vacuo  (air {air:g})", fontsize=8.2, color=INK, ha="right", va="center", bbox=dict(fc=BG, ec="none", pad=0.8))
bx.axvline(772, color=BLUE, lw=1.0, ls=":"); bx.text(772.05, 4.55, "772 (the statement)", color=BLUE, fontsize=8.2, ha="left", va="bottom")
bx.axvline(778.17, color=YELLOW, lw=1.3, ls="--"); bx.text(778.1, 4.55, "778.17 (the modern value in this unit)", color=YELLOW, fontsize=8.2, ha="right", va="bottom")
bx.set_yticks([4, 3, 2, 1, 0]); bx.set_yticklabels(["1 water", "2 mercury", "3 mercury", "4 cast iron", "5 cast iron"], fontsize=8.8)
bx.set_xlim(770.5, 780); bx.set_ylim(-0.6, 5.1); bx.grid(axis="x", color=GRID, lw=0.5); plain(bx)
bx.set_xlabel("foot-pounds per pound per degree F: open circle in air, orange dot in vacuo (Table IX)", fontsize=8.8)
fig.tight_layout()
save(fig, "fig-paddle.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. weights1878: the five tables of 1878, the three weights of the print and other weights (15.424) to (15.427), (15.436).
printed("| 1 | 17 | 1/7.7 | 45.907 | 58°.46 | 772.72 |")
printed("| 2 | 15 | 1/8.3 | 48.803 | 54°.76 | 774.57 |")
printed("| 3 | 21 | 1/106 | 44.777 | 59°.98 | 773.136 |")
printed("| 4 | 6 | 1/43 | 14.355 | 58°.14 | 766.97 |")
printed("| 5 | 7 | 1/120 | 67.620 | 63°.14 | 773.99 |")
printed("Computed: $44.777^2\\sqrt{21}=9187.97$, $14.355^2\\sqrt6=504.76$ and $67.62^2\\sqrt7=12\\,097.60$.")
printed("the quotient is 773.467 both with the printed weights (sum 21 790.46) and with the computed weights; with 733.136 the quotient is 756.60")
printed("The chain is $773.467\\to773.369$ (a correction of $-0.098$) $\\to773.492$ (a correction of $+0.123$) $\\to772.55$.")
printed("The five tables run from 766.97 to 774.57, a range of 7.60, which is 0.98 per cent of 773")
printed("these are $n T^2=42\\,104.6$, 1236.4 and 32 007.3, against his weights 9187.97, 504.76 and 12 097.60. The weighted mean with $nT^2$ is 773.398, 0.07 below his 773.467; with $T^2$ alone it is 773.524; with equal weights it is 771.365.")
printed("The average of the first two is $(772.72+774.57)/2=773.645$")
T78 = [(1, 17, "1/7.7", 45.907, 772.72), (2, 15, "1/8.3", 48.803, 774.57), (3, 21, "1/106", 44.777, 773.136), (4, 6, "1/43", 14.355, 766.97), (5, 7, "1/120", 67.620, 773.99)]
W3 = [(t[3] ** 2 * math.sqrt(t[1]), t[4], t[3], t[1]) for t in T78[2:]]
for (w, e, T, nn), pw in zip(W3, (9187.97, 504.76, 12097.60)):
    near(w, pw, 0.006, "weight")
wm = lambda ws: sum(w * e for w, e in ws) / sum(w for w, e in ws)
near(wm([(w, e) for w, e, T, nn in W3]), 773.467, 5e-4, "weighted mean")
near(wm([(12097.7, 773.99), (504.76, 766.97), (9188, 773.136)]), 773.467, 5e-4, "weighted mean with the printed weights")
near(wm([(nn * T * T, e) for w, e, T, nn in W3]), 773.398, 5e-4, "weighted mean with n T^2")
near(wm([(T * T, e) for w, e, T, nn in W3]), 773.524, 5e-4, "weighted mean with T^2")
near(wm([(1, e) for w, e, T, nn in W3]), 771.365, 5e-4, "equal weights")
near((772.72 + 774.57) / 2, 773.645, 5e-4, "average of the first two")
near(773.467 - 0.098 + 0.123, 773.492, 1e-9, "773.492")
near(773.492 * 0.998782, 772.55, 6e-3, "772.55")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.6, 4.8), gridspec_kw={"width_ratios": [1.15, 1]})
for s, nn, share, rise, e in T78:
    y = 5 - s
    used = s >= 3
    wgt = {3: 9187.97, 4: 504.76, 5: 12097.60}.get(s)
    ax.plot(e, y, "o", ms=(6 + wgt / 12097.60 * 22) if used else 8, color=ORANGE if used else "none", mec=ORANGE, mew=1.6, zorder=3)
    note = f"table {s}: {e:g}, {nn} experiments, metallic friction {share}, mean rise {rise:g}" + (f"; weight {wgt:g}" if used else "; set aside by Joule")
    ax.text(765.6, y + 0.48, note, fontsize=8.2, color=INK, va="center", ha="left", bbox=dict(fc=BG, ec="none", pad=0.8))
ax.axvline(773.467, color=TEAL, lw=1.2, ls="--"); ax.text(773.6, -0.85, "weighted mean 773.467", color=TEAL, fontsize=8.4, ha="left", va="center")
ax.axvline(772.55, color=PINK, lw=1.0, ls=":"); ax.text(772.4, -0.85, "772.55", color=PINK, fontsize=8.4, ha="right", va="center")
ax.set_xlim(765.4, 779.5); ax.set_ylim(-1.2, 4.8); ax.set_yticks([]); ax.grid(axis="x", color=GRID, lw=0.5); noleft(ax)
ax.set_xlabel("foot-pounds per pound per degree F (size of the dot: weight of the print; open dot: set aside)", fontsize=8.6)
WR = [("Joule's weights\n(9188, 504.76, 12 097.7)", 773.467, TEAL), ("weights n T squared\n(42 104.6, 1236.4, 32 007.3)", 773.398, ORANGE),
      ("weights T squared", 773.524, VIOLET), ("equal weights", 771.365, PINK)]
for i, (lab, v, col) in enumerate(WR):
    y = len(WR) - 1 - i
    bx.plot(v, y, "o", ms=9, color=col, zorder=3)
    bx.text(v + 0.12, y + 0.3, f"{v:g}", fontsize=8.6, color=col, ha="left", va="center")
bx.axvline(772.55, color=PINK, lw=1.0, ls=":"); bx.text(772.55, 3.75, "772.55 final", fontsize=8.2, color=PINK, ha="center", va="bottom", bbox=dict(fc=BG, ec="none", pad=0.8))
bx.set_yticks(range(len(WR))); bx.set_yticklabels([w[0] for w in WR][::-1], fontsize=8.2)
bx.set_xlim(770.5, 775.3); bx.set_ylim(-0.6, 4.4); bx.grid(axis="x", color=GRID, lw=0.5); plain(bx)
bx.set_xlabel("mean of tables 3, 4 and 5 under four sets of weights", fontsize=8.8)
bx.text(770.6, -0.52, "773.467 to 773.369 (-0.098) to 773.492 (+0.123) to 772.55", fontsize=8.0, color=MUTED, ha="left", bbox=dict(fc=BG, ec="none", pad=0.8))
fig.tight_layout()
save(fig, "fig-weights1878.svg")

# ---------------------------------------------------------------------------------------------------------
# Fig. ten: the ten numbers of the chapter in one unit (15.428).
TEN = [  # (label, value in kgf m, percent as printed, colour, printed row)
 ("Mayer 1842: 365", 365.0, -14.51, TEAL, "| Mayer 365 | 1842, the paper | 365 | $-14.51$ per cent |"),
 ("Joule 1843: 838", 838 * FT, 7.69, ORANGE, "| Joule 838 | 1843, Cork | 838 × 0.54864 = 459.76 | $+7.69$ per cent |"),
 ("Joule 1845: 798", 798 * FT, 2.55, ORANGE, "| Joule 798 | 1845, air | 798 × 0.54864 = 437.81 | $+2.55$ per cent |"),
 ("Mayer 1845: 367", 367.0, -14.04, TEAL, "| Mayer 367 | 1845, the pamphlet | 367 | $-14.04$ per cent |"),
 ("Holtzmann 1845: 374", 374.0, -12.40, VIOLET, "| Holtzmann 374 | 1845 | 374 | $-12.40$ per cent |"),
 ("Joule 1849: 772", 772 * FT, -0.79, ORANGE, "| Joule 772 | 1849, the question of the paper | 772 × 0.54864 = 423.55 | $-0.79$ per cent |"),
 ("Joule 1850: 772.692", 772.692 * FT, -0.70, ORANGE, "| Joule 772.692 | 1850, Table IX | 772.692 × 0.54864 = 423.93 | $-0.70$ per cent |"),
 ("Regnault 1870: 436.08", 436.08, 2.14, BLUE, "| Regnault 436.08 | 1870, tome 3 | 436.08 | $+2.14$ per cent |"),
 ("Joule 1878: 772.55", 772.55 * FT, -0.72, ORANGE, "| Joule 772.55 | 1878, read 24 Jan | 772.55 × 0.54864 = 423.85 | $-0.72$ per cent |"),
 ("the letter of Carnot 1878: 425", 425.0, -0.45, BLUE, "| the letter 425 | 1878, 30 Nov | 425 | $-0.45$ per cent |"),
]
for lab, v, pc, col, row in TEN:
    printed(row)
    near(pct(v, JNIST), pc, 0.006, f"{lab} against the modern value")
printed("The numbers of Mayer and Holtzmann lie between 12.40 and 14.51 per cent below 426.935, and the 838 lies 7.69 per cent above it")
printed("The three numbers of Joule from 1849 to 1878, 423.55, 423.93 and 423.85, lie within 0.38 of each other, which is 0.09 per cent of 423.85")
near(423.93 - 423.55, 0.38, 0.0051, "0.38"); near(0.38 / 423.85 * 100, 0.09, 0.005, "0.09 per cent")
fig, ax = plt.subplots(figsize=(10.2, 5.2))
for r, (lab, v, pc, col, row) in enumerate(TEN):
    y = len(TEN) - 1 - r
    ax.plot([0, pc], [y, y], color=GRID, lw=1.3, zorder=1)
    ax.plot(pc, y, "o", ms=10, color=col, zorder=3)
    ax.text(pc + (0.5 if pc > 0 else -0.5), y, f"{'+' if pc > 0 else MINUS}{abs(pc):.2f}", va="center", ha="left" if pc > 0 else "right", fontsize=8.6, color=INK)
ax.axvline(0, color=YELLOW, lw=1.3, ls="--")
ax.set_yticks(range(len(TEN))); ax.set_yticklabels([t[0] for t in TEN][::-1], fontsize=8.8)
ax.set_xlim(-19, 12); ax.set_ylim(-0.7, len(TEN) - 0.3); ax.grid(axis="x", color=GRID, lw=0.5); plain(ax)
ax.set_xlabel("per cent against 426.935 kilogram-force metres per kilogram per degree C (the comparison value)", fontsize=9)
for lab, col in (("Mayer", TEAL), ("Holtzmann", VIOLET), ("Joule", ORANGE), ("Regnault and the letter", BLUE)):
    ax.plot([], [], "o", color=col, label=lab)
ax.legend(loc="lower right", fontsize=8.6, frameon=False)
fig.tight_layout()
save(fig, "fig-ten.svg")
print(f"{N_ASSERT} assertions")
print("PASS")
