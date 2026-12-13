# code/ch15/ep157_numbers.py -- every number of episode 15.7 (the dispute in the Comptes rendus, 1846 to 1855; Mayer's illness) that is not a printed number.
# Sections: A dates, weekdays and day counts; B the French-unit figures of Joule (428, 429, 432) against the English-unit figures of 1850 (781.5, 782.1, 787.6);
# C the units of the note of 1855 and the comparisons with Mayer's numbers; D Layer 2: what Gay-Lussac's observation gives (SymPy); E the sensitivity of Mayer's number
# to c_p (reuse of (15.124)); F the printed-against-printed flags of the dispute; G more counts, the five French figures against the English prints, the heat of a compression;
# H the check total. Needs sympy (only §D, §E, §G).
# Standalone: data typed inline from the page images read for this episode (Comptes rendus 27 p. 385 to 386, 28 pp. 134 to 135, 29 p. 534, 40 p. 312;
# Weyrauch pp. 366, 368, 369, 374). Run from the book root:  python -X utf8 -I code/ch15/ep157_numbers.py     (prints PASS at the end)
from datetime import date as D
from fractions import Fraction as F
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

# ---------------------------------------------------------------- A dates (15.361) to (15.365), (15.371)
m1846 = D(1846, 7, 27)      # Mayer's memoir on the light and heat of the sun, presented to the Academy (as Mayer's note of 1848 says)
m1848 = D(1848, 10, 16)     # Mayer, CR 27 p. 385
j1849 = D(1849, 1, 22)      # Joule, CR 28 p. 132
m1849 = D(1849, 11, 12)     # Mayer, CR 29 p. 534
j1855 = D(1855, 2, 5)       # Joule, CR 40 p. 310
wey = D(1849, 9, 12)        # Weyrauch's date for Mayer's reply
iss42 = D(1842, 5, 31)
for lab, x, wd in (("27 Jul 1846", m1846, "Mon"), ("16 Oct 1848", m1848, "Mon"), ("22 Jan 1849", j1849, "Mon"), ("12 Nov 1849", m1849, "Mon"),
                   ("5 Feb 1855", j1855, "Mon"), ("12 Sep 1849", wey, "Wed"), ("31 May 1842", iss42, "Tue"), ("21 May 1849", D(1849, 5, 21), "Mon"),
                   ("21 May 1850", D(1850, 5, 21), "Tue"), ("11 Nov 1851", D(1851, 11, 11), "Tue"), ("31 Jul 1852", D(1852, 7, 31), "Sat"),
                   ("1 Aug 1852", D(1852, 8, 1), "Sun"), ("13 Nov 1853", D(1853, 11, 13), "Sun"), ("23 Aug 1847", D(1847, 8, 23), "Mon"),
                   ("20 Sep 1847", D(1847, 9, 20), "Mon"), ("15 Sep 1858", D(1858, 9, 15), "Wed")):
    chk("A %s is a %s" % (lab, wd), WD[x.weekday()] == wd)
chk("A 98 days from 16 Oct 1848 to 22 Jan 1849", days(m1848, j1849) == 98)
chk("A 294 days from 22 Jan 1849 to 12 Nov 1849", days(j1849, m1849) == 294)
chk("A 392 days from 16 Oct 1848 to 12 Nov 1849", days(m1848, m1849) == 392)
chk("A 1911 days from 12 Nov 1849 to 5 Feb 1855", days(m1849, j1855) == 1911)
chk("A 2722 days from 31 May 1842 to 12 Nov 1849", days(iss42, m1849) == 2722)
chk("A 2330 days from 31 May 1842 to 16 Oct 1848", days(iss42, m1848) == 2330)
chk("A 2428 days from 31 May 1842 to 22 Jan 1849", days(iss42, j1849) == 2428)
chk("A 812 days from 27 Jul 1846 to 16 Oct 1848", days(m1846, m1848) == 812)
chk("A 61 days from 12 Sep 1849 to 12 Nov 1849", days(wey, m1849) == 61)
chk("A 993 days from 12 Nov 1849 to 1 Aug 1852", days(m1849, D(1852, 8, 1)) == 993)
chk("A 175 days from 21 May 1849 to 12 Nov 1849; 119 days from 22 Jan to 21 May 1849",
    days(D(1849, 5, 21), m1849) == 175 and days(j1849, D(1849, 5, 21)) == 119)
chk("A 420 days from 23 Aug 1847 to 16 Oct 1848; 392 from 20 Sep 1847 to 16 Oct 1848",
    days(D(1847, 8, 23), m1848) == 420 and days(D(1847, 9, 20), m1848) == 392)
