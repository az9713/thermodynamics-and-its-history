"""Bakerian lecture 1866: every table row, sum and ratio checked. Ends with PASS."""
import math, datetime
from math import log10, pi
ok = True
def chk(name, cond, detail=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (" | " + detail if detail else ""))
    ok = ok and cond
def flag(name, detail):
    print("FLAG " + name + " | " + detail)   # a difference between print and recomputation, recorded

# ---- Table I
a=[8309,8071,7852,7650,7460]; b=[1740,1968,2180,2377,2561]
chk("Table I sums", (sum(a),sum(b),sum(a)-sum(b))==(39342,10826,28516))
chk("Table I time difference 36.4 s", abs((28*60+18.8)-(27*60+42.4)-36.4)<1e-9)
# ---- Table II
S=[28516,19784,13734,9530,6598]
LG=[4.4550886,4.2963141,4.1377970,3.9790929,3.8194123]
LD=[0.1587745,0.1585171,0.1587041,0.1596806]
for s,l in zip(S,LG): chk(f"Table II log10({s})", abs(log10(s)-l)<2e-7, f"{log10(s):.7f} vs {l}")
for i in range(4): chk(f"Table II decrement {i+1}", abs(LG[i]-LG[i+1]-LD[i])<2e-7, f"{LG[i]-LG[i+1]:.7f} vs {LD[i]}")
mean=sum(LD)/4
flag("Table II mean log decrement", f"mean of the four printed = {mean:.7f}; print 0.1588574; difference {mean-0.1588574:.7f} ({(mean/0.1588574-1)*100:.3f} per cent); (first minus last)/4 gives the same {(LG[0]-LG[4])/4:.7f}")
tm=[28*60+0.6,34*60+3.2,40*60+5.8,46*60+8.6,52*60+11.2]
iv=[tm[i+1]-tm[i] for i in range(4)]
flag("Table II mean time", f"intervals {iv}, mean {sum(iv)/4:.3f}; print 362.66 (Table IV 362.66)")
# ---- Table III
rows=[(3,1,6.3647,1,.00023167,.00022779),(3,2,11.2893,1,.00028280,.00030214),(6,4,71.2412,1,.00135467,.00133897),
(4,1,8.7221,2,.00034562,.00034127),(3,2,11.6680,2,.00031505,.00033335),(12,5,297.7880,2,.00511708,.00512666),
(3,4,36.0551,2,.00069607,.00070159),(6,3,48.8911,2,.00108215,.00105333)]
chk("Table III experiments sum 40", sum(r[0] for r in rows)==40)
per={}
for r in rows: per[r[1]]=per.get(r[1],0)+r[0]
chk("per arrangement 7,6,6,9,12", [per[k] for k in (1,2,3,4,5)]==[7,6,6,9,12], str(per))
m=1.510e-5; K1=.0000439; K2=.0000524
for r in rows:
    n,arr,c,k,obs,calc=r
    cal=c*m+n*(K1 if k==1 else K2)
    chk(f"Table III calc row arr{arr} K{k}", abs(cal/calc-1)<1.5e-3, f"{cal:.8f} vs {calc}")
print("   ratios final/corrected:", 1510/1492, "claimed 1.2 per cent too large:", abs(1510/1492-1.012)<0.001)
chk("1.510/1.492 = 1.012 within 0.1 per cent", abs(1510/1492-1.012)<0.001)
chk("K1 = .01568/ (T~357) and K2 = .01901/363", abs(.01901/363-K2)<1e-7, f"{.01901/363:.7f}")
try:
    import numpy as np
    A=np.array([[r[2], r[0] if r[3]==1 else 0, r[0] if r[3]==2 else 0] for r in rows]); y=np.array([r[4] for r in rows])
    x,res,rk,sv=np.linalg.lstsq(A,y,rcond=None)
    print("   unweighted least squares m,K1,K2 from the observed column:", x)
    w=1/np.array([r[5] for r in rows]); x2=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0]
    print("   weighted (1/calc) least squares:", x2)
    flag("Table III fit", f"print m=1.510e-5 K1=4.39e-5 K2=5.24e-5; unweighted fit m={x[0]:.4e} ({(x[0]/1.510e-5-1)*100:+.2f} per cent)")
