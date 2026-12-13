# code/ch13/ep138_numbers.py -- the numbers and dates of episode 13.8 (the prints of 1837 and 1843, Clausius 1850, 1858 to 1864).
# Standard library only (it runs ep137_numbers.py, which needs SymPy). Printed data are typed from page images read for this episode (see the notes of the episode).
# Run from the book root:  python -X utf8 -I code/ch13/ep138_numbers.py   (prints PASS at the end)
import contextlib
import io
import math
import os
import runpy
from datetime import date
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.abspath("code/ch13")
N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def pct(x, ref):
    return (float(x) / float(ref) - 1.0) * 100.0


def quiet(path):
    b = io.StringIO()
    with contextlib.redirect_stdout(b):
        g = runpy.run_path(path)
    return g, b.getvalue()


mv, out = quiet(os.path.join(HERE, "ch13_modern_values.py"))
check(out.strip().endswith("PASS"), "ch13_modern_values.py prints PASS")
J_IT, J_TH, J_MEAN = mv["kgm"]["IT"], mv["kgm"]["th"], mv["kgm"]["mean"]
e7, out7 = quiet(os.path.join(HERE, "ep137_numbers.py"))
check(out7.strip().endswith("PASS"), "ep137_numbers.py prints PASS")
rows, row_invC = e7["rows"], e7["row_invC"]
INT_LO, INT_HI = e7["inter_lo"], e7["inter_hi"]
print("common interval of closing pressures (ep137):", round(float(INT_LO), 1), "to", round(float(INT_HI), 1))
check(round(float(INT_LO), 1) == 10312.8 and round(float(INT_HI), 1) == 10333.5, "interval 10 312.8 to 10 333.5 (13.7)")

# ---------------------------------------------------------------- A. the four prints of the two values
print("\n== A. the two values of 1/C at 100 and 156,8 degrees in the four places ==")
water = {"1834 p. 183": F("1.115"), "1834 p. 185 right": F("1.106"), "1837 English p. 372": F("1.106"), "1843 German p. 580": F("1.115")}
turp = {"1834 p. 183": F("1.076"), "1834 p. 185 right": F("1.078"), "1837 English p. 372": F("1.078"), "1843 German p. 580": F("1.076")}
check(water["1837 English p. 372"] == water["1834 p. 185 right"] and water["1843 German p. 580"] == water["1834 p. 183"], "water: English = p. 185, German = p. 183")
check(turp["1837 English p. 372"] == turp["1834 p. 185 right"] and turp["1843 German p. 580"] == turp["1834 p. 183"], "turpentine: English = p. 185, German = p. 183")
dw = pct(F("1.115"), F("1.106")); dt = pct(F("1.078"), F("1.076"))
print("1,115 against 1,106: %.2f per cent; 1,078 against 1,076: %.2f per cent" % (dw, dt))
check(round(dw, 2) == 0.81 and round(dt, 2) == 0.19, "0.81 and 0.19 per cent")
check(round(float(F("1.115") - F("1.106")), 3) == 0.009 and round(float(F("1.078") - F("1.076")), 3) == 0.002, "differences 0,009 and 0,002")
left = [F("1.586"), F("1.292"), F("1.142"), F("1.102"), F("1.072")]   # p. 185 left column = p. 372 left = p. 580 left
check(len(left) == 5, "five left-column values")

# ---------------------------------------------------------------- B. closing pressures
print("\n== B. closing pressures of the two values (the p. 183 rows, ep137 formula) ==")


def closing(name, val):
    x = rows[name]
    return val * F(10230) / row_invC(F(10230), x)


cw115, cw106 = closing("water", F("1.115")), closing("water", F("1.106"))
ct076, ct078 = closing("turpentine", F("1.076")), closing("turpentine", F("1.078"))
for lab, v in (("water 1,115", cw115), ("water 1,106", cw106), ("turpentine 1,076", ct076), ("turpentine 1,078", ct078)):
    print("  %-17s p = %.1f   inside the common interval: %s   from 10230: %+.2f per cent" % (lab, float(v), INT_LO < v < INT_HI, pct(v, 10230)))
