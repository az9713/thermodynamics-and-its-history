# code/ch15/ep156_numbers.py -- every number of episode 15.6 (Joule, Phil. Trans. 140, 1850, dated Oak Field 4 June 1849) that is not a printed number.
# Sections: A dates; B Table I (40 friction and 40 radiation experiments, pp. 66 to 68) and the means; C the corrections of p. 69;
# D the capacity of the apparatus (pp. 69 to 70); E the force (p. 70); F the equivalent 773.64 and the vacuum factor; G Table IX (p. 82);
# H the unit table; I the modern value; J the statement "772 lbs".
# Standalone: data typed inline from the page images (leaves 92 to 96 and 108 of philosophicaltra1401roya; leaf = page + 26).
# Run from the book root:  python -X utf8 -I code/ch15/ep156_numbers.py     (prints PASS at the end)
from datetime import date as D
from fractions import Fraction as F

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

# ---------------------------------------------------------------- A dates (15.305)
dated, received, read_ = D(1849, 6, 4), D(1849, 6, 6), D(1849, 6, 21)
lecture, mayer_note = D(1847, 7, 23), D(1848, 10, 16)
chk("A 4 Jun 1849 Mon", WD[dated.weekday()] == "Mon")
chk("A 6 Jun 1849 Wed", WD[received.weekday()] == "Wed")
chk("A 21 Jun 1849 Thu", WD[read_.weekday()] == "Thu")
chk("A 16 Oct 1848 Mon", WD[mayer_note.weekday()] == "Mon")
chk("A 23 Jul 1847 Fri", WD[lecture.weekday()] == "Fri")
chk("A 2 days from 4 to 6 June", days(dated, received) == 2)
chk("A 15 days from 6 to 21 June", days(received, read_) == 15)
chk("A 17 days from 4 to 21 June", days(dated, read_) == 17)
chk("A 682 days from 23 Jul 1847 to 4 Jun 1849", days(lecture, dated) == 682)
chk("A 684 days from 23 Jul 1847 to 6 Jun 1849", days(lecture, received) == 684)
chk("A 12 Nov 1849 Mon, 144 days after 21 Jun 1849", WD[D(1849, 11, 12).weekday()] == "Mon" and days(read_, D(1849, 11, 12)) == 144)
chk("A 233 days from 16 Oct 1848 to 6 Jun 1849", days(mayer_note, received) == 233)
print("A. days: 2, 15, 17, 684, 233")

# ---------------------------------------------------------------- B Table I (pp. 66 to 68): 40 friction and 40 radiation experiments
fall = [1256.96, 1255.16, 1253.66, 1252.74, 1251.81, 1254.71, 1254.02, 1251.22, 1253.92, 1257.96,
        1258.59, 1258.71, 1257.91, 1259.69, 1259.89, 1259.64, 1259.64, 1260.17, 1262.24, 1261.94,
        1264.07, 1262.97, 1264.72, 1263.94, 1263.49, 1263.49, 1263.99, 1263.99, 1263.31, 1263.99,
        1263.49, 1263.49, 1263.49, 1262.99, 1262.99, 1262.99, 1262.99, 1262.99, 1262.99, 1262.99]
fric = [0.656, 0.657, 0.645, 0.599, 0.575, 0.562, 0.568, 0.502, 0.560, 0.560,
        0.553, 0.566, 0.538, 0.581, 0.583, 0.544, 0.538, 0.621, 0.656, 0.625,
        0.566, 0.542, 0.610, 0.578, 0.538, 0.583, 0.569, 0.556, 0.566, 0.620,
        0.548, 0.565, 0.566, 0.545, 0.548, 0.581, 0.572, 0.561, 0.548, 0.559]
rad = [0.108, 0.085, 0.077, 0.031, 0.002, -0.010, 0.004, -0.043, -0.004, 0.006,
       0.000, -0.004, -0.027, 0.019, 0.025, -0.011, -0.031, 0.054, 0.077, 0.070,
       -0.013, -0.031, 0.044, 0.040, -0.004, 0.013, 0.004, -0.016, 0.005, 0.061,
       -0.012, 0.005, 0.003, -0.003, -0.035, 0.016, 0.013, 0.005, -0.008, 0.004]
