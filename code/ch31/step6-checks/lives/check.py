"""Offline check of the lives report of chapter 31: weekdays, ages, ledger numbering."""
import datetime as d, pathlib, re
root = pathlib.Path(__file__).resolve().parents[4]
rep = (root / '.ignore/step6/ch31/ch31-lives.md').read_text(encoding='utf-8')
assert [d.date(1895, 9, n).strftime('%a') for n in (17, 19, 20)] == ['Tue', 'Thu', 'Fri']
age = lambda b, t: t.year - b.year - ((t.month, t.day) < (b.month, b.day))
lub = d.date(1895, 9, 17)
assert age(d.date(1844, 2, 20), lub) == 51   # Boltzmann
assert age(d.date(1858, 4, 23), lub) == 37   # Planck
assert age(d.date(1851, 3, 15), lub) == 44   # Helm
assert age(d.date(1871, 7, 27), d.date(1896, 1, 1)) == 24  # Zermelo
ids = re.findall(r'^### L31-V(\d\d)$', rep, re.M)
assert [int(i) for i in ids] == list(range(1, len(ids) + 1)) and ids
assert rep.splitlines()[0].startswith('STATUS:')
print('PASS', len(ids), 'ledger entries')
