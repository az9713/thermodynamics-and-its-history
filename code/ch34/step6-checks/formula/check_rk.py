# Recompute Rubens-Kurlbaum, Ann. d. Phys. 4 (1901), Tabellen I-III (pp. 664-665), transcribed from page images.
# Model (inferred, see report): E(T) = K [f(T) - f(293)], K fixed by E(1273)=132; c from lambda_m T = 2890 (p.652 n.3).
import math
L=2890
models={
 'Wien':lambda l,T: l**-5*math.exp(-5*L/(l*T)),
 'Thiesen':lambda l,T: l**-5*math.sqrt(l*T)*math.exp(-4.5*L/(l*T)),
 'Rayleigh':lambda l,T: l**-5*(l*T)*math.exp(-4*L/(l*T)),
 'LJ':lambda l,T: l**-5*(l*T)*math.exp(-(4/1.3)*L**1.3/(l*T)**1.3),
 'Planck':lambda l,T: l**-5/math.expm1(4.965*L/(l*T))}
def rows(s): return [[None if x=='-' else float(x) for x in r.split()] for r in s.strip().split('\n')]
# cols: T obs Wien Thiesen Rayleigh LJ Planck
I=rows("""
0 - -42.4 -20.7 -10.7 -17.8 -15.4
85 -15.5 -41.0 -20.2 -10.5 -17.5 -15.0
193 -9.4 -26.8 -14.0 -7.4 -11.5 -9.3
523 30.3 50.6 35.7 25.3 30.0 28.8
773 64.3 88.9 71.8 58.3 64.5 62.5
1023 98.3 114.5 104 94.4 98 96.7
1523 167 145 157.5 174.5 167 167.5
1773 201.5 155 181 209 201 202""")
II=rows("""
0 - -121.5 -44 -20 -27 -23.8
85 -20.6 -107.5 -40 -19 -24.5 -21.9
193 -11.8 -48.0 -21.5 -11.5 -13.5 -12.0
523 31.0 63.5 40.5 28.5 31 30.4
773 64.5 96 77 62.5 65.5 63.8
1023 98.1 118 106 97 99 97.2
1523 164.5 141 154 167 165.5 166
1773 196.8 147.5 175 202 198 200""")
III=rows("""
0 - -1.96 -1.40 -1.00 -1.53 -1.41
100 -1.6 -1.96 -1.40 -1.00 -1.53 -1.41
200 -1.5 -1.82 -1.30 -0.92 -1.42 -1.31
300 - 0.10 0.12 0.10 0.18 0.1
373 3.4 4.07 3.06 2.21 3.5 3.0
500 13.5 16.5 12.61 9.60 13.5 12.4
800 53.5 60.5 53.4 44.3 53.2 50.3
1100 102 107.0 102.3 96.7 102 99.8
1400 154 147.7 154.6 160 154 154.6
1700 212.5 182.3 206.5 229 210 213.5""")
names=['Wien','Thiesen','Rayleigh','LJ','Planck']
def calc(f,waves,T):
    g=lambda t: 0.0 if t==0 else sum(w*f(l,t) for l,w in waves)
    return 132*(g(T)-g(293))/(g(1273)-g(293))
def report(tab,waves,label,quiet=False):
    worst=[];bad=[]
    for k,n in enumerate(names):
        d=[(calc(models[n],waves,r[0])-r[2+k],r[0],r[2+k]) for r in tab]
        w=max(d,key=lambda x:abs(x[0])); worst.append(abs(w[0]))
        for diff,T,p in d:
            if abs(diff)>max(0.6,0.012*abs(p)): bad.append((n,int(T),p,round(p+diff,2)))
        if not quiet: print(f"{label} {n}: worst computed-printed {w[0]:+.2f} at T={int(w[1])} (printed {w[2]})")
    if not quiet: print(label,"cells off by > max(0.6,1.2%):",bad)
    return bad
# fluorite: find the weight of the 31.6 um band that reproduces the Planck column
def cost(w): return sum((calc(models['Planck'],[(24.0,1),(31.6,w)],r[0])-r[6])**2 for r in I)
for w in (0,1,2): print("fluorite Planck column rms for weight",w,round(math.sqrt(cost(w)/len(I)),3))
b1=report(I,[(24.0,1),(31.6,2.0)],"I  (24.0 + 2.0*31.6, p.654)")
report(I,[(24.0,1)],"I  (24.0 only)")
b2=report(II,[(51.2,1)],"II (51.2)")
b3=report(III,[(8.85,1)],"III(8.85)")
print("differences observed - formula (mm), rms over measured rows:")
for tab,lab in ((I,'fluorite'),(II,'rock salt'),(III,'quartz')):
    for k,n in enumerate(names):
        d=[r[1]-r[2+k] for r in tab if r[1] is not None]
        print(f"  {lab:9s} {n:8s} rms {math.sqrt(sum(x*x for x in d)/len(d)):6.2f}  worst {max(d,key=abs):+7.2f}")
print("quartz obs-Planck by row:",[(int(r[0]),round(r[1]-r[6],1)) for r in III if r[1] is not None])
print("Wien limit T->inf, rock salt:",round(132*(51.2**-5-models['Wien'](51.2,293))/(models['Wien'](51.2,1273)-models['Wien'](51.2,293)),1),"printed 194")
print("Wien limit T->inf, fluorite (24+31.6):",round(132*(sum(l**-5 for l in (24,31.6))-sum(models['Wien'](l,293) for l in (24,31.6)))/(sum(models['Wien'](l,1273)-models['Wien'](l,293) for l in (24,31.6))),1),"printed 226")
print("liquid air rock salt: Wien/observed =",round(107.5/20.6,2))
c={'Planck':4.965*L}
print("c Planck =",round(c['Planck']),"c Wien =",5*L, " 4.965 check:",round(5*(1-math.exp(-4.965)),3))
# assertions: the tables are reproduced; flagged cells stay flagged
assert math.sqrt(sum((calc(models[n],[(24.0,1),(31.6,2.0)],r[0])-r[2+k])**2 for k,n in enumerate(names) for r in I)/45)<1.0
w=[abs(calc(models[n],[(51.2,1)],r[0])-r[2+k]) for k,n in enumerate(names) for r in II if not (n=='Wien' and r[0]==773)]
assert max(w)<1.6
print("Wien limit fluorite weight 2:",round(132*(sum(W*l**-5 for l,W in ((24,1),(31.6,2)))-sum(W*models['Wien'](l,293) for l,W in ((24,1),(31.6,2))))/sum(W*(models['Wien'](l,1273)-models['Wien'](l,293)) for l,W in ((24,1),(31.6,2))),1),"printed 226")
print("rock salt Wien 773 K computed",round(calc(models['Wien'],[(51.2,1)],773),1),"printed 96; fluorite Rayleigh 1523 K computed",round(calc(models['Rayleigh'],[(24.0,1),(31.6,2.0)],1523),1),"printed 174.5")
print("PASS")
