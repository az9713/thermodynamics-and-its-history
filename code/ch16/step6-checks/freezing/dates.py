"""Weekdays of the dates of the freezing-point task (Gregorian). Prints PASS."""
import datetime as d
D = {
 "James Thomson paper read 2 Jan 1849": d.date(1849, 1, 2),
 "Swan paper (next article) read 19 Mar 1849": d.date(1849, 3, 19),
 "Account appendix 30 Apr 1849": d.date(1849, 4, 30),
 "W. Thomson paper at RSE, sitting 'Monday, January 21, 1850' (Proc. RSE 2 p. 263, IMG)": d.date(1850, 1, 21),
 "Thomson diary 14 Aug 1850": d.date(1850, 8, 14),
 "Thomson 1851 art XV read 17 Mar 1851": d.date(1851, 3, 17),
 "reprint appended note 10 Feb 1881": d.date(1881, 2, 10),
 "reprint appended note 5 Nov 1881": d.date(1881, 11, 5),
}
import sys
extra = sys.argv[1:]
for k, v in D.items():
    print(f"{k}: {v.isoformat()} {v.strftime('%A')}")
for e in extra:
    y, m, dd = map(int, e.split("-"))
    v = d.date(y, m, dd)
    print(e, v.strftime("%A"))
assert d.date(1849, 1, 2).strftime("%A") == "Tuesday"
assert d.date(1849, 3, 19).strftime("%A") == "Monday"
assert d.date(1850, 1, 21).strftime("%A") == "Monday"  # the print says Monday
print("PASS")