check(round(float(cw115), 1) == 10319.4, "water 1,115 closes at 10 319.4")
check(round(float(cw106), 1) == 10236.1 and abs(pct(cw106, 10230)) < 0.1 and round(pct(cw106, 10230), 2) == 0.06, "water 1,106 closes at 10 236.1, 0.06 per cent from 10230")
check(INT_LO < cw115 < INT_HI and not (INT_LO < cw106 < INT_HI), "1,115 inside, 1,106 outside")
check(INT_LO < ct076 < INT_HI and not (INT_LO < ct078 < INT_HI) and ct078 > INT_HI, "1,076 inside, 1,078 outside (above)")
check(round(float(ct076), 1) == 10325.3 and round(float(ct078), 1) == 10344.5, "turpentine 1,076 closes at 10 325.3; 1,078 at 10 344.5")
print("  turpentine 1,078: %.1f" % float(ct078))
r1 = [round(float(row_invC(F(10230), rows[n])), 4) for n in rows]
check(r1 == [1.3531, 1.1968, 1.1053, 1.0661], "rows at 10230 (13.7)")
# the printed 1,106 is 0.06 per cent above the water row at 10230 (1.1053); 1,078 is 1.1 per cent above the turpentine row (1.0661)
check(round(pct(F("1.106"), row_invC(F(10230), rows["water"])), 2) == 0.06 and round(pct(F("1.078"), row_invC(F(10230), rows["turpentine"])), 2) == 1.12, "1,106 is 0.06, 1,078 is 1.12 per cent above the rows at 10230")

# ---------------------------------------------------------------- C. Clausius 1850
print("\n== C. Clausius 1850, Table I (read by the writer of ch17; not reopened here) ==")
C17 = [F("0.733"), F("0.828"), F("0.897"), F("0.930")]
invs = {"p. 183": [F("1.365"), F("1.208"), F("1.115"), F("1.076")], "p. 185 right": [F("1.365"), F("1.208"), F("1.106"), F("1.078")]}
for k, v in invs.items():
    print("  1/x, %s: %s" % (k, [round(float(1 / x), 4) for x in v]))
check([round(float(1 / x), 3) for x in invs["p. 183"]] == [0.733, 0.828, 0.897, 0.929], "p. 183 inverses round to 0,733 0,828 0,897 and 0,929")
check([round(float(1 / x), 3) for x in invs["p. 185 right"]] == [0.733, 0.828, 0.904, 0.928], "p. 185 right inverses: 0,733 0,828 0,904 0,928")
check(round(float(1 / F("1.115")), 3) == 0.897 and round(float(1 / F("1.106")), 3) != 0.897, "0,897 is the inverse of 1,115, not of 1,106")
hit = [x for x in (F(k, 1000) for k in range(1000, 1300)) if round(float(1 / x), 3) == 0.930]
print("  three-decimal values x with round(1/x, 3) = 0,930:", [float(x) for x in hit])
check(hit == [F("1.075")], "only 1,075 gives 0,930")
check(round(float(1 / F("1.075")), 4) == 0.9302 and F("1.075") not in (F("1.076"), F("1.078")), "1/1,075 = 0.9302; 1,075 is not printed in either place")
check(round(float(1 / F("1.076")), 5) == 0.92937, "1/1,076 = 0.92937 (13.326)")
# ratios
for lab, v in (("p. 183", [F("1.365"), F("1.208"), F("1.115"), F("1.076")]), ("1,106 at 100", [F("1.365"), F("1.208"), F("1.106"), F("1.076")])):
    print("  ratios 1/C(35,5)/1/C(t), %s: %s" % (lab, [round(float(v[0] / x), 4) for x in v]))
