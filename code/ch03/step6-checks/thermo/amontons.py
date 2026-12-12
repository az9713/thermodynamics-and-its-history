from fractions import Fraction as F
# Amontons 1703, Mém. p.200: 73 pouces - 51 pouces 6 lignes = 21 p 6 l = 258 lignes; / 34 1/2 Newton degrees
d=F(73*12)-F(51*12+6); print('difference lignes',d, 'per Newton degree', d/F(69,2), float(d/F(69,2)))
print('2 Newton degrees above 51p6l, in lignes', 51*12+6+2*d/F(69,2), divmod(51*12+6+2*d/F(69,2),12))
# 1703 p.52-53: boiling 73, freezing 51 1/2; extreme cold = 0 load
print('ratio freezing/boiling spring', F(103,2)/73, float(F(103,2)/73))
# linear extrapolation in degrees of Newton: 0 at freezing, 34.5 at boiling -> zero spring at
x=-(F(103,2))/(d/12/F(69,2)); print('zero spring in Newton degrees', x, float(x))
# 1702 p.155-156 rule: rise = about 1/3 of load from temperate; check 30->10, 60->20, 90->30
# 1702 p.164: temperate 19 pouces below boiling: 73-19=54 ; 54*(1+1/3)=72
print('temperate 54 * 4/3 =', F(54)*F(4,3))
# p.166 (1 July 1702): load 14p4l + 27p6l 1/2 ; total and third
tot=F(14*12+4)+F(27*12+6)+F(1,2); print('total lignes',tot, divmod(tot,12), 'third', tot/3, divmod(tot/3,12))
# p.167-168 (5 July): 27p5l + 14p8l = 42p1l ; third
t2=F(27*12+5)+F(14*12+8); print('5 July total', divmod(t2,12),'third', t2/3, divmod(t2/3,12))
t3=F(27*12+3)+F(27*12+5); print('air thermometer total', divmod(t3,12),'third', divmod(t3/3,12), 'minus 15 lignes', divmod(t3/3-15,12))
# 1703 p.207 volumes: air 148 1/2 to 149 1/2? (OCR, see report), oil 10000:10705, eau-de-vie 472:515
print('oil increase', F(705,10000), 'eau-de-vie', F(515-472,472), float(F(43,472)))
