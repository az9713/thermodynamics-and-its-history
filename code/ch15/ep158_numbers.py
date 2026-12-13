# code/ch15/ep158_numbers.py -- every number of episode 15.8 (Karlsruhe, London and Paris, 1858 to 1878) that is not a printed number.
# Sections: A dates, weekdays and day counts; B the two tables of 1878 that were read on the page images (IV and V), their means and the formula of the head;
# C the weights of Joule and the weighted mean; D the weights as a theorem (inverse variance), with the spread of the rows of Tables IV and V; E the chain to the final value;
# F the numbers of the chapter in one unit against the modern value; G the lives; H the closing comparisons; I the check total.
# Data typed inline from the page images read for this episode (Phil. Trans. 169 pp. 381, 382, 383; Weyrauch pp. 366, 368, 369, 374) and from the record (EVIDENCE.md 54269 to 54285).
# Run from the book root:  python -X utf8 -I code/ch15/ep158_numbers.py     (prints PASS at the end). Needs sympy (only §D).
from datetime import date as D
from fractions import Fraction as F
import math
import statistics as st
import sympy as sp

N = 0


def chk(label, cond):
    global N
    N += 1
    assert cond, "FAILED: " + label


def pct(x, ref):
    return (float(x) / float(ref) - 1.0) * 100.0


def r(x, n):
    return round(float(x), n)


WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
days = lambda a, b: (b - a).days
FAC = F("0.3048") * F(18, 10)
MODERN = F(41868, 10) / F("9.80665")            # kcal_IT / kgf: 426.935 (NIST SP 811 B.8; the same value as code/ch15/ch15_modern_values.py)
chk("0 factor 0.54864 and modern value 426.935", FAC == F("0.54864") and r(MODERN, 3) == 426.935)

# ---------------------------------------------------------------- A dates
d = D
dates = (("Mon 29 Mar 1858", d(1858, 3, 29), "Mon"), ("Tue 6 Apr 1858", d(1858, 4, 6), "Tue"), ("Wed 15 Sep 1858", d(1858, 9, 15), "Wed"),
         ("Thu 16 Sep 1858", d(1858, 9, 16), "Thu"), ("Fri 17 Sep 1858", d(1858, 9, 17), "Fri"), ("Mon 5 Feb 1855", d(1855, 2, 5), "Mon"),
         ("Fri 6 Jun 1862", d(1862, 6, 6), "Fri"), ("Sun 15 Jun 1862", d(1862, 6, 15), "Sun"), ("Tue 24 Jun 1862", d(1862, 6, 24), "Tue"),
         ("Sun 31 May 1863", d(1863, 5, 31), "Sun"), ("Wed 17 Jun 1863", d(1863, 6, 17), "Wed"), ("Sun 17 Jul 1864", d(1864, 7, 17), "Sun"),
         ("Thu 30 Dec 1858", d(1858, 12, 30), "Thu"),
         ("Mon 18 Jul 1864", d(1864, 7, 18), "Mon"), ("Mon 22 Aug 1864", d(1864, 8, 22), "Mon"), ("Thu 11 Jan 1866", d(1866, 1, 11), "Thu"),
         ("Sat 18 Sep 1869", d(1869, 9, 18), "Sat"), ("Thu 15 Nov 1877", d(1877, 11, 15), "Thu"),
         ("Thu 24 Jan 1878", d(1878, 1, 24), "Thu"), ("Sat 19 Jan 1878", d(1878, 1, 19), "Sat"), ("Wed 20 Mar 1878", d(1878, 3, 20), "Wed"),
         ("Sat 30 Nov 1878", d(1878, 11, 30), "Sat"), ("Mon 5 Jun 1848", d(1848, 6, 5), "Mon"),
         ("Tue 31 May 1842", d(1842, 5, 31), "Tue"))
for lab, x, wd in dates:
    chk("A %s" % lab, WD[x.weekday()] == wd)
a1855, a1858, l1858 = d(1855, 2, 5), d(1858, 9, 15), d(1858, 3, 29)
chk("A 1318 days from 5 Feb 1855 to 15 Sep 1858", days(a1855, a1858) == 1318)
chk("A 8 days from 29 Mar to 6 Apr 1858; 170 days from 29 Mar to 15 Sep 1858", days(l1858, d(1858, 4, 6)) == 8 and days(l1858, a1858) == 170)
chk("A 9 days from 6 Jun to 15 Jun 1862 and 9 more to 24 Jun", days(d(1862, 6, 6), d(1862, 6, 15)) == 9 and days(d(1862, 6, 15), d(1862, 6, 24)) == 9)
chk("A 1360 days from 15 Sep 1858 to 6 Jun 1862 (1358 from 17 Sep)", days(a1858, d(1862, 6, 6)) == 1360 and days(d(1858, 9, 17), d(1862, 6, 6)) == 1358)
chk("A 1315 days from 6 Jun 1862 to 11 Jan 1866; 2678 days from 5 Feb 1855 to 6 Jun 1862",
    days(d(1862, 6, 6), d(1866, 1, 11)) == 1315 and days(a1855, d(1862, 6, 6)) == 2678)