rat183 = [round(float(F("1.365") / x), 3) for x in (F("1.365"), F("1.208"), F("1.115"), F("1.076"))]
check(rat183 == [1.0, 1.13, 1.224, 1.269], "ratios from p. 183: 1; 1.130; 1.224; 1.269")
check(round(float(F("1.365") / F("1.106")), 3) == 1.234, "ratio with 1,106: 1.234")
check([round(float(x / C17[0]), 2) for x in C17] == [1.0, 1.13, 1.22, 1.27], "Clausius ratios from his C: 1; 1,13; 1,22; 1,27")
check(round(float(F("1.365") / F("1.115")), 2) == 1.22 and round(float(F("1.365") / F("1.106")), 2) == 1.23, "1,22 follows from 1,115; 1,23 from 1,106")
check(round(float(F("1.365") / F("1.078")), 2) == 1.27 and round(float(F("1.365") / F("1.076")), 2) == 1.27, "the fourth ratio is 1,27 with either turpentine value")
Th = [F("0.728"), F("0.814"), F("0.855"), F("0.952")]       # Clausius Table I, "C nach Thomson", as the record reads it
check([round(float(x / Th[0]), 2) for x in Th] == [1.0, 1.12, 1.17, 1.31], "Thomson's ratios as Clausius prints: 1; 1,12; 1,17; 1,31")
check(Th[3] > C17[3] and Th[0] < C17[0], "Thomson's C is 0,728 and 0,952 where Clapeyron's is 0,733 and 0,930")

# ---------------------------------------------------------------- D. dates
print("\n== D. dates ==")
DAY = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
wd = lambda d: DAY[d.weekday()]
reech, listing, elect, laboul = date(1858, 1, 11), date(1858, 3, 15), date(1858, 3, 22), date(1858, 4, 19)
dead, pref, minutes, letter = date(1864, 1, 28), date(1837, 6, 29), date(1832, 12, 31), date(1878, 11, 30)
for lab, d, w in (("Reech's note", reech, "Monday"), ("list of the Section", listing, "Monday"), ("election", elect, "Monday"),
                  ("Laboulaye", laboul, "Monday"), ("death", dead, "Thursday"), ("preface 1837", pref, "Thursday")):
    print("  %s: %s %s" % (lab, d, wd(d)))
    check(wd(d) == w, lab + " is a " + w)
check((elect - minutes).days == 9212, "31 Dec. 1832 to 22 Mar. 1858: 9212 days")
y, d0 = 25, date(1857, 12, 31)
check((elect - d0).days == 81 and date(1832 + y, 12, 31) == d0, "25 years and 81 days")
check(1858 - 1832 == 26, "26 by the years")
check((elect - reech).days == 70 and (elect - listing).days == 7 and (laboul - elect).days == 28, "70 days (Reech to election), 7 (list to election), 28 (election to Laboulaye)")
check((dead - elect).days == 2138, "election to death: 2138 days")
check(date(1863, 3, 22) < dead and (dead - date(1863, 3, 22)).days == 312, "5 years and 312 days")
check((letter - elect).days == 7558 and (letter - dead).days == 5420, "22 Mar. 1858 to 30 Nov. 1878: 7558 days; 28 Jan. 1864 to 30 Nov. 1878: 5420 days")
print("  22 Mar. 1858 to 30 Nov. 1878: %d days; 28 Jan. 1864 to 30 Nov. 1878: %d days" % ((letter - elect).days, (letter - dead).days))
check(wd(letter) == "Saturday", "30 Nov. 1878 is a Saturday")
check((listing - reech).days == 63, "11 Jan. to 15 Mar. 1858: 63 days")
check(25 * 365 + 6 == 9131 and sum(1 for yy in range(1833, 1858) if yy % 4 == 0) == 6 and 31 + 28 + 22 == 81 and 9131 + 81 == 9212, "9125 + 6 leap days = 9131; 31 + 28 + 22 = 81; 9212")
check(date(1878, 3, 22) < letter and (letter - date(1878, 3, 22)).days == 253 and date(1878, 1, 28) < letter and (letter - date(1878, 1, 28)).days == 306, "20 years 253 days; 14 years 306 days")
check(round(0.929 / 0.733, 2) == 1.27 and round(0.930 / 0.733, 2) == 1.27, "0,929 and 0,930 both give the ratio 1,27")
check(1843 - 1837 == 6 and 1858 - 1843 == 15 and 1858 - 1834 == 24 and 1850 - 1834 == 16, "year gaps 6, 15, 24, 16")

