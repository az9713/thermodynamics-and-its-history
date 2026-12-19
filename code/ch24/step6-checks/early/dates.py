# Weekdays of the dates named in the task. Stdlib only.
import datetime as d
rows = [("8 Oct. 1868 (P1 session, Maxwell 1879 p. 713)", d.date(1868,10,8)),
        ("13 Apr. 1871 (P3 head p. 679)", d.date(1871,4,13)),
        ("10 Oct. 1872", d.date(1872,10,10)),
        ("11 Dec. 1867", d.date(1867,12,11)),
        ("22 Sept. 1873 (task file date for Nature 8 p. 438)", d.date(1873,9,22)),
        ("25 Sept. 1873 (date in the page head of Nature 8 p. 438, IMG)", d.date(1873,9,25))]
for n, x in rows:
    print(f"{x.isoformat()}  {x.strftime('%A'):9s}  {n}")
assert d.date(1873,9,25).weekday() == 3, "Nature appears on Thursday"
if d.date(1873,9,22) != d.date(1873,9,25):
    print("FLAG: task file gives 22 Sept. 1873; the page head of Nature 8 p. 438 prints 'Sept. 25, 1873' (a Thursday). 22 Sept. 1873 is a Monday.")
print("PASS")
