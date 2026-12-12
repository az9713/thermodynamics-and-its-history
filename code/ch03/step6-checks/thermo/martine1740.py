# Martine 1740, Essays Medical and Philosophical, Essay V, pp. 258-262: water and mercury, equal volumes.
from fractions import Fraction as F
import math
h=F(1,2); q=F(1,4); tq=F(3,4)
heat1_t=[0,3,6,9,12,15,18,21,24,27,30,33,36,39,42,45,48,51,54,57,60]
heat1_w=[46,51,57,62,66,70,73,76,77+h,79,80,80+h,81,82,84,85,87,87+h,88,88+h,89]
heat1_m=[46,56,66,73,78,82,84,86,86+h,87,87,87,87,88,90,92,93,93,93,93,93]  # 93-, 93+ recorded as 93
cool1_t=[0,3,6,9,12,15,18,21,24,27,30,33]; air1=52
cool1_w=[89,85+h,82,79,76,73+h,70+h,68,66,64+h,63,62]
cool1_m=[89,81+h,76,72,68,65,61+h,59+h,58,57,56,55+h]
heat2_t=list(range(0,61,4))
heat2_w=[48,52,57+h,63,68,72+h,77,80,83,85,87,89,91,92+h,93+h,94]
heat2_m=[48,58,69,78,84+h,89+h,92+h,95,96+h,97,98,99,100,100,100,99+h]
cool2_t=list(range(0,69,4)); air2=51
cool2_w=[92,88,85,82,79+h,77,75,73,71+q,69+h,68,66+tq,65+h,64+h,63+tq,62+tq,61+tq,61]
cool2_m=[92,85+h,80+h,76,72+h,69+h,67,64+h,62+h,61,59+h,58+q,57,56+q,55+q,54+h,54,53+h]
for name,l in [('heat1',(heat1_t,heat1_w,heat1_m)),('cool1',(cool1_t,cool1_w,cool1_m)),('heat2',(heat2_t,heat2_w,heat2_m)),('cool2',(cool2_t,cool2_w,cool2_m))]:
    assert len(l[0])==len(l[1])==len(l[2]), name
# Newton-law fits on cooling: k = ln(excess0/excess_t)/t, least squares through origin of ln(excess) vs t
def k_fit(t,y,air):
    xs=[ti for ti in t]; ys=[math.log((y[0]-air)/(yi-air)) for yi in y]
    return sum(a*b for a,b in zip(xs,ys))/sum(a*a for a in xs)
for nm,t,w,m,air in [('cool1',cool1_t,cool1_w,cool1_m,air1),('cool2',cool2_t,cool2_w,cool2_m,air2)]:
    kw=k_fit(t,w,air); km=k_fit(t,m,air)
    print(nm,'k_water/min',round(kw,5),'k_mercury/min',round(km,5),'ratio km/kw',round(km/kw,3))
    print('  end-point k: water',round(math.log((w[0]-air)/(float(w[-1])-air))/t[-1],5),'mercury',round(math.log((m[0]-air)/(float(m[-1])-air))/t[-1],5))
# heating: time to half of rise in first 24 minutes etc.: rise ratio in first 3/4 min
print('heat1 first 3 min rise: water',heat1_w[1]-46,'mercury',heat1_m[1]-46)
print('heat2 first 4 min rise: water',heat2_w[1]-48,'mercury',heat2_m[1]-48)
print('mass ratios: 48/3.5 =',F(48)/F(7,2), float(F(48)/F(7,2)), '(printed 13 1/2 to 1)')
print('Fahrenheit 1724 SG mercury 13575/1000 rain water =',F(13575,1000))
