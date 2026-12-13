# code/ch15/ep151_numbers.py -- every number of episode 15.1 (Mayer, Annalen 42, issued Tuesday 31 May 1842) that is not a printed number.
# Sections: A dates and day counts; B the three numbers and the ratios; C the proof of p. 236 (Layer 2) with SymPy;
# D what the sentence of p. 240 needs and lacks (sensitivity, inversion of 365); E the conversion of 365 and the modern comparison.
# Standalone: data typed inline from the step 6 reports (EVIDENCE.md Part 20 report 20.1; LIVES Mayer rows); fractions.Fraction and sympy only.
# Run from the book root:  python -X utf8 -I code/ch15/ep151_numbers.py     (prints PASS at the end)
from datetime import date
from fractions import Fraction as F
import sympy as sp

N = 0
OUT = []


def chk(label, cond):
    global N
    N += 1
    assert cond, "FAILED: " + label


def pct(x, ref):
    return (float(x) / float(ref) - 1.0) * 100.0


WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
D = date
days = lambda a, b: (b - a).days

# ---------------------------------------------------------------- A. dates
section = "A"
for dt, wd in ((D(1814, 11, 25), "Fri"), (D(1840, 6, 11), "Thu"), (D(1840, 7, 4), "Sat"), (D(1841, 6, 16), "Wed"), (D(1841, 7, 3), "Sat"),
               (D(1841, 7, 31), "Sat"), (D(1842, 5, 10), "Tue"), (D(1842, 5, 31), "Tue"), (D(1842, 7, 17), "Sun"), (D(1842, 8, 14), "Sun"),
               (D(1878, 1, 24), "Thu"), (D(1878, 3, 20), "Wed"), (D(1878, 11, 30), "Sat")):
    chk("weekday of %s" % dt, WD[dt.weekday()] == wd)
OUT.append("A. weekdays: 13 checked")
issue = D(1842, 5, 31)
chk("Poggendorff letter to issue: 349 days", days(D(1841, 6, 16), issue) == 349)
chk("publisher's letter to issue: 21 days", days(D(1842, 5, 10), issue) == 21)
chk("cover letter 16 June to reminder 3 July 1841: 17 days; to 31 July: 45 days", days(D(1841, 6, 16), D(1841, 7, 3)) == 17 and days(D(1841, 6, 16), D(1841, 7, 31)) == 45)
chk("3 July to 31 July 1841: 28 days", days(D(1841, 7, 3), D(1841, 7, 31)) == 28)
chk("issue to Mayer's letter to Baur, 17 July 1842: 47 days", days(issue, D(1842, 7, 17)) == 47)
chk("issue to the marriage, Sunday 14 August 1842: 75 days", days(issue, D(1842, 8, 14)) == 75)
chk("issue to the letter of Hippolyte Carnot, Saturday 30 November 1878: 13332 days", days(issue, D(1878, 11, 30)) == 13332)
chk("issue to Joule's reading, Thursday 24 January 1878: 13022 days; to Mayer's death: 13077 days",
    days(issue, D(1878, 1, 24)) == 13022 and days(issue, D(1878, 3, 20)) == 13077)
chk("Mayer on the day of issue: 10049 days old", days(D(1814, 11, 25), issue) == 10049)
chk("27 years 6 months 6 days: 25 Nov. 1814 + 27 y 6 m = 25 May 1842, + 6 d = 31 May 1842", days(D(1842, 5, 25), issue) == 6)
chk("Mayer lived 23126 days", days(D(1814, 11, 25), D(1878, 3, 20)) == 23126)
chk("Batavia 11 June 1840 to Surabaya 4 July 1840: 23 days", days(D(1840, 6, 11), D(1840, 7, 4)) == 23)
chk("Surabaya, 4 July 1840, to the issue: 696 days", days(D(1840, 7, 4), issue) == 696)
chk("17 Dec. 1840 is a Thursday, 21 Aug. 1843 a Monday", D(1840, 12, 17).weekday() == 3 and D(1843, 8, 21).weekday() == 0)
chk("17 Dec. 1840 to the issue: 530 days; issue to Cork, 21 Aug. 1843: 447 days", days(D(1840, 12, 17), issue) == 530 and days(issue, D(1843, 8, 21)) == 447)
chk("Joule reading 24 Jan. 1878 to Mayer death 20 Mar. 1878: 55 days", days(D(1878, 1, 24), D(1878, 3, 20)) == 55)
OUT.append("A. day counts: 349, 21, 17, 45, 28, 47, 75, 13332, 13022, 13077, 10049, 23126, 23, 696")

