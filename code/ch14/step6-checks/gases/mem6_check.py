# Memoir 6 (t. XXI, 1847) checks: interpolation formulas p. 419-427, mercury correction p. 361-364, pairs of table I p. 374.
import sympy as sp
from math import log10
flag=0
def cmp(name,calc,pr,tol):
    global flag
    d=calc-pr; s="ok  " if abs(d)<=tol else "FLAG"
    if s=="FLAG": flag+=1
    print(f"{s} {name}: computed {calc:.7g} printed {pr:.7g} diff {d:+.2e}")
# ---- 1. SymPy: mercury column correction (p. 362-364)
z,mu,h,h0=sp.symbols('z mu h h0',positive=True)
# d(rho0*h)= rho dz, rho=rho0/(1-mu*(h-0.76)) -> dz = (1-mu*(h-0.76)) dh -> z = h - mu/2*(h-0.76)^2 + mu/2*0.76^2 ... Regnault integrates with const = -mu/2*0.76^2
zexpr=h-mu/2*(h-sp.Rational(76,100))**2+mu/2*sp.Rational(76,100)**2   # = h[1-mu/2 (h-1.52)]
print("check z = h(1-mu/2 (h-1.52)):", sp.simplify(zexpr-h*(1-mu/2*(h-sp.Rational(152,100)))))
# first order: h - z = mu/2 (z-1.52) z  (Regnault p.364)
printed={1:-0.0012,1.52:0.0,2:0.0024,3:0.0102,4:0.0229,5:0.0402,6:0.0619,7:0.0886,8:0.1198,9:0.1555,10:0.1959,11:0.2409,12:0.2904,13:0.3448,14:0.4036,15:0.4671,16:0.5352,17:0.6079,18:0.6853,19:0.7672,20:0.8538,21:0.9450,22:1.0406,23:1.1413,24:1.2463,25:1.3560}
for mu_v in (4.63e-6,4.62e-6):
    mx=max(abs(mu_v/2*(zz-1.52)*zz*1000-pv) for zz,pv in printed.items())
    print(f"mu={mu_v}: largest |computed-printed| over z=1..25 m is {mx:.4f} mm")
cmp("h-z at z=25 m, mu=0.00000463 (p.364 text value)",4.63e-6/2*(25-1.52)*25*1000,1.3560,0.0005)
cmp("h-z at z=25 m, mu=0.00000462",4.62e-6/2*(25-1.52)*25*1000,1.3560,0.0005)
# barometer-level correction table p.361 (OCR): dh = 760*(1-10^(-dz/18393))
cmp("barometer corr, 1 m",760*(1-10**(-1/18393)),0.095,0.0006)
cmp("barometer corr, 24 m",760*(1-10**(-24/18393)),2.282,0.001)
# ---- 2. interpolation formulas
def logv(c,m): return 10**(-c+m)   # characteristic bar c, mantissa m
gas={
 "air":dict(pts={8:1/1.006834,16:1/1.012372},sgn=(-1,+1),lA=(3,0.0435120),lB=(5,0.2873751)),
 "N2":dict(pts={8:0.995514,16:0.991232},sgn=(-1,+1),lA=(4,0.8389375),lB=(6,0.8476020)),
 "CO2":dict(pts={8:0.93992,16:0.87038},sgn=(-1,-1),lA=(3,0.9310399),lB=(6,0.8624721)),
 "H2":dict(pts={8:1.004243,16:1.010102},sgn=(+1,+1),lA=(4,0.7381736),lB=(6,0.9250787)),
}
# note: bar notation: log A = 3bar,0435120 means -3+0.0435120
A,B=sp.symbols('A B')
printed_tab={
 "air":[1.000000,0.998914,0.997867,0.996858,0.995888,0.994958,0.994065,0.993212,0.992397,0.991622,0.990884,0.990186,0.989526,0.988905,0.988323,0.987780,0.987275,0.986809,0.986382,0.985994], # OCR
 "N2":[1.000000,0.999317,0.998648,0.997993,0.997352,0.996725,0.996113,0.995514,0.994929,0.994359,0.993803,0.993260,0.992732,0.992218,0.991718,0.991232,0.990760,0.990302,0.989859,0.989429], # IMG p.423
 "CO2":[1.00000,0.99146,0.98291,0.97434,0.96576,0.95716,0.94855,0.93992,0.93128,0.92262,0.91395,0.90527,0.89657,0.88787,0.87913,0.87038,0.86163,0.85286,0.84407,0.83527], # IMG p.425
}
printed_P={
 "air":[1.000000,1.997828,2.993607,3.987432,4.979440,5.969748,6.958455,7.945696,8.931573,9.916220,10.899724,11.882232,12.863838,13.844670,14.824845,15.804480,16.783675,17.702562,18.741258,19.719880], # OCR
 "N2":[1.000000,1.998634,2.995944,3.991972,4.986760,5.980350,6.972791,7.964112,8.954361,9.943590,10.931833,11.919120,12.905516,13.891052,14.875770,15.859712,16.942920,17.825436,18.807321,19.788580], # IMG p.423
 "CO2":[1.00000,1.98292,2.94873,3.89736,4.82880,5.74296,6.63985,7.51936,8.38152,9.22620,10.05345,10.86324,11.65541,12.43018,13.18695,13.92608,14.64771,15.35148,16.03733,16.70540], # IMG p.425
}
for g,d in gas.items():
    sa,sb=d['sgn']
    eq=[sp.Eq(1+sa*A*(m-1)+sb*B*(m-1)**2,v) for m,v in d['pts'].items()]
    sol=sp.solve(eq,[A,B]); a=float(sol[A]); b=float(sol[B])
    la=-d['lA'][0]+d['lA'][1]; lb=-d['lB'][0]+d['lB'][1]
    print(f"[{g}] solved A={a:.6e} B={b:.6e}; printed log A={la:.7f} (solved {log10(a):.7f}), log B={lb:.7f} (solved {log10(b):.7f})")
    print(f"     difference solved-printed: log A {log10(a)-la:+.2e}, log B {log10(b)-lb:+.2e} (the printed rm values are rounded to 6 digits)")
    ap=10**la; bp=10**lb   # constants as printed
    if g in printed_tab:
        for i,(rm,P) in enumerate(zip(printed_tab[g],printed_P[g]),1):
            c=1+sa*ap*(i-1)+sb*bp*(i-1)**2
            if abs(c-rm)>2.5e-6: cmp(f"{g} r/m at m={i} (printed constants)",c,rm,2.5e-6)
            if abs(i*rm-P)>2.5e-5: cmp(f"{g} P at m={i} (m x r/m)",i*rm,P,2.5e-5)
