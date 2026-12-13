import sys; sys.path.insert(0,'.')
from fractions import Fraction as F
from series_data import *
def m(l): return sum(F(x) for x in l)/len(l)
for name,l,pm in (('S4 p1',S4_p1,S4_p1_mean),('S4 p2',S4_p2,S4_p2_mean),('S4 six',S4_p1+S4_p2,S4_six),('S5',S5,S5_mean)):
    d=m(l)-F(pm); print(name,'mean',float(m(l)),'printed',pm,'diff',float(d))
    if abs(d)>F(1,100000): print('FLAG',name)
# table of the five series and the overall comparison (printed means)
means={'S1':S1['printed_mean'],'S2':S2_printed_mean,'S3':S3_general,'S4':S4_six,'S5':S5_mean}
for k,v in means.items(): print(k,'1+100a=',v,'alpha=',float((F(v)-1)/100),' 1/alpha=',float(100/(F(v)-1)))
print('S5 minus mean of S1..S4 (printed):',float(F(S5_mean)-sum(F(means[k]) for k in ('S1','S2','S3','S4'))/4))
# Regnault's later adoption: 0.003665 and 0.003670
for a in ('0.003665','0.003670','0.003661'):
    print('1/%s ='%a, float(1/F(a)), 'exact fraction', 1/F(a))
m5=sum(F(v) for v in means.values())/5; m4=sum(F(means[k]) for k in ('S1','S2','S3','S4'))/4
print('mean of five printed means',float(m5),' mean of first four',float(m4),' alpha',float((m4-1)/100))
print('PASS')
