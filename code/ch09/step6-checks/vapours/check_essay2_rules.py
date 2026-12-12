"""Dalton 1802 Essay II (Manchester Memoirs 5 part 2, pp. 550 to 574): the equal-distance rule, the experiments on other liquids,
Section II (vapour in air), and the comparison with Robison/Watt (ch04-steam.md) and Southern's printed formula.
Prints FLAG where a printed number differs from a recomputed number. Last line: PASS.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from dalton_table_data import TABLE as T

flags = 0
def flag(msg):
    global flags
    flags += 1
    print('FLAG', msg)

def tab(t):
    """Dalton's table at a (possibly fractional) temperature by linear interpolation between one-degree rows."""
    t = F(t)
    lo = int(t // 1)
    if t == lo:
        return T[lo]
    return T[lo] + (t - lo) * (T[lo + 1] - T[lo])

print('--- the law of p. 536/564: equal force at equal distance from the boiling point (water boils 212, ether 102, spirit about 175, muriate of lime 230, mercury 660, sulphuric acid 590)')
# p. 536 and 564: at 30 degrees below the boiling point, half the force; at 40 above, double
print('water 182:', float(tab(182)), 'half of 30 is 15; ratio', float(tab(182) / 30))
print('water 252:', float(tab(252)), 'double of 30 is 60; ratio', float(tab(252) / 30))
if abs(tab(182) - 15) > F(5, 10):
    flag('p. 536: half force at 182 -> table gives %s' % float(tab(182)))
if abs(tab(252) - 60) > F(5, 10):
    flag('p. 537: double force at 252 -> table gives %s' % float(tab(252)))
print('force at 60 F:', float(tab(60)), '(p. 537: "nearly equal to 1/2 inch")')
print('force 212/32 =', float(tab(212) / tab(32)), '(p. 551: as 1 : 150 nearly)')
print('free-air ratio 32 to 212 as printed 5:7 =', 7 / 5, '; from p. 572 "1000 parts expand into 1370 or 1380":', 1.370, 1.380)

print('--- ether (pp. 564 to 568)')
# 62 F: mercury stood at 17.00, barometer 29.75 -> force = 29.75 - 17.00 = 12.75 (printed 12.75); aqueous at 172 (212-40)
f_ether_62 = F(2975, 100) - F(1700, 100)
print('ether 62 F: 29.75 - 17.00 =', float(f_ether_62), 'printed 12. 75; table at 172 =', float(T[172]))
if f_ether_62 != F(1275, 100):
    flag('ether 62')
if abs(T[172] - f_ether_62) > F(1, 100):
    flag('ether 62 F vs aqueous 172: %s vs %s' % (float(f_ether_62), float(T[172])))
# 147 F: 35 inches column + 29.75 = 64.75 (printed 64.75); aqueous at 257 = table
f_ether_147 = 35 + F(2975, 100)
print('ether 147 F: 35 + 29.75 =', float(f_ether_147), 'printed 64.75; table at 257 =', float(T[257]), 'diff', float(T[257] - f_ether_147))
if abs(T[257] - f_ether_147) > F(1, 100):
    flag('ether 147 F vs aqueous 257: printed 64.75, table %s (diff %s)' % (float(T[257]), float(T[257] - f_ether_147)))
# 212 F: 8.25 parts of air of force 29.5 condensed into 2.00 -> 29.5 * 8.25 / 2 = 121.6875; printed 121.67; + 16 = 137.67; aqueous 322
f_air = F(295, 10) * F(825, 100) / 2
print('ether 212 F: 29.5 x 8.25 / 2 =', float(f_air), 'printed 121.67; +16 =', float(f_air + 16), 'printed 137.67; table at 322 =', float(T[322]))
if f_air != F(12167, 100):
    flag('p. 567 proportion 2.00 : 29.5 :: 8.25 : x: printed 121.67, computed %s (diff %s)' % (float(f_air), float(f_air - F(12167, 100))))
if f_air + 16 != F(13767, 100):
    flag('p. 567 whole force: printed 137.67, computed %s' % float(f_air + 16))
if T[322] != F(13728, 100):
    flag('table at 322 is %s not 137.28' % float(T[322]))
print('ether at 212 minus table at 322 = %.3f in (%.2f per cent of table)' % (float(f_air + 16 - T[322]), float((f_air + 16 - T[322]) / T[322] * 100)))
print('ether: 212 - 102 = 110 above its boiling point; 212 + 110 =', 212 + 110, ' 147 - 102 = 45, 212 + 45 =', 212 + 45, ' 62 - 102 = -40; 212 - 40 =', 212 - 40)
# ether at the boiling point 102 supports 30 inches; the table at 32..102 vs 142..212
print('ether 32 to 102 against water 142 to 212 (equal distance): "depresses the mercury about 6 inches in the temperature of 32": table at 142 =', float(T[142]))
if abs(T[142] - 6) > F(1, 2):
    flag('ether at 32: about 6 inches; table at 142 = %s' % float(T[142]))

print('--- spirit of wine (p. 568)')
# boiling "nearly 175"; force at 212 found 58 1/2; aqueous at equal distance beyond: 212 + (212-175) = 249
for boil in (175, 179):
    t_eq = 212 + (212 - boil)
    print('spirit, boiling point %d -> equal distance above is %d F; table force there = %.2f; printed 58 1/2; diff %.2f' % (boil, t_eq, float(T[t_eq]), float(F(117, 2) - T[t_eq])))
print('p. 568: "rather exceeds the force of aqueous vapour at an equal distance from the boiling point"')
t_eq = 249
if F(117, 2) <= T[t_eq]:
    flag('spirit: 58.5 does not exceed table at 249 = %s' % float(T[t_eq]))
print('Betancourt "7 to 3 nearly" (p. 563): 7/3 =', float(F(7, 3)))

print('--- liquid ammonia (p. 569): boils near 140; at 60 F the depression 4.3 in; equal-distance rule gives aqueous at 60 + (212-140) = 132')
print('table at 132 =', float(T[132]), ' printed depression 4. 3; difference', float(F(43, 10) - T[132]))

print('--- muriate of lime (p. 569): boils 230; depression .22 at 55, .30 at 65, .40 at 70, .90 at 95; "forces of aqueous vapour 18 degrees below the respective temperatures"')
for t, pr in ((55, F(22, 100)), (65, F(30, 100)), (70, F(40, 100)), (95, F(90, 100))):
    v = T[t - 18]
    print('t=%3d printed %.2f aqueous at %d = %.3f diff %+.3f' % (t, float(pr), t - 18, float(v), float(pr - v)))
    if abs(pr - v) > F(1, 100):
        flag('muriate of lime at %d: printed %s, table at %d = %s' % (t, float(pr), t - 18, float(v)))

print('--- mercury and sulphuric acid (p. 570): boil 660 and 590; "ought to be of the force .1 at 460 and 390"')
t_one = min(t for t in T if t >= 0 and T[t] >= F(1, 10))
print('table: force .1 at', t_one, '(.100 at 13); distance below 212 =', 212 - 13)
print('mercury 660 - 200 =', 660 - 200, '(printed 460); 660 - (212 - 13) =', 660 - (212 - 13))
print('sulphuric acid 590 - 200 =', 590 - 200, '(printed 390); 590 - 199 =', 590 - 199)
# Colonel Roy: .5969 or .5651 less .5117 = .0852 and .0534
print('Roy: .5969 - .5117 =', float(F(5969, 10000) - F(5117, 10000)), '(printed .0852); .5651 - .5117 =', float(F(5651, 10000) - F(5117, 10000)), '(printed .0534)')
if F(5969, 10000) - F(5117, 10000) != F(852, 10000):
    flag('Roy first difference')
if F(5651, 10000) - F(5117, 10000) != F(534, 10000):
    flag('Roy second difference')

print('--- Section II (pp. 571 to 573): the space of the air = p/(p-f)')
def space(p, f):
    return F(p) / (F(p) - F(f))
print('p=30, f=15 ->', space(30, 15), '(printed 2)')
print('203 F: table f =', float(T[203]), ' printed f = 25 -> space', space(30, 25), '(printed 6); with the table value', float(space(30, T[203])))
print('p=60, f=30 ->', space(60, 30), '(printed 2)')
print('ether 70 F: p=30, f=15 -> doubled; ether 70 is 32 below 102: water 212-32 =', 212 - 32, 'table', float(T[180]))
if space(30, 15) != 2 or space(30, 25) != 6 or space(60, 30) != 2:
    flag('p/(p-f) examples')
if abs(space(30, T[203]) - 6) > F(1, 10):
    flag('203 F: space with table force = %s, printed 6' % float(space(30, T[203])))
print('1 + f/(p-f) = p/(p-f): identity checked for p=30, f=15:', 1 + F(15) / (30 - 15) == space(30, 15))

print('FLAGS', flags)
print('PASS')