chk("B 40 rows each", len(fall) == len(fric) == len(rad) == 40)
chk("B fall values for experiments 34 to 40 all 1262.99", fall[33:] == [1262.99] * 7)
mf = F(sum(F(str(x)) for x in fric), 40)
mr = F(sum(F(str(x)) for x in rad), 40)
mfall = F(sum(F(str(x)) for x in fall), 40)
chk("B mean friction 0.57525 (print 0.575250)", mf == F("0.57525"))
chk("B mean radiation 0.012975 (print 0.012975)", mr == F("0.012975"))
chk("B mean fall: the printed 1260.248 against the typed column", r(mfall, 3) == 1260.248)
chk("B 20 x 63 = 1260 inches (the text: about 63 inches, repeated twenty times)", 20 * 63 == 1260)
chk("B 203066 + 203086 = 406152 grains (series 1 weights)", 203066 + 203086 == 406152)
print("B. Table I: mean friction 0.57525; mean radiation 0.012975; mean fall %s" % r(mfall, 3))

# ---------------------------------------------------------------- C the corrections (p. 69)
k = F("0.04654")
ex_rad, ex_fric = F("0.32295"), F("0.305075")
chk("C 0.32295 - 0.305075 = 0.017875", ex_rad - ex_fric == F("0.017875"))
corr = k * (ex_rad - ex_fric)
chk("C 0.04654 x 0.017875 = 0.000832 (print 0.000832)", r(corr, 6) == 0.000832)
prox = F("0.57525") - F("0.012975") + F("0.000832")
chk("C 0.57525 - 0.012975 + 0.000832 = 0.563107 (print 0.563107)", prox == F("0.563107"))
dk = F("0.002184") * k
chk("C 0.002184 x 0.04654 = 0.000102 (print 0.000102)", r(dk, 6) == 0.000102)
true_mean = prox + F("0.000102")
chk("C 0.563107 + 0.000102 = 0.563209 (print 0.563209)", true_mean == F("0.563209"))
chk("C the correction 0.000832 + 0.000102 is 0.17 per cent of 0.563209... (0.000934 / 0.563209)", r(F("0.000934") / true_mean * 100, 2) == 0.17)
chk("C the radiation mean is 2.3 per cent of the friction mean (0.012975 / 0.57525)", r(F("0.012975") / F("0.57525") * 100, 1) == 2.3)
# the cooling coefficient: the 40 radiation rows (column 4 signed difference apparatus - air, column 7 gain + / loss -)
rad4 = ["-2.040", "-1.789", "-1.373", "-0.684", "-0.237", "0.125", "-0.209", "0.609", "0.148", "-0.324",
        "0.069", "0.265", "0.800", "-0.583", "-0.448", "0.250", "0.709", "-1.512", "-1.763", "-1.542",
        "-0.018", "0.505", "-1.027", "-1.160", "-0.061", "-0.609", "-0.101", "0.102", "-0.108", "-1.286",
        "0.198", "-0.357", "-0.201", "0.287", "0.687", "-0.304", "-0.127", "-0.065", "0.220", "0.036"]
dd = [F(x) for x in rad4]
gg = [F(str(x)) for x in rad]
chk("C 40 difference values", len(dd) == 40)
md_, mg_ = sum(dd) / 40, sum(gg) / 40
chk("C mean of the 40 differences = -0.32295 (print 0.322950 -)", md_ == F("-0.32295"))
chk("C mean of the 40 gains = 0.012975", mg_ == F("0.012975"))
sxx_ = sum((d - md_) ** 2 for d in dd)
sxy_ = sum((d - md_) * (g - mg_) for d, g in zip(dd, gg))
slope = -sxy_ / sxx_
chk("C least-squares slope of gain on (air - apparatus), with intercept: 0.04637", r(slope, 5) == 0.04637)
chk("C 0.04654 is 0.4 per cent above 0.04637", r(pct(F("0.04654"), slope), 1) == 0.4)
orig = -sum(d * g for d, g in zip(dd, gg)) / sum(d * d for d in dd)
chk("C the line through the origin: 0.04536", r(orig, 5) == 0.04536)
chk("C ratio of the means 0.012975 / 0.32295 = 0.04018", r(F("0.012975") / F("0.32295"), 5) == 0.04018)
chk("C with 0.04637 the correction is 0.000829 (print 0.000832)", r(slope * F("0.017875"), 6) == 0.000829)
chk("C the difference 0.000003 is 0.0005 per cent of 0.563209", r(F("0.000003") / true_mean * 100, 4) == 0.0005)
chk("C with the ratio of the means the correction would be 0.000718; the change 0.000114 is 0.02 per cent of 0.563209", r(F("0.04018") * F("0.017875"), 6) == 0.000718 and r(F("0.000114") / true_mean * 100, 2) == 0.02)
print("C. corrections: 0.000832; 0.563107; 0.000102; 0.563209; cooling slope 0.04637 against 0.04654")