chk("A 1346 days from 11 Jan 1866 to 18 Sep 1869", days(d(1866, 1, 11), d(1869, 9, 18)) == 1346)
chk("A 4396 days from 11 Jan 1866 to 24 Jan 1878 and 3050 from 18 Sep 1869", days(d(1866, 1, 11), d(1878, 1, 24)) == 4396 and days(d(1869, 9, 18), d(1878, 1, 24)) == 3050)
chk("A 55 days from 24 Jan to 20 Mar 1878; 255 days from 20 Mar to 30 Nov 1878; 315 days from 19 Jan to 30 Nov 1878",
    days(d(1878, 1, 24), d(1878, 3, 20)) == 55 and days(d(1878, 3, 20), d(1878, 11, 30)) == 255 and days(d(1878, 1, 19), d(1878, 11, 30)) == 315)
chk("A 70 days from receipt (15 Nov 1877) to reading (24 Jan 1878)", days(d(1877, 11, 15), d(1878, 1, 24)) == 70)
chk("A 13 332 days from 31 May 1842 to 30 Nov 1878; 13 022 to 24 Jan 1878; 13 077 to 20 Mar 1878",
    days(d(1842, 5, 31), d(1878, 11, 30)) == 13332 and days(d(1842, 5, 31), d(1878, 1, 24)) == 13022 and days(d(1842, 5, 31), d(1878, 3, 20)) == 13077)
chk("A 11 135 days from 5 Jun 1848 to 30 Nov 1878; 10 825 to 24 Jan 1878; 133 days from 5 Jun to 16 Oct 1848",
    days(d(1848, 6, 5), d(1878, 11, 30)) == 11135 and days(d(1848, 6, 5), d(1878, 1, 24)) == 10825 and days(d(1848, 6, 5), d(1848, 10, 16)) == 133)
chk("A 35 days from Mon 18 Jul 1864 to Mon 22 Aug 1864", days(d(1864, 7, 18), d(1864, 8, 22)) == 35)
chk("A 341 days from 24 Jun 1862 to 31 May 1863; 350 from 15 Jun 1862; 17 days from 31 May to 17 Jun 1863",
    days(d(1862, 6, 24), d(1863, 5, 31)) == 341 and days(d(1862, 6, 15), d(1863, 5, 31)) == 350 and days(d(1863, 5, 31), d(1863, 6, 17)) == 17)
chk("A 5951 days from 31 May 1842 to 15 Sep 1858", days(d(1842, 5, 31), a1858) == 5951)
print("A. 1318, 1360, 1315, 1346, 4396, 3050, 55, 255, 315, 13 332")

# ---------------------------------------------------------------- B Tables IV and V of 1878 (page images pp. 381, 382, 383)
E4 = [F("768.32"), F("769.39"), F("763.18"), F("760.44"), F("768.30"), F("772.19")]
E5 = [F("774.93"), F("773.54"), F("774.35"), F("774.00"), F("774.90"), F("772.17"), F("774.03")]
chk("B mean of the six rows of Table IV is 766.970 (print 766.97)", r(sum(E4) / 6, 3) == 766.970)
chk("B mean of the seven rows of Table V is 773.9886 (print 773.99)", r(sum(E5) / 7, 4) == 773.9886)
R4 = [F("3336.66"), F("3344.2"), F("3343.42"), F("3341.23"), F("3330.75"), F("3335.33")]
C4 = [F("83963.7"), F("83944.7"), F("83959.7"), F("83949.7"), F("83975.0"), F("83965.0")]
T4 = [F("14.325"), F("14.337"), F("14.447"), F("14.490"), F("14.293"), F("14.240")]
R5 = [F("5653.0"), F("5653.16"), F("5652.55"), F("5648.66"), F("5645.4"), F("5646.5"), F("5659.0")]
C5 = [F("83924.2"), F("83960.2"), F("83970.5"), F("84001.7"), F("83986.2"), F("83973.7"), F("83970.7")]
T5 = [F("67.597"), F("67.687"), F("67.613"), F("67.549"), F("67.453"), F("67.730"), F("67.707")]
Vv, Pp = F("0.077214"), F("2.77386")
head4 = [R * F("7730.56") * Pp / (C * T * Vv) for R, C, T in zip(R4, C4, T4)]
head5 = [R * F("21729.56") * Pp / (C * T * Vv) for R, C, T in zip(R5, C5, T5)]
ratio4 = [e / h for e, h in zip(E4, head4)]
ratio5 = [e / h for e, h in zip(E5, head5)]
chk("B printed E over the value of the head formula RWP/(CTV): 0.9968 to 0.9973 in Table IV", r(min(ratio4), 4) == 0.9968 and r(max(ratio4), 4) == 0.9973)
chk("B ... and 0.9960 to 0.9964 in Table V", r(min(ratio5), 4) == 0.9960 and r(max(ratio5), 4) == 0.9964)
chk("B the head formula is 0.30 and 0.38 per cent above the print (mean ratios 0.9970 and 0.9962; the evidence file says 0.37 for Table V: FIX AT ASSEMBLY)",
    r(sum(ratio4) / 6, 4) == 0.9970 and r(sum(ratio5) / 7, 4) == 0.9962 and r(100 * (1 / (sum(ratio4) / 6) - 1), 2) == 0.30 and r(100 * (1 / (sum(ratio5) / 7) - 1), 2) == 0.38)
