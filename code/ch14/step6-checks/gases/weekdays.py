import datetime
D=[(1853,4,18),(1856,9,1),(1853,5,2),(1853,4,25),(1841,4,12),(1841,12,13),(1840,1,1),(1870,1,1),(1862,1,1)]
for y,m,d in D: print(y,m,d,datetime.date(y,m,d).strftime('%A'))
# Intro numbers
from fractions import Fraction as F
print(653-637, F(16,653), float(F(653,16)), 653-619, float(F(653,34)))
print("PASS")
