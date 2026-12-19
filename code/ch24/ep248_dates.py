# ponytail: dates of episode 24.8 (Bradford and Vienna, 1873). Run from the book root:
#   python -X utf8 -I code/ch24/ep248_dates.py   ; prints PASS on the last line.
from datetime import date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
d = lambda y, m, dd: date(y, m, dd)
wd = lambda x: WD[x.weekday()]
letter, p1, p4, appt = d(1867, 12, 11), d(1868, 10, 8), d(1872, 10, 10), d(1873, 8, 30)
talk, issue, dec1, thomson = d(1873, 9, 22), d(1873, 9, 25), d(1873, 12, 1), d(1874, 4, 9)
assert [wd(x) for x in (letter, p1, p4, appt, talk, issue, dec1, thomson)] == ["Wed", "Thu", "Thu", "Sat", "Mon", "Thu", "Mon", "Thu"]
assert (talk - letter).days == 2112 and (talk - p4).days == 347 and (issue - talk).days == 3
assert (talk - appt).days == 23 and (thomson - issue).days == 196
assert (dec1 - letter).days == 2182 and (thomson - letter).days == 2311 == 2112 + 3 + 196     # the sum of the three steps
assert (p1 - letter).days == 302 and (talk - p1).days == 1810 and (issue - p4).days == 350       # 347 + 3
assert (thomson - talk).days == 199 and (dec1 - talk).days == 70
assert 114 + 21 == 135                                          # Knott leaf = page + 21: p. 114 is leaf 135
assert (90 - 1) * 8 + 1 == 713                                                                   # Maxwell 1890 p. 713: signature "VOL. II. 90", eight-page gatherings
print("1 dates: Wed 11 Dec 1867 to Mon 22 Sep 1873 = %d days; Thu 10 Oct 1872 to Mon 22 Sep 1873 = %d; Mon 22 Sep to Thu 25 Sep 1873 = %d; Sat 30 Aug to Mon 22 Sep 1873 = %d; Thu 25 Sep 1873 to Thu 9 Apr 1874 = %d"
      % ((talk - letter).days, (talk - p4).days, (issue - talk).days, (talk - appt).days, (thomson - issue).days))
print("2 checks: 2112 + 3 + 196 = 2311 days from the letter of 11 Dec 1867 to 9 Apr 1874; 2182 days to Mon 1 Dec 1873; 302 days to Thu 8 Oct 1868; 350 days from Thu 10 Oct 1872 to Thu 25 Sep 1873 (= 347 + 3)")
print("3 pages: Knott p. 114 = leaf 135 (page + 21); Maxwell 1890 p. 713 = signature 90 of eight-page gatherings: (90-1)*8+1 = 713 (the page image prints no page number)")
print("PASS")