# ---------------------------------------------------------------- B. the three numbers
J_IT = F(41868, 10) / F("9.80665")
chk("J_NIST = 4186.8 / 9.80665 = 426.935", round(float(J_IT), 3) == 426.935)
Q_, W_ = sp.symbols("Q W", positive=True)
J_, A_ = sp.symbols("J A", positive=True)
chk("(15.1) J = W/Q and A = 1/J (SymPy: A*J = 1 when A = Q/W)", sp.simplify((W_ / Q_) * (Q_ / W_)) == 1)
E_R, E_J, E_M = F("436.08"), F(425), F(365)
chk("(15.2) 436.08/425 - 1 = +2.61 per cent", round(pct(E_R, E_J), 2) == 2.61)
chk("(15.2) 436.08/365 - 1 = +19.47 per cent", round(pct(E_R, E_M), 2) == 19.47)
chk("(15.2) 436.08/425 = 1.0261 and 436.08/365 = 1.1947", round(float(E_R / E_J), 4) == 1.0261 and round(float(E_R / E_M), 4) == 1.1947)
chk("(15.2) 425/365 = 1.1644", round(float(E_J / E_M), 4) == 1.1644)
chk("(15.5) 365 against 426.935: -14.51 per cent", round(pct(E_M, J_IT), 2) == -14.51)
chk("(15.5) 425 against 426.935: -0.45 per cent; 436.08 against 426.935: +2.14 per cent", round(pct(E_J, J_IT), 2) == -0.45 and round(pct(E_R, J_IT), 2) == 2.14)
chk("(15.6) 367 against 365: +0.55 per cent", round(pct(367, 365), 2) == 0.55)
chk("365 is 0.8549 of 426.935", round(float(E_M / J_IT), 4) == 0.8549)
OUT.append("B. (15.1) J_NIST %.3f; (15.2) +%.2f and +%.2f per cent, ratio %.4f; (15.5) %.2f per cent; (15.6) +%.2f per cent"
           % (J_IT, pct(E_R, E_J), pct(E_R, E_M), E_J / E_M, pct(E_M, J_IT), pct(367, 365)))

# ---------------------------------------------------------------- C. the proof of p. 236 (Layer 2)
g, d, m, t, c, v = sp.symbols("g d m t c v", positive=True)
# Layer 2 model: constant gravity g, release from rest: c(t) = g t, d(t) = g t^2/2.
ct, dt_ = g * t, g * t ** 2 / 2
tt = sp.solve(sp.Eq(dt_, d), t)[0]
chk("fall through d takes t = sqrt(2d/g)", sp.simplify(tt - sp.sqrt(2 * d / g)) == 0)
c_end = sp.simplify(ct.subs(t, tt))
chk("final speed c = sqrt(2 g d)", sp.simplify(c_end - sp.sqrt(2 * g * d)) == 0)
chk("c^2 = 2 g d", sp.simplify(c_end ** 2 - 2 * g * d) == 0)
v_ = m * g * d                                   # the work of gravity over d: Weyrauch's bracket [v = g m d]
chk("(15.10) m g d = (1/2) m c^2", sp.simplify(v_ - sp.Rational(1, 2) * m * c_end ** 2) == 0)
chk("(15.10) m c^2 = 2 m g d, twice the work", sp.simplify(m * c_end ** 2 - 2 * v_) == 0)
# Mayer's two unit choices: d = 1 passes into c = 1  =>  c^2 = 2 g d gives 1 = 2 g
sol_g = sp.solve(sp.Eq(1 ** 2, 2 * g * 1), g)
chk("(15.11) the choice d = 1 <-> c = 1 holds only for g = 1/2 in those units", sol_g == [sp.Rational(1, 2)])
# the ratio v/(m c^2): v = m d  by unit choice; m c^2 = 2 g m d; the constant of proportionality is 2 g, equal to 1 when g = 1/2
chk("(15.11) mc^2 / (m d) = 2 g, the same for every d (a proportion)", sp.simplify(m * c_end ** 2 / (m * d) - 2 * g) == 0)
# the print's "Erdhalbmesser = infinity": gravity as G M m / r^2 between r = R and r = R + d
G_, M_, R_, r_ = sp.symbols("G M R r", positive=True)
work_exact = sp.integrate(G_ * M_ * m / r_ ** 2, (r_, R_, R_ + d))
g0 = G_ * M_ / R_ ** 2
chk("(15.12) work of the attraction over R .. R+d = m g_R d R/(R+d)", sp.simplify(work_exact - m * g0 * d * R_ / (R_ + d)) == 0)
chk("(15.12) the limit R -> infinity (g held fixed) is m g d", sp.limit(m * g * d * R_ / (R_ + d), R_, sp.oo) == m * g * d)
chk("(15.12) relative difference from m g d is d/(R+d)", sp.simplify(1 - (R_ / (R_ + d))) == sp.simplify(d / (R_ + d)))
chk("(15.12) the difference is small when d << R: d/(R+d) -> 0", sp.limit(d / (R_ + d), R_, sp.oo) == 0)
# a worked example in SI units (the book's own, only the exact constant g_n = 9.80665 of ch15_modern_values.py is used)
import math
c1 = math.sqrt(2 * 9.80665 * 1.0)
chk("m = 1 kg, d = 1 m: c = 4.429 m/s, m c^2 = 19.613 J, (1/2) m c^2 = 9.807 J = m g d",
    round(c1, 3) == 4.429 and round(c1 ** 2, 3) == 19.613 and round(c1 ** 2 / 2, 3) == 9.807)
