"""ep192_patents.py: checks of section 19.2 (the patents of 1853 to 1855: dates, weekdays, day counts).
Run: python -X utf8 code/ch19/ep192_patents.py   (from the book root).  The last line is PASS.
Sections: A the weekdays; B the day counts (7, 541, 544, 80, 179, 45, 224); C the neighbours of patent No. 1416 in the
abridgment (p. 182 and p. 183, read on the image); D the life of Napier (secondary sources); E the preface of the Manual.
The day of patent No. 2547 is not printed: the book gives the interval from the numbering (H) and counts both ends."""
from datetime import date

N = 0


def chk(label, cond):
    global N
    N += 1
    assert cond, "FAIL: " + label


def days(a, b):
    return (b - a).days


# ---------------------------------------------------------------- A weekdays
elect, p1416 = date(1853, 6, 2), date(1853, 6, 9)
recv, read = date(1853, 12, 5), date(1854, 1, 19)
p2547_lo, p2547_hi = date(1854, 12, 2), date(1854, 12, 5)
p401 = date(1855, 2, 23)
preface = date(1859, 9, 22)
n_born, n_died = date(1821, 9, 12), date(1879, 12, 13)
for label, d, wd in (("election", elect, "Thu"), ("patent 1416", p1416, "Thu"), ("receipt", recv, "Mon"),
                     ("reading", read, "Thu"), ("2547 earliest", p2547_lo, "Sat"), ("2547 latest", p2547_hi, "Tue"),
                     ("patent 401", p401, "Fri"), ("preface of the Manual", preface, "Thu"),
                     ("Napier born", n_born, "Wed"), ("Napier died", n_died, "Sat")):
    chk("A. weekday of %s is %s" % (label, wd), d.strftime("%a") == wd)

# ---------------------------------------------------------------- B day counts
chk("B.1 election to patent 1416: 7 days", days(elect, p1416) == 7)
chk("B.2 patent 1416 to 2 December 1854: 541 days", days(p1416, p2547_lo) == 541)
chk("B.3 patent 1416 to 5 December 1854: 544 days", days(p1416, p2547_hi) == 544)
chk("B.4 5 December 1854 to patent 401: 80 days", days(p2547_hi, p401) == 80)
chk("B.5 2 December 1854 to patent 401: 83 days", days(p2547_lo, p401) == 83)
chk("B.6 patent 1416 to the receipt of 5 December 1853: 179 days", days(p1416, recv) == 179)
chk("B.7 receipt to the reading of 19 January 1854: 45 days", days(recv, read) == 45)
chk("B.8 patent 1416 to the reading: 224 days (= 179 + 45)", days(p1416, read) == 224 == 179 + 45)
chk("B.9 patent 1416 to patent 401: 624 days", days(p1416, p401) == 624)
chk("B.10 patent 1416 to the preface of the Manual", days(p1416, preface) == 2296)
print("B: patent 1416 to patent 401 =", days(p1416, p401), "days; to the preface of the Manual =", days(p1416, preface))

# ---------------------------------------------------------------- C the neighbours of No. 1416 (abridgment pp. 182 to 183, IMG)
neighbours = {1408: date(1853, 6, 9), 1416: date(1853, 6, 9), 1436: date(1853, 6, 13), 1445: date(1853, 6, 15)}
nums = sorted(neighbours)
chk("C.1 numbers and dates rise together (printed dates)", all(neighbours[a] <= neighbours[b] for a, b in zip(nums, nums[1:])))
chk("C.2 Nos. 1408 and 1416 carry the same day, 9 June 1853", neighbours[1408] == neighbours[1416] == p1416)
chk("C.3 13 June 1853 is a Monday and 15 June 1853 a Wednesday",
    neighbours[1436].strftime("%a") == "Mon" and neighbours[1445].strftime("%a") == "Wed")

# ---------------------------------------------------------------- D Napier (secondary sources)
age_1853 = (p1416.year - n_born.year) - ((p1416.month, p1416.day) < (n_born.month, n_born.day))
chk("D.1 Napier was 31 years old on 9 June 1853", age_1853 == 31)
age_death = (n_died.year - n_born.year) - ((n_died.month, n_died.day) < (n_born.month, n_born.day))
chk("D.2 Napier died aged 58", age_death == 58)
chk("D.3 the preface of 1859 is 20 years before his death", n_died.year - preface.year == 20)

print("N checks:", N)
print("PASS")
