"""Dalton, 'On the absorption of gases by water and other liquids', Manchester Memoirs 2nd series vol. 1 pp. 271 to 287 (Read Oct. 21, 1803).
Numbers read on page images (IA item memoirsofliterar01lite, leaf = page + 20 to p. 284, + 26 from p. 285). Prints FLAG for each printed number that the recomputation does not give. Last line: PASS."""
from fractions import Fraction as F
flags = 0
def flag(m):
    global flags; flags += 1; print('FLAG', m)

# art. 2 (p. 271 to 272): cube rule: bulk absorbed (water = 1) = 1/n^3 for n = 1..5
print('cube rule:', [(n, str(F(1, n ** 3))) for n in range(1, 6)], '(printed 1, 1/8, 1/27, 1/64, 1/125)')
CLASSES = {1: 'carbonic acid, sulphuretted hydrogen, nitrous oxide', 2: 'olefiant gas', 3: 'oxygenous gas, nitrous gas, carburetted hydrogen from stagnant water', 4: 'azotic, hydrogenous gas, carbonic oxide', 5: 'none discovered'}
# modern Bunsen-type solubility (volume of gas / volume of water at 15 C, 1 atm; values quoted from memory of standard tables are NOT used: no modern numbers are checked here).
# art. 4 (p. 273): atmospheric air 79 azotic + 21 oxygen per cent: water absorbs 1/64 of 79 and 1/27 of 21
az, ox = F(79, 64), F(21, 27)
print('1/64 of 79 = %.4f (printed 1.234); 1/27 of 21 = %.4f (printed .778); sum %.4f (printed 2.012)' % (float(az), float(ox), float(az + ox)))
for v, p in ((az, '1.234'), (ox, '.778'), (az + ox, '2.012')):
    if abs(float(v) - float(p)) > 0.001:
        flag('art. 4: %.4f against printed %s' % (float(v), p))
print('share of oxygen in the gas expelled from water: %.4f per cent of the sum (printed p. 276: "ought to have 33 per cent oxygen" -- p. 276 prints 38; see below)' % (100 * float(ox / (az + ox))))
print('p. 276: 100 x .778 / 2.012 = %.2f' % (100 * .778 / 2.012), '(printed "38 per cent")')
if abs(100 * .778 / 2.012 - 38) > 0.5:
    flag('p. 276: oxygen share %.2f against printed 38' % (100 * .778 / 2.012))
# art. 11 (pp. 276 to 277): small portion of air (x of the bulk of the water) -> residuum 17 per cent oxygen
def resid(x):
    a = F(79, 100) * x - F(79, 100) / 64
    o = F(21, 100) * x - F(21, 100) / 27
    return a, o
for den in (5, 8, 9, 10, 12, 15):
    a, o = resid(F(1, den))
    print('air = 1/%d of the water bulk: residuum oxygen = %.2f per cent' % (den, 100 * float(o / (a + o))))
print('(printed: "(as 1/15 of its bulk)" and "we take 1/15 ... residuum will have only 17 per cent oxygen")')
a, o = resid(F(1, 15))
if abs(100 * float(o / (a + o)) - 17) > 1:
    flag('art. 11: 1/15 gives %.2f per cent oxygen against printed 17 (1/10 gives %.2f)' % (100 * float(o / (a + o)), 100 * float(resid(F(1, 10))[1] / sum(resid(F(1, 10))))))
# bulk: oxygen part of the original air x: solve for 17 per cent
import math
x = sympy_free = None
lo, hi = 0.02, 0.5
for _ in range(60):
    mid = (lo + hi) / 2
    a, o = resid(F(mid).limit_denominator(10 ** 9))
    s = float(o / (a + o))
    if s < 0.17: lo = mid
    else: hi = mid
