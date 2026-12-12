"""Republican calendar (years X to XIV only) <-> Gregorian, with weekdays. Tested on pages with printed dates.
python -X utf8 -I calendar11.py   (prints PASS on the last line)"""
import datetime as dt
MONTHS = ['vendemiaire', 'brumaire', 'frimaire', 'nivose', 'pluviose', 'ventose', 'germinal', 'floreal',
          'prairial', 'messidor', 'thermidor', 'fructidor']
# 1 vendemiaire of the years: an X = 23 Sept 1801 (Wednesday), an XI = 23 Sept 1802, an XII = 24 Sept 1803 (an XI is not leap: 365 days)
START = {10: dt.date(1801, 9, 23), 11: dt.date(1802, 9, 23), 12: dt.date(1803, 9, 24),
         13: dt.date(1804, 9, 23), 14: dt.date(1805, 9, 23)}


def rep2greg(day, month, year):
    """month 1..12 (vendemiaire = 1), 13 = sans-culottides"""
    return START[year] + dt.timedelta(days=(month - 1) * 30 + day - 1)


def fmt(d):
    return d.strftime('%a %d %b %Y')


if __name__ == '__main__':
    bad = 0

    def chk(label, got, want):
        global bad
        ok = got == want
        print(('PASS ' if ok else 'FLAG ') + label, got, '' if ok else f'(want {want})')
        bad += not ok
    # printed pairs: Journal de physique tome 55, Cotte title "5 ... 9 aout 1802 (17 ... 21 thermidor an X)"
    for g, r in zip(range(5, 10), range(17, 22)):
        chk(f'{r} thermidor an X', rep2greg(r, 11, 10), dt.date(1802, 8, g))
    chk('1 vendemiaire an X is a Wednesday (Python weekday 2)', START[10].weekday(), 2)
    chk('1 messidor an X', rep2greg(1, 10, 10), dt.date(1802, 6, 20))
    f1, f30 = rep2greg(1, 12, 10), rep2greg(30, 12, 10)
    print('fructidor an X (cahier of Tome LV, "FRUCTIDOR an 10"):', fmt(f1), 'to', fmt(f30))
    chk('1 fructidor an X', f1, dt.date(1802, 8, 19))
    chk('30 fructidor an X', f30, dt.date(1802, 9, 17))
    chk('5th complementary day an X', rep2greg(5, 13, 10), dt.date(1802, 9, 22))
    chk('1 vendemiaire an XI = day after', rep2greg(5, 13, 10) + dt.timedelta(days=1), START[11])
    for lab, d in [('10 Sept 1821', dt.date(1821, 9, 10)), ('22 July 1822', dt.date(1822, 7, 22)),
                   ('5 Aug 1802', dt.date(1802, 8, 5))]:
        print(lab, d.strftime('%A'))
    print('PASS' if not bad else 'FLAG: see above')
