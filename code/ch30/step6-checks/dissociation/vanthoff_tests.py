"""van 't Hoff 1887, ZPC 1, p. 505: the two weightings, against full splitting and Arrhenius's alpha."""
from fractions import Fraction as F
i = lambda k,a: 1+(k-1)*F(a)
# BaCO3 + K2SO4 <-> BaSO4 + K2CO3 (both Ba salts solid): ln c(K2SO4) - x ln c(K2CO3) = K, x = i(K2CO3)/i(K2SO4)
printed=F('2.26')/F('2.11'); full=F(3,3); arr_tab=F('2.38')/F('2.33'); arr_a=i(3,'0.69')/i(3,'0.67')
print('K pair: printed',round(float(printed),4),'full splitting',float(full),'Arrhenius col',round(float(arr_tab),4),'from alpha',round(float(arr_a),4))
na_p=F('2.18')/F('1.91'); na_a=F('2.22')/F('2.24')
print('Na pair: printed',round(float(na_p),4),'Arrhenius col',round(float(na_a),4))
# CaCO3 + H2CO3 <-> Ca(HCO3)2 : y ln c(H2CO3) - ln c(salt) = K, y = i(H2CO3)/i(salt)
for name,isalt,printed_y,found in [('Ca','2.56','0.39','0.37866'),('Ba','2.66','0.376','0.38045'),('Mg','2.64','0.379','0.37')]:
    y=1/F(isalt)
    print(f'{name}: 1/i={float(y):.4f} printed {printed_y}; full splitting {1/3:.4f}; found {found}; i needed for found {float(1/F(found)):.3f}, alpha needed {float((1/F(found)-1)/2):.3f}')
assert round(float(printed),2)==1.07 and round(float(na_p),2)==1.14 and round(float(1/F('2.56')),3)==0.391
assert round(float(1/F('2.66')),3)==0.376 and round(float(1/F('2.64')),3)==0.379
print('PASS')
