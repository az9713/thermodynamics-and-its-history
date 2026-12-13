"""Weekdays of the dates that the documents of task `mayer` print or imply (Gregorian)."""
import datetime as d
rows = [
    ("Annalen Bd. 42 Heft 2, 'Ausgegeben am 31ten Mai 1842' (printed p. 240, IMG MDZ bsb10285226)", d.date(1842, 5, 31)),
    ("Publisher's letter, Heidelberg, 10. Mai 1842 (Weyrauch, Mechanik 1893 p. 33-34, OCR)", d.date(1842, 5, 10)),
    ("Mayer to Griesinger, 30 Nov. 1842 (cited by Weyrauch p. 22)", d.date(1842, 11, 30)),
    ("Colding: letter 'af 1ste November 1843' (his own statement of 1851: source 6)", d.date(1843, 11, 1)),
]
import sys
for a in sys.argv[1:]:
    y, m, dd = map(int, a.split("-"))
    rows.append(("argument " + a, d.date(y, m, dd)))
for name, x in rows:
    print(x.isoformat(), x.strftime("%A"), "|", name)
print("PASS")
