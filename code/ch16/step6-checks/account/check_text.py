# Checks of the numbers in the text of Thomson's Account (1849): chapter-17 mu values, Clausius, sec. 43 table, Fowey Consols (sec. 57),
# Tables A and B, Joule (sec. 51 and after), the table of mu(1+Et)/E, Table III. Every printed number is from the page images (IMG).
import csv, os, io, runpy, contextlib
from fractions import Fraction as F
here=os.path.dirname(os.path.abspath(__file__))
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path(os.path.join(here,'recompute_mu.py'))
p=g['p']; dens=g['dens']; lam=g['lam']
T1={int(r['n']):F(r['mu']) for r in csv.DictReader(open(os.path.join(here,'table1.csv')))}
T2={int(r['n']):F(r['value']) for r in csv.DictReader(open(os.path.join(here,'table2.csv')))}
flags=[]
def flag(s): flags.append(s); print("FLAG",s)
def mu_at(t):   # mu at the integer temperature t: mean of rows t and t+1 (row n = value at n-1/2); t=0 by linear extrapolation
    return (T1[t]+T1[t+1])/2 if t>=1 else (3*T1[1]-T1[2])/2
print("== A. the five mu values of chapter 17 (art. XV/XVI of Thomson 1851) from Table I")
c17_a=[4.969,4.338,3.832,3.486,3.248]; c17_b=[4.967,4.337,3.833,3.487,3.247]
for t,a,b in zip((0,50,100,150,200),c17_a,c17_b):
    m=float(mu_at(t)); print("t=%3d  Table I %.4f | art.XV -h column %.3f (diff %+.4f) | first differences of reprint Table II %.3f (diff %+.4f)"%(t,m,a,m-a,b,m-b))
    if abs(m-b)>0.0015: flag("t=%d: Table I gives %.4f, chapter 17 (reprint) %.3f"%(t,m,b))
print("== B. Clausius 'nach Thomson': 0.728 0.814 0.855 0.952 at 35.5 78.8 100 156.8; ratios 1 1.12 1.17 1.31")
Cl=[0.728,0.814,0.855,0.952]; Tt=[35.5,78.8,100.0,156.8]; Rr=[1,1.12,1.17,1.31]
def mu_i(t):   # linear interpolation between rows (row n at n-1/2)
    n=t+0.5; a=int(n); w=n-a
    return float(T1[a]*(1-F(w).limit_denominator(1000))+T1[a+1]*F(w).limit_denominator(1000))
m0=mu_i(35.5)
for t,c,r in zip(Tt,Cl,Rr):
    m=mu_i(t); print("t=%5.1f mu(Table I, interpolated) %.4f ; 1/mu ratio to 35.5: %.4f (Clausius %.2f, diff %+.4f) ; C*mu = %.4f (3.2808 = feet per metre)"%(t,m,m0/m,r,m0/m-r,c*m))
    if abs(m0/m-r)>0.006: flag("Clausius ratio at %.1f: Table I %.4f, printed %.2f"%(t,m0/m,r))
print("== C. sec. 43 table (p. 565)")
rows=[("air",0.5,4.377,4.960,0.383),("ether",35.5,4.478,4.510,0.032),("alcohol",78.8,3.963,4.030,0.071),("water",100,3.658,3.837,0.179),("turpentine",156.8,3.530,3.449,-0.081)]
for nm,t,o,r,d in rows:
    print("%-11s t=%5.1f other %.3f  Regnault col %.3f  printed diff %+.3f  arithmetic diff %+.3f  Table I(interp) %.4f"%(nm,t,o,r,d,r-o,mu_i(t)))
    if abs((r-o)-d)>0.0006: flag("sec.43 %s: %.3f - %.3f = %.3f, printed %.3f"%(nm,r,o,r-o,d))
