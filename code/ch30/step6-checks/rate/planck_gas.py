# Planck, Ann. 31 (1887) 189-203: formulae (10)-(12) and the two tables, typed from the images
import math, sympy as sp
def mu(th,loga,logb,p): return 1/math.sqrt(1+10**(loga+logb/th)*p/th)
n2o4=[(26.7,.1996,.1996),(35.4,.2711,.2565),(39.8,.3131,.2923),(49.6,.4187,.4004),(60.2,.5441,.5284),(70.0,.6575,.6557),
 (80.6,.7633,.7661),(90.0,.8361,.8483),(100.1,.8922,.8922),(111.3,.9331,.9267),(121.5,.9566,.9623),(135.0,.9751,.9869)]
j2=[(855,.089,.086),(940,.145,.145),(1043,.238,.250),(1275,.523,.505),(1390,.662,.662),(1468,.740,.731),(1600,.838,None),(2000,.959,None)]
for name,rows,T0,la,lb,p in (("N2O4",n2o4,273.4,0.4210-9,2869,755.5),("J2",j2,273,0.6306-4,6380,727.7)):
    worst=0
    for t,c,o in rows:
        m=mu(T0+t,la,lb,p); worst=max(worst,abs(m-c))
        print(name,t,"calc %.4f printed %.4f obs %s"%(m,c,o))
    print(name,"max |mine-printed| = %.4f"%worst)
print("N2O4 at 22.5 C, 101 mm: %.3f (printed 0.428, observed Naumann 0.390)"%mu(273.4+22.5,0.4210-9,2869,101))
a=10**(0.6075-1); print("HJ: mu(350)=%.3f mu(440)=%.3f mu(inf)=%.3f"%(1/(1+a*10**(636.8/623)),1/(1+a*10**(636.8/713)),1/(1+a)))
# (11), n=2: root of (1-mu)/mu^2 = K
K=sp.symbols('K',positive=True); m=2/(1+sp.sqrt(1+4*K)); assert sp.simplify(((1-m)/m**2-K).subs(K,sp.Rational(7,3)))==0 or abs(float(((1-m)/m**2-K).subs(K,7/3)))<1e-12
# (10) from w1=w2
x,p,n=0.37,2.3,1.5
p1=n*x*p/(1+(n-1)*x); p2=(1-x)*p/(1+(n-1)*x)
lhs=n*math.log(p1)-math.log(p2)
rhs=n*math.log(n)+n*math.log(x)-math.log(1-x)+(n-1)*math.log(p)-(n-1)*math.log(1+(n-1)*x)
assert abs(lhs-rhs)<1e-12 and abs(x-p1/(p1+n*p2))<1e-12
print("PASS")