chk("B revolutions 101.4 and 171.5 per minute: squares of the ratio 2.861; resistances 21548.5/7630.2 = 2.824; 1.3 per cent apart",
    r((F("171.5") / F("101.4")) ** 2, 3) == 2.861 and r(F("21548.5") / F("7630.2"), 3) == 2.824 and r(pct((F("171.5") / F("101.4")) ** 2, F("21548.5") / F("7630.2")), 1) == 1.3)
chk("B mean of the six corrected rises T of Table IV is 14.355 (print 14.355); of the seven of Table V it is 67.619 (print 67.620, 0.001 apart)",
    r(sum(T4) / 6, 3) == 14.355 and r(sum(T5) / 7, 3) == 67.619 and r(F("67.620") - sum(T5) / 7, 3) == 0.001)
TC4 = [F("369.487"), F("369.065"), F("362.809"), F("355.191"), F("348.411"), F("366.732")]
chk("B mean calorimeter temperature of Table IV is 361.949 divisions (print 361.949)", r(sum(TC4) / 6, 3) == 361.949)
chk("B the corrected rise T in Table IV runs from 14.240 to 14.490 and in Table V from 67.453 to 67.730",
    (min(T4), max(T4), min(T5), max(T5)) == (F("14.240"), F("14.490"), F("67.453"), F("67.730")))
chk("B the factor E(print)/E(head) is constant to 0.0005 within Table IV and to 0.0004 within Table V",
    r(max(ratio4) - min(ratio4), 4) == 0.0005 and r(max(ratio5) - min(ratio5), 4) == 0.0004)
# the revolutions r of Part 1 of each table (pp. 381 and 382, images): the pair a, b of each experiment
rp4 = [(F("9.5"), F("8.62")), (F("10.0"), F("9.9")), (F("10.0"), F("10.24")), (F("10.57"), F("10.25")), (F("9.66"), F("10.74")), (F("10.82"), F("10.66"))]
rp5 = [(F("22.0"), F("20.64")), (F("21.16"), F("22.0")), (F("20.0"), F("21.22")), (F("22.0"), F("23.16")), (F("21.42"), F("22.0")), (F("19.0"), F("22.0")), (F("21.0"), F("22.0"))]
W4, W5 = F("7730.56"), F("21729.56")
calc4 = [(R - (x + y) / 2) * W4 * Pp / (C * T * Vv) for R, C, T, (x, y) in zip(R4, C4, T4, rp4)]
calc5 = [(R - (x + y) / 2) * W5 * Pp / (C * T * Vv) for R, C, T, (x, y) in zip(R5, C5, T5, rp5)]
res4 = [float(c - e) for c, e in zip(calc4, E4)]
res5 = [float(c - e) for c, e in zip(calc5, E5)]
chk("B with R = (R + r) minus the mean of the two r of the same pair of Part 1, the 13 printed E are reproduced to within 0.015 (largest difference 0.015)",
    max(abs(x) for x in res4 + res5) < 0.0155 and r(max(abs(x) for x in res4 + res5), 3) == 0.015 and len(res4 + res5) == 13)
chk("B the six rows of Table IV are reproduced to within 0.009 and the seven of Table V to within 0.015",
    r(max(abs(x) for x in res4), 3) == 0.009 and r(max(abs(x) for x in res5), 3) == 0.015)
