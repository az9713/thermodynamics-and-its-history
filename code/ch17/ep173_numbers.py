"""Episode 17.3: every computed number that ch17/ep173.md prints. ASCII output.
Run: python code/ch17/ep173_numbers.py"""
from datetime import date

checks = []
def show(name, value, target):
    ok = value == target
    checks.append(ok)
    print('%-62s %s  %s' % (name, value, 'ok' if ok else 'FAIL'))

show('days 12 Apr 1850 -> 3 May 1850 (No. 3 -> No. 4 closed)',
     (date(1850, 5, 3) - date(1850, 4, 12)).days, 21)
show('days 15 Jan 1851 (Holtzmann dated) -> 18 Mar 1851 (No. 3 closed)',
     (date(1851, 3, 18) - date(1851, 1, 15)).days, 62)
show('days 18 Mar 1851 -> 6 Jun 1851 (Bd. 82 No. 3 -> Bd. 83 No. 5 closed)',
     (date(1851, 6, 6) - date(1851, 3, 18)).days, 80)
show('days 17 Mar 1851 (Thomson read) -> 18 Mar 1851 (No. 3 closed)',
     (date(1851, 3, 18) - date(1851, 3, 17)).days, 1)
assert all(checks)
print('PASS')
