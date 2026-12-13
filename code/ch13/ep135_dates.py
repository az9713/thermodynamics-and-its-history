"""Episode 13.5: the weekdays, the day counts, the lesson count and the leaf offsets. Run: python -X utf8 -I code/ch13/ep135_dates.py  (prints PASS)."""
from datetime import date, timedelta

FAILS, N = [], 0
def chk(label, got, want):
    global N
    N += 1
    print(f"{label}: {got}" + ("" if got == want else f"  <-- WANT {want}"))
    if got != want: FAILS.append(label)
DAY = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
def wd(d): return DAY[d.weekday()]

# A. the weekdays (Gregorian calendar; every date is in 1796 to 1878, France)
birth, book = date(1796, 6, 1), date(1824, 6, 12)
open_, l2, l14, tue25 = date(1824, 12, 6), date(1824, 12, 9), date(1825, 1, 20), date(1825, 1, 25)
death, minutes, letter, recu = date(1832, 8, 24), date(1832, 12, 31), date(1878, 11, 30), date(1878, 12, 16)
chk("A 1 June 1796, birth of Sadi Carnot", wd(birth), "Wednesday")
chk("A 12 June 1824, the Bibliographie entry (13.4)", wd(book), "Saturday")
chk("A 6 December 1824, Clement's first lesson", wd(open_), "Monday")
chk("A 9 December 1824", wd(l2), "Thursday")
chk("A 20 January 1825, lesson 14", wd(l14), "Thursday")
chk("A 25 January 1825", wd(tue25), "Tuesday")
chk("A 24 August 1832, death", wd(death), "Friday")
chk("A 31 December 1832, the minutes of the Academie", wd(minutes), "Monday")
chk("A 30 November 1878, the letter of Hippolyte Carnot", wd(letter), "Saturday")
chk("A 16 December 1878, receipt at the Academie", wd(recu), "Monday")

# B. the day counts
chk("B (13.153) 6 Dec 1824 to 20 Jan 1825: days", (l14 - open_).days, 45)
chk("B (13.153) 20 Jan 1825 to 25 Jan 1825: days", (tue25 - l14).days, 5)
bday36 = date(1832, 6, 1)
chk("B (13.154) 36th birthday, 1 June 1832: age in whole years", death.year - birth.year - ((death.month, death.day) < (birth.month, birth.day)), 36)
chk("B (13.154) 1 June 1832 to 24 Aug 1832: days after the 36th birthday", (death - bday36).days, 84)
chk("B (13.155) 24 Aug 1832 to 31 Dec 1832: days", (minutes - death).days, 129)
chk("B 24 Aug 1832 to 24 Aug 1878: whole years", 1878 - 1832, 46)
chk("B 24 Aug 1878 to 30 Nov 1878: days (the letter is 46 years and 98 days after the death)", (letter - date(1878, 8, 24)).days, 98)
chk("B 30 Nov 1878 to 16 Dec 1878: days", (recu - letter).days, 16)
chk("B 1824 to 1832: the window of the notes, years (letter p. 68: after 1824, before 1832)", 1832 - 1824, 8)
chk("B (13.156) 1842 less 1832 and 1842 less 1824: the window of 'dix ou quinze ans' in years", (1842 - 1832, 1842 - 1824), (10, 18))
chk("B (13.156) 1842 less 10 and less 15: the two years that the phrase names", (1842 - 10, 1842 - 15), (1832, 1827))
chk("B (13.156) 1827 is inside the window 1824 to 1832, and 1832 is its end", (1824 < 1827 < 1832, 1842 - 10 == 1832), (True, True))
chk("B (13.178) 'dix ans plus tard': 1824 + 10 is the year of the print of the memoir; the letter is 44 years after that print", (1824 + 10, 1878 - 1834), (1834, 44))
chk("B (13.178) the memoir is addressed 8 years after the book (1832 less 1824)", 1832 - 1824, 8)
chk("B (13.179) the Notice of 1878 against 1824 and against 1819 (the studious life begins 20 Jan 1819): years", (1878 - 1824, 1878 - 1819), (54, 59))
chk("B (13.179) 20 January 1819 (the nomination as lieutenant d'etat-major) is a Wednesday", wd(date(1819, 1, 20)), "Wednesday")
chk("B the secondary date 1819 for Clement's memoir: years before the book (secondary, not in the print)", 1824 - 1819, 5)

# C. the lessons: the course is on Mondays and Thursdays (Cnum table, secondary); count them from 6 Dec 1824
lessons, d = [], open_
while d <= date(1825, 3, 8):
    if d.weekday() in (0, 3): lessons.append(d)
    d += timedelta(days=1)
chk("C lesson 1 is 6 Dec 1824", lessons[0], open_)
chk("C the 14th Monday-or-Thursday from 6 Dec 1824 is 20 Jan 1825 (the table has lesson 14 on that day: no day skipped)", lessons[13], l14)
chk("C 25 January 1825 is not a Monday or a Thursday", tue25 in lessons, False)
chk("C the lessons are 6 and 9 Dec, 13 and 16 Dec, 20 and 23 Dec, 27 and 30 Dec, 3 and 6 Jan, 10 and 13 Jan, 17 and 20 Jan",
    [x.isoformat() for x in lessons[:14]],
    ["1824-12-06", "1824-12-09", "1824-12-13", "1824-12-16", "1824-12-20", "1824-12-23", "1824-12-27", "1824-12-30",
     "1825-01-03", "1825-01-06", "1825-01-10", "1825-01-13", "1825-01-17", "1825-01-20"])
chk("C Mondays and Thursdays from 6 Dec 1824 to 8 Mar 1825: 27 by the weekday rule; the ledger says the table shows 28 lessons to 8 Mar (one more, not resolved)", len(lessons), 27)
chk("C 8 March 1825 is a Tuesday, so it is not a Monday-or-Thursday lesson day", wd(date(1825, 3, 8)), "Tuesday")

# D. the leaf offsets
# 1824 print (scan bub_gb_QX9iIWF3yOMC): a printed page = leaf - 11
chk("D 1824: p. 65 is leaf 76, p. 66 is leaf 77", (65 + 11, 66 + 11), (76, 77))
chk("D 1824: p. 98 is leaf 109, p. 99 is leaf 110", (98 + 11, 99 + 11), (109, 110))
# 1878 volume (e-rara pdf): letter and Notice, printed page + 17 = pdf page; Extrait, printed page + 19
chk("D 1878 letter: p. 68 is pdf page 85", 68 + 17, 85)
chk("D 1878 Notice: p. 77, 78, 79 are pdf pages 94, 95, 96", (77 + 17, 78 + 17, 79 + 17), (94, 95, 96))
chk("D 1878 Extrait: p. 90, 91, 92, 93, 94, 95, 96 are pdf pages 109 to 115", tuple(p + 19 for p in range(90, 97)), tuple(range(109, 116)))
chk("D 1878 Extrait: p. 102 is pdf page 121 (the last page of the Extrait; pdf 122 is the Table)", 102 + 19, 121)
chk("D 1878 Extrait: pp. 89 to 102 are 14 pages", 102 - 89 + 1, 14)
chk("D the ledger's pdf page 113 for p. 95 and pdf 85 for p. 69 are one page low (p. 95 is pdf 114; p. 69 is pdf 86)", (95 + 19, 69 + 17), (114, 86))

if FAILS: raise SystemExit("FAIL: " + "; ".join(FAILS))
print("checks:", N); print("PASS")
