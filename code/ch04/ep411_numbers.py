# code/ch04/ep411_numbers.py -- every printed number of episode 4.11 (Heathfield, 1814 to 1822: the volume of 1822, duty, the indicator).
# Run from ROOT:  python -X utf8 code/ch04/ep411_numbers.py      (prints PASS at the end)
# Data are typed inline from: Robison, A System of Mechanical Philosophy, ed. Brewster, vol. II (Edinburgh 1822), pp. iii, iv, x, 144, 145, 156, 157
# (page images seen: leaves 14, 15, 21, 164, 176 of item asystemmechanic03wattgoog); Quarterly Journal of Science vol. 13 (1822) pp. 91 to 96
# (page images seen, scan s2id13383430, leaf = page + 18); Farey, A Treatise on the Steam Engine (1827), p. 484 (page image seen, leaf 502 of
# treatiseonsteame01fareuoft); Henwood, Phil. Mag. N.S. vol. 7 (1830) pp. 323-324 (OCR only); the lives and dates of EVIDENCE.md REPORT 9.4.
# Exact arithmetic with fractions.Fraction where the source prints fractions. Modern values are [assumption] and are labelled.
import datetime
import math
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


def ymd(a, b):
    y = b.year - a.year
    m = b.month - a.month
    d = b.day - a.day
    if d < 0:
        m -= 1
        d += (b.replace(day=1) - datetime.timedelta(days=1)).day
    if m < 0:
        y -= 1
        m += 12
    return (y, m, d)


D = datetime.date

# =====================================================================================
section("§A. Dates, spans and ages")
born, died = D(1736, 1, 19), D(1819, 8, 19)
check(ymd(born, died) == (83, 7, 0), "(4.320) Watt: 83 years 7 months 0 days at his death")
d_lo, d_hi = (died - D(1814, 5, 31)).days, (died - D(1814, 5, 1)).days
print("May 1814 to the death:", d_lo, d_hi)
check((d_lo, d_hi) == (1906, 1936), "(4.320) May 1814 (1 to 31 May) to 19 Aug. 1819: 1906 to 1936 days")
a_lo, a_hi = ymd(born, D(1814, 5, 1)), ymd(born, D(1814, 5, 31))
print("age in May 1814:", a_lo, a_hi)
check(a_lo == (78, 3, 12) and a_hi == (78, 4, 12), "Watt in May 1814: 78 years 3 months 12 days (1 May) to 78 years 4 months 12 days (31 May)")
check(D(1813, 12, 5).strftime("%A") == "Sunday", "Brewster's request of 5 Dec. 1813 was written on a Sunday")
r_lo, r_hi = (D(1814, 5, 1) - D(1813, 12, 5)).days, (D(1814, 5, 31) - D(1813, 12, 5)).days
print("5 Dec. 1813 to May 1814:", r_lo, r_hi)
check((r_lo, r_hi) == (147, 177), "5 Dec. 1813 to May 1814: 147 to 177 days")
check(D(1814, 3, 26).strftime("%A") == "Saturday", "Southern's letter of 26 Mar. 1814 was written on a Saturday")
check((D(1814, 5, 1) - D(1814, 3, 26)).days == 36 and (D(1814, 5, 31) - D(1814, 3, 26)).days == 66, "26 Mar. 1814 to May 1814: 36 to 66 days")
check(ymd(D(1814, 3, 26), D(1815, 7, 28)) == (1, 4, 2), "Southern died 28 July 1815 (memorandum): 1 year 4 months 2 days after his letter")
check(D(1822, 2, 14).strftime("%A") == "Thursday" and D(1822, 2, 4).strftime("%A") == "Monday", "(4.326) 14 Feb. 1822 was a Thursday; 4 Feb. 1822 a Monday")
check((D(1822, 2, 14) - D(1822, 2, 4)).days == 10, "(4.326) the two date lines of the letter differ by 10 days")
check(ymd(died, D(1822, 2, 14)) == (2, 5, 26) and ymd(died, D(1822, 2, 4)) == (2, 5, 16), "(4.326) 14 Feb. 1822 is 2 years 5 months 26 days after Watt's death (4 Feb.: 2 years 5 months 16 days)")
h1, h2 = ymd(D(1817, 1, 1), died), ymd(D(1817, 12, 31), died)
print("Hart 1817 to the death:", h1, h2)
check(h1 == (2, 7, 18) and h2 == (1, 7, 19), "(4.327) Hart, told in 1817: between 1 year 7 months and 2 years 7 months before the death")
check(ymd(D(1809, 8, 17), died) == (10, 0, 2), "(4.330) Boulton died 17 Aug. 1809: 10 years 0 months 2 days before Watt")
check(ymd(born, D(1809, 8, 17)) == (73, 6, 29), "(4.330) Watt was 73 years 6 months 29 days old at Boulton's death")
# years between the work and the note (about 1814) and between the note and the prints
for y, n in ((1764, 50), (1781, 33), (1783, 31), (1789, 25)):
    check(1814 - y == n, "(4.321) %d to the note of about 1814: %d years" % (y, n))
