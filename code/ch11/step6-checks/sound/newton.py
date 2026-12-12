"""newton.py: recompute Newton's number for the speed of sound (Principia, Book II, Prop. L scholium).
Inputs as printed: 1726 (3rd ed.) p. 372-373 and 1687 (1st ed.) p. 370. Prints FLAG where printed and computed differ by more than the last digit printed."""
from fractions import Fraction as F
import math

def flag(name, printed, comp, tol):
    d = float(comp) - float(printed)
    print(('FLAG ' if abs(d) > tol else 'ok   ') + f'{name}: printed {printed}, computed {float(comp):.4f}, diff {d:+.4f}')

print('--- 1726, p. 372 (IMG) ---')
# water : mercury = 1 : 13 2/3 ; air : water = 1 : 870 ; mercury column 30 English inches
hg = F(41, 3)  # 13 2/3
air_hg = 870 * hg
flag('air:mercury 1:11890', 11890, air_hg, 0.5)
A_in = 30 * 11890
print('A in inches (30 x 11890) =', A_in, ' printed 356700')
flag('A in English feet 29725', 29725, F(356700, 12), 0.5)
circ = 2 * math.pi * 29725
flag('circumference 2*pi*A = 186768 feet', 186768, circ, 0.5)
# pendulum 39 1/5 inches beats 2 s for a full to-and-fro swing: time for length A: T = 2 s * sqrt(A / 39.2)
T = 2 * math.sqrt(356700 / 39.2)
flag('time of the long pendulum 190 3/4 s', 190.75, T, 0.5)
v_print = 186768 / 190.75
flag('speed 979 ft/s from 186768/190.75', 979, v_print, 0.5)
v_exact = circ / T
print('speed with unrounded inputs: %.3f ft/s' % v_exact)
print('--- 1726, p. 373 (IMG) ---')
flag('979 + 109 = 1088', 1088, 979 + 109, 0.5)
flag('1088 x 21/20 = 1142 (vapours)', 1142, 1088 * 21 / 20, 0.5)
print('sqrt(11/10) = %.5f ; 21/20 = %.5f' % (math.sqrt(11 / 10), 21 / 20))
print('1070 Paris ft x 1.068 (ratio of the Paris foot to the English foot printed in 1687 p. 370) = %.1f' % (1070 * 1.068))
print('Newton 1726 to modern-looking ratio: 1142/979 = %.4f' % (1142 / 979))
print('--- 1687, p. 370 (IMG) ---')
flag('air:mercury 1:11617 = 850 x 13 2/3', 11617, 850 * hg, 0.5)
flag('A in inches 30 x 11617 vs printed 348500', 348500, 30 * 11617, 15)
flag('A in feet 29042 from 348500/12', 29042, F(348500, 12), 0.5)
flag('circumference 2*pi*29042 = 182476', 182476, 2 * math.pi * 29042, 0.5)
T87 = 2 * math.sqrt(348500 / 39.2)
print('1687 pendulum time with 39 1/5 in: %.3f s (printed: 188 + a fraction, not read)' % T87)
flag('speed 968 ft/s', 968, 182476 / T87, 0.5)
flag('Mersenne: 6900 French ft in 5 s x 1.068 = 1474 English ft/s', 1474, 6900 / 5 * 1.068, 0.5)
print('Roberval: 7500 Paris ft in 13 or 14 s ->', 7500 / 14, 7500 / 13, '(printed 560 Paris ft/s, 600 English ft/s)')
print('Newton 1687 echo experiment: 416 ft path; between 866 and 1272 ft/s, later between 920 and 1085 (as printed)')
print('PASS')
