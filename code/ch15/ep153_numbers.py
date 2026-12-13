# code/ch15/ep153_numbers.py -- every number of episode 15.3 (Mayer 1845 and Holtzmann 1845) that is not a printed number.
# Sections: A dates and day counts; B Mayer 1845 p. 15 (15.121, 15.122, 15.124); C Layer 2 of Mayer (15.123),
# the footnote S(K-1)/K and the coal number; D Holtzmann 1845 pp. 12 to 13 (15.125) and the split of the 2,04 per cent;
# E comparisons and units (15.126, 15.128, 15.129).
# Standalone: data typed inline from the printed pages (images read); fractions, datetime and sympy.
# Run from the book root:  python -X utf8 -I code/ch15/ep153_numbers.py     (prints PASS at the end)
import math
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


def show(label, x):
    print("  %-62s %s" % (label, x))


WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
days = lambda a, b: (b - a).days

# ---------------------------------------------------------------- A. dates
for dt, wd in ((D(1843, 8, 21), "Mon"), (D(1843, 11, 1), "Wed"), (D(1845, 8, 11), "Mon"), (D(1845, 9, 17), "Wed"),
               (D(1842, 8, 14), "Sun"), (D(1844, 6, 11), "Tue"), (D(1844, 8, 30), "Fri"), (D(1842, 5, 31), "Tue"),
               (D(1845, 8, 6), "Wed")):
    chk("weekday of %s" % dt, WD[dt.weekday()] == wd)
issue, cork, colding = D(1842, 5, 31), D(1843, 8, 21), D(1843, 11, 1)
reusch, griesinger, joule_letter = D(1845, 8, 11), D(1845, 9, 17), D(1845, 8, 6)
chk("(15.127) Cork to Colding: 72 days", days(cork, colding) == 72)
chk("(15.127) issue to Colding: 519 days", days(issue, colding) == 519)
chk("(15.127) Cork to Griesinger's letter: 758 days", days(cork, griesinger) == 758)
chk("(15.127) issue to Reusch copy: 1168 days", days(issue, reusch) == 1168)
chk("issue to Griesinger's letter: 1205 days", days(issue, griesinger) == 1205)
chk("issue to Joule's letter of 6 Aug. 1845: 1163 days", days(issue, joule_letter) == 1163)
chk("Joule's letter to Griesinger's letter: 42 days", days(joule_letter, griesinger) == 42)
chk("issue to Colding = 447 + 72", days(issue, cork) + days(cork, colding) == 519)
chk("Mayer's marriage 14 Aug. 1842 to Colding's letter: 444 days", days(D(1842, 8, 14), colding) == 444)
chk("Mayer's letter to Griesinger 11 June 1844 to Baur 30 Aug. 1844: 80 days", days(D(1844, 6, 11), D(1844, 8, 30)) == 80)
chk("Reusch copy 11 Aug. 1845 to Reusch's reply 26 Apr. 1854: 3180 days", days(reusch, D(1854, 4, 26)) == 3180)
show("weekday of 26 Apr. 1854", WD[D(1854, 4, 26).weekday()])
print("A. weekdays 9; days 72, 519, 758, 1168, 1205, 1163, 42, 444, 80, 3180")