check(1818 - 1814 == 4 and 1822 - 1814 == 8 and 1822 - 1818 == 4, "(4.321) note about 1814; print 1818 (not found), reprint 1822: 4 and 8 years after the note")
# the persons of the chapter who were dead when the notes were written (May 1814); death dates of REPORT 9.4 and chapters 3 and 4
dead = [("Small", D(1775, 2, 25)), ("Smeaton", D(1792, 10, 28)), ("Black", D(1799, 11, 26)), ("Robison (end of Jan.; day not printed)", D(1805, 1, 31)), ("Boulton", D(1809, 8, 17))]
for nm, dd in dead:
    print("  %-40s %s before 1 May 1814 / 31 May 1814: %s / %s" % (nm, dd, ymd(dd, D(1814, 5, 1)), ymd(dd, D(1814, 5, 31))))
check(ymd(D(1775, 2, 25), D(1814, 5, 31))[0] == 39, "Small had been dead 39 years in May 1814")
check(ymd(D(1792, 10, 28), D(1814, 5, 1)) == (21, 6, 3), "Smeaton had been dead 21 years 6 months 3 days on 1 May 1814")
check(ymd(D(1799, 11, 26), D(1814, 5, 1)) == (14, 5, 5), "Black had been dead 14 years 5 months 5 days on 1 May 1814")
check(ymd(D(1809, 8, 17), D(1814, 5, 1)) == (4, 8, 14), "Boulton had been dead 4 years 8 months 14 days on 1 May 1814")
check(1814 - 1794 == 20 and 1814 - 1805 == 9, "Roebuck (1794, year only) about 20 years; Robison (Jan. 1805) about 9 years")
check(len(dead) + 1 == 6, "six persons of the chapter (Small, Smeaton, Roebuck, Black, Robison, Boulton) were dead in May 1814")
check(ymd(D(1736, 1, 19), D(1775, 6, 1))[0] == 39, "Watt at the articles of 1 June 1775: 39")
check(ymd(D(1736, 1, 19), D(1800, 12, 31))[0] == 64, "Watt retired in 1800 at 64")
check((D(1819, 8, 19).year - 1800) == 19, "Watt lived 19 years after his retirement (calendar years)")

# =====================================================================================
section("§B. Duty (paragraph 73, p. 145) and the figures of other documents")
lo, hi = F(24), F(32)
check(hi / lo == F(4, 3), "(4.322) 32/24 = 4/3: the printed range")
D40 = F(40 * 33000 * 60, 4)
check(D40 == 19_800_000, "(4.209) the 40-horse engine: 40 hp x 33,000 x 60 / 4 bushels = 19.8 million lb ft a bushel")
check(close(D40 / 10**6 / lo, 0.825, 0.0005) and close(D40 / 10**6 / hi, 0.61875, 0.0001), "(4.322) 19.8 is 0.825 of 24 and 0.619 of 32")
D40w = F(40 * 33000 * 60, 400) * 84
check(close(D40w / 10**6, 16.632, 0.0005), "(4.322) on 400 lb of Wednesbury coal an hour, at 84 lb the bushel [assumption]: 16.63 million")
check(F(500000) * F("62.5") * 84 / 112 == F(23_437_500), "(4.94) Watt's proposal of 1778: 23,437,500, that is 23.44 million [62.5 lb/ft^3 and 84 lb: assumption]")
for v, lbl in ((25, "Henwood: average duty of Watt's engines, about 25 (Mr Sims)"), (F("26.9"), "1823: all Cornwall"), (36, "1823: Woolf's"), (F("40.6"), "1823: Watt's highest"), (F("40.72"), "1829")):
    print("  %-60s %s: ratio to 24: %.3f, to 32: %.3f" % (lbl, v, float(F(v) / 24), float(F(v) / 32)))
