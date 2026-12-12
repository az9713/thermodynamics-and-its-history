"""tests7.py: numbers for the story tests 7(c) and 7(d) and for the extra tables of the sound task (chapter 11).
All inputs are printed numbers (source and page in the comments). Prints FLAG where printed and computed differ by more than the last digit printed.
Prints PASS on the last line."""
import math
from fractions import Fraction as F


def flag(name, printed, comp, tol):
    d = float(comp) - float(printed)
    print(('FLAG ' if abs(d) > tol else 'ok   ') + f'{name}: printed {printed}, computed {float(comp):.5f}, diff {d:+.5f}')


print('--- (c) the factor of the print and its percentage ---')
# Laplace 1816 p. 240: factor sqrt(3/2); p. 241: ratio 1.5, and 1.4254 from the observed speed
for lab, r in [('1816 p. 240/241, from Delaroche and Berard: ratio 3/2', 1.5), ('1816 p. 241, from the observed speed: ratio 1.4254', 1.4254),
               ('1823 p. 125: Clement and Desormes 1,354', 1.354), ('1823 p. 126: Gay-Lussac and Welter, one experiment 1,37244', 1.37244),
               ('1823 p. 126-127: all experiments 1,3748', 1.3748), ('1823 p. 97: all experiments 1,3750', 1.3750),
               ('modern value 1.4 (NOT in any print read; agent\'s comparison only)', 1.4)]:
    print('%-72s factor sqrt = %.4f = +%.2f per cent' % (lab, math.sqrt(r), (math.sqrt(r) - 1) * 100))
print('the print never gives a percentage; p. 238 (1816) says "plus petite d\'environ un sixieme" (the Newton speed is smaller than the observed one by about a sixth) and p. 96 (1823) "La difference qui s\'eleve au sixieme de la vitesse totale"')
print('observed over Newton, printed numbers:')
print('  1816 p. 240: 337.18 / 282.42 = %.4f (+%.2f per cent); the Newton value is smaller than the observed by %.2f per cent of the observed' % (337.18 / 282.42, (337.18 / 282.42 - 1) * 100, (1 - 282.42 / 337.18) * 100))
print('  1823 p. 121: 337.2 / 283.4 = %.4f (+%.2f per cent); smaller by %.2f per cent of the observed' % (337.2 / 283.4, (337.2 / 283.4 - 1) * 100, (1 - 283.4 / 337.2) * 100))
print('  1823 p. 126: Newton value at 15.9 degrees = 337.144 / sqrt(1.3748) = %.3f m; observed 340.889: +%.2f per cent' % (337.144 / math.sqrt(1.3748), (340.889 / (337.144 / math.sqrt(1.3748)) - 1) * 100))
print('  1822 note p. 267: Newton value 287.59 at 16 degrees; observed 340.9: +%.2f per cent' % ((340.9 / 287.59 - 1) * 100))
print('so "the correction is 18 per cent" is the modern sqrt(1.4) = 1.1832; the prints give +16.4 (ratio 1,354), +17.2 to +17.3 (1,3748; 1,3750) as the factor and +18.6 to +19.4 as observed over Newton')

print('--- (d) printed theory against printed observation (metres) ---')
rows = [
    ('1816 p. 240: product printed 345.35 against 337.18', 345.35, 337.18),
    ('1816 p. 240: product computed 282.42 x sqrt(3/2) = 345.89 against 337.18', 282.42 * math.sqrt(1.5), 337.18),
    ('1823 p. 125: Clement and Desormes 332.9 against 340.4 (the 1738 value scaled to 12.5 degrees)', 332.9, 340.4),
    ('1823 p. 126: Gay-Lussac and Welter one experiment 335.2 against 340.4', 335.2, 340.4),
    ('1823 p. 126: 337.144 against 340.889 (Bureau des longitudes, 15.9 degrees)', 337.144, 340.889),
    ('1823 p. 127: 337.715 (with the humidity term) against 340.889', 337.715, 340.889),
    ('1822 note p. 268: 337.776 against 340.9', 337.776, 340.9),
]
for lab, th, ob in rows:
    print('%-92s diff %+.3f m = %.2f per cent of the observed' % (lab, th - ob, (th - ob) / ob * 100))
print('the brief\'s "335.144" is not in the print: 335.144 + 0.571 = %.3f, not 337.715' % (335.144 + 0.571))
flag('1823 p. 127: 337.144 + 0.571 = 337.715', 337.715, 337.144 + 0.571, 0.0006)
flag('1823 p. 127: 340.889 - 337.715 = 3.174', 3.174, 340.889 - 337.715, 0.0006)
flag('1823 p. 97: "ne differe que de trois metres" (340.889 - 337.715 = 3.174)', 3, 340.889 - 337.715, 0.2)

print('--- (e) and (f): the two numbers for the same ratio ---')
print('1,3750 (1823 p. 97) against 1,3748 (1823 pp. 126 to 127): difference %.4f = %.4f per cent' % (1.3750 - 1.3748, (1.3750 - 1.3748) / 1.3748 * 100))
print('1,37244 (one experiment) against 1,3748: difference %.5f = %.3f per cent' % (1.3748 - 1.37244, (1.3748 - 1.37244) / 1.3748 * 100))
print('1,354 (Clement and Desormes) against 1,3748: difference %.4f = %.2f per cent' % (1.3748 - 1.354, (1.3748 - 1.354) / 1.354 * 100))
print('sqrt(1.3748) = %.5f ; sqrt(1.3750) = %.5f ; the speeds differ by %.4f per cent' % (math.sqrt(1.3748), math.sqrt(1.3750), (math.sqrt(1.3750) / math.sqrt(1.3748) - 1) * 100))
print('1,3750 is not a rounding of 1,3748: the two differ by 2 in the fourth decimal place; no sentence of the print says which one replaces the other; Laplace 1822 (Annales 20 p. 268, see ch11-theory.md) prints 1,3748 as the mean of four experiments at 757 mm')
print('PASS')