# ---------------------------------------------------------------- B. Mayer 1845 p. 15
rho = F("0.0013")        # g per cm^3 of air at 0 deg and 0,76 m
cp = F("0.267")          # Delaroche and Berard
k = F("1.421")           # Dulong 1 : 1,421
alpha = F(1, 274)        # expansion per degree
P = F(1033)              # g on 1 cm^2
chk("B 0,0013 x 0,267 = 0,0003471 (print 0,000347)", rho * cp == F("0.0003471") and r(rho * cp, 6) == 0.000347)
chk("B 0,000347 / 1,421 = 0,000244 (print)", r(F("0.000347") / k, 6) == 0.000244)
chk("B 0,000347 - 0,000244 = 0,000103 (print)", F("0.000347") - F("0.000244") == F("0.000103"))
y = rho * cp * (1 - 1 / k)
chk("(15.121) y = 0,000102835 from the raw inputs", r(y, 9) == 0.000102835)
chk("(15.121) y rounds to the printed 0,000103", r(y, 6) == 0.000103)
M = F(100)               # cm per m: P alpha / y is a fall in cm; the print gives metres
E_M = P * alpha / y / M
chk("(15.122) E_M raw = 366,612", r(E_M, 3) == 366.612)
E_M_round = P * alpha / F("0.000103") / M
chk("(15.122) E_M with the rounded y = 366,027", r(E_M_round, 3) == 366.027)
chk("(15.122) raw against 367: -0,106 per cent", r(pct(E_M, 367), 3) == -0.106)
chk("(15.122) rounded y against 367: -0,265 per cent", r(pct(E_M_round, 367), 3) == -0.265)
chk("B 1033 g on 1 cm^2 for a column of 76 cm: 13,59 g per cm^3 of mercury (not printed)", r(P / 76, 2) == 13.59)
chk("B Holtzmann's 10333 kg on 1 m^2 is 1033,3 g on 1 cm^2", r(F(10333) * 1000 / 10000, 1) == 1033.3)
chk("B the print's rise of the column: 1/274 cm; 1033 g x 1/274 = 3,7701 g cm", r(P * alpha, 4) == 3.7701)
y_H = rho * cp * (1 - 1 / F("1.415"))
E_k415 = P * alpha / y_H / M
chk("(15.124) k = 1,415 in Mayer's form: 370,3", r(E_k415, 1) == 370.3)
chk("(15.124) 370,3 is +1,0 per cent above 366,612", r(pct(E_k415, E_M), 1) == 1.0)
cp_R = F("0.2375")
E_cpR = P * alpha / (rho * cp_R * (1 - 1 / k)) / M
chk("(15.124) c_p = 0,2375 gives 412,149", r(E_cpR, 3) == 412.149)
chk("(15.124) 412,149 is +12,4 per cent above 366,612", r(pct(E_cpR, E_M), 1) == 12.4)
chk("(15.124) E scales with 1/c_p: 366,612 x 0,267/0,2375 = 412,149", r(E_M * cp / cp_R, 3) == 412.149)
chk("B Delaroche and Berard: the mean of 0,2498, 0,2813 and 0,2697 is 0,2669 (ledger L-H11-14)",
    r((F("0.2498") + F("0.2813") + F("0.2697")) / 3, 4) == 0.2669)
chk("B Delaroche and Berard: the three values span 12,6 per cent (0,2813 against 0,2498)", r(pct(F("0.2813"), F("0.2498")), 1) == 12.6)
chk("B the c_p of 0,2669 rounds to Mayer's 0,267", r(F("0.2669"), 3) == 0.267)
show("E_M raw, E_M rounded, k=1,415, c_p=0,2375", (r(E_M, 4), r(E_M_round, 4), r(E_k415, 4), r(E_cpR, 4)))
# the print's other pair: 367 m and 1130 Pariser Fuss
show("367 m / 1130 Pariser Fuss (m per print-foot)", r(F(367, 1130), 4))
print("B. y, E_M, E_M(rounded y), k=1,415, c_p=0,2375")

# ---------------------------------------------------------------- C. Layer 2 and the footnote
Ps, al, rh, cpS, kS = sp.symbols("P alpha rho c_p k", positive=True)
Ecore = Ps * al / (rh * cpS * (1 - 1 / kS))
chk("(15.123) E = P alpha/(rho c_p (1-1/k)) = P alpha k/(rho c_p (k-1))",
    sp.simplify(Ecore - Ps * al * kS / (rh * cpS * (kS - 1))) == 0)
# the model: work per cm^3 per degree = P alpha; heat taken = rho (c_p - c_v) with c_v = c_p/k; E x heat = work
cv = sp.symbols("c_v", positive=True)
Esym = sp.symbols("E", positive=True)
sol = sp.solve(sp.Eq(Esym * rh * (cpS - cv), Ps * al), Esym)[0]
chk("(15.123) E from heat x E = work, c_v = c_p/k, gives the same form",
    sp.simplify(sol.subs(cv, cpS / kS) - Ecore) == 0)