chk("B the mean r is 10.08 in Table IV (12 values) and 21.4 in Table V (14 values); r/(R+r) is 0.30 and 0.38 per cent of the mean R + r",
    r(sum(x + y for x, y in rp4) / 12, 2) == 10.08 and r(sum(x + y for x, y in rp5) / 14, 1) == 21.4
    and r(100 * (sum(x + y for x, y in rp4) / 12) / (sum(R4) / 6), 2) == 0.30 and r(100 * (sum(x + y for x, y in rp5) / 14) / (sum(R5) / 7), 2) == 0.38)
chk("B the mean R + r is 3338.6 in Table IV and 5651.2 in Table V", r(sum(R4) / 6, 1) == 3338.6 and r(sum(R5) / 7, 1) == 5651.2)
alt4 = [float((R - (x + y)) * W4 * Pp / (C * T * Vv) - e) for R, C, T, e, (x, y) in zip(R4, C4, T4, E4, rp4)]
chk("B subtracting the sum r(a) + r(b) in place of the mean does not reproduce the print: Table IV differs by -2.09 to -2.49", r(min(alt4), 2) == -2.49 and r(max(alt4), 2) == -2.09)
chk("B the mean of the printed E of Table IV is 766.970 and of the reproduction 766.973 (difference 0.003)", r(sum(E4) / 6, 3) == 766.970 and r(sum(calc4) / 6, 3) == 766.973)
# the distance per revolution, p. 367 (image): five measures of the groove, the average, the silk cord of 1/100 inch
circ = [F("33.2538"), F("33.2553"), F("33.2553"), F("33.2538"), F("33.2563")]
chk("B average circumference 33.2549 inches = 2.77124 feet (print 33.2549 and 2.77124)", r(sum(circ) / 5, 4) == 33.2549 and r(sum(circ) / 5 / 12, 5) == 2.77124)
chk("B diameters 10.5850 and 10.5855 times pi give 33.2538 and 33.2553", r(float(F("10.5850")) * math.pi, 4) == 33.2538 and r(float(F("10.5855")) * math.pi, 4) == 33.2553)
chk("B adding the silk cord of 1/100 inch (circumference pi/100 inch = 0.002618 foot) gives 2.77386 feet (print 2.77386)",
    r(sum(circ) / 5 / 12 + math.pi / 100 / 12, 5) == 2.77386)
chk("B 30 grains in 11 000 are 0.27 per cent; the print gives the friction loss as at most 1/200000 of the equivalent", r(100 * 30 / 11000, 2) == 0.27 and r(100 / 200000, 4) == 0.0005)
chk("B the number of crossings of the vanes per revolution is 40 (4 fixed vanes, 2 sets of 5 arms)", 4 * (2 * 5) == 40)
chk("B Table IV: thermal effect of unit difference runs 0.0834 to 0.1118 (print); time 41 minutes", (min([F('0.0909'), F('0.0834'), F('0.0883'), F('0.0906'), F('0.0993'), F('0.1118')]), max([F('0.0909'), F('0.0834'), F('0.0883'), F('0.0906'), F('0.0993'), F('0.1118')])) == (F('0.0834'), F('0.1118')))
chk("B 83 924.2 grains is 11.99 pounds and 84 001.7 grains is 12.00 pounds (7000 grains to the pound)", r(F("83924.2") / 7000, 2) == 11.99 and r(F("84001.7") / 7000, 2) == 12.00)
chk("B the 1850 value 772.692 is 0.092 above the 772.6 that the paper of 1878 gives for it; 782.5 is 9.9 above 772.6", r(F("772.692") - F("772.6"), 3) == 0.092 and r(F("782.5") - F("772.6"), 1) == 9.9)
print("B. 766.970, 773.9886; head formula 0.30 and 0.38 per cent above the print")

