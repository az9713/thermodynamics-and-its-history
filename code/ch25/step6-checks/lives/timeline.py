"""Calendar and Royal Society arithmetic for the chapter 25 lives report."""
from datetime import date
from fractions import Fraction
from pathlib import Path
from runpy import run_path

rows = sorted(run_path(str(Path(__file__).with_name('dates.py')))['events'](), key=lambda x:x[0])
assert len(rows)==len(set(rows))
assert all(a[0] <= b[0] for a,b in zip(rows,rows[1:]))
for low,high,heading in [(1862,1886,'Main register'), (1801,1861,'Earlier dates'), (1887,1910,'Evidence written later')]:
    group = [r for r in rows if low<=r[0].year<=high]
    print('###',heading)
    print('\n| NS | Day | OS source | Days since preceding row | Event |')
    print('|---|---|---|---:|---|')
    previous = None
    total = 0
    for ns,w,os,l in group:
        delta = (ns-previous).days if previous else None
        total += delta or 0
        print('|',ns,'|',w,'|',os,'|',delta if previous else '', '|',l,'|')
        previous = ns
    assert total == (group[-1][0]-group[0][0]).days
    print()
assert (date(1869,3,18)-date(1869,3,1)).days == 17
assert (date(1879,9,12)-date(1879,8,19)).days == 24
assert (date(1886,3,1)-date(1886,2,26)).days == 3
f=lambda s:list(map(Fraction,s.split()))
a=f('7 9.4 11 12 14 16 19')
b=f('23 24 27.4 28 31 32 35.5 39')
assert len(a+b)==15 and sorted(set(a+b)) == a+b
assert [y-x for x,y in zip(a,b)] == f('16 14.6 16.4 16 17 16 16.5')
print('PASS')