check(24 <= 25 <= 32 and 24 <= F("26.9") <= 32 and 36 > 32 and F("40.6") > 32, "(4.322) 25 and 26.9 lie inside 24 to 32; 36, 40.6 and 40.72 lie above it")
check(close(F(36) / 32, 1.125, 1e-9) and close(F("40.6") / 32, 1.26875, 1e-9) and close(F("40.72") / 24, 1.6967, 0.0001) and close(F("40.72") / 32, 1.2725, 1e-9), "(4.322) 36/32 = 1.125; 40.6/32 = 1.269; 40.72/24 = 1.697; 40.72/32 = 1.273")
check(close(F(24) / F("10.48"), 2.290, 0.001) and close(F(32) / F("10.48"), 3.053, 0.001), "(4.322) the printed range over the Long Benton figure 10.48 (4.98): 2.29 to 3.05")
check(close(F("40.72") / F("10.48"), 3.885, 0.001), "(4.322) 40.72 over 10.48: 3.89")
check(1823 - 1818 == 5 and 1829 - 1818 == 11 and 1830 - 1818 == 12, "(4.322) the Cornish tables of 1823 and 1829, and Henwood's print of 1830, are 5, 11 and 12 years after the print of 1818 (not found)")

# =====================================================================================
section("§C. The indicator of the Appendix as a spring gauge")
ATM_IN = F("29.9")     # one atmosphere in inches of mercury (Southern's atmosphere 29.8, Watt's tables 29.4; the book's choice, [assumption])
INHG_PA, PSI_PA = F("3386.38"), F("6894.757")   # [assumption: NIST SP 811]
atm_psi = ATM_IN * INHG_PA / PSI_PA
print("one atmosphere of 29.9 in Hg in lb on the square inch:", float(atm_psi))
check(close(atm_psi, 14.686, 0.001), "(4.324) 29.9 in Hg = 14.686 lb on the square inch [assumption]")
scale = ATM_IN / 5
check(close(scale, 5.98, 0.0005), "(4.324) with 5 inches of travel for a full vacuum [assumption], one inch of the scale is 5.98 inches of mercury")
x_far = F("12.25") / atm_psi * 5
print("Farey's 12 1/4 lb of exhaustion as travel of the indicator piston (5 in = full vacuum):", float(x_far))
check(close(F("12.25") / atm_psi, 0.834, 0.001) and close(x_far, 4.17, 0.005), "(4.324) 12 1/4 lb below the atmosphere is 0.834 of a full vacuum: 4.17 inches of the 5 [assumption]")
check(close(atm_psi / 5, 2.937, 0.001), "(4.324) one inch of the scale (5 in for one atmosphere) is 2.94 lb on the square inch [assumption]")
check(close(F(14) / atm_psi, 0.953, 0.001), "(4.326) the spring of the Quarterly Journal letter (p. 94): 14 lb on the square inch is 0.953 of one atmosphere")

# =====================================================================================
section("§D. Dynamics of the gauge (the condition that it reads one pressure at one moment)")
tol = F(101, 100)
r2 = 1 - 1 / tol
r_star = math.sqrt(r2)
print("r* =", r_star, " 1/r* =", 1 / r_star)
check(close(r2, 0.0099, 0.0001) and close(r_star, 0.0995, 0.0001) and close(1 / r_star, 10.05, 0.01), "(4.323a) undamped: gain 1/(1 - r^2) <= 1.01 when r <= 0.0995, that is a period of the pressure of at least 10.05 times the natural period [assumption: 1 per cent chosen by this book]")
for r in (0.05, 0.1, 0.5, 0.9):
    print("  r = %.2f gain %.4f" % (r, 1 / (1 - r * r)))
check(close(1 / (1 - 0.5**2), 1.3333, 0.0001), "(4.323a) at r = 1/2 the undamped gain is 4/3")

# =====================================================================================
section("§E. Mean of a finite number of ordinates against the integral (the diagram of the expansive engine, (4.120))")
c = F(1, 4)
exact = float(c * (1 + math.log(1 / float(c))))
check(close(exact, 0.5966, 0.00005), "(4.120) f(1/4) = (1/4)(1 + ln 4) = 0.5966")


