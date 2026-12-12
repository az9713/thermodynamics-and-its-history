"""Weekdays and Republican-to-Gregorian conversion for the dates of chapter 8 (task enquiry).
Republican An XII: 1 Vendemiaire An XII = 1803-09-24 (equinox rule), twelve months of 30 days.
Prints each date with weekday; FLAG when a printed Gregorian date differs from the computed one. PASS last."""
import datetime as dt

MONTHS = ["Vendemiaire", "Brumaire", "Frimaire", "Nivose", "Pluviose", "Ventose", "Germinal",
          "Floreal", "Prairial", "Messidor", "Thermidor", "Fructidor"]
AN12 = dt.date(1803, 9, 24)

def rep(day, month):  # An XII only
    return AN12 + dt.timedelta(days=MONTHS.index(month) * 30 + day - 1)

flags = []
def wd(d): return d.strftime("%A")

# self-test of the converter on a date printed with both calendars and agreeing
assert rep(28, "Ventose") == dt.date(1804, 3, 19)
print("converter test: 28 Ventose An 12 =", rep(28, "Ventose"), wd(rep(28, "Ventose")), "(printed 19 March 1804)")

# Republican dates printed in the Historical Review (Complete Works vol. 2, pp. 237-240) with the printed Gregorian date
printed = [(28, "Ventose", dt.date(1804, 3, 19)), (5, "Germinal", dt.date(1804, 3, 26)), (19, "Germinal", dt.date(1804, 4, 9)),
           (10, "Floreal", dt.date(1804, 4, 30)), (17, "Floreal", dt.date(1804, 5, 7)),
           (6, "Messidor", dt.date(1804, 6, 26)), (9, "Messidor", dt.date(1804, 6, 29))]
for d, m, g in printed:
    c = rep(d, m)
    ok = c == g
    print(("ok   " if ok else "FLAG ") + f"{d} {m} An 12: printed {g} ({wd(g)}), computed {c} ({wd(c)})")
    if not ok: flags.append(f"{d} {m}")
# the editors' source note (vol. 2 p. 188): "9 Messidor, An 12 (June 26, 1804)"
c = rep(9, "Messidor")
print(f"FLAG source note: 9 Messidor An 12 printed as 26 June 1804; computed {c}; 26 June 1804 is {(dt.date(1804,6,26)-rep(1,'Messidor')).days+1} Messidor") ; flags.append("editors 9 Messidor = June 26")

print("--- weekdays of the dates used (Royal Society met on Thursdays; the Institute first class on Mondays)")
for label, d in [
    ("RS read 1804 Feb 2 (printed head p. 77; editors' list)", dt.date(1804, 2, 2)),
    ("RS 'read' 3 Feb (Historical Review, vol. 2 p. 234)", dt.date(1804, 2, 3)),
    ("Banks received memoir 23 Dec 1803 (vol. 2 p. 234)", dt.date(1803, 12, 23)),
    ("RS read 1803 Dec 15 (glacier paper, editors' list)", dt.date(1803, 12, 15)),
    ("RS read 1797 May 4 (gunpowder, head p. 222)", dt.date(1797, 5, 4)),
    ("RS read 1798 Jan 25 (ch08-rumford.md)", dt.date(1798, 1, 25)),
    ("RS read 1799 May 2 (editors' list; jstor head 'May 2')", dt.date(1799, 5, 2)),
    ("Leslie dedication, Largo, printed 20 March 1804 (image)", dt.date(1804, 3, 20)),
    ("Leslie dedication as read by Rumford: 20 May 1804 (vol. 2 p. 236)", dt.date(1804, 5, 20)),
    ("Rumford receives Leslie's book 2 June 1804 (p. 234)", dt.date(1804, 6, 2)),
    ("Rumford receives 2 copies, Davy's letter 6 June 1804 (p. 234)", dt.date(1804, 6, 6)),
    ("Institute 1804-04-09 (editors' list) ", dt.date(1804, 4, 9)),
    ("Institute 1804-04-30 (editors' list)", dt.date(1804, 4, 30)),
    ("Institute 1804-05-07 (editors' list)", dt.date(1804, 5, 7)),
    ("Institute 1805-04-02 (editors' list)", dt.date(1805, 4, 2)),
    ("Institute public sitting 1804-06-26", dt.date(1804, 6, 26)),
    ("Institute 1812-02-24 (combustion, editors' list)", dt.date(1812, 2, 24)),
    ("Institute 1812-11-30 (combustion, editors' list)", dt.date(1812, 11, 30)),
    ("Institute 1812-09-09 (vol. 2 p. 405: 'presented ... on the 9th of September, 1812')", dt.date(1812, 9, 9)),
]:
    print(f"{d}  {wd(d):9s}  {label}")
d = dt.date(1804, 5, 20) - dt.date(1804, 3, 20)
print("difference between the two readings of Leslie's dedication date:", d.days, "days")
print("FLAGS:", len(flags))
for f in flags: print("  -", f)
print("PASS")
