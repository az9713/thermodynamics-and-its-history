"""Episode 17.2: every number that ch17/ep172.md prints and that is not a copy of a
printed value. Output is ASCII only. Run: python code/ch17/ep172_numbers.py"""
from datetime import date

checks = []
def show(name, value, target):
    ok = value == target
    checks.append(ok)
    print('%-60s %s  %s' % (name, value, 'ok' if ok else 'FAIL'))

# days between the two readings (Rankine, Edinburgh; Poggendorff for Clausius, Berlin)
show('days 4 Feb 1850 -> 18 Feb 1850', (date(1850, 2, 18) - date(1850, 2, 4)).days, 14)
# days between the closing dates of No. 3 and No. 4 of Annalen Bd. 79
show('days 12 Apr 1850 -> 3 May 1850', (date(1850, 5, 3) - date(1850, 4, 12)).days, 21)
# age of Clausius (born 2 Jan 1822) on 18 Feb 1850
b, d = date(1822, 1, 2), date(1850, 2, 18)
age = d.year - b.year - ((d.month, d.day) < (b.month, b.day))
show('age of Clausius on 18 Feb 1850 (born 2 Jan 1822)', age, 28)
# 1/a from Clausius p. 378 (same as units.py section 4)
show('1/0.003665 rounded to 2 decimals', round(1/0.003665, 2), 272.85)
assert all(checks)
print('PASS')
