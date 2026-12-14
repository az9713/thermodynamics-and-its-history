"""Episode 19.8: dates, weekdays and day counts for Glasgow, 1855 to 1858.

Only dates and arithmetic. Every date comes from a page read for the episode;
the section numbers match the anchors in ch19/ep198.md.
"""
from datetime import date

N = 0


def chk(name, cond):
    global N
    N += 1
    assert cond, "FAIL: " + name
    print("ok  ", name)


def days(a, b):
    return (b - a).days


WED, THU, FRI, SAT, SUN, MON, TUE = 2, 3, 4, 5, 6, 0, 1  # date.weekday(): Mon = 0

# ---- §1 dates, weekdays, day counts (19.421) -------------------------------
commission = date(1855, 11, 7)     # secondary source; month on page image
discourse = date(1855, 12, 10)     # Tait only, machine text
general = date(1857, 5, 1)         # preface, machine text
first = date(1857, 10, 28)         # First Meeting, page image
letter23 = date(1857, 12, 23)      # Rankine's own date, read on p. ii-iii
sixth = date(1858, 3, 17)          # Sixth Meeting, machine text contents
seventh = date(1858, 3, 31)        # Seventh Meeting, page image
eighth = date(1858, 4, 14)         # Eighth Meeting, machine text contents
sitting = date(1857, 7, 10)        # Berlin sitting (episode 19.7)
manual = date(1859, 9, 22)         # preface of the Manual

for nm, d, wd in [("7 Nov 1855", commission, WED), ("10 Dec 1855", discourse, MON),
                  ("1 May 1857", general, FRI), ("28 Oct 1857", first, WED),
                  ("23 Dec 1857", letter23, WED), ("17 Mar 1858", sixth, WED),
                  ("31 Mar 1858", seventh, WED), ("14 Apr 1858", eighth, WED),
                  ("10 Jul 1857", sitting, FRI), ("22 Sep 1859", manual, THU)]:
    chk(nm + " weekday", d.weekday() == wd)

chk("541 days 7 Nov 1855 to 1 May 1857", days(commission, general) == 541)
chk("180 days 1 May to 28 Oct 1857", days(general, first) == 180)
chk("56 days 28 Oct to 23 Dec 1857", days(first, letter23) == 56)
chk("98 days 23 Dec 1857 to 31 Mar 1858", days(letter23, seventh) == 98)
chk("14 days 31 Mar to 14 Apr 1858", days(seventh, eighth) == 14)
chk("110 days 10 Jul to 28 Oct 1857 (join from 19.7)", days(sitting, first) == 110)
chk("540 days 31 Mar 1858 to 22 Sep 1859 (hand-on to 19.9)", days(seventh, manual) == 540)
chk("14 days between the Sixth and the Seventh Meeting", days(sixth, seventh) == 14)
chk("sums: 541+180 = 721 days from the commission to the First Meeting",
    541 + 180 == days(commission, first) == 721)
chk("sums: 56+98 = 154 days from the First Meeting to the Seventh",
    56 + 98 == days(first, seventh) == 154)

# ---- §2 order of the dated acts ---------------------------------------------
order = [commission, discourse, general, first, letter23, seventh, eighth, manual]
chk("the dated acts are in increasing order", order == sorted(order))
chk("'last year' in a letter of August 1858 is 1857 (the year read on p. iii)",
    1858 - 1 == letter23.year)

# ---- §3 ages on the day of the First Meeting --------------------------------
rankine_b = date(1820, 7, 5)       # p. i of the obituary, image
napier_b = date(1821, 9, 12)       # secondary
napier_d = date(1879, 12, 13)      # secondary
rankine_d = date(1872, 12, 24)     # p. i and p. iv of the obituary, image


def age(b, on):
    return on.year - b.year - ((on.month, on.day) < (b.month, b.day))


chk("Rankine is 37 on 28 Oct 1857", age(rankine_b, first) == 37)
chk("Napier is 36 on 28 Oct 1857", age(napier_b, first) == 36)
chk("Rankine died aged 52", age(rankine_b, rankine_d) == 52)
chk("Rankine died on a Tuesday", rankine_d.weekday() == TUE)
chk("Napier died on a Saturday", napier_d.weekday() == SAT)
chk("Napier is about 1 year 2 months younger", days(rankine_b, napier_b) == 434)

print()
print(N, "checks")
print("PASS")
