"""Dalton 1805, 'Experimental Enquiry into the proportion of the several gases ... constituting the atmosphere', Manchester Memoirs 2nd series vol. 1, pp. 244 to 258.
Numbers read on page images (IA item memoirsofliterar01lite; leaf = page + 20 at pp. 250 to 258). Prints FLAG where a printed number differs from the recomputed one. Last line: PASS.
"""
import math
from fractions import Fraction as F
flags = 0
def flag(m):
    global flags; flags += 1; print('FLAG', m)

# p. 250 and 251: nitrous gas. 100 air + 36 nitrous gas -> 79 or 80 measures; 7/19 of the loss is oxygen
for res in (79, 80):
    loss = 100 + 36 - res
    print('100 air + 36 NO -> %d: loss %d; oxygen share if oxygen = 21: %s = %.4f; 7/19 = %.4f' % (res, loss, F(21, loss), 21 / loss, 7 / 19))
if abs(21 / (100 + 36 - 79) - 7 / 19) > 1e-9:
    flag('7/19 does not follow from 36 nitrous gas and residue 79')
print('72 NO with 100 air: loss', 100 + 72 - 79.5, '; oxygen share', 21 / (100 + 72 - 79.5), '(2 of NO per 1 of O: 21 x 2 = 42 NO; 72 - 42 = 30 NO excess, not stated by Dalton)')
print('nitrous gas per air: 36 per cent (1 of NO to 1 of O, for 21 of O: 21 x 1.71) ; 72 per cent = 2 x 36')
# p. 251: hydrogen 185 per 100 oxygen; 100 air + 60 H -> 100; 21 oxygen take 39 hydrogen
print('185 H per 100 O x 21 =', 1.85 * 21, '(printed: 21 oxygen take 39 hydrogen); 60 - 39 = 21 left over of hydrogen?', 100 + 60 - 100, 'lost =', 60, '= 21 O + 39 H')
if abs(1.85 * 21 - 39) > 0.5:
    flag('185 x 21 / 100 = %.2f against printed 39' % (1.85 * 21))
print('Monge 196 x .21 = %.2f ; Davy 192 x .21 = %.2f' % (1.96 * 21, 1.92 * 21))
# p. 255 footnote: 100 O need 185 H ; 89 O would need 11 H? (printed 11) whereas 85 require 15 (print: '85 require 15' read on image; OCR had '65')
# footnote p. 255: 100 O by measure need 185 H by measure; weights = measure x specific gravity (1.127 and .077)
wO, wH = 100 * 1.127, 185 * 0.077
print('footnote p. 255: weights O %.2f, H %.2f; per 100 parts by weight: O %.1f, H %.1f (printed 89 and 11; Lavoisier 85 and 15)' % (wO, wH, 100 * wO / (wO + wH), 100 * wH / (wO + wH)))
if abs(100 * wH / (wO + wH) - 11) > 0.5:
    flag('footnote p. 255: hydrogen share %.2f against printed 11' % (100 * wH / (wO + wH)))
# hydrogen weight needed for the sg to be consistent with 15 in 100 of water: H/O weight = 15/85 -> sg_H = (15/85) x 1.127 x 100 / 185
print('sg of hydrogen that gives 85:15 with 185 measures: %.4f (Dalton: .077; "ought to be about 1/10 of air" = .100)' % (15 / 85 * 1.127 * 100 / 185))
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# p. 252: De Saussure 1/54 of the pressure at 64 F; Dalton table at 64: force .597 ... compare
from dalton_table_data import TABLE as T
print('table at 64 F:', float(T[64]), ' x 54 = %.2f inches; 1/54 of 29.5 = %.3f; 1/54 of 30 = %.3f' % (float(T[64]) * 54, 29.5 / 54, 30 / 54))
# p. 253: 55 F force .443 in. = nearly 1/70 of the whole atmosphere
print('table at 55 F:', float(T[55]), '; 30/.443 = %.1f ; 29.5/.443 = %.1f (printed "nearly 1/70")' % (30 / float(T[55]), 29.5 / float(T[55])))
if not (66 <= 30 / float(T[55]) <= 70):
    flag('30/.443 is not between 66 and 70')
# p. 254: lime water; 102,400 grains of air; 70 grain measures of carbonic acid -> 1/1460 of the whole
print('102400 / 70 = %.1f (printed 1/1460 and ratio 1:1460)' % (102400 / 70))
if abs(102400 / 70 - 1460) > 5:
    flag('102400/70 = %.1f against 1460' % (102400 / 70))
print('weight ratio: 1/1460 x 1.5 = 1/%.0f (printed "nearly 1/1000")' % (1460 / 1.5))
# p. 255 specific gravities and the 21:79 test
sg = {'air': F(1000, 1000), 'azotic': F(966, 1000), 'oxygenous': F(1127, 1000), 'carbonic': F(1500, 1000), 'aqueous': F(700, 1000), 'hydrogen': F(77, 1000)}
mix = F(21, 100) * sg['oxygenous'] + F(79, 100) * sg['azotic']
print('0.21 x 1.127 + 0.79 x .966 = %.5f (printed "exactly the same specific gravity as the atmosphere")' % float(mix))
if abs(float(mix) - 1) > 0.001:
    flag('mixture 21/79 gives %.5f' % float(mix))
print('hydrogen: 1/10 part of the weight of air printed (p. 255 footnote); table .077 = 1/%.1f' % (1 / .077))
# p. 256 Table I (inches of mercury) and Table II (per cent by weight)
force = {'azotic': F('23.36'), 'oxygenous': F('6.18'), 'aqueous': F('.44'), 'carbonic': F('.02')}
print('Table I total', float(sum(force.values())), '(printed 30.00)')
if sum(force.values()) != 30:
    flag('Table I does not total 30.00')
w = {k: force[k] * sg[k] for k in force}
tot = sum(w.values())
printed2 = {'azotic': F('75.55'), 'oxygenous': F('23.32'), 'aqueous': F('1.03'), 'carbonic': F('.10')}
for k in force:
    pc = 100 * w[k] / tot
    print('%-10s force %6s x sg %s = %.4f -> %.3f per cent (printed %s)' % (k, force[k], float(sg[k]), float(w[k]), float(pc), printed2[k]))
    if abs(float(pc) - float(printed2[k])) > 0.02:
        flag('Table II %s: computed %.3f printed %s' % (k, float(pc), printed2[k]))
print('Table II total', float(sum(printed2.values())), '(printed 100.00)')
print('oxygen by volume 21 per cent; force 21/100 x 30 = %.2f; printed 6.18 = %.2f per cent of 30; the aqueous vapour is taken from the total (.44 of 30)' % (0.21 * 30, 6.18 / 30 * 100))
print('dry air 29.56: oxygen 6.18/29.56 = %.4f ; 21 per cent of 29.56 = %.3f' % (6.18 / 29.56, 0.21 * 29.56))
# p. 258: at Mount Blanc the ratio O:N would be nearly 20:80 (assumption: scale height of air 5.2 miles, 3 miles high: stated here, not by Dalton)
for H in (5.0, 5.2, 5.5):
    r = (21 / 79) * math.exp(-(1.127 - .966) * 3 / H)
    print('scale height %.1f mi: O:N at 3 miles = %.4f -> oxygen %.2f of 100 by volume' % (H, r, 100 * r / (1 + r)))
print('sg ratio 1.127/.966 =', round(1.127 / .966, 4), ' 7/6 =', round(7 / 6, 4))
print('FLAGS', flags)
print('PASS')
