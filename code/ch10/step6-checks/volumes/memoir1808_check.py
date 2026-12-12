"""Check of the numbers of Gay-Lussac 1808 (Arcueil tome 2, pp. 207-234 and tables pp. 252-253).
Inputs are the printed values (page images). Exact fractions. FLAG = printed value differs from computed value; not a failure."""
from fractions import Fraction as F
import datetime

def flag(label, printed, computed, tol):
    d = float(computed) - float(printed)
    tag = 'ok  ' if abs(d) <= tol else 'FLAG'
    print(f'{tag} {label}: printed {float(printed):g}  computed {float(computed):.6f}  diff {d:+.6f}  (tol {tol})')

print('--- weekdays (Gregorian, Python datetime) ---')
for d in [(1808,12,31),(1809,6,7),(1809,3,23),(1809,11,13),(1809,12,11),(1807,11,25),(1809,1,1)]:
    print(d, datetime.date(*d).strftime('%A'))

print('--- densities printed (air = 1), table p.252 ---')
rho = dict(O=F('1.10359'), N=F('0.96913'), H=F('0.07321'), CO2=F('1.5196'), NH3=F('0.59669'),
           HCl=F('1.278'), N2O_Davy=F('1.61414'), NO_dir=F('1.0388'), SO2=F('2.265'), CO_Cruick=F('0.9569'))
O, N, H = rho['O'], rho['N'], rho['H']

print('--- calculated densities (compare printed column "calculees") ---')
flag('N2O  (100 N + 50 O -> 100)   p.252 1,52092', F('1.52092'), (N + O/2)/1, 0.00001)
flag('NO   (100 N + 100 O -> 200)  p.252 1,03636', F('1.03636'), (N + O)/2, 0.00001)
flag('H2O vapour (100 H + 50 O -> 100) p.252 0,625', F('0.625'), (H + O/2)/1, 0.0005)
flag('NH3  (300 H + 100 N -> 200)  p.252 0,59438', F('0.59438'), (3*H + N)/2, 0.00001)
flag('Cl2 oxymur (300 HCl + 100 O -> 200) p.252 2,468', F('2.468'), (3*rho['HCl'] + O)/2, 0.0005)
flag('CO = CO2 - O/2  p.252 0,96782 ; p.219 0,9678', F('0.96782'), rho['CO2'] - O/2, 0.00001)
print('   Cruickshank 0,9569 against 0,96782: relative deviation %.3f %%' % (100*(0.9569-0.96782)/0.96782))
print('   NO direct (Berard) printed 1,038 (p.224) against calculated 1,036: relative %.3f %%' % (100*(1.038-1.03636)/1.03636))
print('   N2O Davy 1,61414 against calculated 1,52092: relative %.3f %%' % (100*(1.61414-1.52092)/1.52092))
print('   NH3 direct 0,59669 (table) or 0,596 (text) against 0,59438: relative %.3f %%' % (100*(0.59669-0.59438)/0.59438))
print('   Oxymur direct 2,470 against 2,468: relative %.3f %%' % (100*(2.470-2.468)/2.468))
print('   vapour Trales 10:14.5 -> %.5f (printed 0,6896); Saussure 10:14 -> %.5f; 10:16 -> %.5f' % (10/14.5, 10/14, 10/16))
print('   implied (density of water / density of air) from p.225: 1488*10/14 = %.2f ; 1700.6*10/16 = %.2f ; 1488/1700.6 = %.5f ; 14/16 = %.5f' % (1488*10/14, 1700.6*10/16, 1488/1700.6, 14/16))
print('   Watt: 1 cubic inch -> 1 cubic foot: 12**3 = %d (printed 1728)' % 12**3)

print('--- sulfurous acid chain pp. 220-222 ---')
S2 = 2*F('2.265') + O
flag('2 x 2,265 + 1,10359 = 5,63359 (p.220)', F('5.63359'), S2, 0.000005)
Oin = S2*F(138, 238)
flag('oxygen in it, 138/238 (p.220: 3,26653)', F('3.26653'), Oin, 0.00001)
flag('minus 1,10359 (p.220: 2,16294)', F('2.16294'), Oin - O, 0.00001)
flag('half (p.220: 1,08147)', F('1.08147'), (Oin - O)/2, 0.00001)
print('   difference from 1,10359: %.5f = %.2f %% (author: "deux centièmes", "un cinquantième" = 2 %%)' % (float(O - (Oin-O)/2), 100*float(O - (Oin-O)/2)/float(O)))
flag('O/S with Kirwan density, no contraction (p.221: 95,02)', F('95.02'), 100*O/(F('2.265') - O), 0.01)
flag('sulfurous O per 100 S if 138*2/3 (p.221: 92,0)', F('92.0'), F(138)*2/3, 0.0001)
flag('density of SO2 with S:O = 100:92 (p.222: 2,30314)', F('2.30314'), O*(1 + F(100, 92)), 0.00001)
flag('phosphorous acid O per 100 P = 114*2/3 (p.223: 76,0)', F('76.0'), F(114)*2/3, 0.0001)
print('   100 O + cinnabar -> 93 SO2 (p.222 note): deviation from 100 = %.1f %% ; precision statement: experiments "pas faites dans des circonstances convenables"' % (100*(93-100)/100))

