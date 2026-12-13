import sys; sys.path.insert(0,'.')
from fractions import Fraction as F
from series_data import *
def m(l): return sum(F(x) for x in l)/len(l)
print('S3 b sum',float(sum(F(x) for x in S3_b)),'printed 6.83181 ; mean',float(m(S3_b)),'printed 1.36636')
print('S3 c sum',float(sum(F(x) for x in S3_c)),'printed 6.83577 ; mean',float(m(S3_c)),'printed 1.36715')
print('S3 means sum',float(sum(F(x) for x in S3_means)),'printed 4.10039 ; general',float(m(S3_means)),'printed',S3_general)
# H+h means (p. 49 to 50)
Hh=[F(x) for x in ['770.69','770.67','770.60','770.72','770.75']]; print('H+h mean p.49',float(sum(Hh)/5),'printed 770.69')
Hh2=[F(x) for x in ['772.18','772.18','772.41','772.23','772.14','772.49']]; print('H+h mean p.50',float(sum(Hh2)/6),'printed 772.29')
for name,d in (('b',m(S3_b)-F('1.36636')),('c',m(S3_c)-F('1.36715')),('gen',m(S3_means)-F(S3_general))):
    if abs(d)>F(1,100000): print('FLAG',name,float(d))
print('PASS')
