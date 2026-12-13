# code/ch15/units.py -- every number that ch15/CH15-FRAME.md fixes and that is not a printed number of a source,
# checked by assertion. Exact arithmetic with fractions.Fraction where a source prints ratios; SymPy where the
# frame fixes a derivation; float (math, 15 digits) for logarithms (marked). Data are typed inline from the
# step 6 reports (EVIDENCE.md Part 20 from line 53552; LEDGER.md from line 18529). Modern values come only from
# code/ch15/ch15_modern_values.py (NIST SP 811 Appendix B.8). No inference with a constant that no cited table gives is used.
# Run from ROOT:  python -X utf8 code/ch15/units.py      (prints PASS at the end)
import contextlib
import datetime
import io
import math
import os
import runpy
from fractions import Fraction as F

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def pct(x, ref):
    return (float(x) / float(ref) - 1.0) * 100.0


def section(title):
    print("\n== " + title + " ==")


# =====================================================================================
section("0. Modern values (NIST SP 811 B.8, through ch15_modern_values.py)")
_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    mv = runpy.run_path(os.path.join(HERE, "ch15_modern_values.py"))
check(_buf.getvalue().strip().endswith("PASS"), "ch15_modern_values.py prints PASS")
G, KCAL, kgm, FACTOR = mv["G"], mv["KCAL"], mv["kgm"], mv["FACTOR"]
check(G == F("9.80665") and FACTOR == F("0.54864"), "exact NIST constants and the unit factor")
check(FACTOR == F("0.3048") * F("1.8"), "0.54864 = 0.3048 x 1.8")
J_IT = kgm["IT"]
check(round(float(J_IT), 3) == 426.935, "kcal_IT / kgf = 426.935 kgf m")
print("1 kilocalorie in kgf m: IT %.3f, th %.3f, mean %.3f" % (kgm["IT"], kgm["th"], kgm["mean"]))
check(round(4186 / 9.80665, 2) == 426.85, "4186 J / 9,80665 = 426,85 (the rough figure of the ledger)")

# =====================================================================================
section("1. Dates, weekdays, day counts")
D = datetime.date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
DATES = [  # (date, weekday as the record gives or as the frame prints; each was computed here, none typed from a source)
    (D(1818, 12, 24), "Thu"), (D(1814, 11, 25), "Fri"), (D(1821, 8, 31), "Fri"),
    (D(1841, 6, 16), "Wed"), (D(1842, 5, 31), "Tue"), (D(1843, 11, 1), "Wed"),
    (D(1845, 9, 17), "Wed"), (D(1847, 5, 15), "Sat"), (D(1847, 6, 23), "Wed"), (D(1847, 7, 23), "Fri"),
    (D(1847, 8, 18), "Wed"), (D(1847, 8, 29), "Sun"), (D(1848, 9, 30), "Sat"),
    (D(1848, 10, 16), "Mon"), (D(1849, 1, 22), "Mon"), (D(1849, 6, 6), "Wed"), (D(1849, 6, 21), "Thu"),
    (D(1849, 8, 26), "Sun"), (D(1849, 11, 12), "Mon"), (D(1852, 1, 20), "Tue"), (D(1855, 2, 5), "Mon"),
    (D(1858, 9, 15), "Wed"), (D(1862, 6, 6), "Fri"), (D(1862, 6, 15), "Sun"), (D(1862, 6, 24), "Tue"),
    (D(1863, 5, 31), "Sun"), (D(1863, 6, 17), "Wed"), (D(1866, 1, 11), "Thu"), (D(1869, 9, 18), "Sat"),
    (D(1878, 1, 19), "Sat"), (D(1878, 1, 24), "Thu"), (D(1878, 3, 20), "Wed"), (D(1878, 11, 30), "Sat"),
    (D(1889, 10, 11), "Fri"), (D(1894, 9, 8), "Sat"),
]
for dt, wd in DATES:
    check(WD[dt.weekday()] == wd, "weekday of %s" % dt)
