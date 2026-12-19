# ponytail: dates of episode 24.4 (Graz, 16 May 1871). Run from the book root:
#   python -X utf8 -I code/ch24/ep244_dates.py   ; prints PASS on the last line.
from datetime import date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
d = lambda y, m, dd: date(y, m, dd)
wd = lambda x: WD[x.weekday()]
paper, p3, graz, berlin, p4 = d(1866, 2, 8), d(1871, 4, 13), d(1871, 5, 16), d(1871, 11, 1), d(1872, 10, 10)
assert [wd(x) for x in (paper, p3, graz, berlin, p4)] == ["Thu", "Thu", "Tue", "Wed", "Thu"]
assert (graz - p3).days == 33 and (graz - paper).days == 1923 and (berlin - graz).days == 169
assert (p4 - berlin).days == 344 and (p4 - p3).days == 546 and (berlin - p3).days == 202
assert abs(1923 / 365.25 - 5.265) < 0.001 and 4 < 1923 / 365.25 < 6          # "more than four years earlier" holds: 5.3 years
six = d(1866, 2, 6)
assert wd(six) == "Tue" and (paper - six).days == 2                          # the print gives both 8 February and 6 February 1866
assert (graz - six).days == 1925
dec67 = d(1867, 12, 11)
assert wd(dec67) == "Wed" and (dec67 - paper).days == 671                    # the letter to Tait of 11 Dec 1867 is 671 days after 8 Feb 1866
c142 = d(1870, 11, 7)
assert wd(c142) == "Mon" and (graz - c142).days == 190                       # Clausius's talk of 7 Nov 1870 to the Graz print: 190 days
assert 230 - 211 + 1 == 20 and 274 - 265 + 1 == 10                                # page counts: Boltzmann Ann. 143 pp. 211-230, Clausius Ann. 144 pp. 265-274
assert 265 - 161 == 104 and 271 - 161 == 110 and 230 - 161 == 69       # scan leaf = page - 161 for Ann. 144 pp. 265-271 and Ann. 143 pp. 211-230 (leaf 115 holds p. 274, not 113: two leaves more)
print("1 dates: 33 days (P3 to Graz), 1923 days = %.1f years (8 Feb 1866 to 16 May 1871), 169 days to 1 Nov 1871, 344 days on to 10 Oct 1872, 546 days P3 to P4" % (1923 / 365.25))
print("2 the two printed dates of the paper: Thu 8 Feb 1866 and Tue 6 Feb 1866, 2 days apart; the talk of Clausius was on Mon 7 Nov 1870, 190 days before the Graz note")
print("3 pages: Boltzmann 20 pages (211 to 230), Clausius 10 pages (265 to 274); leaf = page - 161 holds to p. 271, p. 274 is leaf 115 (the rule gives 113)")
print("PASS")
