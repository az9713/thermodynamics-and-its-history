# Recompute the 8 tables of Arrhenius, Z. phys. Chem. 4 (1889) 227-230. Data typed from the page images.
import math
K = 273.0  # he prints T as absolute temperature; 273 is checked against ber.1 below
def T(t): return t + K
# name: (t0, rho0, A, rows(t, obs, ber1, ber2 or None, bracketed))
S = {
 '1 Hood': (14,1.46,7695,[(10,1.00,1.00,1.00),(12,1.21,1.21,1.19),(14,1.46,1.46,1.43),(16,1.73,1.76,1.70),(18,2.11,2.11,2.04),(20,2.51,2.54,2.43),(22,2.96,3.02,2.91),(24,3.59,3.62,3.47),(28,5.08,5.08,4.96),(30,6.04,6.04,5.92),(32,7.15,7.11,7.07)]),
 '2 Warder': (7.2,1.92,5579,[(3.6,1.42,1.48,1.35),(5.5,1.68,1.70,1.64),(7.2,1.92,1.92,1.93),(11.0,2.56,2.51,2.63),(12.7,2.87,2.82,2.97),(19.3,4.57,4.38,4.57),(20.9,4.99,4.86,5.03),(23.6,6.01,5.78,5.91),(27.0,7.24,7.16,7.19),(28.4,8.03,7.81,7.79),(30.4,8.88,8.82,8.74),(32.9,9.87,10.24,10.11),(34.0,10.92,10.92,10.79),(35.0,11.69,11.60,11.46),(37.7,13.41,13.59,13.52)]),
 '3a Urech': (10,0.217,12800,[(1,0.434,0.491,None),(10,0.217,0.217,None),(20,1.00,1.01,None),(30,4.3,4.3,None),(40,14.6,16.5,None)]),
 '3b Spohr': (25,9.67,12820,[(25,9.67,9.67,None),(40,73.4,75.7,None),(45,139,144,None),(50,268,268,None),(55,491,491,None)]),
 '4 Hecht-Conrad': (6,354,9850,[(0,168,163,167),(6,354,354,345),(12,735,745,711),(18,1463,1519,1466),(24,3010,3010,3024),(30,6250,5807,6237)]),
 '5 MCA': (80,2.22,13280,[(80,2.22,2.22,None),(90,6.03,6.27,None),(100,17.3,16.7,None),(110,43.6,42.4,None),(120,105,102,None),(130,237,237,None)]),
 '6 NaMCA': (80,19.8,13060,[(70,8.22,6.73,8.18),(80,19.8,19.8,20.7),(90,49.9,54.9,52.5),(100,128,144,133),(110,305,359,338),(120,857,857,856),(130,2170,1950,2170)]),
 '7 DBS': (50,108,11110,[(15,4.2,3.6,3.9),(40,37.5,36,42.2),(50,108,108,109),(60,284,309,287),(70,734,809,734),(80,2000,2060,1880),(89.4,4540,4540,4580),(101,13800,11800,13800)]),
}
# his empirical formulas (ber.2)
def b2(n,t):
    if n=='1 Hood': return 1.00*1.093**(t-10)
    if n=='2 Warder': return 521.4/(62.5-t)-7.5
    if n=='4 Hecht-Conrad': return 0.001671*10**(0.0524*t)*1e5  # scale of the table: units of 1e-5
    if n=='6 NaMCA': return 10**(0.0404*t-5.91554)*1e4
    if n=='7 DBS': return 10**(0.0412*t-6.02219)*1e6
def pred(t,t0,r0,A): return r0*math.exp(A*(T(t)-T(t0))/(T(t0)*T(t)))
def fix(n,t,v):  # the misprint of row 3a t=1 (decimal place)
    return v/10 if (n=='3a Urech' and t==1) else v
