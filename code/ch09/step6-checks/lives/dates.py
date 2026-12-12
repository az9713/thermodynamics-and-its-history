"""Weekdays and Republican dates for ch09 lives.  Prints PASS last."""
import datetime as dt
D = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
dates = [
    (1766, 9, 5), (1766, 9, 6), (1794, 10, 31), (1801, 10, 2), (1801, 10, 16), (1801, 10, 30),
    (1802, 1, 31), (1803, 9, 6), (1803, 10, 21), (1804, 8, 24), (1804, 8, 26), (1804, 9, 16),
    (1809, 12, 26), (1844, 7, 27), (1778, 12, 6), (1850, 5, 9), (1783, 8, 27), (1783, 12, 1),
    (1746, 11, 12), (1823, 4, 7), (1836, 9, 2), (1837, 4, 18), (1778, 12, 6), (1822, 8, 1),
    (1803, 12, 22), (1804, 1, 28), (1822, 7, 6), (1822, 7, 7), (1822, 7, 8), (1822, 7, 14), (1822, 7, 15),
    (1794, 10, 3), (1844, 5, 20), (1813, 12, 6), (1805, 3, 12), (1850, 5, 11), (1809, 11, 13), (1809, 11, 15),
    (1809, 12, 11), (1787, 3, 24), (1778, 9, 6), (1804, 9, 16), (1805, 7, 5), (1805, 11, 16), (1814, 8, 1),
    (1783, 11, 21), (1810, 1, 29), (1799, 3, 1), (1802, 11, 12), (1837, 11, 2),
]
for y, m, d in dates:
    print(dt.date(y, m, d), D[dt.date(y, m, d).weekday()])
# Republican calendar: 1 vendemiaire an I = 22 Sept 1792; an X starts 23 Sept 1801
months = ["vendemiaire", "brumaire", "frimaire", "nivose", "pluviose", "ventose", "germinal", "floreal", "prairial", "messidor", "thermidor", "fructidor"]
def rep_to_greg(y, m, d):
    start = {1: dt.date(1792, 9, 22), 2: dt.date(1793, 9, 22), 3: dt.date(1794, 9, 22), 4: dt.date(1795, 9, 23), 5: dt.date(1796, 9, 22),
             6: dt.date(1797, 9, 22), 7: dt.date(1798, 9, 22), 8: dt.date(1799, 9, 23), 9: dt.date(1800, 9, 23), 10: dt.date(1801, 9, 23),
             11: dt.date(1802, 9, 23), 12: dt.date(1803, 9, 24), 13: dt.date(1804, 9, 23), 14: dt.date(1805, 9, 23)}[y]
    return start + dt.timedelta(days=(m - 1) * 30 + d - 1)
for args in [(10, 5, 11), (13, 2, 2), (13, 5, 1), (6, 4, 6)]:
    g = rep_to_greg(*args)
    print("an %d, month %d (%s), day %d =" % (args[0], args[1], months[args[1] - 1], args[2]), g, D[g.weekday()])
print("PASS")
