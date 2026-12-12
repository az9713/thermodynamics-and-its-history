"""Checks for source 3, 4, 5a of ch09-table.md. Run: python -X utf8 -I recompute_part3.py
FLAG = printed number differs from computed (a finding, not a script failure). Prints PASS last."""
import datetime
from fractions import Fraction as F

def fl(x): return float(x)
# 1. weekdays
for d in [(1803,9,6),(1803,10,21),(1803,12,22),(1804,8,6),(1804,8,26),(1808,1,14),(1808,1,28)]:
    print('weekday', d, datetime.date(*d).strftime('%A'))

# 2. notebook p.248 (6 Sept 1803), R&H print + facsimile (Plate 3)
nb = dict(H=F(1), O=F('5.66'), N=F(4), C=F('4.5'), S=F(17))
comp = {  # composition: the 1808 Plate IV composition for the same name (assumption of this check)
 'water':(F('6.66'),{'H':1,'O':1}), 'ammonia':(F(5),{'H':1,'N':1}),
 'nitrous gas':(F('9.66'),{'N':1,'O':1}), 'nitrous oxide':(F('13.66'),{'N':2,'O':1}),
 'nitric acid':(F('15.32'),{'N':1,'O':2}), 'sulphureous acid':(F('22.66'),{'S':1,'O':1}),
 'sulphuric acid':(F('28.32'),{'S':1,'O':2}), 'carbonic acid':(F('15.8'),{'C':1,'O':2}),
 'oxide of carbone':(F('10.2'),{'C':1,'O':1})}
print('--- notebook p.248 recompute (composition = the one that fits; sulphur acids S+O, S+2O)')
for n,(p,c) in comp.items():
    s = sum(nb[k]*v for k,v in c.items())
    d = p - s
    print('%-18s printed %-6s sum %-8.4f diff %+.4f %s' % (n, float(p), float(s), float(d), 'FLAG' if abs(d) > F('0.005') else ('ok (rounding to 0.05)' if d != 0 else 'ok')))

# 3. 1803 -> 1805 change
n1805 = {'hydrogen':1,'oxygen':5.5,'azot':4.2,'carbone':4.3,'water':6.5,'ammonia':5.2,'nitrous gas':9.3,'nitrous oxide':13.7,'nitric acid':15.2,'sulphur':14.4,'sulphureous acid':19.9,'sulphuric acid':25.4,'carbonic acid':15.3,'gaseous oxide of carbone':9.8}
n1803 = {'hydrogen':1,'oxygen':5.66,'azot':4,'carbone':4.5,'water':6.66,'ammonia':5,'nitrous gas':9.66,'nitrous oxide':13.66,'nitric acid':15.32,'sulphur':17,'sulphureous acid':22.66,'sulphuric acid':28.32,'carbonic acid':15.8,'gaseous oxide of carbone':10.2}
n1808 = {'hydrogen':1,'oxygen':7,'azot':5,'carbone':5,'water':8,'ammonia':6,'nitrous gas':12,'nitrous oxide':17,'nitric acid':19,'sulphur':13,'sulphureous acid':None,'sulphuric acid':34,'carbonic acid':19,'gaseous oxide of carbone':12}
th1804 = {'hydrogen':1,'oxygen':6.5,'azot':5,'carbone':5,'water':7.5,'ammonia':6,'nitrous gas':11.5,'nitrous oxide':16.5,'nitric acid':18,'carbonic acid':18,'gaseous oxide of carbone':11.5}
th1807 = {'hydrogen':1,'oxygen':6,'azot':5,'water':7,'ammonia':6,'nitrous gas':11,'nitrous oxide':16,'nitric acid':17}
print('--- name | 1803 | 1804(Thomson journal, printed 1830) | 1805 | 1807 (Thomson, reprint) | 1810 (Thomson 4th ed. p.444) | 1808')
for k in n1803:
    print('%-26s %-7s %-6s %-6s %-5s %-5s' % (k, n1803[k], th1804.get(k,'-'), n1805[k], th1807.get(k,'-'), n1808[k] if n1808[k] else '-'))
