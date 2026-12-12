# Watt's latent-heat experiments, as printed in Robison/Watt 1822 vol. 2 (Steam, pp. 5-10).
# All inputs copied from page images (scan asystemmechanic01wattgoog leaf 29 = p. 7; asystemmechanic03wattgoog leaves 30-31 = pp. 9-10).
from fractions import Fraction as F
ok=True
def chk(name,cond,detail=''):
    global ok
    print(('PASS ' if cond else 'FAIL ')+name+(' | '+detail if detail else ''))
    ok = ok and cond
# Table of 1781 (p. 7): (no, grains cold water, T cold, grains steam condensed, T heated water, increase of heat, total sensible+latent, latent)
T=[(1,17500,F('43.5'),F(760),F('89.5'),F('46.5'),F('1159.5'),F('947.5')),
(2,17500,F('44.5'),F(708),F('86.5'),F('42.5'),F('1136.9'),F('924.9')),
(3,17500,F('44.5'),F(899),F(98),F(54),F('1149.1'),F('937.1')),
(4,17500,F('44.5'),F('467.5'),F('73.5'),F('29.5'),F('1175.6'),F('963.6')),
(5,17500,F('44.5'),F(369),F('67.25'),F(23),F(1158),F(946)),
(6,17500,F('47.5'),F(642),F(87),F(40),F('1177.3'),F('965.3')),
(7,17500,F(49),F('588.5'),F('84.5'),F(36),F(1155),F(943)),
(8,17500,F(47),F(675),F('87.5'),F(41),F('1150.5'),F('938.5')),
(9,17500,F(45),F('680.5'),F('86.5'),F(42),F('1166.5'),F('954.5')),
(10,17500,F(45),F('664.25'),F('85.5'),F(41),F('1165.66'),F('953.66')),
(11,17500,F(45),F(975),F(102),F('57.5'),F(1134),F(922))]
print('no | printed incr | (V-III)+0.5 | printed total | Q*VI/IV+V (computed) | printed latent | VII-212')
for no,Q,tc,w,th,inc,tot,lat in T:
    inc_calc=th-tc+F(1,2)
    tot_calc=Q*inc/w+th
    print(no,float(inc),float(inc_calc),float(tot),round(float(tot_calc),2),float(lat),float(tot-212))
    chk(f'row{no} latent = total-212',tot-212==lat)
    if abs(tot_calc-tot)>=1: print(f'FLAG row{no}: printed total differs from Q*VI/IV+V by {float(tot_calc-tot):.2f} degrees (printed {float(tot)}, computed {float(tot_calc):.2f})')
    else: print(f'PASS row{no} total within 1.0 of Q*VI/IV+V (diff {float(tot_calc-tot):.2f})')
    if inc!=inc_calc: print('   NOTE increase differs from V-III+0.5 by',float(inc-inc_calc))
# Example text of experiment I
chk('exp I: 17500*46.5/760 = 1070.7 (printed 1070)', int(F(17500)*F('46.5')/760)==1070, str(float(F(17500)*F('46.5')/760)))
print('FLAG exp I: 17500 x 46.5 = %s; p. 7 prints "8,137,500" (factor 10 too large); the quotient printed, 1070, is the one that matches 813750/760 = %.1f'%(F(17500)*F('46.5'),813750/760))
chk('exp I: 1070+89.5=1159.5',F(1070)+F('89.5')==F('1159.5'))
# averages
s=sum(r[6] for r in T)
print('FLAG mean of printed column VIII (11 rows) = %.2f; Watt prints 945.3 (diff %.2f)'%(float(sum(r[7] for r in T)/11),float(F('945.3')-sum(r[7] for r in T)/11)))
lat=[r[7] for r in T]
mean_all=sum(lat)/11
chk('mean latent, 11 rows computed = 945.10 (Watt prints 945.3)',round(float(mean_all),2)==945.10,str(float(mean_all)))
rej=[r[7] for r in T if r[0] not in (2,11)]
mean_rej=sum(rej)/9
chk('mean latent without exps 2 and 11 = 949.9 (printed 949.9)',abs(mean_rej-F('949.9'))<F('0.05'),str(float(mean_rej)))
# sensitivity: one grain in the weight of condensed steam of exp 1 (760 grains)
d=F(17500)*F('46.5')/F(759)-F(17500)*F('46.5')/F(760)
print('sensitivity exp I: 1 grain less steam changes the quotient by',float(d),'degrees')
# 1783 experiment (p. 9-10)
chk('troy: 130 oz 6 dr 40 gr = 62800 gr (oz=480, dr=60)',130*480+6*60+40==62800)
chk('62800-101 = 62699',62800-101==62699)
chk('62699+980 = 63679',62699+980==63679)
chk('63679*9.25 = 589030.75',F(63679)*F('9.25')==F('589030.75'))
q=F('589030.75')/540
chk('589030.75/540 = 1090.7977 (Watt prints 1090.79: truncated, not rounded)',round(float(q),4)==1090.7977,str(float(q)))
chk('1090.79+62 = 1152.79',F('1090.79')+62==F('1152.79'))
chk('1152.79-146 = 1006.79',F('1152.79')-146==F('1006.79'))
chk('mean sensible heat of steam (134+158)/2 = 146',F(134+158,2)==146)
chk('534+6 = 540',534+6==540)
chk('1 oz 54 gr = 534 gr (oz 480)',480+54==534)
chk('cone: 1000/134.6 = 7.43 (printed "7 and a small fraction")',round(1000/134.6,2)==7.43,'1000/7.5=%.1f'%(1000/7.5))
chk('cone: 0.75*134.6 = 100.95 ~ 101',round(0.75*134.6)==101)
chk('refrigeratory: 24.5-4.5 = 20 oz',F('24.5')-F('4.5')==20)
chk('20 oz troy 9600 gr / 1320 gr water-bulk = 7.27 (density of tin 7.3 given by the ratio)',round(9600/1320,2)==7.27)
chk('980/1320 = 0.74 ~ 3/4',round(980/1320,2)==0.74)
print('sensitivity 1783: 1 grain of the 540 changes the quotient by',float(F('589030.75')/539-F('589030.75')/540))
print('6 grains estimated for adhesion = ',float(F(6,540)*100),'% of 540')
print('PASS (all assertions; FLAG lines are differences between printed and computed values)' if ok else 'FAIL')