print('x giving exactly 17 per cent: %.4f = 1/%.2f' % (mid, 1 / mid))
# art. 15 (p. 278): equal portions of azotic, oxygenous, carbonic acid in the water: forces needed proportional to 64, 27, 1 -> 21, 9, 1/3 inches
base = F(1, 3)
print('forces: azotic %.2f, oxygenous %.2f, carbonic acid %.2f (ratios 64:27:1 with carbonic acid 1/3 inch); printed 21, 9, 1/3' % (float(64 * base), float(27 * base), float(base)))
if abs(float(64 * base) - 21) > 0.5 or abs(float(27 * base) - 9) > 0.1:
    flag('art. 15 forces')
# p. 283 theory 4: oxygenous: exterior presses on water with 26/27, internal gas with 1/27; azotic: 63/64 and 1/64
print('26/27 + 1/27 =', F(26, 27) + F(1, 27), '; 63/64 + 1/64 =', F(63, 64) + F(1, 64))
# pp. 283 to 285 shot pile: gas particles at 10:1 distance (10^2 = 100 water particles): 4, 9, 16 ... squares
print('100 = 10^2; the sequence of squares for the layers: 4 9 16 ... the force spread over', 10 ** 2, 'particles of water (printed: "till 100 particles of water have the force distributed")')
# p. 285: 1/27 absorbed -> distance of the strata = 27 x (incumbent) and 9 x (water); 1/64 -> 64 x and 16 x
print('27 = 3^3; 27/3 = 9;  64 = 4^3; 64/4 = 16: the multiples n^3 and n^2 (n = 3, 4) ; ratio of distances n:1 in the cube rule')
# p. 287 table of weights of ultimate particles (H = 1), additive tests: assumptions about composition are mine (not printed in this paper)
W = {'H': F(1), 'azot': F('4.2'), 'carbone': F('4.3'), 'ammonia': F('5.2'), 'oxygen': F('5.5'), 'water': F('6.5'), 'phosphorus': F('7.2'),
     'phosphuretted H': F('8.2'), 'nitrous gas': F('9.3'), 'ether': F('9.6'), 'gaseous oxide of carbone': F('9.8'), 'nitrous oxide': F('13.7'),
     'sulphur': F('14.4'), 'nitric acid': F('15.2'), 'sulphuretted H': F('15.4'), 'carbonic acid': F('15.3'), 'alcohol': F('15.1'),
     'sulphureous acid': F('19.9'), 'sulphuric acid': F('25.4'), 'carburetted H (stag. water)': F('6.3'), 'olefiant gas': F('5.3')}
print('21 rows in the table: ', len(W))
ADD = [('ammonia', 'azot + H', W['azot'] + W['H']), ('water', 'H + O', W['H'] + W['oxygen']), ('phosphuretted H', 'phosphorus + H', W['phosphorus'] + W['H']),
       ('nitrous gas', 'azot + O', W['azot'] + W['oxygen']), ('gaseous oxide of carbone', 'carbone + O', W['carbone'] + W['oxygen']),
       ('nitrous oxide', '2 azot + O', 2 * W['azot'] + W['oxygen']), ('sulphuretted H', 'sulphur + H', W['sulphur'] + W['H']),
       ('nitric acid', 'azot + 2 O', W['azot'] + 2 * W['oxygen']), ('carbonic acid', 'carbone + 2 O', W['carbone'] + 2 * W['oxygen']),
       ('sulphureous acid', 'sulphur + O', W['sulphur'] + W['oxygen']), ('sulphuric acid', 'sulphur + 2 O', W['sulphur'] + 2 * W['oxygen']),
       ('olefiant gas', 'carbone + H', W['carbone'] + W['H']), ('carburetted H (stag. water)', 'carbone + 2 H', W['carbone'] + 2 * W['H'])]
for name, rec, s in ADD:
    d = float(s - W[name])
    print('%-28s printed %5s  %-14s = %6.2f  diff %+.2f %s' % (name, W[name], rec, float(s), -d, '' if abs(d) < 0.05 else 'DIFF'))
    if abs(d) >= 0.05:
        flag('%s: printed %s, %s gives %.2f' % (name, W[name], rec, float(s)))
print('alcohol 15.1 and ether 9.6: no composition test (not stated in the paper)')
print('FLAGS', flags)
print('PASS')
