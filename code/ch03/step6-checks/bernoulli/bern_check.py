# Checks of Bernoulli, Hydrodynamica 1738, Sectio X (pp. 201-204, 231-232)
import sympy as sp
from fractions import Fraction as F
import mpmath as mp
s,m,D,d,n,P,v=sp.symbols('s m D d n P v',positive=True)
# p201-202: first cause ratio natural:compressed = n : n/s^(2/3) -> s^(2/3):1
r1 = n/(n/s**sp.Rational(2,3))
print('first cause ratio', sp.simplify(r1))
# second cause: impacts reciprocally as mean surface distance; natural:compressed = 1/(D-d) : 1/(D s^(1/3)-d)
r2 = (1/(D-d))/(1/(D*s**sp.Rational(1,3)-d))
print('second cause', sp.simplify(r2))
comb = sp.simplify(r1*r2)
print('combined natural:compressed', comb)
# substitute d = D m^(1/3)
comb2 = sp.simplify(comb.subs(d, D*m**sp.Rational(1,3)))
print('with d=D m^(1/3):', comb2)
target = (s - (m*s*s)**sp.Rational(1,3))/(1-m**sp.Rational(1,3))
print('equals (s - cbrt(m s s))/(1 - cbrt m)?', sp.simplify(comb2-target)==0)
pi = P/target
print('pi =', sp.simplify(pi), ' m->0:', sp.limit(pi,m,0))
# check D:d = 1:cbrt(m): close-packed at lid position mn with mC=m (volume m of natural 1): centres distance D*cbrt(m) = d
print('touching condition D*m^(1/3) = d holds by definition')
# p203: P_nat = v^2 P ; compressed = (1-cbrt m)/(s-cbrt(m s s)) v^2 P ~ v^2 P/s
# p203 numbers
print('523/1000 =',F(523,1000), float(F(523,1000)))
print('100/76 =',F(100,76), float(F(100,76)))
print('hottest/boiling = 523/1000*100/76 =',F(523,1000)*F(100,76), float(F(523,1000)*F(100,76)), ' printed 2/3 =',float(F(2,3)))
print('Amontons 55/73 =',float(F(55,73)),' 3/4=',0.75)
print('p204 scale 6,4,3: 4/6=',F(4,6),' 3/6=',F(3,6))
print('p203 example 100->120 lb at density 1; 200->240 at density 2; increments 20,40 ratio',F(40,20))
# p206 correction factor 29*600/(28*500)
print('p206 (29*600)/(28*500)=',F(29*600,28*500),float(F(29*600,28*500)))
# p209: 66 feet per line: 66*12*12 lines
print('66 ped in lines =',66*12*12,' 1/9504=',1/9504)
print('p210: 0.000210 / 0.000105 =',0.000210/0.000105)
# p223: 2 1/3 ft *11000
print('p223 11000*7/3 =',F(11000*7,3), float(F(11000*7,3)))
# p231-232 vis viva: -p x + a p ln(a/(a-x)), p=2240
mp.mp.dps=30
def W(a,x,p=2240): return -p*x + a*p*mp.log(mp.mpf(a)/(a-x))
for a,x,pr in [(2,1,865),(3,2,2898),(360,359,3938000),(10000,9999,183913864)]:
    print(f'a={a} x={x}: computed {mp.nstr(W(a,x),12)}  printed {pr}')
print('quadruple elasticity: 4*3938000 =',4*3938000,' printed 15752000')
print('Hales via Bernoulli: 180 in^3 air from 1/2 in^3 coal ->', F(180,1)/F(1,2),' per unit volume; printed 360')