# ---------------------------------------------------------------- D the capacity (pp. 69, 70)
chk("D 25541 x 0.09515 = 2430.2", r(F(25541) * F("0.09515"), 1) == 2430.2)
chk("D 14968 x 0.09515 = 1424.2", r(F(14968) * F("0.09515"), 1) == 1424.2)
chk("D 3933 x 0.09555 = 375.8", r(F(3933) * F("0.09555"), 1) == 375.8)
chk("D 1424.2 + 375.8 = 1800 (brass wheel)", F("1424.2") + F("375.8") == 1800)
chk("D 1800 + 10.3 (stopper) = 1810.3", F("1800") + F("10.3") == F("1810.3"))
cap = F("93229.7") + F("2430.2") + F("1810.3")
chk("D 93229.7 + 2430.2 + 1810.3 = 97470.2", cap == F("97470.2"))
chk("D 14968 + 3933 = 18901 grains of brass (3933 : 14968 = 20.8 per cent zinc)", 14968 + 3933 == 18901 and r(F(3933, 18901) * 100, 1) == 20.8)
heat_lb = true_mean * cap / 7000       # 7000 grains per pound avoirdupois: not printed (Joule's weights are in grains)
chk("D 0.563209 x 97470.2 / 7000 = 7.84230 (print 7.842299)", r(heat_lb, 5) == 7.84230 and abs(float(heat_lb) - 7.842299) < 2e-6)
chk("D 93229.7 grains / 7000 = 13.319 lb of water", r(F("93229.7") / 7000, 3) == 13.319)
chk("D the water is 95.6 per cent of the capacity (93229.7 / 97470.2)", r(F("93229.7") / cap * 100, 1) == 95.6)
print("D. capacity 97470.2 grains; 7.84230 lb degrees (print 7.842299)")

# ---------------------------------------------------------------- E the force (p. 70)
chk("E (2955 + 3055) / 2 = 3005", F(2955 + 3055, 2) == 3005)
chk("E 3005 - 168 = 2837", 3005 - 168 == 2837)
chk("E 406152 - 2837 = 403315", 406152 - 2837 == 403315)
chk("E 0.0076 x 20 = 0.152", F("0.0076") * 20 == F("0.152"))
chk("E 1260.248 - 0.152 = 1260.096", F("1260.248") - F("0.152") == F("1260.096"))
g_implied = F("2.42") ** 2 / (2 * F("0.0076"))
chk("E implied acceleration 2.42^2 / (2 x 0.0076) = 385.3 in/s^2", r(g_implied, 1) == 385.3)
chk("E the 0.0076 is printed to two digits: 0.00755 to 0.00765 gives 382.8 to 387.8", r(F("2.42") ** 2 / (2 * F("0.00765")), 1) == 382.8 and r(F("2.42") ** 2 / (2 * F("0.00755")), 1) == 387.8)
ftlb = F(403315) * F("1260.096") / 12 / 7000      # grains x inches -> pound-feet (12 inches per foot, 7000 grains per pound)
chk("E 403315 x 1260.096 / 12 / 7000 = 6050.19 (print 6050.186)", r(ftlb, 2) == 6050.19 and abs(float(ftlb) - 6050.186) < 0.005)
chk("E 0.8464 x 20 = 16.928", F("0.8464") * 20 == F("16.928"))
chk("E 6050.186 + 16.928 = 6067.114", F("6050.186") + F("16.928") == F("6067.114"))
chk("E the string term is 0.28 per cent of 6067.114", r(F("16.928") / F("6067.114") * 100, 2) == 0.28)
chk("E the friction of pulleys and string is 0.70 per cent of 406152 (2837 / 406152)", r(F(2837, 406152) * 100, 2) == 0.70)
chk("E 203066 / 7000 = 29.01 lb and 203086 / 7000 = 29.01 lb (the 'about 29 lbs' of p. 65)", r(F(203066, 7000), 2) == 29.01 and r(F(203086, 7000), 2) == 29.01)
chk("E one fall of 63 inches at 2.42 in/s lasts 26.0 s; 20 falls 520.7 s = 8.68 minutes of the 35 minutes (24.8 per cent)", r(F(63) / F("2.42"), 1) == 26.0 and r(20 * F(63) / F("2.42"), 1) == 520.7 and r(20 * F(63) / F("2.42") / 60, 2) == 8.68 and r(20 * F(63) / F("2.42") / 60 / 35 * 100, 1) == 24.8)
chk("E the pulley friction and string, 2837 grains, as a force: 2837 / 403315 = 0.70 per cent (the net pull is 99.3 per cent of the weights)", r(F(2837, 403315) * 100, 2) == 0.70)
print("E. 403315; 1260.096 in; 6050.19 ft lb; 6067.114")

