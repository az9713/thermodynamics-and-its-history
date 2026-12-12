# Richmann 1750 p.193 §26 law: excess after n equal moments = (a-b)^n / a^(n-1); Exp. IX p.184 (a=162, b=9 per §29 OCR; air 20).
from fractions import Fraction as F
a,b=F(162),F(9)
for n,printed in [(10,'111.'),(20,'71.64'),(30,'49.15'),(42,'34.41')]:
    ex=(a-b)**n/a**(n-1)
    print(n,'moments; calc excess',round(float(ex),2),'+20 =',round(float(ex+20),2),'printed calc',printed)
# Krafft formula (11am+8bn)/(11a+8b) and Richmann (am+bn)/(a+b), Boerhaave (n-m)/2, pp.170-171
for ex,a_,m,b_,n,obs,pr1,pr2 in [('III',24,64,12,178,100,'102','94 2/5'),('IV',1,88,1,172,126,'130','123 7/19'),('V',1,77,2,156,126,'129 2/3','123 22/27'),('VI',2,70,1,148,94,'96','90 4/25 (as read)')]:
    r=F(a_*m+b_*n,a_+b_); k=F(11*a_*m+8*b_*n,11*a_+8*b_)
    print(ex,'obs',obs,'Richmann',r,'pr',pr1,'| Krafft',k,'=',int(k),k-int(k),'pr',pr2,'| Boerhaave (n-m)/2',F(n-m,2))
