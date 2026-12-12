# Newton 1701, Phil. Trans. 22, pp. 824-829: recompute the scale.
from fractions import Fraction as F
import math
# (1) arithmetic column = 12 * 2**(g-1), g = geometric column (p. 827: "secundus gradus sit duplo major primo"; primus = body heat = 12)
printed = [(F(1),F(12)),(F(5,4),F(14)+F(3,11)),(F(3,2),F(17)),(F(7,4),F(20)+F(2,11)),(F(2),F(24)),
 (F(9,4),F(28)+F(6,11)),(F(5,2),F(34)),(F(11,4),F(40)+F(4,11)),(F(3),F(48)),(F(13,4),F(57)),(F(7,2),F(68)),
 (F(15,4),F(81)),(F(4),F(96)),(F(17,4),F(114)),(F(9,2),F(136)),(F(19,4),F(161)),(F(5),F(192))]
print("g | printed | 12*2^(g-1) | diff")
for g,a in printed:
    v=12*2**(float(g)-1)
    print(g, float(a), round(v,4), round(float(a)-v,4))
# (2) linseed oil volumes p.827-828: 10000 at melting snow; then
vols={'body':10256,'water begins to boil':10705,'water boils vehemently':10725,'tin begins to set':11516,'tin wholly set':11496}
print()
for k,v in vols.items():
    deg=F(v-10000)*12/256
    print(k, v, 'ratio', F(v,10000), float(F(v,10000)), 'degree=12*(V-10000)/256 =', deg, float(deg))
for k,(p,q) in {'body':(40,39),'boil':(15,14),'tin starts':(15,13),'tin set':(23,20)}.items():
    print(k,p,q,float(F(p,q)), 'volume', float(F(p,q)*10000))
# printed degrees p.828: 33, 34, 72, 70