def p_ord(x, c=float(c)):
    return 1.0 if x <= c else c / x


def mid(n):
    return sum(p_ord((i - 0.5) / n) for i in range(1, n + 1)) / n


def right(n):
    return sum(p_ord(i / n) for i in range(1, n + 1)) / n


res = {}
for n in (8, 10, 20, 100):
    res[n] = (mid(n), right(n))
    print("  n = %3d  midpoints %.4f (error %+.4f)  right ends %.4f (error %+.4f)" % (n, mid(n), mid(n) - exact, right(n), right(n) - exact))
check(close(res[8][0], 0.5942, 0.0001) and close(res[10][0], 0.6000, 0.0001), "(4.326b) mean of 8 and of 10 midpoint ordinates of the diagram with cut-off 1/4: 0.5942 and 0.6000 against 0.5966")
check(close(res[8][1], 0.5545, 0.0001) and close(res[10][1], 0.5572, 0.0001), "(4.326b) the same with the ordinates at the right ends of the intervals: 0.5545 and 0.5572")
check(close(res[20][1], 0.5786, 0.0001), "(4.126) 20 right-end ordinates: 0.5786 (Watt's sum)")
errs = [(res[n][0] - exact) / exact * 100 for n in (8, 10)]
errr = [(res[n][1] - exact) / exact * 100 for n in (8, 10)]
print("relative errors, midpoints:", errs, " right ends:", errr)
check(close(errs[0], -0.39, 0.01) and close(errs[1], 0.57, 0.01), "(4.326b) relative errors of the midpoint means: -0.39 and +0.57 per cent")
check(close(errr[0], -7.06, 0.01) and close(errr[1], -6.59, 0.01), "(4.326b) relative errors of the right-end means: -7.06 and -6.59 per cent")
check(abs(res[100][0] - exact) < 0.0005, "(4.326b) with 100 ordinates the error is below 0.0005")

# =====================================================================================
section("§F. Horse power from a mean pressure: the divisor 42,000 and Farey's example (p. 484)")
d_ = F(24)
div = F(33000 * 4) / F(math.pi)
print("33,000 x 4 / pi =", float(div))
check(close(div, 42016.9, 0.1), "(4.325) 33,000 x 4/pi = 42,017")
check(close(F(42000) / div, 0.99960, 0.00001) and close((div - 42000) / div * 100, 0.040, 0.001), "(4.325) the printed 42,000 is 0.9996 of 42,017: 0.04 per cent")
# Farey's chain
exh_final, exh_mean, plenum = F("12.25"), F("9.75"), F("0.5")
check(close(exh_mean / exh_final, 0.796, 0.001), "(4.325c) 9 3/4 over 12 1/4 is 0.796 (Farey: 'about 8 tenths')")
unbal = exh_mean - plenum
check(unbal == F("9.25"), "(4.325c) 9.75 - 0.5 = 9.25 lb on the square inch")
eff = unbal - F("1.75")
check(eff == F("7.5"), "(4.325c) 9.25 - 1.75 = 7.5 lb on the square inch")
area_circ = d_ * d_
check(area_circ == 576 and area_circ * 200 == 115200, "(4.325c) 24^2 = 576 circular inches; x 200 ft = 115,200")
prod = area_circ * 200 * eff
check(prod == 864000, "(4.325c) 115,200 x 7.5 = 864,000")
hp_f = prod / 42000
print("Farey's horse power:", float(hp_f))
check(close(hp_f, 20.571, 0.001), "(4.325c) 864,000 / 42,000 = 20.57")
A24 = math.pi * 24**2 / 4
hp_exact = A24 * float(eff) * 200 / 33000
print("hp with the exact area:", hp_exact)
check(close(hp_exact, 20.564, 0.001), "(4.325c) with the area pi 24^2/4 = 452.39 and 33,000: 20.56")
hp_nofric = float(area_circ * 200 * unbal / 42000)
check(close(hp_nofric, 25.371, 0.001) and close(float(eff / unbal), 0.8108, 0.0001), "(4.325c) without the deduction of 1.75 lb: 25.37; the deduction takes 18.9 per cent of the unbalanced pressure")
check(5 * 2 * 20 == 200, "(4.325c) 5 ft stroke x 2 x 20 double strokes a minute = 200 ft a minute")
# Farey p. 485 (page image seen): the area rule. parallelogram 11.75, curve 9.25: 0.787
check(exh_final - plenum == F("11.75") and close(F("9.25") / F("11.75"), 0.7872, 0.0001), "(4.326d) Farey p. 485: 12.25 - 0.5 = 11.75; 9.25 / 11.75 = 0.787 (printed '787)")
# Farey p. 486 (page image seen): the second example and Watt's standard of rather less than 7 lb (6.944)
check(F("9") + F("3.5") == F("12.5") and F("12.5") - 2 == F("10.5") and close(F("0.78") * F("11.5"), 8.97, 0.005), "(4.326d) Farey p. 486: 9 + 3 1/2 = 12 1/2; less 2 for friction = 10 1/2; .78 of 11 1/2 is 8.97 (printed 9)")
std = F(33000) / (33 * 144)
print("standard pressure of Watt's rule, p. 486:", float(std))
check(close(std, 6.944, 0.0005), "(4.326d) Farey p. 486: 33 cubic feet of steam a minute per horse power: 33,000 / (33 x 144) = 6.944 lb on the square inch ('rather less than 7')")
check(close(F("10.5") / std, 1.512, 0.001) and close(F(10) / std, 1.44, 0.001) and close(F(7) / std, 1.008, 0.001), "(4.326d) 10 1/2 lb is 1.51 times, 10 lb is 1.44 times, 7 lb is 1.008 times the standard 6.944")
check(7 < 7.5 < 10, "(4.325c) 7.5 lies between the 7 lb and the 10 lb of Watt's note (p. 145)")
# the three engines of p. 145: formula with double strokes, d^2 p v / 42,017 (v = 2 l N)
for dia, N_, ell, hp_printed in ((F("31.5"), F("17.5"), 7, 40), (F("23.75"), F("21.5"), 5, 20), (F("17.5"), 25, 4, 10)):
    v = 2 * ell * N_
    h = float(dia * dia * 7 * v / div)
    print("  d = %s, v = %s ft/min: hp = %.2f (printed %d)" % (dia, v, h, hp_printed))
