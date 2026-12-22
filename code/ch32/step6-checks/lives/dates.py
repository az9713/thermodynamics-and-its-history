"""Offline date and age checks for .ignore/step6/ch32/ch32-lives.md."""
from datetime import date as D
def age(b, d): return d.year - b.year - ((d.month, d.day) < (b.month, b.day))
BORN = {'Rayleigh': D(1842,11,12), 'Ramsay': D(1852,10,2), 'Travers': D(1872,1,24),
        'Soddy': D(1877,9,2), 'Dewar': D(1842,9,20), 'Crookes': D(1832,6,17),
        'Whytlaw-Gray': D(1877,6,14), 'Mendeleev': D(1834,2,8), 'Kelvin': D(1824,6,26)}
EVENTS = [D(1871,2,14), D(1871,3,15), D(1873,6,14), D(1884,5,4), D(1894,4,19), D(1894,4,23),
          D(1894,5,24), D(1894,8,4), D(1894,8,6), D(1894,8,7), D(1894,8,13), D(1894,9,23),
          D(1894,11,15), D(1894,12,4), D(1895,1,26), D(1895,1,31), D(1895,2,25), D(1895,3,14),
          D(1895,4,4), D(1898,5,12), D(1898,6,9), D(1903,7,28), D(1904,11,8), D(1904,12,13),
          D(1916,7,23), D(1919,6,30)]
for d in EVENTS: print(d.isoformat(), d.strftime('%A'))
for n in ('Rayleigh','Ramsay'): print(n, 'on 1895-01-31:', age(BORN[n], D(1895,1,31)))
assert age(BORN['Rayleigh'], D(1895,1,31)) == 52
assert age(BORN['Ramsay'], D(1895,1,31)) == 42
assert age(BORN['Rayleigh'], D(1919,6,30)) == 76
assert age(BORN['Ramsay'], D(1916,7,23)) == 63
assert age(BORN['Travers'], D(1898,6,9)) == 26
assert age(BORN['Soddy'], D(1903,7,28)) == 25
assert D(1894,8,13).strftime('%A') == 'Monday'
# 1895 February had 28 days: Mendeleev's printed "29th of that month" cannot be right.
assert (D(1895,3,1) - D(1895,2,28)).days == 1
print('PASS')
