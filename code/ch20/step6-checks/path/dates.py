"""Weekdays of the dates of the path task. Prints PASS last.
Each row: label, date, what the print or the document gives."""
import datetime as dt
rows = [
    ("Clausius 1858, end of the paper (Ann. 105 p. 258, IMG)", dt.date(1858, 8, 14), "Sat"),
    ("Clausius 1857, end of the paper (Ann. 100 p. 380; see ch20-motion.md)", dt.date(1857, 1, 5), "Mon"),
    ("Buijs-Ballot: Annalen 103 No. 2, the 'Februarhefte' (first day of February 1858, only the month is printed)", dt.date(1858, 2, 1), None),
    ("Hoppe: the June number of 1858 (first day of June 1858, only the month is printed)", dt.date(1858, 6, 1), None),
    ("Annalen 105 No. 10: October 1858 by the pattern of 12 numbers a year (first day; the month is not printed)", dt.date(1858, 10, 1), None),
    ("Phil. Mag. ser. 4 vol. 17 p. 81: the February number of 1859 (to be tested in source 3)", dt.date(1859, 2, 1), None),
    ("Joule's reading at Manchester (not used in this task)", dt.date(1848, 10, 3), "Tue"),
]
for label, d, expect in rows:
    wd = d.strftime("%a")
    print(f"{d.isoformat()} {wd}  {label}")
    if expect:
        assert wd == expect, (label, wd, expect)
# difference between the two dates of the exchange (month of B-B vs date of Clausius)
print("days from 1 Feb 1858 to 14 Aug 1858:", (dt.date(1858, 8, 14) - dt.date(1858, 2, 1)).days)
print("PASS")