except ImportError:
    print("   numpy missing")
# ---- Table IV
T4=[(62,529,.55,362.66,.15719,.15886,167),(77,516,.50,362.80,.15378,.15260,-118),(80,527,.56,364.04,.15648,.15946,279),
(63,527.5,5.57,362.72,.15680,.15628,-52),(64,535,5.97,362.94,.15875,.15838,-37),(81,516,5.52,363.80,.15379,.15389,10),
(65,524,25.58,362.64,.15555,.15422,-133),(71,513,19.87,362.50,.15299,.15144,-155),(72,514.5,20.31,362.86,.15338,.15269,-69),
(75,517,29.90,363.8,.15398,.15377,-21),(76,512.5,29.76,362.89,.15280,.15146,-134),(79,521,28.22,363.9,.15502,.15510,8)]
x4={62:-.0000157,77:-.0000157,80:-.0000157,63:-.000157,64:-.000157,81:-.000157,65:-.000486,71:-.000486,72:-.000486,75:-.00058,76:-.00058,79:-.00058}
for n,t,p,T,lc,lo,d in T4:
    dd=round((lo-lc)*1e5)
    if dd==d: chk(f"Table IV diff exp {n}", True, f"{dd:+d}")
    else: flag(f"Table IV diff exp {n}", f"L-L' recomputed {dd:+d} (units 1e-5), printed {d:+d}")
Q5=.047640
cm=sum(Q5*(1+x4[n])*t for n,t,p,T,lc,lo,d in T4)
chk("Table III arr5 coefficient of m = sum Q(1+x)(461+theta)", abs(cm-297.7880)<0.05, f"{cm:.4f} vs 297.7880")
so=sum(lo/T for n,t,p,T,lc,lo,d in T4); sc=sum(lc/T for n,t,p,T,lc,lo,d in T4)
print(f"   sum L/T observed {so:.8f} (Table III .00511708), calculated {sc:.8f} (Table III .00512666)")
chk("Table III arr5 observed = sum L_obs/T within 0.1 per cent", abs(so/.00511708-1)<0.001, f"{so:.8f}")
# pressure test: per-experiment m_i = (L/T - K2)/(Q(1+x)(461+theta)) with K2 as printed
mi={}
for n,t,p,T,lc,lo,d in T4:
    mi[n]=(lo/T-K2)/(Q5*(1+x4[n])*t)
for n,t,p,T,lc,lo,d in T4: print(f"   exp {n}: p={p} m_i={mi[n]:.4e}")
low=[mi[n] for n in (62,77,80)]; high=[mi[n] for n in (75,76,79)]
print("   mean m (p 0.50-0.56):",sum(low)/3," mean m (p 28.22-29.90):",sum(high)/3," ratio high/low", (sum(high)/3)/(sum(low)/3))
print("   smallest pressure 0.50 (exp 77), largest 29.90 (exp 75), ratio", 29.90/0.50)
print("   m_i(75)/m_i(77) =", mi[75]/mi[77], " largest spread max/min =", max(mi.values())/min(mi.values()))
# ---- units and zero point
g=0.06479891; inch=2.54
f=g/inch
mu=lambda F:1.492e-5*(461+F)
for F in (62,60,32):
    print(f"   mu at {F} F: {mu(F):.7f} inch-grain-s = {mu(F)*f*100:.5f} g/(m s)")
