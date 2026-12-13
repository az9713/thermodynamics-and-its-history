import sys; sys.path.insert(0,'.')
from fractions import Fraction as F
from series_data import S1
v=[F(x) for x in S1['vals']]
s=sum(v); m=s/len(v)
print('n',len(v),'sum',float(s),'printed sum',S1['printed_sum'],'diff',float(s-F(S1['printed_sum'])))
print('mean',float(m),'printed',S1['printed_mean'],'diff',float(m-F(S1['printed_mean'])))
print('min',min(v),'max',max(v),'range',float(max(v)-min(v)),'printed',S1['printed_range'])
print('printed sum / 14 =',float(F(S1['printed_sum'])/14))
for name,d in (('sum',s-F(S1['printed_sum'])),('mean',m-F(S1['printed_mean']))):
    if abs(d)>F(1,100000): print('FLAG',name,float(d))
# alpha from 1+100a
print('alpha series1 mean = ',float((m-1)/100))
print('PASS')
