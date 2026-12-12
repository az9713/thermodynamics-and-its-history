"""Check Dalton's table of the force of vapour from water (Manchester Memoirs 5 part 2, 1802, pp. 555 to 563).
Prints FLAG where a printed number differs from a recomputed number. Last line: PASS.
Run: python -X utf8 -I check_table_rule.py   (from this folder)
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from dalton_table_data import TABLE as T

flags = 0
def flag(msg):
    global flags
    flags += 1
    print('FLAG', msg)

# 1. coverage
keys = sorted(T)
exp = [-40, -30, -20, -10] + list(range(0, 326))
assert keys == exp, 'keys differ'
print('rows', len(keys), 'first', keys[0], 'last', keys[-1])
assert T[32] == F(200, 1000) and T[212] == F(30)

# 2. smoothness of the one-degree rows 0..325: second difference must be small and without a sign jump
d1 = {k: T[k + 1] - T[k] for k in range(0, 325)}
d2 = {k: d1[k + 1] - d1[k] for k in range(0, 324)}
for k in sorted(d2):
    # tolerance: a second difference above 0.05 inch or below -0.01 (the curve is convex) is a possible misreading
    if d2[k] > F(5, 100) or d2[k] < F(-1, 100):
        flag('second difference at %d: %s' % (k, float(d2[k])))
# monotonic
for k in range(0, 325):
    assert T[k + 1] > T[k]

# 3. the 17 rows at intervals of 11 1/4 degrees (p. 557): the temperatures are 32 + 11.25 n
pts = [(F(32) + F(45, 4) * n) for n in range(17)]
printed17 = [F(200, 1000), F(297, 1000), F(435, 1000), F(630, 1000), F(910, 1000), F(1290, 1000), F(1820, 1000),
             F(2540, 1000), F(3500, 1000), F(4760, 1000), F(6450, 1000), F(8550, 1000), F(11250, 1000),
             F(14600, 1000), F(18800, 1000), F(24000, 1000), F(30000, 1000)]
printed_ratios17 = [F(1485, 1000), F(1465, 1000), F(145, 100), F(144, 100), F(143, 100), F(141, 100), F(140, 100),
                    F(138, 100), F(136, 100), F(135, 100), F(133, 100), F(132, 100), F(130, 100), F(129, 100),
                    F(127, 100), F(125, 100)]
def interp(t):
    lo = int(t // 1)
    return T[lo] + (t - lo) * (T[lo + 1] - T[lo])
print('--- 17 rows of p. 557: printed force, one-degree table interpolated linearly, difference')
for t, p in zip(pts, printed17):
    v = interp(t)
    diff = v - p
    print('%7s F  printed %7.3f  interp %8.4f  diff %+.4f' % (t if t.denominator == 1 else '%s' % float(t), float(p), float(v), float(diff)))
    if abs(diff) > F(5, 1000) + p * F(1, 200):
        flag('p. 557 row %s: printed %s, table interpolated %s' % (float(t), float(p), float(v)))
print('--- ratios of p. 557 (force at next row / force at this row)')
for i in range(16):
    r = printed17[i + 1] / printed17[i]
    pr = printed_ratios17[i]
    ok = abs(r - pr) <= F(6, 1000)
    print('%7.2f -> %7.2f  computed %.4f  printed %.3f  %s' % (float(pts[i]), float(pts[i + 1]), float(r), float(pr), '' if ok else 'FLAG'))
    if not ok:
        flag('ratio %d printed %s computed %s' % (i, float(pr), float(r)))
# the ratios decrease by about 0.01 to 0.02 each step
print('differences of the printed ratios:', [float(printed_ratios17[i] - printed_ratios17[i + 1]) for i in range(15)])

# 4. the first two divisions (p. 556): 32, 77, 122, 167, 212 and 32, 54.5, 77, 99.5, 122, 144.5, 167, 189.5, 212
div1_t = [32, 77, 122, 167, 212]
div1_f = [F(2, 10), F(91, 100), F(35, 10), F(1125, 100), F(30)]
div1_r = [F(455, 100), F(3846, 1000), F(3214, 1000), F(2666, 1000)]
for i in range(4):
    r = div1_f[i + 1] / div1_f[i]
    print('p. 556 first division %d->%d printed %s computed %.4f' % (div1_t[i], div1_t[i + 1], float(div1_r[i]), float(r)))
    if abs(r - div1_r[i]) > F(1, 1000):
        flag('p. 556 first division %d to %d: printed %s computed %.4f (diff %.4f)' % (div1_t[i], div1_t[i + 1], float(div1_r[i]), float(r), float(r - div1_r[i])))
div2_t = [F(32), F(109, 2), 77, F(199, 2), 122, F(289, 2), 167, F(379, 2), 212]
div2_f = [F(2, 10), F(435, 1000), F(91, 100), F(182, 100), F(35, 10), F(645, 100), F(1125, 100), F(188, 10), F(30)]
div2_r = [F(217, 100), F(209, 100), F(200, 100), F(192, 100), F(184, 100), F(175, 100), F(167, 100), F(159, 100)]
for i in range(8):
    r = div2_f[i + 1] / div2_f[i]
    print('p. 556 second division printed %s computed %.4f' % (float(div2_r[i]), float(r)))
    if abs(r - div2_r[i]) > F(7, 1000):
        flag('p. 556 second division row %d printed %s computed %.4f' % (i, float(div2_r[i]), float(r)))

# 5. the extension rule on p. 558: ratios per 11 1/4 degrees below 32: 1.500, 1.515, 1.530, 1.545; above 212: 1.235, 1.220, 1.205, 1.190, 1.175, 1.160, 1.145, 1.130
print('--- extension below 32 (p. 558)')
below = [F(1500, 1000), F(1515, 1000), F(1530, 1000), F(1545, 1000)]
f = F(2, 10); t = F(32)
for r in below:
    f = f / r; t = t - F(45, 4)
    print('t=%7.2f rule %.4f  table interpolated %s' % (float(t), float(f), ('%.4f' % float(interp(t))) if t >= 0 else ('(below 0: rows at -10, -20 ...) %s' % '')))
    if t >= 0 and abs(interp(t) - f) > F(3, 1000):
        flag('below 32, t=%s: rule %.4f, table %.4f' % (float(t), float(f), float(interp(t))))
# below 0 compare with rows at -10, -20, -30, -40 by log interpolation between the rows
import math
def loginterp(t):
    ks = [-40, -30, -20, -10, 0]
    for a, b in zip(ks, ks[1:]):
        if a <= t <= b:
            fa, fb = float(T[a]), float(T[b])
            return math.exp(math.log(fa) + (t - a) / (b - a) * (math.log(fb) - math.log(fa)))
    return None
f = F(2, 10); t = F(32)
for r in below:
    f = f / r; t = t - F(45, 4)
    if t < 0:
        print('t=%7.2f rule %.4f  table (log interpolation between rows 10 degrees apart) %.4f' % (float(t), float(f), loginterp(float(t))))
        if abs(loginterp(float(t)) - float(f)) > 0.004:
            flag('below 0, t=%s: rule %.4f, table %.4f' % (float(t), float(f), loginterp(float(t))))
print('--- extension above 212 (p. 558)')
above = [F(1235, 1000), F(1220, 1000), F(1205, 1000), F(1190, 1000), F(1175, 1000), F(1160, 1000), F(1145, 1000), F(1130, 1000)]
f = F(30); t = F(212)
for r in above:
    f = f * r; t = t + F(45, 4)
    tab = interp(t) if t <= 325 else None
    print('t=%7.2f rule %.3f  table %s' % (float(t), float(f), ('%.3f' % float(tab)) if tab is not None else '(beyond 325)'))
    if tab is not None and abs(tab - f) > F(3, 100) * f / 10 + F(5, 100):
        flag('above 212, t=%s: rule %.3f, table %.3f' % (float(t), float(f), float(tab)))
print('table at 325 =', float(T[325]), ' rule at 212+10x11.25=324.5 -> would continue')

# 6. ratio of the table at 212 and at 32 and the sentence on p. 551 "as 1 : 150 nearly"
print('force 212/32 =', float(T[212] / T[32]), '(p. 551: "as 1 : 150 nearly")')
if abs(T[212] / T[32] - 150) > 1:
    flag('1:150')
# the ratio of the elastic force of air 32 to 212 "nearly as 5 : 7" -> 459/ (459+...) not tested here: needs Fahrenheit absolute zero; 5:7 is printed
print('air 5:7 =', 7 / 5)
print('FLAGS', flags)
print('PASS')
