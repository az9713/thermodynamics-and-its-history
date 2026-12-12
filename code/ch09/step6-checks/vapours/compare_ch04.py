"""Compare Dalton's table of the force of vapour (1802, pp. 559 to 563) with the numbers of Robison's table (p. 29), Watt's Tables I and IV
(1773-4, note of 1814) and Southern's formula and points. The Robison, Watt and Southern numbers are copied from the finished report
.ignore/step6/ch04/ch04-steam.md section 4 (not read again on the page; labels in that report: IMG for Robison p. 29, Watt pp. 32 to 34, Southern pp. 170 to 171;
the print is the 1822 edition of Robison's System of Mechanical Philosophy vol. 2, not the first print).
All values are inches of mercury; temperatures degrees F. Differences are exact fractions printed as decimals.
Prints FLAG for each pair with a difference above 10 per cent of Dalton's value. Last line: PASS.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from dalton_table_data import TABLE as T

ROBISON = {32: F(0), 40: F(1, 10), 50: F(2, 10), 60: F(35, 100), 70: F(55, 100), 80: F(82, 100), 90: F(118, 100), 100: F(16, 10),
           110: F(225, 100), 120: F(3), 130: F(395, 100), 140: F(515, 100), 150: F(672, 100), 160: F(865, 100), 170: F(1105, 100),
           180: F(1405, 100), 190: F(1785, 100), 200: F(2262, 100), 210: F(2865, 100), 220: F(358, 10), 230: F(445, 10), 240: F(549, 10),
           250: F(668, 10), 260: F(803, 10), 270: F(941, 10), 280: F(1059, 10)}
WATT_I = {55: F(15, 100), 74: F(65, 100), 81: F(80, 100), 95: F(130, 100), 104: F(175, 100), 118: F(268, 100), 128: F(360, 100),
          135: F(453, 100), 142: F(546, 100), 148: F(640, 100), 153: F(7325, 1000), 157: F(825, 100), 161: F(918, 100), 164: F(1010, 100),
          167: F(1107, 100), 172: F(1195, 100), 175: F(1288, 100), 180: F(1473, 100), 185: F(1658, 100), 189: F(1845, 100)}
WATT_IV = {213: 30, 215: 31, 217: 32, 219: 33, 222: 35, 225: 37, 229.5: 40, 234: 43, 240: 49, 244.5: 52, 250.5: 58, 257: 64, 262.5: 70,
           268: 76, 272.5: 82}
SOUTHERN_PTS = {212: F(298, 10), 250.3: F(596, 10), 293.4: F(1192, 10), 343.6: F(2384, 10)}

def southern(t):
    """Southern's printed formula (ch04-steam.md 4.3, p. 171): T = t + 52, E = e - 1/10, T^5.14 / m = E, m = 94250,000000 = 9.425e10."""
    return (t + 52) ** 5.14 / 9.425e10 + 0.1

def dalton(t):
    t = F(t).limit_denominator(100)
    lo = int(t // 1)
    if t == lo:
        return T[lo]
    return T[lo] + (t - lo) * (T[lo + 1] - T[lo])

flags = 0
def flag(m):
    global flags
    flags += 1
    print('FLAG', m)

print('--- Dalton against Robison (p. 29 of the 1822 edition), common temperatures')
print('%5s %9s %9s %9s %8s' % ('T', 'Dalton', 'Robison', 'D-R', 'D/R'))
for t, r in sorted(ROBISON.items()):
    d = T[t]
    ratio = (float(d / r) if r else None)
    print('%5d %9.3f %9.3f %+9.3f %8s' % (t, float(d), float(r), float(d - r), ('%.3f' % ratio) if ratio else 'n/a'))
    if r and abs(d - r) > d / 10:
        flag('Robison %d: Dalton %s, Robison %s' % (t, float(d), float(r)))
print('--- Dalton against Watt Table I (water; 1773-4; stationary barometer 29.4; Watt p. 33 foot: add 0.2 if the barometer scale was 0.2 in. low)')
for t, w in sorted(WATT_I.items()):
    d = dalton(t)
    print('%6s Dalton %7.3f  Watt I %7.3f  Watt I + 0.2 %7.3f  D-W %+7.3f  D-(W+.2) %+7.3f' % (t, float(d), float(w), float(w + F(2, 10)), float(d - w), float(d - w - F(2, 10))))
    if abs(d - w) > d / 10:
        flag('Watt I at %s: Dalton %s, Watt %s' % (t, float(d), float(w)))
print('--- Dalton against Watt Table IV (30 to 82 inches; digits of the temperatures uncertain by 1 degree in a few rows: ch04 4.2)')
for t, w in sorted(WATT_IV.items()):
    d = float(dalton(F(t).limit_denominator(10)))
    print('%6s F Dalton %7.2f  Watt IV %5d  D-W %+7.2f  D/W %.3f' % (t, d, w, d - w, d / w))
    if abs(d - w) > d / 10:
        flag('Watt IV at %s: Dalton %s, Watt %s' % (t, d, w))
print('--- Dalton against Southern: formula T = t + 52, T^5.14/m = e - 0.1 (p. 171) at temperatures of Dalton table, and Southern points 1797-98')
for t in (52, 62, 72, 82, 92, 102, 112, 122, 132, 142, 152, 162, 172, 182):
    s = southern(t); d = float(T[t])
    print('%4d F Dalton %7.3f  Southern formula %7.3f  D-S %+7.3f  D/S %.3f' % (t, d, s, d - s, d / s))
    if abs(d - s) > d / 10:
        flag('Southern formula at %d: Dalton %s, Southern %s' % (t, d, s))
for t, s in sorted(SOUTHERN_PTS.items()):
    if t <= 325:
        d = float(dalton(F(t).limit_denominator(10)))
        print('%6s F Dalton %8.2f  Southern point %6.1f  D-S %+7.2f  D/S %.3f' % (t, d, float(s), d - float(s), d / float(s)))
        if abs(d - float(s)) > d / 10:
            flag('Southern point %s: Dalton %s, Southern %s' % (t, d, float(s)))
    else:
        print('%6s F beyond Dalton table (325 F): Southern %6.1f' % (t, float(s)))
print('--- Southern formula against Southern point at 212 and 250.3 (check of the formula, 1 in 10 expected)')
for t in (212, 250.3, 293.4, 343.6):
    print(t, 'formula %.2f' % southern(t), 'point', float(SOUTHERN_PTS[t]))
print('FLAGS', flags)
print('PASS')