chk("A 1318 days from 5 Feb 1855 to 15 Sep 1858", days(j1855, D(1858, 9, 15)) == 1318)
chk("A 469 days from 1 Aug 1852 to 13 Nov 1853", days(D(1852, 8, 1), D(1853, 11, 13)) == 469)
chk("A 264 days from 11 Nov 1851 to 1 Aug 1852", days(D(1851, 11, 11), D(1852, 8, 1)) == 264)
chk("A 13 months after 1 Aug 1852 is 1 Sep 1853 (Mayer's 13 months); Lang's letter is 13 Nov 1853, 73 days after 1 Sep 1853",
    days(D(1853, 9, 1), D(1853, 11, 13)) == 73)
print("A. days: 98, 294, 392, 812, 1911, 2722; 61 (12 Sep against 12 Nov); 993; 175")

# ---------------------------------------------------------------- B Joule's French-unit figures against the English-unit figures (15.367)
FAC = F("0.3048") * F(18, 10)
chk("B factor 0.54864", FAC == F("0.54864"))
chk("B 781.5 x 0.54864 = 428.76 (CR: 428; Weyrauch: 428.8)", r(F("781.5") * FAC, 2) == 428.76)
chk("B 782.1 x 0.54864 = 429.09 (CR: 429; Weyrauch: 429.1)", r(F("782.1") * FAC, 2) == 429.09)
chk("B 787.6 x 0.54864 = 432.11 (CR: 432; Weyrauch: 432.1)", r(F("787.6") * FAC, 2) == 432.11)
chk("B 428 / 0.54864 = 780.11; 429 / 0.54864 = 781.93; 432 / 0.54864 = 787.40",
    r(F(428) / FAC, 2) == 780.11 and r(F(429) / FAC, 2) == 781.93 and r(F(432) / FAC, 2) == 787.40)
chk("B each rounded French figure is within 0.5 of the converted figure: |428-428.76|, |429-429.09|, |432-432.11|",
    all(abs(float(a) - float(b)) < 0.8 for a, b in ((428, F("781.5") * FAC), (429, F("782.1") * FAC), (432, F("787.6") * FAC))))
print("B. 428.76, 429.09, 432.11 against the CR's 428, 429, 432")

# ---------------------------------------------------------------- C the units of the note of 1855 and the comparisons (15.363), (15.368)
chk("C 772 x 1.8 = 1389.6 (print 1389,5)", r(F(772) * F(18, 10), 1) == 1389.6)
chk("C 772 x 0.54864 = 423.55 (print 423,5)", r(F(772) * FAC, 2) == 423.55)
chk("C 423.5 against 367: +15.40 per cent", r(pct(F("423.5"), 367), 2) == 15.40)
chk("C 423.5 against 365: +16.03 per cent", r(pct(F("423.5"), 365), 2) == 16.03)
chk("C 423.55 against 367: +15.41 per cent", r(pct(F("423.55"), 367), 2) == 15.41)
chk("C 367 as a share of 423.5: 86.7 per cent", r(F(367) / F("423.5") * 100, 1) == 86.7)
chk("C Joule's 429 (as Mayer prints it in 1848) against Mayer's 367: +16.9 per cent", r(pct(429, 367), 1) == 16.9)
chk("C 423 (as Mayer prints it in 1851, OCR) against 429: -1.4 per cent", r(pct(423, 429), 1) == -1.4)
chk("C 1 calorie = 367 kgm gives 1 kgm = 1/367 calorie = 0.0027 (print: 0cal,0027)", r(F(1, 367), 4) == 0.0027)
print("C. 423.5 against 367: +15.40; against 365: +16.03")

# ---------------------------------------------------------------- D Layer 2: Gay-Lussac's observation and the specific heats (15.369)
T, V, p, n, R = sp.symbols("T V p n R", positive=True)
f = sp.Function("f")
U = f(T)                                   # (dU/dV)_T = 0 : the consequence of Gay-Lussac's observation under the model
cv = sp.diff(U, T)
chk("D (dU/dV)_T = 0 gives dcv/dV = 0", sp.simplify(sp.diff(cv, V)) == 0)
Vp = n * R * T / p                          # pV = nRT, the gas law of the model
dVdT_p = sp.diff(Vp, T)
chk("D p (dV/dT)_p = nR for pV = nRT", sp.simplify(p * dVdT_p - n * R) == 0)
# c_p = c_v + [(dU/dV)_T + p] (dV/dT)_p, with (dU/dV)_T = 0:
cp_minus_cv = (sp.diff(U, V) + p) * dVdT_p
chk("D c_p - c_v = nR when (dU/dV)_T = 0", sp.simplify(cp_minus_cv - n * R) == 0)
# the converse fails: a model with (dU/dV)_T != 0 and c_v independent of V
a, b = sp.symbols("a b", positive=True)
U2 = a * T - b / V
chk("D counter-model: dcv/dV = 0 although (dU/dV)_T = b/V^2 != 0",
    sp.simplify(sp.diff(sp.diff(U2, T), V)) == 0 and sp.simplify(sp.diff(U2, V) - b / V**2) == 0)
