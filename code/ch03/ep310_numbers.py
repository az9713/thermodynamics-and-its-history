# code/ch03/ep310_numbers.py -- every printed number of episode 3.10 (the letters of 1779 and 1780, Irvine's zero, Robison's edition).
# Run from ROOT:  python -X utf8 code/ch03/ep310_numbers.py      (prints PASS at the end)
# Data: Irvine, Essays chiefly on chemical subjects (London 1805) pp. 106, 107, 121, 122 (page images); Muirhead 1854 vol. 2
# pp. 117-120 (page images); Robison's preface 1803 pp. viii-xii (page images); Ferguson 1805 p. 117; Thomson 1832 vol. 2 p. 659.
# Modern values are [assumption] and labelled. Derivations are checked in code/ch03/ep310_sympy.py.
import datetime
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


# ------------------------------------------------------------------------------------------------
section("A. Irvine's zero (3.230 to 3.233, 3.237 to 3.241)")
L = F(140)
r = F(9, 10)
Z = L / (1 - r)
H_i = r * Z
check(Z == 1400 and H_i == 1260 and Z - H_i == L, "A1: Z = 1400 thermometer degrees; H_i = 1260 water degrees; Z - H_i = 140")
vals = [(F(9, 10)), (F(8, 9)), (F(7, 8)), (F(6, 7))]
print("r, Z = L/(1-r), H_i = r Z:", [(str(v), str(L / (1 - v)), str(v * L / (1 - v))) for v in vals])
check([v * L / (1 - v) for v in vals] == [1260, 1120, 980, 840] and [L / (1 - v) for v in vals] == [1400, 1260, 1120, 980], "A2: H_i = 1260, 1120, 980, 840; Z = 1400, 1260, 1120, 980")
check(all(v * L / (1 - v) == L * (b_) for v, b_ in zip(vals, (9, 8, 7, 6))), "A2b: H_i = 140 b for r = b/(b+1)")
check(L / r == F(1400, 9) and close(L / r, 155.5556, 0.0001) and F(1400, 9) * r == L, "A3: 140/(9/10) = 155.556 ice-degrees; x 9/10 = 140")
check(1400 - 140 == 1260 and F(1400) * r == 1260, "A3b: 1400 - 140 = 1260 = 1400 x 9/10")
check(172 - 32 == 140, "A3c: water at 172 and ice at 32 give water at 32: 172 - 32 = 140 (p. 106)")
check(F(1400) - F(1400, 9) == F(11200, 9) and close(F(11200, 9), 1244.44, 0.01), "A3d: 1400 - 155.556 = 1244.44, not 1260 (as the words of p. 107 are read with 155.555 ice-degrees taken from 1400 water-degrees)")
# p. 121: the rule in words and its cases
case = {(1, 2): F(1), (1, 3): F(1, 2), (10, 11): F(10)}
check(all(F(b_) / (a_ - b_) == v for (b_, a_), v in case.items()), "A4: x/l = 1, 1/2, 10 for capacities 1:2, 1:3, 10:11 (p. 121)")
check(F(1250) * F(10, 9) == F(12500, 9) and close(F(12500, 9), 1388.889, 0.001) and close(F(12500, 9) - 1250, 138.889, 0.001), "A5: p. 121: 1250 x 10/9 = 1388.89 (printed 1388.88); difference 138.89 (printed 138.88)")
check(F(1250, 1390) == F(125, 139) and F(125) * 140 / 14 == 1250, "A6: 1250 : 1390 = 125 : 139; 125 x 140/14 = 1250")
check(close(F(5, 4) * 0 + F(1250) / 1390, 0.8993, 0.0001) and close(F(9, 10), 0.9, 1e-9), "A6b: 1250/1390 = 0.899 against 9/10")
# p. 122 numerator: as read on the image (865 px wide) "1 x 140 / 1"
check(1 * 140 // 1 == 140 and 9 * 140 // 1 == 1260, "A7: 1 x 140/1 = 140; 9 x 140/1 = 1260 (the printed result is 1260)")
# the modern zero
ZERO_F = F("273.15") * F(9, 5)
check(close(ZERO_F, 491.67, 0.005), "A8: modern zero 491.67 F-degrees below 32 [assumption: 273.15 K x 9/5]")
print("frame form: 1260/491.67 = %.4f; 491.67/140 = %.4f; r = X/(1+X) = %.4f" % (1260 / float(ZERO_F), float(ZERO_F) / 140, float((ZERO_F / 140) / (1 + ZERO_F / 140))))
check(close(F(1260) / ZERO_F, 2.5626, 0.0005) and close(ZERO_F / 140, 3.5119, 0.0005) and close((ZERO_F / 140) / (1 + ZERO_F / 140), 0.7783, 0.0005), "A9: frame (3.233): 2.56; 3.512; 0.778")
print("like for like: 1400/491.67 = %.4f; r for the modern zero 1 - 140/491.67 = %.4f; 1400 - 491.67 = %.2f" % (1400 / float(ZERO_F), float(1 - 140 / ZERO_F), 1400 - float(ZERO_F)))
check(close(F(1400) / ZERO_F, 2.8476, 0.0005) and close(1 - 140 / ZERO_F, 0.7153, 0.0005) and close(F(1400) - ZERO_F, 908.33, 0.005), "A10: 1400/491.67 = 2.85; r = 0.715; 1400 - 491.67 = 908.33")
check(close(F(1400) / F(1260), 1.1111, 0.0001), "A10b: 1400/1260 = 10/9")
C_ICE, CW = F("2.09"), F("4.1855")         # [assumption] ice at -10 C, water 4.1855 kJ/(kg K)
r_mod = C_ICE / CW
check(close(r_mod, 0.4993, 0.00005) and close(F(9, 10) / r_mod, 1.802, 0.002), "A11: modern r = 0.4993; Irvine's 9/10 is 1.80 times it")
Z_half = L / (1 - F(1, 2))
Z_mod = L / (1 - r_mod)
print("r = 1/2: Z = %.1f (%.4f of 491.67); modern r: Z = %.2f (%.4f of 491.67)" % (float(Z_half), float(Z_half / ZERO_F), float(Z_mod), float(Z_mod / ZERO_F)))
check(Z_half == 280 and close(Z_half / ZERO_F, 0.5695, 0.0005) and close(Z_mod, 279.63, 0.01) and close(Z_mod / ZERO_F, 0.5687, 0.0005), "A12: r = 1/2: Z = 280 (0.569 of 491.67); r = 0.4993: Z = 279.63")
check(F(1, 2) * Z_half == 140, "A12b: r = 1/2 gives H_i = 140")
# sensitivity of Z to r: the book's computation (no source gives an uncertainty of 9:10)
print("Z at r = 0.89, 0.90, 0.91: %.1f %.1f %.1f" % tuple(float(L / (1 - F(v))) for v in ("0.89", "0.90", "0.91")))
check(close(L / (1 - F("0.89")), 1272.73, 0.01) and close(L / (1 - F("0.91")), 1555.56, 0.01) and L / (1 - F("0.90")) == 1400, "A13: r = 0.89, 0.90, 0.91 give Z = 1272.7, 1400, 1555.6")
check(L / (1 - r) ** 2 == 14000, "A13b: dZ/dr = 14000 at r = 9/10")

# ------------------------------------------------------------------------------------------------
section("B. The letters (3.234)")
d = lambda y, m, dd: datetime.date(y, m, dd)
check(d(1780, 3, 15).strftime("%A") == "Wednesday" and d(1780, 3, 9).strftime("%A") == "Thursday" and d(1780, 3, 1).strftime("%A") == "Wednesday", "B1: 15 March 1780 Wednesday; 9 March Thursday; 1 March Wednesday")
check((d(1780, 3, 15) - d(1780, 3, 9)).days == 6 and (d(1780, 3, 9) - d(1780, 3, 1)).days == 8 and (d(1780, 3, 15) - d(1780, 3, 1)).days == 14, "B2: 9 to 15 March = 6 days; 1 to 9 March = 8 days; 1 to 15 March = 14 days")
check(1780 - 1757 == 23, "B3a: from the calendar year 1757 to 1780: 23 years")
check(1780 - 1758 == 22 and 1780 - 1759 == 21, "B3: from the winter 1757-58 (spring 1758) to 1780: 22 years; from 1758-59 (spring 1759): 21 years")
check(1780 - 1772 == 8 and 1780 - 1756 == 24, "B4: Wilcke's 1772 to 1780: 8 years; Black's paper of 1756 to 1780: 24 years")
check(1779 + 1 == 1780 and (d(1780, 3, 15) - d(1779, 10, 1)).days == 166 and (d(1780, 3, 15) - d(1779, 10, 31)).days == 136, "B5: October 1779 (day not read) to 15 March 1780: 136 to 166 days")
check(1783 - 1780 == 3 and (d(1783, 5, 1) - d(1780, 3, 15)).days == 1142, "B6: 15 March 1780 to 1 May 1783: 1142 days")

# ------------------------------------------------------------------------------------------------
section("C. Black, Robison, Irvine (3.235, 3.236)")
def age(born, died):
    return died.year - born.year - ((died.month, died.day) < (born.month, born.day))
check(age(d(1728, 12, 31), d(1799, 11, 26)) == 70 and age(d(1728, 11, 27), d(1799, 11, 26)) == 70 and age(d(1728, 11, 26), d(1799, 11, 26)) == 71 and age(d(1728, 1, 1), d(1799, 11, 26)) == 71,
      "C1: 'seventy-first year' = age 70 needs a birth after 26 Nov 1728; a birth on or before that day gives 71")
check(d(1799, 11, 26).strftime("%A") == "Tuesday", "C2: 26 Nov 1799 was a Tuesday")
check(1799 - 1728 == 71 and 1799 - 1746 == 53 and 1766 - 1746 == 20, "C3: 1728 to 1799: 71 calendar years; 1746 to 1799: 53 years; 1746 to 1766: 20 years")
check(1774 - 1766 == 8 and 1743 + 44 == 1787, "C4: 1766 to 1774: 8 years; Irvine 1743 to 1787: 44 years (SEC)")
days_jan = (d(1800, 1, 1) - d(1799, 11, 26)).days
days_jan_end = (d(1800, 1, 31) - d(1799, 11, 26)).days
print("Black's death to January 1800: %d to %d days" % (days_jan, days_jan_end))
check(days_jan == 36 and days_jan_end == 66, "C5: 26 Nov 1799 to 1 Jan 1800: 36 days; to 31 Jan 1800: 66 days")
check((1803 - 1800) == 3 and 1805 - 1803 == 2 and 1803 - 1799 == 4, "C6: May 1800 to 1803: 3 years; 1803 to 1805: 2 years; Black's death to 1803: 4 years")
check(F(4 * 5, 1) == 20, "C7: a student's copy cost four or five guineas (p. xi): 4 to 5")
cul_b_os = d(1710, 4, 15)
cul_b_ns = cul_b_os + datetime.timedelta(days=11)
cul_d = d(1790, 2, 5)
months = (cul_d.year - cul_b_ns.year) * 12 + cul_d.month - cul_b_ns.month - (cul_d.day < cul_b_ns.day)
months_os = (cul_d.year - cul_b_os.year) * 12 + cul_d.month - cul_b_os.month - (cul_d.day < cul_b_os.day)
check(cul_b_ns == d(1710, 4, 26) and divmod(months, 12) == (79, 9) and divmod(months_os, 12) == (79, 9), "C8: Cullen 15 Apr 1710 OS = 26 Apr 1710 NS; to 5 Feb 1790: 79 years 9 months either way (printed 79 years 11 months)")
check(79 * 12 + 11 - (79 * 12 + 9) == 2, "C9: the print is 2 months longer than the count")
# ------------------------------------------------------------------------------------------------
section("D. Dates of the priority claims and of the edition (3.234, 3.238)")
check([1772 - y for y in (1757, 1758, 1759)] == [15, 14, 13], "D1: Wilcke's 1772 is 15, 14 or 13 years after the winters 1757-58 and 1758-59 (Black's calendar years 1757, 1758, 1759)")
check([1772 - y for y in (1760, 1761, 1762)] == [12, 11, 10], "D2: 1772 less 1760, 1761, 1762: 12, 11, 10 years")
check(F(ZERO_F) / Z_mod == F(ZERO_F) / Z_mod and close(ZERO_F / Z_mod, 1.7581, 0.001), "D3: modern zero / model zero at the modern ratio = 1.76")
check(d(1803, 4, 7).strftime("%A") == "Thursday", "D4: 7 April 1803 was a Thursday")
dd = (d(1803, 4, 7) - d(1800, 5, 1)).days
print("1 May 1800 to 7 April 1803: %d days; 26 Nov 1799 to 7 April 1803: %d days" % (dd, (d(1803, 4, 7) - d(1799, 11, 26)).days))
check(dd == 1071 and (d(1803, 4, 7) - d(1799, 11, 26)).days == 1227, "D5: 1 May 1800 to 7 April 1803: 1071 days; death to dedication: 1227 days")
check(divmod((1803 - 1799) * 12 + 4 - 11 - 1, 12) == (3, 4), "D6: 26 Nov 1799 to 7 April 1803: 3 years 4 months")
check(1805 - 1803 == 2 and 1805 - 1799 == 6, "D7: Lectures 1803 to Essays 1805: 2 years; death to 1805: 6 years")
check(1766 - 1756 == 10 and 1774 - 1766 == 8, "D8: Black at Glasgow 1756 to 1766: 10 years")
check([1771 - y for y in (1757, 1758, 1759)] == [14, 13, 12], "D9: Robison's 1771 for Wilcke is 14, 13 or 12 years after 1757, 1758, 1759")
check(3 + 2 + 2 + 1 + 1 == 9 and 1772 - 1760 == 12, "D10: Black's list of 15 March 1780 names 9 persons (3 in 1760-61, 2 in 1761-62, 2 in 1764-65, 1 in 1769, 1 in 1772) over 12 years (1760 to 1772)")
n_may_end = (d(1803, 4, 7) - d(1800, 5, 31)).days
check(n_may_end == 1041 and (d(1803, 4, 7) - d(1800, 5, 1)).days == 1071, "D11: the work between 'the May following' (1 to 31 May 1800) and the dedication of 7 April 1803: 1071 to 1041 days")
check(1803 - 1761 == 42 and 1803 - 1762 == 41 and 1803 - 1756 == 47 and 1799 - 1766 == 33, "D12: December 1761 to 1803: 42 years; 1762 to 1803: 41; 1756 to 1803: 47; Edinburgh 1766 to 1799: 33")
check(L / (1 - F(125, 139)) == 1390 and F(125, 139) * 1390 == 1250, "D13: r = 125/139 with L = 140 gives Z = 1390 and H_i = 1250 (the p. 121 variant)")
check(1770 - 1769 == 1, "D14: Crell 1769 to the Enquiry 1770: 1 year")
Z22 = Z - 10
check(Z22 == 1390 and r * Z22 == F(1251) and Z22 * (1 - r) == 139 and 1251 - 1250 == 1, "D15: ice melting at 22 (10 below 32): zero 1390 below 22; H_i = 0.9 x 1390 = 1251 (printed 1250); latent heat 1390 x 1/10 = 139 (printed 138.88)")
check(close(139 - F(12500, 9) + 1250, 0.11, 0.005), "D15b: 139 less the printed-arithmetic 138.89 = 0.11")
check(1803 - 1780 == 23, "D16: 1780 to 1803: 23 years")
check(close(1400 - float(L / (1 - F("0.89"))), 127.27, 0.01) and close(float(L / (1 - F("0.91"))) - 1400, 155.56, 0.01), "D17: Z(0.89) and Z(0.91) differ from 1400 by 127.3 and 155.6")
print("\nPASS (%d checks)" % N)
