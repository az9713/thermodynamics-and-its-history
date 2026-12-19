"""Dates from the four chapter 25 reports. Years alone do not fix weekdays."""
from datetime import date, timedelta

# O = Julian printed date, N = Gregorian. L + page = Dobrotin et al. 1984.
data = """1820-01-20 N de Chancourtois, birth (H)
1829-09-05 N Odling, birth (H)
1830-08-19 N Meyer, birth (H)
1834-01-27 O Mendeleev, birth (R)
1837-11-26 N Newlands, birth (H)
1838-04-18 N Lecoq, birth (H)
1838-12-26 N Winkler, birth (H)
1840-05-27 N Nilson, birth (H)
1856-10-10 O Mendeleev, St Petersburg master’s degree (R)
1857-01-09 O Mendeleev, docent (R)
1859-01-09 O Overseas assignment (R)
1859-05-22 N Heidelberg arrival L59
1860-09-03 N Karlsruhe opens (chapter 21)
1860-09-05 N Karlsruhe ends (chapter 21)
1860-09-07 O Letter to Voskresenskii (Gordin n. 15)
1861-02-19 N Leaves Heidelberg L73
1862-04-07 N de Chancourtois CR 54, 757
1862-04-14 N Deville CR 54, F4
1862-04-21 N de Chancourtois CR 54, 840
1862-05-05 N de Chancourtois CR 54, 967
1863-02-07 N Newlands CN 7, 70 reprint
1864-01-01 O Technological Institute chair (R)
1864-01-01 O University staff docent (R)
1864-07-30 N Newlands CN 10, 59 reprint
1864-08-08 N Newlands letter CN 10, 94 reprint
1864-08-20 N CN 10, 94 issue
1865-02-27 O Election in physical chemistry (R)
1865-08-08 N Newlands letter CN 12, 83
1865-08-18 N CN 12, 83 issue
1865-08-25 N CN 12, 94 issue
1865-12-31 O Technical chemistry (R)
1866-03-01 N Chemical Society, Newlands
1866-03-09 N CN 13, 113 report
1866-03-14 N Newlands reply signed
1866-03-16 N CN 13, 130 issue
1867-04-15 N Paris, Kekulé L90
1867-10-18 O Transfer to chemistry chair (R)
1868-02-01 O Draft statutes read L107
1868-02-15 O Founders approve statutes L107
1868-10-26 O Society statutes approved L108
1868-11-06 O First meeting L108
1869-01-09 O Printer contract meeting, minutes p. 35
1869-02-10 O Permission for journal, minutes p. 35
1869-02-15 O Leave application L109
1869-02-17 O Intended start of leave L109
1869-02-17 O Manuscript date per L109
1869-03-01 O Alleged circulation L110, disputed
1869-03-01 O Leaves for inspection L110
1869-03-06 O Society meeting, minutes p. 35
1869-03-12 O Returns to Petersburg L110
1869-03-20 O Dairy report L110
1869-03-28 O Printer bill, Druzhinin via table
1869-04-03 O Savchenkov on Odling L110
1869-04-05 O Russian paper footnote p. 76
1869-05-08 O Publication upper bound per Druzhinin
1869-08-23 O Moscow congress per table
1875-08-27 N Lecoq observation CR 81, 493
1875-08-29 N Date inferred from day before yesterday, predict
1875-08-30 N Sealed note entered
1875-09-20 N Note opened CR 81, 493
1875-11-22 N Mendeleev CR 81, 969
1875-12-06 N Lecoq CR 81, 1105
1876-03-06 N Lecoq note deposited CR 82, 1037
1876-05-01 N Gallium density CR 82
1876-09-18 N Gallium density CR 83
1877-09-06 N Conversation including Cleve L167
1879-01-11 O Samples from Lecoq shown L189
1879-03-24 N Arrival in Rome L190
1879-03-24 N Nilson, CR 88, 645
1879-03-25 N Cannizzaro introductions L190
1879-08-18 N Cleve, CR 89, 419
1879-08-19 N Cleve to Mendeleev L191
1879-08-31 O Reply draft L199
1880-04-04 O Mendeleev priority reply written L205
1880-04-30 N Meyer, Chemical News 41, 203 via Gordin n. 45
1882-11-30 N Royal Society anniversary meeting 301, 329
1883-01-11 N Meyer portrait on mount ch21
1884-04-17 N Nilson on beryllium L242
1884-04-16 O Reply L242
1884-05-23 N Nilson asks return of sample L243
1884-09-14 O Answer to Nilson L243
1886-02-06 N Germanium discovery L248
1886-02-25 N Richter to Winkler JPC 182
1886-02-14 O Mendeleev to Winkler per Winkler JPC 183
1886-02-26 N Winkler to Mendeleev L248
1886-02-27 N Meyer to Winkler JPC 183
1886-02-15 O Cadmium analogy letter per L248, date flag
1886-02-17 O Telegram to Winkler L249
1886-03-05 N Winkler on argyrodite L249
1886-02-28 O Thanks for argyrodite L249
1886-03-07 O Argyrodite shown L249
1886-04-17 N Winkler, further properties L250
1886-04-09 O Reply on sulfides L250
1886-05-20 N Newlands, Chemical Society, JPC 196
1886-11-14 N de Chancourtois, death (H)
1889-06-04 N Faraday lecture retrospective
1906-09-02 O Autobiographical notes begun, 13 day offset"""

def events():
    for line in data.splitlines():
        ds, style, label = line.split(' ', 2)
        d = date.fromisoformat(ds)
        assert style in ('N', 'O')
        os = style == 'O'
        shift = (13 if d.year > 1900 else 12) if os else 0
        ns = d + timedelta(days=shift)
        if os:
            a = (14-d.month)//12
            y, m = d.year+4800-a, d.month+12*a-3
            j = d.day + (153*m+2)//5 + 365*y + y//4 - 32083
            assert ns.toordinal() == j-1721425
        weekday = 'Mon Tue Wed Thu Fri Sat Sun'.split()[ns.weekday()]
        assert weekday == 'Sun Mon Tue Wed Thu Fri Sat'.split()[ns.toordinal()%7]
        yield ns, weekday, ds if os else '', label

if __name__ == '__main__':
    rows = list(events())
    for ns,w,os,l in rows:
        print(ns,w,os or '-',l)
    for d,iso,w in [('1834-01-27','1834-02-08','Sat'),('1869-02-17','1869-03-01','Mon'),
                    ('1869-03-06','1869-03-18','Thu'),('1886-02-14','1886-02-26','Fri'),
                    ('1886-02-17','1886-03-01','Mon')]:
        assert any(d==os and str(ns)==iso and day==w for ns,day,os,_ in rows)
    print('FLAG: Winkler 14 Feb OS, Letopis cadmium analogy 15 Feb OS. Keep separate.')
    print('PASS')
