# Weekday and interval checks for ch14-lives.md. Last line: PASS.
import datetime as d
D = d.date
want = {  # date: weekday stated in the report
    D(1810,7,21):'Saturday', D(1840,7,6):'Monday', D(1840,12,11):'Friday',
    D(1841,4,12):'Monday', D(1841,4,21):'Wednesday', D(1844,4,1):'Monday',
    D(1844,7,22):'Monday', D(1845,1,20):'Monday', D(1845,3,3):'Monday',
    D(1845,3,5):'Wednesday', D(1847,9,14):'Tuesday', D(1856,9,1):'Monday',
    D(1871,1,19):'Thursday', D(1877,12,24):'Monday', D(1878,1,19):'Saturday',
    D(1878,1,21):'Monday', D(1878,1,22):'Tuesday', D(1881,3,14):'Monday',
    D(1910,12,18):'Sunday'}
for k, v in want.items():
    got = k.strftime('%A'); print(k, got); assert got == v, (k, got, v)
print('Buzenval to death of father:', (D(1878,1,19)-D(1871,1,19)).days, 'days')
assert (D(1878,1,19)-D(1871,1,19)).days == 2557
age = (D(1840,7,6)-D(1810,7,21)).days; print('days at election', age)
assert age == 10943
print('1841-12-13 to 1844-04-01:', (D(1844,4,1)-D(1841,12,13)).days)
print('PASS')
