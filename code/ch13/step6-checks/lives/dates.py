"""Weekdays of the dates of the chapter 13 lives (Gregorian; Russian dates are given in both styles).
Each row: (label, date, weekday claimed by the brief or by a source, or None).
Prints PASS on the last line when every claimed weekday matches."""
import datetime as dt
import sys

DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

ROWS = [
    ('Sadi Carnot born', (1796, 6, 1), 'Wednesday'),
    ('Sadi Carnot died', (1832, 8, 24), 'Friday'),
    ('Carnot, address of Polytechnique pupils', (1813, 12, 29), None),
    ('Carnot Lazare to son from Antwerp', (1814, 4, 12), None),
    ('Sadi lieutenant d etat-major (Notice p. 75)', (1819, 1, 20), None),
    ('Clapeyron born', (1799, 2, 26), 'Tuesday'),
    ('Clapeyron died', (1864, 1, 28), 'Thursday'),
    ('Clapeyron elected Academy (annales.org)', (1858, 3, 22), 'Monday'),
    ('Clapeyron memoir to Academy', (1832, 12, 31), 'Monday'),
    ('Lazare Carnot born', (1753, 5, 13), 'Sunday'),
    ('Lazare Carnot died', (1823, 8, 2), 'Saturday'),
    ('Hippolyte Carnot born', (1801, 10, 6), 'Tuesday'),
    ('Hippolyte Carnot died', (1888, 3, 16), 'Friday'),
    ('Hippolyte Carnot letter to Academy', (1878, 11, 30), 'Saturday'),
    ('Trevithick born', (1771, 4, 13), 'Saturday'),
    ('Trevithick died', (1833, 4, 22), 'Monday'),
    ('Woolf died', (1837, 10, 16), 'Monday'),
    ('Lame born', (1795, 7, 22), 'Wednesday'),
    ('Lame died', (1870, 5, 1), 'Sunday'),
    ('Giddy born', (1767, 3, 6), 'Friday'),
    ('Giddy died', (1839, 12, 24), 'Tuesday'),
    ('Watt patent granted', (1782, 3, 12), 'Tuesday'),
    ('Hippolyte Carnot born (6 April 1801 per ormes-artshistoire; brief says 6 Oct.)', (1801, 4, 6), None),
    ('Bibliographie de la France issue with Carnot entry (Hertz: 12 June 1824; issue head read)', (1824, 6, 12), 'Saturday'),
    ('Girard presents the book to the Academy (Hertz, DSB: 14 June 1824)', (1824, 6, 14), None),
    ('Girard report read (Hertz 28 July; DSB, Wikipedia, Bertrand 26 July 1824)', (1824, 7, 26), None),
    ('Girard report, Hertz date', (1824, 7, 28), None),
    ('Printer invoice of the book (Bertrand, Lemort: 2 June 1824)', (1824, 6, 2), None),
    ('Clement lesson 14 (Baudot notes, Cnum MS145): 20 Jan. 1825', (1825, 1, 20), 'Thursday'),
    ('Clement lecture of 25 Jan. 1825 (Wikipedia, Bertrand): not a lesson date in the Cnum table', (1825, 1, 25), None),
    ('Lazare Carnot burial at Magdeburg (chronology: 5 Aug. 1823)', (1823, 8, 5), None),
    ('Trevithick road locomotive Camborne Hill', (1801, 12, 24), None),
    ('Penydarren first run (Life of 1872: 21 Feb. 1804)', (1804, 2, 21), None),
    ('Clapeyron and Lame enter Russian service, new style (1/13 July 1820)', (1820, 7, 13), None),
]
# Calendar: Russia used the Julian calendar in 1820; 1 July (O.S.) is 13 July (N.S.), 12 days later in 1820.
# The weekday printed for 13 July 1820 is the weekday of 1/13 July 1820 in both styles (same day).

bad = 0
for label, (y, m, d), claim in ROWS:
    wd = DAYS[dt.date(y, m, d).weekday()]
    flag = ''
    if claim and claim != wd:
        flag = '  FLAG claimed %s' % claim
        bad += 1
    print('%-70s %04d-%02d-%02d %s%s' % (label, y, m, d, wd, flag))

