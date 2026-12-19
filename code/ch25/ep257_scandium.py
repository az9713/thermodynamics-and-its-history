"""Reconstruct the oxide and sulfate weighings in Nilson and Cleve, 1879."""
from datetime import date, timedelta
from fractions import Fraction as F

checks = 0
def check(test):
    global checks
    assert test
    checks += 1

def close(x,s):
    check(abs(x-F(s)) < F(1,2*10**len(s.split('.')[1])))

def reduced(x,y):
    # x is mass of oxide, y mass of corresponding dry sulfate
    x,y=F(x),F(y)
    check(y>x>0)
    q = 80*x/(y-x)
    check((q+80)/q==y/x)
    return q

nilson = [(10238,16656,'127.62'), (10302,16758,'127.66'),
          (7070,11679,'122.72'), (7135,12014,'116.99'),
          (5129,8765,'112.85'), (3298,5791,'105.83')]
for x,y,s in nilson:
    q = reduced(F(x,10000),F(y,10000))
    close(q,s)
    print('Nilson',float(q))
close(2*q-32,'179.66')
close(2*q-32,'179.6647')
check(F(3,2)*(q-16)>130)
check(160 < 2*q-32 < 180)
check(118 < 160 < 180 < 234)
for x,y,exp,eq in [('0.5293','1.451','44.91','45.94'),('0.4479','1.2255','45.12','46.08')]:
    r = reduced(x,y)
    A = F(3,2)*(r-16)
    check(A == 120*F(x)/(F(y)-F(x))-24)
    check((2*A+48)/(2*A+288)==F(x)/F(y))
    close(A,exp)
    close(r,eq)
    print('Cleve',float(r), float(A))
    check(round(A)==45)
    if exp=='44.91':
        close(A,'44.9118')
    else:
        close(A,'45.1204')
check(F('45.12')-F('44.91')==F('0.21'))
check(F('0.4479')==F(4479,10000))
Q,H,B = map(F,['105.83','132','45.94'])
f=(1/Q-1/H)/(1/B-1/H)
check(0<f<1)
check(f/B+(1-f)/H == 1/Q)
close(f,'0.1320')
close(f*F('0.3298'),'0.04353')
close((1-f)/f,'6.58')
close((F('0.3298')-F('0.043'))/F('0.043'),'6.67')
check((1-f)/f < 7)
print('FLAG: binary mixture gives',float((1-f)/f),'vs reported 7 to 8.')
check(2*45+48==138 and 2*45+288==378)
check(45/3==15)
check(45-44==1 and F('3.8')-F('3.5')==F('0.3'))
close(F(100,44),'2.27')
close(F(3,35)*100,'8.57')
a,b,c = date(1879,3,24), date(1879,8,18), date(1879,8,19)
d = date(1879,8,31)+timedelta(days=12)
check((b-a).days==147 and (c-b).days==1 and (d-c).days==24)
check(d==date(1879,9,12))
check([x.weekday() for x in [a,b,c,d,date(1879,3,11),date(1882,11,30)]]==[0,0,1,4,1,3])
left=list(map(F,'7 9.4 11 12 14 16 19'.split()))
right=list(map(F,'23 24 27.4 28 31 32 35.5 39'.split()))
check(len(left+right)==15)
check([y-x for x,y in zip(left,right)]==list(map(F,'16 14.6 16.4 16 17 16 16.5'.split())))
print(checks,'checks')
print('PASS')