OUT.append("C. c^2 = 2gd; mgd = (1/2)mc^2; d=1,c=1 needs g = 1/2; example 1 kg, 1 m: c = %.3f, mc^2 = %.3f, mc^2/2 = %.3f" % (c1, c1 ** 2, c1 ** 2 / 2))

# ---------------------------------------------------------------- D. the sentence of p. 240: what it needs and lacks
# Inputs that Mayer 1845 (first edition, p. 15) prints and the 1842 paper does not: rho, c_p, alpha, P.
rho, cp, kk = F("0.0013"), F("0.267"), F("1.421")
P, ainv = F(1033), F(274)
E1845 = P / ainv / (rho * cp * (1 - 1 / kk)) / 100
chk("(15.15) the model of 1845 with its inputs gives 366.612 m", round(float(E1845), 3) == 366.612)
# printed in 1842: k only. Sensitivity of E to k: d ln E / dk = -1/(k(k-1))
Es, ks = sp.symbols("E k", positive=True)
Ef = sp.symbols("P h rho c_p", positive=True)
Pp, hh, rr, cc_ = Ef
Em = Pp * hh / (rr * cc_ * (1 - 1 / ks))
dl = sp.simplify(sp.diff(sp.log(Em), ks))
chk("(15.16) d ln E / dk = -1/(k (k-1))", sp.simplify(dl + 1 / (ks * (ks - 1))) == 0)
slope = float(dl.subs(ks, sp.Rational(1421, 1000)))
chk("(15.16) at k = 1.421 the slope is -1.6716 per unit k", round(slope, 4) == -1.6716)
chk("(15.16) k + 0.001 changes E by -0.167 per cent", round(slope * 0.001 * 100, 3) == -0.167)
E_k1415 = P / ainv / (rho * cp * (1 - 1 / F("1.415"))) / 100
chk("(15.16) k = 1.415 gives 370.3 m, +1.0 per cent", round(float(E_k1415), 1) == 370.3 and round(pct(E_k1415, E1845), 1) == 1.0)
chk("(15.16) 1.421 is 0.42 per cent above 1.415", round(pct(kk, F("1.415")), 2) == 0.42)
# c_p needed for 365, other inputs of 1845 kept
cp_need = P / ainv / (rho * (1 - 1 / kk) * 365 * 100)
chk("(15.17) 365 with the other inputs of 1845 needs c_p = 0.2682", round(float(cp_need), 4) == 0.2682)
chk("(15.17) 0.2682 against the 0.267 of 1845: +0.44 per cent", round(pct(cp_need, cp), 2) == 0.44)
# k needed for 365
one_minus = P / ainv / (rho * cp * 365 * 100)
k_need = 1 / (1 - one_minus)
chk("(15.17) 365 with c_p = 0.267 needs k = 1.4236", round(float(k_need), 4) == 1.4236)
chk("(15.17) the needed k is 0.19 per cent above 1.421", round(pct(k_need, kk), 2) == 0.19)
# 365 as a fraction of 366.612
chk("365 / 366.612 = 0.99560 (365 is 0.440 per cent below the recomputed number)", round(365 / float(E1845), 5) == 0.99560 and round(pct(365, E1845), 3) == -0.440)
# what is printed in 1842: the number of printed data
printed_1842 = {"k": "1.421 (gesetzt)", "result": "circa 365 m", "heat unit": "0 to 1 C of an equal weight of water"}
needed_1845 = ["rho = 0.0013 g/cm3", "c_p = 0.267", "1/274 per degree", "P = 1033 g/cm2"]
chk("1842 prints 1 of the 5 numbers of the chain (k); 4 are not printed", len(printed_1842) == 3 and len(needed_1845) == 4)
OUT.append("D. 1845 model with its inputs: %.3f m; slope d lnE/dk = %.4f; k=1.415: %.1f m (%+.1f per cent); c_p needed %.4f; k needed %.4f"
           % (E1845, slope, E_k1415, pct(E_k1415, E1845), cp_need, k_need))

# ---------------------------------------------------------------- E. 365 as a fall of mercury and units
# (the 1845 pamphlet gives 367 m as 1130 Pariser Fuss; the book does not convert the Fuss)
chk("365 m for 1 kg of water by 1 degree C: 1 kcal IT = 426.935 kgf m, so 365 kgf m is 0.855 kcal IT", round(365 / float(J_IT), 3) == 0.855)
chk("the inverse A = 1/J: A of 365 is 0.002740 and A of 426.935 is 0.002342", round(1 / 365, 6) == 0.002740 and round(1 / float(J_IT), 6) == 0.002342)

for line in OUT:
    print(line)
print("checks:", N)
print("PASS")