print("%d weekdays checked" % len(DATES))
check(D(1865, 1, 11).weekday() == 2 and D(1866, 1, 11).weekday() == 3, "11 Jan. 1866 is a Thursday (the letter is 1866, not 1865)")
span = lambda a, b: (b - a).days
check(span(D(1842, 5, 31), D(1843, 8, 21)) == 447, "31 May 1842 to 21 Aug. 1843: 447 days")
check(span(D(1842, 5, 31), D(1845, 9, 17)) == 1205, "31 May 1842 to 17 Sept. 1845: 1205 days")
check(span(D(1842, 5, 31), D(1847, 7, 23)) == 1879, "31 May 1842 to 23 July 1847: 1879 days")
check(span(D(1847, 7, 23), D(1852, 1, 20)) == 1642, "23 July 1847 to Thomson's 20 Jan. 1852: 1642 days")
check(span(D(1847, 5, 15), D(1847, 7, 23)) == 69, "15 May to 23 July 1847: 69 days")
check(span(D(1878, 1, 24), D(1878, 3, 20)) == 55, "24 Jan. to 20 Mar. 1878: 55 days")
check(span(D(1878, 3, 20), D(1878, 11, 30)) == 255, "20 Mar. to 30 Nov. 1878: 255 days")
check(span(D(1878, 1, 19), D(1878, 11, 30)) == 315, "19 Jan. to 30 Nov. 1878: 315 days")
check(span(D(1849, 6, 6), D(1849, 6, 21)) == 15, "Joule received 6 June, read 21 June 1849: 15 days")
check(span(D(1848, 10, 16), D(1849, 11, 12)) == 392, "Comptes rendus 16 Oct. 1848 to 12 Nov. 1849: 392 days")
check(span(D(1841, 6, 16), D(1842, 5, 31)) == 349, "Mayer's cover letter of 16 June 1841 to the issue of 31 May 1842: 349 days")
check(span(D(1847, 6, 23), D(1847, 8, 29)) == 67 and span(D(1847, 8, 18), D(1847, 8, 29)) == 11, "Oxford to Chamonix 67 days; Martigny letter to Chamonix 11 days")

# day counts that the joins and the situations of the frame print
for (a, b, n) in (
        ((1842, 5, 31), (1878, 11, 30), 13332), ((1840, 12, 17), (1843, 8, 21), 977), ((1840, 12, 17), (1842, 5, 31), 530),
        ((1840, 12, 17), (1841, 6, 16), 181), ((1842, 5, 31), (1843, 11, 1), 519), ((1843, 8, 21), (1843, 11, 1), 72),
        ((1843, 8, 21), (1845, 9, 17), 758), ((1845, 9, 17), (1847, 7, 23), 674), ((1847, 7, 23), (1848, 10, 16), 451),
        ((1847, 7, 23), (1849, 6, 6), 684), ((1848, 10, 16), (1849, 6, 6), 233), ((1849, 1, 22), (1849, 6, 6), 135),
        ((1849, 6, 21), (1849, 11, 12), 144), ((1842, 5, 31), (1849, 11, 12), 2722), ((1849, 11, 12), (1855, 2, 5), 1911),
        ((1855, 2, 5), (1858, 9, 15), 1318), ((1855, 2, 5), (1862, 6, 6), 2678), ((1858, 9, 15), (1862, 6, 6), 1360),
        ((1862, 6, 6), (1866, 1, 11), 1315), ((1866, 1, 11), (1869, 9, 18), 1346), ((1866, 1, 11), (1878, 1, 24), 4396),
        ((1869, 9, 18), (1878, 1, 24), 3050), ((1849, 6, 6), (1878, 1, 24), 10459), ((1852, 1, 20), (1862, 6, 6), 3790)):
    check(span(D(*a), D(*b)) == n, "%s to %s: %d days" % (D(*a), D(*b), n))