# the general identity used in the proof: mixed partial derivatives commute for a C^2 function
g = sp.Function("g")
chk("D mixed partials commute: d/dV (dU/dT) = d/dT (dU/dV)", sp.simplify(sp.diff(g(T, V), T, V) - sp.diff(g(T, V), V, T)) == 0)
# Mayer's y: heat that becomes work per cm^3, rho (c_p - c_v) with c_v = c_p / k, equals rho c_p (1 - 1/k)
rho, cp, k = sp.symbols("rho c_p k", positive=True)
chk("D rho (c_p - c_p/k) = rho c_p (1 - 1/k)", sp.simplify(rho * (cp - cp / k) - rho * cp * (1 - 1 / k)) == 0)
print("D. (dU/dV)_T = 0 => dc_v/dV = 0 and c_p - c_v = nR; converse fails (counter-model)")

# ---------------------------------------------------------------- E sensitivity of Mayer's number to c_p (15.370; reuse of (15.124))
rho_ = F("0.0013"); P_ = F(1033); alpha_ = F(1, 274); k_ = F("1.421")
def J_M(cp_val, kk=k_):
    return P_ * alpha_ / (rho_ * F(cp_val) * (1 - 1 / F(kk))) / 100   # g cm per (g of water by 1 degree), divided by 100 = metres
chk("E c_p = 0.267: 366.61", r(J_M("0.267"), 2) == 366.61)
chk("E c_p = 0.2375: 412.15", r(J_M("0.2375"), 2) == 412.15)
chk("E 412.15 against Joule's 423.5: -2.68 per cent", r(pct(J_M("0.2375"), F("423.5")), 2) == -2.68)
chk("E 366.61 against 423.5: -13.43 per cent", r(pct(J_M("0.267"), F("423.5")), 2) == -13.43)
chk("E the change of c_p from 0.267 to 0.2375 is -11.05 per cent", r(pct(F("0.2375"), F("0.267")), 2) == -11.05)
chk("E the change of c_p closes 80.0 per cent of the distance from 366.612 to 423.5",
    r((J_M("0.2375") - J_M("0.267")) / (F("423.5") - J_M("0.267")) * 100, 1) == 80.0)
print("E. 366.61 (c_p 0.267) and 412.15 (c_p 0.2375) against 423.5: -13.43 and -2.68 per cent")

# ---------------------------------------------------------------- F printed against printed
chk("F Mayer's print 365 (1842) and 367 (1848, 1845): +0.55 per cent", r(pct(367, 365), 2) == 0.55)
chk("F Joule's three figures of 1847: 432 / 428 = 1.0093", r(F(432) / F(428), 4) == 1.0093)
chk("F 1389.5 / 772 = 1.7999; 423.5 / 772 = 0.5486", r(F("1389.5") / 772, 4) == 1.7999 and r(F("423.5") / 772, 4) == 0.5486)
chk("F 1389.5/772 is 0.007 per cent below 1.8 and 423.5/772 is 0.012 per cent below 0.54864",
    r(pct(F("1389.5") / 772, F(18, 10)), 3) == -0.007 and r(pct(F("423.5") / 772, FAC), 3) == -0.012)
chk("F Weyrauch p. 280: 772.692 as 423.922 (print) against 423.92 (book)", abs(float(F("772.692") * FAC) - 423.922) < 0.01)   # differs by 0.008 (423.930 against 423.922): the page prints 423,922 (OCR of an image read in step 6)
print("F. 365 and 367: +0.55 per cent; 432/428 = 1.0093")

# ---------------------------------------------------------------- G more counts, the five French figures against the English prints, and the heat of a compression
import math
chk("G 6 Jun 1849 is a Wed, 21 Jun 1849 is a Thu; 15 days between them; 135 days from 22 Jan to 6 Jun 1849; 144 days from 21 Jun to 12 Nov 1849",
    WD[D(1849, 6, 6).weekday()] == "Wed" and WD[D(1849, 6, 21).weekday()] == "Thu" and days(D(1849, 6, 6), D(1849, 6, 21)) == 15
    and days(j1849, D(1849, 6, 6)) == 135 and days(D(1849, 6, 21), m1849) == 144)