def lsq(pts):
    x=[1/T(t) for t,r in pts]; y=[math.log(r) for t,r in pts]
    mx=sum(x)/len(x); my=sum(y)/len(y)
    b=sum((a-mx)*(c-my) for a,c in zip(x,y))/sum((a-mx)**2 for a in x)
    c=my-b*mx
    res=[yy-(c+b*xx) for xx,yy in zip(x,y)]
    se=math.sqrt(sum(r*r for r in res)/(len(x)-2)/sum((a-mx)**2 for a in x))
    return -b, se, math.sqrt(sum(r*r for r in res)/len(res))
out={}
for n,(t0,r0,A,rows) in S.items():
    print(f'\n== {n}: t0={t0} rho0={r0} A={A}')
    dev1=[];dev2=[]
    for t,o,b,e in rows:
        o=fix(n,t,o); b=fix(n,t,b)
        c=pred(t,t0,r0,A)
        s=f't={t:6} obs={o:<9g} ber1={b:<9g} mine={c:<10.4g} print-mine={100*(b-c)/c:+.2f}%  obs-ber1={o-b:+.4g} ({100*(o-b)/b:+.2f}%)'
        if e is not None:
            m=b2(n,t); s+=f' | ber2={e} mine={m:.4g} ({100*(e-m)/m:+.2f}%)'
            dev2.append(math.log(o/e))
        dev1.append(math.log(o/b)); print(s)
    pts=[(t,fix(n,t,o)) for t,o,b,e in rows]
    a,se,rms=lsq(pts)
    rm=lambda d:math.sqrt(sum(x*x for x in d)/len(d))
    print(f' least squares A={a:.0f} +- {se:.0f} (rms ln {rms:.4f}); his table rms ln(obs/ber1)={rm(dev1):.4f}' + (f'; rms ln(obs/ber2)={rm(dev2):.4f}' if dev2 else ''))
    out[n]=(a,se,rm(dev1),rm(dev2) if dev2 else None)
    # A from the two bracketed anchors
    anc={'1 Hood':(14,28),'2 Warder':(7.2,34.0),'3a Urech':(10,30),'3b Spohr':(25,50),'4 Hecht-Conrad':(6,24),'5 MCA':(80,130),'6 NaMCA':(80,120),'7 DBS':(50,89.4)}[n]
    d=dict(pts); t1,t2=anc
    Aa=math.log(d[t2]/d[t1])/(1/T(t1)-1/T(t2)); print(f' A from anchors {anc}: {Aa:.0f}')
    out[n]+=(Aa,)
print()
print('5771*ln10 =',round(5771*math.log(10),1))
for n,v in out.items(): print(n, 'A printed',S[n][2],'anchors',round(v[4]),'lsq',round(v[0]),'+-',round(v[1]),'rms1',round(v[2],4),'rms2',v[3] and round(v[3],4))
# temperature at which formula (1) gives the printed 3.6 in set 7, row 1
lo,hi=0.0,40.0
for _ in range(60):
    m=(lo+hi)/2
    lo,hi=(m,hi) if pred(m,50,108,11110)<3.6 else (lo,m)
print('set 7: ber1=3.6 needs t =',round(lo,2)); print('set 7 ber2 at 15.0 =',round(b2('7 DBS',15),2))
# Etudes p. 112 prints 60,2 and 70,1 deg where Arrhenius prints 60 and 70; he computed with the former
for t,b1,e2 in ((60.2,309,287),(70.1,809,734),(80,2060,1880)):
    print(f'set 7 at {t}: formula(1) {pred(t,50,108,11110):.1f} printed {b1}; van t Hoff fit {b2("7 DBS",t):.1f} printed {e2}')
assert abs(pred(60.2,50,108,11110)-309)<1.0 and abs(pred(70.1,50,108,11110)-809)<1.5
assert abs(pred(80,50,108,11110)-2060)>40   # one row stays unexplained
# recorded discrepancies
assert abs(pred(1,10,0.217,12800)-0.0491)<0.0002          # 3a row t=1 printed 0.491 = 0.0491 misprint
assert abs(pred(15,50,108,11110)-3.6)>1.5                   # set 7, first row does not follow at t=15.0
assert abs(5771*math.log(10)-13280)<15
assert out['1 Hood'][2]<out['1 Hood'][3] and out['2 Warder'][2]>0
print('PASS')