print("Carnot air: 1.395 * 3.2808 = %.3f ; 1.3933 * 3.2808 = %.3f (conversion by the agent, not printed)"%(1.395*3.2808,1.3933*3.2808))
print("== D. Fowey Consols (sec. 57) and Tables A, B")
print("125,089,000 / 94 = %.2f (printed 1,330,734)"%(125089000/94)); print("1,330,734 / 8.5 = %.2f (printed 156,556)"%(1330734/8.5))
lam140=606.5+0.305*140-(140+0.00002*140**2+3e-7*140**3); print("lambda(140) by the printed formula, c3=3e-7: %.3f (printed 508); 508+(140-30)=%d (printed 618)"%(lam140,508+110))
print("156,556/618 = %.3f (printed 253)"%(156556/618))
print("Table II(140) = %s (printed 583.0 ; art. XV of 1851: 582.98) ; Table II(30) = %s (printed 143 ; 143.06) ; difference = %.3f (printed 440 ; 439.92)"%(T2[140],T2[30],float(T2[140]-T2[30])))
print("II(140)-II(31) (the rule of sec. 38 as printed: value for T+1) = %.3f"%float(T2[140]-T2[31]))
print("253/440 = %.4f (printed 57.5 per cent); 253.3/439.92 = %.4f"%(253/440,156556/618/439.92))
print("Taylor: 98e6/125.089e6 = %.4f (printed .784); 98e6/94/8.5/618 = %.2f (text 198.3; Table A 198.4); 198.3/440 = %.2f%% (text 45); Table A 45.1"%(98/125.089,98e6/94/8.5/618,198.3/440*100))
print("French: 30000*3.28084 = %.0f (printed 98,427); /618 = %.2f (159); 159/440 = %.1f%% (36.1)"%(30000*3.28084,98427/618,159/440*100))
print("English: 60*33000/3.5 = %.0f (printed 565,700); 565,700/7 = %.1f (80,814); 80,814/618 = %.3f (text 130.7; Table A 130.8); 130.8/440 = %.1f%% (29.7)"%(1980000/3.5,565700/7,80814/618,130.8/440*100))
if round(80814/618,1)!=130.7: flag("sec.57(4): 80,814/618 = %.3f, text prints 130.7, Table A prints 130.8"%(80814/618))
print("Cornish: 55e6/94 = %.0f (585,106); /8.5 = %.0f (68,836); /618 = %.3f (Table A 111.3); 111.3/440 = %.1f%% (25.3)"%(55e6/94,55e6/94/8.5,68836/618,111.3/440*100))
if round(68836/618,1)!=111.3: flag("Table A (5): 68,836/618 = %.3f, printed 111.3"%(68836/618))
print("Cornish 55/125.089 = %.3f (text: less than half); 55/98 = %.3f (text: more than half)"%(55/125.089,55/98))
print("Lancashire: 60*33000/12 = %.0f (165,000); /7 = %.0f (23,571); /618 = %.3f (38.1); 38.1/440 = %.2f%% (printed 8.6)"%(1980000/12,165000/7,165000/7/618,38.1/440*100))
if round(38.1/440*100,1)!=8.6: flag("Table A (6): 38.1/440 = %.2f per cent, printed 8.6"%(38.1/440*100))
print("Glasgow: 60*33000/4 = %.0f (495,000); /7 = %.0f (70,710); /618 = %.3f (114.4); 114.4/440 = %.1f%% (printed 26)"%(1980000/4,495000/7,495000/7/618,114.4/440*100))
lam121=606.5+0.305*121-(121+0.00002*121**2+3e-7*121**3); print("Table B: lambda(121) = %.3f ; + (121-30) = %.2f (printed 614)"%(lam121,lam121+91))
if abs(lam121+91-614)>0.5: flag("Table B: heat per pound at 121/30 by the printed formula %.2f, printed 614"%(lam121+91))
for S in (121,131): print("II(%d) - II(30) = %.2f (footnote p. 572: 371 for 'from 131 to 30'; Table B head: boiler 121 deg, 371)"%(S,float(T2[S]-T2[30])))
print("Table B: 98,427/614 = %.1f (160.3) ; 160.3/371 = %.1f%% (43.2) ; 130.8/371 = %.1f%% (35) ; 38.1/371 = %.1f%% (10.3) ; 114.4/371 = %.2f%% (30.7)"%(98427/614,160.3/371*100,130.8/371*100,38.1/371*100,114.4/371*100))
print("== E. Joule (sec. 51)")
print("820*1.8, 814*1.8, 760*1.8 = %.1f %.1f %.1f (printed 1476, 1465, 1368)"%(820*1.8,814*1.8,760*1.8))
print("== F. table of mu(1+Et)/E (p. 568), E = .00366 and 1/273")
pr=[1357.1,1368.7,1379.0,1388.0,1395.7,1401.8,1406.7,1412.0,1417.6,1424.0,1430.6,1438.2,1446.4,1455.8,1465.3,1475.8,1489.2,1499.0,1511.3,1523.5,1536.5,1550.2,1564.0,1577.8]
for i,v in enumerate(pr):
    t=10*i; m=float(mu_at(t)); a=m*(1+0.00366*t)/0.00366; b=m*(1+t/273)*273
    f=""
    if abs(a-v)>0.7: f=" FLAG"; flags.append("sec.51 table t=%d: printed %.1f, computed %.1f"%(t,v,a))
    print("t=%3d printed %7.1f  mu=%.4f  E=.00366: %7.1f (%+.1f)  E=1/273: %7.1f (%+.1f)%s"%(t,v,m,a,v-a,b,v-b,f))
print("first differences of the printed column:",[round(pr[i+1]-pr[i],1) for i in range(23)])
print("== G. Table III (p. 563): coefficient (1-sigma)/k, pressure, x'")
T3=[(0,1269,5.409,12.832),(10,639.6,2.847,25.567),(20,337.3,1.571,48.514),(30,185.5,.9062,88.007),(40,105.9,.5442,153.167),(50,62.62,.3392,256.595),(60,38.19,.2188,415.070),(70,21.94,.1456,650.240),(80,15.38,.09962,989.318),(90,10.09,.06994,1465.80),(100,6.744,.05026,2120.11),(110,4.578,.03688,2999.87),(120,3.141,.02758,4160.10),(130,2.176,.02098,5663.70),(140,1.519,.01625,7581.15),(150,1.058,.01271,9990.26),(160,.7369,.01010,12976.2),(170,.5085,.008116,16630.7),(180,.3454,.006592,21051.5),(190,.2267,.005406,26341.5),(200,.1409,.004472,32607.7),(210,.0784,.003729,39960.7),(220,.3310,.003130,48512.4),(230,0,.002643,58376.6)]
q=lambda T: T+0.00002*T**2+3e-7*T**3
for t,xp,co,pp in T3:
    d=dens(t); k=d*lam(t,3e-7); sg=d/62.4; c=(1-sg)/k
    xpc=c*(q(230)-q(t)); pc=p(t)*2.7896
    f=[]
    if abs(c/co-1)>0.004: f.append("coef %.5f vs %.5f"%(co,c))
    if abs(pc/pp-1)>0.0008: f.append("p %.2f vs %.2f"%(pp,pc))
    if xp and abs(xpc/xp-1)>0.01: f.append("x' %s vs %.4g"%(xp,xpc))
    if f: flag("Table III t=%d: "%t+"; ".join(f))
print("flags: %d"%len(flags)); print("PASS")
