"""Weekdays and day gaps for every dated event of the ch22 lives timeline, and the usual statements tested.
usage: python -X utf8 -I dates.py     Last line: PASS (all asserts hold)"""
from datetime import date

# (date, label, usual weekday or None)  -- usual weekday = the claim of the entry / S6a; asserted below
EV = [
    (date(1831, 6, 13), "Maxwell born (Life p. 1)", "Monday"),
    (date(1857, 1, 5), "Clausius, chapter 20 date", "Monday"),
    (date(1858, 3, 12), "Sunto (chapter 21)", "Friday"),
    (date(1858, 6, 2), "Maxwell marriage (usual statement)", "Wednesday"),
    (date(1858, 8, 14), "Clausius mean-path paper dated (chapter 20)", "Saturday"),
    (date(1858, 9, 18), "read at Karlsruhe (chapter 20)", "Saturday"),
    (date(1859, 5, 30), "Maxwell to Stokes (Memoir vol. 2 p. 8)", "Monday"),
    (date(1859, 9, 14), "Aberdeen: first General Meeting (Report)", "Wednesday"),
    (date(1859, 9, 21), "Aberdeen reading (usual statement); concluding General Meeting", "Wednesday"),
    (date(1859, 10, 8), "Maxwell to Stokes (second letter, p. 10)", "Saturday"),
    (date(1860, 4, 25), "Clausius letter, Wed. 25 Apr. 1860 (law1860 2.2)", "Wednesday"),
    (date(1860, 6, 27), "Oxford meeting appointed to begin (Aberdeen Report)", "Wednesday"),
    (date(1860, 9, 3), "Karlsruhe congress opens (chapter 21)", "Monday"),
    (date(1860, 9, 5), "Karlsruhe congress closes (chapter 21)", "Wednesday"),
    (date(1862, 4, 21), "Maxwell to Campbell (Life p. 335)", "Monday"),
    (date(1863, 8, 27), "Maxwell to Fleeming Jenkin (Life p. 336)", "Thursday"),
    (date(1865, 1, 3), "Thomson solves it in the railway from Largs", "Tuesday"),
    (date(1865, 1, 5), "Maxwell to Cay, Glenlair (Life p. 341)", "Thursday"),
    (date(1865, 11, 23), "Bakerian lecture dated (chapter 22)", "Thursday"),
    (date(1865, 12, 7), "Bakerian Postscript received (p. 267)", "Thursday"),
    (date(1866, 2, 8), "Bakerian lecture read (chapter 22)", "Thursday"),
    (date(1866, 5, 16), "paper of 1867 received", "Wednesday"),
    (date(1866, 5, 31), "paper of 1867 read", "Thursday"),
    (date(1866, 12, 17), "Addition to the paper of 1867", "Monday"),
    (date(1866, 12, 18), "Maxwell to Stokes (Memoir vol. 2 p. 27)", "Tuesday"),
    (date(1867, 12, 11), "Maxwell to Tait (chapter 24)", "Wednesday"),
    (date(1879, 11, 5), "Maxwell dies (Nature 13 Nov. 1879: 'Wednesday last week')", "Wednesday"),
    (date(1879, 11, 13), "Nature obituary dated", "Thursday"),
]
ok = True
prev = None
print("%-12s %-10s %8s  %s" % ("date", "weekday", "gap_days", "event"))
for d, lab, usual in EV:
    wd = d.strftime("%A")
    gap = "" if prev is None else str((d - prev).days)
    flag = ""
    if usual is not None and usual != wd:
        flag = "   <-- USUAL WEEKDAY %s WRONG" % usual
        ok = False
    print("%-12s %-10s %8s  %s%s" % (d.isoformat(), wd, gap, lab, flag))
    prev = d
# joins
j1 = (date(1860, 9, 3) - date(1859, 9, 21)).days
j2 = (date(1859, 9, 21) - date(1858, 3, 12)).days
print("Aberdeen reading -> Mon 3 Sept 1860:", j1, "days (S6a: 348)")
print("Sunto Fri 12 Mar 1858 -> Aberdeen reading:", j2, "days (S6a: 558)")
print("Clausius letter 25 Apr 1860 -> Karlsruhe 3 Sep 1860:", (date(1860, 9, 3) - date(1860, 4, 25)).days)
print("Addition 17 Dec 1866 -> Stokes letter 18 Dec 1866:", (date(1866, 12, 18) - date(1866, 12, 17)).days)
print("Thomson solves 3 Jan 1865 -> letter 5 Jan 1865:", (date(1865, 1, 5) - date(1865, 1, 3)).days)
print("Bakerian read 8 Feb 1866 -> Addition 17 Dec 1866:", (date(1866, 12, 17) - date(1866, 2, 8)).days)
print("Birth to death:", (date(1879, 11, 5) - date(1831, 6, 13)).days, "days; age", 48)
e1 = (date(1862, 4, 21) - date(1860, 4, 25)).days
e2 = (date(1866, 5, 31) - date(1862, 4, 21)).days
e3 = (date(1866, 5, 31) - date(1862, 1, 1)).days
e4 = (date(1866, 12, 17) - date(1862, 1, 1)).days
e5 = (date(1860, 6, 27) - date(1860, 4, 25)).days
print("Clausius letter 25 Apr 1860 -> Campbell letter 21 Apr 1862:", e1, "(B1: 726)")
print("Campbell letter 21 Apr 1862 -> paper read 31 May 1866:", e2, "(B1: 1501)")
print("1 Jan 1862 -> 31 May 1866:", e3, "(B1: 1611); -> 17 Dec 1866:", e4, "(B1: 1811)")
print("Clausius letter 25 Apr 1860 -> Oxford 27 Jun 1860:", e5, "(B1: 63)")
e6 = (date(1860, 9, 3) - date(1860, 6, 27)).days
e7 = (date(1859, 9, 21) - date(1859, 5, 30)).days
print("Oxford opening 27 Jun 1860 -> Karlsruhe 3 Sep 1860:", e6, "(B5: 68)")
print("Stokes letter 30 May 1859 -> Aberdeen 21 Sep 1859:", e7, "(law1860: 114)")
assert (e1, e2, e3, e4, e5, e6, e7) == (726, 1501, 1611, 1811, 63, 68, 114)
assert date(1860, 6, 27).strftime("%A") == "Wednesday"
assert j1 == 348 and j2 == 558
assert ok, "a usual weekday is wrong: see the flags above"
print("PASS")
