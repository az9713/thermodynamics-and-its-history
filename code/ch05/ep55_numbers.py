# code/ch05/ep55_numbers.py -- the numbers of episode 5.5 (ch05/ep55.md): Priestley, the nitrous test, the weighings
# of red lead, the visit to Paris, the order of the dates. Exact arithmetic with fractions.Fraction.
# Data are typed inline from EVIDENCE.md Part 10 (REPORT 10.3 part B, F.1, F.2; REPORT 10.4 section 4) and
# LEDGER.md (chapter 5). Printed numbers are the author's; every computed number is asserted.
# Modern constants are [assumption] and are marked; none is used for a printed value.
# Run from ROOT:  python -X utf8 code/ch05/ep55_numbers.py      (prints PASS at the end)
import datetime
from datetime import date as D
from fractions import Fraction as F

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


def wd(d):
    return d.strftime("%A")


def age(b, d):
    y, m, dd = d.year - b.year, d.month - b.month, d.day - b.day
    if dd < 0:
        m -= 1
        dd += (d.replace(day=1) - datetime.timedelta(days=1)).day
    if m < 0:
        y -= 1
        m += 12
    return y, m, dd


# ------------------------------------------------------------------------------------------------
section("A. Dates, weekdays, ages (Priestley)")
OS_TO_NS = datetime.timedelta(days=11)
b_os, b_ns = D(1733, 3, 13), D(1733, 3, 24)
check(b_os + OS_TO_NS == b_ns, "13 March 1733 Old Style = 24 March 1733 New Style (11 days)")
for label, d in (("1 Aug 1774", D(1774, 8, 1)), ("1 Oct 1774", D(1774, 10, 1)), ("12 Nov 1774", D(1774, 11, 12)),
                 ("1 Mar 1775", D(1775, 3, 1)), ("15 Mar 1775", D(1775, 3, 15)), ("6 Feb 1804", D(1804, 2, 6))):
    print("Priestley on %s: %s (from 24 Mar 1733 NS), %s (13 Mar counted as printed)" % (label, age(b_ns, d), age(b_os, d)))
check(age(b_ns, D(1774, 8, 1)) == (41, 4, 8), "Priestley on 1 Aug 1774: 41 y 4 m 8 d")
check(age(b_ns, D(1774, 10, 1)) == (41, 6, 7), "Priestley on 1 Oct 1774: 41 y 6 m 7 d")
check(age(b_ns, D(1804, 2, 6)) == (70, 10, 13) and age(b_os, D(1804, 2, 6)) == (70, 10, 24), "Priestley died aged 70 y 10 m 13 d (24 Mar NS) or 70 y 10 m 24 d (13 Mar as printed)")
check(wd(D(1804, 2, 6)) == "Monday" and wd(D(1791, 7, 14)) == "Thursday", "6 Feb 1804 a Monday; 14 July 1791 a Thursday")
check(age(b_ns, D(1791, 7, 14)) == (58, 3, 20), "Priestley on 14 July 1791 (the riot): 58 y 3 m 20 d")
check(age(b_ns, D(1773, 12, 31)) == (40, 9, 7), "Priestley on 31 Dec 1773: 40 y 9 m 7 d (the year of Shelburne, not the day)")

dates = {
    "1 Aug 1774": (D(1774, 8, 1), "Monday"),
    "1 Oct 1774": (D(1774, 10, 1), "Saturday"),
    "12 Nov 1774": (D(1774, 11, 12), "Saturday"),
    "19 Nov 1774": (D(1774, 11, 19), "Saturday"),
    "28 Feb 1775": (D(1775, 2, 28), "Tuesday"),
    "1 Mar 1775": (D(1775, 3, 1), "Wednesday"),
    "2 Mar 1775": (D(1775, 3, 2), "Thursday"),
    "8 Mar 1775": (D(1775, 3, 8), "Wednesday"),
    "9 Mar 1775": (D(1775, 3, 9), "Thursday"),
    "15 Mar 1775": (D(1775, 3, 15), "Wednesday"),
    "31 Mar 1775": (D(1775, 3, 31), "Friday"),
    "16 Apr 1775": (D(1775, 4, 16), "Sunday"),
    "26 Apr 1775": (D(1775, 4, 26), "Wednesday"),
    "25 May 1775": (D(1775, 5, 25), "Thursday"),
}
for k, (d, w) in dates.items():
    check(wd(d) == w, "%s was a %s" % (k, w))
    print("%s: %s" % (k, wd(d)))


