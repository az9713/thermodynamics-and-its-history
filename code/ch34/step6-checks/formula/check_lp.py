# Recompute Lummer-Pringsheim 1900, Verh. DPG 2, p. 178, Tab. III (checked against page image).
import math, statistics
lam=[12.3,13.25,15.0,16.5,17.9]
T=[287,373,700,1095,1200,1492,1650]
# rows per T: obs, (4;1.3), Thiesen, Wien ; columns = lam
D="""
.040 .038 .030 .023 .020|.040 .037 .031 .026 .022|.040 .037 .032 .028 .024|.039 .036 .030 .026 .022
.099 .088 .066 .050 .041|.104 .090 .070 .055 .045|.107 .095 .074 .060 .049|.107 .094 .074 .060 .049
.49 .40 .26 .18 .14|.51 .41 .27 .18 .15|.57 .45 .31 .22 .17|.47 .36 .23 .16 .12
1.11 .87 .52 .37 .27|1.11 .86 .56 .40 .29|1.24 .95 .60 .42 .30|.85 .63 .38 .26 .18
1.29 1.00 .59 .42 .31|1.28 .99 .63 .45 .33|1.41 1.08 .68 .47 .34|.93 .69 .42 .28 .19
1.78 1.35 .80 .56 .41|1.75 1.34 .85 .60 .43|1.87 1.41 .87 .60 .43|1.11 .81 .48 .31 .22
1.96 1.52 .92 .63 .46|2.01 1.53 .96 .67 .48|2.11 1.58 .97 .66 .48|1.23 .89 .52 .34 .23
"""
tab=[[[float(x) for x in b.split()] for b in row.split('|')] for row in D.split('\n') if row]
def form(mu,nu,l,t):
    c=mu/nu*2940**nu
    return t**(5-mu)*l**-mu*math.exp(-c/(l*t)**nu)
def planck(l,t): return l**-5/math.expm1(14700/(l*t))
models={'LJ(4;1.3)':(1,lambda l,t:form(4,1.3,l,t)),'Thiesen':(2,lambda l,t:form(4.5,1,l,t)),'Wien':(3,lambda l,t:form(5,1,l,t))}
ok=True
for name,(k,f) in models.items():
    logs=[math.log(tab[i][k][j]/f(l,t)) for i,t in enumerate(T) for j,l in enumerate(lam)]
    C=math.exp(statistics.median(logs))
    dev=[(tab[i][k][j]/(C*f(l,t))-1,t,l) for i,t in enumerate(T) for j,l in enumerate(lam)]
    w=max(dev,key=lambda d:abs(d[0])); med=statistics.median(abs(d[0]) for d in dev)
    print(f"{name}: scale {C:.4g} median|dev| {med:.3%} worst {w[0]:+.1%} at {w[1]}K {w[2]}um")
    ok&=med<0.04
print("Tab II percent from Tab III at 1650 (obs-Wien)/obs:",[round(100*(tab[6][0][j]-tab[6][3][j])/tab[6][0][j]) for j in range(5)],"printed 40 42 44 46 50")
# modern check, NOT from the source: Planck's Oct 1900 form, c=14700, one scale fitted to the observed column
logs=[math.log(tab[i][0][j]/planck(l,t)) for i,t in enumerate(T) for j,l in enumerate(lam)]
C=math.exp(statistics.median(logs))
dev=[tab[i][0][j]/(C*planck(l,t))-1 for i,t in enumerate(T) for j,l in enumerate(lam)]
print(f"modern check Planck form vs observed: median|dev| {statistics.median(map(abs,dev)):.1%}, range {min(dev):+.0%} .. {max(dev):+.0%}")
print("ratio 1650K/287K at 12.3um: obs",round(1.96/.040),"Planck",round(planck(12.3,1650)/planck(12.3,287),1),"LJ",round(2.01/.040),"Wien",round(1.23/.039,1))
print("lambda_m 287 K:",round(2940/287,2),"c=5*2940:",5*2940)
# modern check, NOT from the source: Planck form with c left free (13000..15000), one scale each
for c in (13000,14000,14700,15000):
    p=lambda l,t: l**-5/math.expm1(c/(l*t))
    C=math.exp(statistics.median([math.log(tab[i][0][j]/p(l,t)) for i,t in enumerate(T) for j,l in enumerate(lam)]))
    d=[tab[i][0][j]/(C*p(l,t))-1 for i,t in enumerate(T) for j,l in enumerate(lam)]
    print(f"  Planck c={c}: median|dev| {statistics.median(map(abs,d)):.1%}")
# probable misprint: LJ, 700 K, 16.5 um printed .18
x=35.69*700*16.5**-4*math.exp(-(4/1.3*2940**1.3)/(16.5*700)**1.3)
print("LJ 700K 16.5um computed",round(x,3),"printed 0.18"); ok&=abs(x-0.20)<0.005
assert ok
print("PASS")
