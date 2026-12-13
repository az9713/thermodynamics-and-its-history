"""Weekday checks for the ch16 lives report. Prints each date with its weekday (Python, Gregorian).
Rows with a source weekday (printed in a document) are asserted; other rows are only listed. Last line: PASS."""
import datetime as D

NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# (y, m, d, weekday printed by a source or None, what)
ROWS = [
    (1786, 11, 13, None, "father James Thomson born (Thompson vol. 1 p. 2)"),
    (1822, 2, 16, None, "James Thomson born (usual statement)"),
    (1819, 8, 13, None, "Stokes born (usual statement)"),
    (1824, 6, 26, None, "William Thomson born (Thompson p. 1)"),
    (1834, 10, 1, None, "matriculation, October 1834 (no day printed)"),
    (1840, 5, 21, None, "family leaves Glasgow for Germany (Thompson p. 16)"),
    (1840, 6, 16, None, "Frankfort reached (Thompson p. 17)"),
    (1841, 4, 6, None, "entered at St Peter's College (Thompson p. 23)"),
    (1845, 1, 24, None, "letter 'Jan. 24, 1845' (Thompson, OCR)"),
    (1845, 3, 3, "Monday", "Biot introduces Thomson to Regnault (reuse)"),
    (1845, 6, 28, None, "Fellow of Peterhouse (reuse)"),
    (1846, 5, 11, None, "Forbes's letter from Cumberland (Thompson p. 162, IMG)"),
    (1846, 5, 26, None, "Thomson announces candidature (Thompson p. 164)"),
    (1846, 9, 11, None, "Faculty elects (Thompson p. 183)"),
    (1846, 10, 13, "Tuesday", "admission: 'Tuesday the 13th of October' (Thompson p. 184, IMG)"),
    (1847, 2, 1, None, "FRSE election (Thompson p. 199, IMG)"),
    (1847, 6, 11, None, "letter to James (Thompson p. 202, IMG)"),
    (1847, 6, 23, None, "British Association at Oxford begins (reuse)"),
    (1848, 6, 5, None, "Cambridge Philosophical Society head (ch16-scale.md)"),
    (1848, 12, 9, None, "Joule's letter (reuse)"),
    (1849, 1, 2, "Tuesday", "Account and James Thomson's paper read (Proceedings print Tuesday)"),
    (1849, 1, 12, None, "father dies (Thompson p. 209)"),
    (1849, 4, 30, "Monday", "Appendix sitting (Proceedings p. 244)"),
    (1849, 7, 25, "Wednesday", "'Wednesday the 25th' leaves London (Thompson p. 220, IMG)"),
    (1849, 10, 1, "Monday", "'Monday morning October 1st' (Thompson p. 220, IMG)"),
    (1849, 10, 15, None, "letter to Mrs King from Fortbreda (Thompson p. 219)"),
    (1850, 1, 10, None, "letter to Faraday (Thompson p. 221, IMG)"),
    (1850, 1, 14, None, "letter to Faraday (Thompson p. 221, IMG)"),
    (1850, 1, 21, "Monday", "experiment read, Dr Christison V.P. (ch16-freezing.md)"),
    (1850, 1, 31, None, "letter to Mrs King (Thompson p. 221, IMG)"),
    (1850, 8, 14, "Wednesday", "diary (reuse)"),
    (1850, 8, 15, None, "diary (reuse)"),
    (1850, 10, 6, None, "Paris, Hotel Corneille (reuse)"),
    (1850, 10, 15, None, "letter to Joule (reuse)"),
    (1851, 3, 17, "Monday", "art. XV read (reuse)"),
    (1851, 6, 6, None, "FRS (reuse)"),
    (1852, 9, 14, "Tuesday", "'drove away on Tuesday' (Thompson p. 233; reuse LIVES.md)"),
    (1881, 11, 5, None, "Thomson's note on Gordon (ch16-scale.md)"),
    (1892, 1, 8, None, "James Thomson dies (usual statement)"),
    (1903, 2, 1, None, "Stokes dies (usual statement)"),
    (1907, 12, 17, None, "Thomson dies (Thompson vol. 2 p. 1209)"),
]

bad = 0
for y, m, d, wd, what in ROWS:
    w = NAMES[D.date(y, m, d).weekday()]
    flag = ""
    if wd is not None and wd != w:
        flag = "  <-- MISMATCH"
        bad += 1
    print(f"{y:4d}-{m:02d}-{d:02d} {w:9s} {what}{flag}")

# interval checks
print("1 Feb 1847 to 17 Mar 1851 days:", (D.date(1851, 3, 17) - D.date(1847, 2, 1)).days)
print("12 Jan 1849 minus 2 Jan 1849 days:", (D.date(1849, 1, 12) - D.date(1849, 1, 2)).days)
print("age of Thomson at matriculation Oct 1834 (years, months): 10 y 3 m ->",
      (D.date(1834, 10, 1) - D.date(1824, 6, 26)).days / 365.25)
print("PASS" if bad == 0 else "FAIL")
