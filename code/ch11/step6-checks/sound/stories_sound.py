"""stories_sound.py: the percentages and the differences for tests (c) and (d) of the sound task (all inputs are printed numbers; see report part 7)."""
import math
def pct(a, b): return 100.0 * (a - b) / b
print('(c) factor, per cent above Newton (sqrt(ratio) - 1):')
for name, r in [('3/2 (Laplace 1816, via 1.24 and 1.36)', 1.5), ('1,4254 (1816, from the 1738 speed)', 1.4254), ('1,354 (C&D, 1823)', 1.354),
                ('1,37244 (G-L and W, 1823)', 1.37244), ('1,3748 (1822, 1823)', 1.3748), ('1,3750 (1823 p. 97)', 1.375), ('1,3492 (Poisson 1823)', 1.3492), ('1,4 (modern; not printed)', 1.4)]:
    print('   %-42s sqrt = %.4f  = +%.2f per cent' % (name, math.sqrt(r), pct(math.sqrt(r), 1)))
print('(c) observed against Newton, 1823 p. 121: 337.2 vs 283.4 at 7.5 deg: observed is +%.2f per cent above Newton; Newton is %.2f per cent below observed (one sixth = 16.67)' % (pct(337.2, 283.4), -pct(283.4, 337.2)))
print('(c) 1816: observed 337.18 vs Newton 282.42: +%.2f per cent; Newton below observed by %.2f per cent' % (pct(337.18, 282.42), -pct(282.42, 337.18)))
print('(d) differences theory - observed, metres and per cent of observed:')
for name, th, ob in [('1816 print 345.35 vs 337.18', 345.35, 337.18), ('1816 computed 345.8925 vs 337.18', 345.8925, 337.18),
                     ('1822 337.202 vs 340.9', 337.202, 340.9), ('1822 337.776 (with humidity) vs 340.9', 337.776, 340.9),
                     ('1823 332.9 (C&D) vs 340.4', 332.9, 340.4), ('1823 335.2 (G-L and W, 1 exp.) vs 340.4', 335.2, 340.4),
                     ('1823 337.144 vs 340.889', 337.144, 340.889), ('1823 337.715 (with humidity) vs 340.889', 337.715, 340.889),
                     ('Newton alone 1823 283.4 vs 337.2', 283.4, 337.2)]:
    print('   %-44s %+.3f m  %+.2f per cent' % (name, th - ob, pct(th, ob)))
print('PASS')
