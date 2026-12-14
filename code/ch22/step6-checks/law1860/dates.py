"""Dates of task law1860: weekdays and day counts. The last line prints PASS."""
from datetime import date

D = {
    "Wed. 14 Sept. 1859 (General Meeting, Aberdeen; Prince Consort takes the chair; Report of the 29th Meeting, list of General Meetings)": date(1859, 9, 14),
    "Wed. 21 Sept. 1859 (concluding General Meeting; footnote of Part I: read at Aberdeen)": date(1859, 9, 21),
    "Mon. 30 May 1859 (letter of Maxwell to Stokes, Glenlair)": date(1859, 5, 30),
    "Wed. 25 Apr. 1860 (end line of the letter of Clausius, Zurich)": date(1860, 4, 25),
    "Wed. 27 June 1860 (Oxford meeting appointed, footnote of the Report of the 29th Meeting)": date(1860, 6, 27),
    "Sun. 1 July 1860 (Maxwell: Donkin gave me tea in Oxford; Life p. 334)": date(1860, 7, 1),
    "Mon. 3 Sept. 1860 (end date used by S6a)": date(1860, 9, 3),
    "Thu. 8 Feb. 1866 (Bakerian lecture read, Life p. 561, source 7, SEC)": date(1866, 2, 8),
    "Thu. 31 May 1866 (Dynamical Theory of Gases read, Life p. 561, source 7, SEC)": date(1866, 5, 31),
    "Mon. 21 Apr. 1862 (letter to Lewis Campbell, Life p. 336, source 6, SEC)": date(1862, 4, 21),
}
EXPECT = {
    date(1859, 9, 14): "Wednesday",
    date(1859, 9, 21): "Wednesday",
    date(1859, 5, 30): "Monday",
    date(1860, 4, 25): "Wednesday",
    date(1860, 6, 27): "Wednesday",
    date(1860, 7, 1): "Sunday",
    date(1860, 9, 3): "Monday",
    date(1866, 2, 8): "Thursday",
    date(1866, 5, 31): "Thursday",
    date(1862, 4, 21): "Monday",
}
for name, d in D.items():
    wd = d.strftime("%A")
    flag = "PASS" if wd == EXPECT[d] else "FLAG"
    print(flag, name, "->", wd)

a, c, o, p = date(1859, 9, 21), date(1860, 4, 25), date(1860, 6, 27), date(1860, 9, 3)
print("days Wed. 21 Sept. 1859 -> Wed. 25 Apr. 1860:", (c - a).days)
print("days Wed. 21 Sept. 1859 -> Mon. 3 Sept. 1860:", (p - a).days)
print("days Wed. 21 Sept. 1859 -> Wed. 27 June 1860:", (o - a).days)
print("days Wed. 25 Apr. 1860 -> Wed. 27 June 1860:", (o - c).days)
print("days Wed. 21 Sept. 1859 -> 1 Jan. 1860 (month of Part I, Jan. 1860, first day):", (date(1860, 1, 1) - a).days)
print("days Wed. 21 Sept. 1859 -> 1 July 1860 (month of Part II, July 1860, first day):", (date(1860, 7, 1) - a).days)
print("days Sat. 31 Dec. 1859 weekday:", date(1859, 12, 31).strftime("%A"), "; 1 Jan. 1860:", date(1860, 1, 1).strftime("%A"))
print("days 30 May 1859 -> 21 Sept. 1859:", (a - date(1859, 5, 30)).days)
print("days Fri. 12 Mar. 1858 (Cannizzaro's letter, end of chapter 21; weekday %s) -> Wed. 21 Sept. 1859:" % date(1858, 3, 12).strftime("%A"), (a - date(1858, 3, 12)).days)
print("days Wed. 25 Apr. 1860 -> Mon. 3 Sept. 1860:", (p - c).days)

ok = (
    (c - a).days == 217
    and (p - a).days == 348
    and a.strftime("%A") == "Wednesday"
    and c.strftime("%A") == "Wednesday"
    and date(1860, 7, 1).strftime("%A") == "Sunday"
)
print("PASS" if ok else "FLAG")
