"""Recompute the numbers of the 1878 edition of Carnot (letter of H. Carnot pp. 69-70; note p. 95).
Printed values were read on the page images of e-rara (doi 10.3931/e-rara-60458), pdf pages 85 and 113.
Run: python -X utf8 -I carnot1878_notes_numbers.py   (last line PASS; FLAG lines are printed differences)"""
from fractions import Fraction as F
import datetime

# Letter p. 69: "1000/2,70 ou a 370 kilogrammetres" (the unit of heat in kg.m)
dyn = F(1000)                       # 1 dynamie = 1 m^3 water raised 1 m = 1000 kg x 1 m
heat_per_dyn = F('2.70')            # note p. 95: 2,70 units of heat destroyed per unit of motive power
unit_heat_kgm = dyn / heat_per_dyn
print('1000/2.70 =', unit_heat_kgm, '=', float(unit_heat_kgm), 'kg.m per unit of heat; printed 370')
assert unit_heat_kgm == F(10000, 27)
if abs(float(unit_heat_kgm) - 370) / 370 > 0.001:
    print('FLAG 370 differs from 1000/2.70 by more than 0.1 per cent')
else:
    print('370 is 1000/2.70 rounded to 3 digits: difference', float(unit_heat_kgm) - 370)

print('other direction: 1 kg.m = 2.70/1000 =', float(heat_per_dyn / 1000), 'unit of heat = 1/%.2f' % float(unit_heat_kgm))
assert heat_per_dyn / 1000 == 1 / unit_heat_kgm

# Note p. 95: 20 x 2,70 / 7000 = 8/1000 "environ", "moins de 1/100"
x = F(20) * F('2.70') / 7000
assert F(20) * F('2.7') / 7000 == x          # the note writes 2,7 in the second line
print('20x2.70/7000 =', x, '=', float(x), '= 1/%.2f' % float(1 / x), '; printed 8/1000 =', float(F(8, 1000)))
print('FLAG printed 8/1000 is %.1f per cent above the exact value' % (100 * float(F(8, 1000) / x - 1)))
assert x < F(1, 100)                          # "moins de 1/100" holds

# Letter p. 69: Mayer 365 (1842) and "425" for Joule (as printed in the letter)
mayer, joule = 365, 425
d_c = abs(float(unit_heat_kgm) - joule)
d_m = abs(mayer - joule)
print('distance to 425: Carnot %.2f, Mayer %d -> Carnot nearer' % (d_c, d_m))
assert d_c < d_m                              # letter: "un peu plus voisine de la verite que celle de Mayer"
modern = 4186.8 / 9.80665                     # kgf.m per kcal_IT (agent's modern value, not a source)
print('modern 4186.8/9.80665 = %.2f; Carnot is %.1f per cent below, Mayer %.1f per cent below'
      % (modern, 100 * (1 - float(unit_heat_kgm) / modern), 100 * (1 - mayer / modern)))
print('425/370.37 = %.4f' % (425 / float(unit_heat_kgm)))

# Agent's check, not in the print: modern relation work = J * Q * dT / T (T = 267, the air coefficient of p. 82)
per_deg = float(unit_heat_kgm) / 267
print('agent check: 370.37/267 = %.4f kg.m per unit of heat per degree of fall; Carnot p. 82 prints 1,395 (1,3933 recomputed); gap %.2f per cent'
      % (per_deg, 100 * (1.395 / per_deg - 1)))
assert abs(1.395 / per_deg - 1) < 0.01

# Date of the receipt at the Academie (Comptes rendus t. 87, seance of 16 Dec 1878)
assert datetime.date(1878, 12, 16).strftime('%A') == 'Monday'
print('16 Dec 1878 is a Monday; the receipt came 16 days after the letter of 30 Nov:', (datetime.date(1878, 12, 16) - datetime.date(1878, 11, 30)).days)

# Date of the letter
d = datetime.date(1878, 11, 30)
print('30 Nov 1878 is a', d.strftime('%A'))
assert d.strftime('%A') == 'Saturday'
# Years: notes lie between 1824 and 1832 (letter p. 68); Mayer 1842; ten to fifteen years earlier
print('gap 1842 - 1832 =', 1842 - 1832, '; 1842 - 1824 =', 1842 - 1824, '(letter says "dix ou quinze ans plus tot")')
print('PASS')