print('--- 1803 -> 1805 difference')
for k in n1803: print('%-26s %+.2f' % (k, n1805[k]-n1803[k]))

# 4. Thomson 1804 journal table: sums (composition from the printed symbols, image of p.290)
o,h,c,a = F('6.5'),F(1),F(5),F(5)
t = [('water',o+h,'7.5'),('nitrous gas',o+a,'11.5'),('olefiant gas',c+h,'6'),('ammonia',a+h,'6'),('carbonic oxide',o+c,'11.5'),
     ('carbonic acid',2*o+c,'18'),('nitrous oxide',2*a+o,'16.5'),('ether (C H C)',2*c+h,'11'),('carburetted hydrogen (H C H)',c+2*h,'7'),
     ('nitric acid',a+2*o,'18'),('oxynitric acid (O N O + O)',a+3*o,'24.5'),('nitrous acid (nitric acid + nitrous gas)',a+2*o+o+a,'29.5'),
     ('alcohol (3C+1O+2H per symbol)',3*c+o+2*h,'23.5')]
print('--- Thomson 1804 journal: oxygen 6.5, H 1, C 5, N 5')
for n,s,p in t: print('%-42s printed %-5s sum %-6s %s' % (n,p,float(s),'FLAG' if F(p)!=s else 'ok'))

# 5. Thomson 1807 (reprint) and 1810 (4th ed. IMG): sums
print('--- Thomson 1807/1810: H1 N5 O6')
for n,s,p in [('water',1+6,7),('nitrous gas',5+6,11),('nitrous oxide',10+6,16),('nitric acid',5+12,17),('ammonia',5+1,6)]:
    print('%-14s printed %-3s sum %-3s %s' % (n,p,s,'FLAG' if p!=s else 'ok'))
print('Thomson 1807 water: 14 1/3 hydrogen : 85 2/3 oxygen -> O/H =', float(F(257,3)/F(43,3)), '(printed: "1 to 6 very nearly")')
print('Thomson 1807 ammonia 80 azote : 20 hydrogen -> N/H =', 80/20, '(printed: "1 to 4")')
print('Thomson 1807 nitrous gas: 4 azote : 5.4 oxygen ; N2O 4+4 : 4.7 ; nitric acid 4 : 4.7+4.7  (printed)')
print('Thomson 1810: nitrous gas 4.41 azote to 6 oxygen; N2O 5.11 ; nitric acid 5.08 ; mean', (4.41+5.11+5.08)/3, '(printed 4.87)')

# 6. Davy 1800 (percent by weight) against Dalton's implied N share, exact fractions
print('--- nitrogen share by weight: Davy 1800 vs Dalton-implied (agent computation, not in either paper)')
davy = {'nitrous gas':(F('44.05')), 'nitrous oxide':(F('63.30')), 'nitric acid':(F('29.50'))}
cmp = {'nitrous gas':(1,1),'nitrous oxide':(2,1),'nitric acid':(1,2)}  # (N atoms, O atoms)
sets = {'1803 (N4,O5.66)':(F(4),F('5.66')),'1805 (N4.2,O5.5)':(F('4.2'),F('5.5')),'1808 (N5,O7)':(F(5),F(7)),'Thomson1807 (N5,O6)':(F(5),F(6))}
for g,(nn,no) in cmp.items():
    row=[]
    for s,(N,O) in sets.items():
        share = 100*nn*N/(nn*N+no*O)
        row.append('%s %.2f (%+.2f)' % (s,float(share),float(share-davy[g])))
    print('%-14s Davy %s | ' % (g,float(davy[g])) + ' | '.join(row))
# Dalton notebook 22 Dec 1803 'theory' lines (R&H print) against N4, O5.5
print('Dalton nb 22 Dec 1803 theory (R&H print): N2O 62/38, NO 42.1/57.9, nitric 26.7/73.3; computed with N=4,O=5.5:')
for g,(nn,no) in cmp.items():
    N,O=F(4),F('5.5'); print('  %-14s %.2f / %.2f' % (g, float(100*nn*N/(nn*N+no*O)), float(100*no*O/(nn*N+no*O))))
print('PASS')