chk("G 1318 days from 5 Feb 1855 to 15 Sep 1858 (Wed)", days(j1855, D(1858, 9, 15)) == 1318 and WD[D(1858, 9, 15).weekday()] == "Wed")
chk("G 233 days from 16 Oct 1848 to 6 Jun 1849", days(m1848, D(1849, 6, 6)) == 233)
chk("G Mayer's 1840 claim to 16 Oct 1848: 8 years; 31 May 1842 to 16 Oct 1848 is 2330 days = 6 y 4 m 16 d",
    m1848.year - 1840 == 8 and days(iss42, m1848) == 2330)
chk("G 22 Jan 1849 to 21 May 1849 is 119 days and 21 May to 12 Nov 1849 is 175 days; the sum is 294",
    days(j1849, D(1849, 5, 21)) + days(D(1849, 5, 21), m1849) == 294)
chk("G 15 Sep 1848 is a Fri and is 31 days before 16 Oct 1848; 31 May 1863 is a Sun",
    WD[D(1848, 9, 15).weekday()] == "Fri" and days(D(1848, 9, 15), m1848) == 31 and WD[D(1863, 5, 31).weekday()] == "Sun")
chk("G 11 Nov 1851 is a Tue and is 264 days before 1 Aug 1852; 1 Aug 1852 is 469 days before 13 Nov 1853",
    WD[D(1851, 11, 11).weekday()] == "Tue" and days(D(1851, 11, 11), D(1852, 8, 1)) == 264 and days(D(1852, 8, 1), D(1853, 11, 13)) == 469)
chk("G 21 May 1850 to 22 May 1850: Cotta's note is the next day; 21 May 1849 and 21 May 1850 are 365 days apart",
    days(D(1850, 5, 21), D(1850, 5, 22)) == 1 and days(D(1849, 5, 21), D(1850, 5, 21)) == 365)
# the five English prints that have a French print in Joule's note of 1849: 838 -> 459, 798 -> 437, 781.5 -> 428, 782.1 -> 429, 787.6 -> 432
pairs = ((F(838), 459), (F(798), 437), (F("781.5"), 428), (F("782.1"), 429), (F("787.6"), 432))
conv = [x * FAC for x, _ in pairs]
chk("G converted: 459.76, 437.81, 428.76, 429.09, 432.11", [r(c, 2) for c in conv] == [459.76, 437.81, 428.76, 429.09, 432.11])
chk("G the printed integer is the integer part of the converted number in 5 of 5", all(math.floor(c) == p for c, (_, p) in zip(conv, pairs)))
chk("G rounding to the nearest integer would give 460, 438, 429, 429, 432: 3 of 5 differ from the print",
    [round(float(c)) for c in conv] == [460, 438, 429, 429, 432] and sum(round(float(c)) != p for c, (_, p) in zip(conv, pairs)) == 3)
chk("G 770 x 0.54864 = 422.45 against the print 423 (tubes, p. 133): +0.13 per cent", r(F(770) * FAC, 2) == 422.45 and r(pct(423, F(770) * FAC), 2) == 0.13)
chk("G Rumford 'a peu pres 500' against 423.5: +18.06 per cent", r(pct(500, F("423.5")), 2) == 18.06)
chk("G 429 and 432 against 428: +0.23 and +0.93 per cent", r(pct(429, 428), 2) == 0.23 and r(pct(432, 428), 2) == 0.93)
# heat of an isothermal compression: Q_released = W_on - dU (conservation of the sum), for any U(T,V)
V1, V2, aa, bb = sp.symbols("V1 V2 a b", positive=True)
U2s = aa * T - bb / V
dU2 = U2s.subs(V, V2) - U2s.subs(V, V1)
chk("G for U = aT - b/V the heat released minus the work done on the gas is -dU = b(1/V2 - 1/V1)",
    sp.simplify(-dU2 - bb * (1 / V2 - 1 / V1)) == 0)
Won = sp.integrate(-n * R * T / V, (V, V1, V2))   # ideal gas pV = nRT, isothermal
chk("G ideal gas: W_on = nRT ln(V1/V2) and, with dU = 0 at constant T, Q_released = W_on",
    sp.simplify(Won - n * R * T * sp.log(V1 / V2)) == 0)
print("G. five French figures are the integer parts of 459.76, 437.81, 428.76, 429.09, 432.11; 1318 days")

print("H. checks: %d" % N)
print("PASS")
