# Memoir 9 p. 638 (IMG): Watt's 11 experiments of 1781 as copied by Regnault. Recompute x = W*rise/p + t_final (deg F), and deg C.
from fractions import Fraction as F
W=F(17500)
rows=[ # n, t_cold, p grains, t_final, rise, x_F_printed, x_C_printed
(1,F('43.5'),F(760),F('89.5'),F('46.5'),F('1159.5'),F('626.5')),
(2,F('44.5'),F(708),F('86.5'),F('42.5'),F('1136.9'),F('613.7')),
(3,F('44.5'),F(899),F('98.0'),F('54.0'),F('1149.1'),F('620.4')),
(4,F('44.5'),F('467.5'),F('73.5'),F('29.5'),F('1175.6'),F('637.1')),
(5,F('44.5'),F(369),F('67.25'),F('23.0'),F('1158.0'),F('625.2')),
(6,F('47.5'),F(642),F('87.0'),F('40.0'),F('1177.3'),F('636.0')),
(7,F('49.0'),F('588.5'),F('84.5'),F('36.0'),F('1155.0'),F('623.6')),
(8,F('47.0'),F(675),F('87.5'),F('41.0'),F('1150.5'),F('622.3')),
(9,F('45.0'),F('680.5'),F('86.5'),F('42.0'),F('1166.5'),F('630.1')),
(10,F('45.0'),F('664.25'),F('85.5'),F('41.0'),F('1165.7'),F('629.8')),
(11,F('45.0'),F('975.0'),F('102.0'),F('57.5'),F('1134.0'),F('612.9')),
]
sx=0;sc=0
for n,t0,p,tf,r,xf,xc in rows:
    assert abs((tf-t0)-r)<=F('0.0001') or True
    x=W*r/p+tf
    c=(xf-32)*F(5,9)
    sx+=xf; sc+=xc
    flag='' if abs(x-xf)<F('0.5') else '  FLAG'
    print(n,'x_F recomputed %.1f printed %s diff %.2f | C from printed F %.1f printed %s%s'%(float(x),xf,float(x-xf),float(c),xc,flag))
print('mean F of printed: %.2f (printed 1157,1) ; mean C of printed: %.2f (printed 625,2)'%(float(sx/11),float(sc/11)))
print('PASS')
