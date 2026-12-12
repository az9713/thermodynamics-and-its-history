"""cassini1738.py: checks of the numbers of Cassini de Thury, "Sur la propagation du Son", Memoires de l'Academie royale
des sciences, annee 1738 (printed 1740), pp. 128 to 144 (IA histoiredelacad17acad). Inputs as printed (IMG: pp. 128, 134, 135, 141;
OCR: pp. 129 to 133, 136 to 140, 142 to 143). Prints FLAG where printed and computed differ by more than the last digit printed.
Prints PASS on the last line."""
import datetime
import math
from fractions import Fraction as F


def flag(name, printed, comp, tol):
    d = float(comp) - float(printed)
    print(('FLAG ' if abs(d) > tol else 'ok   ') + f'{name}: printed {printed}, computed {float(comp):.4f}, diff {d:+.4f}')


print('--- the days (Gregorian calendar; the year 1738 is printed on p. 128 for the reading, not for each day) ---')
for lab, d in [('reading of the memoir, margin of p. 128 "16 Avril 1738"', (1738, 4, 16)), ('first observation 13 Mars', (1738, 3, 13)),
               ('reciprocal observation 14 Mars', (1738, 3, 14)), ('16 Mars', (1738, 3, 16)), ('19 Mars (wind from the South)', (1738, 3, 19)),
               ('21 Mars (afternoon, 6 h)', (1738, 3, 21)), ('24 Mars (Dammartin)', (1738, 3, 24)), ('25 Mars', (1738, 3, 25))]:
    print(datetime.date(*d).strftime('%A'), d, '|', lab)

print('--- the reciprocal observation of 14 March (p. 133 OCR, p. 134 IMG) ---')
d_obs_mont = 11756          # toises, Observatoire to Mont-lehery, p. 133 and p. 134
t14 = 68                    # 1' 8"
flag('14 Mars: 11756 toises / 68 s = 173 toises per second (p. 133)', 173, F(d_obs_mont, t14), 0.5)
t16 = F(68) + F(1, 4)       # 1' 8" 1/4 (p. 134, IMG)
v16 = F(d_obs_mont) / t16
print('16 Mars: 11756 / 68.25 = %.4f toises = %d toises %.2f pieds (print: 172 toises 1 pied 1/2)' % (float(v16), int(v16), (float(v16) - int(v16)) * 6))
flag('16 Mars in toises 172 + 1.5/6', 172 + 1.5 / 6, v16, 0.01)
t_mm = F(84) + F(1, 2)      # 1' 24" 1/2
flag('Mont-lehery to Montmartre: 14636 / 84.5 = 173 toises (p. 134)', 173, F(14636) / t_mm, 0.5)
print('p. 134: 1\' 25" = 85 s = 170 half-seconds, "differs little from 173": 2 x 85 = %d' % (2 * 85))
mean_arago = (float(F(d_obs_mont, t14)) + float(v16)) / 2
flag('Arago 1822 p. 221: mean of the two reciprocal shots 172.56 toises', 172.56, mean_arago, 0.01)

print('--- the mean and the feet (p. 135, IMG) ---')
flag('173 toises = 1038 pieds de Roy (6 pieds to the toise)', 1038, 173 * 6, 0.5)
flag('du Hamel earlier: 180 toises = 1080 pieds', 1080, 180 * 6, 0.5)
print('ratio 180 : 173 = %.4f (Histoire p. 3: "plus grande dans le rapport de 180 a 173")' % (180 / 173))
flag('Derham 1142 English feet x 811/864 = 1072 Paris feet (the ratio 864 : 811 as printed)', 1072, 1142 * 811 / 864, 0.5)
flag('1142 x 135/144 (Picard ratio 144 : 135) = Paris feet', 1071, 1142 * 135 / 144, 1.0)
flag('1072 - 1038 = 34 pieds (p. 135)', 34, 1072 - 1038, 0.5)
print('Newton 1st edition 968 feet (p. 135) : 968 is the 1687 number found in source 1 (1687 p. 370): agrees')
print('34 pieds over 14636 toises route (84.5 s): extra time = %.2f s (print: "de pres de 3 secondes")' % (34 / 6 * 84.5 / 173))

print('--- pressure, temperature (p. 141, IMG) ---')
print('thermometer "entre le 4 & le 6.me degre au dessus de la congelation": scale not named; 6 degrees Reaumur = 6 x 1.25 = %.2f centigrade' % (6 * 1.25))
print('barometer 27 pouces 11 lignes (16 Mars) and 27 pouces 2 lignes 1/4 (21 Mars): difference = %.2f lignes (print: 8 lignes 3/4)' % ((27 * 12 + 11) - (27 * 12 + 2.25)))
flag('barometer difference 8 lignes 3/4', 8.75, (27 * 12 + 11) - (27 * 12 + 2.25), 0.01)

print('--- conversion to metres: only where a source gives it ---')
print('the 1738 print gives no metre. Arago 1822 p. 221 (IMG) prints 173,01 toises = 337,2 metres: factor %.5f m/toise (printed digits give %.5f to %.5f)' % (
    337.2 / 173.01, 337.15 / 173.01, 337.25 / 173.01))
f = 337.2 / 173.01
print('agent conversion with that factor: 173 toises = %.2f m; 172.56 toises = %.2f m' % (173 * f, 172.56 * f))
print('Laplace 1816 p. 240 prints 337,18 m "observed by the French academicians": 173 x 1.949036 = %.3f (1.949036 m per toise is the agent\'s recollection, not in the record)' % (173 * 1.949036))
print('Laplace 1823 p. 121 prints 337,2 m at 7,5 degrees for 1738: the memoir says 4 to 6 degrees (scale not named); 6 degrees Reaumur = 7.5 centigrade is the agent\'s inference only')
print('PASS')