check(close(F("31.5") ** 2 * 7 * (2 * 7 * F("17.5")) / div, 40.50, 0.005), "(4.203) 31.5^2 x 7 x 245 / 42,017 = 40.50 hp")
check(close(F("23.75") ** 2 * 7 * (2 * 5 * F("21.5")) / div, 20.20, 0.005) and close(F("17.5") ** 2 * 7 * (2 * 4 * 25) / div, 10.20, 0.005), "(4.203) 23.75^2 x 7 x 215 / 42,017 = 20.20 hp; 17.5^2 x 7 x 200 / 42,017 = 10.20 hp")
check(close(40.50 / 40, 1.0125, 0.0001) and close(20.20 / 20, 1.010, 0.0005) and close(10.20 / 10, 1.020, 0.0005), "(4.203) the three results are 1.0125, 1.010 and 1.020 times the printed 40, 20, 10")

# =====================================================================================
section("§G. The letter of the Quarterly Journal (14 or 4 Feb. 1822): pressures with the two oils")
rape, sperm1, sperm2, mix, back = F("11.7"), F("9.5"), F("9.1"), F("11.1"), F("9.5")
ought = rape * 3 / 4
check(close(ought, 8.775, 1e-9), "(4.326c) 'about 1-3d more than it ought to have been': 11.7 x 3/4 = 8.775")
check(close(rape / sperm1, 1.2316, 0.0001) and close(rape / sperm2, 1.2857, 0.0001) and close(mix / sperm1, 1.1684, 0.0001), "(4.326c) 11.7/9.5 = 1.232; 11.7/9.1 = 1.286; 11.1/9.5 = 1.168")
check(close(100 * (rape / sperm1 - 1), 23.2, 0.05) and close(100 * (rape / sperm2 - 1), 28.6, 0.05), "(4.326c) the pressure with rape oil was 23.2 and 28.6 per cent above the pressures with spermaceti; the workmen's exertion rose 'at least 15 or 20 per cent' (p. 93): a different quantity, with smaller numbers")
check(close(1 - sperm1 / rape, 0.188, 0.001) and close(1 - sperm2 / rape, 0.2222, 0.0001), "(4.326c) the pressure fell by 18.8 per cent (to 9.5) and by 22.2 per cent (to 9.1)")
check(close(F(70) / 45, 1.5556, 0.0001), "(4.326c) 'more than 70 horses' from an engine of 45 horse power: 70/45 = 1.56")
check(close(70 * sperm2 / rape, 54.44, 0.01) and close(70 * sperm1 / rape, 56.84, 0.01), "(4.326c) at the same speed the power is proportional to the pressure: 70 hp at 11.7 lb becomes 54.4 hp at 9.1 lb and 56.8 hp at 9.5 lb [the letter prints neither number]")
lo_s, hi_s = F("8.7"), F("9.6")
check(hi_s - lo_s == F("0.9") and lo_s <= ought <= hi_s, "(4.326c) the author's later range 8.7 to 9.6 (0.9 lb) contains 8.775")
check(close((rape - sperm1) / F("0.9"), 2.444, 0.001) and close((rape - sperm2) / F("0.9"), 2.889, 0.001) and close((mix - sperm1) / F("0.9"), 1.778, 0.001), "(4.326c) the falls 11.7 to 9.5 (2.2 lb), 11.7 to 9.1 (2.6 lb), 11.1 to 9.5 (1.6 lb) are 2.44, 2.89 and 1.78 times the author's range of 0.9 lb")
check(rape - hi_s == F("2.1") and mix - hi_s == F("1.5") and rape - mix == F("0.6") and rape - mix < hi_s - lo_s, "(4.326c) 11.7 and 11.1 lie 2.1 lb and 1.5 lb above the top of the later range (9.6); 11.7 less 11.1 is 0.6 lb, inside the range of 0.9 lb")
check(F("9.5") - F("9.1") == F("0.4") and F("0.4") < F("0.9"), "(4.326c) the difference 9.5 - 9.1 = 0.4 lb is smaller than the author's own range of 0.9 lb")
check(close(F("0.05") / rape * 100, 0.427, 0.001) and close(F("0.05") / sperm2 * 100, 0.549, 0.001), "(4.326c) half of the last printed unit, 0.05 lb: 0.43 per cent of 11.7 and 0.55 per cent of 9.1")
check(1822 - 2 == 1820 and ymd(died, D(1820, 2, 14)) == (0, 5, 26), "(4.326c) 'about two years ago' counted back from Feb. 1822 is about Feb. 1820: 5 months 26 days after Watt's death")