# ---------------------------------------------------------------- C the weights of Joule and the weighted mean (p. 383)
rise = [F("44.777"), F("14.355"), F("67.62")]
nn = [21, 6, 7]
xx = [F("773.136"), F("766.97"), F("773.99")]
wJ = [t * t * sp.sqrt(k) for t, k in zip(rise, nn)]
wJf = [float(w) for w in wJ]
chk("C weights 9187.97, 504.76, 12097.60 (print 9188, 504.76, 12097.7)", [r(w, 2) for w in wJf] == [9187.97, 504.76, 12097.60])
tot = sum(wJf)
chk("C sum of the weights 21 790.3 and shares 42.2, 2.3 and 55.5 per cent", r(tot, 1) == 21790.3 and [r(100 * w / tot, 1) for w in wJf] == [42.2, 2.3, 55.5])
mean = sum(w * float(x) for w, x in zip(wJf, xx)) / tot
chk("C weighted mean 773.467 (print 773.467)", r(mean, 3) == 773.467)
mean_bad = sum(w * float(x) for w, x in zip(wJf, [F("733.136"), xx[1], xx[2]])) / tot
chk("C with the misprint 733.136 the quotient is 756.60", r(mean_bad, 2) == 756.60)
chk("C the average of Tables I and II: (772.72 + 774.57)/2 = 773.645 (print 773.65)", r((F("772.72") + F("774.57")) / 2, 3) == 773.645)
w_n = [float(t * t * k) for t, k in zip(rise, nn)]
mean_n = sum(w * float(x) for w, x in zip(w_n, xx)) / sum(w_n)
w_t = [float(t * t) for t in rise]
mean_t = sum(w * float(x) for w, x in zip(w_t, xx)) / sum(w_t)
mean_0 = sum(float(x) for x in xx) / 3
wp = [F(9188), F("504.76"), F("12097.7")]
chk("C with the printed weights 9188, 504.76 and 12097.7 (sum 21 790.46) the quotient is 773.467 and with 733.136 it is 756.60; the print's 12097.7 is 0.10 above 12097.60",
    r(sum(w_ * x_ for w_, x_ in zip(wp, xx)) / sum(wp), 3) == 773.467 and r(sum(wp), 2) == 21790.46 and r(sum(w_ * x_ for w_, x_ in zip(wp, [F("733.136"), xx[1], xx[2]])) / sum(wp), 2) == 756.60 and r(wp[2] - wJf[2], 1) == 0.1)
chk("C the metallic friction of Tables I and II is 1/7.7 and 1/8.3, and 1/8 = 0.125 against 1/7.7 = 0.130 and 1/8.3 = 0.120", r(1 / F("7.7"), 3) == 0.130 and r(1 / F("8.3"), 3) == 0.120)
chk("C other weights: n x rise^2 gives 773.398; rise^2 alone gives 773.524; no weights give 771.365",
    r(mean_n, 3) == 773.398 and r(mean_t, 3) == 773.524 and r(mean_0, 3) == 771.365)
chk("C the four means lie between 771.365 and 773.524; Joule's is 0.07 above the n-weighted mean", r(mean - mean_n, 2) == 0.07)
chk("C the five tables run from 766.97 to 774.57: 7.60, which is 0.98 per cent of 773", r(F("774.57") - F("766.97"), 2) == 7.60 and r(100 * F("7.60") / 773, 2) == 0.98)
print("C. weights 9187.97, 504.76, 12097.60; mean 773.467; with 733.136: 756.60")

# ---------------------------------------------------------------- D the weights as a theorem, with the spread of the rows
v = sp.symbols("v1 v2 v3", positive=True)
lam = sp.symbols("lam")
w = sp.symbols("w1 w2 w3", positive=True)
Lag = sum(wi ** 2 * vi for wi, vi in zip(w, v)) - lam * (sum(w) - 1)
sol = sp.solve([sp.diff(Lag, wi) for wi in w] + [sum(w) - 1], list(w) + [lam], dict=True)[0]
S = sum(1 / vi for vi in v)
chk("D the stationary point of the variance sum(w_i^2 v_i) with sum(w_i)=1 is w_i = (1/v_i)/sum(1/v_j)",
    all(sp.simplify(sol[wi] - (1 / vi) / S) == 0 for wi, vi in zip(w, v)))
vmin = sp.simplify(sum(sol[wi] ** 2 * vi for wi, vi in zip(w, v)))
chk("D the least variance is 1/sum(1/v_i)", sp.simplify(vmin - 1 / S) == 0)
# Cauchy-Schwarz form of the same: (sum w_i)^2 = (sum (w_i sqrt v_i)(1/sqrt v_i))^2 <= (sum w_i^2 v_i)(sum 1/v_i)
a_, b_ = sp.symbols("a b", positive=True)
chk("D Lagrange identity for two terms: (w1^2 v1 + w2^2 v2)(1/v1 + 1/v2) - (w1 + w2)^2 = (w1 sqrt(v1/v2) - w2 sqrt(v2/v1))^2 >= 0",
    sp.simplify((w[0] ** 2 * v[0] + w[1] ** 2 * v[1]) * (1 / v[0] + 1 / v[1]) - (w[0] + w[1]) ** 2 - (w[0] * sp.sqrt(v[0] / v[1]) - w[1] * sp.sqrt(v[1] / v[0])) ** 2) == 0)