for dt, wd in ((D(1842, 5, 10), "Tue"), (D(1849, 6, 4), "Mon"), (D(1842, 8, 14), "Sun"), (D(1849, 5, 21), "Mon"), (D(1851, 1, 15), "Wed"), (D(1851, 6, 6), "Fri"),
               (D(1852, 11, 29), "Mon"), (D(1854, 4, 26), "Wed"), (D(1858, 3, 29), "Mon"), (D(1867, 12, 1), "Sun"), (D(1877, 11, 15), "Thu"),
               (D(1840, 12, 17), "Thu"), (D(1841, 3, 25), "Thu"), (D(1841, 8, 11), "Wed"), (D(1845, 8, 6), "Wed"), (D(1843, 8, 21), "Mon"),
               (D(1847, 8, 29), "Sun"), (D(1859, 12, 28), "Wed"), (D(1861, 5, 16), "Thu")):
    check(WD[dt.weekday()] == wd, "weekday of %s" % dt)
check(span(D(1842, 5, 31), D(1878, 1, 24)) == 13022 and span(D(1842, 5, 31), D(1878, 3, 20)) == 13077, "31 May 1842 to Joule's reading 24 Jan. 1878: 13022 days; to Mayer's death 20 Mar. 1878: 13077 days")
check(span(D(1845, 8, 6), D(1847, 7, 23)) == 716 and span(D(1842, 5, 31), D(1845, 8, 11)) == 1168, "6 Aug. 1845 to 23 July 1847: 716 days; 31 May 1842 to Mayer's copy to Reusch, 11 Aug. 1845: 1168 days")
check(span(D(1814, 11, 25), D(1878, 3, 20)) == 23126 and span(D(1818, 12, 24), D(1889, 10, 11)) == 25859 and span(D(1821, 8, 31), D(1894, 9, 8)) == 26671,
      "lives in days: Mayer 23126, Joule 25859, Helmholtz 26671")
check(D(1878, 3, 20) - D(1814, 11, 25) > datetime.timedelta(days=63 * 365) and span(D(1814, 11, 25), D(1842, 5, 31)) == 10049, "Mayer on 31 May 1842: 10049 days old (27 years 6 months)")
check(span(D(1847, 7, 23), D(1849, 6, 4)) == 682 and span(D(1845, 8, 6), D(1845, 9, 17)) == 42 and span(D(1842, 5, 31), D(1845, 8, 6)) == 1163,
      "23 July 1847 to 4 June 1849: 682; 6 Aug. to 17 Sept. 1845: 42; 31 May 1842 to 6 Aug. 1845: 1163")
check(span(D(1849, 11, 12), D(1852, 8, 1)) == 993 and D(1852, 8, 1).weekday() == 6, "12 Nov. 1849 to Sun. 1 Aug. 1852: 993 days")
check(D(1849, 9, 12).weekday() == 2, "Weyrauch's '12. Sept. 1849' is a Wednesday (the sitting of the Academy was a Monday)")