# =====================================================================================
section("§H. Farey on the date of the card, 1827")
check(1827 - 25 == 1802 and 1827 - 30 == 1797, "(4.326) 'taken 25 and 30 years ago' counted back from 1827: 1802 and 1797 [this book's arithmetic; hearsay]")
check(1822 - 1802 == 20 and 1822 - 1797 == 25, "(4.326) 1802 and 1797 are 20 and 25 years before the letter of 1822")
check(1822 - 1797 == 25, "the Britannica of 1797 and the volume of 1822 are 25 years apart")

# =====================================================================================
section("§I. Hart's walk and the deaths before Watt's (4.327, 4.330)")
check(1817 - 1765 == 52, "(4.327) Watt told Hart in 1817 of an idea of 1765: 52 years after")
check(1819 - 1794 == 25, "(4.330) Roebuck (1794, year only) died about 25 years before Watt")
check(ymd(D(1815, 7, 28), died) == (4, 0, 22), "(4.330) Southern (28 July 1815, memorandum; newspaper of 8 Aug. 1815): 4 years 0 months 22 days before Watt")
check(ymd(D(1815, 3, 1), died)[0] == 4 and ymd(D(1815, 3, 31), died)[0] == 4, "(4.330) Hornblower (March 1815, day not found): 4 years and about 5 months before Watt")
check(ymd(D(1809, 8, 17), D(1815, 7, 28)) == (5, 11, 11), "(4.330) Boulton to Southern: 5 years 11 months 11 days")

# =====================================================================================
section("§J. The hand to chapter 5")
check(1822 - 1766 == 56 and 1814 - 1766 == 48, "the volume of 1822 and the notes of 1814 are 56 and 48 years after the weighing of airs of 1766 (chapter 5)")
check(1800 - 1789 == 11 and 1814 - 1789 == 25, "the 1800 of Watt's letter of 24 Nov. 1789 stands 25 years before the note of about 1814")
check(ymd(D(1736, 1, 19), D(1800, 12, 31))[0] == 64 and 1819 - 1800 == 19, "retired 1800 at 64; lived 19 more years")

print("\nPASS (%d checks)" % N)
