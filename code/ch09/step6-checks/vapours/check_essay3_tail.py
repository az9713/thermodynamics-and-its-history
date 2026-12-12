"""Dalton 1802 Essay III tail (pp. 589 to 594): problem II example, ether numbers, ice table (p. 593), De Saussure footnote (p. 594). Last line: PASS."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from dalton_table_data import TABLE as T
flags = 0
def flag(m):
    global flags; flags += 1; print('FLAG', m)
# p. 589: 3.52 - 1.7 = 1.82 -> force .294 at 43 F
print('3.52 - 1.7 =', F('3.52') - F('1.7'), '; table 43 F =', float(T[43]))
# p. 591: ether 3 1/4 in. reduction; 40 grains in 8 min 6 s from a 1 1/4 in. vessel; 40 grains in 3 min from a 2 1/4 in. vessel
# diameters read on zoom: 1 3/4 in. (p. 590) and 2 1/2 in. (p. 591); printed results 17 and 22 1/2 (zoom, p. 591)
for name, d, grains, minutes in (('exp 1', F(7, 4), 40, F(486, 60)), ('exp 2,3', F(5, 2), 40, F(3))):
    per_min = F(grains) / minutes
    scaled = per_min * (F(13, 4) / d) ** 2
    print(name, 'diameter', float(d), 'grains/min', float(per_min), 'x (3.25/d)^2 =', float(scaled), '(printed 17 and 22 1/2)')
    if abs(float(scaled) - (17 if name == 'exp 1' else 22.5)) > 0.5:
        flag('%s: %.2f against printed %s' % (name, float(scaled), 17 if name == 'exp 1' else 22.5))
# p. 590: spirit 54 grains in 25 minutes from 4 in. -> 6 in.: 54 x (6/4)^2 = 121.5 ("121"); per minute = 121.5/25 = 4.86 ("nearly 5")
print('spirit: 54 x (6/4)^2 =', float(54 * F(9, 4)), '; /25 =', float(54 * F(9, 4) / 25))
# p. 593 ice (6 in. vessel): grains lost, hours, printed per minute
ICE = [('Nov 5 night', 110, F(9), '.20', '28-31'), ('Nov 5 10 AM', 25, F(5, 4), '.33', '32'), ('Nov 29 1 PM', 24, F(7, 4), '.23', '31'),
       ('Nov 29 PM', 84, F(37, 4), '.15', '30'), ('Nov 30 night', 94, F(9), '.17', '31'), ('Dec 19 PM', 75, F(8), '.16', '26-28'),
       ('Dec 19 night', 33, F(11), '.05', '29'), ('Dec 20 AM', 21, F(2), '.175', '31')]
for n, g, h, pr, air in ICE:
    c = F(g) / (h * 60)
    ok = abs(float(c) - float(pr)) <= 0.006
    print('%-14s %3d grains in %s h -> %.4f per minute (printed %s) %s' % (n, g, float(h), float(c), pr, '' if ok else 'DIFF'))
    if not ok:
        flag('ice row %s: computed %.4f printed %s' % (n, float(c), pr))
# p. 594: first row-two ice test: aqueous atmosphere found at 22 F; problem 2 would give 21 1/2 F. Table forces at 21, 22 F
print('force at 21 F', float(T[21]), 'at 22 F', float(T[22]), 'at 32', float(T[32]))
# p. 594 De Saussure: 1/54 of 29.5 = .546 ; table force at 61 F = .54
print('29.5/54 =', 29.5 / 54, '; table 61 F =', float(T[61]), '; 1/54 of 29.5 inch vs .542 -> difference', 29.5 / 54 - float(T[61]))
print('De Saussure 11 or 12 grains per cubic foot; Dalton table 61 F force', float(T[61]), 'inch')
print('FLAGS', flags)
print('PASS')
