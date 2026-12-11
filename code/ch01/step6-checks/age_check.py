# Age checks with exact calendar arithmetic. Julian dates are used as printed (OS); both ends in the same calendar, so differences hold.
from datetime import date
def ymd(a,b):
    y=b.year-a.year; m=b.month-a.month; d=b.day-a.day
    if d<0:
        m-=1
        import calendar
        pm=b.month-1 or 12; py=b.year if b.month>1 else b.year-1
        d+=calendar.monthrange(py,pm)[1]
    if m<0: y-=1; m+=12
    return y,m,d
# Hooke: born 18 July 1635, died 3 March 1702/3 (OS year 1702, NS 1703). Waller prints 67 years 7 months 13 days.
print('Hooke', ymd(date(1635,7,18), date(1703,3,3)))
# Boyle: born 25 Jan 1626/7 (Birch: 1626-7), died 30 Dec 1691. Birch prints aged 64.
print('Boyle', ymd(date(1627,1,25), date(1691,12,30)))
print('Boyle if born 25 Jan 1626', ymd(date(1626,1,25), date(1691,12,30)))
# Boyle at Oxford 1654-06 to 1668-04 (Birch): months
print('Boyle at Oxford', ymd(date(1654,6,30), date(1668,4,1)))
