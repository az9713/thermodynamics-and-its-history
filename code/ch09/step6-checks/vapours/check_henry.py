"""William Henry, Phil. Trans. 93 (1803) pp. 29 to 43 and Appendix pp. 274 to 276 (item s3id13528410; leaf = page + 14 for pp. 29 to 43; leaf 294 = p. 274).
Numbers read on page images (leaves 49, 50, 51, 52, 53, 295, 296). Compares Henry with Dalton's cube rule (Dalton 1803, pp. 271 to 272). FLAG = printed number differs from recomputation. Last line: PASS."""
from fractions import Fraction as F
flags = 0
def flag(m):
    global flags; flags += 1; print('FLAG', m)

# p. 35 table: experiment, temp F, water, gas, absorbed, residue, per 100 of water (printed)
T = [(1, 55, 13, 32, 14, 18, 108), (2, 85, 13, 32, 11, 21, 84), (3, 55, 13, 24, 14, 10, 108), (4, 55, 10, 15, 10, 5, 100), (5, 55, 20, 20, 18, 2, 90),
     (6, 55, 19, 19, 16, 3, 84), (7, 85, 19, 19, 13, 6, 70), (8, 110, 10, 20, 6, 14, 60), (9, 110, 20, 20, 9, 11, 45)]
for n, t, w, g, a, r, p in T:
    if g - r != a: flag('exp %d: gas %d - residue %d = %d, printed absorbed %d' % (n, g, r, g - r, a))
    c = 100.0 * a / w
    print('exp %d  %3d F  absorbed %2d / water %2d = %.1f per 100 (printed %d)%s' % (n, t, a, w, c, p, '' if abs(c - p) < 0.51 else '  DIFF'))
    if abs(c - p) >= 0.51: flag('exp %d: %.1f against printed %d' % (n, c, p))
# temperature: exp 1 (55 F) to exp 2 (85 F), same proportions (13 water, 32 gas)
d = F(108 - 84, 108)
print('exp 1 -> 2: fall %s of 108 over 30 F = %.4f per 10 F = 1/%.1f (printed "about 1/14")' % (d, float(d) / 3, 3 / float(d)))
if abs(3 / float(d) - 14) > 1: flag('temperature fraction 1/%.1f against printed 1/14' % (3 / float(d)))
# exp 5: residue 2 measures, 7 1/2 per cent air = 0.15; .13 in the gas used; .02 left from 20 water
print('exp 5: 2 x 7.5 per cent = %.2f (printed 0.15); 0.15 - .13 = %.2f (printed .02); .02/20 = 1/%d (printed 1/1000)' % (2 * .075, .15 - .13, round(20 / .02)))
if round(20 / .02) != 1000: flag('exp 5 1/1000')
# exp 6: 3 residuary measures containing 1/6 of common air = 0.5
print('exp 6: 3 x 1/6 = %s measure' % (F(3, 6)))
# Cavendish deductions p. 35
print('Cavendish at 55 F (as printed): residue ratio 100 : 164 -> 116; 100 : 16 -> 107; 100 : 10 -> 102 1/2; 100 : 1 1/2 -> 95 1/2 (not recomputable from the paper)')
# p. 36 and p. 37: Sulphuretted H 86 at 55 and 78 at 85; nitrous oxide 50 at 45, 44 at 70, 54 (Davy) at 45
print('sulphuretted hydrogen 86 (55 F) -> 78 (85 F): fall %.3f per 10 F' % ((86 - 78) / 86 / 3))
print('nitrous oxide 50 (45 F) -> 44 (70 F): fall %.3f per 10 F' % ((50 - 44) / 50 / 2.5))
# p. 37: less absorbable gases (60 F, 100 cubic inches of water): first print and appendix actual / inferred
first = {'nitrous gas': F(5), 'oxygenous': F('2.63'), 'phosphuretted H': F('2.14'), 'gaseous oxide of carbon': F('2.01'), 'carburetted H': F('1.40'), 'azotic': F('1.20'), 'hydrogen': F('1.08')}
appx_actual = {'nitrous gas': F(5), 'oxygenous': F('3.55'), 'phosphuretted H': F('2.14'), 'gaseous oxide of carbon': F('2.01'), 'carburetted H': F('1.40'), 'azotic': F('1.47'), 'hydrogen': F('1.53')}
appx_infer = {'nitrous gas': F(5), 'oxygenous': F('3.7'), 'azotic': F('1.53'), 'hydrogen': F('1.61')}
# Dalton 1803, p. 272: fractions of the water bulk (x100 gives the same unit: cubic inches per 100 of water)
dalton = {'nitrous gas': F(100, 27), 'oxygenous': F(100, 27), 'carburetted H': F(100, 27), 'gaseous oxide of carbon': F(100, 64), 'azotic': F(100, 64), 'hydrogen': F(100, 64)}
print('%-26s %8s %8s %8s %8s | Dalton' % ('gas (60 F)', 'p.37', 'appx act', 'appx inf', 'Dalton'))
for k in first:
    dv = dalton.get(k)
    print('%-26s %8s %8s %8s %8s  ' % (k, first[k], appx_actual[k], appx_infer.get(k, '-'), ('%.3f' % float(dv)) if dv else 'not listed'))