sd4, sd5 = st.stdev([float(e) for e in E4]), st.stdev([float(e) for e in E5])
sem4, sem5 = sd4 / math.sqrt(6), sd5 / math.sqrt(7)
chk("D standard deviations of the rows: 4.33 (Table IV) and 0.94 (Table V); standard errors of the mean 1.77 and 0.36",
    r(sd4, 2) == 4.33 and r(sd5, 2) == 0.94 and r(sem4, 2) == 1.77 and r(sem5, 2) == 0.36)
chk("D inverse-variance ratio Table V to Table IV is 24.5; Joule's weights are in the ratio 23.97 (12097.60 to 504.76)",
    r((1 / sem5 ** 2) / (1 / sem4 ** 2), 1) == 24.5 and r(wJf[2] / wJf[1], 2) == 23.97)
chk("D the two ratios differ by 2.2 per cent", r(pct((1 / sem5 ** 2) / (1 / sem4 ** 2), wJf[2] / wJf[1]), 1) == 2.2)
# the uncertainty of a sample standard deviation from n-1 degrees of freedom is about 1/sqrt(2(n-1)): 32 per cent (IV) and 29 per cent (V)
chk("D relative uncertainty of a sample standard deviation 1/sqrt(2(n-1)): 31.6 per cent for n = 6 and 28.9 per cent for n = 7",
    r(100 / math.sqrt(2 * 5), 1) == 31.6 and r(100 / math.sqrt(2 * 6), 1) == 28.9)
# the model of this book: the error of one reading of E is the error of T over T (E = RWP/(CTV), so dE/E = -dT/T), the error of T the same in both tables
chk("D the ratio of the two standard deviations (Table IV over Table V) is 4.58; the ratio of the two rises T is 4.71", r(sd4 / sd5, 2) == 4.58 and r(float(F("67.620") / F("14.355")), 2) == 4.71)
wn = [float(t * t * k) for t, k in zip(rise, nn)]
chk("D weights n T^2: 42104.6, 1236.4 and 32007.3; ratio Table V to Table IV 25.89 (Joule's 23.97, the rows' 24.5)",
    [r(x, 1) for x in wn] == [42104.6, 1236.4, 32007.3] and r(wn[2] / wn[1], 2) == 25.89)
chk("D the three ratios 23.97, 24.5 and 25.89: the largest is 8.0 per cent above the smallest", r(pct(wn[2] / wn[1], wJf[2] / wJf[1]), 1) == 8.0)
chain_add = F("-0.098") + F("0.123")
fin_J = (F("773.467") + chain_add) * F("0.998782")
fin_n = (F(str(round(mean_n, 3))) + chain_add) * F("0.998782")
chk("D with the printed additive corrections and the factor 0.998782 the weights of the print give 772.55 and the weights n T^2 give 772.48; the difference is 0.07, that is 0.009 per cent",
    r(fin_J, 2) == 772.55 and r(fin_n, 2) == 772.48 and r(pct(fin_n, fin_J), 3) == -0.009)
print("D. inverse-variance weights; rows give 24.5 : 1, Joule 23.97 : 1, n T^2 25.89 : 1")

# ---------------------------------------------------------------- E the chain to the final value
chk("E 773.467 - 773.369 = 0.098; 773.492 - 773.369 = 0.123", r(F("773.467") - F("773.369"), 3) == 0.098 and r(F("773.492") - F("773.369"), 3) == 0.123)
chk("E 772.55 / 773.492 = 0.998782 against 0.998775 of 1850", r(F("772.55") / F("773.492"), 6) == 0.998782)
chk("E 0.998775 x 773.492 = 772.544 (the evidence file says 772.546: FIX AT ASSEMBLY); 772.55 - 772.544 = 0.006", r(F("0.998775") * F("773.492"), 3) == 772.544 and r(F("772.55") - F("0.998775") * F("773.492"), 3) == 0.006)
chk("E 772.55 against 772.692: -0.018 per cent", r(pct(F("772.55"), F("772.692")), 3) == -0.018)
chk("E 772.55 as 423.85 and 772.692 as 423.93", r(F("772.55") * FAC, 2) == 423.85 and r(F("772.692") * FAC, 2) == 423.93)
chk("E 423.85 against 426.935: -0.72 per cent", r(pct(F("772.55") * FAC, MODERN), 2) == -0.72)
chk("E the electrical figure 782.5 is 1.29 per cent above 772.55 and 1.28 per cent above 772.6",
    r(pct(F("782.5"), F("772.55")), 2) == 1.29 and r(pct(F("782.5"), F("772.6")), 2) == 1.28)
