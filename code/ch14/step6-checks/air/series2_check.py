import sys; sys.path.insert(0,'.')
from fractions import Fraction as F
from series_data import *
v=[F(x) for x in S2_collected]
print('n',len(v),'mean (list p.43)',float(sum(v)/len(v)),'printed',S2_printed_mean)
w=list(v); w[7]=F(S2_table_exp8)
print('mean with exp8 = 1.36691 (table p.41)',float(sum(w)/len(w)))
d=sum(v)/len(v)-F(S2_printed_mean)
print('diff list-mean vs printed',float(d))
print('FLAG p.41 table exp 8 prints 1.36691; p.43 list prints 1.36591' )
d2=sum(w)/len(w)-F(S2_printed_mean); print('diff table-mean vs printed',float(d2))
if abs(d)>F(1,100000): print('FLAG mean')
print('series 2 mean minus series 1 printed mean', float(F(S2_printed_mean)-F(S1['printed_mean'])))
print('PASS')
