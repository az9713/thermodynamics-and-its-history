# Sections 2-4 of Arrhenius 1889 (pp. 236-247): every number that the printed inputs allow.
import math
near=lambda a,b,tol: abs(a-b)<=tol
print('p.236 non-conductors, 1/200-n HCl, 53.8 C (rho printed; base 17.7)')
for n,c,eq,r,pct,pe in [('methyl',.6,1,17.8,.6,1.0),('ethyl',.45,1,17.7,0,0),('acetone',.35,1,18.3,3.4,10.0),('HgCl2',.18,2,18.0,1.7,5.0)]:
    m=100*(r/17.7-1); print(f'  {n}: pct {m:.2f} (print {pct}); per equivalent {pct/(c*eq):.2f} (print {pe})')
print('p.237 weak acids in 0.05-n HNO3 / HCl')
rows=[('formic',.4,29.8,32.5,1.1,5.3,13.2),('succinic',.77,29.8,32.5,.4,7.7,9.9),('acetic',.4,29.8,31.3,.1,4.7,11.7),('propionic',.4,29.8,31.0,.1,3.7,9.2),('butyric',.3,29.8,30.5,.1,2.0,6.7),('acetic .88',.88,29.9,32.6,.2,8.3,9.5),('acetic 1.76',1.76,29.9,36.4,.4,20.3,11.4),('MeOH 1.2',1.2,31.6,32.1,0,1.7,1.4),('MeOH 2.4',2.4,31.6,31.6,0,0,0)]
for n,c,r0,r,k,pct,pe in rows:
    a=100*(r-r0-k)/r0; b=100*(r-r0-k)/(r0+k)
    print(f'  {n}: (r-r0-k)/r0={a:.2f}, /(r0+k)={b:.2f}, print {pct}; per eq {pct/c:.2f} print {pe}')
print('p.238 example', round(29.9*0.911,2), round(33.9/27.2,3))
print('p.239 KBr on HBr: (acid, salt, rho, printed pct, printed E)')
for base,rb,items in [(.0005,1.34,[(.005,1.37,3,240),(.01,1.39,5,200)]),(.002,6.12,[(.005,6.10,.2,16),(.05,6.20,5,40),(.15,6.41,13,35)]),(.01,31.9,[(.025,32.2,3,48),(.1,33.9,11,44),(.4,38.5,33,33)]),(.05,30.6,[(.4,38.2,36,36)]),(.1,3.73,[(.5,4.79,39,32)])]:
    for s,r,p,E in items:
        print(f'  {base} HBr + {s}: raw pct {100*(r/rb-1):.2f}, print {p}; p*0.4/x={p*0.4/s:.1f} print {E}')
print('p.240 NH4NO3', round(13.1*.4/.2,1), round(42.6*.4/.7,1))
print('p.240 salts: implied fall of dissociation d from (rho/rho0)/(1+pct)=1-d')
for n,r0,r,p in [('NaCl',31.9,36.8,25.3),('LiCl',31.9,36.9,26.4),('NH4Cl',31.9,37.0,26.4),('KCl',31.9,36.4,24.4),('CaCl2',31.9,37.5,26.9),('SrCl2',32.0,36.2,20.1),('BaCl2',32.0,36.6,22.2),('MgCl2',32.0,37.5,26.5),('KNO3',29.9,33.9,24.6),('NaNO3',29.9,34.0,25.0),('NH4NO3',29.9,34.3,26.1),('KBr',30.6,38.2,35.5),('KI',20.6,25.3,35)]:
    print(f'  {n}: raw {100*(r/r0-1):.1f}% printed {p}% implied d={100*(1-(r/r0)/(1+p/100)):.1f}%')
print('p.242 0.25-n from 0.4-n values')
for n,p,b in [('LiCl',26.4,16),('NaCl',25.3,16),('KCl',24.4,15),('CaCl2',26.9,17),('SrCl2',20.1,13),('BaCl2',22.2,14),('MgCl2',26.5,16)]:
    print(f'  {n}: {p*.25/.4:.2f} print {b}')
print('p.241', round(20.1*1.2,1))
print('p.244', [round(100*(a/4.64-1),1) for a in (6.07,20.5/3.34,22.34/3.36)], 'print 30.8 32.0 45')
print('p.245 f(x)=rho/(x*36.4)', [round(r/(x*36.4),3) for x,r in ((.424,20.09),(.1,3.64),(.0917,3.31),(.00966,.317))],'print 1.298 1.00 0.992 0.902')
print('p.246 f at 52.5', [round(.902*(r/x)/(32.2/.00966),3) for x,r in ((.00956,31.9),(.00194,6.12),(.000485,1.34))],'print 0.902 0.853 0.747')
obs=[(20.5,20.1),(3.34,3.41),(.317,.318),(22.3,22.2),(3.41,3.50),(.318,.324),(10.7,11.1),(2.08,2.09),(.265,.256),(.332,.345),(.135,.134),(.0372,.0360),(.1005,.1005),(.0430,.0409),(.0771,.0750),(.0341,.0325),(.0097,.0095),(.0791,.0749),(.0362,.0355),(.0100,.0095),(.121,.128),(.0536,.0531),(.0202,.0190)]
d=[100*(c/o-1) for o,c in obs]
print('p.246 pairs',len(obs),'max |calc-obs| %',round(max(map(abs,d)),1),'rms %',round(math.sqrt(sum(x*x for x in d)/len(d)),1))
print('p.247 corrections', 35.5-24.6, round(10.9*.5/.4/100,3), 1.298+.136, [round(v*.5/100,3) for v in (13.2,11.7,9.2,6.7,9.9)])
print('seconds factor', 1e-4/60, 2.30e-4/60)
assert near(20.09/(.424*36.4),1.302,.001) and near(1e-4/60,1.67e-6,1e-8) and near(3.64/(.1*36.4),1,1e-9)
print('PASS')
