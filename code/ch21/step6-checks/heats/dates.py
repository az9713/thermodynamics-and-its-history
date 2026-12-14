"""Weekdays and day counts for the dates of the heat task (chapter 21). The dates are those printed in the pages read, or the
dates of the readings of Regnault's memoirs in the Comptes rendus (see the report, section on Regnault). usage: python -X utf8 -I dates.py"""
import datetime as d
names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
dates = {
    "Sunto, letter to De Luca, Genova (p. 366 of the print)": d.date(1858, 3, 12),
    "Clausius paper dated (chapter 20: date only)": d.date(1858, 8, 14),
    "Karlsruhe, meeting of naturalists, Clausius read (chapter 20: date only)": d.date(1858, 9, 18),
    "Congress of Karlsruhe, first day (chapter 21: date only)": d.date(1860, 9, 3),
}
import json, os, sys
extra = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dates_extra.json")
if os.path.exists(extra):
    for k, v in json.load(open(extra, encoding="utf-8")).items():
        y, m, dd = map(int, v.split("-")); dates[k] = d.date(y, m, dd)
for k, v in dates.items():
    print("%s  %-9s  %s" % (v.isoformat(), names[v.weekday()], k))
base = d.date(1858, 3, 12)
print("days from 12 Mar 1858 to 14 Aug 1858:", (d.date(1858, 8, 14) - base).days)
print("days from 12 Mar 1858 to 18 Sep 1858:", (d.date(1858, 9, 18) - base).days)
print("days from 12 Mar 1858 to 3 Sep 1860:", (d.date(1860, 9, 3) - base).days)
for a in (d.date(1819, 4, 12), d.date(1840, 4, 20), d.date(1841, 1, 11)):
    print("years and days from %s to 12 Mar 1858: %d days = %.2f years" % (a, (base - a).days, (base - a).days / 365.25))
assert names[base.weekday()] == "Friday"
assert (d.date(1858, 8, 14) - base).days == 155 and (d.date(1858, 9, 18) - base).days == 190
print("PASS")