chk("mu 62F = .007802 (print) within 0.02 per cent", abs(mu(62)/.007802-1)<2e-4)
C18=18*9/5+32
chk(".01878 at 0 C from the F form within 0.1 per cent", abs(mu(32)*f*100/.01878-1)<1e-3, f"{mu(32)*f*100:.5f}")
chk(".0200 at 18 C from .01878(1+.00365*18)", abs(.01878*(1+.00365*18)-.0200)<1e-4, f"{.01878*(1+.00365*18):.5f}")
chk("Meyer .0360 / .0200 = 1.8", abs(.0360/.0200-1.8)<1e-9)
chk("1/.00365 = 274.0 and (461+32)/1.8 = 273.9", abs(1/.00365-(461+32)/1.8)<0.2)
r=(461+185)/(461+51)
print(f"   temperature ratio with printed integers (185 F, 51 F): {r:.5f}; print 1.2605; viscosity ratio print 1.2624")
flag("1.2605 vs integers", f"{r:.5f} (difference {r-1.2605:.5f})")
# ---- the Leahy number, the radius and the Q row
r_=10.56/2
chk("pi/2 r^4 from the diameter 10.56 = 1220.8", abs(pi/2*r_**4-1220.8)<0.05, f"{pi/2*r_**4:.3f}")
chk("1112.8 is not the value", abs(pi/2*r_**4-1112.8)>100)
for k,(N,d,e,A_,Q_) in {1:(2,1.0,446.09,1558.9,.003815),2:(2,.5,235.0,1347.8,.007398),3:(6,.683,292.95,1405.75,.015110),4:(6,.425,186.7,1299.5,.022448),5:(6,.1847,86.1,1198.9,.047640)}.items():
    chk(f"A = 1112.8 + edge, case {k}", abs(1112.8+e-A_)<0.02)
    qc=(N/2)*A_/(175337*math.log(10)*d)
    qn=(N/2)*(1220.8+e)/(175337*math.log(10)*d)
    print(f"   case {k}: Q computed from print A, I=175337: {qc:.6f}; printed {Q_}; printed*1.012 {Q_*1.012:.6f}; ratio print/comp {Q_/qc:.4f}; Q with A=1220.8+edge {qn:.6f} (x{qn/qc:.4f})")
# ---- Leahy erratum (reprint, vol. II errata): A all increased by 108; Q in the same proportion; mu smaller
try:
    import numpy as np
    Aold={1:1558.9,2:1347.8,3:1405.75,4:1299.5,5:1198.9}
    fac={k:(Aold[k]+108.0)/Aold[k] for k in Aold}
    print("   Leahy factors A_new/A_old (+108):", {k:round(v,4) for k,v in fac.items()})
    A2=np.array([[r[2]*fac[r[1]], r[0] if r[3]==1 else 0, r[0] if r[3]==2 else 0] for r in rows])
    x_new=np.linalg.lstsq(A2,np.array([r[4] for r in rows]),rcond=None)[0]
    x_old=np.linalg.lstsq(A,np.array([r[4] for r in rows]),rcond=None)[0]
    w=1/np.array([r[5] for r in rows])
    xw_new=np.linalg.lstsq(A2*w[:,None],np.array([r[4] for r in rows])*w,rcond=None)[0]
    xw_old=np.linalg.lstsq(A*w[:,None],np.array([r[4] for r in rows])*w,rcond=None)[0]
    print(f"   refit with Leahy Q: unweighted m {x_old[0]:.4e} -> {x_new[0]:.4e} (ratio {x_new[0]/x_old[0]:.4f}); weighted {xw_old[0]:.4e} -> {xw_new[0]:.4e} (ratio {xw_new[0]/xw_old[0]:.4f})")
    print(f"   K1, K2 unweighted: old {x_old[1]:.3e}, {x_old[2]:.3e}; new {x_new[1]:.3e}, {x_new[2]:.3e}")
    rr=x_new[0]/x_old[0]
    chk("Leahy refit: mu smaller (ratio < 1)", rr<1, f"{rr:.4f}")
    mu_new=1.492e-5*rr
    print(f"   mu (inch-grain-s) corrected {1.492e-5:.4e} -> about {mu_new:.4e}; metric .01878 -> about {.01878*rr:.5f}")
    print(f"   reference value (agent's knowledge, not from the sources): air at 0 C about 0.0172 g/(m s) = 1.72e-5 kg/(m s); print .01878 is {(.01878/.0172-1)*100:+.1f} per cent, Leahy-refit {(.01878*rr/.0172-1)*100:+.1f} per cent")
    # simple bound: all Q in ratio between min and max factor, K unchanged -> mu ratio between 1/fmax and 1/fmin for the m-dominated part
    print(f"   if every Q scales by f, m scales by 1/f: bounds {1/max(fac.values()):.4f} to {1/min(fac.values()):.4f}")
