"""Offline checks for .ignore/step6/ch33/ch33-lives.md: weekdays, ages, ledger numbering."""
import re, sys
from datetime import date as D
R = open('.ignore/step6/ch33/ch33-lives.md', encoding='utf-8').read()
MON = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
bad = []
n = 0
for d, m, y, w in re.findall(r'\b(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (\d{4}) \((Mon|Tue|Wed|Thu|Fri|Sat|Sun)\)', R):
    n += 1
    real = D(int(y), MON[m], int(d)).strftime('%a')
    if real != w:
        bad.append(f'{d} {m} {y}: {w} should be {real}')
born = {'Wien': (D(1864,1,13), D(1928,8,30)), 'Paschen': (D(1865,1,22), D(1947,2,25)),
        'Lummer': (D(1860,7,17), D(1925,7,5)), 'Pringsheim': (D(1859,7,11), D(1917,6,28)),
        'Bartoli': (D(1851,3,19), D(1896,7,18)), 'Kirchhoff': (D(1824,3,12), D(1887,10,17)),
        'Stefan': (D(1835,3,24), D(1893,1,7))}
def age(b, d): return d.year - b.year - ((d.month, d.day) < (b.month, b.day))
for k, (b, d) in born.items():
    print(k, 'age at death', age(b, d))
    assert b < d
# events of a life must lie inside it
for k, ev in [('Wien', D(1928,8,30)), ('Bartoli', D(1884,1,1)), ('Kirchhoff', D(1875,4,22)), ('Stefan', D(1891,1,1))]:
    assert born[k][0] <= ev <= born[k][1], k
ids = [int(x) for x in re.findall(r'^### L33-V(\d\d)', R, re.M)]
if ids != list(range(1, len(ids) + 1)): bad.append(f'ledger ids {ids}')
for block in re.split(r'^### L33-V', R, flags=re.M)[1:]:
    for f in ('claim', 'class', 'source', 'type', 'quote', 'translation', 'edition opened', 'limits'):
        if f'- {f}:' not in block: bad.append(f'{block[:2]} lacks {f}')
assert re.match(r'STATUS: (PARTIAL|COMPLETE)\n', R)
print('dated weekdays checked', n, 'ledger entries', len(ids))
if bad or n < 20:
    print('\n'.join(bad) or 'too few dates'); sys.exit(1)
print('PASS')
