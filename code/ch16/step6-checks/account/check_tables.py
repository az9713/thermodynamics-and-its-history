"""Checks of Table I and Table II of Thomson 1849 (exact fractions on the printed digits). Prints FLAG for each difference, PASS at the end."""
import os, csv
from fractions import Fraction as F
here = os.path.dirname(os.path.abspath(__file__))
T1 = {int(r['n']): F(r['mu']) for r in csv.DictReader(open(os.path.join(here, 'table1.csv'), encoding='utf8'))}
T2 = {int(r['n']): F(r['value']) for r in csv.DictReader(open(os.path.join(here, 'table2.csv'), encoding='utf8'))}
print('(i) rows: Table I', len(T1), 'Table II', len(T2))
assert len(T1) == 231 and len(T2) == 231
# (ii) monotony
brk = [(n, T1[n], T1[n+1]) for n in range(1, 231) if not T1[n] > T1[n+1]]
print('(ii) monotony of Table I: breaks', brk)
d = {n: T1[n] - T1[n+1] for n in range(1, 231)}
print('     first differences (x1000) min/max', min(d.values())*1000, max(d.values())*1000)
# second differences: flag a jump of more than 3 units of the last digit
for n in range(1, 230):
    dd = d[n] - d[n+1]
    if abs(dd) > F(3, 1000):
        print('FLAG second difference of Table I at row', n, float(dd))
# (iii) Table II vs cumulative sum
cum = F(0)
maxd = F(0); bad = []
for n in range(1, 232):
    cum += T1[n]
    diff = T2[n] - cum
    if abs(diff) > maxd: maxd = abs(diff)
    if abs(diff) > F(1, 1000):
        bad.append((n, float(T2[n]), float(cum), float(diff)))
print('(iii) Table II(n) - cumulative sum of Table I: largest |diff|', float(maxd))
for b in bad: print('FLAG row', b)
# row-to-row increments of Table II against Table I
inc = [(n, float(T2[n]-T2[n-1]), float(T1[n])) for n in range(2, 232) if abs((T2[n]-T2[n-1]) - T1[n]) > F(2, 1000)]
print('     increments of Table II that differ from Table I by more than 0.002:', inc)
print('PASS')