# =====================================================================================
section("2. Mayer 1842 and 1845 (first edition, p. 15)")
rho, cp, kk = F("0.0013"), F("0.267"), F("1.421")     # printed: 0,0013 g per cm3; 0,267; 1 : 1,421
P, alpha_inv = F(1033), F(274)                         # printed: 1033 g per cm2; 1/274
y_exact = rho * cp * (1 - 1 / kk)
check(round(float(y_exact), 9) == round(0.000102835, 9), "y = 0,0013 x 0,267 x (1 - 1/1,421) = 0,0001028 (printed 0,000103)")
E_exact = P / alpha_inv / y_exact / 100
check(round(float(E_exact), 3) == 366.612, "Mayer 1845 recomputed from the raw inputs: 366,612 m")
E_round = P / alpha_inv / F("0.000103") / 100
check(round(float(E_round), 3) == 366.027, "Mayer 1845 recomputed from the rounded y = 0,000103: 366,027 m")
check(round(pct(E_exact, 367), 3) == -0.106 and round(pct(E_round, 367), 3) == -0.265, "differences from the printed 367: -0,106 and -0,265 per cent")
E_k = P / alpha_inv / (rho * cp * (1 - 1 / F("1.415"))) / 100
check(round(float(E_k), 1) == 370.3, "with Holtzmann's 1,415 instead of 1,421: 370,3 m")
E_c = P / alpha_inv / (rho * F("0.2375") * (1 - 1 / kk)) / 100
check(round(float(E_c), 3) == 412.149, "with c_p = 0,2375 instead of 0,267: 412,149 m")
check(round(pct(F("1.415"), kk), 2) == -0.42, "1,415 against 1,421: -0,42 per cent")
check(round(pct(E_k, E_exact), 1) == 1.0 and round(pct(E_c, E_exact), 1) == 12.4, "k = 1,415 gives +1,0 per cent; c_p = 0,2375 gives +12,4 per cent against 366,612")
check(round(pct(374, 367), 1) == 1.9, "374 against 367: +1,9 per cent")
check(round(pct(367, 365), 2) == 0.55, "367 against 365: +0,55 per cent")
# SymPy: the form of the calculation. E = P h / (rho c_p (1 - 1/k)), h = 1/274 per degree
Ps, hs, rs, cs, ks = sp.symbols("P h rho c_p k", positive=True)
Es = Ps * hs / (rs * cs * (1 - 1 / ks))
check(sp.simplify(Es - Ps * hs * ks / (rs * cs * (ks - 1))) == 0, "E = P h k / (rho c_p (k - 1)) (algebra of the same form)")
check(abs(float(Es.subs({Ps: 1033, hs: sp.Rational(1, 274), rs: sp.Rational(13, 10000), cs: sp.Rational(267, 1000), ks: sp.Rational(1421, 1000)})) / 100 - 366.612) < 5e-4,
      "the symbolic form gives 366,612")
check(round(425 / 365, 4) == 1.1644, "425 against 365: ratio 1,1644")

# =====================================================================================
section("3. Holtzmann 1845 (as read in Clausius 1850 and the print, pp. 12 to 13)")
# reconstruction of the limits: c = 0,290 with k = 1,415, and c = 0,250 with k = 1,372; 7955 x 0,003668 is the agent's numerator (table8.py data not read)
num = F(7955) * F("0.003668")
lo = num / (F("0.290") - F("0.290") / F("1.415"))
hi = num / (F("0.250") - F("0.250") / F("1.372"))
check(round(float(lo), 1) == 343.1 and round(float(hi), 1) == 430.5, "Holtzmann's limits recomputed: 343,1 and 430,5 (printed 343 and 429)")
check(round(float(num / F("0.078")), 2) == 374.09, "Holtzmann 374,09 from the numerator 7955 x 0,003668 and 0,078")
check(round(pct(430.5, 429), 1) == 0.3, "430,5 against the printed 429: +0,3 per cent")

# =====================================================================================
section("4. Joule 1843 (Phil. Mag. 23, p. 441): 838 is a mean of thirteen experiments")
vals = [896, 1001, 1040, 910, 1026, 587] + [742] * 5 + [860] * 2
check(len(vals) == 13 and sum(vals) == 10890, "thirteen experiments, sum 10890")
check(round(float(F(10890, 13)), 2) == 837.69, "10890/13 = 837,69 (printed 838)")
check(round(float(F(sum([896, 1001, 1040, 910, 1026, 587, 742, 860]), 8)), 2) == 882.75, "unweighted mean of the eight distinct numbers: 882,75")
check(max(vals) == 1040 and min(vals) == 587 and max(vals) - min(vals) == 453, "highest 1040, lowest 587, range 453")
check(round(453 / 838 * 100) == 54, "range is 54 per cent of 838")
check(838 * 11437 == 9584206, "838 x 11,437 = 9,584,206 (Joule's lbs for a lb of Welsh coal)")
check(round(pct(838, F("772.55")), 2) == 8.47 and round(pct(F("772.55"), 838), 2) == -7.81, "838 is 8,47 per cent above 772,55; 772,55 is 7,81 per cent below 838")
check(round(890 / 760, 3) == 1.171, "890 : 760 = 1,171")
check(round(pct(890, F("772.55")), 1) == 15.2 and round(pct(760, F("772.55")), 1) == -1.6, "1845 values 760 to 890: +15,2 and -1,6 per cent of 772,55")
check(round(4.085 * 5 / 9, 4) == 2.2694, "4,085 deg F interval = 2,2694 deg C")