print('--- composition by weight in the table p.253 recomputed from the densities of p.252 ---')
def pct(a, b): return 100*a/(a+b)
flag('N2O  N %  (100N:50O)  table 63,72', F('63.72'), pct(N, O/2), 0.005)
flag('NO   N %  (100N:100O) table 46,757', F('46.757'), pct(N, O), 0.0005)
flag('HNO3 N %  (100N:200O) table 30,512', F('30.512'), pct(N, 2*O), 0.0005)
flag('nitrous acid gas N % (300 NO + 100 O) table 34,507', F('34.507'), pct(150*N, 250*O), 0.0005)
flag('NH3  N %  (100N:300H) table 81,525', F('81.525'), pct(N, 3*H), 0.0005)
flag('H2O  O %  (100H:50O) table 86,733', F('86.733'), pct(O/2, H), 0.005)
print('       ... for water the table value 86,733 : 13,267 does not follow from the densities of the same table; ratio O:H by weight in table = %.4f ; from densities = %.4f' % (86.733/13.267, float((O/2)/H)))
flag('H2O  O % if hydrogen 100: oxygen 50 and Dalton-quoted 87,4 : not from this memoir', F('87.4'), pct(O/2, H), 5)
flag('CO2  O %  table 72,624', F('72.624'), 100*O/rho['CO2'], 0.0005)
flag('CO   O %  (1 vol CO holds 1/2 vol O) table 57,01', F('57.01'), 100*(O/2)/F('0.96782'), 0.005)
flag('SO3  O %  (100 S:138 O) table 57,984', F('57.984'), 100*F(138, 238), 0.0005)
flag('SO2  O %  (100 S:92 O) table 47,917', F('47.917'), 100*F(92, 192), 0.0005)
flag('oxymuriatic O % (300 HCl at 1,278 uncorrected + 100 O) table 22,35', F('22.35'), 100*O/(3*rho['HCl'] + O), 0.005)
flag('oxymuriatic O % if HCl corrected for 1/4 water (3/4 x 1,278)', F('22.35'), 100*O/(3*F(3,4)*rho['HCl'] + O), 0.005)
flag('ammonium muriate NH3 % (100:100 volumes, HCl x 3/4) table 38,35', F('38.35'), pct(rho['NH3'], F(3,4)*rho['HCl']), 0.01)
flag('ammonium muriate NH3 % with NH3 0,5964 (p.213 implied)', F('38.35'), pct(F('0.5964'), F(3,4)*rho['HCl']), 0.01)
flag('neutral carbonate NH3 % (100:100) table 28,19', F('28.19'), pct(rho['NH3'], rho['CO2']), 0.01)
flag('sous-carbonate NH3 % (100 NH3: 50 CO2) table 43,98', F('43.98'), pct(rho['NH3'], rho['CO2']/2), 0.01)
print('   ratio by weight p.214: 127,3 = 100*CO2/2/NH3 -> %.2f ; 254,6 -> %.2f ; p.213: 160,7 -> %.2f (printed 160,7; 254,6; 127,3)' % (float(100*rho['CO2']/2/rho['NH3']), float(100*rho['CO2']/rho['NH3']), float(100*F(3,4)*rho['HCl']/rho['NH3'])))
print('   sums of printed pairs: 38,35+61,65 = %s ; 43,98+56,02 = %s ; 28,19+71,81 = %s ; 63,30+36,70 = %s ; 44,05+55,95 = %s ; 29,50+70,50 = %s ; 22,92+77,08 = %s' % (
      F('38.35')+F('61.65'), F('43.98')+F('56.02'), F('28.19')+F('71.81'), F('63.30')+F('36.70'), F('44.05')+F('55.95'), F('29.50')+F('70.50'), F('22.92')+F('77.08')))
print('   Berthollet carbonate: 73,34 + 26,66 = %s' % (F('73.34')+F('26.66')))

print('--- Davy weights -> volumes (p.215): densities used by the author are not printed; implied density ratio O/N ---')
for name, (a, b), pv in [('N2O', (F('63.30'), F('36.70')), F('49.5')), ('NO', (F('44.05'), F('55.95')), F('108.9')), ('HNO3', (F('29.50'), F('70.50')), F('204.7'))]:
    v = 100*(b/O)/(a/N)
    implied = (b/a)*100/pv
    print(f'   {name}: with the densities of p.252 O per 100 N = {float(v):.2f} (printed {float(pv):g}); implied O/N density ratio {float(implied):.4f} against {float(O/N):.4f} of p.252')