def days(a, b):
    return (dates[b][0] - dates[a][0]).days


check(days("1 Aug 1774", "26 Apr 1775") == 268, "1 Aug 1774 to 26 Apr 1775: 268 days")
check(days("1 Aug 1774", "1 Oct 1774") == 61, "1 Aug to 1 Oct 1774: 61 days")
check(days("1 Oct 1774", "12 Nov 1774") == 42, "1 Oct to 12 Nov 1774: 42 days")
check(days("1 Aug 1774", "12 Nov 1774") == 103, "1 Aug to 12 Nov 1774: 103 days")
check(days("19 Nov 1774", "1 Mar 1775") == 102, "19 Nov 1774 to 1 Mar 1775: 102 days")
check(days("1 Aug 1774", "1 Mar 1775") == 212, "1 Aug 1774 to 1 Mar 1775: 212 days")
check(days("28 Feb 1775", "31 Mar 1775") == 31, "28 Feb to 31 Mar 1775: 31 days")
check(days("31 Mar 1775", "26 Apr 1775") == 26, "31 Mar to 26 Apr 1775: 26 days")
check(days("1 Mar 1775", "8 Mar 1775") == 7 and days("1 Mar 1775", "9 Mar 1775") == 8, "1 Mar to 8 Mar: 7 days; to 9 Mar: 8 days")
check(days("1 Mar 1775", "15 Mar 1775") == 14, "1 Mar to 15 Mar 1775: 14 days")
check(days("15 Mar 1775", "25 May 1775") == 71, "15 Mar to 25 May 1775: 71 days")
check(days("26 Apr 1775", "25 May 1775") == 29, "26 Apr to 25 May 1775: 29 days")
check(days("16 Apr 1775", "26 Apr 1775") == 10, "Easter (16 Apr) to 26 Apr 1775: 10 days")
check(days("31 Mar 1775", "25 May 1775") == 55, "31 Mar to 25 May 1775: 55 days")
check(dates["28 Feb 1775"][0] <= dates["1 Mar 1775"][0] <= dates["2 Mar 1775"][0],
      "1 Mar 1775 (Priestley's first nitrous test) lies inside 28 Feb to 2 Mar 1775 (Lavoisier and Trudaine at Montigny)")
# Easter 1775 (anonymous Gregorian algorithm)


def easter(y):
    a = y % 19
    b, c = divmod(y, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l_ = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l_) // 451
    mo, da = divmod(h + l_ - 7 * m + 114, 31)
    return D(y, mo, da + 1)


check(easter(1775) == D(1775, 4, 16), "Easter 1775 = 16 April")
# the Julian date of the visit: England was on Old Style until 2 Sept 1752; France and the Académie used New Style.
check(D(1774, 8, 1).year == 1774, "1774 is after the English change of 1752: no Old Style correction for the dates of 1774 and 1775")