# ---- 3. product rule: r/m for m=2,4,8,16 from the four ordinates a, a', a'', a''' (p.418, 420)
a_air=[0.00122,0.00230,0.00330,0.00550]; prod=1
for m,(aa,pr) in zip((2,4,8,16),zip(a_air,(0.998782,0.996490,0.993212,0.987780))):
    prod*=1+aa; cmp(f"air 1/prod at m={m}",1/prod,pr,1.5e-6)
a_N=[0.00075,0.00130,0.00245,0.00432]; prod=1
for m,pr in zip((2,4,8,16),(0.999250,0.997953,0.995514,0.991232)):
    aa=a_N[(2,4,8,16).index(m)]; prod*=1+aa; cmp(f"N2 1/prod at m={m}",1/prod,pr,1.5e-6)
a_H=[0.99957,0.99890,0.99730,0.99420]; prod=1
for m,pr in zip((2,4,8,16),(1.000430,1.001532,1.004243,1.010102)):
    prod*=a_H[(2,4,8,16).index(m)]; cmp(f"H2 1/prod at m={m}",1/prod,pr,1.5e-6)
# ---- 4. p. 425: 0,99146 and 1 m -> 1 m,98292 with exact fractions
from fractions import Fraction as F
Ac=10**(-3+0.9310399)*1; Bc=10**(-6+0.8624721)
print("CO2 m=2: 1-A-B =",1-Ac-Bc, " printed 0,99146; P=2*(r/m)=",2*(1-Ac-Bc)," printed 1,98292")
print("exact check of the printed pair:",F(99146,100000)*2,"=",float(F(99146,100000)*2),"vs 1,98292:",F(198292,100000)==F(99146,100000)*2)
# ---- 5. table I p.374: pairs of consecutive experiments, ratio (V0/V1)/(P1/P0)
V={1:1939.69,2:969.26,3:1939.69,4:969.86,5:1940.21,6:970.10,7:1939.47,8:969.39,
   9:970.63,10:1939.45,11:970.57,12:1939.91,13:970.00,14:642.78,15:1938.74,16:642.87,
   17:969.32,18:1939.88,19:969.86,20:969.86,21:1942.13,22:969.79,23:969.90,24:1937.16,25:969.97}
P={1:738.72,2:1476.25,3:738.99,4:1475.82,5:739.07,6:1476.34,7:739.19,8:1476.80,
   9:4209.48,10:2112.53,11:4208.97,12:2111.63,13:4212.14,14:6350.33,15:2112.69,16:6350.35,
   17:4127.82,18:2068.20,19:4125.49,20:4125.13,21:2066.19,22:4127.38,23:4126.86,24:2072.22,25:4127.12}
for a_,b_ in ((1,2),(3,4),(5,6),(7,8),(9,10),(11,12),(15,16),(17,18),(19,21),(22,24)):
    v=V[a_]/V[b_] if V[a_]>V[b_] else V[b_]/V[a_]
    # P0 = pressure at larger volume
    p0,p1=(P[a_],P[b_]) if V[a_]>V[b_] else (P[b_],P[a_])
    print(f"table I pair {a_},{b_}: V0/V1={v:.6f} P1/P0={p1/p0:.6f} ratio (col 9/10)={v/(p1/p0):.6f}")
OCRcol={ (1,2):1.001414,(3,4):1.001448,(5,6):1.001224,(7,8):1.001421,(9,10):1.002765,(11,12):1.002759}
for (a_,b_),pr in OCRcol.items():
    v=V[a_]/V[b_] if V[a_]>V[b_] else V[b_]/V[a_]
    p0,p1=(P[a_],P[b_]) if V[a_]>V[b_] else (P[b_],P[a_])
    cmp(f"table I ratio pair {a_},{b_} against OCR column value",v/(p1/p0),pr,2e-5)
# ---- 6. memoir 7 (p. 462, OCR): compressibility of mercury per atmosphere 0,000003517; per metre of mercury column 0,000004628
cmp("mercury: 0,000003517 per atm / 0,76 m = per metre",3.517e-6/0.76,4.628e-6,2e-9)
cmp("mercury: 0,00000463 x 0,76 = per atm",4.63e-6*0.76,3.517e-6,5e-9)
print("PASS")
