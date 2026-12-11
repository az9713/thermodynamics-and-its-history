# code/ch02/ep28_numbers.py -- every number printed in ch02/ep28.md (episode 2.8,
# Newcomen and Calley, Dartmouth to Dudley Castle, about 1710 to 1712), checked by
# assertion. Data typed from EVIDENCE.md REPORT 7.2 (section 5g: Barney 1719 key and
# manuscript note; Triewald 1734 p. 4) and REPORT 7.4 Annex A (lives); CH02-FRAME
# block 2.8 and the units of the chapter head.
# Run from ROOT:  python -X utf8 code/ch02/ep28_numbers.py     (prints PASS)
from fractions import Fraction as F
from math import pi

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


print("== 1. Dates ==")
check(1734 - 36 == 1698, "Triewald 1734: '36 ar sedan' = 1698")
check(1698 + 14 == 1712, "a 14-year privilege from 1698 ends in 1712")
check(1712 - 1699 == 13, "Act of 1699 is 13 years before 1712")
# Baptism 28 Feb 1663, legal year from 25 March: Jan to 24 Mar belong to the next modern year
def modern_year(legal_year, month, day):
    return legal_year + 1 if (month < 3 or (month == 3 and day < 25)) else legal_year
check(modern_year(1663, 2, 28) == 1664, "28 Feb 1663 (legal year) = 1664 modern")
check(modern_year(1711, 3, 10) == 1712, "March 1711 before the 25th = 1712 modern")
check(1712 - 1664 == 48, "Newcomen 48 in 1712 (baptism Feb 1664)")
check(1729 - 1664 == 65, "65 at death, Aug 1729")
check(1744 - 30 == 1714, "'near these 30 Years' in 1744 -> 1714")
check(1719 - 1712 == 7 and 1734 - 1712 == 22, "print 7 years after; Triewald 22 years after")
check(1726 - 1712 == 14, "1726 is 14 years after 1712")

print("\n== 2. Dudley Castle: Barney (MS note) and Triewald p. 4 ==")
check(12 * 10 == 120 and 120 * 60 == 7200, "120 gallons a minute; 7200 an hour")
check(F(51) / F(51, 2) == 2 and 51 * 3 == 153, "2 yards a famn; 51 yards = 153 ft")
ale = 10 + F(3, 16)                       # lb per ale gallon: Beighton '10 lb 3 oz' (ounce reading, 2.186)
wine = F(231, 282) * ale
wmin_ale = 120 * ale * 153
wmin_wine = 120 * wine * 153
check(wmin_ale == F(374085, 2) and close(wmin_ale, 187042.5, 0.01), "187 042.5 lb-ft a minute (ale)")
check(close(wmin_wine, 153215.7, 0.05), "153 216 lb-ft a minute (wine)")
w_ale = 10 * ale * 153
w_wine = 10 * wine * 153
check(close(w_ale, 15586.9, 0.05) and close(w_wine, 12768.0, 0.05), "per stroke 15 587 (ale), 12 768 (wine)")
print("work a minute: ale", float(wmin_ale), "wine", round(float(wmin_wine)), "; a stroke", round(float(w_ale), 1), round(float(w_wine), 1))

print("\n== 3. The 21-inch cylinder against the work a stroke ==")
psi30 = 14.735                            # lb a square inch for 30 in of mercury [units.py section 0]
lam = pi / 4 * 21 ** 2 * psi30
check(close(lam, 5103.6, 0.05), "Lambda(21 in, 30 in Hg) = 5103.6 lb")
q, rr = divmod(21 * 21, 10)
rule = 112 * q + 10 * rr                  # Newcomen's rule with a long hundred of 112 lb (2.181)
check(21 * 21 == 441 and q == 44 and rr == 1 and rule == 4938, "rule: 44 long hundred + 10 lb = 4938 lb")
check(close(rule / lam, 0.968, 0.0005), "rule / Lambda = 0.968")
s_ale = float(w_ale) / lam
s_rule = float(w_ale) / rule
s_wine = float(w_wine) / lam
check(close(s_ale, 3.054, 0.0005) and close(s_rule, 3.157, 0.0005) and close(s_wine, 2.502, 0.0005), "3.054 / 3.157 / 2.502 ft")
cyl = 7 + F(10, 12)
check(close(cyl, 7.833, 0.0005), "7 ft 10 in = 7.833 ft")
check(close(s_ale / float(cyl), 0.390, 0.0005), "fraction at least 0.390")
print("strokes at full load:", round(s_ale, 3), round(s_rule, 3), round(s_wine, 3), "ft; cylinder", float(cyl))

print("\n== 4. The boiler: 'Content near 13 Hogsheads' ==")
vol = pi * 33 ** 2 * 52                   # 5 ft 6 in diameter, cylindrical part 4 ft 4 in, cubic inches
check(close(vol, 177902.1, 0.05), "177 902.1 cubic inches")
check(close(vol / 282, 630.86, 0.005) and close(vol / 231, 770.14, 0.005), "630.86 ale, 770.14 wine gallons")
check(close(vol / 282 / 63, 10.01, 0.005), "10.01 hogsheads of 63 ale gallons (Beighton)")
check(close(vol / 282 / 60, 10.51, 0.005), "10.51 hogsheads of 60 ale gallons (Switzer's 60)")
check(close(vol / 231 / 63, 12.22, 0.005), "12.22 hogsheads of 63 wine gallons")
print("boiler", round(vol, 1), "cubic inches:", round(vol / 282 / 63, 2), round(vol / 282 / 60, 2), round(vol / 231 / 63, 2), "hogsheads")

print("\n== 5. Desaguliers p. 533: strokes before and after the 'Scoggan' ==")
check(F(15, 10) == F(3, 2) and F(16, 6) == F(8, 3), "15/10 = 1.5 to 16/6 = 2.67")

check(1729 - 1708 == 21 and 1734 - 1719 == 15, "21 years; 15 years")
check(5 * 12 + 6 == 66 and 4 * 12 + 4 == 52 and (6 * 12 + 1) - 52 == 21, "66 in, 52 in; 6 ft 1 in - 4 ft 4 in = 1 ft 9 in")
print("\nPASS (" + str(N) + " checks)")
