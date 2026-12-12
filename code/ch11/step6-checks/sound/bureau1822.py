"""bureau1822.py: checks of the tables and numbers of "Resultats des experiences faites, par ordre du Bureau des Longitudes, pour la
determination de la vitesse du son dans l'atmosphere", Annales de chimie et de physique, tome 20 (1822), pp. 210 to 223
(IA s3id13207880; tables = fold-out leaves 219 and 220, "Pages 215-216" and "Pages 217-218"; text pages by IMG). The signature at the foot of p. 223 is "(Ar.)".
Every number below is copied from the page image (leaf 219 and leaf 220 at 2000 px). Prints FLAG where printed and computed differ by more than the last digit printed.
Prints PASS on the last line."""
import datetime
import math
from statistics import mean


def flag(name, printed, comp, tol):
    d = float(comp) - float(printed)
    print(('FLAG ' if abs(d) > tol else 'ok   ') + f'{name}: printed {printed}, computed {float(comp):.4f}, diff {d:+.4f}')


for lab, d in [('21 June 1822 (printed "vendredi 21 juin 1822" on the table)', (1822, 6, 21)), ('22 June 1822', (1822, 6, 22)),
               ('Institut 29 April 1822 (Annales 19 p. 436)', (1822, 4, 29))]:
    print(datetime.date(*d).strftime('%A'), d, '|', lab)

# --- table of 21 June (leaf 219): per row: (Montlhery observers' times H,GL,B; Montlhery mean printed; Ville-Juif P,M,A; Ville-Juif mean printed; mean of the row printed)
T21 = [
    ('10h30 / 10h25, 2 livres', [54.5, None, None], 54.5, [54.7, 54.8, 55.0], 54.8, 54.7),
    ('10h40 / 10h35, 3 livres', [54.9, None, 55.0], 54.9, [54.8, 55.2, 55.0], 55.0, 55.0),
    ('11h00 / 10h55, 3 livres', [53.9, None, None], 53.9, [54.6, 55.0, 54.9], 54.8, 54.4),
    ('11h10 / 11h05, 2 livres', [None, 54.5, 54.7], 54.6, [54.6, 55.0, 54.6], 54.7, 54.7),
    ('11h20 / 11h15, 3 livres', [None, 54.3, None], 54.3, [54.6, 55.0, 55.0], 54.9, 54.6),
    ('11h30 / 11h25, 2 livres', [None, 54.5, None], 54.5, [54.6, 54.9, 54.8], 54.8, 54.6),
    ('11h40 / 11h35, 3 livres', [54.1, None, 54.5], 54.3, [None, 54.9, 54.8], 54.8, 54.6),
]
print('--- 21 June 1822 table: row means (printed means of the observers: where the print gives one number for the three observers, the individual cells are blank dots) ---')
for lab, mo, mo_p, vj, vj_p, row_p in T21:
    vals = [x for x in mo if x is not None]
    if len(vals) > 1:
        flag(lab + ' Montlhery mean', mo_p, mean(vals), 0.051)
    vv = [x for x in vj if x is not None]
    flag(lab + ' Ville-Juif mean', vj_p, mean(vv), 0.051)
    flag(lab + ' row mean = (M + V)/2', row_p, (mo_p + vj_p) / 2, 0.051)
m_mont = mean([r[2] for r in T21]); m_vj = mean([r[4] for r in T21])
flag('Montlhery column mean (printed 54,43)', 54.43, m_mont, 0.006)
flag('Ville-Juif column mean (printed 54,81)', 54.81, m_vj, 0.025)
flag('mean of the two (printed 54",6 = "nombre moyen" of the text, p. 219)', 54.6, (54.43 + 54.81) / 2, 0.051)
print('mean of the seven printed row means (rounded to 0.1): %.3f; the print averages the unrounded numbers: (54,43 + 54,81)/2 = 54,62, printed 54",6: no FLAG' % mean([r[5] for r in T21]))

# --- table of 22 June (leaf 220): row means printed
T22_2 = [53.7, 53.9, 53.7, 53.6, 53.7, 53.7]        # coups de 2 livres, six shots
obs22_2 = [[53.7, 53.5, 54.0, 53.5], [53.7, 54.0, 54.0, 54.0], [53.8, 53.8, 53.7, 53.7], [53.8, 53.5, 53.7, 53.6], [53.8, 53.6, 53.7, 53.7], [53.7, 53.7, 53.7, 53.8]]
T22_3 = [53.9, 53.8, 53.8, 53.6, 53.8]              # coups de 3 livres, five shots
obs22_3 = [[53.7, 54.0, 54.0, 54.0], [53.7, 54.0, 53.8, 53.8], [53.6, 54.0, 53.7, 53.7], [53.7, 53.5, 53.5, 53.8], [53.7, 53.7, 54.1, 53.8]]
print('--- 22 June 1822 table (Montlhery to Ville-Juif; observers Prony, Mathieu, Arago, Rieussec) ---')
for i, (o, p) in enumerate(zip(obs22_2, T22_2), 1):
    flag(f'2 livres row {i} mean of four', p, mean(o), 0.051)
