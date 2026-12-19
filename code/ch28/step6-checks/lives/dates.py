"""Gregorian checks of the Chapter 28 LIVES letter, meeting and imprint timeline."""
from datetime import date
from calendar import weekday

# The strings are English so this runs on other locales.
DAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
WITNESSES = """1867-12-11 Wed V6
1870-03-10 Thu V11
1870-05-18 Wed V2
1870-12-06 Tue V1
1871-02-14 Tue V2
1871-03-15 Wed V2
1872-10-19 Sat V14
1873-06-14 Sat V2
1873-08-30 Sat V15
1873-09-05 Fri V15
1873-09-20 Sat V7
1873-10-23 Thu V7
1873-12-01 Mon V7
1874-02-02 Mon V8
1874-02-16 Mon V8
1874-03-02 Mon V8
1874-04-09 Thu V9
1875-03-04 Thu M75a
1875-03-11 Thu M75b
1875-10-29 Fri V4
1875-11-25 Thu V12
1876-01-27 Thu V16
1876-03-09 Thu R07
1876-08-18 Fri V15
1876-08-28 Mon V15
1876-09-07 Thu Jeens
1876-09-17 Sun V3
1876-12-14 Thu B76
1877-01-11 Thu P1
1877-02-08 Thu R07
1877-07-05 Thu R07/P1
1877-07-26 Thu V5
1877-10-11 Thu P7
1878-04-04 Thu P7
1878-05-06 Mon V10
1879-11-05 Wed NDB
1892-10-26 Wed V12
1895-05-30 Thu V17
1895-10-29 Tue V13
1895-12-08 Sun V14"""


def verify():
    dates = []
    for line in WITNESSES.splitlines():
        iso, expected, witness = line.split()
        day = date.fromisoformat(iso)
        assert DAYS[weekday(day.year, day.month, day.day)] == expected, line
        dates.append(day)
        print(day, expected, witness)
    assert dates == sorted(set(dates))
    assert (date(1876, 1, 27) - date(1875, 11, 25)).days == 63
    assert (date(1874, 4, 9) - date(1874, 2, 16)).days == 52
    print(f"PASS {len(dates)} weekdays, chronology, two elapsed intervals")


if __name__ == "__main__":
    verify()
