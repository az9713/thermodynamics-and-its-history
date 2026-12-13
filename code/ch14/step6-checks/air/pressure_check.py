# Memoir 1, p. 99 table (IMG leaf 133): air at pressures below the atmosphere; and pp. 115, 116 (IMG): air, H2, CO2 at high pressure.
from fractions import Fraction as F
I=['1.36605','1.36540']; II=['1.36609','1.36566']; III=['1.36525','1.36560']; IV=['1.36469','1.36487','1.36583']
V=['1.36639','1.36459','1.36535','1.36554','1.36448','1.36425','1.36376','1.36498','1.36421','1.36471']
printed={'I':'1.36572','II':'1.36587','III':'1.36542','IV':'1.36513','V':'1.36482'}
def m(l): return sum(F(x) for x in l)/len(l)
for k,l in zip('I II III IV V'.split(),(I,II,III,IV,V)):
    d=m(l)-F(printed[k]); print(k,'n',len(l),'mean',float(m(l)),'printed',printed[k],'diff',float(d), 'range',float(max(map(F,l))-min(map(F,l))))
    if abs(d)>F(1,100000): print('FLAG',k)
print('series V extremes printed: 1,36376 and 1,36639 ; difference',float(F('1.36639')-F('1.36376')),'printed 0,00263')
# p. 115 (IMG)
H2=['1.36615','1.36628','1.36605']; print('H2 (2545 mm) mean',float(m(H2)),'printed 1.36616')
CO2=['1.38467','1.38443']; print('CO2 (about 2520 mm) mean',float(m(CO2)),'printed 1.38455')
# air at 2525 and 2620 mm (OCR p. 113 to 115; the printed values on p. 115 IMG: 1,36944 and 1,36964)
print('air constant pressure: 760 mm 1.36706 ; 2525 mm 1.36944 ; 2620 mm 1.36964 ; difference 2525-760 =',float(F('1.36944')-F('1.36706')))
print('alpha: ',float((F('1.36706')-1)/100),float((F('1.36944')-1)/100),float((F('1.36964')-1)/100))
# table of p. 91 (IMG): coefficients between 0 and 100 for constant volume and constant pressure
T91={'Hydrogène':('0.3667','0.3661'),'Air atmosphérique':('0.3665','0.3670'),'Azote':('0.3668',None),'Oxyde de carbone':('0.3667','0.3669'),
'Acide carbonique':('0.3688','0.3710'),'Protoxyde d\'azote':('0.3676','0.3719'),'Acide sulfureux':('0.3845','0.3903'),'Cyanogène':('0.3829','0.3877')}
for g,(v,p) in T91.items():
    print('%-20s volume const %s  pressure const %s  difference %s'%(g,v,p,None if p is None else round(float(F(p)-F(v)),4)))
print('PASS')
