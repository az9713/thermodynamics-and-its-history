"""Weekdays of the dates used in the Rankine report. Last line PASS."""
import datetime as dt

# (date, what, expected weekday)
D = [
    (dt.date(1853, 12, 5), "Phil. Trans. 144 paper (date in the heading as in ch18-cycle.md, read on Trans RSE / PT front)", "Monday"),
    (dt.date(1854, 1, 19), "Phil. Trans. 144 read to the Royal Society (ch18-cycle.md)", "Thursday"),
    (dt.date(1855, 11, 7), "date given in the task brief (Rankine item); not seen by me on a page", "Wednesday"),
    (dt.date(1859, 9, 22), "Preface of the Manual: 'Glasgow, 22d September 1859' (p. vi, read on image)", "Thursday"),
]
for d, what, exp in D:
    wd = d.strftime("%A")
    print(d.isoformat(), wd, "|", what)
    assert wd == exp, (d, wd, exp)
print("PASS")