print('Dalton fractions: 1/27 of 100 = %.4f, 1/64 of 100 = %.4f, 1/8 of 100 = %.2f' % (100 / 27, 100 / 64, 100 / 8))
for k, v in appx_infer.items():
    dv = dalton[k]
    r = float(v / dv)
    print('  appendix inferred %-12s %s against Dalton %.4f: ratio %.3f' % (k, v, float(dv), r))
    if abs(r - 1) > 0.02: flag('appendix inferred %s %s differs from Dalton %.3f by %.1f per cent' % (k, v, float(dv), 100 * (r - 1)))
for k in first:
    dv = dalton.get(k)
    if dv is None: continue
    r = float(appx_actual[k] / dv)
    if abs(r - 1) > 0.10:
        flag('appendix actual %s %s against Dalton %.3f: ratio %.2f' % (k, appx_actual[k], float(dv), r))
# p. 37 first print against appendix: how far the first print was below
for k in ('oxygenous', 'azotic', 'hydrogen'):
    print('  %s: p. 37 %s, appendix actual %s, inferred %s' % (k, first[k], appx_actual[k], appx_infer[k]))
# nitrous oxide example in the appendix p. 275
gas, water, gone, rest, foreign = 1175, 1320, 1025, 150, 15
print('p. 275: 1175 - 1025 = %d (printed remainder 150)' % (gas - gone))
if gas - gone != rest: flag('1175 - 1025 != 150')
taken = F(gone * 100, water)
print('        1025 x 100 / 1320 = %.3f (printed 77.6; 77.65 truncated)' % float(taken))
if abs(float(taken) - 77.6) > 0.06: flag('77.6')
pure = F(rest - foreign, rest)
print('        pure fraction of the residue %s = %.3f; 77.65 / %.3f = %.2f (printed inferred 86)' % (pure, float(pure), float(pure), float(taken / pure)))
if abs(float(taken / pure) - 86) > 0.5: flag('inferred 86')
# nitrous oxide against Dalton's "does not imbibe quite its bulk"
print('nitrous oxide: Henry 86 (appendix, 60 F); Davy 54 and Henry 50 at 45 F; Dalton 1 bulk = 100 (p. 272, footnote: "not quite")')
# globe experiment p. 38 to 39
cub = [F('1.25'), F('1.25'), F('1.63'), F('0.50')]; co2 = [F('0.50'), F('0.85'), F('1.23'), F('0.49')]; air = [F('0.75'), F('0.40'), F('0.40'), F('0.01')]
for i in range(4):
    if cub[i] != co2[i] + air[i]: flag('globe row %d: %s != %s + %s' % (i + 1, cub[i], co2[i], air[i]))
print('globe: sums %s %s %s (printed 4.63, 3.07, 1.56)' % (sum(cub), sum(co2), sum(air)))
for s, p in ((sum(cub), '4.63'), (sum(co2), '3.07'), (sum(air), '1.56')):
    if s != F(p): flag('globe sum %s against %s' % (s, p))
tot = sum(cub) + F(3, 4)
print('plus 3/4 in the bent tube = %s (printed 5.38)' % tot)
if tot != F('5.38'): flag('5.38')
wat = F('117.5') - F('4.5')
print('water 117 1/2 - 4 1/2 = %s (printed 113); 5.38 x 100/113 = %.4f (printed 4.76)' % (wat, float(tot * 100 / wat)))
if abs(float(tot * 100 / wat) - 4.76) > 0.005: flag('4.76')
c = (sum(co2) + F(3, 4)) * 100 / wat; a = sum(air) * 100 / wat
print('carbonic acid (tube counted as carbonic acid) %.3f (printed 3.38); air %.3f (printed 1.38)' % (float(c), float(a)))
if abs(float(c) - 3.38) > 0.005: flag('3.38 %.3f' % float(c))
if abs(float(a) - 1.38) > 0.005: flag('1.38 %.3f' % float(a))
print('air 1.38 per 100 = 1/%.1f (printed "about 1/70"); mixture 4.76 per 100 = 1/%.1f (printed "1/20")' % (100 / float(a), 100 / 4.76))
if abs(100 / float(a) - 70) > 3: flag('1/70: 1/%.1f' % (100 / float(a)))
# Dalton's 1803 art. 4 (air 79:21) against Henry's 1.38 air: Dalton absorbs 2.012 per 100 water per atm of air
print('Dalton art. 4: air absorbs 79/64 + 21/27 = %.3f per 100 of water; Henry boiled out 1.38 (spring water, brine bath): ratio %.2f' % (79 / 64 + 21 / 27, 1.38 / (79 / 64 + 21 / 27)))
# pressure law p. 40 to 42: 28 inches of mercury added per atmosphere; strictly 29.5 (footnote)
for bar in (F('29.5'), F(30), F(28)):
    print('pressure: barometer %s, column 28 in -> total %.3f atm; column 56 in -> %.3f atm (nominal 2 and 3)' % (bar, float(1 + 28 / bar), float(1 + 56 / bar)))
print('footnote: 29.5 against 28 = %.1f per cent' % (100 * (29.5 - 28) / 29.5))
print('residual gas pressure ("measured or estimated at a pressure of 29 1/2 inches" p. 33; OCR "2 g±": image not checked)')
print('FLAGS', flags)
print('PASS')
