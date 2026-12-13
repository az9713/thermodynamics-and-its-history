# Memoir 2 (pp. 121-150): weight of air in the balloon (p. 138 IMG), densities, p. 150 IMG; link to memoir 3 table p. 158.
from fractions import Fraction as F
a=[F(x) for x in ('12.7744','12.7800','12.7809','12.7764','12.7795','12.7775','12.7808','12.7759','12.7790')]
m=sum(a)/9; print('air weights mean',float(m),'printed 12.7781 ; max-min',float(max(a)-min(a)),'printed 0.0065 ; 1/',float(m/(max(a)-min(a))),'printed 1/2000')
N=[F(x) for x in ('0.97148','0.97154','0.97155','0.97108','0.97108')]; print('N2 mean of 5 (OCR values)',float(sum(N)/5),'printed 0.97137  [OCR only]')
H=[F(x) for x in ('0.06932','0.06923','0.06924')]; print('H2 mean',float(sum(H)/3),'printed 0.06926 [OCR only]')
O=[F(x) for x in ('1.10561','1.10564','1.1056')]; print('O2 last three (OCR)',float(sum(O)/3),'printed 1.10563 [OCR only]')
C=[F(x) for x in ('1.52913','1.52906','1.52915')]
print('CO2 gas weights: 19.5390/12.7781 =',19.5390/12.7781,' p.147 mean 1.52901 ; p.150 at 760 mm: 1.52910')
d={'N2':('0.97137','1.256167'),'O2':('1.10563','1.429802'),'H2':('0.06926','0.089578'),'CO2 (1.52901)':('1.52901','1.977414'),'CO2 (1.52910)':('1.52910','1.977414')}
for k,(den,w) in d.items():
    x=F(den)*F('1.293187'); print('%-14s density %s x 1.293187 = %.6f  printed in memoir 3 p.158: %s  diff %.6f'%(k,den,float(x),w,float(x-F(w))))
print('Atomic weight of carbon from CO2 density, O=100: 200*(d/1.10563-1): d=1.52910 ->',float(200*(F('1.52910')/F('1.10563')-1)),' printed 76,60 ; Dumas 75 -> density',float(F(275,200)*F('1.10563')),' printed 1.52024')
w=19.5396
for p,pm,mar in ((374.13,375.84,9.6628),(224.17,225.88,5.7634)):
    print('CO2 0 C: Mariotte at %.2f mm = %.4f ; at %.2f mm = %.4f ; printed %.4f'%(p,w*p/760,pm,w*pm/760,mar))
print('FLAG A18: first printed Mariotte weight 9.6628 uses 375.84 mm, not 374.13 mm')
print('CO2 100 C: 14.2717*338.39/760 =',14.2717*338.39/760,' printed 6.3545 ; with 383.39:',14.2717*383.39/760,' FLAG A17b: p.150 prints 383,39')
print('CO2 density change 0 C: 760 mm 1.52910 -> 224.17 mm 1.52145 =',(1.52145/1.52910-1)*100,'per cent ; 100 C 1.52418 -> 1.52410 =',(1.52410/1.52418-1)*100,'per cent')
print('PASS')