chk("E Hirn's 432 as 787.40 ft lb (Joule's footnote prints 787.4); 787.4 is 1.92 per cent above 772.55",
    r(F(432) / FAC, 2) == 787.40 and r(pct(F("787.4"), F("772.55")), 2) == 1.92)
chk("E 787.4 x 0.54864 = 432.00", r(F("787.4") * FAC, 2) == 432.00)
chk("E Hirn's 432 is 1.19 per cent above 426.935", r(pct(432, MODERN), 2) == 1.19)
chk("E modern value in Joule's unit: 426.935/0.54864 = 778.17; 772.55 is 0.72 per cent below it", r(MODERN / FAC, 2) == 778.17 and r(pct(F("772.55"), MODERN / FAC), 2) == -0.72)
print("E. 773.467 -> 773.369 -> 773.492 -> 772.55; 772.55/773.492 = 0.998782")

# ---------------------------------------------------------------- F the numbers of the chapter in one unit
rowsF = [("Mayer 367", F(367), -14.04), ("Mayer 365", F(365), -14.51), ("Holtzmann 374", F(374), -12.40),
         ("Joule 838", F(838) * FAC, 7.69), ("Joule 798", F(798) * FAC, 2.55), ("Joule 772", F(772) * FAC, -0.79),
         ("Joule 772.692", F("772.692") * FAC, -0.70), ("Joule 772.55", F("772.55") * FAC, -0.72), ("Regnault 436.08", F("436.08"), 2.14),
         ("number 425", F(425), -0.45)]
for lab, x, want in rowsF:
    chk("F %s against 426.935: %+.2f per cent" % (lab, want), r(pct(x, MODERN), 2) == want)
chk("F in the unit: 459.76, 437.81, 423.55, 423.93, 423.85", [r(x, 2) for _, x, _ in rowsF[3:8]] == [459.76, 437.81, 423.55, 423.93, 423.85])
chk("F smallest and largest of the ten numbers: 365 and 459.76; spread 94.76, that is 22.2 per cent of 426.935 and 25.96 per cent of 365",
    r(F("459.76") - 365, 2) == 94.76 and r(100 * F("94.76") / MODERN, 1) == 22.2 and r(100 * F("94.76") / 365, 2) == 25.96)
chk("F Sadi Carnot's 1000/2.70 = 370.37; 370.37 is 12.9 per cent below 425 and 365 is 14.1 per cent below 425",
    r(F(1000) / F("2.70"), 2) == 370.37 and r(pct(F(1000) / F("2.70"), 425), 1) == -12.9 and r(pct(365, 425), 1) == -14.1)
chk("F 425 against 365: +16.4 per cent; 425 against 370.37: +14.75 per cent (exactly 425 x 2.70 / 1000 - 1)", r(pct(425, 365), 1) == 16.4 and F(425) * F("2.70") / 1000 - 1 == F("0.1475"))
print("F. ten numbers in one unit: -14.51 to +7.69 per cent against 426.935")

# ---------------------------------------------------------------- G the lives
chk("G 23 126, 25 859 and 26 671 days", days(d(1814, 11, 25), d(1878, 3, 20)) == 23126 and days(d(1818, 12, 24), d(1889, 10, 11)) == 25859 and days(d(1821, 8, 31), d(1894, 9, 8)) == 26671)
chk("G Mayer died 55 days after the reading and Joule lived 25 859 - 23 126 = 2733 days longer than Mayer", days(d(1878, 1, 24), d(1878, 3, 20)) == 55 and 25859 - 23126 == 2733)
chk("G birth weekdays: Mayer Fri 25 Nov 1814, Joule Thu 24 Dec 1818, Helmholtz Fri 31 Aug 1821; deaths Joule Fri 11 Oct 1889, Helmholtz Sat 8 Sep 1894",
    WD[d(1814, 11, 25).weekday()] == "Fri" and WD[d(1818, 12, 24).weekday()] == "Thu" and WD[d(1821, 8, 31).weekday()] == "Fri"
    and WD[d(1889, 10, 11).weekday()] == "Fri" and WD[d(1894, 9, 8).weekday()] == "Sat")
chk("G on 24 Jan 1878 Mayer was 23 071 days old and Joule 21 581 days old",
    days(d(1814, 11, 25), d(1878, 1, 24)) == 23071 and days(d(1818, 12, 24), d(1878, 1, 24)) == 21581)
