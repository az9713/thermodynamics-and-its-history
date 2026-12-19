# Weekdays of every date the htheorem report uses. Stdlib only.
import datetime as d
rows = [("10 Oct. 1872 (print: 'Vorgelegt in der Sitzung am 10. October 1872', p. 275)", d.date(1872, 10, 10)),
        ("8 Oct. 1868 (P1 session, Maxwell 1879 p. 713; ch24-early.md)", d.date(1868, 10, 8)),
        ("13 Apr. 1871 (P3 head; ch24-early.md)", d.date(1871, 4, 13)),
        ("11 Dec. 1867 (task file; ch24-early.md)", d.date(1867, 12, 11)),
        ("25 Sept. 1873 (Nature 8 p. 438 page head)", d.date(1873, 9, 25)),
        ("22 Sept. 1873 (ch. 23: Maxwell's discourse)", d.date(1873, 9, 22))]
for n, x in rows:
    print(f"{x.isoformat()}  {x.strftime('%A'):9s}  {n}")
assert d.date(1872, 10, 10).weekday() == 3          # Thursday
assert d.date(1873, 9, 25).weekday() == 3           # Thursday (Nature appears on Thursday)
print("FLAG: ch. 23 gives 22 Sept. 1873 (a Monday) for Maxwell's discourse; the page head of Nature 8 p. 438 prints 'Sept. 25, 1873' (a Thursday, an issue date). Two dates for two events; not decided here")
print("PASS")
