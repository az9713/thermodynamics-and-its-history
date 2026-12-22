# Hood, Phil. Mag. (5) 20 (1885) 323-328: Tables I and II, typed from the page images (pp. 326, 327)
import math
T=[10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,28,30,32]
b=[3327.8,3025,2752.9,2503,2282.7,2055.7,1920.8,1733,1577.4,1452.6,1325.4,1216.8,1123,1002.3,924.5,869,654.8,551.2,465.3]
obs=[1.00,1.10,1.21,1.33,1.46,1.62,1.73,1.92,2.11,2.29,2.51,2.73,2.96,3.32,3.59,3.83,5.08,6.04,7.15]
calc=[None,1.09,1.19,1.31,1.43,1.56,1.70,1.86,2.04,2.23,2.43,2.66,2.91,3.18,3.47,3.80,4.96,5.92,7.07]
ratio=[1.100,1.098,1.099,1.096,1.110,1.070,1.109,1.098,1.086,1.096,1.089,1.083,1.120,1.084,1.064,1.099,1.090,1.088]
print("b10/b - printed rate, max abs %:", max(abs(b[0]/x/o-1)*100 for x,o in zip(b,obs)))
for i in range(1,len(T)):
    r=(b[i-1]/b[i])**(1/(T[i]-T[i-1]))
    if abs(r-ratio[i-1])>0.0015: print("ratio differs",T[i],round(r,4),ratio[i-1])
    h=1.093**(T[i]-10)
    if abs(h-calc[i])>0.006: print("calc differs",T[i],round(h,3),calc[i])
print("mean of 18 printed ratios",sum(ratio)/18, "; per-degree from end points",(b[0]/b[-1])**(1/22))
def rms(f): return math.sqrt(sum(math.log(o/f(t))**2 for t,o in zip(T,obs))/len(T))
x=[1/(t+273) for t in T]; y=[math.log(o) for o in obs]
def fit(x,y):
    n=len(x); mx=sum(x)/n; my=sum(y)/n; sx=sum((a-mx)**2 for a in x)
    s=sum((a-mx)*(c-my) for a,c in zip(x,y))/sx; a0=my-s*mx
    se=math.sqrt(sum((c-a0-s*a)**2 for a,c in zip(x,y))/(n-2)/sx); return s,a0,se
s,a0,se=fit(x,y); print("all 19 rows: A=%.0f +- %.0f, rms %.4f"%(-s,se,rms(lambda t:math.exp(a0+s/(t+273)))))
s2,c0,se2=fit(T,y); print("all 19 rows: exp in t, factor per degree %.4f, rms %.4f"%(math.exp(s2),rms(lambda t:math.exp(c0+s2*t))))
print("Arrhenius (1) 1.46,14,7695 on 19 rows rms %.4f"%rms(lambda t:1.46*math.exp(7695*(t-14)/(287*(t+273)))))
print("Hood 1.093 on 19 rows rms %.4f"%rms(lambda t:1.093**(t-10)))
used=[10,12,14,16,18,20,22,24,28,30,32]; print("rows Arrhenius omits",[t for t in T if t not in used])
# Table III: n in ((t+n)/(10+n))**2 = rho
ns=[(t,(math.sqrt(o)*10-t)/(1-math.sqrt(o))) for t,o in zip(T[1:],obs[1:])]
print("Table III n recomputed",[(t,round(n,1)) for t,n in ns])
print("PASS")