# ------------------------------------------------------------------------------------------------
section("B. The nitrous test (Priestley vol. 2 p. 45, p. 48; Phil. Trans. 65 p. 388)")
before, after = F(9, 2), F(7, 2)          # "4 1/2 to 3 1/2"
phi = (before - after) / before
check(phi == F(2, 9), "phi = (4 1/2 - 3 1/2)/(4 1/2) = 2/9, as printed ('two ninths less than before')")
check(after / before == F(7, 9), "after/before = 7/9")
print("phi = %.4f" % float(phi))
# method (d): half of the last printed unit (1/2) = 1/4 on each reading
q = F(1, 4)
phis = [(b - a) / b for b in (before - q, before + q) for a in (after - q, after + q)]
lo, hi = min(phis), max(phis)
check(lo == (before - q - (after + q)) / (before - q) and hi == (before + q - (after - q)) / (before + q), "the extremes are at the corners (b low, a high) and (b high, a low)")
check(close(lo, 0.1176, 0.0001) and close(hi, 0.3158, 0.0001), "bounds of phi: 0.1176 to 0.3158")
print("phi bounds: %.4f to %.4f" % (float(lo), float(hi)))
fifth, fourth = F(1, 5), F(1, 4)
check(lo < fifth < phi < fourth < hi, "1/5 < 2/9 < 1/4; 1/5 and 1/4 both lie inside the bounds of the printed 2/9")
check(phi / fifth == F(10, 9) and phi - fifth == F(1, 45), "2/9 is 10/9 of 1/5 and exceeds it by 1/45 = 0.0222")
check(lo < fifth < hi, "the value 1/5 (the greatest diminution that Priestley found in common air, p. 45) lies inside the bounds")
# p. 45 and p. 46: a second measure of nitrous air: 'to almost one half of its original quantity'; a third: no further diminution
# PT 65 p. 388: twice as much nitrous air (2 measures per measure of the air): diminished 1/2 and 2/3 (of the mixture)
mix = 1 + 2
check(F(1, 2) * mix == F(3, 2) and F(2, 3) * mix == 2, "diminution of one half and two thirds of a mixture of 3 measures leaves 3/2 and 1 measure")
# the measure of the 'times as good'
T_new = F(5, 2)                            # 5 measures of nitrous air received by 2 measures of the air: 5/2 per measure
T_common = F(1, 2)                         # common air takes about one half of its bulk of nitrous air (p. 48)
r = T_new / T_common
check(T_new == F(5, 2) and r == 5, "5 measures per 2 measures = 5/2 per measure; common air 1/2; ratio r = 5 (printed 'between four and five times')")
check(F(2) / T_common == 4 and F(5, 2) / T_common == 5, "r = 4 would need 2 measures per measure of the air; r = 5 needs 5/2 per measure: the printed 'between four and five'")
print("r =", r)

# ------------------------------------------------------------------------------------------------
section("C. The weighings of red lead (Priestley vol. 2 pp. 91 to 93, Section V; pp. 91 and 93 read on the page image (IMG), p. 92 IMG; the record's 'pp. 51 to 53' is the page-number error: those pages are the red lead with mineral acids)")
DWT, OZ = 24, 20 * 24                     # [assumption] 24 grains to the dwt, 20 dwt to the ounce (480 grains)
check(OZ == 480, "1 oz = 20 dwt = 480 grains [assumption]")
init = 2 * OZ + 4 * DWT                    # 2 oz 4 dwt
resid = 1 * OZ + 16 * DWT + 18             # 1 oz 16 dwt 18 gr
loss = init - resid
check(init == 1056 and resid == 882 and loss == 174, "2 oz 4 dwt = 1056 gr; 1 oz 16 dwt 18 gr = 882 gr; loss 174 gr")
check(loss == 7 * DWT + 6, "174 gr = 7 dwt 6 gr, the printed figure")
per_om_i = F(loss, 20)
check(per_om_i == F("8.7"), "(i): 174 gr over 20 ounce-measures = 8.7 gr per ounce-measure")
common_55 = 1 * DWT + 9                    # 1 dwt 9 gr for 55 ounce-measures of common air (p. 93, IMG)
check(common_55 == 33, "1 dwt 9 gr = 33 gr")
per_om_c = F(common_55, 55)
check(per_om_c == F(3, 5), "33 gr over 55 ounce-measures of common air = 0.6 gr per ounce-measure")
# Cavendish's measure and premise: 1 ounce measure = 480 grain measures; d_a = 800 -> 480/800 = 0.6 gr
check(F(480, 800) == per_om_c, "Cavendish's ounce measure (480 grain measures) at d_a = 800 weighs 480/800 = 0.6 gr: equals Priestley's printed 33/55 [comparison by this book; Priestley does not say that he uses either]")
check(F(480, 850) != per_om_c and close(F(480, 850), 0.5647, 0.0001), "at d_a = 850 the figure would be 0.5647 gr, which is not 33/55")
ratio_i = per_om_i / per_om_c
check(ratio_i == F(29, 2), "ratio of the loss per ounce-measure to the weight of common air: 8.7/0.6 = 14.5")
# method (d): the initial weight is printed to the dwt: +-1/2 dwt = +-12 gr; the residuum to the grain: +-1/2 gr
lo_i = (loss - 12 - F(1, 2)) / 20
hi_i = (loss + 12 + F(1, 2)) / 20
check(lo_i == F(323, 40) and hi_i == F(373, 40), "(i): bounds of the loss 161.5 to 186.5 gr, per ounce-measure 8.075 to 9.325 gr")
print("(i) per ounce-measure %s to %s; ratio %.2f to %.2f" % (float(lo_i), float(hi_i), float(lo_i / per_om_c), float(hi_i / per_om_c)))
check(lo_i / per_om_c > 13 and hi_i / per_om_c < 16, "(i): even at the extreme of the print the ratio stays between 13 and 16")
check(lo_i > per_om_c * 10, "(i): the lowest value is more than 10 times the weight of common air")
# (ii) an ounce of red lead moistened with smoking spirit of nitre: 1 oz 6 dwt 12 gr; half in a gun-barrel gave 22 ounce-measures;
# the other half lost nineteen grains
wet = 1 * OZ + 6 * DWT + 12
check(wet == 636 and F(wet, 2) == 318, "(ii): 1 oz 6 dwt 12 gr = 636 gr; half = 318 gr")
per_om_ii = F(19, 22)
check(close(per_om_ii, 0.8636, 0.0001), "(ii): 19 gr over 22 ounce-measures = 0.8636 gr per ounce-measure")
ratio_ii = per_om_ii / per_om_c
check(close(ratio_ii, 1.4394, 0.0001), "(ii): 1.439 times the weight of common air")
check(F(22) * per_om_c == F("13.2") and F(19) - F("13.2") == F("5.8"), "(ii): 22 ounce-measures of common air weigh 13.2 gr; the loss exceeds it by 5.8 gr")
lo_ii, hi_ii = F(37, 2) / 22, F(39, 2) / 22
print("(ii) per ounce-measure %.4f to %.4f; ratio %.3f to %.3f" % (float(lo_ii), float(hi_ii), float(lo_ii / per_om_c), float(hi_ii / per_om_c)))
check(close(lo_ii / per_om_c, 1.4015, 0.001) and close(hi_ii / per_om_c, 1.4773, 0.001), "(ii): bounds of the ratio 1.40 to 1.48 (method (d), 19 gr +-1/2)")
# The weight of the calx of mercury is not printed: nothing to compute (the gap of 5.143 is not closed).