# ---------------------------------------------------------------- F the equivalent and the vacuum factor (p. 70, p. 82)
eq = F("6067.114") / F("7.842299")
chk("F 6067.114 / 7.842299 = 773.640 (print 773.64; Table IX 773.640)", r(eq, 3) == 773.640)
chk("F the quotient to four places: 773.6397", r(eq, 4) == 773.6397)
chk("F 9 Apr 1849 is a Monday; 4 Jun 1849 is 56 days later (Reynolds: Oak Field until 9 Apr 1849)", WD[D(1849, 4, 9).weekday()] == "Mon" and days(D(1849, 4, 9), dated) == 56)
fac = F("0.998775")
chk("F 773.640 x 0.998775 = 772.692", r(F("773.640") * fac, 3) == 772.692)
chk("F 1 - 0.998775 = 0.001225", 1 - fac == F("0.001225"))
chk("F the air-to-vacuum step lowers the number by 0.95 (773.640 - 772.692 = 0.948)", F("773.640") - F("772.692") == F("0.948"))
print("F. 773.640; x 0.998775 = 772.692")

# ---------------------------------------------------------------- G Table IX (p. 82)
air = [F("773.640"), F("773.762"), F("776.303"), F("776.997"), F("774.880")]
vac = [F("772.692"), F("772.814"), F("775.352"), F("776.045"), F("773.930")]
names = ["water", "mercury", "mercury", "cast iron", "cast iron"]
for a_, v_ in zip(air, vac):
    chk("G %s x 0.998775 within 0.0011 of %s" % (a_, v_), abs(float(a_ * fac - v_)) < 0.0011)
chk("G 773.762 x 0.998775 = 772.814 (series 2, mercury; the frame's (15.306) read this row as the water value)", r(F("773.762") * fac, 3) == 772.814)
chk("G the implied factors run from 0.998775 to 0.998776", all(0.998774 < float(v_ / a_) < 0.998777 for a_, v_ in zip(air, vac)))
chk("G mean of series 2 and 3 in vacuo = 774.083 (print 774.083)", r((vac[1] + vac[2]) / 2, 3) == 774.083)
chk("G mean of series 4 and 5 in vacuo = 774.9875 (print 774.987)", (vac[3] + vac[4]) / 2 == F("774.9875"))
chk("G spread of the five vacuum values: 776.045 - 772.692 = 3.353", vac[3] - vac[0] == F("3.353"))
chk("G 3.353 / 772.692 = 0.43 per cent", r(F("3.353") / F("772.692") * 100, 2) == 0.43)
chk("G mercury mean is 0.18 per cent above 772.692; cast iron mean 0.30 per cent", r(pct(F("774.083"), F("772.692")), 2) == 0.18 and r(pct(F("774.9875"), F("772.692")), 2) == 0.30)
chk("G series 5 of the text: 2057.336 / 2.65504 = 774.88", r(F("2057.336") / F("2.65504"), 2) == 774.88)
chk("G 2.65504 lb degrees x 774.88 = 2057.34 (the heat in lb degrees)", r(F("2.65504") * F("774.88"), 2) == 2057.34)
print("G. Table IX: 772.814, 775.352, 776.045, 773.930; means 774.083, 774.9875; 2057.336/2.65504 = 774.88")