print('FLAG the densities used for the conversion of p.215 are not printed and are not those of the table p.252 (ratio 1,16-1,17 against 1,1387)')
print('--- oxymuriatic acid p.216-217: 22,92 O : 77,08 acid by weight -> volumes with 1,278 (uncorrected) ---')
v = (F('22.92')/O)/(F('77.08')/rho['HCl'])*300
flag('O per 300 HCl (p.217: 103,2)', F('103.2'), v, 0.1)
v2 = (F('22.92')/O)/(F('77.08')/(F(3,4)*rho['HCl']))*300
print('   with HCl density x 3/4: O per 300 HCl = %.2f (the footnote p.217 says the volume proportion supposes the acid combined with 1/4 of its weight of water)' % float(v2))

print('--- simple-ratio table (printed volumes; ratio b/a; nearest simple ratio; deviation) ---')
cands = [F(1,3), F(1,2), F(2,3), F(1), F(3,2), F(2), F(3)]
rows = [
 ('HCl : NH3 (p.210)', 100, 100, 'p.210: "précisément" ; p.212 "exactement"'),
 ('BF3(fluobor.) : NH3, neutral (p.210-211)', 100, 100, 'p.211: "un volume égal de l\'un et de l\'autre"'),
 ('BF3 : NH3, sous-sel (p.211)', 100, 200, 'p.211: composed of 100 and 200'),
 ('CO2 : NH3, sous-carbonate (p.211)', 100, 200, 'p.211'),
 ('N : H in NH3 (A. Berthollet, p.214)', 100, 300, 'p.214 "d\'après les expériences de M. Amédée Berthollet"'),
 ('SO2 : O in H2SO4 (p.215, his own, tome 1)', 100, 50, 'p.215'),
 ('CO : O -> CO2 (p.215)', 100, 50, 'p.215 (Berthollet p.218: "d\'après M. Berthollet")'),
 ('N : O in N2O, Davy converted (p.215)', 100, F('49.5'), 'p.216 "diffèrent peu"'),
 ('N : O in NO, Davy converted (p.215)', 100, F('108.9'), 'p.216 "s\'écarte un peu"; then "entièrement nulle" by the potassium trial'),
 ('N : O in HNO3, Davy converted (p.215)', 100, F('204.7'), 'p.216 "diffèrent peu"'),
 ('N : O in NO, his potassium trial (p.216)', 100, 100, 'p.216 "exactement 50 de gaz azote" left from 100 NO'),
 ('N : O in HNO3 as admitted (p.216)', 100, 200, 'p.216 "On doit donc admettre"'),
 ('HCl : O in oxymuriatic acid, as converted (p.217)', 300, F('103.2'), 'p.217 "diffère peu de 300 : 100"'),
 ('HCl : O in oxymuriatic acid, as admitted (p.217)', 300, 100, 'p.217'),
 ('H : O in water (p.210)', 200, 100, 'p.210 "rapport exact de 100 de gaz oxigène à 200 de gaz hydrogène"'),
 ('N : H in NH3 (p.226)', 100, 300, 'p.226 "3 parties de gaz hydrogène et de 1 de gaz azote"'),
 ('SO2 : O -> SO3, conjecture (p.221)', 100, 50, 'p.221 "comme cela paroit probable"'),
 ('O : SO2 from cinnabar, direct (p.222 note)', 100, 93, 'p.222 note: "100 parties de ce gaz ne produisent que 93 parties de gaz sulfureux"'),
 ('N : O in N2O by electric spark with H (p.223): H : N2O', 100, F('97.5'), 'p.223: 100 H destroyed, 97,5 N2O, 102 N left'),
 ('PH3 : N2O (p.224)', 100, 250, 'p.224: "il reste exactement 250 parties de gaz azote"'),
]
for name, a, b, note in rows:
    a = F(a); b = F(b)
    r = b/a
    best = min(cands, key=lambda s: abs(float(r/s - 1)))
    dev = 100*float(r/best - 1)
    print(f'{name}: {float(a):g}:{float(b):g}  ratio {float(r):.4f}  nearest {best}  dev {dev:+.2f} %   [{note}]')

print('--- vapour of mercury (p.230) ---')
print('   printed: 100 Hg absorb 4,16 O ; space 8,20 ; double 16,40 ; density 12,01 times that of O ; volume 961 times')
print('   100/8.20 = %.4f ; 100/16.40 = %.4f ; (100/8.20)/(4.16/4.10) = %.4f ; 4.16/1.10359 = %.4f' % (100/8.20, 100/16.40, (100/8.20)/(4.16/4.10), 4.16/1.10359))
print('FLAG mercury: 12,01 and 961 not reproduced from the printed inputs alone by the agent (the units of 8,20 are not defined on p.230)')
print('PASS')
