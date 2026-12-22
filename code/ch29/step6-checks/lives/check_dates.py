"""Ages and intervals used in ch29-lives.md. Run: python check_dates.py"""
from datetime import date

born = date(1852, 8, 30)
def age(d):
    return d.year - born.year - ((d.month, d.day) < (born.month, born.day))

assert age(date(1878, 6, 15)) == 25          # June 1878 professorship: not "at 26"
assert age(date(1878, 10, 11)) == 26         # inaugural lecture
assert age(date(1911, 3, 1)) == 58
assert age(date(1874, 12, 22)) == 22         # doctorate
assert (date(1877, 8, 6) - date(1877, 8, 3)).days == 3
assert (date(1887, 10, 21) - date(1887, 2, 15)).days == 248
assert (date(1887, 12, 27) - date(1887, 10, 21)).days == 67
assert 1890 - 1887 == 3                      # journal to first meeting
assert (date(1876, 3, 1) - date(1874, 12, 22)).days > 365  # more than a year without a post
assert age(date(1885, 10, 14)) == 33          # Stockholm presentation
# No source used prints a weekday: weekdays are printed for reference, none asserted.
for s in ["1852-08-30","1874-09-05","1874-12-22","1877-08-03","1877-08-06","1877-10-16","1878-10-11",
          "1885-10-14","1887-02-15","1887-03-08","1887-03-30","1887-10-21","1887-12-27","1888-01-28",
          "1893-12-10","1893-12-17","1896-03-17","1911-03-01"]:
    print(s, date.fromisoformat(s).strftime("%A"))
print("PASS")
