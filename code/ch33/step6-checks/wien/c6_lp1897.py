"""Lummer & Pringsheim, Wied. Ann. 63 (1897), Tabelle II (p. 408): total radiation."""
import math
D="""373.1 127 156 143
492.5 124 638 600
733 118 3320 3270
755 120 3810 3700
799 111 4440 4660
820 116 5150 5170
877 118 6910 6810
1106 110 16400 17200
1125 111 17700 18500
1403 116 44700 45000
1492 116 57400 57600
1522 113 60600 62400
1561 114 67800 69100"""
R=[list(map(float,l.split())) for l in D.splitlines()]
C=[r[2]/(r[0]**4-290**4)*1e10 for r in R]
for r,c in zip(R,C):
    assert abs(c-r[1])<=1.0, (r,c)
    assert abs(116e-10*(r[0]**4-290**4)/r[3]-1)<0.015, r
def rms(n):
    q=[math.log(r[2]/(r[0]**n-290**n)) for r in R]; m=sum(q)/len(q)
    return math.sqrt(sum((x-m)**2 for x in q)/len(q))
best=min((rms(n/100),n/100) for n in range(370,431))[1]
print("mean C %.1f"%(sum(C)/len(C)),"range %.0f-%.0f"%(min(C),max(C)),"best exponent (log rms)",best)
assert abs(sum(C)/len(C)-116)<1
print("PASS")
