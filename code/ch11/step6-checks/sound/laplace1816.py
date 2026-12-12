"""laplace1816.py: recompute the numbers of Laplace, Annales de chimie et de physique, tome 3 (1816), pp. 165-166 and 240-241.
Prints FLAG where the printed value and the computed value differ by more than the last digit printed."""
from fractions import Fraction as F
import math

def chk(name, printed, comp, tol):
    d = float(comp) - float(printed)
    print(('FLAG ' if abs(d) > tol else 'ok   ') + f'{name}: printed {printed}, computed {float(comp):.5f}, diff {d:+.5f}')

print('--- p. 240 (leaf 244, IMG) ---')
f = math.sqrt(F(36, 24))
print('factor sqrt(36/24) = sqrt(3/2) = %.6f' % f)
chk('Delaroche-Berard: (1.36-1)/(1.24-1) = 3/2', 1.5, F(36, 100) / (F(124, 100) - 1), 1e-9)
chk('Newton value 282.42 x sqrt(3/2) = 345.35 ?', 345.35, 282.42 * f, 0.005)
print('   difference printed - computed = %.2f m (%.3f per cent of 345.89)' % (345.35 - 282.42 * f, (345.35 - 282.42 * f) / (282.42 * f) * 100))
print('   printed 345.35 / 282.42 = %.5f, squared = %.5f (against 1.5)' % (345.35 / 282.42, (345.35 / 282.42) ** 2))
print('   factor that gives 345.35: %.5f' % (345.35 / 282.42))
chk('observed 337.18 / 282.42 squared = ratio 1.4254 (p. 241)', 1.4254, (337.18 / 282.42) ** 2, 0.00006)
print('   difference 345.35 - 337.18 = %.2f m = %.2f per cent of 337.18; 345.89 - 337.18 = %.2f m = %.2f per cent' % (345.35 - 337.18, (345.35 - 337.18) / 337.18 * 100, 282.42 * f - 337.18, (282.42 * f - 337.18) / 337.18 * 100))
print('   Newton -> observed: %.2f per cent above Newton (%.2f m); 337.18/282.42 = %.4f; Laplace p. 238 "un sixieme" = %.4f' % ((337.18 / 282.42 - 1) * 100, 337.18 - 282.42, 337.18 / 282.42, 1 / 6))
print('   factor sqrt(1.4) = %.4f (modern number, not in the print); sqrt(1.5) = %.4f; sqrt(1.4254) = %.4f' % (math.sqrt(1.4), math.sqrt(1.5), math.sqrt(1.4254)))
print('--- p. 241 (leaf 245, IMG) ---')
print('heat released on recompression = (gamma-1)/gamma = %s for gamma = 3/2 (printed: "un tiers")' % (F(1, 2) / F(3, 2)))
print('--- water, pp. 165-166 (leaves 169, 170, IMG) and p. 241 ---')
g = 9.8088
atm_col = 10.325
canton_vol = 42.5e-6
print('linear compression = 42.5/3 = %.4f millionths (printed 14,5)' % (42.5 / 3))
chk('linear 42.5/3 = 14.5 millionths', 14.5, 42.5 / 3, 0.05)
short = 14.5e-6 / atm_col
chk('shortening of a column under its own weight 0.0000014044', 1.4044e-6, short, 5e-11)
v_rain = math.sqrt(g / 1.4044e-6)
chk('speed in rain water 2642.8', 2642.8, v_rain, 0.05)
print('   with 42.5/3 millionths instead of 14.5: %.1f' % math.sqrt(g / (42.5e-6 / 3 / atm_col)))
chk('rain water / sqrt 3 = 1525.8', 1525.8, 2642.8 / math.sqrt(3), 0.05)
sea_short = (37.5e-6 / 3) / (atm_col / 1.028)
v_sea = math.sqrt(g / sea_short)
chk('speed in sea water 2807.4 (37.5 millionths, density 1.028)', 2807.4, v_sea, 0.05)
chk('sea water / sqrt 3 = 1620.9', 1620.9, 2807.4 / math.sqrt(3), 0.05)
print('   unrounded sea/sqrt3 = %.3f ; rounded 2807.4/sqrt3 = %.3f' % (v_sea / math.sqrt(3), 2807.4 / math.sqrt(3)))
chk('rain water speed / 337.18 = "four and a half times" the air', 4.5, 1525.8 / 337.18, 0.05)
print('   1525.8 / 345.35 = %.3f ; 1525.8 / 282.42 = %.3f' % (1525.8 / 345.35, 1525.8 / 282.42))
print('--- p. 165, brass rod ---')
v_brass = math.sqrt(9.8088 / 0.00000077379)
chk('brass rod 3560.4', 3560.4, v_brass, 0.5)
chk('Chladni 3596.58 against it: excess per cent about 1', 1.0, (3596.58 / v_brass - 1) * 100, 0.1)
print('PASS')