dlog = sp.simplify(kS * sp.diff(sp.log(Ecore), kS))
chk("C d ln E / d ln k = -1/(k-1)", sp.simplify(dlog + 1 / (kS - 1)) == 0)
chk("C at k = 1,421 the log derivative is -2,375", r(-1 / (k - 1), 3) == -2.375)
dlogcp = sp.simplify(cpS * sp.diff(sp.log(Ecore), cpS))
chk("C d ln E / d ln c_p = -1", sp.simplify(dlogcp + 1) == 0)
# the footnote of p. 15: S (K-1)/K for two gases against 0,421/1,421
ref = F("0.421") / F("1.421")
co2 = F("1.175") * F("0.338") / F("1.338")
olef = F("1.531") * F("0.240") / F("1.240")
chk("C footnote: 0,421/1,421 = 0,29627", r(ref, 5) == 0.29627)
chk("C footnote: CO2 1,175 x 0,338/1,338 = 0,29682", r(co2, 5) == 0.29682)
chk("C footnote: olefiant 1,531 x 0,240/1,240 = 0,29632", r(olef, 5) == 0.29632)
show("CO2, olefiant against 0,29627 (per cent)", (r(pct(co2, ref), 3), r(pct(olef, ref), 3)))
chk("C footnote: both within 0,2 per cent of 0,421/1,421", abs(pct(co2, ref)) < 0.2 and abs(pct(olef, ref)) < 0.2)
# coal: 8558 degrees x 1130 Pariser Fuss
chk("C Liebig's 8558 x 1130 = 9 670 540 (print 9670000)", 8558 * 1130 == 9670540)
show("print 9670000 against 9 670 540 (per cent)", r(pct(9670000, 9670540), 4))
print("C. Layer 2 identity, derivatives, footnote, coal")

# ---------------------------------------------------------------- D. Holtzmann 1845 pp. 12 to 13
Dp = F(10333)            # kg (weight of the atmosphere on 1 m^2)
rho_H = F("1.299")       # kg per m^3 at 0 deg
ell = Dp / rho_H         # Holtzmann's k, the height of the homogeneous atmosphere, in m
chk("D 10333/1,299 = 7954,58 (print 7955)", r(ell, 2) == 7954.58 and round(float(ell)) == 7955)
alphaH = F("0.003668")   # after Magnus
b = F("0.267")
ratio_H = F("1.415")     # c/c1 from the speed of sound
c1 = b / ratio_H
chk("D c1 = 0,267/1,415 = 0,1887 (print 0,189)", r(c1, 4) == 0.1887 and r(c1, 3) == 0.189)
diff_print = F("0.078")  # printed c - c1
chk("D printed c - c1 = 0,267 - 0,189 = 0,078", F("0.267") - F("0.189") == diff_print)
num = F(7955) * alphaH
chk("D the printed numerator 7955 x 0,003668 = 29,1789", r(num, 4) == 29.1789)
E_H = num / diff_print
chk("(15.125) E_H = 7955 x 0,003668 / 0,078 = 374,09", r(E_H, 2) == 374.09)
diff_exact = b - c1
chk("D exact c - c1 = 0,07831", r(diff_exact, 5) == 0.07831)
E_H_exact = num / diff_exact
chk("D with the exact c - c1 the value is 372,6", r(E_H_exact, 1) == 372.6)
chk("D the value with the exact c - c1 (372,6) is +1,6 per cent above Mayer's 366,612", r(pct(E_H_exact, E_M), 1) == 1.6)
show("c - c1 exact; E_H with it; 7954,58 in place of 7955", (r(diff_exact, 6), r(E_H_exact, 3), r(ell * alphaH / diff_print, 3)))
# limits
def a_lim(bb, ratio, round_c1):
    cc1 = bb / ratio
    if round_c1:
        cc1 = F(round(float(cc1) * 1000), 1000)
    return num / (bb - cc1)

