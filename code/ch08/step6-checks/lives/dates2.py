"""Republican-calendar checks of dates printed by Grimaux 1888 and Guizot 1859. Prints FLAG lines for differences; PASS last."""
import datetime as D
from dates import rep_to_greg, rep
checks = [
    ('Seguin letter 30 messidor an IV, printed as 18 Jul 1796 (Grimaux p. 332)', (30, 'messidor', 4), D.date(1796, 7, 18)),
    ('Cuvier letter 22 fructidor an III, printed as 9 Aug 1805 (Grimaux p. 334 IMG)', (22, 'fructidor', 3), D.date(1805, 8, 9)),
    ('same date read as 22 fructidor an XIII', (22, 'fructidor', 13), D.date(1805, 8, 9)),
]
for lab, (d, m, y), printed in checks:
    g = rep_to_greg(d, m, y)
    print(lab)
    print('   computed Gregorian:', g, g.strftime('%A'), '| printed:', printed, '|', 'same' if g == printed else 'FLAG differs by %d days' % (g - printed).days)
print('9 Aug 1805 is', rep(D.date(1805, 8, 9)))
print('22 Oct 1805 (Guizot, Grimaux) is', rep(D.date(1805, 10, 22)), D.date(1805, 10, 22).strftime('%A'))
print('24 Oct 1805 (Rumford letters) is', rep(D.date(1805, 10, 24)), D.date(1805, 10, 24).strftime('%A'))
print('an XII (Grimaux "an XII (1805)") runs', rep_to_greg(1, 'vendemiaire', 12), 'to', rep_to_greg(1, 'vendemiaire', 13) - D.timedelta(days=1))
print('Marriage 24 Oct 1805 to separation 30 Jun 1809:', (D.date(1809, 6, 30) - D.date(1805, 10, 24)).days, 'days =', round((D.date(1809, 6, 30) - D.date(1805, 10, 24)).days / 365.25, 2), 'years')
print('Rumford d. 21 Aug 1814 to Marie-Anne d. 10 Feb 1836:', round((D.date(1836, 2, 10) - D.date(1814, 8, 21)).days / 365.25, 2), 'years (Ellis p. 576 says "nearly twenty-two")')
print('Separation 30 Jun 1809 to 10 Feb 1836:', round((D.date(1836, 2, 10) - D.date(1809, 6, 30)).days / 365.25, 2), 'years (Guizot: "pendant vingt-sept ans")')
print('Marie-Anne age at marriage to Lavoisier 16 Dec 1771 (b. 20 Jan 1758):', (D.date(1771, 12, 16) - D.date(1758, 1, 20)).days / 365.25)
print('PASS')