# ---------------------------------------------------------------- E. the vote
print("\n== E. the vote of 22 March 1858 ==")
votes = {"Clapeyron": 43, "Barre de Saint-Venant": 12, "Foucault": 3, "Phillips": 2}
check(sum(votes.values()) == 60, "43 + 12 + 3 + 2 = 60")
share = 43 / 60 * 100
print("  Clapeyron %.1f per cent" % share)
check(round(share, 1) == 71.7 and 43 > 60 // 2, "71.7 per cent; more than half of 60")
check(round(12 / 60 * 100, 1) == 20.0 and 43 - 12 == 31, "Saint-Venant 20.0 per cent; margin 31 votes")

# ---------------------------------------------------------------- F. Laboulaye
print("\n== F. Laboulaye, Comptes rendus 46 p. 773 (19 April 1858) ==")
check(F(125) * F(112, 100) == 140, "125 + 12 per cent = 140")
lab = {113: None, 125: None, 140: None, 430: None}
for v in lab:
    print("  %d against %.2f (IT): %+.1f per cent; th %+.1f; mean %+.1f" % (v, float(J_IT), pct(v, J_IT), pct(v, J_TH), pct(v, J_MEAN)))
check(round(pct(113, J_IT), 1) == -73.5 and round(pct(125, J_IT), 1) == -70.7 and round(pct(140, J_IT), 1) == -67.2 and round(pct(430, J_IT), 1) == 0.7, "-73.5, -70.7, -67.2, +0.7 per cent")
check(round(113 / float(J_IT) * 100, 1) == 26.5 and round(125 / float(J_IT) * 100, 1) == 29.3 and round(140 / float(J_IT) * 100, 1) == 32.8, "26.5, 29.3, 32.8 per cent of 426.93")
check(round(430 / 140, 2) == 3.07 and round(float(J_IT) / 140, 2) == 3.05, "430/140 = 3.07; 426.93/140 = 3.05")
check(round(pct(430, J_TH), 1) == 0.8 and round(pct(430, J_MEAN), 1) == 0.6, "430 against th and mean: +0.8 and +0.6 per cent")

# ---------------------------------------------------------------- G. Suerman 1837, p. 491
print("\n== G. Suerman, Annalen 41, pp. 491 to 492 ==")
A, B = F("0.5139"), F("0.7998")
lg = math.log10(760)
g_print = float(A) - float(B) * lg
g_fix = float(A) - float(B) / 10 * lg
print("  0,5139 - 0,7998 log10 760 = %.4f ; with 0,07998: %.4f ; printed 0,2835" % (g_print, g_fix))
check(round(lg, 4) == 2.8808, "log10 760 = 2.8808")
check(round(g_print, 3) == -1.790, "the printed coefficients give -1.790 at p = 760")
check(round(g_fix, 4) == 0.2835, "with 0,07998 the result is 0.2835, the printed value")
check(abs(g_fix - 0.2835) < 0.00005, "within one unit of the last digit")
check(round(g_fix - 0.2669, 4) == 0.0166, "0,2835 is 0,0166 above the 0,2669 of the power law at 760")
tab = {760: 0.2669, 700: 0.2734, 650: 0.2794, 600: 0.2860, 550: 0.2935, 500: 0.3018, 450: 0.3111, 400: 0.3222, 350: 0.3350, 300: 0.3505}
dev = {p: 0.2669 * (760 / p) ** (1 / 3.41) - g for p, g in tab.items()}
print("  power law 0,2669 (760/p)^(1/3,41) minus the printed table:", {p: round(d, 5) for p, d in dev.items()})
check(all(abs(d) < 0.00007 for q, d in dev.items() if q != 450) and round(dev[450], 5) == 0.00014, "nine of ten printed rows follow the power law to 0,00007; the printed row 450 is 0,00014 below the law (printed 0,3111, law 0,3112)")
check(round(0.3505 / 0.2669, 4) == 1.3132 and round(0.5139 - 0.07998 * math.log10(300), 4) == 0.3158, "at 300: table 0,3505; log law (0,07998) 0.3158")
check(round(float(F("0.0070")) / float(A) * 100, 1) == 1.4, "the stated error of A is 1.4 per cent of A")

print("\nChecks:", N)
print("PASS")