# --- Clapeyron and Lame: more dates (rows printed with weekday)
EXTRA = [
    ('Clapeyron born, 26 Jan. 1799 (academie-arras, CTHS)', (1799, 1, 26)),
    ('Clapeyron marries Melanie Vasseur (academie-arras, Wikipedia)', (1834, 1, 7)),
    ('Georges Arthur Clapeyron born at Arras', (1834, 12, 1)),
    ('Chair of steam engines, Ecole des ponts et chaussees (annales.org)', (1844, 10, 2)),
    ('Officer of the Legion of Honour (academie-arras)', (1857, 8, 5)),
    ('Academy: Section lists candidates (CR 46 p. 545; seance of 15 March 1858)', (1858, 3, 15)),
    ('Clapeyron wife died (academie-arras)', (1852, 6, 6)),
    ('Chevalier of the Legion of Honour (academie-arras)', (1831, 1, 11)),
    ('Lame and Clapeyron: resignation oukase (Gouzevitch)', (1831, 10, 21)),
]
EXTRA += [
    ('Trevithick patent (DNB 24 Mar. 1802)', (1802, 3, 24)),
    ('Trevithick letter to Giddy from Penydarren (Life)', (1804, 2, 22)),
    ('Trevithick funeral (DNB 26 Apr. 1833)', (1833, 4, 26)),
    ('Gilbert waits at Tehidy (Life: 28 Dec.)', (1801, 12, 28)),
    ('Trevithick sails for Peru (DNB 20 Oct. 1816)', (1816, 10, 20)),
    ('Trevithick at Falmouth (DNB 9 Oct. 1827)', (1827, 10, 9)),
    ('Woolf baptised (DNB 4 Nov. 1766)', (1766, 11, 4)),
    ('Woolf patent No. 2726 (DNB 29 July 1803)', (1803, 7, 29)),
    ('Woolf patent No. 3346 (DNB 9 June 1810)', (1810, 6, 9)),
    ('Woolf died, Wikipedia 16 Oct. 1837', (1837, 10, 16)),
    ('Woolf died, DNB and Nature 26 Oct. 1837', (1837, 10, 26)),
    ('Giddy elected for Helston (DNB 26 May 1804)', (1804, 5, 26)),
    ('Giddy takes the name Gilbert (DNB 10 Dec. 1817)', (1817, 12, 10)),
    ('Giddy President of the Royal Society (DNB 30 Nov. 1827)', (1827, 11, 30)),
    ('Giddy President, Nature 1939 (6 Nov. 1827)', (1827, 11, 6)),
    ('Giddy buried (DNB 29 Dec. 1839)', (1839, 12, 29)),
    ('Clement died (DSB 21 Nov. 1841)', (1841, 11, 21)),
    ('Ordinance creating the Conservatoire chairs (25 Nov. 1819)', (1819, 11, 25)),
    ('Clement course opens (Cnum lesson 1: 6 Dec. 1824)', (1824, 12, 6)),
    ('Hippolyte Carnot born (BnF 6 Apr. 1801)', (1801, 4, 6)),
    ('Hippolyte Carnot minister: Executive Commission ends (FranceArchives 24 June 1848)', (1848, 6, 24)),
    ('Hippolyte Carnot minister: ends (Wikipedia fr 5 July 1848)', (1848, 7, 5)),
    ('Lazare Carnot elected Director (31 Oct. 1795)', (1795, 10, 31)),
    ('Lazare Carnot President of the Directory (30 Apr. 1796)', (1796, 4, 30)),
    ('Lazare Carnot, 18 fructidor an V (4 Sept. 1797)', (1797, 9, 4)),
    ('Lazare Carnot excluded from the Academy (21 Mar. 1816)', (1816, 3, 21)),
    ('Reech note, Comptes rendus 46 (seance 11 Jan. 1858)', (1858, 1, 11)),
    ('Laboulaye note, Comptes rendus 46 p. 773 (seance 19 Apr. 1858)', (1858, 4, 19)),
]
for label, (y, m, d) in EXTRA:
    print('%-70s %04d-%02d-%02d %s' % (label, y, m, d, DAYS[dt.date(y, m, d).weekday()]))

# Republican calendar: 1 vendemiaire an VII = 22 Sept 1798; 7 pluviose = month 5, day 7 -> 4*30 + 6 days later.
d0 = dt.date(1798, 9, 22) + dt.timedelta(days=4 * 30 + 6)
print('7 pluviose an VII =', d0, DAYS[d0.weekday()])
assert d0 == dt.date(1799, 1, 26)
# 18 fructidor an V: an V starts 22 Sept 1796; fructidor is month 12; 11 months of 30 days + 17 days.
d1 = dt.date(1796, 9, 22) + dt.timedelta(days=11 * 30 + 17)
print('18 fructidor an V =', d1, DAYS[d1.weekday()])
assert d1 == dt.date(1797, 9, 4)

# Russian dates are given by Gouzevitch as old style / new style: check that each pair is 12 days apart in 1820-1831.
PAIRS = [((1820, 7, 1), (1820, 7, 13)), ((1820, 9, 7), (1820, 9, 19)), ((1821, 6, 29), (1821, 7, 11)),
         ((1831, 9, 18), (1831, 9, 30)), ((1831, 11, 9), (1831, 11, 21)), ((1831, 11, 17), (1831, 11, 29)),
         ((1831, 11, 10), (1831, 11, 22)), ((1831, 11, 21), (1831, 12, 3))]
for os_, ns in PAIRS:
    gap = (dt.date(*ns) - dt.date(*os_)).days
    print('pair O.S.%s N.S.%s gap %d days %s' % (os_, ns, gap, 'ok' if gap == 12 else 'FLAG'))
    if gap != 12:
        bad += 1

# The table of lessons of Clement's course of 1824-25 (Cnum MS145, Baudot notes): lessons 1 to 17 and 18 onward.
lessons = [(1824, 12, 6), (1824, 12, 9), (1824, 12, 13), (1824, 12, 16), (1824, 12, 20), (1824, 12, 23),
           (1824, 12, 27), (1824, 12, 30), (1825, 1, 3), (1825, 1, 6), (1825, 1, 10), (1825, 1, 13),
           (1825, 1, 17), (1825, 1, 20), (1825, 1, 24), (1825, 1, 27), (1825, 1, 31)]
wds = sorted({DAYS[dt.date(*x).weekday()] for x in lessons})
print('weekdays of the 17 lesson dates:', wds)
assert wds == ['Monday', 'Thursday']
print('25 Jan. 1825 is a', DAYS[dt.date(1825, 1, 25).weekday()], '(not Monday or Thursday): not a lesson date')
print('FLAGS', bad)
print('PASS' if bad == 0 else 'FAIL')
sys.exit(0)
