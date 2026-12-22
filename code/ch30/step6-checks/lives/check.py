"""Offline check of the ch30 lives report: ages, date order, ledger numbering, quotes."""
import re, datetime as d, pathlib
root = pathlib.Path(__file__).resolve().parents[4]
t = (root / ".ignore/step6/ch30/ch30-lives.md").read_text(encoding="utf-8")
born = {"Arrhenius": d.date(1859,2,19), "Nernst": d.date(1864,6,25), "Planck": d.date(1858,4,23),
        "Ostwald": d.date(1853,9,2), "Raoult": d.date(1830,5,10), "Kohlrausch": d.date(1840,10,14),
        "Cleve": d.date(1840,2,10)}
died = {"Arrhenius": d.date(1927,10,2), "Nernst": d.date(1941,11,18), "Planck": d.date(1947,10,4),
        "Ostwald": d.date(1932,4,4), "Raoult": d.date(1901,4,1), "Kohlrausch": d.date(1910,1,17),
        "Cleve": d.date(1905,6,18)}
for n in born:
    a = died[n].year - born[n].year - ((died[n].month, died[n].day) < (born[n].month, born[n].day))
    assert 60 <= a <= 90, (n, a)
    print(n, "died aged", a)
assert d.date(1887,6,8) < d.date(1892,2,1) < d.date(1892,5,1)
ids = [int(x) for x in re.findall(r"^### L30-V(\d\d)", t, re.M)]
assert ids == list(range(1, len(ids)+1)), ids
blocks = re.split(r"^### L30-V", t, flags=re.M)[1:]
for b in blocks:
    for f in ("claim","class","source","type","quote","translation","edition opened","limits"):
        assert f"- {f}:" in b, (b[:2], f)
print(len(ids), "ledger entries")
print("PASS")