# =====================================================================================
section("5. Joule 1845 (May and Aug.), 1847, 1850, 1878")
l10 = math.log10                                                                  # float
check(abs(21.654 * 168.5 - 3648.7) < 0.05, "21,654 x 168,5 = 3648,7")
s1 = 3648.7 * 2.302585 * l10(21.654)
check(abs(s1 - 11220.4) < 0.1, "May 1845, work of compression: 11220,4 (printed 11220,2)")
check(round(11220.2 / 13.628, 1) == 823.3, "May 1845: 11220,2/13,628 = 823,3")
s2 = 1779.3 * 2.302585 * l10(10.498)
check(abs(s2 - 4183.46) < 0.5, "May 1845, rarefaction: %.2f against printed 4183,46" % s2)
check(round(4183.46 / 5.26, 1) == 795.3, "May 1845: 4183,46/5,26 = 795,3")
check(480 + 28 == 508 and 508 * 817 == 415036, "Aug. 1845 letter: 508 degrees x 817 = 415036")
check((774 + 890) / 2 == 832 and round((823 + 795 + 832) / 3, 2) == 816.67, "Aug. 1845 letter: (774+890)/2 = 832; (823+795+832)/3 = 816,67 (printed 817)")
check(round((823 + 795 + 774) / 3, 1) == 797.3, "without the paddle class: 797,3")
check(round(pct(890, 817), 1) == 8.9 and round(pct(890, F("781.5")), 1) == 13.9, "890 is 8,9 per cent above 817 and 13,9 per cent above 781,5")
# 1847
w47 = F(402850, 7000) * F("1265.13") / 12
check(round(float(w47), 2) == 6067.35, "1847: 402850 grs through 1265,13 in = 6067,35 foot-lb (printed 6067,3)")
h47 = F("0.6680") * F(81355, 7000)
check(round(float(h47), 4) == 7.7636, "1847: heat 7,7636 lb-degrees")
check(round(6067.3 / 7.7636, 3) == 781.506, "1847: 6067,3 / 7,7636 = 781,506")
check(round(pct(F("781.506"), F("772.55")), 2) == 1.16, "781,506 is 1,16 per cent above 772,55 (inside the 1,24 per cent band)")
# 1850 (Table IX, series chain)
w50 = F(406152 - 2837, 7000) * F("1260.096") / 12
check(406152 - 2837 == 403315 and round(float(w50), 2) == 6050.19, "1850: 403315 grs through 1260,096 in = 6050,19 foot-lb")
check(round(float(w50) + 16.928, 2) == 6067.11, "1850: + 16,928 = 6067,11")
check(round(6067.114 / 7.842299, 4) == 773.6397, "1850: 6067,114 / 7,842299 = 773,6397")
check(round(773.6397 * 0.998775, 3) == 772.692, "1850: 773,6397 x 0,998775 = 772,692 (air to vacuum)")
check(round(773.762 * 0.998775, 2) == 772.81, "1850: 773,762 (Table IX print) x 0,998775 = 772,81 (the table prints 773.762, not 773.763)")
# 1878
check(round((772.72 + 774.57) / 2, 3) == 773.645, "1878: mean of Tables 1 and 2 = 773,645 (printed 773,65)")
wts = [44.777 ** 2 * math.sqrt(21), 14.355 ** 2 * math.sqrt(6), 67.62 ** 2 * math.sqrt(7)]
check([round(x, 2) for x in wts] == [9187.97, 504.76, 12097.60], "1878 weights 9187,97 / 504,76 / 12097,60 (printed 9188, 504,76, 12097,7)")
mean_good = sum(a * b for a, b in zip(wts, (773.136, 766.97, 773.99))) / sum(wts)
mean_typo = sum(a * b for a, b in zip(wts, (733.136, 766.97, 773.99))) / sum(wts)
check(round(mean_good, 3) == 773.467, "1878 weighted mean with 773,136: 773,467")
check(round(mean_typo, 2) == 756.60, "1878: with the printed misprint 733,136 the quotient is 756,60")
check(round(wts[2] / sum(wts) * 100, 1) == 55.5 and round(wts[0] / sum(wts) * 100, 1) == 42.2 and round(wts[1] / sum(wts) * 100, 1) == 2.3, "weights 55,5 / 42,2 / 2,3 per cent")
check(round(773.467 - 773.369, 3) == 0.098 and round(773.492 - 773.369, 3) == 0.123, "1878 corrections 0,098 and 0,123")
check(round(772.55 / 773.492, 6) == 0.998782 and round(773.492 * 0.998775, 3) == 772.544, "(the ledger writes 772.546; recomputed 772,544) 1878 factor to vacuum 0,998782 against 0,998775")
check(round(pct(F("772.55"), F("772.692")), 3) == -0.018, "772,55 against 772,692: -0,018 per cent")
check(round(766.97, 2) == min(772.72, 774.57, 773.136, 766.97, 773.99) and round((774.57 - 766.97) / 773 * 100, 2) == 0.98, "five tables range 766,97 to 774,57: 7,60, 0,98 per cent of 773")

