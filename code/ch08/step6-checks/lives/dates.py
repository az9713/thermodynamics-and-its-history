"""Weekdays and Republican dates for the dates of the chapter 8 lives task. Prints PASS last.
Republican calendar: year I began 22 Sept 1792; months of 30 days + 5 complementary days (6 in leap years III, VII, XI).
Year starts: I 1792-09-22, II 1793-09-22, III 1794-09-22, IV 1795-09-23, V 1796-09-22, VI 1797-09-22, VII 1798-09-22,
VIII 1799-09-23, IX 1800-09-23, X 1801-09-23, XI 1802-09-23, XII 1803-09-24, XIII 1804-09-23, XIV 1805-09-23."""
import datetime as D
START = {1: D.date(1792, 9, 22), 2: D.date(1793, 9, 22), 3: D.date(1794, 9, 22), 4: D.date(1795, 9, 23),
         5: D.date(1796, 9, 22), 6: D.date(1797, 9, 22), 7: D.date(1798, 9, 22), 8: D.date(1799, 9, 23),
         9: D.date(1800, 9, 23), 10: D.date(1801, 9, 23), 11: D.date(1802, 9, 23), 12: D.date(1803, 9, 24),
         13: D.date(1804, 9, 23), 14: D.date(1805, 9, 23)}
MONTHS = ['vendemiaire', 'brumaire', 'frimaire', 'nivose', 'pluviose', 'ventose', 'germinal', 'floreal',
          'prairial', 'messidor', 'thermidor', 'fructidor', 'jours complementaires']

def rep(d):
    for y in range(14, 0, -1):
        if d >= START[y]:
            n = (d - START[y]).days
            return '%d %s an %d' % (n % 30 + 1, MONTHS[n // 30], y)
    return '(before the Republic)'

def rep_to_greg(day, month, year):
    return START[year] + D.timedelta(days=MONTHS.index(month) * 30 + day - 1)

DATES = [
    ('birth, Woburn (usual)', 1753, 3, 26), ('Lavoisier-Laplace not here; Gunpowder paper read', 1781, 4, 1),
    ('Rumford Gunpowder 1797 read', 1797, 5, 4), ('Rumford boring paper read', 1798, 1, 25),
    ('Davy to Pneumatic Inst (BJ)', 1798, 10, 2), ('Rumford weight of heat read', 1799, 5, 2),
    ('RI proprietors meeting (BJ p.134)', 1799, 3, 7), ('RI managers first meeting (BJ p.136)', 1799, 3, 9),
    ('RI managers: Rumford secretary (BJ)', 1799, 3, 23), ('RI prospectus+charter published (BJ)', 1800, 1, 23),
    ('Underwood: Rumford called (BJ p.317)', 1801, 1, 5), ('Managers meeting, Davy engaged', 1801, 2, 16),
    ('Davy letter to Gilbert (BJ p.319)', 1801, 3, 8), ('Davy arrives RI (BJ p.321)', 1801, 3, 11),
    ('Davy first lecture (BJ p.322 says Tuesday April 25)', 1801, 4, 25), ('Davy Lecturer (BJ p.324)', 1801, 6, 1),
    ('Garnett resignation accepted', 1801, 6, 15), ('Rumford last meeting (BJ p.195)', 1802, 4, 26),
    ('Rumford last report date (BJ p.197)', 1802, 5, 3), ('Rumford leaves England (BJ p.200)', 1802, 5, 9),
    ('Rumford reading', 1803, 12, 15), ('Rumford 1804 reading (list: Feb 2)', 1804, 2, 2),
    ('Rumford 1804 reading (Hist. Review: Feb 3)', 1804, 2, 3),
    ('Marriage (usual)', 1805, 10, 24), ('Rumford dies (usual)', 1814, 8, 21),
    ('Davy birth (usual)', 1778, 12, 17), ('Davy death (usual)', 1829, 5, 29), ('Marie-Anne death (usual)', 1836, 2, 10),
    ('Davy dines at Auteuil (BJ p.105)', 1813, 11, 10),
]

if __name__ == '__main__':
    for lab, y, m, d in DATES:
        dt = D.date(y, m, d)
        print('%-52s %s  %-9s  %s' % (lab, dt.isoformat(), dt.strftime('%A'), rep(dt) if dt >= D.date(1792, 9, 22) and dt < D.date(1806, 1, 1) else ''))
    # test: 2 brumaire an XIV is 24 Oct 1805
    assert rep_to_greg(2, 'brumaire', 14) == D.date(1805, 10, 24)
    print('2 brumaire an XIV =', rep_to_greg(2, 'brumaire', 14))
    print('PASS')