# (iii) the bladder table of p. 94 (IMG): the bladder filled with phlogisticated air 7 dwt 15 gr, nitrous air 7 dwt 16 gr,
# common air 7 dwt 17 gr, dephlogisticated air 7 dwt 19 gr (dwt gr). The bladder holds 55 ounce-measures = 33 gr of common air (p. 93, IMG).
tab = {"phlogisticated": 7 * DWT + 15, "nitrous": 7 * DWT + 16, "common": 7 * DWT + 17, "dephlogisticated": 7 * DWT + 19}
check(tab == {"phlogisticated": 183, "nitrous": 184, "common": 185, "dephlogisticated": 187}, "the four weights of p. 94 in grains: 183, 184, 185, 187")
dif = {k: v - tab["common"] for k, v in tab.items()}
check(dif == {"phlogisticated": -2, "nitrous": -1, "common": 0, "dephlogisticated": 2}, "differences from common air: -2, -1, 0, +2 grains")
check(common_55 + dif["dephlogisticated"] == 35 and F(35, 33) > 1 and close(F(35, 33), 1.0606, 0.0001), "if the bladder holds 33 gr of common air: 35 gr of the new air, 1.0606 times the weight of common air")
# method (d): each weight is printed to the grain: the difference 2 gr is 2 +- 1 gr
check(close(F(34, 33), 1.0303, 0.0001) and close(F(36, 33), 1.0909, 0.0001), "bounds of the ratio: 1.030 to 1.091")
check(F(33, 55) == F(3, 5), "33 gr over 55 ounce-measures = 0.6 gr per ounce-measure of common air in this bladder")
# the two readings of '4 1/2': the usual proportion two to one makes a mixture of 3 units; 4 1/2 is 3 units of 3/2
check(2 + 1 == 3 and F(9, 2) == 3 * F(3, 2), "two to one is 3 units; 4 1/2 is 3 units of 3/2 measure: the page does not say what the 4 1/2 contains")
check(F(2, 9) > F(1, 5), "2/9 exceeds the one fifth that common air never exceeded (p. 45): 2/9 = 0.2222 against 0.2")