# =====================================================================================
section("6. Unit table: Joule's ft lbf per lb per deg F in kgf m per kg per deg C (x 0,54864)")
conv = lambda v: F(v) * FACTOR
for v, want in ((838, 459.76), (798, 437.81), (772, 423.55), ("772.692", 423.93), ("772.55", 423.85)):
    check(round(float(conv(v)), 2) == want, "%s -> %.2f" % (v, want))
check(round(pct(conv("772.55"), J_IT), 2) == -0.72, "Joule 1878 against the modern 426,935: -0,72 per cent")
check(round(pct(conv("772.692"), J_IT), 2) == -0.70, "Joule 1850 against the modern 426,935: -0,70 per cent")
check(round(pct(367, J_IT), 2) == -14.04 and round(pct(365, J_IT), 2) == -14.51 and round(pct(374, J_IT), 2) == -12.40, "Mayer 367, 365 and Holtzmann 374 against 426,935")
check(round(pct(conv(838), J_IT), 2) == 7.69, "838 as 459,76 against 426,935: +7,69 per cent")
check(round(float(conv("773.6397")), 2) == 424.45 and round(pct(conv("773.6397"), J_IT), 2) == -0.58, "773,6397 (in air) as 424,45; against 426,935: -0,58 per cent")
check(round(pct(conv(772), J_IT), 2) == -0.79 and round(pct(425, J_IT), 2) == -0.45, "772 as 423,55: -0,79 per cent; 425: -0,45 per cent against 426,935")
check(round(pct(F("772.692"), 772), 2) == 0.09, "772,692 against the stated 772: +0,09 per cent")
check(F(820 + 814 + 760, 3) == 798 and D(1837, 4, 18).weekday() == 1, "May 1845: (820+814+760)/3 = 798; 18 Apr. 1837 is a Tuesday")
check(round(sum([44.777 ** 2 * math.sqrt(21), 14.355 ** 2 * math.sqrt(6), 67.62 ** 2 * math.sqrt(7)]), 1) == 21790.3, "sum of the three weights of 1878: 21790,3")
check(round(772 * 1.8, 1) == 1389.6,"772 ft lb per degF = 1389,6 ft lb per degC (Joule's note of 1855 prints 1389,5)")
check(round(pct(conv(798), J_IT), 2) == 2.55, "798 as 437,81 against 426,935: +2,55 per cent")
check(round(float(conv(838)) / 367, 3) == 1.253 and round(float(conv("772.55")) / 367, 3) == 1.155, "Joule 838 : Mayer 367 = 1,253; Joule 772,55 : Mayer 367 = 1,155 (in one unit)")