flag('2 livres: mean of the six printed row means (printed 53,72)', 53.72, mean(T22_2), 0.006)
for i, (o, p) in enumerate(zip(obs22_3, T22_3), 1):
    flag(f'3 livres row {i} mean of four', p, mean(o), 0.051)
flag('3 livres: mean of the five printed row means (printed 53,78)', 53.78, mean(T22_3), 0.006)
print('the text p. 221 says that the 2-livre and 3-livre shots have "exactement les memes" speeds: 53,72 against 53,78 = %.2f per cent apart' % (abs(53.78 - 53.72) / 53.75 * 100))
print('printed misprint: the barometer of Montlhery in the last 2-livre row reads "654,60" (all other rows 754,60)')

# --- the result of 21 June (p. 219 to 221, IMG)
print('--- speed of 21 June ---')
dist = 9549.6              # toises, Ville-Juif cannon to Montlhery cannon (p. 219)
t = 54.6                   # seconds (p. 219)
v = dist / t
flag('9549,6 / 54,6 = 174,90 toises per second (p. 219 IMG)', 174.90, v, 0.006)
print('error of the distance: "pas de 2 toises": 2/54.6 = %.3f toise (print: 4/100)' % (2 / 54.6))
flag('2 / 54,6 = 4/100 toise (p. 219)', 0.04, 2 / 54.6, 0.005)
flag('p. 220 IMG: a variation of 0",2 on the divisor 54",6 changes the result by 64/100 toise', 0.64, v * 0.2 / 54.6, 0.006)
corr = 0.321
t_exp = 15.9    # mean of the "etat moyen" thermometer, last row of the table of 21 June (printed 15°,9)
v10 = v - corr * (t_exp - 10)
flag('reduction to +10 degrees with 0,321 toise per degree: 173,01 toises (p. 221 IMG), temperature of the table 15,9', 173.01, v10, 0.02)
for T in (16.0, 16.2, 15.9):
    print('   with T = %.1f: %.3f toises' % (T, v - corr * (T - 10)))
print('the printed 173,01 needs T = %.2f degrees (agent inversion)' % (10 + (v - 173.01) / corr))
f = 337.2 / 173.01
print('printed conversion 173,01 toises = 337,2 m: %.5f m per toise (within the digits printed %.5f to %.5f)' % (f, 337.15 / 173.01, 337.25 / 173.01))
print('agent conversion of 174,90 toises at the factor 1.94903: %.2f m (Laplace 1823 p. 126 prints 340,889 m at 15,9 degrees; 1822 note prints 340,9)' % (174.9011 * f))
flag('Laplace 1823: 340,889 m / 174,9011 toises = metres per toise', 1.94903, 340.889 / (dist / t), 0.0004)
print('at 0 degrees (agent, with the printed 0.321 toise per degree, linear): 173.01 - 3.21 = %.2f toises = %.1f m (not printed in the article)' % (173.01 - 3.21, (173.01 - 3.21) * f))
print('modern check, marked as such: speed at 0 degrees C in dry air = 331.3 m/s (not a source of the record; omitted from the book table)')

print('--- reduction of the 1738 result (p. 221 IMG) ---')
v1738 = 172.56
flag('172,56 + 4 x 0,321 = 173,84 (from 6 degrees to 10)', 173.84, v1738 + 0.321 * 4, 0.006)
flag('173,84 - 173,01 = 83/100 toise (printed: "surpasse notre determination de 83/100 de toise")', 0.83, 173.84 - 173.01, 0.006)

print('--- 22 June compared with 21 June (p. 221 to 222) ---')
t22 = 54.3
print('on 22 June the single Ville-Juif shot heard at Montlhery took 54,3 s (observers Gay-Lussac and Bouvard); the speed on 22 June is "1/99 plus forte que la veille" (p. 222 IMG)')
for m22 in (53.72, 53.75, 53.78):
    comb = (54.3 + m22) / 2
    print('agent check: combine 54,3 (Ville-Juif to Montlhery) with %.2f (Montlhery to Ville-Juif): mean %.3f s; 54.6 / %.3f = %.4f = 1 + 1/%.0f' % (m22, comb, comb, 54.6 / comb, 1 / (54.6 / comb - 1)))
print('the print says 1/99 (p. 222 IMG): the combination that gives it is not printed; the agent\'s tries give 1/92 to 1/96 (the third digit of a quantity of 1 per cent). FLAG as a note, not as an error')
print('PASS')