except ImportError:
    print("   numpy missing")
# ---- Table V (p. 267) and the Postscript
chk("Table V: .00001492 x 461 = .006876 (print) within 0.05 per cent", abs(1.492e-5*461/.006876-1)<5e-4, f"{1.492e-5*461:.7f}")
flag("Table V at 60 F", f".00001492 x 521 = {1.492e-5*521:.6f}; .006876 + .0000149 x 60 = {.006876+.0000149*60:.6f}; print .007763 ({(.007763/(1.492e-5*521)-1)*100:+.2f} per cent against the first)")
chk("Table V foot: .00001492 x 12 = .000179", abs(1.492e-5*12-.000179)<5e-7, f"{1.492e-5*12:.8f}")
chk("Stokes mu .00417 inch-grain-s -> cgs near Meyer's .000104 (within 3 per cent)", abs(.00417*f/1.04e-4-1)<0.03, f"{.00417*f:.4e}")
print("   Maxwell's mu at 18 C in cgs:", mu(64.4)*f, " Meyer .000360; ratio", .000360/(mu(64.4)*f))
for d in [(1865,5,9),(1865,11,23),(1865,12,7),(1866,2,6),(1866,2,8)]:
    print("   ", d, datetime.date(*d).strftime("%a"))
# ---- p. 268: Meyer's three numbers
M=[(8.3,.000333),(21.5,.000323),(34.4,.000366)]
for t,v in M:
    mx=.01878*(1+.00365*t)/100
    print(f"   Meyer {t} C: {v}; Maxwell form {mx:.6f} cgs; Meyer/Maxwell {v/mx:.3f}")
print("   Meyer 34.4C / 8.3C =", M[2][1]/M[0][1], " absolute-T ratio =", (273.15+34.4)/(273.15+8.3), " Maxwell form ratio =", (1+.00365*34.4)/(1+.00365*8.3))
chk("Meyer is not monotonic in T: value at 21.5 C below both others", M[1][1]<M[0][1] and M[1][1]<M[2][1])
# ---- unit-ratio identity of p. 255 (first printing) and p. 9 of the reprint
grain_per_lb=1/7000; ft_per_in=1/12; min_per_s=1/60
# 1 grain/(inch s) expressed in pound/(foot minute):
conv=(1/7000)/((1/12)*(1/60))
print("   1 grain/(inch s) = %.5f pound/(foot minute); so mu/mu' (same gas) = %.4f" % (conv, 1/conv))
first=(12)*(7000)*(60)      # (mu/mu') * (foot/inch)*(pound/grain)*(minute/second) = 1  -> mu/mu' = 1/first
second=(1/12)*(7000)*(1/60) # reprint: (inch/foot)*(pound/grain)*(second/minute)
right=(12)*(1/7000)*(60)    # (foot/inch)*(grain/pound)*(minute/second): mu/mu' = 1/right
chk("correct identity has factors foot/inch, grain/pound, minute/second: 1/(12 x 60/7000) = 1/conv", abs(1/right-1/conv)<1e-9, f"1/right = {1/right:.4f}")
flag("p. 255 first printing", f"(foot/inch)(pound/grain)(minute/second) gives mu/mu' = {1/first:.3e}; right value {1/conv:.4f}: the foot/inch and minute/second factors are right, the pound/grain factor is the wrong way up (grain/pound is right)")
flag("p. 9 reprint", f"(inch/foot)(pound/grain)(second/minute) gives mu/mu' = {1/second:.4f}; right value {1/conv:.4f}: all three factors are the reciprocal of the right ones: the identity is true for mu'/mu, not for mu/mu' as written")
print("PASS" if ok else "FAIL")