# ---------------------------------------------------------------- H the unit table (15.303)
FAC = F("0.3048") * F("1.8")
chk("H factor 0.3048 x 1.8 = 0.54864", FAC == F("0.54864"))
tab = {"838": "459.76", "798": "437.81", "772": "423.55", "772.692": "423.93", "772.55": "423.85", "773.640": "424.45"}
for jn, want in tab.items():
    chk("H %s x 0.54864 = %s" % (jn, want), r(F(jn) * FAC, 2) == float(want))
chk("H 773.762 x 0.54864 = 424.52 (mercury, in air)", r(F("773.762") * FAC, 2) == 424.52)
chk("H 774.083 x 0.54864 = 424.69 (mercury mean, vacuo)", r(F("774.083") * FAC, 2) == 424.69)
chk("H 774.9875 x 0.54864 = 425.19 (cast iron mean, vacuo)", r(F("774.9875") * FAC, 2) == 425.19)
print("H. unit table: 838 -> 459.76; 798 -> 437.81; 772 -> 423.55; 772.692 -> 423.93; 772.55 -> 423.85; 773.640 -> 424.45")

# ---------------------------------------------------------------- I the modern value
MODERN = F(41868, 10) / F("9.80665")      # kcal_IT / kgf, NIST SP 811 B.8, as in code/ch15/ch15_modern_values.py
chk("I modern 426.935", r(MODERN, 3) == 426.935)
chk("I 772.692 as 423.93 is -0.70 per cent", r(pct(F("772.692") * FAC, MODERN), 2) == -0.70)
chk("I 773.640 as 424.45 is -0.58 per cent", r(pct(F("773.640") * FAC, MODERN), 2) == -0.58)
chk("I 774.9875 as 425.19 is -0.41 per cent", r(pct(F("774.9875") * FAC, MODERN), 2) == -0.41)
chk("I 776.045 as 425.77 is -0.27 per cent", r(pct(F("776.045") * FAC, MODERN), 2) == -0.27)
chk("I 773.930 as 424.61 is -0.54 per cent", r(pct(F("773.930") * FAC, MODERN), 2) == -0.54)
chk("I modern value in Joule's unit: 426.935 / 0.54864 = 778.17", r(MODERN / FAC, 2) == 778.17)
chk("I 778.17 against 772.692: the print is 0.70 per cent low", r(pct(F("772.692"), MODERN / FAC), 2) == -0.70)
for lab, val, want in (("Mayer 1842, 365", 365, -14.51), ("Mayer 1845, 367", 367, -14.04), ("Holtzmann 1845, 374", 374, -12.40),
                       ("Joule 1843, 838 as 459.76", F("459.76"), 7.69), ("Joule 1845, 798 as 437.81", F("437.81"), 2.54),
                       ("Joule 1850, 772 as 423.55", F("423.55"), -0.80), ("Joule 1850, 772.692 as 423.93", F("423.93"), -0.71),
                       ("Joule 1878, 772.55 as 423.85", F("423.85"), -0.73)):
    chk("I %s against 426.935" % lab, abs(pct(val, MODERN) - want) < 0.011)
chk("I 773.762 (series 2, mercury, in air) x 0.54864 = 424.52", r(F("773.762") * FAC, 2) == 424.52)
chk("I 1800 - 1783 = 17 grains; 17 / 1800 = 0.94 per cent; 17 / 97470.2 = 0.017 per cent", 1800 - 1783 == 17 and r(F(17, 1800) * 100, 2) == 0.94 and r(F(17) / cap * 100, 3) == 0.017)
print("I. modern 426.935: 772.692 -> -0.70; 773.640 -> -0.58; 774.9875 -> -0.41; 776.045 -> -0.27; 773.930 -> -0.54")

# ---------------------------------------------------------------- J the statement "772 lbs" (15.307)
chk("J 772.692 against 772: 0.09 per cent", r(pct(F("772.692"), 772), 2) == 0.09)
chk("J 772 x 0.54864 = 423.55 and 772.692 x 0.54864 = 423.93: difference 0.38", r(F("772.692") * FAC - F(772) * FAC, 2) == 0.38)
chk("J 772.692 against the 772.55 of 1878: 0.02 per cent", r(pct(F("772.692"), F("772.55")), 2) == 0.02)
print("J. 772 lbs against 772.692: 0.09 per cent")

print("K. checks: %d" % N)
print("PASS")
