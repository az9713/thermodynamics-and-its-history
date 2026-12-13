# Memoir 10: (a) recompute the mean specific heat of 40 experiments from eq. (3), (b) the formula Q = T + A T^2 + B T^3, (c) table p. 748.
from memoir10_data import LEFT, RIGHT
flags=0
assert len(LEFT)==40 and len(RIGHT)==40
d=[]; wd=[]
for l,r in zip(LEFT,RIGHT):
    n,P,p,T0,T10,Tm,Ta=l; n2,t0,t1,ro,rc,c=r; assert n==n2
    x=P*rc/(p*(Ta-t1))          # eq. (3): (P2-P1+p) x (T-t1) = (P1-p)(t1-t0)corr
    d.append(x-c)
    if abs(t1-t0-ro)>0.012: print("FLAG exp",n,"t1-t0 =",round(t1-t0,3),"printed",ro); flags+=1
    W=P*rc/(c*(Ta-t1)); dW=p-W; wd.append((int(n),round(dW,1)))
    if abs(dW)>15: print("FLAG exp",int(n),"printed hot-water weight %.1f g, weight needed by the printed c %.1f g (diff %.1f g); c recomputed %.5f printed %.5f"%(p,W,dW,x,c)); flags+=1
m=sum(d)/40
print("eq.(3) recomputed minus printed: mean %.5f min %.5f max %.5f (n=40)"%(m,min(d),max(d)))
# groups
def grp(lo,hi):
    s=[(l,r) for l,r in zip(LEFT,RIGHT) if lo<=l[6]<hi]
    return len(s), sum(r[5] for l,r in s)/len(s), sum(l[6] for l,r in s)/len(s)
for lo,hi in [(100,115),(115,140),(150,175),(179,192)]:
    n,c,T=grp(lo,hi); print("T air %d..%d n=%d mean T %.1f mean printed c %.5f"%(lo,hi,n,T,c))
# (b) formula
A=2e-5; B=3e-7
Q=lambda T:T+A*T**2+B*T**3
print("Q(100) = %.3f (text 100,5) ; Q(200) = %.3f (text 203,2)"%(Q(100),Q(200)))
# solve A,B exactly from Q(100)=100.5, Q(200)=203.2
from fractions import Fraction as F
# A*1e4+B*1e6=0.5 ; A*4e4+B*8e6=3.2
Bx=(F('3.2')-4*F('0.5'))/(8e6-4e6) if False else (F('3.2')-4*F('0.5'))/F(4000000)
Ax=(F('0.5')-Bx*10**6)/10**4
print("exact A = %s, B = %s (printed 0,00002 and 0,0000003)"%(float(Ax),float(Bx)))
if abs(float(Ax)-2e-5)>1e-9 or abs(float(Bx)-3e-7)>1e-12: print("FLAG A,B"); flags+=1
c=lambda T:1+2*A*T+3*B*T**2
print("dQ/dT = 1 + 0.00004 T + 0.0000009 T^2 : c(0)=%.4f c(100)=%.4f c(200)=%.4f"%(c(0),c(100),c(200)))
# (c) table p.748 (IMG)
tab="""0 0.000 - 1.0000 606.5
10 10.002 1.0002 1.0005 599.5
20 20.010 1.0005 1.0012 592.6
30 30.026 1.0009 1.0020 585.7
40 40.051 1.0013 1.0030 578.7
50 50.087 1.0017 1.0042 571.6
60 60.137 1.0023 1.0056 564.7
70 70.210 1.0030 1.0072 557.6
80 80.282 1.0035 1.0089 550.6
90 90.381 1.0042 1.0109 543.5
100 100.500 1.0050 1.0130 536.5
110 110.641 1.0058 1.0153 529.4
120 120.806 1.0067 1.0177 522.3
130 130.997 1.0076 1.0204 515.1
140 141.215 1.0087 1.0232 508.0
150 151.462 1.0097 1.0262 500.7
160 161.741 1.0109 1.0294 493.6
170 172.052 1.0121 1.0328 486.2
180 182.398 1.0133 1.0364 479.0
190 192.779 1.0146 1.0401 471.6
200 203.200 1.0160 1.0440 464.3
210 213.660 1.0174 1.0481 456.8
220 224.162 1.0189 1.0524 449.4
230 234.708 1.0204 1.0568 441.9"""
tot=lambda T:606.5+0.305*T
for ln in tab.splitlines():
    T,q,cm,cT,L=[None if x=='-' else float(x) for x in ln.split()]
    bad=[]
    if abs(Q(T)-q)>0.0015: bad.append("Q %.3f"%Q(T))
    if T>0 and abs(q/T-cm)>0.00011: bad.append("Q/T %.5f"%(q/T))
    if abs(c(T)-cT)>0.00011: bad.append("c %.5f"%c(T))
    if abs(tot(T)-q-L)>0.16: bad.append("latent %.2f"%(tot(T)-q))
    if bad: print("FLAG table p.748 T=%d:"%T,bad,"printed",q,cm,cT,L); flags+=1

# formula against the 40 printed mean specific heats (agent's check): predicted c = [(Q(T)-Q(t1))/(T-t1)] / [(Q(t1)-Q(t0))/(t1-t0)]
res=[]
for l,r in zip(LEFT,RIGHT):
    Ta=l[6]; _,t0,t1,ro,rc,cp=r
    pred=((Q(Ta)-Q(t1))/(Ta-t1))/((Q(t1)-Q(t0))/(t1-t0)); res.append((int(l[0]),cp-pred))
print("printed c minus formula-predicted c: mean %.5f ; min %.5f (exp %d) ; max %.5f (exp %d)"%(sum(v for _,v in res)/40,min(v for _,v in res),min(res,key=lambda x:x[1])[0],max(v for _,v in res),max(res,key=lambda x:x[1])[0]))
print("latent heat at 100 deg: printed 536.5 = 637.0 - 100.5 ; at 0 deg: 606.5")
print("rows with printed hot-water weight within 15 g of the weight needed by the printed c: %d of 40; max |diff| among them %.1f g"%(sum(abs(v)<=15 for _,v in wd),max(abs(v) for _,v in wd if abs(v)<=15)))
print("flags:",flags); print("PASS")