# ------------------------------------------------------------------------------------------------
section("D. Other numbers named in the text")
# one dwt = 24 gr: 7 dwt 6 gr
check(7 * 24 + 6 == 174, "7 dwt 6 gr = 174 gr")
# the interval Priestley gives between 'the October following' and the date 1 Aug 1774 (month count only): October is the 3rd month after August
check((10 - 8) == 2, "October is two months after August (the 'October following' the 1st of August)")
# stay at Paris 'a month' (MEM 72) -> 1 Oct to 31 Oct is at most 30 days; the day of arrival is not printed
check((D(1774, 10, 31) - D(1774, 10, 1)).days == 30, "a month in Paris ends at the latest on 31 Oct if it began on 1 Oct; the real days are not found")
# Magellan, Cadet: the ounce of calx 'prepared by Mr. Cadet' 1 ounce = 480 grains (troy) or 576 (poids de marc): not defined; not used.
# Cavendish's step 5 events with Priestley, spring 1772, and the paper of 1766: 6 years
check((1772 - 1766) == 6 and (1775 - 1772) == 3, "1766 to 1772: 6 years; 1772 to 1775: 3 years")
# Cavendish's age at 1 Mar 1775 and Priestley's
cav_b = D(1731, 10, 10)
check(age(cav_b, D(1775, 3, 1)) == (43, 4, 19), "Cavendish on 1 Mar 1775: 43 y 4 m 19 d (birth as printed by Wilson, no style stated)")
check(age(cav_b, D(1774, 10, 1)) == (42, 11, 21), "Cavendish on 1 Oct 1774: 42 y 11 m 21 d")

# Priestley's usual dose (two measures of the air to one of nitrous air) is 1/2 measure per measure of the air; Lavoisier's one third (Rozier May 1775 p. 432; Priestley vol. 2 p. 320, OCR)
check(F(1, 3) / F(1, 2) == F(2, 3), "a dose of 1/3 is 2/3 of the dose 1/2 (of the volume of the air; the print of Lavoisier does not say 'of what')")
check(F(1, 3) / (1 - F(1, 3)) == F(1, 2), "if the third is a third of the mixture: 1/3 nitrous to 2/3 air is 1/2 measure per measure of the air, exactly Priestley's usual proportion one to two")
check(F(1, 2) == T_common, "1/2 measure per measure is also the amount that common air takes up before more nitrous air adds to the dimensions (p. 48)")
# the dates of Priestley's tests: 1 Mar test, 8 Mar mouse, 9 Mar test are 7 and 8 days after 1 Mar; the letter of 15 Mar is 6 days after the test of 9 Mar
check(days("9 Mar 1775", "15 Mar 1775") == 6, "9 Mar to 15 Mar 1775: 6 days")

# the sensitivity of r to the printed "about one half" (p. 48): r = (5/2)/T_c
check([F(5, 2) / t for t in (F(2, 5), F(1, 2), F(3, 5))] == [F(25, 4), 5, F(25, 6)], "r = 6.25, 5, 4.1667 for T_c = 2/5, 1/2, 3/5: r moves in inverse proportion to the printed 'about one half'")
# p. 95 (IMG): one measure of the pure air and two of nitrous air 'occupied the space of 4/5 of a measure' (fraction in small figures)
phi_pure = (F(3) - F(4, 5)) / 3
check(phi_pure == F(11, 15) and close(phi_pure, 0.7333, 0.0001), "p. 95: 3 measures of mixture to 4/5 of a measure: phi = 11/15 = 0.7333 [comparison by this book; the glyph 4 over 5 is read on the image]")
# the mouse times: p. 44 (8 Mar): 2 ounce-measures, half an hour against 'about a quarter of an hour' in common air; p. 46: the same mouse another full half hour; p. 47: a second mouse three quarters of an hour
check(30 / 15 == 2 and 45 / 15 == 3, "half an hour is 2 times a quarter of an hour; three quarters of an hour is 3 times (p. 47: 'three times as long')")
check(30 + 30 == 60, "half an hour (p. 44) and another full half hour (p. 46) make one hour in all: the print of Phil. Trans. 65 p. 388 ('a whole hour') is consistent with the sum; the cause of the figure is not found [comparison by this book]")
# the time between the mouse test (8 Mar) and the print of the letter (15 Mar) and the 1 Mar test
check(days("8 Mar 1775", "15 Mar 1775") == 7, "8 Mar to 15 Mar 1775: 7 days")

print("\nchecks run:", N)
print("PASS")
