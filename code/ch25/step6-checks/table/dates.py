"""ch25 S6b task "table": OS (Julian), NS (Gregorian) and weekday of each date used.
In the 19th century the Julian calendar runs 12 days behind the Gregorian (1800-1900).
Weekday is computed from the Gregorian (NS) date with datetime.
Run: python -X utf8 -I dates.py
"""
from datetime import date, timedelta

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

def os_to_ns(y, m, d):
    # 1800-03-01 OS .. 1900-02-28 OS: +12 days (Julian date -> Gregorian date)
    # check the range by computing the proleptic offset directly
    # Julian-to-Gregorian offset for the given Julian date:
    a = (14 - m) // 12
    yy = y + 4800 - a
    mm = m + 12 * a - 3
    jdn = d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083  # Julian calendar JDN
    return date.fromordinal(jdn - 1721425)  # JDN -> proleptic Gregorian ordinal

def show(label, y, m, d, cal):
    if cal == "OS":
        ns = os_to_ns(y, m, d)
        print(f"{label}: printed {d}.{m}.{y} {cal} -> NS {ns.isoformat()} {DAYS[ns.weekday()]} (offset {(ns - date(y, m, d)).days} days)")
        return ns
    ns = date(y, m, d)
    print(f"{label}: printed {d}.{m}.{y} {cal} -> NS {ns.isoformat()} {DAYS[ns.weekday()]}")
    return ns

# 1869: offset 12 days
r = {}
r["sheet_ms"] = show("manuscript/sheet date (17 Feb 1869 OS; prlib.ru, nplus1: SEC)", 1869, 2, 17, "OS")
r["minutes"] = show("Society meeting (Minutes p. 35: '6-го марта 1869 г.', no calendar tag)", 1869, 3, 6, "OS")
r["footnote"] = show("Mendeleev footnote p. 76 ('5 Апрѣля 1869 года')", 1869, 4, 5, "OS")
r["bill"] = show("printing bill No. 530 (Druzhinin: '28 марта 1869 г.', SEC)", 1869, 3, 28, "OS")
r["print_may"] = show("Druzhinin: paper published not later than 8 May", 1869, 5, 8, "OS")
r["congress"] = show("Moscow congress paper (Girolami and Mainz: 23 Aug 1869 OS, SEC)", 1869, 8, 23, "OS")
r["birth"] = show("birth (27 Jan 1834 OS)", 1834, 1, 27, "OS")
r["hand_in"] = show("Menshutkin: 10 Feb 1869 permission for the journal (minutes p. 35)", 1869, 2, 10, "OS")
r["jan9"] = show("minutes p. 35: Society meeting of 9 January (contract with printer)", 1869, 1, 9, "OS")
r["farad"] = show("Faraday Lecture (JCS 55 p. 634: 'Tuesday, June 4th, 1889')", 1889, 6, 4, "NS")

# Mendeleev's "Список" (1899, R): "1 марта 1869 г. был послан многим ученым" -- no calendar tag in the text.
r["mar1_os"] = show("reading A: '1 марта 1869' as OS", 1869, 3, 1, "OS")
r["mar1_ns"] = show("reading B: '1 марта 1869' as NS (= 17 Feb OS)", 1869, 3, 1, "NS")
assert r["mar1_os"] == date(1869, 3, 13) and r["mar1_ns"] == r["sheet_ms"]
print("FLAG: Druzhinin (SEC) quotes the Letopis as '1 (12) марта'; the offset in 1869 is 12 days, so 1 March OS = 13 March NS, not 12 March.")
assert (r["mar1_os"] - date(1869, 3, 1)).days == 12

# checks against the statements of the sources
assert r["sheet_ms"] == date(1869, 3, 1) and DAYS[r["sheet_ms"].weekday()] == "Monday"      # Mendeleev's "1 марта 1869" (SEC)
assert r["minutes"] == date(1869, 3, 18) and DAYS[r["minutes"].weekday()] == "Thursday"
assert r["footnote"] == date(1869, 4, 17)
assert r["bill"] == date(1869, 4, 9)
assert r["print_may"] == date(1869, 5, 20)
assert r["congress"] == date(1869, 9, 4)
assert r["birth"] == date(1834, 2, 8) and DAYS[r["birth"].weekday()] == "Saturday"
assert r["farad"].weekday() == 1  # Tuesday, as printed
# Faraday Lecture printed weekday agrees with the computed weekday: record it
print("FLAG-check: the Faraday Lecture prints 'Tuesday, June 4th, 1889'; computed weekday:", DAYS[r["farad"].weekday()])
# 1 March 1869 NS is the date Mendeleev gives in his 'Список' for the sheet (SEC, via search extract); 17 Feb OS = 1 Mar NS
assert os_to_ns(1869, 2, 17) == date(1869, 3, 1)
# Druzhinin (SEC) gives the first issue of the Principles 14/15 March OS
r["osn1"] = show("Druzhinin: Principles issue 2, 14 March OS (SEC)", 1869, 3, 14, "OS")
assert r["osn1"] == date(1869, 3, 26)
# interval from the sheet to the meeting, in days (same calendar)
print("days from 17 Feb to 6 March 1869 (both OS):", (date(1869, 3, 6) - date(1869, 2, 17)).days)
assert (date(1869, 3, 6) - date(1869, 2, 17)).days == 17
# offset test on a leap case: 29 Feb 1868 exists in both; 28 Feb 1900 OS = 12 Mar 1900 NS (offset still 12 to 28 Feb 1900 OS)
assert os_to_ns(1868, 2, 29) == date(1868, 3, 12)
assert os_to_ns(1900, 2, 28) == date(1900, 3, 12)
assert os_to_ns(1900, 3, 1) == date(1900, 3, 14)
print("PASS")
