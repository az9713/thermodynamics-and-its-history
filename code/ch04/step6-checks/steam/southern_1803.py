# Southern's second set of three experiments (1803), App. pp. 164-166 of Robison/Brewster 1822 vol. II (read on item 01 leaves 199-201).
# Equation printed p. 164: x = ((W + w) t - W T) / w ; the latent heat is x minus the temperature of the steam.
# Printed: sums 1119, 1190, 1228 (p. 165); latent 890, 920, 933; after the correction for the heat lost by the tin vessel: sums 1171, 1212, 1245; latent 942, 942, 950 (p. 166).
# The fraction glyphs of the table are not all legible: the script tests candidate readings and reports which agree.
from fractions import Fraction as F
import itertools
ok=True
def chk(n,c,d=''):
    global ok; print(('PASS ' if c else 'FAIL ')+n+(' | '+d if d else '')); ok=ok and c
W=F(57,2)            # 28 1/2 lb cold water (28 lb plus 1/2 lb for the vessel, p. 165) printed 28 1/2 in the table
w=[F('0.878'),F('0.857'),F('0.826')]
Tst=[229,270,295]
T0=[F(48),F(48),F(47)+F(1,4)]
printed_sum_raw=[1119,1190,1228]
printed_sum_cor=[1171,1212,1245]
def x(W,w,t,T): return ((W+w)*t-W*T)/w
# Raw sums from the table (W = 28 1/2 lb): exp 1 t=80, T=48; exp 2 t=81 1/3, T=48; exp 3 t=81, T=47 3/4 (the gain 33 1/4 is then 81 - 47 3/4).
rows=[(F(80),F(48)),(F(81)+F(1,3),F(48)),(F(81),F(47)+F(3,4))]
raw=[x(W,w[i],*rows[i]) for i in range(3)]
for i in range(3): print('exp',i+1,'raw sum from the table: %.1f'%float(raw[i]),'printed',printed_sum_raw[i])
chk('raw sums from the table agree with the printed 1119, 1190, 1228 within 1 degree',all(abs(raw[i]-printed_sum_raw[i])<1 for i in range(3)))
# The correction for the heat lost by the tin vessel: a degrees added to t (and to the gain); sum increases by a (W+w)/w.
imp=[float((printed_sum_cor[i]-printed_sum_raw[i])*w[i]/(W+w[i])) for i in range(3)]
print('additions a implied by the printed corrected sums: %s degrees (read on the image: 1 5/8 = 1.625, 3/4 or 2/3, 1/2: glyphs not all legible)'%[round(v,3) for v in imp])
chk('implied additions are within 0.1 degree of the printed 1.625, 0.667 (2/3), 0.5 except exp 1 (about 1.55) and exp 2 (0.64 against 0.667)',abs(imp[2]-0.5)<0.05 and abs(imp[1]-2/3)<0.05 and abs(imp[0]-1.625)<0.1)
for s,T,l in zip(printed_sum_cor,Tst,[942,942,950]):
    chk('printed corrected sum %d - steam temperature %d = latent %d'%(s,T,l),s-T==l)
for s,T,l in zip([1157,1244,1256],Tst,[928,974,961]):
    chk('first set (p. 164): sum %d - %d = %d'%(s,T,l),s-T==l)
for s,T,l in zip(printed_sum_raw,Tst,[890,920,933]):
    chk('second set before correction (p. 165): sum %d - %d = %d'%(s,T,l),s-T==l)
# Southern's rule L = constant against Watt's rule (sum constant):
print('spread of Southern latent values: first set %d..%d (range %d); second set corrected 942..950 (range 8); sums 1171..1245 (range 74) while steam temperature range is 295-229 = 66'%(928,974,974-928))
chk('range of the corrected sums (74) is 8 more than the range of the steam temperatures (66): L varies by +8 over 66 F',1245-1171-(295-229)==8)
print('PASS' if ok else 'FAIL')