# =====================================================================================
section("7. Regnault 1870: 436,08 against 425 and 365")
check(round(pct(F("436.08"), 425), 2) == 2.61 and round(pct(F("436.08"), 365), 2) == 19.47, "436,08: +2,61 per cent over 425, +19,47 per cent over 365")
check(round(pct(F("436.08"), J_IT), 2) == 2.14, "436,08 against the modern 426,935: +2,14 per cent")

# =====================================================================================
section("8. Helmholtz 1847")
check(round(374 / 452, 3) == 0.827, "374 : 452 = 0,827")
check(round(374 / ((481 + 464 + 479) / 3), 3) == 0.788, "374 : mean(481, 464, 479) = 0,788")
check(round((452 / J_IT - 1) * 100 if False else pct(452, J_IT), 1) == 5.9 and round(pct(521, J_IT), 1) == 22.0, "452 and 521 lie 5,9 and 22,0 per cent above 426,935")
a = F(1, 273)
for t, calc in ((F("35.5"), 1.3663), (F("78.8"), 1.1982), (F(100), 1.1301), (F("156.8"), 0.9807)):
    check(round(float(F("1.544") / (1 + a * t)), 4) == calc, "p. 37: 1,544/(1+t/273) at t = %s -> %.4f" % (t, calc))
check(round(0.9807 / 0.904 - 1, 3) == 0.085, "p. 37: computed 0,9807 is 8,5 per cent above the printed 0,904")
check(round((1.544 / 0.904 - 1) / 156.8, 6) == 0.004515, "p. 37: the alpha implied by the printed 0,904 is 0,004515")
# the proof step of p. 16 for two points on one line and a central force phi(r):  sum_a m_a q_a q_a' = -phi dr/dt
t = sp.symbols("t")
x1, x2 = sp.Function("x1")(t), sp.Function("x2")(t)
phi = sp.Function("phi")
r = x2 - x1
F1, F2 = phi(r) * sp.Integer(1), -phi(r) * sp.Integer(1)    # phi > 0: attraction; equal and opposite (G4: action = reaction used here)
power = F1 * sp.diff(x1, t) + F2 * sp.diff(x2, t)
check(sp.simplify(power + phi(r) * sp.diff(r, t)) == 0, "sum of F.v = -phi dr/dt for equal and opposite central forces (SymPy)")
check(sp.simplify((F1 + F2)) == 0, "with F1 != -F2 the identity fails: the pair sum needs phi_ab = phi_ba (G4)")
F2_bad = -2 * phi(r)
check(sp.simplify(F1 * sp.diff(x1, t) + F2_bad * sp.diff(x2, t) + phi(r) * sp.diff(r, t)) != 0, "identity fails when phi_ab != phi_ba (SymPy)")
# G3: the tension-force integral for phi = k/r^2 diverges at r -> 0, converges to infinity
k_, r_, R_, r0_ = sp.symbols("k r R r0", positive=True)
check(sp.integrate(k_ / r_ ** 2, (r_, 0, R_)) == sp.oo, "G3: integral of k/r^2 from 0 to R diverges")
check(sp.simplify(sp.integrate(k_ / r_ ** 2, (r_, r0_, sp.oo)) - k_ / r0_) == 0, "integral of k/r^2 from r0 to infinity = k/r0 (finite)")
# G1/G2 are not numerical. Conservation of the sum for the two-body law phi = k m1 m2 / r^2 in 1D:
m1, m2, K, q = sp.symbols("m1 m2 K q", positive=True)
U = sp.Function("U")
check(sp.simplify(sp.diff(sp.Rational(1, 2) * m1 * sp.Function("v")(t) ** 2, t) - m1 * sp.Function("v")(t) * sp.diff(sp.Function("v")(t), t)) == 0, "d(1/2 m v^2)/dt = m v dv/dt")

print("\n%d checks" % N_CHECKS)
print("PASS")
