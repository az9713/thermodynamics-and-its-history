"""Dalton 1802 Essay III, table of the full evaporating force from 20 to 85 F (pp. 585 to 587), and the other numbers of Essay III.
Transcribed from the page images of the BHL PDF (leaf = printed page - 535). Prints FLAG where a printed number differs from a recomputed one. Last line: PASS.
Columns as printed: temperature; force of vapour (inches); evaporating force in grains per minute at three scales headed 120, 154, 189
(pp. 585, 586) and 120, 150, 182 (p. 587; the heads differ, see the report).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from dalton_table_data import TABLE as T

def p(s):
    s = s.replace(' ', '').replace(',', '.')
    if s.startswith('.'):
        s = '0' + s
    return F(s)

# (temperature): (force, col1, col2, col3) as printed
ROWS = {
 20: ('.129', '.52', '.67', '.82'), 21: ('.134', '.54', '.69', '.85'), 22: ('.139', '.56', '.71', '.88'),
 23: ('.144', '.58', '.73', '.91'), 24: ('.150', '.60', '.77', '.94'), 25: ('.156', '.62', '.79', '.97'),
 26: ('.162', '.65', '.82', '1. 02'), 27: ('.168', '.67', '.86', '1. 05'),
 28: (None, '.70', '.90', '1. 10'),   # force printed ".17" and a stained last digit
 29: ('.180', '.72', '.93', '1. 13'), 30: ('.186', '.74', '.95', '1. 17'), 31: ('.193', '.77', '.99', '1. 21'),
 32: ('.200', '.80', '1. 03', '1. 26'), 33: ('.207', '.83', '1. 07', '1. 30'),
 34: ('.214', '.86', '1. 11', '1. 35'), 35: ('.221', '.80', '1. 14', '1. 39'), 36: ('.229', '.92', '1. 18', '1. 45'),
 37: ('.237', '.95', '1. 22', '1. 49'), 38: ('.245', '.98', '1. 26', '1. 54'), 39: ('.254', '1. 02', '1. 31', '1. 60'),
 40: ('.263', '1. 05', '1. 35', '1. 65'), 41: ('.273', '1. 09', '1. 40', '1. 71'), 42: ('.283', '1. 13', '1. 45', '1. 78'),
 43: ('.294', '1. 18', '1. 51', '1. 85'), 44: ('.305', '1. 22', '1. 57', '1. 92'), 45: ('.316', '1. 26', '1. 62', '1. 99'),
 46: ('.327', '1. 31', '1. 68', '2. 06'), 47: ('.339', '1. 36', '1. 75', '2. 13'), 48: ('.351', '1. 40', '1. 80', '2. 20'),
 49: ('.363', '1. 45', '1. 86', '2. 28'), 50: ('.375', '1. 50', '1. 92', '2. 36'), 51: ('.388', '1. 55', '1. 99', '2. 44'),
 52: ('.401', '1. 60', '2. 06', '2. 51'), 53: ('.415', '1. 66', '2. 13', '2. 61'), 54: ('.429', '1. 71', '2. 20', '2. 69'),
 55: ('.443', '1. 77', '2. 28', '2. 78'), 56: ('.458', '1. 83', '2. 35', '2. 88'), 57: ('.474', '1. 90', '2. 43', '2. 98'),
 58: ('.490', '1. 96', '2. 52', '3. 08'), 59: ('.507', '2. 03', '2. 61', '3. 19'), 60: ('.524', '2. 10', '2. 70', '3. 30'),
 61: ('.542', '2. 17', '2. 79', '3. 41'),
 62: ('.560', '2. 24', '2. 88', '3. 52'), 63: ('.578', '2. 31', '2. 97', '3. 63'), 64: ('.597', '2. 39', '3. 07', '3. 76'),
 65: ('.616', '2. 46', '3. 16', '3. 87'), 66: ('.635', '2. 54', '3. 27', '3. 99'), 67: ('.655', '2. 62', '3. 37', '4. 12'),
 68: ('.676', '2. 70', '3. 47', '4. 24'), 69: ('.698', '2. 79', '3. 59', '4. 38'), 70: ('.721', '2. 88', '3. 70', '4. 53'),
 71: ('.745', '2. 98', '3. 83', '4. 68'), 72: ('.770', '3. 08', '3. 96', '4. 84'), 73: ('.796', '3. 18', '4. 09', '5. 00'),
 74: ('.823', '3. 29', '4. 23', '5. 17'), 75: ('.851', '3. 40', '4. 37', '5. 34'), 76: ('.880', '3. 52', '4. 52', '5. 53'),
 77: ('.910', '3. 65', '4. 68', '5. 72'), 78: ('.940', '3. 76', '4. 83', '5. 91'), 79: ('.971', '3. 88', '4. 99', '6. 10'),
 80: ('1. 00', '4. 00', '5. 14', '6. 29'), 81: ('1. 04', '4. 16', '5. 35', '6. 54'), 82: ('1. 07', '4. 28', '5. 50', '6. 73'),
 83: ('1. 10', '4. 40', '5. 66', '6. 91'), 84: ('1. 14', '4. 56', '5. 86', '7. 17'), 85: ('1. 17', '4. 68', '6. 07', '7. 46'),
}
flags = 0
def flag(m):
    global flags
    flags += 1
    print('FLAG', m)

assert sorted(ROWS) == list(range(20, 86))
print('rows', len(ROWS))

# 1. column 2 (force of vapour) against the main table of p. 559/560
n_force_diff = 0
for t, (f, a, b, c) in sorted(ROWS.items()):
    if f is None:
        continue
    if p(f) != T[t]:
        n_force_diff += 1
        flag('force at %d: p. 585-587 prints %s, p. 559/560 prints %s' % (t, f, float(T[t])))
print('force column rows that differ from the main table:', n_force_diff)

# 2. the three evaporation columns = force x (grains at 212 for the scale) / 30
# scales as the head prints them (120, 154, 189) and the scale implied by 35, 45, 55 grains from a vessel 3 1/4 in. across, scaled to 6 in.
area_ratio_3_25 = (F(6) / F(13, 4)) ** 2
print('(6 / 3.25)^2 =', float(area_ratio_3_25), '; 35, 45, 55 times this:', [float(x * area_ratio_3_25) for x in (35, 45, 55)])
print('printed heads 120, 154, 189 divided by 35, 45, 55:', [float(F(h, g)) for h, g in ((120, 35), (154, 45), (189, 55))])
print('24/7 =', float(F(24, 7)), '; 35, 45, 55 times 24/7:', [float(F(24, 7) * x) for x in (35, 45, 55)])
scales_head = (F(120), F(154), F(189))
scales_24_7 = (F(24, 7) * 35, F(24, 7) * 45, F(24, 7) * 55)
def rnd(x):  # round half up to two decimals
    return F(int(x * 100 + F(1, 2)), 100) if x >= 0 else None
n = [0, 0, 0]
maxd = [0, 0, 0]
for t, (f, a, b, c) in sorted(ROWS.items()):
    force = T[t]
    for k, (printed, sc) in enumerate(((a, scales_24_7[0]), (b, scales_24_7[1]), (c, scales_24_7[2]))):
        calc = force * sc / 30
        d = abs(p(printed) - calc)
        if d > F(6, 1000):     # more than 0.006 grain: more than one unit of the last printed digit plus rounding
            n[k] += 1
            flag('t=%d col %d printed %s computed %.4f (scale %.2f, force %s) diff %.4f' % (t, k + 1, printed, float(calc), float(sc), float(force), float(p(printed) - calc)))
        maxd[k] = max(maxd[k], d)
print('rows differing by more than 0.006 grain per column:', n, ' largest difference per column:', [float(x) for x in maxd])

# 3. the head of p. 587 (120, 150, 182) against the numbers on p. 587: test the scale implied by the printed rows
print('scale implied by the printed rows of p. 587 (printed value x 30 / force):')
for k in (1, 2, 3):
    vals = [p(ROWS[t][k]) * 30 / T[t] for t in range(62, 86)]
    print('  column', k, 'min %.2f max %.2f' % (float(min(vals)), float(max(vals))))
print('  p. 587 heads print 120, 150, 182; p. 585 and 586 print 120, 154, 189')
if True:
    flag('p. 587 heads 150 and 182 differ from 154 and 189 of pp. 585 and 586, while the numbers of p. 587 follow the scales 154.3 and 188.6')

# 4. numbers in the text
print('--- text numbers')
# p. 580: forces at 212, 180, 164, 152, 144, 138 = 30, 15, 10, 7 1/2, 6, 5 inches; grains per minute the same numbers
for t, v in ((212, 30), (180, 15), (164, 10), (152, F(15, 2)), (144, 6), (138, 5)):
    print('t=%d printed %s table %s diff %.3f ratio-to-30 printed %s table %.4f' % (t, float(v), float(T[t]), float(T[t] - v), v / 30, float(T[t] / 30)))
    if abs(T[t] - v) > F(1, 2) * (1 if v < 10 else 1) - F(1, 2) + F(1, 10):
        flag('p. 580 force at %d: printed %s, table %s' % (t, float(v), float(T[t])))
# p. 579: grains per minute from the vessel (3 1/4 in.) at 212: 30 to 45 (extremes), 50 to 60 in high winds
# 180 F: 18 to 22 grains = about 1/2 of 212: 30 x 1/2 = 15 ... 18/30 = 0.60 and 22/30 = 0.73
print('180 F: 18/30 =', 18 / 30, '22/30 =', 22 / 30, '(printed "about 1/2 of that at 212")')
print('164 F: 10/30 =', 10 / 30, '16/30 =', 16 / 30, '(printed "about 1/3"; "from 10 to 16 grains")')
print('152 F: 8/30 =', 8 / 30, '12/30 =', 12 / 30, '(printed "only 1/4"; "from 8 to 12 grains")')
print('144 F afford 1/5; 138 F gave 1/6: 6/30 =', 6 / 30, ' 5/30 =', 5 / 30)
# p. 581: 59 F: force of vapour is 1/60 of the force at 212; and 39 F is half of the force at 59 -> effective 1/120
print('59 F: force / 30 =', float(T[59] / 30), '= 1/%.1f (printed 1/60)' % float(30 / T[59]))
print('39 F: force', float(T[39]), '; half of the force at 59 =', float(T[59] / 2), '(printed: 1/2 of it, corresponding to 39 degrees)')
eff = (T[59] - T[39]) / 30
print('effective (T59 - T39)/30 =', float(eff), '= 1/%.1f (printed 1/120)' % float(1 / eff))
# p. 584: with aqueous atmosphere at 40 F and air at 60 F same as aqueous atmosphere at 60 and air 72
print('p. 584: 40 and 60 -> 60 and 72: (60-40) =', 60 - 40, '; (72-60) =', 72 - 60, '; the rule as printed is not stated as a formula; forces', float(T[40]), float(T[60]), float(T[72]))
print('evaporating force at "aqueous atmosphere at 40, water at 60" = T[60]-T[40] =', float(T[60] - T[40]), '; at "atmosphere 60, water 72" = T[72]-T[60] =', float(T[72] - T[60]), '(p. 584 says these are the same)')
if abs((T[60] - T[40]) - (T[72] - T[60])) > F(5, 100):
    flag('p. 584: T[60]-T[40] = %.3f but T[72]-T[60] = %.3f' % (float(T[60] - T[40]), float(T[72] - T[60])))
print('p. 584: calm air, 6 in. vessel: about .9 of a grain per minute, 1.8 in a very strong wind; ratio', 18 / 9)
print('FLAGS', flags)
print('PASS')