chk("G weekdays of the lives: Mayer born Friday 25 Nov 1814, Helmholtz born Friday 31 Aug 1821, Helmholtz died Saturday 8 Sep 1894",
    d(1814, 11, 25).weekday() == 4 and d(1821, 8, 31).weekday() == 4 and d(1894, 9, 8).weekday() == 5)
chk("G Helmholtz lived 3545 days longer than Mayer and 812 days longer than Joule; Joule died 4223 days after Mayer",
    26671 - 23126 == 3545 and 26671 - 25859 == 812 and days(d(1878, 3, 20), d(1889, 10, 11)) == 4223)
chk("G Mayer was 63 years 4 months old at his death (25 Nov 1814 to 20 Mar 1878)", (1878 - 1814) * 12 + (3 - 11) == 760 and 760 // 12 == 63 and 760 % 12 == 4)
chk("G Mayer was 16 000 days old on 15 Sep 1858", days(d(1814, 11, 25), a1858) == 16000)
print("G. 23 126, 25 859, 26 671 days; 2733 days between the deaths' lengths")

# ---------------------------------------------------------------- H the closing comparisons
chk("H 436.08 against 425: +2.61 per cent; against 365: +19.47 per cent; against 426.935: +2.14 per cent",
    r(pct(F("436.08"), 425), 2) == 2.61 and r(pct(F("436.08"), 365), 2) == 19.47 and r(pct(F("436.08"), MODERN), 2) == 2.14)
chk("H the same 365 and 425 as the letter gives: 365 is 14.51 per cent below 426.935 and 425 is 0.45 per cent below it",
    r(pct(365, MODERN), 2) == -14.51 and r(pct(425, MODERN), 2) == -0.45)
chk("H 772.55 against 838: -7.81 per cent; 838 against 772.55: +8.47 per cent", r(pct(F("772.55"), 838), 2) == -7.81 and r(pct(838, F("772.55")), 2) == 8.47)
chk("H 436.08 is 2.89 per cent above 423.85 and 423.85 is 2.80 per cent below 436.08", r(pct(F("436.08"), F("772.55") * FAC), 2) == 2.89 and r(pct(F("772.55") * FAC, F("436.08")), 2) == -2.80)
chk("H 425 is 0.27 per cent above 423.85 (the number of the letter against the final number of Joule in kgf m)", r(pct(425, F("772.55") * FAC), 2) == 0.27)
cal_th, cal_mean = F(4184) / F("9.80665"), F("4190.02") / F("9.80665")
chk("H the other calories of the table: 426.65 (thermochemical) and 427.26 (mean) differ from 426.935 by -0.07 and +0.08 per cent",
    r(cal_th, 2) == 426.65 and r(cal_mean, 2) == 427.26 and r(pct(cal_th, MODERN), 2) == -0.07 and r(pct(cal_mean, MODERN), 2) == 0.08)
chk("H the three numbers of Joule after 1850 in kgf m (423.55, 423.93, 423.85) lie within 0.38, which is 0.09 per cent of 423.85",
    r(F("772.692") * FAC - F(772) * FAC, 2) == 0.38 and r(100 * F("0.38") / (F("772.55") * FAC), 2) == 0.09)
t370 = F(10000) / F(27)
chk("H the letter of 30 Nov 1878: 1000/2.70 = 370.37; the distances to 425 are 54.63 and 60 (365), and 370.37 is 12.85 per cent below 425 and 13.25 below 426.935 (365: 14.12 and 14.51)",
    r(t370, 2) == 370.37 and r(425 - t370, 2) == 54.63 and 425 - 365 == 60 and r(pct(t370, 425), 2) == -12.85 and r(pct(t370, MODERN), 2) == -13.25
    and r(pct(365, 425), 2) == -14.12 and r(pct(365, MODERN), 2) == -14.51)
chk("H Mayer's note of 4 and 5 Dec 1877 lies 51 and 50 days before the reading and 106 and 105 days before his death",
    days(d(1877, 12, 4), d(1878, 1, 24)) == 51 and days(d(1877, 12, 5), d(1878, 1, 24)) == 50 and days(d(1877, 12, 4), d(1878, 3, 20)) == 106 and days(d(1877, 12, 5), d(1878, 3, 20)) == 105)
chk("H the funeral on Fri 22 Mar 1878 is 2 days after the death and 253 days before 30 Nov 1878", days(d(1878, 3, 20), d(1878, 3, 22)) == 2 and days(d(1878, 3, 22), d(1878, 11, 30)) == 253 and d(1878, 3, 22).weekday() == 4)
print("H. 436.08: +2.61 per cent over 425, +19.47 over 365")

print("I. checks: %d" % N)
print("PASS")