lo_raw, hi_raw = a_lim(F("0.290"), F("1.415"), False), a_lim(F("0.250"), F("1.372"), False)
lo_rnd, hi_rnd = a_lim(F("0.290"), F("1.415"), True), a_lim(F("0.250"), F("1.372"), True)
chk("(15.125) lower limit unrounded 343,1", r(lo_raw, 1) == 343.1)
chk("(15.125) upper limit unrounded 430,5", r(hi_raw, 1) == 430.5)
chk("D lower limit with c1 rounded to three decimals: 343,3 (print 343)", r(lo_rnd, 1) == 343.3 and round(float(lo_rnd)) == 343)
chk("D upper limit with c1 rounded to three decimals: 429,1 (print 429)", r(hi_rnd, 1) == 429.1 and round(float(hi_rnd)) == 429)
chk("(15.125) print 429 is 0,3 per cent below 430,5", r(pct(429, hi_raw), 1) == -0.3)
chk("D the middle 374 is between 343 and 429; 374 - 343 = 31 and 429 - 374 = 55", 374 - 343 == 31 and 429 - 374 == 55)
chk("D Holtzmann's 'um etwa 40': 40 is 10,7 per cent of 374", r(40 / 374 * 100, 1) == 10.7)
show("limits unrounded; limits with c1 rounded", ((r(lo_raw, 3), r(hi_raw, 3)), (r(lo_rnd, 3), r(hi_rnd, 3))))
# the same formula as Mayer's: a = ell alpha kappa / (c (kappa - 1))
l, aH, kap, cc = sp.symbols("ell alpha_H kappa c", positive=True)
Hform = l * aH / (cc - cc / kap)
Mform = l * aH * kap / (cc * (kap - 1))
chk("D Holtzmann's l alpha/(c - c1) with c1 = c/kappa equals Mayer's form with P/rho = l",
    sp.simplify(Hform - Mform) == 0)
# the split of 374,09 / 366,612
f_k = (F("1.415") / F("0.415")) / (F("1.421") / F("0.421"))
f_a = alphaH * 274
f_l = F(7955) / (P / rho / 100)      # P/rho in cm -> m: 1033/0,0013 cm = 794 615,4 cm = 7946,15 m
f_c = diff_exact / diff_print          # E_H printed = E_H_exact x f_c ... see the check below
chk("D P/rho = 794 615,4 cm = 7946,154 m", r(P / rho / 100, 3) == 7946.154)
product = f_k * f_a * f_l * f_c
chk("D the four factors multiply to E_H/E_M exactly", abs(float(product) - float(E_H / E_M)) < 1e-12)
chk("D E_H / E_M = 1,0204", r(E_H / E_M, 4) == 1.0204)
chk("D the difference 374,09 against 366,612 is +2,04 per cent", r(pct(E_H, E_M), 2) == 2.04)
show("factor k (1,415 against 1,421)", r(f_k, 5))
show("factor alpha (0,003668 against 1/274)", r(f_a, 6))
show("factor ell (7955 against 7946,154)", r(f_l, 5))
show("factor rounding of c - c1 (0,07831 against 0,078)", r(f_c, 5))
show("product", r(product, 5))
for nm, f in (("k", f_k), ("alpha", f_a), ("ell", f_l), ("c-c1", f_c)):
    show("share of the +2,04 per cent: ln factor / ln total, %s" % nm, r(math.log(float(f)) / math.log(float(E_H / E_M)) * 100, 1))
chk("D the largest factor is the ratio k (1,01017) and the smallest is ell", f_k > f_c > f_a > f_l or f_k > f_a > f_c > f_l)
print("D. Holtzmann: 374,09; limits; the identity; the four factors")

# ---------------------------------------------------------------- E. comparisons
Jit = F(41868, 10) / F("9.80665")
chk("E J_NIST = 4186,8/9,80665 = 426,935", r(Jit, 3) == 426.935)
chk("(15.126) 374 against 367: +1,9 per cent", r(pct(374, 367), 1) == 1.9)
chk("(15.126) 1,415 against 1,421: -0,42 per cent", r(pct(F("1.415"), F("1.421")), 2) == -0.42)
chk("(15.128) 367 against 426,935: -14,04 per cent", r(pct(367, Jit), 2) == -14.04)
chk("(15.128) 374 against 426,935: -12,40 per cent", r(pct(374, Jit), 2) == -12.40)
chk("E 365 (1842) to 367 (1845): +0,55 per cent", r(pct(367, 365), 2) == 0.55)
chk("E 365 against 426,935: -14,51 per cent", r(pct(365, Jit), 2) == -14.51)
chk("E the reprint's 425 is -0,45 per cent from 426,935", r(pct(425, Jit), 2) == -0.45)
chk("E 366,612 against 426,935: -14,13 per cent", r(pct(E_M, Jit), 2) == -14.13)
show("E_H 374,09 against 426,935", r(pct(E_H, Jit), 2))
print("E. comparisons")
print("checks:", N)
print("PASS")
